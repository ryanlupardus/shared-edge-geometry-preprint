"""Verify exceptional distance-two frontiers using explicit geometric witnesses.

The verification mode uses only integer arithmetic and fractions. Optional
--generate finds candidate witnesses with floating-point clipping and calipers,
then applies the same exact checks before saving the candidate file.
"""

import argparse
import csv
import hashlib
import json
from fractions import Fraction
from functools import lru_cache
from math import isqrt
from pathlib import Path


HERE = Path(__file__).resolve().parent
SCALE = 10**40
TURN_BITS = 80
WITNESS_SCALE = 10**12
SOURCE_DIGEST = "36dfc628e61d98072f2a22ec4aac3da62fdcd27f827253217cd1c652d817a591"
FRONTIER_COLUMNS = (
    "seed",
    "smaller_tile",
    "maximum_separated_larger_tile",
    "certificate",
)
LABELS = {
    "tail": "strictly separated",
    "endpoint": "strictly separated through this bound",
    "diagonal": "diagonal and all larger pairs overlap",
}


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def ceil_div(num, den):
    return -((-num) // den)


def exact(value):
    return value * SCALE, value * SCALE


def rational(numerator):
    value = numerator * (SCALE // WITNESS_SCALE)
    return value, value


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def negate(a):
    return -a[1], -a[0]


def subtract(a, b):
    return add(a, negate(b))


def multiply(a, b):
    products = [x * y for x in a for y in b]
    return min(products) // SCALE, ceil_div(max(products), SCALE)


def divide_positive(a, b):
    require(a[0] >= 0 and b[0] > 0, "interval division requires positive divisor and nonnegative dividend")
    return a[0] * SCALE // b[1], ceil_div(a[1] * SCALE, b[0])


def square_root(a):
    require(a[0] >= 0, "negative square-root endpoint")
    upper = isqrt(a[1] * SCALE)
    return isqrt(a[0] * SCALE), upper + (upper * upper < a[1] * SCALE)


def point_add(p, q):
    return add(p[0], q[0]), add(p[1], q[1])


def point_subtract(p, q):
    return subtract(p[0], q[0]), subtract(p[1], q[1])


def rotate(p, q):
    """Multiply complex interval boxes, where q represents a unit rotation."""
    return (
        subtract(multiply(p[0], q[0]), multiply(p[1], q[1])),
        add(multiply(p[0], q[1]), multiply(p[1], q[0])),
    )


QUADRANTS = tuple(
    (exact(x), exact(y)) for x, y in ((1, 0), (0, 1), (-1, 0), (0, -1))
)


def dyadic_rotations():
    """Enclose the rotations through one turn divided by 2**k."""
    c, s = QUADRANTS[1]
    for _ in range(3, TURN_BITS + 1):
        c = square_root(divide_positive(add(exact(1), c), exact(2)))
        s = divide_positive(s, (2 * c[0], 2 * c[1]))
        yield c, s


DYADIC_ROTATIONS = tuple(dyadic_rotations())
TURN_TAIL = ceil_div(8 * SCALE, 2**TURN_BITS)


@lru_cache(maxsize=None)
def unit_turn(turns):
    angle = (turns % 1) * 4
    quadrant = angle // 1
    residue = angle - quadrant
    result = QUADRANTS[quadrant]
    for rotation in DYADIC_ROTATIONS:
        residue *= 2
        if residue >= 1:
            result = rotate(result, rotation)
            residue -= 1
        if residue == 0:
            return result
    return tuple((lo - TURN_TAIL, hi + TURN_TAIL) for lo, hi in result)


def base(seed, slot):
    if slot == 0:
        return (exact(0), exact(0)), QUADRANTS[0]
    require(slot == 2, ("invalid seed side", slot))
    return (
        point_add(QUADRANTS[0], unit_turn(Fraction(1, seed))),
        unit_turn(Fraction(2, seed)),
    )


@lru_cache(maxsize=16)
def polygon(seed, order, slot):
    start, edge = base(seed, slot)
    point = start
    turn = unit_turn(Fraction(-1, order))
    edges = []
    for _ in range(order):
        edges.append((point, edge))
        point = point_add(point, edge)
        edge = rotate(edge, turn)
    for delta in point_subtract(point, start):
        require(delta[0] <= 0 <= delta[1], ("failed closure enclosure", seed, order, slot))
    return tuple(edges)


def cross(a, b):
    return subtract(multiply(a[0], b[1]), multiply(a[1], b[0]))


def dot(a, b):
    return add(multiply(a[0], b[0]), multiply(a[1], b[1]))


def check_tail(seed, smaller):
    start, edge = base(seed, 2)
    lower = min(cross(edge, point_subtract(p, start))[0] for p, _ in polygon(seed, smaller, 0))
    require(lower > 0, ("tail did not clear opposite supporting line", seed, smaller, lower))
    return lower


def check_separator(left, right, witness):
    require(
        len(witness) == 3 and all(type(value) is int for value in witness)
        and (witness[0] != 0 or witness[1] != 0),
        "invalid separating functional",
    )
    normal = tuple(rational(k) for k in witness[:2])
    offset = rational(witness[2])[0]
    left_upper = max(dot(normal, p)[1] for p, _ in left)
    right_lower = min(dot(normal, q)[0] for q, _ in right)
    lower = min(offset - left_upper, right_lower - offset)
    require(lower > 0, ("separator is not strict", witness, lower))
    return lower


def check_interior_point(left, right, witness):
    require(len(witness) == 2 and all(type(value) is int for value in witness), "invalid point")
    point = tuple(rational(k) for k in witness)
    lower = min(
        -cross(edge, point_subtract(point, vertex))[1]
        for poly in (left, right)
        for vertex, edge in poly
    )
    require(lower > 0, ("point is not strictly inside both polygons", witness, lower))
    return lower


def midpoint(point):
    return tuple((total[0] + total[1]) / (2 * SCALE) for total in point)


def candidate_separator(left, right):
    """Floating-point rotating supports to propose a rational separating line."""
    for own, other, sign in ((left, right, 1), (right, left, -1)):
        other_vertices = [midpoint(vertex) for vertex, _ in other]
        other_index = None
        for start, edge in own:
            x, y = midpoint(edge)
            nx, ny = -y, x

            def project_foreign(index):
                px, py = other_vertices[index]
                return nx * px + ny * py

            if other_index is None:
                other_index = min(range(len(other)), key=project_foreign)
            for _ in range(len(other)):
                next_index = (other_index + 1) % len(other)
                if project_foreign(next_index) >= project_foreign(other_index):
                    break
                other_index = next_index
            own_x, own_y = midpoint(start)
            own_value = nx * own_x + ny * own_y
            other_value = project_foreign(other_index)
            if other_value > own_value + 1e-11:
                offset = (own_value + other_value) / 2
                return [round(sign * value * WITNESS_SCALE) for value in (nx, ny, offset)]
    raise ValueError("no candidate separator")


def candidate_interior_point(left, right):
    """Floating-point convex clipping to propose a common interior point."""
    clipped = [midpoint(vertex) for vertex, _ in right]
    for start, edge in left:
        x, y = midpoint(start)
        dx, dy = midpoint(edge)
        next_clipped = []

        def signed_distance(point):
            return dx * (point[1] - y) - dy * (point[0] - x)

        require(bool(clipped), "clipping produced an empty candidate")
        previous = clipped[-1]
        previous_distance = signed_distance(previous)
        for current in clipped:
            current_distance = signed_distance(current)
            if (current_distance <= 0) != (previous_distance <= 0):
                ratio = previous_distance / (previous_distance - current_distance)
                next_clipped.append(tuple(p + ratio * (q - p) for p, q in zip(previous, current)))
            if current_distance <= 0:
                next_clipped.append(current)
            previous, previous_distance = current, current_distance
        clipped = next_clipped
    require(len(clipped) >= 3, "clipping did not produce an interior candidate")
    return [
        round(sum(axes) * WITNESS_SCALE / len(clipped))
        for axes in zip(*clipped)
    ]


def read_frontiers(path):
    require(hashlib.sha256(path.read_bytes()).hexdigest() == SOURCE_DIGEST, "unexpected source CSV digest")
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        require(tuple(reader.fieldnames) == FRONTIER_COLUMNS, "unexpected CSV columns")
        rows = list(reader)
    require(len(rows) == 140, "unexpected row count")
    require({int(row["seed"]) for row in rows} == set(range(5, 12)), "incorrect seed set")
    return list(enumerate(rows, start=2))


def verify(frontiers, stored_witnesses):
    generated = {}
    coverage = []
    spans = []
    for seed in range(5, 12):
        cap = None if seed <= 6 else 6 * seed // (seed - 6)
        rows = [(line, row) for line, row in frontiers if int(row["seed"]) == seed]
        expected_order = 3
        final_diagonal = False
        for position, (line, row) in enumerate(rows):
            smaller_field = row["smaller_tile"]
            frontier = row["maximum_separated_larger_tile"]
            base_record = {
                "input_csv_line": line,
                "seed": seed,
                "smaller_tile": smaller_field,
                "larger_tile_cap": cap or "unbounded",
                "source_frontier": frontier,
                "separated_proposition": "",
                "overlap_proposition": "",
                "separation_witness": "",
                "interior_witness": "",
                "separation_lower_bound_scaled": "",
                "interior_lower_bound_scaled": "",
            }
            suffix = f"c <= {cap}" if cap else "finite c"
            if frontier == "unbounded":
                require(position == 0 and cap is None, ("misplaced range row", line))
                first, last = map(int, smaller_field.split("–"))
                require(first == expected_order and last >= first, ("misplaced range", line))
                require(row["certificate"] == LABELS["tail"], ("unexpected tail label", line))
                bound = check_tail(seed, last)
                base_record.update(
                    separated_proposition=f"{first} <= b <= {last}, b <= c, {suffix}",
                    separation_witness=f"exact supporting line of side 2 with (a,b)=({seed},{last})",
                    separation_lower_bound_scaled=bound,
                )
                expected_order = last + 1
                coverage.append(base_record)
                continue
            smaller = int(smaller_field)
            require(smaller == expected_order and (cap is None or smaller <= cap), ("row gap or excess", line))
            expected_order += 1
            left = polygon(seed, smaller, 0)
            if frontier:
                require(position < len(rows) - 1, ("missing terminal diagonal", line))
                require(row["certificate"] == LABELS["endpoint"], ("unexpected endpoint label", line))
                larger = int(frontier)
                require(larger >= smaller and (cap is None or larger <= cap), ("invalid endpoint", line))
                right = polygon(seed, larger, 2)
                separator_key = f"line-{line}-separator"
                separator = (
                    candidate_separator(left, right) if stored_witnesses is None
                    else stored_witnesses[separator_key]
                )
                generated[separator_key] = separator
                try:
                    bound = check_separator(left, right, separator)
                except ValueError as exc:
                    raise ValueError((line, seed, smaller, larger, exc.args)) from exc
                base_record.update(
                    separated_proposition=f"b = {smaller}, b <= c <= {larger}",
                    separation_witness=separator_key,
                    separation_lower_bound_scaled=bound,
                )
                overlap_order = larger + 1 if larger != cap else None
                if overlap_order is not None:
                    base_record["overlap_proposition"] = f"b = {smaller}, {overlap_order} <= c, {suffix}"
            else:
                require(position == len(rows) - 1, ("premature diagonal", line))
                require(row["certificate"] == LABELS["diagonal"], ("unexpected diagonal label", line))
                overlap_order = smaller
                base_record["overlap_proposition"] = f"{smaller} <= b <= c, {suffix}"
                final_diagonal = True
            if overlap_order is not None:
                right = polygon(seed, overlap_order, 2)
                point_key = f"line-{line}-point"
                point = (
                    candidate_interior_point(left, right) if stored_witnesses is None
                    else stored_witnesses[point_key]
                )
                generated[point_key] = point
                try:
                    bound = check_interior_point(left, right, point)
                except ValueError as exc:
                    raise ValueError((line, seed, smaller, overlap_order, exc.args)) from exc
                base_record.update(
                    interior_witness=point_key,
                    interior_lower_bound_scaled=bound,
                )
            coverage.append(base_record)
        require(final_diagonal, ("missing a diagonal", seed))
        spans.append((seed, len(rows)))
        polygon.cache_clear()
    if stored_witnesses is not None:
        require(set(stored_witnesses) == set(generated), "extra or missing witness records")
    return coverage, generated, spans


def write_coverage(path, coverage):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(coverage[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(coverage)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path, default=HERE / "DISTANCE_TWO_FRONTIERS.csv")
    parser.add_argument("--witnesses", type=Path, default=HERE / "GEOMETRIC_WITNESSES.json")
    parser.add_argument("--coverage", type=Path)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    witness_data = None if args.generate else json.loads(args.witnesses.read_text(encoding="utf-8"))
    if witness_data is not None:
        require(
            witness_data["denominator"] == WITNESS_SCALE and witness_data["frontier_sha256"] == SOURCE_DIGEST,
            "unexpected witness metadata",
        )
    coverage, witnesses, spans = verify(
        read_frontiers(args.table), None if witness_data is None else witness_data["witnesses"]
    )
    for seed, count in spans:
        rows = [row for row in coverage if row["seed"] == seed]
        separator_count = sum(bool(row["separation_witness"]) for row in rows)
        point_count = sum(bool(row["interior_witness"]) for row in rows)
        bound = min(
            value for row in rows
            for value in (row["separation_lower_bound_scaled"], row["interior_lower_bound_scaled"])
            if value != ""
        )
        print(
            f"a={seed} rows={count} separators={separator_count} common_points={point_count} "
            f"minimum_strict_slack={bound}/{SCALE}"
        )
    if args.generate:
        data = {"denominator": WITNESS_SCALE, "frontier_sha256": SOURCE_DIGEST, "witnesses": witnesses}
        with args.witnesses.open("w", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(data, indent=2) + "\n")
    if args.coverage:
        write_coverage(args.coverage, coverage)
    print(f"Verified {len(coverage)} source rows and {len(witnesses)} rational line/point witnesses.")


if __name__ == "__main__":
    main()
