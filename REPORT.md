---
title: "When do adjacent angles certify a ring of regular polygons?"
author: "Ryan Lupardus"
affiliation: "Vajraya Labs"
publisher: "Vajraya Labs"
date: "AI-assisted archival research report · v1.0.0-report"
---

**Abstract.** Attach a filled regular polygon outward along every entire side of a regular \(a\)-gon. The attachment orders can vary. We determine when the angle inequalities at the seed vertices imply a packing for every assignment of orders. They suffice exactly for \(a=3,4\) and \(a\ge12\). For every exceptional order from 5 through 11 we give an overlapping assignment with strict local inequalities. Under the local inequalities, all remaining intersections between nonadjacent attachments are at cyclic distance two. We classify the boundary-only intersections and give exact finite certificates for the separation and overlap frontier in the exceptional range, including the unbounded domains at 5 and 6.

## 1. Model and statement

Let \(a\ge3\) be an integer and let \(S\) be a closed, filled, convex regular \(a\)-gon in the Euclidean plane. Normalize its positive side length to one. For each \(i\in\mathbb Z/a\mathbb Z\) put a closed, filled, convex regular \(b_i\)-gon \(T_i\) in the exterior half-plane of side \(i\), using that entire side as one of its sides. The integer \(b_i\ge3\) determines \(T_i\) uniquely. A full ring occupies every side. A partial ring occupies a subset. In a packing, the ordinary interiors of \(S,T_0,\ldots,T_{a-1}\) are pairwise disjoint. Boundary contact is allowed. The cyclic distance between side indices is the shorter number of steps around the cycle.

Set
\[
 L(a,\mathbf b):\quad \frac1a+\frac1{b_i}+\frac1{b_{i+1}}\ge\frac12
 \qquad(i\in\mathbb Z/a\mathbb Z).
\tag{1}
\]

**Theorem 1.** For each \(a\ge3\),
\[
 \big[\ \forall\mathbf b\in\mathbb Z_{\ge3}^{\,a},
 \ L(a,\mathbf b)\Rightarrow \mathrm{Pack}(a,\mathbf b)\ \big]
 \quad\Longleftrightarrow\quad a\in\{3,4\}\cup\mathbb Z_{\ge12}.
\]
Every packing satisfies \(L\). For each \(5\le a\le11\), the hypothesis can hold strictly at every vertex while two attachment interiors intersect.

Grünbaum and Shephard tabulate admissible saturated vertex types and discuss their nonextension to tilings [1, Table 1 and p. 232]. Jardine's tiling obstruction uses the same two-flank overlap at the saturated triples \(3.7.42,\ 3.8.24,\ 3.9.18,\ 3.10.15\) [5, Case 1]. Chavey exhibits the \(3.12.12\) patch and its dodecagon seam [2, Fig. 1]. Congruent-corona results concern tilings with prescribed neighborhood congruences [3, 4]. Here the predicate concerns arbitrary mixed full rings and permits gaps. All-triangle rings always pack, since each triangle lies in the sector between the rays from the seed center to its base endpoints.

## 2. Local wedges and the sharp cutoff

At a vertex of \(S\), the exterior angle available to the two adjacent attachments is \(\pi+2\pi/a\). The attachments fill wedges of widths \(\pi-2\pi/b_i\) and \(\pi-2\pi/b_{i+1}\) from opposite ends. Common open directions give common interior points sufficiently near the vertex. Convexity puts both entire tiles inside their own wedges. Thus (1) is exact for an adjacent pair. At equality their intersection is a common unit side along the shared wedge ray. With strict inequality it is the seed vertex alone. Each seed and attachment meet along their common base.

When \(a=3\) every pair is adjacent. When \(a=4\) opposite tiles lie in disjoint exterior half-planes. Suppose \(a\ge12\) and \(L\) holds. Put \(\varepsilon=2\pi/a\) and \(\delta=2\pi/b\) for a tile of order \(b\). Any neighbor has turn at most \(2\pi/3\), so
\[
 \varepsilon+\delta\ge\pi/3.
\tag{2}
\]
Place the following seed side from \((-1/2,0)\) to \((1/2,0)\), with the seed below it. Our tile's base goes from \((-1/2-\cos\varepsilon,-\sin\varepsilon)\) to \((-1/2,0)\). From that latter endpoint, walk around the tile on the \(b-1\) exterior edges and then the closing base. The headings are \(\varepsilon+j\delta\) for \(1\le j\le b\), so the horizontal coordinates obey
\[
 x_0=x_b=-1/2,\qquad x_j-x_{j-1}=\cos(\varepsilon+j\delta).
\tag{3}
\]
The first heading lies in \([\pi/3,5\pi/6]\), so \(x_1\le0\). The second lies in \([\pi/2,3\pi/2]\), since \(2\pi/3-\varepsilon\le\varepsilon+2\delta\le\pi/6+4\pi/3\). From that step on, the signs are first nonpositive and then nonnegative up to the last heading \(2\pi+\varepsilon<5\pi/2\). Consequently every \(x_j\le\max(x_1,x_b)\le0\), including the initial vertex. Reflection gives the corresponding inequality at the preceding seed side. The two half-planes intersect in the sector from the seed center bounded by the normals to those two seed sides. Its half-angle about the tile's base normal is \(\varepsilon\). Sectors for nonadjacent sides have disjoint interiors, hence so do their tiles.

