from utils import DIRS4, bfs, printParts, readFile, readRaw, timeFunction
from itertools import product, chain

@timeFunction
def main():
    one, two = 0, 0
    l = readFile(toList=False, splitOn=" ")[0]
    l = list(map(lambda x: x[1:-1], l))

    # helper
    def press(curr, button):
        if button.isdigit():
            curr = curr * 10 + int(button)
        elif "->" in button:
            old, new = button.split("->")
            curr = int(str(curr).replace(old, new))
        elif button.startswith("/"):
            curr //= int(button[1:])
        elif button.startswith("*"):
            curr *= int(button[1:])
        elif button == "bksp":
            curr //= 10
        elif button == "oct":
            curr = int(format(curr, "o"))
        return curr
    
    def neighbour(v):
        return tuple(next_value for button in l if (next_value := press(v, button)) <= 9999)
    one = sum(bfs(0, neighbour, max_depth=3).keys())
    two = sum(bfs(0, neighbour).keys())

    printParts(one, two)

if __name__ == "__main__":
    main()
