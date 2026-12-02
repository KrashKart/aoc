from utils import DIRS8, printParts, readRaw, timeFunction

@timeFunction
def main():
    rolls = {(x, y) for y, row in enumerate(readRaw().splitlines()) for x, c in enumerate(row) if c == "@"}
    nbrs = {(x, y): [q for dx, dy in DIRS8 if (q := (x + dx, y + dy)) in rolls] for x, y in rolls}
    deg = {p: len(v) for p, v in nbrs.items()}
    # peel rolls with < 4 neighbours; removal order doesn't change what is eventually removable
    stack = [p for p in rolls if deg[p] < 4]
    removed = set(stack)
    one = len(stack)
    while stack:
        for q in nbrs[stack.pop()]:
            deg[q] -= 1
            if q not in removed and deg[q] < 4:
                removed.add(q)
                stack.append(q)
    printParts(one, len(removed))

if __name__ == "__main__":
    main()
