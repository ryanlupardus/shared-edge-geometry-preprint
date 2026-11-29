# Exact verification methods

See the [read-only reproduction procedure](REPRODUCE.md). The third method reconstructs vertices using unit-edge walks, nested square-root intervals, and explicit rational witnesses.

## Representation

Orient the seed counterclockwise with side 0 from \(0\) to \(1\) in the complex plane. With \(w=e^{2\pi i/a}\), side 2 starts at \(1+w\) and has direction \(w^2\). For either base, take a clockwise unit-edge walk using the successive powers of \(e^{-2\pi i/n}\), where \(n\) is the attachment order. The exact walk closes and produces the unique outward regular unit polygon. The checker accumulates enclosures of every vertex and edge directly. It neither computes a circumcenter nor determines a nearest angular vertex.

Interval endpoints are integers scaled by \(10^{40}\). Addition, subtraction, multiplication, division by positive intervals, and square root are outward rounded. For a starting quarter turn \((0,1)\), positive dyadic half-rotations use \(c'=\sqrt{(1+c)/2}\) and \(s'=s/(2c')\). An arbitrary rational turn is split into a quadrant and at most 78 dyadic bits. After the last bit the angular error is less than \(2\pi/2^{80}<8/2^{80}\). Each coordinate is 1-Lipschitz in angle, so padding by this rational bound encloses the true direction. This construction uses neither a decimal value of \(\pi\) nor a power series for trigonometric functions. Each polygon also checks that its interval walk encloses exact closure.

## Direct geometric predicates

- **Separated endpoint.** A stored triple represents a linear form and offset \((u_x,u_y,t)\) with denominator \(10^{12}\). Check that \(u\ne0\), that every vertex of the left polygon has \(u\cdot p<t\), and that every vertex of the right polygon has \(u\cdot q>t\). Convexity gives strict separation of both filled polygons. The reported slack is the smaller gap to the line, measured in the stored linear form.
- **Overlapping endpoint or diagonal.** A stored pair represents a point \(z\) with denominator \(10^{12}\). For every clockwise directed edge \(e\) with start \(p\) in either polygon, check \(\det(e,z-p)<0\). Each polygon is the intersection of its inward closed edge half-planes, so the point is in both ordinary interiors. The reported slack is a lower bound on \(-\det(e,z-p)\). All edges have unit length.
- **Unbounded initial row.** Using the exact interval of the directed side 2, verify strictly positive determinants for all vertices of the maximal order on side 0. That leaves the entire tile on the seed side of the supporting line. Every possible side-2 tile occupies the opposite closed half-plane.

Rows at a seed cap have no admissible successor and do not request a common-point witness. Separation and interior overlap predicates use strict signs. The smallest certified witness slack was about \(8.79384\times10^{-9}\) for seed 6. The different witness definitions mean these slacks are diagnostics rather than comparisons of polygon distances. Coverage by nesting then excludes every exceptional distance-two tangency. Equality outside that range has a symbolic test: \(1/a+1/b=1/6\) is equivalent to \((a-6)(b-6)=36\), and at \(a\ge12\) its positive divisor pairs give \((12,12),(15,10),(18,9),(24,8),(42,7)\). The contact proof uses exact headings to show that the second wall vertex occurs only when \(a=b=12\). Adjacent equality uses the exact rational angle equation and the common unit side.

## Why the earlier replays may correlate

The archived and second checkers both evaluate the facet-support test for a Minkowski difference, identify the maximizing vertex by rational phase rounding, and enclose trigonometric values using Machin's formula and a cosine Taylor estimate. The coordinate construction, interval error formulas, and input handling differ. The archived checker uses `assert` for proof predicates and rewrites its local CSV when run as a script. Use normal Python rather than `python -O`, and run in a copy or call `certify_frontiers()` via `runpy.run_path` to avoid rewriting the evidence. The replay used in-memory reconstruction and rechecked the result byte-for-byte.

The new checker uses exact vertex boxes and constructive rational points and lines, so a shared mistake in the nearest-phase calculation, cosine reduction, or Minkowski-facet enumeration cannot explain agreement. All three rely on the same geometric model and on the proved cap, nesting, and reflection reductions. Those are mathematical dependencies of the infinite-domain claim, checked separately in the coverage and proof documents.
