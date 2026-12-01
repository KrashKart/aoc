from utils import DIRS4, Grid, bfs, printParts, readFile, readRaw, timeFunction

@timeFunction
def main():
    one, two = 0, 0

    # precompute win/lose/draw scores
    representations = {"A": 0, "B": 1, "C": 2, "X": 0, "Y": 1, "Z": 2}
    matrix = [[4, 8, 3], 
              [1, 5, 9], 
              [7, 2, 6]]

    l = readFile(toList=False)
    for line in l:
        a, b = line.split()
        one += matrix[representations[a]][representations[b]]
        two += matrix[representations[a]][(representations[a] + representations[b] - 1) % 3]
    printParts(one, two)

if __name__ == "__main__":
    main()
