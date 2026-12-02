from utils import DIRS4, Grid, bfs, printParts, readFile, readRaw, timeFunction

@timeFunction
def main():
    one, two = 0, 0
    l = list(readFile(toList=False)[0])
    mapping = {char: index for index, char in enumerate("roygbv")}
    curr = 0

    # helper
    def traverse(instrs):
        curr, tot = 0, 0
        for i in instrs:
            next_idx = mapping[i]
            tot += (next_idx - curr) % 6 if next_idx != curr else 6
            curr = mapping[i]
        return tot
    
    # part 1
    one = traverse(l)

    # part 2
    l_sorted = sorted(l, key=lambda x: 6 if x == "r" else mapping[x], reverse=True)
    two = traverse(l_sorted)
    printParts(one, two)

if __name__ == "__main__":
    main()
