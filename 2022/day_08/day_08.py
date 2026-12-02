from utils import DIRS4, bfs, printParts, readFile, readRaw, timeFunction, flat, in_bounds

@timeFunction
def main():
    one, two = 0, 0
    l = readFile()
    d, w, h = flat(l, digits=True)
    for y in range(h):
        for x in range(w):
            curr = d[y * w + x]
            scenic_score = 1
            has_seen = 0
            for dx, dy in DIRS4:
                trees_seen = 0
                nx, ny = x + dx, y + dy
                while in_bounds(nx, ny, w, h):
                    trees_seen += 1
                    if d[ny * w + nx] >= curr:
                        break
                    nx += dx
                    ny += dy
                else:
                    has_seen |= 1
                scenic_score *= trees_seen
            one += has_seen
            two = max(two, scenic_score)
    printParts(one, two)

if __name__ == "__main__":
    main()
