from utils import DIRS4, Grid, bfs, printParts, readFile, readRaw, timeFunction
from collections import Counter, defaultdict
from math import prod

@timeFunction
def main():
    one, two = 0, 0
    l = list(map(int, readFile(toList=False)))
    dd = defaultdict(int)
    for i in l:
        dd[i] += 1
    top_three = Counter(dd).most_common(3)
    bottom_three = Counter(dd).most_common()[-3:]
    one = prod([x[0] for x in top_three])
    two = prod([x[0] for x in bottom_three])
    printParts(one, two)

if __name__ == "__main__":
    main()
