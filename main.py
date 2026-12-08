# 0/1 Knapsack Blitz solver.
#
# Contract: reads the batch from /input/<id>.in (the only file in /input)
# and writes one answer line per case to /output/<id>.out.
# Standard input is closed and standard output is not read.
# Python 3.13, standard library only, no network, deterministic.
#
# Per case the cheapest exact method is picked:
#   * all usable items fit            -> their total value
#   * n * W small                     -> DP over capacities
#   * n * (total value) small         -> DP over values (min weight)
#   * n small                         -> meet in the middle
#   * otherwise                       -> Pareto-frontier DP (fallback)
# Items are pruned per weight only: of the items sharing one weight w at
# most W // w can fit, and an optimal solution always takes the best-valued
# ones, so only the top W // w of each weight are kept. (Cross-weight
# "dominance" dropping is NOT safe: e.g. W=10, (4,40) dominates (6,30),
# yet the optimum takes both for 70.)

import os
from bisect import bisect_right

INF = 10 ** 19


def dp_cap(items, W):
    """Max value with capacity W; dp[c] = best value with weight <= c."""
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [a if a >= b + v else b + v for a, b in zip(dp[w:], dp)]
    return dp[W]


def dp_val(items, W, V):
    """Min weight to reach each exact value; answer is the largest
    value whose min weight fits in W."""
    dp = [0] + [INF] * V
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w for a, b in zip(dp[v:], dp)]
    for val in range(V, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def _subsets(items, W):
    res = [(0, 0)]
    for w, v in items:
        res += [(a + w, b + v) for a, b in res if a + w <= W]
    return res


def mitm(items, W):
    """Meet in the middle: split, enumerate, prune the left half to
    Pareto-optimal (weight, value) pairs, binary-search each right pair."""
    h = len(items) // 2
    left = _subsets(items[:h], W)
    right = _subsets(items[h:], W)
    left.sort()
    lw = []
    lv = []
    best = -1
    for w, v in left:
        if v > best:
            best = v
            lw.append(w)
            lv.append(v)
    ans = 0
    br = bisect_right
    for w, v in right:
        t = v + lv[br(lw, W - w) - 1]
        if t > ans:
            ans = t
    return ans


def pareto(items, W):
    """Fallback: keep the list of (weight, value) pairs no other beats."""
    front = [(0, 0)]
    for w, v in items:
        merged = front + [(a + w, b + v) for a, b in front if a + w <= W]
        merged.sort()
        new = []
        best = -1
        for a, b in merged:
            if b > best:
                best = b
                new.append((a, b))
        front = new
    return front[-1][1] if front else 0


def solve_case(items, W):
    """items: usable (weight <= W), value > 0, and not all fitting."""
    items.sort()
    kept = []
    i = 0
    m = len(items)
    while i < m:
        w = items[i][0]
        j = i + 1
        while j < m and items[j][0] == w:
            j += 1
        k = W // w
        if k >= j - i:
            kept.extend(items[i:j])
        else:
            kept.extend(items[j - k:j])
        i = j
    items = kept
    n = len(items)
    if n == 0:
        return 0
    if n == 1:
        return items[0][1]
    V = 0
    for _, v in items:
        V += v
    c_cap = n * (W + 1)
    c_val = n * (V + 1) + V
    c_mitm = None
    if n <= 34:
        c_mitm = 10 * ((1 << (n // 2)) + (1 << (n - n // 2)))
    if c_mitm is not None and c_mitm <= c_cap and c_mitm <= c_val:
        return mitm(items, W)
    if c_cap <= c_val:
        if W + 1 <= 4000000:
            return dp_cap(items, W)
        if c_mitm is not None:
            return mitm(items, W)
        if V + 1 <= 4000000:
            return dp_val(items, W, V)
        return pareto(items, W)
    if V + 1 <= 4000000:
        return dp_val(items, W, V)
    if c_mitm is not None:
        return mitm(items, W)
    if W + 1 <= 4000000:
        return dp_cap(items, W)
    return pareto(items, W)


def main():
    names = sorted(os.listdir('/input'))
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    out = []
    if nums:
        t = nums[0]
        p = 1
        total = len(nums)
        for _ in range(t):
            if p + 1 >= total:
                break
            n = nums[p]
            W = nums[p + 1]
            p += 2
            if n == 0 or W == 0:
                p += 2 * n
                out.append('0')
                continue
            items = []
            tot_w = 0
            tot_v = 0
            for _ in range(n):
                w = nums[p]
                v = nums[p + 1]
                p += 2
                if w <= W and v:
                    items.append((w, v))
                    tot_w += w
                    tot_v += v
            if not items:
                out.append('0')
            elif tot_w <= W:
                out.append(str(tot_v))
            else:
                out.append(str(solve_case(items, W)))
    base = name[:-3] if name.endswith('.in') else name
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + base + '.out', 'wb') as f:
        f.write(('\n'.join(out) + '\n').encode())


if __name__ == '__main__':
    main()
