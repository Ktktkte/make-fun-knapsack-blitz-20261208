"""Exact 0/1 knapsack solver.

Reads one batch from /input/<id>.in and writes answers to /output/<id>.out.
Standard input is closed and standard output is not read, so everything
goes through those files. Python 3.13, standard library only.

Per case the cheapest exact method is chosen:
  * every usable item fits          -> their total value
  * n * W small                      -> DP over capacities
  * n * total value small            -> DP over values
  * n <= 30                          -> meet in the middle
Every case meets at least one of those bounds, so the answer is always
exactly optimal. No randomness, no time dependence: deterministic output.
"""

import os
from bisect import bisect_right


def solve_one(n, W, items):
    """items: list of (weight, value). Return the max total value."""
    # Drop items that can never be used, and items worth nothing.
    usable = [(w, v) for (w, v) in items if w <= W and v > 0]
    if not usable:
        return 0
    total_w = 0
    total_v = 0
    for w, v in usable:
        total_w += w
        total_v += v
    if total_w <= W:
        return total_v

    n = len(usable)

    # NOTE: no "dominance" pruning here. Dropping an item just because
    # another is lighter and at least as valuable is WRONG for 0/1
    # knapsack: the optimal set can hold both (e.g. (4,40) and (6,30)
    # with W=10 give 70 together, 40 without the second). Only the
    # safe drops above (weight > W, value 0) are applied.

    cost_cap = n * W if W <= 2_000_000 else None
    cost_val = n * total_v if total_v <= 2_000_000 else None

    # Meet in the middle is cheap for small n even when a DP also fits:
    # 2^(n/2) subset pairs beat a million-cell DP for n <= 30.
    if n <= 30:
        mitm_cost = (1 << (n // 2 + 1)) * n
        cheapest_dp = None
        if cost_cap is not None:
            cheapest_dp = cost_cap
        if cost_val is not None and (cheapest_dp is None or cost_val < cheapest_dp):
            cheapest_dp = cost_val
        if cheapest_dp is None or mitm_cost < cheapest_dp:
            return _meet_in_middle(W, usable)

    if cost_cap is not None and (cost_val is None or cost_cap <= cost_val):
        return _dp_capacity(W, usable)
    if cost_val is not None:
        return _dp_value(W, usable, total_v)
    # Neither DP fits: n must be <= 30 (bound 3), meet in the middle.
    return _meet_in_middle(W, usable)


def _dp_capacity(W, items):
    # List-comprehension sweep: the right-hand side is built from the old
    # dp before the slice is assigned, so each item is used at most once.
    # dp[c] = max(dp[c], dp[c - w] + v) for c >= w.
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [a if a >= b + v else b + v
                  for a, b in zip(dp[w:], dp)]
    return dp[W]


def _dp_value(W, items, total_v):
    # dp[val] = minimum weight achieving exactly value val (INF if impossible).
    # Same comprehension trick: dp[val] = min(dp[val], dp[val - v] + w).
    INF = 10 ** 30
    dp = [INF] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w
                  for a, b in zip(dp[v:], dp)]
    best = 0
    for val in range(total_v, -1, -1):
        if dp[val] <= W:
            best = val
            break
    return best


def _subsets(items, W):
    """All Pareto-optimal (weight, value) pairs of a half, sorted by weight."""
    pairs = [(0, 0)]
    for w, v in items:
        new = []
        for pw, pv in pairs:
            nw = pw + w
            if nw <= W:
                new.append((nw, pv + v))
        pairs.extend(new)
        # prune: sort by weight, keep strictly increasing values
        pairs.sort()
        kept = []
        best = -1
        for pw, pv in pairs:
            if pv > best:
                kept.append((pw, pv))
                best = pv
        pairs = kept
    return pairs


def _meet_in_middle(W, items):
    half = len(items) // 2
    left = _subsets(items[:half], W)
    right = _subsets(items[half:], W)
    r_weights = [w for w, _ in right]
    r_values = [v for _, v in right]
    best = 0
    for w, v in left:
        i = bisect_right(r_weights, W - w) - 1
        if i >= 0:
            tot = v + r_values[i]
            if tot > best:
                best = tot
    return best


def main():
    in_dir = "/input"
    out_dir = "/output"
    names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    names.sort()
    in_name = names[0]
    case_id = in_name[:-3]
    with open(os.path.join(in_dir, in_name), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    answers = []
    for _ in range(t):
        n = nums[pos]
        W = nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n):
            items.append((nums[pos], nums[pos + 1]))
            pos += 2
        answers.append(str(solve_one(n, W, items)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as fh:
        fh.write("\n".join(answers))
        fh.write("\n")


if __name__ == "__main__":
    main()
