#!/usr/bin/env python3
"""Finite checks for section 17. Run with python3 -I -B verify_diamond.py.

Only the standard library is used. No input files, randomness or network.
The fifteen direction words transcribe the paths of Brisbourne's Figure 3
in a different representation from the coordinate lists in the appendix.
Mack Grenfell directed this work. OpenAI Codex wrote this check, 22 Dec 2026.
"""
from collections import Counter
from itertools import combinations, product
from math import comb


def check(ok, context):
    if not ok:
        raise AssertionError(context)


def bond(a, b):
    return tuple(sorted((a, b)))


def shift(v, delta):
    return v[0] + delta[0], v[1] + delta[1]


def links(walk):
    return {bond(a, b) for a, b in zip(walk, walk[1:])}


def components(vertices, edges, marked):
    """Equivalence classes on marked vertices, including isolated marks."""
    parent = {v: v for v in vertices}

    def root(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for a, b in edges:
        parent[root(a)] = root(b)
    blocks = {}
    for v in marked:
        blocks.setdefault(root(v), set()).add(v)
    return {frozenset(c) for c in blocks.values()}


U, V, W, Z = (4, -1), (5, -1), (4, 0), (5, 0)  # Z denotes w'
SIDES = links([U, V, Z, W, U])
CUT = links([V, U, W])
CAPS = links([(5, 1), Z, (6, 0)])
FREE = links([(3, 0), W, (4, 1)])
DIR = dict(N=(0, 1), E=(1, 0), S=(0, -1), W=(-1, 0))


def ball(r):
    return {(s, t) for s in range(9) for t in range(-4, 5)
            if abs(s - 4) + abs(t) <= r}


def diamond():
    # Construct by Manhattan distance, then check one bond per rotated cell.
    inside, vertices = ball(3), ball(4)
    edges = {bond(a, b) for a, b in combinations(vertices, 2)
             if abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1}
    check((len(inside), len(vertices), len(edges)) == (25, 41, 64), "counts")
    cells = Counter()
    for e in edges:
        check(inside.intersection(e), ("boundary edge", e))
        (r, d), (h, j) = [(s+t, s-t) for s, t in e]
        check(abs(h-r) == abs(j-d) == 1, ("diagonal", e))
        cells[min(r, h), min(d, j)] += 1
    check(cells == Counter(product(range(8), repeat=2)), "cell tiling")
    check(SIDES | CAPS | FREE <= edges and len(SIDES | CAPS) == 6, "pattern")
    check(all(set(e) <= inside for e in SIDES | CAPS), "separation")
    # List terminals in four successive quarter turns around W.
    t = [(0, 0), (1, 1), (2, 2), (3, 3)]
    for _ in range(3):
        t.extend([(4+y, 4-x) for x, y in t[-4:]])
    check(len(t) == 16 and set(t) == vertices - inside, "terminal order")
    common = []
    for a, b in zip(t, t[1:]):
        h, = [v for v in inside if bond(a, v) in edges and bond(b, v) in edges]
        common.append(h)
    return vertices, edges, t, common


# A port is a point at one quarter of a face diagonal from its primal
# vertex, in coordinates scaled by four. A state at an edge midpoint
# acts on diagonal directions. The same point at two midpoints is a
# single strand. This does not require a list of corner pairs per edge.
OFFSETS = tuple(product((-1, 1), repeat=2))


def switches(e, state):
    (s, t), (h, j) = e
    centre = (2*(s+h), 2*(t+j))
    horizontal = t == j
    ports = {d: shift(centre, d) for d in OFFSETS}
    if state == "J":
        return set(ports.values()), set(combinations(ports.values(), 2))
    check(state in "ABX", state)
    flip_x = state == "X" or (state == "B") == horizontal
    flip_y = state == "X" or (state == "A") == horizontal
    pairs = {bond(v, ports[-i if flip_x else i, -j if flip_y else j])
             for (i, j), v in ports.items()}
    check(len(pairs) == 2 and all(a != b for a, b in pairs), ("switch", e))
    return set(ports.values()), pairs


def boundary(states):
    degree, joined = Counter(), set()
    for e, state in states.items():
        ports, pairs = switches(e, state)
        degree.update(ports)
        joined.update(pairs)
    check(max(degree.values()) <= 2, "port incidence")
    return components(degree, joined, [v for v in degree if degree[v] == 1])


def before_after(exterior):
    original = {e: "X" for e in SIDES}
    original.update(exterior)
    fired = original.copy()
    fired.update({e: "A" for e in CUT})
    return boundary(original), boundary(fired)


def check_switches():
    # Three exposed pairs on the square, plus the pairs at the two far ends.
    # The literal coordinates are quarter-grid positions, independent of tracing.
    target = {frozenset(pair) for pair in (
        ((17, -5), (15, -3)), ((19, -5), (15, -1)), ((21, -3), (17, 1)),
        ((19, 3), (21, 3)), ((23, -1), (23, 1)))}
    before, after = before_after({e: "A" for e in CAPS})
    check(before == target == after, ("boundary", before, after))
    for chosen in combinations(sorted(CAPS | FREE), 2):
        a, b = before_after({e: "A" for e in chosen})
        check((a == b) == (set(chosen) == CAPS), ("cap choice", chosen))
    for word in product("ABXJ", repeat=2):
        exterior = {e: "A" for e in CAPS}
        exterior.update(zip(sorted(FREE), word))
        a, b = before_after(exterior)
        check(a == b, ("free states", word))
    print("Six-edge substitution: 5 pairs, 6 cap choices, 16 extensions at w OK")


def check_arrows():
    # Medial coordinates (i,j)=(s+t-1/2,s-t-1/2) of a midpoint (s,t).
    seen = set()
    for e in diamond()[1]:
        (x, y), (z, t) = e
        c, d = 2*(x+z), 2*(y+t)
        i, j = (c+d-2)//4, (c-d-2)//4
        seen.add((i % 2, j % 2))
        outgoing = {(1 if j % 2 == 0 else -1, 0), (0, -1 if i % 2 == 0 else 1)}
        for state in "AX":
            for pair in switches(e, state)[1]:
                dirs = {((a-c+b-d)//2, (a-c-b+d)//2) for a, b in pair}
                check(len(dirs & outgoing) == 1, ("Manhattan arrows", e, state))
                check((len({abs(a) for a, b in dirs}) == 1) == (state == "X"),
                      ("straight or turn", e, state))
    check(len(seen) == 4, "medial parity classes")
    print("Manhattan turns and straight passages: all 4 parity classes OK")


U_WORDS = (
    "WNWWW", "WNNWW", "WNNNW", "WNNNN", "WNNNENN",
    "WNNNENE", "WNNNEEE", "WNNEEEE", "WNNEEESEE", "WNNEEESSE",
    "SEE", "SES", "SSS", "SSW", "SWW",
)


def trace(start, word):
    path = [start]
    for direction in word:
        path.append(shift(path[-1], DIR[direction]))
    return path


def witness(k, t, h):
    arm = trace(U, U_WORDS[k-1])
    word = ("ESE" if k <= 9 else "ESS" if k == 10 else
            "ESENNWWWWSS" if k <= 14 else "ESENNWWWWSWS")
    stem = trace(W, word)
    rim = [t[k]]
    for j in range(k, 15):
        rim.extend((h[j], t[j+1]))
    return arm, stem, rim


def partition(t, i):
    return {frozenset([v]) for v in t[:i]} | {frozenset(t[i:])}


def check_witnesses():
    vertices, edges, t, h = diamond()
    print("Diamond: 25 interior vertices, 16 terminals, 64 cells and bonds OK")
    print(" k   open   h-indices on arm    partition step")
    seen = set()
    for k in range(1, 16):
        arm, stem, rim = witness(k, t, h)
        check(arm[-1] == t[k-1] and set(t) & set(arm) == {t[k-1]}, ("arm", k))
        check(stem[-1] in rim and set(t) & set(stem+rim) == set(t[k:]), ("stem", k))
        check(not set(arm).intersection(stem+rim), ("overlap", k))
        indices = [i for i, v in enumerate(h, 1) if v in arm]
        check(max(indices) <= k, ("rim index", k))
        fired = links(arm) | links(stem) | links(rim)
        original = fired | CUT
        check(original <= edges and SIDES <= original and not original & CAPS,
              ("six-edge pattern", k))
        check(not original & FREE, ("extra restrictions in Figure 3", k))
        check(original - CUT == fired, ("deleted edges", k))
        check(components(vertices, original, t) == partition(t, k-1), ("before", k))
        check(components(vertices, fired, t) == partition(t, k), ("after", k))
        seen.add(frozenset(original))
        print(f"{k:2}   {len(original):4}   {str(indices):18}  {k-1:2} -> {k:2}")
    check(len(seen) == 15, "distinct edge sets")


def check_comparison():
    # A coarsening-closed event restricts to a nonincreasing 0/1 word.
    # Enumerate all such words, including both constant ones.
    rows = []
    for ones in range(17):
        values = [1]*ones + [0]*(16-ones)
        losses = [i for i in range(1, 16) if values[i-1] > values[i]]
        if 0 < ones < 16:
            check(losses == [ones], ("upper set", ones))
            rows.extend(losses)
        else:
            check(not losses, "constant event")
    check(rows == list(range(1, 16)), "chain coverage")

    # Exponents of (x,p) in (x/p)^4 p^4. On the indicated parameter
    # range both factors are probabilities. Each fair subset has mass 2^-64.
    n = len(diamond()[1])
    powers = tuple(len(SIDES)*a + b for a, b in zip((1, -1), (0, 4)))
    check(powers == (4, 0) and n * (1 << n) == 1 << 70, "loss vs. error")
    # For d=p-1/2, n*d - [1-(1-d)^n] =
    # d^2 sum_{j=0}^{n-2} (n-1-j)(1-d)^j. Verify as integer polynomials.
    # The right hand side is nonnegative throughout [0,1].
    lhs = [0, 0] + [(-1)**i * comb(n, i) for i in range(2, n+1)]
    rhs = [0]*(n+1)
    for j in range(n-1):
        for i in range(j+1):
            rhs[i+2] += (n-1-j) * (-1)**i * comb(j, i)
    check(lhs == rhs, "union-bound polynomial")
    print("17 chain restrictions, thinning exponents, degree-64 bound and 2^-70 OK")


if __name__ == "__main__":
    check_switches()
    check_arrows()
    check_witnesses()
    check_comparison()
