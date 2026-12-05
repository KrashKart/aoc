from utils import DIRS4, bfs, printParts, readFile, readRaw, timeFunction

@timeFunction
def main():
    one, two = 0, 0
    l = readFile(toList=False)

    def condense(code):
        for i in range(1, len(code) + 1):
            buckets = [None for _ in range(i)]
            for j in range(len(code)):
                if code[j] != "?":
                    if not buckets[j % i]:
                        buckets[j % i] = code[j]
                    elif buckets[j % i] != code[j]:
                        break
            else:
                return i

    for code in l:
        one += condense(code)
    two = condense("".join(l))
    printParts(one, two)

if __name__ == "__main__":
    main()
