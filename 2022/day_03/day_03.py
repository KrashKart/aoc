from utils import DIRS4, Grid, bfs, printParts, readFile, readRaw, timeFunction

@timeFunction
def main():
    one, two = 0, 0
    priority = lambda x: ord(x) - 96 if x.islower() else ord(x) - 38
    l = readFile(toList=False)
    for line in l:
        n = len(line) // 2
        a, b = line[:n], line[n:]
        common = (set(a) & set(b)).pop()
        one += priority(common)
    
    for i in range(0, len(l), 3):
        a, b, c = l[i], l[i+1], l[i+2]
        common = (set(a) & set(b) & set(c)).pop()
        two += priority(common)
    printParts(one, two)

if __name__ == "__main__":
    main()
