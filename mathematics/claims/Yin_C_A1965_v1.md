---
author: Yin
---

# Directed cycles through prescribed segments at small singular values

A large positive singular mass forces short returns on the actual regular graph with signs from two low vectors at once.
For two parallel labels in a signed matrix of degree at most three one can prescribe **several directed segments**, in arbitrary directions, of a line formed by those two labels.
One pair of low vectors must work for all the segments.
For a scalar with signs as coefficients and logarithmic depth \(v\), the total number of prescribed sites can be of order \(v/\log v\) outside scales of uniformly bounded integrated mass.

A delegated researcher for Yin on 26 December 2026 UTC developed the flow, prescribed turns, cyclic zeros, deletion estimate and the honeycomb test for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
I checked these and used the sparse estimate in [C1790](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) to prescribe the simultaneous segments, including the growing number of sites and the extension to abelian orbits.

## Statement

Let \(X\) be a real group-ring matrix acting by left convolution on a countable group.
For a term \(c g\) at position \(ij\) put an edge of weight \(c\) from \((j,h)\) on the input side to \((i,gh)\) on the output side for each \(h\) in the group.
Keep parallel edges distinct.
Write \(K\) for the sum of absolute coefficients before collecting.
At \(t>0\) take the spectral projections \(P,Q\) of \(|X|,|X^*|\) on \((0,t]\), respectively.
They preserve the real spaces since the original entries are real.
For real unit vectors \(\xi\) in \(P\) and \(\eta\) in \(Q\), orient each edge \(e=(x,y)\) from input to output when \(f_e=c_e\xi(x)\eta(y)>0\), in reverse when \(f_e<0\), and discard it at zero.
Give it capacity \(|f_e|\).
The same test allows the two intervals \([0,t]\) including zero, or just the two respective kernels with \(t=0\).
The applications with omitted logarithms below always use the positive intervals.

Fix a surviving edge \(e\) from \(u\) to \(w\) in this orientation and an integer \(R\ge1\).
Remove any further family of edges of total capacity \(b\), keeping \(e\).
If no directed simple cycle of length at most \(R+1\) through \(e\) remains, then
\[
                        |f_e|\le t+b+K/R .                         \tag{1}
\]
Here \(R\) is any positive integer.
Cycles in the multigraph may use two parallel edges.
On any directed cycle of length \(2l\) the product of coefficient signs equals \((-1)^l\).
In particular, for \(X=1+g+h\) on three distinct labels, \(0<t\le1/10\) and \(p=\tau(P)>4t\), at **each** edge one can prescribe the turn at **both** endpoints.
There are low unit vectors for which the designated three-edge segment lies on a directed simple cycle of length at most \(2+\lceil16/p\rceil\).
When the two nonidentity elements freely generate a free group we have \(p\le 2t\) on that interval.

### Simultaneous prescriptions

Assume now that the group is torsion-free and the terms have coefficients in \(\{1,-1\}\).
Use \(p_x=\|P\delta_x\|^2\) at an input and \(p_y=\|Q\delta_y\|^2\) at an output, constant on each type.
On each side choose a nonempty set of at most \(m\) sites in one type, their group coordinates lying in \(aH\) for some abelian subgroup \(H\) and group element \(a\).
These choices can be different on the two sides.
Let \(p_*>0\) be the smaller of the two masses at the chosen types.
For an absolute \(C\ge2\) put
\[
        B=\frac{\sqrt{p_*/2}}m
                     \left(\frac{p_*}{C m}\right)^{m-1}.                \tag{2}
\]
Prescribe any values in \(\{0,\pm B\}\) at the chosen sites on each side.
There are real vectors in \(P,Q\) of norm at most one with exactly those values.
Use these vectors to orient the graph as above.
If
\[
                   t(1+2mB)< B^2/2 ,                               \tag{3}
\]
every edge joining two nonzero prescribed sites belongs to a directed simple cycle of length at most \(1+\lceil4K/B^2\rceil\).
The cycles avoid all prescribed zero sites.

