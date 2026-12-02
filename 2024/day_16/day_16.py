from utils import dijkstra_all, flat, on_shortest_paths, printParts, readFile, timeFunction

@timeFunction
def main():
    d, w, _ = flat(readFile())
    wall, si, ei = ord("#"), d.index(b"S"), d.index(b"E")
    off = (1, w, -1, -w)

    def nb(u):
        # state (flat index, facing); facing indexes off, same order as DIRS4
        i, f = u
        if d[j := i + off[f]] != wall:
            yield (j, f), 1
        yield (i, (f + 1) % 4), 1000
        yield (i, (f - 1) % 4), 1000

    dist, parents, end = dijkstra_all((si, 0), nb, lambda u: u[0] == ei)
    best = dist[end]
    ends = [u for u, c in dist.items() if u[0] == ei and c == best]
    printParts(best, len({i for i, _ in on_shortest_paths(parents, ends)}))

if __name__ == "__main__":
    main()
