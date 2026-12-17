import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        vals = list(map(int, f.read().split()))
    B = [1 << i for i in range(64)]
    pos = 1
    out = []
    for _ in range(vals[0]):
        n = vals[pos]; m = vals[pos + 1]; pos += 2
        end = pos + 2 * m
        e = vals[pos:end]; pos = end
        if m == 0:
            out.append("1"); continue
        if 2 * m == n * (n - 1):
            out.append(str(n)); continue
        # relabel vertices by degree, highest first, so greedy colouring takes them first
        deg = [0] * n
        for x in e:
            deg[x] += 1
        order = sorted(range(n), key=deg.__getitem__, reverse=True)
        rb = [0] * n; ri = [0] * n
        for i, v in enumerate(order):
            ri[v] = i; rb[v] = B[i]
        adj = [0] * n
        for u, v in zip(e[::2], e[1::2]):
            adj[ri[u]] |= rb[v]; adj[ri[v]] |= rb[u]
        nadj = [~a for a in adj]
        # lower bound: greedy clique in the new order
        c = (1 << n) - 1; best = 0
        while c:
            best += 1; c &= adj[(c & -c).bit_length() - 1]

        def expand(size, P):
            # Tomita-style: colour P greedily over bitsets, branch in reverse colour order,
            # cut when size + colour cannot beat best. Only colours above best - size are kept.
            nonlocal best
            kmin = best - size
            vs = []; cs = []
            U = P; k = 0
            while U:
                k += 1
                Q = U
                while Q:
                    low = Q & -Q
                    v = low.bit_length() - 1
                    Q &= nadj[v]
                    Q ^= low
                    U ^= low
                    if k > kmin:
                        vs.append(v); cs.append(k)
            i = len(vs)
            while i:
                i -= 1
                if size + cs[i] <= best:
                    return
                v = vs[i]
                NP = P & adj[v]
                if NP:
                    if size + 1 + NP.bit_count() > best:
                        expand(size + 1, NP)
                elif size + 1 > best:
                    best = size + 1
                P ^= B[v]

        expand(0, (1 << n) - 1)
        out.append(str(best))
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


main()
