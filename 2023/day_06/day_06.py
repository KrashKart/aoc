from math import prod
from utils import bisect_pred, printParts, readFile, timeFunction

def ways(t, d):
    # distance i*(t-i) rises until t/2, so find the first winning hold time and mirror it
    return t - 2 * bisect_pred(0, t // 2 + 1, lambda i: i * (t - i) > d) + 1

@timeFunction
def main():
    l = [r.split() for r in readFile(toList=False)]
    times, dists = ([*map(int, r)] for r in l)
    one = prod(map(ways, times, dists))
    two = ways(*(int("".join(r)) for r in l))
    printParts(one, two)

if __name__ == "__main__":
    main()
