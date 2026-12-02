from utils import flat, nbr4_fn, printParts, readFile, timeFunction

@timeFunction
def main():
    d, w, _ = flat(readFile(), digits=True)
    n, nb = len(d), nbr4_fn(d, w)
    # sweep from height 9 down so every uphill neighbour is finished before its predecessor
    peaks, paths = [set() for _ in range(n)], [0] * n
    for i in sorted(range(n), key=lambda i: -d[i]):
        if d[i] == 9:
            peaks[i], paths[i] = {i}, 1
            continue
        for j in nb(i):
            if d[j] == d[i] + 1:
                peaks[i] |= peaks[j]
                paths[i] += paths[j]
    heads = [i for i in range(n) if d[i] == 0]
    printParts(sum(len(peaks[i]) for i in heads), sum(paths[i] for i in heads))

if __name__ == "__main__":
    main()
