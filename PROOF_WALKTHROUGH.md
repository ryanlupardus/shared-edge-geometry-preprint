# Complete proof walkthrough

Notation and section numbers follow the [research report](REPORT.pdf).

## 1. Geometry and quantifiers

Similarity lets us fix side length one. Each finite integer \(b_i\ge3\) determines a unique closed, filled regular polygon attached on the entire side \(i\) in the exterior closed half-plane. Each attachment meets the seed along their common side. Interiors are ordinary Euclidean interiors. Indices are cyclic and the distance is the shorter circular index distance. A full ring occupies every slot.

Let \(L\) mean the inequalities (1) for every adjacent pair. For each fixed \(a\), we ask whether **every** order list satisfying \(L\) gives pairwise interior-disjoint tiles. The answer is yes exactly for \(a=3,4\) and \(a\ge12\). Necessity of \(L\) is true for all \(a\).

## 2. Adjacent wedges and the cutoff

At a seed vertex the available exterior wedge has width \(\pi+2\pi/a\). Two adjacent attachments occupy local wedges of widths \(\pi-2\pi/b_i\), \(\pi-2\pi/b_{i+1}\) from opposite endpoints. If the sum exceeds the available width, some open directions belong to both local interior wedges. Along such a direction, a short enough ray lies in both interiors. If the sum fits, convexity puts the entire tiles in their respective wedges and their interiors are disjoint. Rearranging yields \(1/a+1/b_i+1/b_{i+1}\ge1/2\). Equality gives one common exterior ray, along which the outgoing unit sides coincide. Strict inequality restricts the intersection to the seed vertex. At \(a=3\) all side pairs are adjacent. At \(a=4\) the remaining pairs are opposite and are separated by their exterior base half-planes.

Fix an attachment of order \(b\), and write \(\varepsilon=2\pi/a,\ \delta=2\pi/b\). Because every neighbor has order at least 3, \(L\) implies \(\varepsilon+\delta\ge\pi/3\). Normalize coordinates so the next seed side is the horizontal unit segment with midpoint at the origin and the seed below. The base of the given attachment runs from \((-1/2-\cos\varepsilon,-\sin\varepsilon)\) to \((-1/2,0)\). Its forward walk from that last point uses headings \(\varepsilon+j\delta,\ 1\le j\le b\), with the last edge the closing base. Thus \(x_0=x_b=-1/2\) and \(x_j-x_{j-1}=\cos(\varepsilon+j\delta)\).

For \(a\ge12\), the first angle is in \([\pi/3,5\pi/6]\), as \(\varepsilon\le\pi/6,\ \delta\le2\pi/3\). Hence \(x_1\le0\). Also
\[
\pi/2\le 2\pi/3-\varepsilon\le\varepsilon+2\delta
\le\pi/6+4\pi/3=3\pi/2.
\]
The headings increase from there to \(2\pi+\varepsilon<5\pi/2\). Starting at step two the cosine sequence first has nonpositive increments and then nonnegative increments. Every position belongs below the maximum of \(x_1\) and \(x_b\). Convexity now places all points of the tile in \(x\le0\). Here \(x=0\) is the neighboring side's normal through the seed center. The same argument in reflected coordinates gives the opposite wall. The sector between them around the tile's own normal has half-angle \(\varepsilon\). Normals of nonadjacent tiles have circular separation at least \(2\varepsilon\), and the sector interiors are disjoint. The adjacent wedge argument finishes the proof.

**Why twelve?** The bound on the first step is forced by a triangle. The bound on the second step requires \(2\pi/3-\varepsilon\ge\pi/2\), equivalent to \(\varepsilon\le\pi/6\). At \(a=12,b=12\), the first step reaches the wall and the second runs along it. The proof of sharpness establishes that seeds below twelve actually fail, beyond simply falling outside this argument.

## 3. Strict failures for \(5\le a\le11\)

Put equal flanks \(b\) on sides 0 and 2. Fill every other side with triangles. Since the flanks are nonadjacent, \(1/a+1/b>1/6\) guarantees strict adjacent compatibility everywhere. With the intervening side horizontal, reflect the first flank across \(x=0\) to get the second. For each pair
\[
(a,b)=(5,180),(6,180),(7,41),(8,23),(9,17),(10,14),(11,13)
\]
one checks \(1/a+1/b>1/6,\ 1/b<1/12,\ 2/a+3/b\le5/12\) by rational comparison. The sum of the first two increments gives
\[
x_2=-\tfrac12+2\cos(\pi/b)\cos(2\pi/a+3\pi/b)>0.
\]
The first cosine strictly exceeds \(\cos(\pi/12)\), the second is at least \(\cos(5\pi/12)>0\), and their benchmark product is \(1/4\). One vertex of the first flank has \(x<0\), and a second has \(x>0\). A filled full-dimensional convex polygon then has interior points on both sides and an interior segment crossing the wall. Reflection fixes such an interior point. This proves strict nonadjacent overlap while all local inequalities are strict.

## 4. The distance-two criterion and equality

At \(a\le5\) there are no distance-three pairs. At \(a=6\) they are opposite and lie in disjoint exterior half-planes. Otherwise take \(u=\pi/a,\ v=\pi/b\). A unit regular polygon has apothem \(\tfrac12\cot(\pi/\text{order})\) and circumradius \(1/(2\sin(\pi/\text{order}))\), as seen by bisecting its central isosceles triangle. The center of the tile lies outward across its base at distance \(D=(\cot u+\cot v)/2\) from the seed center, and its circumradius is \(R=1/(2\sin v)\). Since \(\sin v(\cot u+\cot v)=\sin(u+v)/\sin u\), the ratio is \(R/D=\sin u/\sin(u+v)\).

