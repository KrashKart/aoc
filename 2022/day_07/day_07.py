from utils import DIRS4, bfs, printParts, readFile, readRaw, timeFunction
from collections import defaultdict

@timeFunction
def main():
    one, two = 0, 0
    l = readFile(toList=False)
    path = []
    sizes = defaultdict(int)
    for line in l:
        if line == "$ cd /":
            path = ["/"]
        elif line == "$ cd ..":
            path.pop()
        elif line.startswith("$ cd "):
            path.append(line[5:])
        elif line[0].isdigit():
            size, _ = line.split(" ", 1)
            for i in range(len(path)):
                sizes["/".join(path[:i + 1])] += int(size)
    one = sum([v for v in sizes.values() if v <= 100000])
    two = min([v for v in sizes.values() if v >= 30000000 - (70000000 - max(sizes.values()))])
    printParts(one, two)

if __name__ == "__main__":
    main()
