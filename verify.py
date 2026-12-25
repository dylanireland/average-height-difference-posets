# verify.py: checks for the paper on pairs of nearly equal average height in a partial order (Dylan Ireland, December 2026).
# Python 3.8 or later, no packages. The last line is CONFIRMED, or the program stops with an error.
#
# Part 1: every partial order with at most 6 elements, all linear extensions written down: the inequalities of Section 2 and Theorem 1.1(i).
# Part 2: the numbers in the proof of Lemma 3.2, with fractions.
# Part 3: two disjoint chains: the formulas of Section 4, pairs of equal average height, and pairs with probability below 1/e.
import sys
from fractions import Fraction as F
from math import exp, log

BOUND = F(495, 1000)                                    # the height difference in the theorem
E_LOW, E_HIGH = F(36787944117, 10 ** 11), F(36787944118, 10 ** 11)      # E_LOW < 1/e < E_HIGH


def check_e():
    """partial sums of the alternating series for 1/e enclose it"""
    total, term = F(0), F(1)
    for i in range(20):
        total += term
        term *= F(-1, i + 1)
    assert E_LOW < total - abs(term) and total + abs(term) < E_HIGH


# ---------------------------------------------------------------------------------------------------------------- part 1
def orders(n):
    """all partial orders on 0,...,n-1 in which i < j holds for the numbers whenever i lies below j; below[j] is the set under j"""
    def extend(below):
        k = len(below)
        if k == n:
            yield below
            return
        for mask in range(1 << k):
            s = frozenset(i for i in range(k) if mask >> i & 1)
            if all(below[i] <= s for i in s):
                yield from extend(below + [s])
    yield from extend([])


def linear_extensions(below):
    n, word, used = len(below), [], set()

    def go():
        if len(word) == n:
            yield tuple(word)
            return
        for v in range(n):
            if v not in used and below[v] <= used:
                word.append(v)
                used.add(v)
                yield from go()
                word.pop()
                used.remove(v)
    yield from go()


def test_pair(count, total, n):
    """count[k] = number of linear extensions with f(y) - f(x) = k"""
    g = lambda k: F(count.get(k, 0), total)
    u = g(1)
    assert u == g(-1) > 0                                                                      # Lemma 2.1 (a)
    assert g(2) + g(-2) <= 2 * u                                                               # (b)
    for s in (1, -1):
        for i in range(2, n + 1):
            assert g(s * i) ** 2 >= g(s * (i - 1)) * g(s * (i + 1))                            # (c)
            assert g(s * i) > 0 or g(s * (i + 1)) == 0
            assert g(s * i) <= g(s * (i - 1)) + g(s * (i + 1))                                 # Lemma 2.2
    p = sum(g(k) for k in count if k < 0)
    d = sum(k * g(k) for k in count)
    t = p / u
    r = 1 + 1 / t
    assert t >= 1
    for k in range(1, n + 3):                                                                  # Lemma 2.3
        first = k - p * t * r ** k
        assert d > first or (d == first and t == 1)
        if k >= 2:
            second = first + (1 - p * r ** (k - 2) * (1 + 2 / t)) / 2
            assert d > second or (d == second and t == 1)
    if d <= BOUND:                                                                             # Theorem 1.1 (i)
        assert p > E_HIGH
    return d, p


def part1(top):
    posets = pairs = close = 0
    least = None
    for n in range(2, top + 1):
        for below in orders(n):
            posets += 1
            words = list(linear_extensions(below))
            place = [[0] * n for _ in words]
            for w, row in zip(words, place):
                for i, v in enumerate(w):
                    row[v] = i
            for y in range(n):
                for x in range(n):
                    if x == y or x in below[y] or y in below[x]:
                        continue
                    count = {}
                    for row in place:
                        k = row[y] - row[x]
                        count[k] = count.get(k, 0) + 1
                    d, p = test_pair(count, len(words), n)
                    pairs += 1
                    close += 0 <= d <= BOUND
                    if p < E_LOW and (least is None or d < least[0]):
                        least = (d, p, n)
    print('part 1: %d partial orders with at most %d elements, %d ordered pairs, %d of them with a difference from 0 to %s' % (posets, top, pairs, close, BOUND))
    print('        smallest difference with a probability below 1/e: %s, with probability %s and %d elements' % least)
    assert least[0] > F(1, 2)


# ---------------------------------------------------------------------------------------------------------------- part 2
def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return c


def sub(a, b):
    n = max(len(a), len(b))
    c = [(a[i] if i < len(a) else F(0)) - (b[i] if i < len(b) else F(0)) for i in range(n)]
    while c and c[-1] == 0:
        c.pop()
    return c


def value(a, s):
    r = F(0)
    for x in reversed(a):
        r = r * s + x
    return r


