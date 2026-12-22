"""Exhaustive sanity checks for the reconstructed model, using integers only.

Directions are E,N,W,S. A state pairs directions by XOR 1,2,3 or joins all (0).
Each case below is independent of the asymptotic proof.
"""
from itertools import product
from collections import Counter

def odd_cut():
    # 2 columns of circumference 3, one dangling edge at each terminal per row.
    # Trace every left terminal until a terminal is hit.
    for config in product((1, 2, 3), repeat=6):
        through = 0
        for y in range(3):
            x, d = 0, 2
            seen = set()
            while x in (0, 1):
                assert (x, y, d) not in seen
                seen.add((x, y, d))
                exit_dir = d ^ config[3*x+y]
                x += (1, 0, -1, 0)[exit_dir]
                y = (y + (0, 1, 0, -1)[exit_dir]) % 3
                d = exit_dir ^ 2
            through += x == 2
        assert through in (1, 3)

def returns():
    # Two incoming ports on each successive pair of rows must return left.
    for height in range(2, 102, 2):
        for row in range(height):
            turn = 3 if row % 2 == 0 else 1
            out = 2 ^ turn
            adjacent = row + (1 if out == 1 else -1)
            assert 0 <= adjacent < height
            assert ((out ^ 2) ^ (3 if adjacent % 2 == 0 else 1)) == 2

def trace(c):
    # B2, with the 3 x 3 interior encoded in row-major order.
    stack = [(4, i) for i in range(4)]
    seen = set()
    while stack:
        v, port = stack.pop()
        if (v,port) in seen:
            continue
        seen.add((v,port))
        for out in (range(4) if c[v] == 0 else (port ^ c[v],)):
            x = v%3 + (1,0,-1,0)[out]
            y = v//3 + (0,1,0,-1)[out]
            if not (0 <= x < 3 and 0 <= y < 3):
                return True
            stack.append((3*y+x, out ^ 2))
    return False

def arm():
    # Compare direct tracing and union of port blocks on a finite box.
    parent = list(range(37))
    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    def join(a,b):
        parent[root(a)] = root(b)
    for v in range(9):
        for d in range(4):
            x = v%3 + (1,0,-1,0)[d]
            y = v//3 + (0,1,0,-1)[d]
            join(4*v+d, 4*(3*y+x)+(d ^ 2) if 0 <= x < 3 and 0 <= y < 3 else 36)
    base = parent.copy()
    counts = Counter()
    outcomes = bytearray(4**9)
    for i, c in enumerate(product(range(4), repeat=9)):
        parent[:] = base
        for v, state in enumerate(c):
            j = 4*v
            if state:
                join(j, j+state)
                join(j+(1 if state != 1 else 2), j+((1 if state != 1 else 2) ^ state))
            else:
                for k in range(1,4):
                    join(j, j+k)
        hit = any(root(16+d)==root(36) for d in range(4))
        assert hit == trace(c)
        outcomes[i] = hit
        if hit:
            counts[tuple(c.count(j) for j in range(4))] += 1
            for j, state in enumerate(c):
                assert outcomes[i - state*4**(8-j)]
    # f_2 and its p derivative under a selection of rational matching laws.
    for weights in ((1,1,1),(2,0,1),(7,1,3),(1,0,0),(0,1,0),(1,0,1)):
        w = sum(weights)
        for a in range(1,20):
            den = (20*w)**9
            num = diff = 0
            for (j,l,m,r),count in counts.items():
                mass = count*(a*w)**j*(20-a)**(9-j)*weights[0]**l*weights[1]**m*weights[2]**r
                num += mass
                diff += mass*(j*20-9*a)
            # f2' = 20 diff / (den a (20-a)), H2=2.
            assert num*5 >= den and 2*den*diff >= a*num*(den-num)
    return sum(outcomes)

if __name__ == '__main__':
    odd_cut()
    returns()
    print('Odd cut passed for 729 matchings. Return barrier passed for 50 even heights.')
    print('B2 escape count:',arm(),'of',4**9)
    print('Agreement, monotonicity and 114 rational parameter checks passed.')
