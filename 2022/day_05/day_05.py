from utils import DIRS4, Grid, bfs, printParts, readFile, readRaw, timeFunction
import re

@timeFunction
def main():
    one, two = 0, 0

    # parsed input and moves
    crates, moves = readFile(toList=False, toStrip=False, inBlocks=True)
    *rows, labels = crates
    stacks = [[] for _ in labels.split()]
    stacks_two = [[] for _ in labels.split()]
    for row in reversed(rows):
        for i, c in enumerate(row[1::4]):
            if c != " ":
                stacks[i].append(c)
                stacks_two[i].append(c)
    moves = [tuple(map(int, re.match(r"move (\d+) from (\d+) to (\d+)", line).groups())) for line in moves]
    
    # part 1
    for (qty, frm, to) in moves:
        for _ in range(qty):
            stacks[to - 1].append(stacks[frm - 1].pop())
    one = "".join(stack[-1] for stack in stacks)

    # part 2
    for (qty, frm, to) in moves:
        crates_to_move = stacks_two[frm - 1][-qty:]
        stacks_two[frm - 1] = stacks_two[frm - 1][:-qty]
        stacks_two[to - 1].extend(crates_to_move)
    two = "".join(stack[-1] for stack in stacks_two if len(stack) > 0)
    printParts(one, two)

if __name__ == "__main__":
    main()
