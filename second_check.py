# second_check.py: second check for the paper on pairs of nearly equal average height (Dylan Ireland, December 2026).
# It shares no code with verify.py and uses other methods. Python 3.8 or later, no packages. The last line is CONFIRMED.
#
# 1. Random partial orders with 7 and 8 elements: the lemmas of Section 2 and Theorem 1.1(i). The linear extensions are found by exchanging
#    neighbors, starting from one of them.
# 2. The lower bound of Section 3 from the other side: for p = 1/e and every t the sequence of Kahn and Saks with the smallest mean
#    ("packed sequence") is built step by step, and its mean is compared with the functions L_k and M_k of the paper.
# 3. Two chains: average heights and probabilities by a recursion over the numbers of elements already placed.
# 4. The remarks in Section 5.
import math
import random


def random_order(n, density, rng):
    less = [[i < j and rng.random() < density for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            if less[i][k]:
                for j in range(n):
                    less[i][j] = less[i][j] or less[k][j]
    return less


def all_extensions(less, limit):
    start = tuple(range(len(less)))
    seen, todo = {start}, [start]
    while todo:
        w = todo.pop()
        for i in range(len(w) - 1):
            if not less[w[i]][w[i + 1]]:
                v = w[:i] + (w[i + 1], w[i]) + w[i + 2:]
                if v not in seen:
                    if len(seen) >= limit:
                        return None
                    seen.add(v)
                    todo.append(v)
    return seen


def orders(number):
    rng = random.Random(1999)
    done = pairs = close = 0
    while done < number:
        n = rng.choice((7, 8))
        less = random_order(n, rng.choice((0.2, 0.3, 0.45, 0.6)), rng)
        ext = all_extensions(less, 3000)
        if ext is None or len(ext) == 1:
            continue
        done += 1
        pos = [[w.index(v) for v in range(n)] for w in ext]
        for x in range(n):
            for y in range(n):
                if x == y or less[x][y] or less[y][x]:
                    continue
                N = [0] * (2 * n + 5)                       # N[c + k]: difference k
                c = n + 2
                for q in pos:
                    N[c + q[y] - q[x]] += 1
                assert N[c] == 0 and N[c + 1] == N[c - 1] > 0 and N[c + 2] + N[c - 2] <= 2 * N[c + 1]
                for k in range(2, n + 1):
                    for s in (1, -1):
                        a, b, d = N[c + s * (k - 1)], N[c + s * k], N[c + s * (k + 1)]
                        assert b * b >= a * d and b <= a + d and (b > 0 or d == 0)
                total, mean, early = len(ext), sum((i - c) * v for i, v in enumerate(N)), sum(N[:c])
                pairs += 1
                p, t = early / total, early / N[c + 1]                            # the two lower bounds for the mean (Lemma 2.3)
                r = 1 + 1 / t
                for k in range(1, n + 3):
                    low = k - p * t * r ** k
                    if k >= 2:
                        low = max(low, low + (1 - p * r ** (k - 2) * (1 + 2 / t)) / 2)
                    assert t >= 1 and mean / total > low - 1e-9
                if 1000 * mean <= 495 * total:
                    close += 1
                    assert early * math.e > total * (1 + 1e-12)
    print('1: %d random partial orders, %d ordered pairs, %d with a height difference of at most 0.495' % (done, pairs, close))


def packed_mean(p, eps):
    """mean of the sequence that begins with a_1 = b_1 = p eps, falls by the factor 1 - eps on the negative side, and on the positive side grows by
    1 + eps as long as the rest of the probability permits a_(j+2) >= a_(j+1) - a_j; then the rest is placed as far to the left as possible"""
    a, rest, j = p * eps, 1 - p, 1
    rest -= a
    mean = a - p / eps
    while rest >= (1 + 2 * eps) * a:
        a *= 1 + eps
        rest -= a
        j += 1
        mean += j * a
    if rest <= a:
        return mean + (j + 1) * rest
    return mean + (j + 1) * (rest + a) / 2 + (j + 2) * (rest - a) / 2


def lower_bound(steps):
    p = math.exp(-1)
    best, best_first = (9, 0), (9, 0)
    for i in range(steps + 1):
        t = 1 + 59 * (i / steps) ** 2
        r = 1 + 1 / t
        first = second = -9
        for k in range(2, int(t) + 6):
            L = k - p * t * r ** k
            first = max(first, L)
            second = max(second, L + (1 - p * r ** (k - 2) * (1 + 2 / t)) / 2)
        m = packed_mean(p, 1 / t)
        assert abs(m - max(first, second)) < 1e-9
        best, best_first = min(best, (m, t)), min(best_first, (first, t))
    print('2: smallest mean of a packed sequence with p = 1/e and 1 <= t <= 60: %.6f at t = %.3f; from the first bound alone %.6f at t = %.3f' % (best + best_first))
    assert best[0] > 0.4956 and -1e-9 < best_first[0] - (2 - 1 / (math.sqrt(math.e) - 1)) < 1e-5


def two_chains(a, b, m):
    """mean difference and probability for the first element x of the chain with a and the m-th element y of the chain with b elements"""
    ways = [[1] * (b + 1) for _ in range(a + 1)]             # ways[i][j]: words with i letters of the first and j of the second kind
    for i in range(1, a + 1):
        for j in range(1, b + 1):
            ways[i][j] = ways[i - 1][j] + ways[i][j - 1]
    total = ways[a][b]
    hx = sum((j + 1) * ways[a - 1][b - j] for j in range(b + 1))                       # j letters of the second kind before x
    hy = sum((i + m) * ways[i][m - 1] * ways[a - i][b - m] for i in range(a + 1))      # i letters of the first kind before y
    early = ways[a][b - m]                                                             # the first m letters are of the second kind
    return hx, hy, early, total


def chains():
    n = 0
    for a in range(1, 13):
        for b in range(1, 13):
            for m in range(1, b + 1):
                hx, hy, early, total = two_chains(a, b, m)
                assert hx * (a + 1) == (a + b + 1) * total and hy * (b + 1) == m * (a + b + 1) * total
                num = den = 1
                for i in range(m):
                    num, den = num * (b - i), den * (a + b - i)
                assert early * den == num * total
                n += 1
    shares = []
    for m in (1, 2, 4, 8, 12):
        a = 15 * m
        hx, hy, early, total = two_chains(a, m * (a + 1) - 1, m)
        assert hx == hy and early * math.e > total
        shares.append(early / total)
    assert shares == sorted(shares, reverse=True)
    print('3: %d cases of two chains; equal average heights and probabilities %s' % (n, ' '.join('%.4f' % s for s in shares)))


def remarks():
    tau = 1 / (math.sqrt(math.e) - 1)
    u = 1 / (math.e * tau)
    neg = [u * (1 - 1 / tau) ** i for i in range(200)]
    g1, g2 = u, u * (1 + 1 / tau)
    assert abs(sum(neg) - 1 / math.e) < 1e-12 and abs(sum(neg) + g1 + g2 - 1) < 1e-12 and abs(g2 + neg[1] - 2 * u) < 1e-12
    assert abs(g1 + 2 * g2 - sum((i + 1) * x for i, x in enumerate(neg)) - (2 - tau)) < 1e-12
    for i in range(1, 20001):
        v = i / 1000
        assert 2 * v * (1 + v) / (2 + 3 * v) > math.log1p(v)
    print('4: a sequence with p = 1/e and mean %.6f satisfies Lemma 2.1; the inequality for two long chains holds on the grid' % (2 - tau))


if __name__ == '__main__':
    orders(250)
    lower_bound(20000)
    chains()
    remarks()
    print('CONFIRMED')