def part2():
    # c_n = integral over [0,1] of x(1-x)(2-x)...(n-1-x)/n!
    c, poly, fact = [], [F(0), F(1)], 1
    for n in range(1, 13):
        fact *= n
        if n >= 2:
            poly = mul(poly, [F(n - 1), F(-1)])
        c.append(sum(x / (i + 1) for i, x in enumerate(poly)) / fact)
    assert c[:4] == [F(1, 2), F(1, 12), F(1, 24), F(19, 720)] and all(0 < b < a for a, b in zip(c, c[1:]))
    mu = [F(1, 2), F(1, 12), F(1, 24), F(19, 360)]
    Q = [F(11, 24), F(-229, 360), F(17, 24), F(-197, 180), F(-1, 48), F(-19, 720)]
    R = [F(11, 24), F(-169, 360), F(-5, 24), F(61, 90), F(-1, 48), F(-739, 720)]
    line = [F(1, 2), F(-1, 12)]
    left = sub([F(1), F(0), F(1), F(-1, 2), F(1), F(-1)], mul([F(1), F(0), F(1), F(0), F(1, 2)], mu))
    assert left == line + Q
    left = sub([F(1), F(0), F(0), F(-1, 2), F(0), F(2, 3), F(0), F(-1)], mul([F(1), F(0), F(-1), F(0), F(1, 2)], mu))
    assert left == line + R
    # Q and R decrease on [0,1/2]
    assert F(-229, 360) + F(17, 12) ** 2 / (4 * F(197, 60)) < 0 and F(-169, 360) + F(1, 2) * (F(61, 60) - F(5, 12)) < 0
    C = lambda s: 1 / (12 * s) - 1 / (200 * s * s)
    s = [F(12, 100), F(2, 10), F(3, 10), F(4, 10), F(5, 10)]
    top = C(s[0])
    assert top == F(25, 72) and top > C(s[1]) > C(s[2]) > C(s[3])
    assert value(Q, s[1]) > top and value(Q, s[2]) > C(s[1]) and value(Q, s[3]) > C(s[2]) and value(Q, s[4]) > C(s[3])
    assert value(R, s[1]) > top and value(R, s[2]) > C(s[1]) and value(R, s[4]) > C(s[2])
    print('part 2: Q at 0.2, 0.3, 0.4, 0.5:', ' '.join('%.4f' % value(Q, x) for x in s[1:]), ' R:', ' '.join('%.4f' % value(R, x) for x in s[1:]), ' C at 0.12 and there:', ' '.join('%.4f' % C(x) for x in s))
    # the two functions of the lemma themselves, and the chain of points (floating point)
    worst = [9, 9]
    for i in range(1, 5001):
        x = i / 10000
        if x < 0.002:
            continue
        ell = -log(1 - x)
        alpha, beta = (1 - log(1 - x * x)) / ell, (1 - log(1 + x * x)) / ell
        assert 0 < alpha - beta < 1
        e1, e2 = alpha - 1 / (x * (1 + x)), beta + 1 - 1 / (x * (1 + x * x))
        low = 0.5 - x / 12
        assert e1 >= low + x * x * float(value(Q, F(i, 10000))) - 1e-9 and e2 >= low + x * x * float(value(R, F(i, 10000))) - 1e-9
        worst = [min(worst[0], e1), min(worst[1], e2)]
    print('        smallest values of the two functions on a grid: %.5f and %.5f' % tuple(worst))
    assert min(worst) > 0.4956


# ---------------------------------------------------------------------------------------------------------------- part 3
def chains(a, b, m):
    """difference of the average heights and probability for the first element of the first chain and the m-th one of the second"""
    p = F(1)
    for i in range(m):
        p *= F(b - i, a + b - i)
    return (a + b + 1) * (F(m, b + 1) - F(1, a + 1)), p


def part3():
    n = 0
    for a in range(1, 6):
        for b in range(1, 6):
            below = [frozenset(range(i)) for i in range(a)] + [frozenset(range(a, a + j)) for j in range(b)]
            words = list(linear_extensions(below))
            for m in range(1, b + 1):
                x, y = 0, a + m - 1
                d = F(sum(w.index(y) - w.index(x) for w in words), len(words))
                p = F(sum(w.index(y) < w.index(x) for w in words), len(words))
                assert (d, p) == chains(a, b, m)
                n += 1
    last = None
    for m in (1, 2, 5, 10, 30, 100, 300):
        a = 1000 * m * m
        d, p = chains(a, m * (a + 1) - 1, m)
        assert d == 0 and p > E_HIGH and abs(float(p) - (1 + 1 / m) ** -m) < 1e-3 and (last is None or p < last)
        last = p
    print('part 3: formulas for two chains right in %d cases; equal heights and m = 300: probability %.6f, 1/e = %.6f' % (n, float(last), exp(-1)))
    # the partial order with seven elements in the introduction: a,b,c,d,e,x,y = 0,...,6
    below = [set(), set(), {0}, {0}, {0, 1, 2}, {0, 1, 2, 3}, {0, 1, 2, 3, 4}]
    words = list(linear_extensions(below))
    d, p = F(sum(w.index(6) - w.index(5) for w in words), len(words)), F(sum(w.index(6) < w.index(5) for w in words), len(words))
    assert len(words) == 30 and d == F(8, 15) and p == F(11, 30) < E_LOW
    print('        seven elements: %d linear extensions, difference %s, probability %s' % (len(words), d, p))
    for h, a, b, m in EXAMPLES:
        d, p = chains(a, b, m)
        assert F(1, 2) < d < h and p < E_LOW
        print('        chains with %d and %d elements, m = %d: difference %.5f, probability 1/e - %.2e' % (a, b, m, float(d), float(E_LOW - p)))


EXAMPLES = [(F(6, 10), 399, 4579, 12), (F(55, 100), 799, 23579, 30), (F(51, 100), 199999, 39898999, 200)]

if __name__ == '__main__':
    check_e()
    part1(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
    part2()
    part3()
    print('CONFIRMED')
