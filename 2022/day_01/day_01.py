from utils import DIRS4, Grid, bfs, printParts, readFile, readRaw, timeFunction, rmap

@timeFunction
def main():
    one, two = 0, 0
    l = readFile(toList=False, inBlocks=True)
    l = rmap(int, l)
    l = list(map(sum, l))
    l.sort(reverse=True)
    one = l[0]
    two = sum(l[:3])
    printParts(one, two)

if __name__ == "__main__":
    main()
