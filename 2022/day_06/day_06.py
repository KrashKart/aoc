from utils import DIRS4, bfs, printParts, readFile, readRaw, timeFunction, windows

@timeFunction
def main():
    one, two = 0, 0
    l = readFile(toList=False)[0]
    for idx, c in enumerate(windows(l, 4)):
        if len(set(c)) == 4:
            one = idx + 4
            break
    for idx, c in enumerate(windows(l, 14)):
        if len(set(c)) == 14:
            two = idx + 14
            break
    printParts(one, two)

if __name__ == "__main__":
    main()
