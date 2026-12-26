import sys


# Precomputed Manhattan distance: manhattan[tile][pos]
# Goal state: 1 2 3 4 / 5 6 7 8 / 9 10 11 12 / 13 14 15 0
manhattan = [[0] * 16 for _ in range(16)]
for t in range(16):
    gi = 15 if t == 0 else t - 1
    gx, gy = gi // 4, gi % 4
    row = manhattan[t]
    for p in range(16):
        row[p] = abs(p // 4 - gx) + abs(p % 4 - gy)

# Legal blank moves for each blank position
moves = [[] for _ in range(16)]
for b in range(16):
    x, y = b // 4, b % 4
    if x:
        moves[b].append(b - 4)
    if x < 3:
        moves[b].append(b + 4)
    if y:
        moves[b].append(b - 1)
    if y < 3:
        moves[b].append(b + 1)

INF = float("inf")


def linear_conflict(board):
    h = 0
    # Linear conflicts: rows
    for r in range(4):
        base = r * 4
        for i in range(4):
            t = board[base + i]
            if not t or (t - 1) // 4 != r:
                continue
            ci = (t - 1) % 4
            for j in range(i + 1, 4):
                t2 = board[base + j]
                if t2 and (t2 - 1) // 4 == r and ci > (t2 - 1) % 4:
                    h += 2
    # Linear conflicts: columns
    for c in range(4):
        for i in range(4):
            t = board[c + i * 4]
            if not t or (t - 1) % 4 != c:
                continue
            ri = (t - 1) // 4
            for j in range(i + 1, 4):
                t2 = board[c + j * 4]
                if t2 and (t2 - 1) % 4 == c and ri > (t2 - 1) // 4:
                    h += 2
    return h


def manhattan_only(board):
    h = 0
    m = manhattan
    for i in range(16):
        t = board[i]
        if t:
            h += m[t][i]
    return h


def heuristic(board):
    return manhattan_only(board) + linear_conflict(board)


def solve(board):
    board = list(board)
    blank = board.index(0)
    mh = manhattan_only(board)
    h = mh + linear_conflict(board)
    if h == 0:
        return 0
    bound = h
    while True:
        t, found = _search(board, 0, bound, blank, -1, mh)
        if found:
            return t
        if t == INF:
            return -1
        bound = t


def _search(board, g, bound, blank, prev_blank, mh):
    h = mh + linear_conflict(board)
    f = g + h
    if f > bound:
        return f, False
    if h == 0:
        return g, True
    min_f = INF
    for nb in moves[blank]:
        if nb == prev_blank:
            continue
        tile = board[nb]
        delta = manhattan[tile][blank] - manhattan[tile][nb]
        board[blank], board[nb] = tile, 0
        t, found = _search(board, g + 1, bound, nb, blank, mh + delta)
        if found:
            return t, True
        if t < min_f:
            min_f = t
        board[blank], board[nb] = 0, tile
    return min_f, False


def main():
    data = sys.stdin.read().split()
    if len(data) < 16:
        return
    board = tuple(int(x) for x in data[:16])
    print(solve(board))


if __name__ == "__main__":
    main()
