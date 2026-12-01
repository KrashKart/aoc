from utils import DIRS4, Grid, bfs, printParts, readFile, readRaw, timeFunction

@timeFunction
def main():
    one, two = 0, 0
    l = readFile(toList=False)
    for line in l:
        a, b = line.split(",")
        a1, a2 = a.split("-")
        b1, b2 = b.split("-")
        a1, a2, b1, b2 = int(a1), int(a2), int(b1), int(b2)
        if a1 <= b1 and a2 >= b2 or b1 <= a1 and b2 >= a2:
            one += 1
        if a1 <= b2 and a2 >= b1:
            two += 1
    printParts(one, two)

if __name__ == "__main__":
    main()
