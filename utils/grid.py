lazy import matplotlib.pyplot as plt

# clockwise in screen coordinates (y points down), so turning right is (d + 1) % 4
DIRS4 = ((1, 0), (0, 1), (-1, 0), (0, -1))
DIRS8 = DIRS4 + ((1, 1), (-1, 1), (-1, -1), (1, -1))
DIRMAP = {">": (1, 0), "v": (0, 1), "<": (-1, 0), "^": (0, -1)}

def flat(lines, digits=False):
    """Parse lines (strings or char lists) into (data, w, h): a row-major bytearray of ASCII codes, or digit values when digits."""
    data = bytearray("".join(map("".join, lines)), "ascii")
    return (bytearray(c - 48 for c in data) if digits else data), len(lines[0]), len(lines)

def _ok(data, walls):
    walls = {ord(v) if isinstance(v, str) else v for v in walls}
    return bytes(v not in walls for v in data)

def in_bounds(x, y, w, h):
    """Return True if (x, y) lies within a grid of width w and height h."""
    return 0 <= x < w and 0 <= y < h

def adj4(data, w, walls=()):
    """Precompute in-bounds, non-wall orthogonal neighbours of every flat index."""
    n, ok = len(data), _ok(data, walls)
    # -1 marks a left/right step that would wrap rows; the range test drops it with the off-grid ups/downs
    return [tuple(j for j in (i - 1 if i % w else -1, i + 1 if (i + 1) % w else -1, i - w, i + w)
                  if 0 <= j < n and ok[j]) for i in range(n)]

def nbr4_fn(data, w, walls=()):
    """Return neighbours(i) over flat indices, skipping walls.

    Best for a single traversal; for 3+ traversals of the same grid use adj4(...).__getitem__ instead.
    """
    n, ok = len(data), _ok(data, walls)

    def nb(i):
        x, out = i % w, []
        if x and ok[i - 1]:
            out.append(i - 1)
        if x + 1 < w and ok[i + 1]:
            out.append(i + 1)
        if i >= w and ok[i - w]:
            out.append(i - w)
        if i + w < n and ok[i + w]:
            out.append(i + w)
        return out
    return nb

def plot_grid(data, w, chars=False, cmap="viridis", title=None, out=None):
    """Show a flat row-major grid as an image (or save it to out); char grids get one colour per distinct character."""
    vals = list(data)
    if chars:
        codes = {c: i for i, c in enumerate(sorted(set(vals)))}
        vals = [codes[v] for v in vals]
    fig, ax = plt.subplots()
    im = ax.imshow([vals[i:i + w] for i in range(0, len(vals), w)], cmap=cmap, interpolation="nearest")
    if chars:
        cb = fig.colorbar(im, ticks=list(codes.values()))
        cb.ax.set_yticklabels([repr(chr(c)) for c in codes])
    ax.set_title(title or "")
    if out:
        fig.savefig(out, dpi=150, bbox_inches="tight")
        plt.close(fig)
    else:
        plt.show()
