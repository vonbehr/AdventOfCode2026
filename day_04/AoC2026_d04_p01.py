def find_shortest_period(s, wildcard="?"):
    n = len(s)

    # test all window lenght
    for p in range(1, n + 1):
        template = [None] * p
        valid = True

        for i, ch in enumerate(s):
            if ch == wildcard:
                # joker can be
                continue

            r = i % p

            if template[r] is None:
                template[r] = ch
            elif template[r] != ch:
                valid = False
                break

        if valid:
            return p

    return n


if __name__ == "__main__":

    FILE = 'puzzle_input.txt'
    cost = 0

    # read input
    with open(FILE, "r") as f:
        barcodes = [line for line in f.read().splitlines()]

    for code in barcodes:
        p = find_shortest_period(code)
        cost += p

    print(cost)





