# Certificate coverage

The 140 rows classify distance-two tile pairs for seed orders 5 through 11 under the local conditions for a full ring. Each row is accounted for in [ROW_COVERAGE.csv](certificates/ROW_COVERAGE.csv), keyed to its physical line number in the unmodified [source table](certificates/DISTANCE_TWO_FRONTIERS.csv). The derived CSV states the separated region, the overlap region if any, and the exact witness and certified lower bound for each endpoint test.

## Domain under the full-ring inequalities

Use unit sides and fix the attachments on seed sides 0 and 2. Rotation gives every cyclic distance-two pair and reflection through the normal of side 1 exchanges the two orders. Write \(3\le b\le c\) after this exchange. A tile of order \(n\) must satisfy \(1/a+1/n+1/3\ge 1/2\), since either neighboring order is at least 3. For \(a>6\), this is equivalent to \(n\le U_a=\lfloor 6a/(a-6)\rfloor\). For \(a=5,6\) every finite order qualifies, and \(U_a\) is unbounded. Conversely, each pair in this domain extends to a locally compatible full ring by filling the other sides with triangles. Sides 0 and 2 are nonadjacent for these seven seed sizes. Every adjacent pair is either a pair of triangles or a tile and a triangle.

| Seed | \(U_a\) | CSV rows | Initial unbounded rows | Finite separation endpoints | Interior intersection tests | First overlapping diagonal |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | unbounded | 45 | 1 | 43 | 44 | 84 |
| 6 | unbounded | 21 | 1 | 19 | 20 | 35 |
| 7 | 42 | 21 | 0 | 20 | 8 | 23 |
| 8 | 24 | 16 | 0 | 15 | 4 | 18 |
| 9 | 18 | 14 | 0 | 13 | 3 | 16 |
| 10 | 15 | 12 | 0 | 11 | 2 | 14 |
| 11 | 13 | 11 | 0 | 10 | 1 | 13 |
| Total | | 140 | 2 | 131 | 82 | |

## Why the tests cover every order

For two outward regular polygons with a fixed common unit base, the larger order contains the smaller. For completeness, let \(\delta\) be the turn, and use an outward walk from the right end of a horizontal base, with the polygon above the base. A unit support direction up to reflection is \(u=(\sin\phi,-\cos\phi)\) for \(0\le\phi\le\pi\). The projected increments \(\sin(\phi-j\delta)\) form a nonnegative initial run, a nonpositive run, and a nonnegative final run. The final run returns to the projected initial point and so does not raise the maximum. The support is the initial projection plus the first \(\lfloor\phi/\delta\rfloor\) increments. On an open interval with this integer fixed at \(m\), the derivative of the sum is \(-\sum_{j=1}^m j\cos(\phi-j\delta)\). Pairing \(j\) with \(k=m+1-j\) gives nonnegative arguments \(A\ge B\) with \(A+B<\phi\le\pi\). Thus \(j(\cos A+\cos B)+(k-j)\cos B>0\). The middle term, if any, also has a positive cosine. When \(m=0\) the derivative is zero. New terms enter continuously with value zero. Support therefore increases weakly as the turn decreases, which proves the inclusion for integer orders. Inclusion preserves both disjointness when passing to subsets and interior intersection when passing to supersets.

1. The initial unbounded rows check \(b=40\) for \(a=5\) and \(b=15\) for \(a=6\). Their vertices lie strictly on the seed side of the supporting line of side 2. Nesting gives the same conclusion for all orders down to 3. Every attachment on side 2 lies in its closed exterior half-plane for any finite order \(c\).
2. A finite row fixes \(b\) and records \(C\). Strict closed separation at \((b,C)\) covers \(b\le c\le C\) by nesting on side 2. If \(C<U_a\), an interior point in both tiles at \((b,C+1)\) covers \(C+1\le c\le U_a\), including an unbounded interval when \(a=5,6\). For a capped row with \(C=U_a\), the upper interval is empty and needs no test.
3. The terminal row gives an interior point at \((b_0,b_0)\). Nesting on both sides covers \(b_0\le b\le c\le U_a\). The other rows verify all \(b<b_0\) consecutively.

Consequently the classified regions are exhaustive, mutually exclusive, and leave no distance-two boundary-only contacts in the exceptional range. There are 215 strict endpoint propositions: two supporting-line tests, 131 witnessed separating lines, and 82 witnessed common interior points. The diagonal order in each seed group also gives a realizable locally compatible strict overlap, so the table independently certifies sharp failure at each exceptional seed when combined with the domain argument. The analytic proof of the threshold supplies separate, smaller proof obligations than the complete frontier claim. The universal classification outside the exceptional range and the reduction of all other nonadjacent pairs remain analytic propositions.