The local neighbor bound gives \(u+v\ge\pi/6\), while \(u+v\le\pi/7+\pi/3<\pi/2\). Thus \(R/D\le2\sin u<\sin(3u)<1\), using \(\sin(3u)=(3-4\sin^2u)\sin u\) and \(u<\pi/6\). The tangent rays to the circumdisk from the seed center form half-angle \(\arcsin(R/D)<3u\). The disk excludes the apex because \(R<D\). At cyclic distance at least three the normal directions are separated by at least \(6u\) on the circle. The closed angular footprints have empty intersection, and so do the closed disks. After checking (1), every remaining interior intersection is therefore between sides at distance two. Testing those pairs and (1) is equivalent to packing.

For \(a\ge12\), distance-two sectors meet along the intervening outward normal ray. The first tile can reach the wall only at \(x_1=0\), since the other endpoint of the upper bound on all \(x_j\) is \(x_b=-1/2\). This means \(\varepsilon+\delta=\pi/3\). The first new vertex is \((0,\sqrt3/2)\). At equality the next heading is \(2\pi/3-\varepsilon\); its cosine vanishes exactly at \(\varepsilon=\delta=\pi/6\). The third step has strictly negative cosine and the remaining return ends at \(-1/2\). The wall intersection is therefore one point, or that apex and the unit edge above it in the equality case. Both flanks must reach the wall, fixing their order to the same \(b\). Substitution in their local check forces intermediate order 3. Solving \(1/a+1/b=1/6\) gives \((a-6)(b-6)=36\) and, with \(a\ge12\), the five pairs \((12,12),(15,10),(18,9),(24,8),(42,7)\). These occur with triangles in the other slots. The first is an edge contact and the remaining four are point contacts.

## 5. Why the 140 rows exhaust the exceptional domain

**Domain.** Rotate any distance-two pair to sides 0 and 2 and reflect to sort \(b\le c\). For each order \(n\) the neighbor bound gives \(1/n\ge1/6-1/a\). For \(a=5,6\) any finite order qualifies. For \(a=7,\ldots,11\), the inclusive caps are \(42,24,18,15,13\). Every pair in these domains occurs in an order list satisfying \(L\) by filling all other slots with triangles. A local-feasible order list can still give overlapping geometry.

**Nesting.** Place the shared unit base horizontally with the tiles above it. For \(u=(\sin\phi,-\cos\phi)\), \(0\le\phi\le\pi\), horizontal reflection covers the remaining support directions. A walk from the right endpoint with turn \(\delta\) has projected increments \(\sin(\phi-j\delta)\). The nonnegative initial run up to \(m=\lfloor\phi/\delta\rfloor\) gives the maximum projection. The nonpositive middle run and final rise back to the starting projection never improve on it. Thus
\[
h_\delta(u)=\tfrac12\sin\phi+\sum_{j=1}^{m}\sin(\phi-j\delta).
\]
For the expression extended to real \(\delta>0\), terms enter or leave at zero. With \(m\) fixed the derivative is \(-\sum_{j=1}^m j\cos(\phi-j\delta)\). Pair \(j<k=m+1-j\), and let \(A=\phi-j\delta,\ B=\phi-k\delta\). Then \(0\le B\le A\) and \(A+B<\phi\le\pi\). The sum \(\cos A+\cos B\) is positive by the sum-to-product identity, and \(\cos B>0\). The weighted pair \(j(\cos A+\cos B)+(k-j)\cos B>0\). The middle term, if present, has positive cosine because its argument is less than \(\pi/2\). The empty sum gives derivative zero. Continuity and monotonicity on the intervals show that support increases weakly as \(\delta\) decreases. Comparing all supports gives inclusion as \(b\) increases because \(\delta=2\pi/b\).

**Rows.** A strict separator stays valid for subsets. A point in the interiors of both polygons remains interior under enlargement. The two initial rows test the largest smaller order on the seed side of the supporting line of side 2. This handles \(b\le40\) at \(a=5\) and \(b\le15\) at \(a=6\) for arbitrarily large \(c\). Each of 131 finite rows fixes \(b\) and proves separation at the last separated \(c=C\), and overlap at \(C+1\) when that successor is admissible. The seven terminal diagonal tests prove interior overlap for every larger sorted pair. The sequence of smaller orders is consecutive between the first zone and each diagonal, so every admissible pair receives a strict result. Boundary-only contacts at distance two are thereby excluded in the exceptional range.

**Exactness.** The first two methods use outward rational enclosures of the supports of a convex polygon difference on its facet normals. Strict signs show that the origin is outside or strictly inside that difference. The third method computes outward coordinate enclosures by certified square roots and angle bisection. It tests explicit rational separating lines against all vertices and rational common points against all inward half-planes. The two exceptional unbounded regions use the named exact supporting-line tests. The replay checks 140 rows, 215 strict propositions in total, and 213 explicit rational line/point witnesses. The computational proof of the frontier depends on the geometric reduction and nesting. The analytic cutoff, the farther-pair separation and the five high-order contact cases are proved above.

## 6. Limits and attribution

Missing slots can remove the neighbor bound. For example, two isolated order-24 flanks on a dodecagon pass all occupied adjacent checks vacuously and cross the wall. The classification concerns prescribed locations, with no claim about extending the ring to a plane tiling. Jardine gives the four saturated two-flank overlaps at seeds 7–10 in a whole-plane extension argument. Chavey exhibits the dodecagon seam in the classical \(3.12.12\) tiling. The universal full-ring classification, distance-two sufficiency and full exceptional frontier are the proposed distinctions. [Prior-art disclosure](PRIOR_ART.md).