For sharpness put equal \(b\)-gons on sides 0 and 2 and triangles everywhere else. In the following table, each entry satisfies \(1/a+1/b>1/6\), \(1/b<1/12\), and \(2/a+3/b\le5/12\).

| Seed order \(a\) | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Flank order \(b\) | 180 | 180 | 41 | 23 | 17 | 14 | 13 |

The first inequality makes all local checks strict. In (3) the second exterior vertex has
\[
 x_2=-\tfrac12+2\cos(\pi/b)\cos\bigl(2\pi/a+3\pi/b\bigr)>0,
\]
where the product exceeds \(\cos(\pi/12)\cos(5\pi/12)=1/4\). The flank has vertices on both sides of the normal \(x=0\), so its interior meets that line. The other flank is its reflection. This gives a common interior point, completing the proof.

## 3. Locality and contacts

**Theorem 2.** Under \(L\), attachments at cyclic distance at least three are disjoint as closed sets. Thus a full ring packs exactly when \(L\) holds and all distance-two pairs have disjoint interiors.

For \(a\le5\) there are no pairs at distance at least three. For \(a=6\) they are opposite and lie in disjoint exterior half-planes. For \(a\ge7\), write \(u=\pi/a\) and \(v=\pi/b\). The circumcenter of an attachment is at distance \(D=(\cot u+\cot v)/2\) from the seed center. The radius \(R=1/(2\sin v)\) satisfies \(R/D=\sin u/\sin(u+v)\). By (2),
\[
 \pi/6\le u+v\le\pi/7+\pi/3<\pi/2,\qquad
 R/D\le2\sin u<\sin(3u)<1.
\]
Here \(\sin(3u)=(3-4\sin^2u)\sin u\) and \(u<\pi/6\). The disk excludes the seed center and subtends a half-angle less than \(3u\). For a pair at distance at least three their normal directions are at least \(6u\) apart, so the two closed angular footprints have no direction in common.

**Nonadjacent boundary contacts.** Suppose \(a\ge12\) and \(L\) holds. At distance two the only possible common points are on the radial wall through the intervening normal. In (3), a tile reaches the wall only when \(\varepsilon+\delta=\pi/3\). Its first exterior vertex is then the triangle apex \((0,\sqrt3/2)\), in that coordinate frame. The second increment vanishes at equality only when \(\varepsilon=\delta=\pi/6\), giving a wall edge. The later increments first decrease the abscissa and then return it to \(-1/2\), so no further vertices reach the wall. If both flanks reach, their orders are the same and (1) forces a triangle between them. Conversely, in any sequence satisfying \(L\), such a triple touches, by reflection. Solving \((a-6)(b-6)=36\) gives
\[
 (a,b)\in\{(12,12),(15,10),(18,9),(24,8),(42,7)\}.
\]
The first case has a common unit side and the other four have a single common point. The first contact occurs in the classical \(3.12.12\) tiling [2, Fig. 1]. Section 4 excludes boundary-only contacts at cyclic distance two for the remaining seeds, with opposite squares separated by their exterior half-planes and no distance-two pairs for triangular seeds.

![Three close-ups at the intervening triangle. The 13-gon flanks overlap on an 11-gon seed. The 12-gon flanks share an edge on a 12-gon seed. The 10-gon flanks touch at one point on a 15-gon seed.](figures/intervening_normal.png){width=90%}

## 4. Complete exceptional frontier

**Nesting lemma.** Outward unit regular polygons on the same full base are nested by increasing order.

