"""Exact oriented-SAT certificates for all exceptional seed sizes.

Run with Python 3.10+. Integer outward rounding uses no floating arithmetic.
"""

from csv import writer
from fractions import Fraction
from functools import cache
from math import factorial
from pathlib import Path


SCALE = 10**28
PI_BOUNDS = (31415926535897932384626433832, 31415926535897932384626433833)


def ceil_div(num, den):
    return -((-num) // den)


def enclose(number):
    return number.numerator * SCALE // number.denominator, ceil_div(
        number.numerator * SCALE, number.denominator
    )


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def neg(interval):
    return -interval[1], -interval[0]


def mul(left, right):
    candidates = tuple(a * b for a in left for b in right)
    return min(candidates) // SCALE, ceil_div(max(candidates), SCALE)


def div(left, right):
    assert right[0] > 0
    pairs = tuple((a * SCALE, b) for a in left for b in right)
    return min(a // b for a, b in pairs), max(ceil_div(a, b) for a, b in pairs)


def atan_bounds(den, terms=28):
    partial = sum(
        Fraction((-1) ** j, (2 * j + 1) * den ** (2 * j + 1))
        for j in range(terms)
    )
    return partial, partial + Fraction(1, (2 * terms + 1) * den ** (2 * terms + 1))


def check_pi_bounds():
    low_5, high_5 = atan_bounds(5)
    low_239, high_239 = atan_bounds(239)
    assert Fraction(PI_BOUNDS[0], SCALE) < 16 * low_5 - 4 * high_239
    assert 16 * high_5 - 4 * low_239 < Fraction(PI_BOUNDS[1], SCALE)


@cache
def unit_cos(turns):
    """Enclose cos(2*pi*turns) after reducing to 0 <= angle <= pi/2."""
    angle = mul(PI_BOUNDS, enclose(2 * turns))
    squared = mul(angle, angle)
    current = (SCALE, SCALE)
    total = current
    for k in range(1, 17):
        current = mul(current, squared)
        den = (2 * k - 1) * (2 * k)
        current = current[0] // den, ceil_div(current[1], den)
        total = add(total, current if k % 2 == 0 else neg(current))
    # The alternating remainder starts negative and has magnitude <= 2**34/34!.
    return total[0] - ceil_div(SCALE * (2**34), factorial(34)), total[1]


def cosine(turns):
    turns %= 1
    if turns > Fraction(1, 2):
        turns = 1 - turns
    if turns > Fraction(1, 4):
        return neg(unit_cos(Fraction(1, 2) - turns))
    return unit_cos(turns)


@cache
def dimensions(sides):
    half_step = Fraction(1, 2 * sides)
    sine = cosine(Fraction(1, 4) - half_step)
    radius = div((SCALE // 2, SCALE // 2), sine)
    return radius, mul(radius, cosine(half_step))


def support(seed, tile, position, direction):
    """Support on a unit axis identified by a rational turn."""
    heading = Fraction(position, seed)
    radius, apothem = dimensions(tile)
    # Nearest circumcircle vertex is selected by rounding the exact phase.
    phase = direction - heading - Fraction(tile + 1, 2 * tile)
    vertex_offset = phase - Fraction(round(phase * tile), tile)
    center = add(apothem, dimensions(seed)[1])
    return add(mul(center, cosine(direction - heading)), mul(radius, cosine(vertex_offset)))


def certify_pair(seed, left, right, separate):
    """Use all outward normals of the Minkowski difference for overlap."""
    for position, own, other in ((0, left, right), (2, right, left)):
        other_position = 2 - position
        for j in range(own):
            normal = Fraction(position, seed) + Fraction(1, 2) + Fraction(j, own)
            full = add(
                support(seed, own, position, normal),
                support(seed, other, other_position, normal + Fraction(1, 2)),
            )
            if separate and full[1] < 0:
                return
            if not separate:
                assert full[0] > 0, (seed, left, right, normal, full)
    assert not separate, (seed, left, right)


# Proposed largest strictly separated right-side count for each consecutive
# left-side count, with left <= right. The assertions independently certify all.
CERTIFICATES = (
    (5, 41, None, (11672, 1618, 887, 619, 479, 394, 337, 295, 264, 239, 219, 203, 190, 178,
                   169, 160, 153, 146, 140, 135, 130, 126, 122, 119, 115, 112, 110, 107,
                   105, 102, 100, 98, 97, 95, 93, 92, 90, 89, 88, 87, 85, 84, 83)),
    (6, 16, None, (15264, 362, 191, 133, 104, 87, 75, 66, 60, 55, 51, 48, 45, 43, 41, 39, 38, 37, 35)),
    (7, 3, 42, (42,) * 13 + (37, 33, 30, 27, 25, 24, 23)),
    (8, 3, 24, (24,) * 12 + (21, 20, 18)),
    (9, 3, 18, (18,) * 11 + (16, 15)),
    (10, 3, 15, (15,) * 10 + (14,)),
    (11, 3, 13, (13,) * 10),
)


def certify_frontiers():
    check_pi_bounds()
    for seed, first, cap, frontiers in CERTIFICATES:
        if first > 3:
            # All smaller tiles lie strictly behind the other base's line.
            support_height = add(
                support(seed, first - 1, 0, Fraction(2, seed)),
                neg(dimensions(seed)[1]),
            )
            assert support_height[1] < 0, (seed, first, support_height)
            yield seed, f"3–{first - 1}", "unbounded", "strictly separated"
        for left, right in enumerate(frontiers, start=first):
            assert left <= right
            certify_pair(seed, left, right, separate=True)
            if cap is None or right < cap:
                certify_pair(seed, left, right + 1, separate=False)
            yield seed, left, right, "strictly separated through this bound"
        diagonal = first + len(frontiers)
        assert cap is None or diagonal <= cap
        certify_pair(seed, diagonal, diagonal, separate=False)
        yield seed, diagonal, "", "diagonal and all larger pairs overlap"
        unit_cos.cache_clear()


def main():
    rows = list(certify_frontiers())
    output = Path(__file__).with_name("DISTANCE_TWO_FRONTIERS.csv")
    with output.open("w", encoding="utf-8", newline="") as stream:
        table = writer(stream, lineterminator="\n")
        table.writerow(("seed", "smaller_tile", "maximum_separated_larger_tile", "certificate"))
        table.writerows(rows)
    print(f"Certified {len(rows)} frontier rows.")


if __name__ == "__main__":
    main()
