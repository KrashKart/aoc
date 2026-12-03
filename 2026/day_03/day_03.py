from utils import DIRS4, bfs, printParts, readFile, readRaw, timeFunction, in_bounds

@timeFunction
def main():
    one, two = 0, 0
    l = readFile(toList=False)

    corners = list()
    for i in range(len(l)):
        for j in range(len(l[i])):
            if l[i][j] == "#":
                corners.append((i, j))
    corner_set = set(corners)

    for i in range(len(corners)):
        for j in range(i + 1, len(corners)):
            di = corners[j][0] - corners[i][0]
            dj = corners[j][1] - corners[i][1]
            c3 = (corners[i][0] + dj, corners[i][1] - di)
            c4 = (corners[j][0] + dj, corners[j][1] - di)
            if c3 in corner_set and c4 in corner_set:
                one += di == 0 # ensure grid-aligned squares
                two += dj > 0 # ensure no backwards dj double counting
    printParts(one, two)

if __name__ == "__main__":
    main()
