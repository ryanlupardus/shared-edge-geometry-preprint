"""Replay the three frozen exact checkers without writing any files."""

import csv
import os
import hashlib
import io
import json
import re
import runpy
import sys
from collections import Counter
from contextlib import redirect_stdout
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parent
CERTIFICATES = ROOT / "certificates"
TABLE = CERTIFICATES / "DISTANCE_TWO_FRONTIERS.csv"
TABLE_SHA256 = "36dfc628e61d98072f2a22ec4aac3da62fdcd27f827253217cd1c652d817a591"
FROZEN_INPUTS = {
    "certificates/DISTANCE_TWO_FRONTIERS.csv": "36dfc628e61d98072f2a22ec4aac3da62fdcd27f827253217cd1c652d817a591",
    "certificates/GEOMETRIC_WITNESSES.json": "e6d8d89faa5cee9bb3128dd6f1bbd5e94fef0e0c0d4d8001aab13165b41718c1",
    "certificates/ROW_COVERAGE.csv": "91d36fa5fb9982a6ad12d7047881ffb45c256c426c574cfbdf4a9e8c02104259",
    "certificates/verify_archived.py": "a9927d49782d855b69f510b5d7f80d7da704e111aac00adadba19b18e9f1b599",
    "certificates/verify_geometric_witnesses.py": "a26660273771d70e50741226126fcaedb2150953f332c6e81ec0c481fe5030a6",
    "certificates/verify_independent.py": "b1afce407741b92a0a1fa3435e02b7f10a89031f3a4e2c6615baf77f5be8165a",
    "figures/intervening_normal.png": "0bb8c6533ea3dd879ef4de10ce55f30a860299ecbcfbbf41a566384d0c8adda5",
}
EXPECTED = [
    (5, 45, 1, 43, 44),
    (6, 21, 1, 19, 20),
    (7, 21, 0, 20, 8),
    (8, 16, 0, 15, 4),
    (9, 14, 0, 13, 3),
    (10, 12, 0, 11, 2),
    (11, 11, 0, 10, 1),
]


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def packaged_path(relative):
    name = PurePosixPath(relative)
    path = (ROOT / name).resolve()
    require(path.is_relative_to(ROOT) and path != ROOT
            and path.relative_to(ROOT).as_posix() == relative,
            f"Invalid package path: {relative}")
    return path


def check_integrity():
    entries = {}
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        digest, relative = line.split("  ", 1)
        require(re.fullmatch(r"[0-9a-f]{64}", digest), f"Invalid SHA-256: {relative}")
        require(relative not in entries, f"Duplicate manifest path: {relative}")
        require(sha256(packaged_path(relative)) == digest, f"SHA-256 mismatch: {relative}")
        entries[relative] = digest
    actual = set()
    for directory, subdirectories, files in os.walk(ROOT):
        if Path(directory) == ROOT and ".git" in subdirectories:
            subdirectories.remove(".git")
        for filename in files:
            relative = (Path(directory) / filename).relative_to(ROOT).as_posix()
            if relative != ".git":
                actual.add(relative)
    require(entries.keys() | {"SHA256SUMS.txt"} == actual, "Package inventory mismatch")
    for relative, digest in FROZEN_INPUTS.items():
        require(entries.get(relative) == digest, f"Frozen artifact differs: {relative}")
    print(f"PASS integrity: {len(entries)} package files matched SHA-256.")


def serialize_csv(rows, header=None):
    stream = io.StringIO(newline="")
    if header is None:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
    else:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(header)
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def replay_archived():
    archived = runpy.run_path(str(CERTIFICATES / "verify_archived.py"))
    rows = list(archived["certify_frontiers"]())
    header = ("seed", "smaller_tile", "maximum_separated_larger_tile", "certificate")
    require(len(rows) == 140 and serialize_csv(rows, header) == TABLE.read_bytes(),
            "Archived checker did not reproduce the frozen frontier CSV byte for byte")
    print("PASS method 1: 140 frontier rows regenerated in memory, byte-identical.")


def replay_interval():
    independent = runpy.run_path(str(CERTIFICATES / "verify_independent.py"))
    output = io.StringIO()
    with redirect_stdout(output):
        independent["verify"](TABLE)
    pattern = re.compile(
        r"a=(\d+) rows=(\d+) tails=(\d+) separated_endpoints=(\d+) overlap_tests=(\d+)"
        r" minimum_certificate_margin_scaled=(\d+)/(\d+)"
    )
    observed = []
    for line in output.getvalue().splitlines():
        match = pattern.fullmatch(line)
        require(match is not None, f"Unexpected interval checker output: {line}")
        seed, rows, tails, endpoints, points, numerator, denominator = map(int, match.groups())
        require(numerator > 0 and denominator > 0, f"Nonpositive reported margin: seed {seed}")
        observed.append((seed, rows, tails, endpoints, points))
    require(observed == EXPECTED, f"Unexpected interval checker counts: {observed}")
    print("PASS method 2: 140 rows, 2 support bounds, 131 separations, 82 overlaps.")


def replay_geometric():
    geometric = runpy.run_path(str(CERTIFICATES / "verify_geometric_witnesses.py"))
    data = json.loads((CERTIFICATES / "GEOMETRIC_WITNESSES.json").read_text(encoding="utf-8"))
    require(data["denominator"] == geometric["WITNESS_SCALE"]
            and data["frontier_sha256"] == TABLE_SHA256, "Unexpected witness metadata")
    coverage, witnesses, spans = geometric["verify"](geometric["read_frontiers"](TABLE), data["witnesses"])
    require(spans == [(seed, rows) for seed, rows, *_ in EXPECTED], "Unexpected geometric row counts")
    counts = Counter(key.rsplit("-", 1)[-1] for key in witnesses)
    supports = sum(row["source_frontier"] == "unbounded" for row in coverage)
    require(counts == {"separator": 131, "point": 82} and supports == 2,
            "Unexpected geometric witness counts")
    require(serialize_csv(coverage) == (CERTIFICATES / "ROW_COVERAGE.csv").read_bytes(),
            "The geometric coverage replay differs from the frozen coverage CSV")
    print("PASS method 3: 140 rows, 2 support bounds, 213 explicit witnesses; coverage byte-identical.")


def main():
    require(sys.version_info >= (3, 10), "Python 3.10 or newer is required")
    require(__debug__, "Python optimization disables checks in the archived method")
    require(sys.dont_write_bytecode, "Use python -I -B to keep the replay read-only")
    check_integrity()
    replay_archived()
    replay_interval()
    replay_geometric()
    print("PASS replay: all three exact methods.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"FAIL: {type(error).__name__}: {error}", file=sys.stderr)
        sys.exit(1)
