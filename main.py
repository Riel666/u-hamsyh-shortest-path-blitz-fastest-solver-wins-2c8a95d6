import os
import sys
from heapq import heappop, heappush


def main():
    if len(sys.argv) > 1:
        in_path = sys.argv[1]
        out_path = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
        names.sort()
        in_path = os.path.join(in_dir, names[0])
        out_path = os.path.join(out_dir, names[0][:-3] + ".out")

    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))

    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u, v, w = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        adj[u].append((v, w))

    # Group queries by source, then by target: each distinct (source, target)
    # pair is answered once, and each source is searched once.
    by_src = {}
    for k in range(q):
        s, t = nums[i], nums[i + 1]
        i += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [k]}
        elif t in d:
            d[t].append(k)
        else:
            d[t] = [k]

    INF = 10 ** 30
    ans = [0] * q
    dist = [INF] * n
    tgt = [0] * n
    mark = 0
    push = heappush
    pop = heappop
    for s, targets in by_src.items():
        if len(targets) == 1 and s in targets:
            for k in targets[s]:
                ans[k] = 0
            continue
        mark += 1
        dist[s] = 0
        touched = [s]
        for t in targets:
            tgt[t] = mark
        heap = [(0, s)]
        # Targets still unanswered for this source; the search stops as
        # soon as the last one is settled.
        left = len(targets)
        if tgt[s] == mark:
            tgt[s] = 0
            left -= 1
            for k in targets[s]:
                ans[k] = 0
        while heap and left:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if tgt[u] == mark:
                tgt[u] = 0
                left -= 1
                for k in targets[u]:
                    ans[k] = d
                if not left:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        if left:
            for t, ks in targets.items():
                if tgt[t] == mark:
                    for k in ks:
                        ans[k] = -1
        for u in touched:
            dist[u] = INF

    out = "\n".join(map(str, ans)) + "\n"
    if out_path is None:
        sys.stdout.write(out)
    else:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w") as f:
            f.write(out)


if __name__ == "__main__":
    main()
