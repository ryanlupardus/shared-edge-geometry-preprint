"""Verify the archived compatibility frontiers with outward integer bounds."""

import argparse
import csv
from fractions import Fraction
from functools import cache
from math import factorial
from pathlib import Path


BASE = 10**26
FACT = [factorial(2 * k) for k in range(18)]
HERE = Path(__file__).resolve().parent


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def ceil(numerator, denominator):
    return -(-numerator // denominator)


def atan_bounds(q):
    """Alternating series after odd and even partial sums."""
    high = sum(Fraction((-1) ** k, (2 * k + 1) * q ** (2 * k + 1)) for k in range(25))
    return high - Fraction(1, 51 * q**51), high


def pi_bounds():
    l5, h5 = atan_bounds(5)
    l239, h239 = atan_bounds(239)
    low, high = (16 * l5 - 4 * h239) * BASE, (16 * h5 - 4 * l239) * BASE
    return low.numerator // low.denominator, ceil(high.numerator, high.denominator)


PI_LOW, PI_HIGH = pi_bounds()


def plus(a, b):
    return a[0] + b[0], a[1] + b[1]


def times(a, b):
    products = [x * y for x in a for y in b]
    return min(products) // BASE, ceil(max(products), BASE)


@cache
def cosine(turns):
    """Taylor polynomial at the midpoint and the global 1-Lipschitz bound."""
    turns %= 1
    turns = min(turns, 1 - turns)
    if turns > Fraction(1, 4):
        lo, hi = cosine(Fraction(1, 2) - turns)
        return -hi, -lo
    if not turns:
        return BASE, BASE
    n, d = 2 * turns.numerator, turns.denominator
    alo, ahi = n * PI_LOW // d, ceil(n * PI_HIGH, d)
    x = (alo + ahi) // 2
    err = max(x - alo, ahi - x)
    # The absolute remainder of degree 32 for |x| < 2 is at most 2^34/34!.
    # Sum direct Taylor powers, rounding every rational term outwards.
    low = high = 0
    for k in range(17):
        numerator = (-1) ** k * x ** (2 * k) * BASE
        denominator = BASE ** (2 * k) * FACT[k]
        low += numerator // denominator
        high += ceil(numerator, denominator)
    err += ceil(BASE * 2**34, FACT[17])
    return low - err, high + err


def direction(turns):
    return cosine(turns), cosine(Fraction(1, 4) - turns)


def scale(radius, point):
    return times(radius, point[0]), times(radius, point[1])


def add_points(p, q):
    return plus(p[0], q[0]), plus(p[1], q[1])


def dot(p, q):
    return plus(times(p[0], q[0]), times(p[1], q[1]))


@cache
def radius_apothem(order):
    h = Fraction(1, 2 * order)
    sine = cosine(Fraction(1, 4) - h)
    require(sine[0] > 0, ("nonpositive radius divisor", order))
    radius = BASE**2 // (2 * sine[1]), ceil(BASE**2, 2 * sine[0])
    return radius, times(radius, cosine(h))


@cache
def center(a, b, slot):
    return scale(plus(radius_apothem(a)[1], radius_apothem(b)[1]),
                 direction(Fraction(slot, a)))


def support(a, b, slot, bearing, unit):
    radius, _ = radius_apothem(b)
    first = Fraction(slot, a) + Fraction(1, 2) + Fraction(1, 2 * b)
    index = ((bearing - first) * b + Fraction(1, 2)) // 1
    point = add_points(center(a, b, slot), scale(radius, direction(first + Fraction(index, b))))
    return dot(point, unit)


def check_pair(a, b, c, overlap):
    smallest = None
    for slot, own, other in ((0, b, c), (2, c, b)):
        for k in range(own):
            bearing = Fraction(slot, a) + Fraction(1, 2) + Fraction(k, own)
            normal = direction(bearing)
            reverse = tuple((-high, -low) for low, high in normal)
            low, high = plus(support(a, own, slot, bearing, normal),
                             support(a, other, 2 - slot, bearing + Fraction(1, 2), reverse))
            if overlap:
                require(low > 0, (a, b, c, bearing, low, high))
                smallest = low if smallest is None else min(smallest, low)
            elif high < 0:
                return -high
    require(overlap, ("no strict separator", a, b, c))
    return smallest


def verify(path):
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    require(len(rows) == 140, len(rows))
    require({int(row["seed"]) for row in rows} == set(range(5, 12)), "seed coverage")
    for a in range(5, 12):
        cap = None if a <= 6 else 6 * a // (a - 6)
        by_seed = [r for r in rows if int(r["seed"]) == a]
        next_b = 3
        counts = [0, 0, 0]
        margins = []
        for i, row in enumerate(by_seed):
            b_field = row["smaller_tile"]
            limit = row["maximum_separated_larger_tile"]
            if limit == "unbounded":
                first, last = map(int, b_field.split("–"))
                require(i == 0 and first == 3 and last >= 3 and cap is None, row)
                bearing = Fraction(2, a)
                height = support(a, last, 0, bearing, direction(bearing))
                margin = radius_apothem(a)[1][0] - height[1]
                require(margin > 0, row)
                margins.append(margin)
                counts[0] += 1
                next_b = last + 1
                continue
            b = int(b_field)
            require(b == next_b and (cap is None or b <= cap), row)
            next_b += 1
            if limit:
                require(i < len(by_seed) - 1, row)
                c = int(limit)
                require(b <= c and (cap is None or c <= cap), row)
                margins.append(check_pair(a, b, c, overlap=False))
                counts[1] += 1
                if c != cap:
                    margins.append(check_pair(a, b, c + 1, overlap=True))
                    counts[2] += 1
            else:
                require(i == len(by_seed) - 1, row)
                margins.append(check_pair(a, b, b, overlap=True))
                counts[2] += 1
        require(not by_seed[-1]["maximum_separated_larger_tile"], a)
        print(f"a={a} rows={len(by_seed)} tails={counts[0]} "
              f"separated_endpoints={counts[1]} overlap_tests={counts[2]} "
              f"minimum_certificate_margin_scaled={min(margins)}/{BASE}")
        cosine.cache_clear()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path, nargs="?", default=HERE / "DISTANCE_TWO_FRONTIERS.csv")
    verify(parser.parse_args().table)
