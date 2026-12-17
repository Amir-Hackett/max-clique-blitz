import os


def max_clique(n, adj):
    # plain branch and bound over bitsets: grow a clique, cut when size + candidates <= best
    best = 1
    stack = [(0, (1 << n) - 1)]
    while stack:
        size, cand = stack.pop()
        if size + cand.bit_count() <= best:
            continue
        while cand:
            if size + cand.bit_count() <= best:
                break
            low = cand & -cand
            v = low.bit_length() - 1
            cand ^= low
            nxt = cand & adj[v]
            if nxt:
                stack.append((size + 1, nxt))
            elif size + 1 > best:
                best = size + 1
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    pos = 1
    out = []
    for _ in range(int(data[0])):
        n = int(data[pos]); m = int(data[pos + 1]); pos += 2
        adj = [0] * n
        for _ in range(m):
            u = int(data[pos]); v = int(data[pos + 1]); pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(max_clique(n, adj)))
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


main()