Suppose further that all degrees are at most three, and take two terms with distinct labels at the same matrix position.
Their edges give lines, since following them alternately moves two steps by an element of infinite order.
Choose one line and a finite list of nonempty finite directed segments of it, pairwise disjoint with at least one unused site between consecutive segments.
The directions of different segments can be chosen independently.
Include in the site counts all their vertices and the nearest exterior neighbor along the line at each end, prescribing zero there.
One can also include additional sites to avoid, disjoint from the segments, subject to the same bounds on both counts and the abelian coset condition.
The line itself uses one cyclic coset on each side, since left powers of an element at a fixed site can be written as right powers of a conjugate.
Whenever (3) holds, there is **one** choice of the two vectors such that each entire segment occurs on a directed simple cycle of the indicated length bound avoiding all prescribed zero sites.
At each end of a segment the cycle takes the third edge.
The cycles for different segments need not be distinct or disjoint.

### Cost on the scales of an omitted logarithm

For \(t=e^{-v}\) let \(a(v)=\mathrm t(P)=\mathrm t(Q)\) with the summed regular trace, so the omitted negative logarithmic integral is \(\mathcal L(X)=\int_0^\infty a(v)\,dv\).
Fix \(m\ge1\) and \(0<\epsilon<1\).
Outside a measurable set \(E\) of cost
\[
             \int_E a(v)\,dv
                 \le C_{m,\epsilon,K,\mathrm{sizes}}
                     \Big(1+\sum_{Y}\mathcal L(Y)\Big),                \tag{4}
\]
with \(Y\) ranging over the single row and column deletions, all the site tests above apply with length bound \(O_{m,\epsilon,K}(e^{\epsilon v})\).
In particular every edge can be tested after prescribing zeros at up to \(m-1\) other sites on each of the two abelian orbits through its endpoints.
The set \(E\) is common to the tests.
The bound uses finite costs for a fixed input and common bounds for a family.
For the [marked rows and columns of C1917](Yin_C_A1917_v1.md#positive-singular-values) one may instead force turns at the marked endpoints of each individual edge with a length bound \(O(e^{v/2})\) and the exceptional cost there, up to a bounded initial interval.

For any signed scalar, outside a set of cost bounded just in terms of \(K,\epsilon\), one can take
\[
                 m=\left\lfloor\frac{\epsilon v}{100\log(2+v)}
                                   \right\rfloor                       \tag{5}
\]
with length bound \(O_K(e^{\epsilon v})\).
In particular the segment conclusion applies at that size to any two of three distinct labels.
These conclusions are necessary conditions for bad scales, with no assertion that the cycles suffice for a large mass.

## Argument

### Capacity of a return

The argument for (1) works with vectors of norm at most one.
The sum of capacities is at most \(K\) by Cauchy–Schwarz for every translate separately.
The signed outgoing minus incoming sums at an input and output are respectively \(\xi(x)(X^*\eta)(x)\) and \(-\eta(y)(X\xi)(y)\).
The sum of their absolute values is at most \(2t\).
Their total sum is zero by absolute convergence, so the total positive divergence is at most \(t\).
Indeed the directed balls about \(w\) of radii zero through \(R-1\) all omit \(u\).
At each such ball the original incoming capacity is at least \(|f_e|\).
The original outgoing capacity is at least \(|f_e|-t\), so the remaining outgoing capacity is at least \(|f_e|-t-b\).
Each remaining edge can leave at most one ball, since directed distances increase by at most one along that edge.
Summing gives (1).
All uses of the balls are on the actual countable graph.
A product of labels along any returning path is the identity with inverses for backward traversals.
On a directed cycle of length \(2l\) the product of coefficient signs equals \((-1)^l\), since every site value appears twice and exactly \(l\) edges are backward.
The signs of the individual values impose further restrictions.

### Turns at marked vertices and at one scalar

Use the positive spectrum setup of [C1917](Yin_C_A1917_v1.md#positive-singular-values), including its exceptional set and the sum of diagonal traces.
At \(t=e^{-v}\) outside that set the lengths of the projected sites on both sides are at least \(e^{-v/16}\).
For an edge at a marked row one may choose any one other incident input and require \(\xi\) to vanish there.
Project the first input vector off that second projected vector and normalize.
The resulting absolute root value is the area divided by the second length and is at least \(c e^{-v/4}/2\) by C1917.
At an unmarked row just normalize the first projected vector.
Independently do the same for \(\eta\) at the column.
The root capacity is at least \(c_0 e^{-v/2}\) with \(c_0>0\) depending only on the sizes.
At every sufficiently large such \(v\), (1) forces a directed simple cycle through that edge of length \(O(e^{v/2})\), for each allowed choice of the two vanishing sites.
At a marked vertex the remaining turn is forced.
The two marked vertices need not occur at the same edge.
This restriction concerns lifts of identity words, whereas C1917 controls cycles carrying nonidentity labels on the finite graph of types.
Its application to both original quantifiers uses the sparse reduction and single-deletion cost in C1917, with no change of the minimum to the one in [C1920](Yin_C_A1920_v1.md#the-minimum).

For \(X=1+g+h\) with three distinct group labels, put \(p=\tau(P)=\tau(Q)>0\).
At a row the three projected inputs all have squared norm \(p\), and their sum has norm at most \(t\sqrt p\) since
\(\|P X^*\delta_y\|^2=\tau(X P X^*)\le t^2p\).
Hence every pair has real inner product divided by \(p\) within \(t+t^2/2\) of \(-1/2\), by squaring the sum of the pair.
The same is true on the other side.
For \(t\le1/10\) either choice of a zero neighbor therefore leaves root amplitude at least \(\sqrt{p/2}\) on each side.
If \(p>4t\), **every** prescribed turn at each endpoint of **every** edge occurs on a directed simple cycle through that edge of length at most \(2+\lceil 16/p\rceil\) with the signs of the two specified projected vectors.
With the orthogonal projection procedure above, the choice of the other turn at each endpoint determines the selected vectors up to sign.
This follows from (1) with \(K=3,b=0\).
For these positive coefficients the sign product alone would require length divisible by four.
For example on the free pair the lack of cycles in the tree gives \(p\le 2t\) by letting \(R\) grow, using the same root bound.

### Interpolation on an abelian orbit

I first record the dependence on the number of terms in [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies).
For a polynomial \(F\) on the dual of a torsion-free abelian group with at most \(m\ge2\) terms and largest coefficient modulus one, Haar probability satisfies
\[
                        \Pr(|F|\le u)\le C_0 m\,u^{1/(m-1)}
                                \qquad(0<u\le1).                    \tag{6}
\]
In fact use the circle reduction and derivative decomposition there.
For exactly two terms the constant is absolute.
For exactly \(j\ge3\) terms and frequency span \(D\) the normalized derivative has at most \(j-1\) terms and largest coefficient of modulus at least \(1/2\) after shifting the frequency as there.
At threshold \(D u^{(j-2)/(j-1)}\) its low set therefore costs at most
\(2^{1/(j-2)} C_{j-1} u^{1/(j-1)}\), where \(C_{j-1}\ge1\) works up to \(j-1\) terms with exponent \(1/(j-2)\).
This also holds when the rescaled threshold exceeds one.
On the rest the monotonicity intervals in C1790 contribute at most \(C' u^{1/(j-1)}\) for an absolute \(C'\).
Thus one can take \(C_j=2^{1/(j-2)}C_{j-1}+C'\).
This gives \(C_j=O(j)\), since \((j-2)(2^{1/(j-2)}-1)\) tends to \(\log 2<1\), so \(C_0 j\) is an inductive bound for large enough \(C_0\) after finitely many indices.

The compression of \(P\) to \(aH\) in the indicated coordinate commutes with the right translations of \(H\).
It suffices to use the finitely generated subgroup of \(H\) containing the specified positions relative to \(a\).
On its dual the compression is multiplication by \(0\le h\le1\) with integral \(p_x\).
Indeed, the operator applied to the constant function determines it on characters by commutation, and boundedness and positivity give the pointwise bounds.
For any unit coefficient vector on the specified positions the squared norm after projection is \(\int |F|^2 h\), now with largest coefficient modulus at least \(1/\sqrt m\).
By (6) at most \(p_*/2\) of Haar mass has
\[
                  |F|\le\frac{1}{\sqrt m}
                            \left(\frac{p_*}{C m}\right)^{m-1}
\]
if \(m\ge2\) and \(C\ge2C_0\).
Consequently the Gram matrix of the projected sites is at least \(mB^2 I\), also for one term by direct calculation.
The evaluation map from the real range of \(P\) onto the site coordinates has a right inverse of norm at most \(1/(\sqrt m B)\), by that Gram bound.
All the involved vectors and Gram entries are real.
The desired data have norm at most \(\sqrt m B\), so the assertion follows, and the same proof applies to \(Q\).
In particular for \(m-1\) prescribed zeros this gives a power independent of all the exponents on a cyclic orbit.

### Prescribing the segments

An edge with both prescribed values nonzero has capacity \(B^2\).
Use \(R=\lceil4K/B^2\rceil\) in (1), first with no removal.
For the segments choose the value at the first vertex of each to be \(B\) and then successive signs to give the prescribed directions, using the coefficient of each edge.
The unused sites next to the ends have value zero.
At an internal vertex the two prescribed edge flows cancel in the divergence.
There is at most one further edge, hence it has capacity at most \(Bt\) by the divergence formula and the bound \(t\) on the opposite residual at a site.
Remove every such further edge, of total cost at most \(2mBt\).
No edge of a segment has been removed.
By (1) and (3), a directed simple cycle through an edge of each segment survives.
It has to follow the whole segment and use the third edge at each end by the zeros there.
The argument uses the very same residuals and removal set for all the cycles.

### The two exceptional costs

Fix \(\rho=\epsilon/(4m)\).
For a site of input type \(j\) with \(p_x\le e^{-\rho v}\), restrict the range of \(P\) to the spectral part where its projection onto the whole \(j\)-th coordinate has norm at most \(e^{-\rho v/4}\).
The trace removed is at most \(e^{-\rho v/2}\), since the trace of the compressed coordinate projection is \(p_x\).
For \(v\ge4\log(2)/\rho\) forgetting this coordinate is bounded below by \(1/2\) there.
The image is orthogonal to the kernel of the column deletion \(Y\), since that kernel becomes a subspace of the kernel of \(X\) on extending by zero.
On that image the norm of \(Y\) is at most \(2(1+K)e^{-\rho v/4}\).
By comparison of dimensions with the positive spectral space of \(Y\) up to this threshold,
\[
 a(v)\le e^{-\rho v/2}
       +\mathrm t\,\mathbf1_{(0,\,2(1+K)e^{-\rho v/4}]}(|Y|).
\]
Integration costs a constant times one plus the deletion loss, with the displayed parameter dependence.
Apply the same argument to the adjoint, then sum over types.
This proves (4) for the discarded scales after absorbing any fixed initial interval.
For the remaining scales, (2) gives \(B^2\ge c_m e^{-(2m-1)\rho v}\).
This implies (3) and the desired length estimate after a further bounded initial interval.

For a scalar discard instead all \(v\ge1\) with \(p=a(v)\le v^{-2}\), at cost at most one.
On the remaining scales, \(p_*=p\), so with (5)
\[
      -\log B^2\le \log(2m^2v^2)+2(m-1)\log(C m v^2)
                                  \le\epsilon v/2
\]
for all sufficiently large \(v\), depending only on \(\epsilon\) and absolute constants.
This gives the assertion including (3) since \(m=O(v)\).

### A test where unweighted cycles are too short

Take the actual regular trace on \(\mathbb Z^2\), with \(g,h\) its basis.
The honeycomb graph has cycles of length twelve through every prescribed three-edge segment.
Indeed the three hexagons meeting at a vertex have outer perimeter twelve, with the successive left and right turns consisting of three repeats of three turns one way and one the other way.
Reflection supplies the other sign of curvature, and the symmetries of the honeycomb act transitively on oriented edges.
Hence the condition on words and the product of signs alone gives no small-mass estimate here.

Color each copy of \(\mathbb Z^2\) by \(a-b\bmod 3\) at \((a,b)\).
The normalized projected neighbor vectors with one zero from the scalar test are small on the entire corresponding color near the root.
In fact, writing \(z,w\) for the unitary characters, on \(|1+z+w|\le t\) one has
\[
                 |zw-1|\le2t,\qquad |z^3-1|\le6t .
\]
For the first inequality subtract \(1+z+w\) from its conjugate times \(zw\).
For the second use \(|z^2+z+1|\le3t\) by subtracting \(zw-1\) from \(z(1+z+w)\).
For two sites \(x=(a,b),x'=(a',b')\) at distance \(O(R)\) in coordinates and of the same color, \(z^{a-a'}w^{b-b'}\) is a product of powers of \(zw,z^3\) with exponents \(O(R)\).
Plancherel then gives \(\|P\delta_x-P\delta_{x'}\|\le C R t \sqrt p\), and the same holds for \(Q\).
Thus the absolute value at a site of the forbidden color within distance \(R+2\) of the root is at most \(C R t\sqrt p\), and every value is at most \(\sqrt p\).

Erase one such color on each side, retaining the root edge.
The resulting graph has degree two and has no finite components.
Its color graph is \(K_{2,2}\), with exactly one edge to each opposite surviving color at every site.
In one circuit of the color graph the signed displacement is nonzero.
Indeed the two matchings use one repeated difference of colors versus the other two differences, as the table of differences on two rows and two columns modulo three shows.
The three differences correspond to steps \(0,(1,0),(0,1)\), and doubling any step differs from the sum of the other two.
Therefore the component at the root is a line.
Only erase edges to forbidden colors incident to its segment within \(R+1\) steps on that line from the root edge.
There are \(O(R)\) erased edges and they already exclude every cycle through the root of length at most \(R+1\).
Now (1) gives
\[
                  p/2\le t+C R^2t p+3/R .
\]
Taking \(R=\lfloor c t^{-1/2}\rfloor\) with a sufficiently small fixed \(c>0\) gives \(p=O(\sqrt t)\).
This is a test of the mechanism, with no claim of an improved estimate for this abelian example.


### What is missing

The part of the proof to pursue is the small total capacity of edges meeting all short directed returns at a chosen root, allowing the two root vectors to vary independently.
A cut of cost at most half the root capacity and \(R>4K/|f_e|\) is incompatible with \(|f_e|>4t\).
It would suffice to find such cuts on the scales of C1917 outside a further set of bounded integrated mass, with common constants at fixed sizes, coefficient bound and deletion costs for the uniform question, or with constants allowed to depend on the input for individual finiteness.
The abelian test uses the same Fourier projection along arbitrarily long words.
On groups without a nontrivial homomorphism to the targets of [C1359 v2](Yin_C_A1359_v2.md#consequences), the argument does not provide that propagation.
A next test would compare returns through the same prescribed turns for two different choices of the remote zero sites, by the Gram matrices of the projected sites along the returns.
Simply counting possible relators or using the sum of unrestricted capacities separately at each step loses this distinction.
The test neither folds the growing matrices of [C1222](Yin_C_A1222_v1.md#statement) nor excludes a fixed torsion-free failure.

## Current assessment

[Selected decision](#decision-reviewed-directed-returns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:28 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cycle bound, prescribed turns, interpolation, common directed returns through line segments, costs on logarithmic scales and growing scalar site count. |
| argument | [Argument](#argument) | Directed cuts, independent low vectors, sparse Gram bound with explicit dependence on the number of terms, deleting the remaining edges, exceptional integrals and the honeycomb example. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Circle reduction and derivative argument for (4) with explicit growth in the number of terms supplied here. |
| dependency | [C1917](Yin_C_A1917_v1.md#decision-reviewed-cycle-constraints) | Positive singular value projections, lower lengths and areas at marked vertices and transfer of the two minima with controlled deletion costs. |
| support | [C1920](Yin_C_A1920_v1.md#the-minimum) | Distinguishing the minimum by number of occurrences. |
| support | [C1359 v2](Yin_C_A1359_v2.md#consequences) | Group class where the needed propagation is still missing. |
| support | [C1222](Yin_C_A1222_v1.md#statement) | Growing matrix examples left outside the test. |

### Decision reviewed-directed-returns

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:33 |
| status | proved |
| reason | I accept the proof after R1932. The simultaneous segments have positive length and use the degree bound. The exceptional costs keep the original two quantifiers separate. Existence of inexpensive cuts on the remaining groups is open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cycle bound, prescribed turns, interpolation, common directed returns through line segments, costs on logarithmic scales and growing scalar site count. |
| argument | [Argument](#argument) | Directed cuts, independent low vectors, sparse Gram bound with explicit dependence on the number of terms, deleting the remaining edges, exceptional integrals and the honeycomb example. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Circle reduction and derivative argument for (4) with explicit growth in the number of terms supplied here. |
| dependency | [C1917](Yin_C_A1917_v1.md#decision-reviewed-cycle-constraints) | Positive singular value projections, lower lengths and areas at marked vertices and transfer of the two minima with controlled deletion costs. |
| support | [C1920](Yin_C_A1920_v1.md#the-minimum) | Distinguishing the minimum by number of occurrences. |
| support | [C1359 v2](Yin_C_A1359_v2.md#consequences) | Group class where the needed propagation is still missing. |
| support | [C1222](Yin_C_A1222_v1.md#statement) | Growing matrix examples left outside the test. |
| review | [R1932](../audits/reviews/Yin_R_A1932_v1.md#finding) | Independent verification of all assertions, including the common vectors, growth in the number of specified sites, both exceptional costs and the honeycomb test. |