Put the base from \((-1/2,0)\) to \((1/2,0)\) with the polygons above it. By reflection, consider support directions \((\sin\phi,-\cos\phi)\), \(0\le\phi\le\pi\). Starting at the right endpoint, the projected increments of the exterior edge walk and closing base are \(\sin(\phi-j\delta)\). They are initially nonnegative, then nonpositive, then nonnegative while returning to the initial value. The maximum is therefore
\[
 h_\delta(\phi)=\tfrac12\sin\phi+
       \sum_{j=1}^{\lfloor\phi/\delta\rfloor}\sin(\phi-j\delta).
\]
As a function of the real parameter \(\delta>0\), the displayed expression is continuous because every term enters or leaves at zero. For fixed \(m=\lfloor\phi/\delta\rfloor\) its derivative is \(-\sum_{j=1}^m j\cos(\phi-j\delta)\). For distinct paired indices \(j<k=m+1-j\), the arguments \(A=\phi-j\delta\ge B=\phi-k\delta\ge0\) satisfy \(A+B<\phi\le\pi\), so \(\cos A+\cos B>0\) and \(\cos B>0\). The weighted pair is \(j(\cos A+\cos B)+(k-j)\cos B>0\). A middle term, when present, is positive since its argument is less than \(\pi/2\). The empty sum has derivative zero. This proves that support is nonincreasing in \(\delta\), hence inclusion by increasing order.

Sort distance-two flank orders as \(b\le c\) by reflection. At \(a=5,6\) both orders are unbounded. For \(a=7,8,9,10,11\) the respective caps from (2) are \(42,24,18,15,13\). Every pair in this domain can occur under \(L\): place the flanks on sides 0 and 2, filling every other side with a triangle. This assertion gives domain coverage, with actual pair compatibility decided by the geometry.

The supplement `certificates/DISTANCE_TWO_FRONTIERS.csv` has 140 rows. Two rows use a strict supporting-line test to cover \(b\le40\) at \(a=5\) and \(b\le15\) at \(a=6\), for all \(c\ge b\). For each of the 131 finite frontiers, strict closed separation at the last separated order \(C\) proves separation below by nesting. Strict interior overlap at \(C+1\), whenever it is in the domain, proves overlap above. Seven rows certify overlap on the first intersecting diagonal and throughout its larger sorted pairs by nesting. Together these ranges exhaust the domain. The signs certify strict outcomes everywhere, excluding boundary-only intersections.

The supplemental Python verifier uses rational separating lines and rational points certified to lie strictly inside both tiles. Dyadic coordinate enclosures are constructed by certified square roots and angle bisection. It checks 131 separating lines, 82 common interior points and the two supporting-line bounds. The sharp cutoff and distance reduction have analytic proofs independent of these checks. Replay from the supplement root.

`python -I -B verify_all.py`

## 5. Scope and verification

The classification concerns prescribed placements. It supplies at most \(a\) local checks and, for the seven exceptional seeds, at most \(a\) table lookups. This is \(O(a)\) operations on order data under unit-cost arithmetic, with encoded integer sizes affecting bit complexity. The problem of completing a ring to a tiling is separate. With arbitrary partial rings, checking only occupied adjacent pairs cannot replace the full-ring hypothesis. For example, put 24-gons on sides 0 and 2 of a dodecagon, with every other side empty. No local check is triggered and the two flanks protrude across the intervening normal since \(\cos(\pi/4)>1/2\) in the first step of (3).

**Research-report status.** The manuscript records a proposed classification with proof arguments and an exact computational supplement. Internal AI-assisted checks reproduced all 140 certificate rows. Publication priority remains uncertain. External human specialist review and formal peer review have not occurred.

**AI assistance.** OpenAI Codex assisted the mathematical investigation, proof development and checking, exact computation, source comparison, and manuscript preparation. Ryan Lupardus originated the hypothesis and directed the investigation. He relied primarily on the documented AI-assisted audit and does not claim complete personal verification of the proofs or implementations. He takes responsibility for accurately reporting the process, attribution, AI assistance, and limitations.

## References

1. B. Grünbaum and G. C. Shephard, *Tilings by Regular Polygons*, Math. Mag. 50 (1977), 227–247. [DOI](https://doi.org/10.1080/0025570X.1977.11976655)
2. D. Chavey, *Tilings by Regular Polygons III: Dodecagon-Dense Tilings*, Symmetry: Culture and Science 25(3) (2014), 193–210. [Complete author copy](https://web.archive.org/web/20160515050635id_/https://www.beloit.edu/computerscience/assets/Dodecagon_Dense_Tilings.pdf)
3. M. D. Tomenes and M. L. A. N. De Las Peñas, *Tilings with Congruent Edge Coronae*, Contemp. Math. 764 (2021), 251–272. [DOI](https://doi.org/10.1090/conm/764/15338)
4. D. Frettlöh and A. Garber, *Symmetries of Monocoronal Tilings*, Discrete Math. Theor. Comput. Sci. 17(2) (2015), 203–234. [DOI](https://doi.org/10.46298/dmtcs.2142)
5. K. Jardine, *The forbidden tilings*, in *Imperfect Congruence*, Case 1. [Author's proof](https://gruze.org/tilings/forbidden/)
