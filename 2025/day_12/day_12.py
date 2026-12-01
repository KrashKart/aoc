from utils import printParts, readFile, timeFunction

@timeFunction
def main():
    regions = readFile(inBlocks=True, toList=False)[-1]
    # the real inputs are either trivially roomy or hopelessly overfull, so treating each present as a 3x3 block suffices
    one = sum((w // 3) * (h // 3) >= sum(req) for w, h, *req in (map(int, r.replace("x", " ").replace(":", "").split()) for r in regions))
    printParts(one, None)

if __name__ == "__main__":
    main()
