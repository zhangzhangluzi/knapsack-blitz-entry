#!/usr/bin/env python3
"""0/1 Knapsack Blitz solver.

Per case: filter usable items (weight <= W), then pick the cheapest valid
method among: total-fit shortcut, DP over capacity, DP over value, meet in the
middle. Standard library only.
"""
import sys
from bisect import bisect_right


def solve_case(n, W, items):
    usable = [(w, v) for w, v in items if w <= W]
    n = len(usable)

    # Bound (4): everything fits.
    total_w = sum(w for w, _ in usable)
    if total_w <= W:
        return sum(v for _, v in usable)

    if n == 0:
        return 0

    total_v = sum(v for _, v in usable)

    # Estimated operation counts for each method.
    cost_cap = n * W                      # DP over capacities [0..W]
    cost_val = n * total_v                # DP over values [0..total_v]
    # Meet in the middle: 2^(n/2) subset sums per half plus sorting.
    half = n // 2
    cost_mitm = n * (1 << max(half, n - half)) if n <= 60 else float("inf")

    if cost_cap <= cost_val and cost_cap <= cost_mitm:
        return dp_capacity(usable, W)
    if cost_val <= cost_mitm:
        return dp_value(usable, W, total_v)
    return meet_in_middle(usable, W)


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    for w, v in items:
        for c in range(W, w - 1, -1):
            nc = dp[c - w] + v
            if nc > dp[c]:
                dp[c] = nc
    return dp[W]


def dp_value(items, W, total_v):
    INF = float("inf")
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        if v == 0:
            continue
        for val in range(total_v, v - 1, -1):
            nw = dp[val - v] + w
            if nw <= W and nw < dp[val]:
                dp[val] = nw
    ans = 0
    for val in range(total_v, -1, -1):
        if dp[val] != INF:
            ans = val
            break
    return ans


def subset_sums(items):
    sums = [(0, 0)]
    for w, v in items:
        sums += [(sw + w, sv + v) for sw, sv in sums]
    return sums


def meet_in_middle(items, W):
    n = len(items)
    half = n // 2
    left = subset_sums(items[:half])
    right = subset_sums(items[half:])
    right.sort()
    # Keep only Pareto-optimal: for increasing weight, strictly increasing value.
    best = []
    max_v = -1
    for w, v in right:
        if w > W:
            continue
        if v > max_v:
            max_v = v
            best.append((w, v))
    rw = [w for w, _ in best]
    ans = 0
    for w, v in left:
        if w > W:
            continue
        idx = bisect_right(rw, W - w) - 1
        if idx >= 0:
            tot = v + best[idx][1]
            if tot > ans:
                ans = tot
    return ans


def main(args):
    if len(args) == 3:
        in_dir, out_dir = args[1], args[2]
    else:
        in_dir, out_dir = "/input", "/output"

    import os

    in_names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    if len(in_names) != 1:
        raise SystemExit("expected exactly one .in file in " + in_dir)
    in_path = os.path.join(in_dir, in_names[0])
    base = in_names[0][:-3]
    out_path = os.path.join(out_dir, base + ".out")

    with open(in_path) as f:
        data = f.read().split()
    idx = 0
    T = int(data[idx]); idx += 1
    out = []
    for _ in range(T):
        n = int(data[idx]); W = int(data[idx + 1]); idx += 2
        items = []
        for _ in range(n):
            items.append((int(data[idx]), int(data[idx + 1])))
            idx += 2
        out.append(str(solve_case(n, W, items)))
    with open(out_path, "w") as f:
        f.write("\n".join(out))
        if out:
            f.write("\n")


if __name__ == "__main__":
    main(sys.argv)
