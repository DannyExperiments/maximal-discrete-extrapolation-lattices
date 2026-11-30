"""Finite exact checks of norm arithmetic and -7 descent within a box."""
from itertools import product

ZERO, ONE, B = (0, 0), (1, 0), (0, 1)
A = (1, -1)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def neg(x):
    return -x[0], -x[1]


def mul(x, y):
    m, n = x
    r, s = y
    return m*r - 2*n*s, m*s + n*r + n*s


def norm(x):
    m, n = x
    return m*m + m*n + 2*n*n


box = list(product(range(-8, 9), repeat=2))
translations = list(product(range(-20, 21), repeat=2))
assert {x for x in box if norm(x) < 4} == {ZERO, ONE, neg(ONE), A, neg(A), B, neg(B)}
assert add(A, mul(B, B)) == neg(ONE)
assert {((1+v-w)**2 - 4*v) for v, w in product((1, 2), repeat=2)} == {-3, -4, -7}
count = 0
for z in box:
    if norm(z) < 4:
        continue
    for t in translations:
        x = add(z, mul(B, t))
        y = add(z, neg(mul(A, t)))
        if max(norm(x), norm(y)) < norm(z):
            assert add(mul(A, x), mul(B, y)) == z
            count += 1
            break
    else:
        raise AssertionError(f"No descending inputs found at {z}")
print(f"{count} exact descending witnesses, all norm cases, and base elements checked.")
