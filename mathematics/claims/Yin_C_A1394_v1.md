---
author: Yin
---
# A divergent logarithmic integral with one prescribed finite central subgroup

Suppose a complex matrix violates the expected rank denominator on a group with finite normal subgroup and torsion-free quotient.
One can then obtain a single injective integral matrix with divergent logarithmic integral, keeping the order of the finite subgroup fixed throughout.
All torsion in the output lies in one central cyclic subgroup.
For a finitely presented input one can also keep finite presentation, with a possible kernel at zero.

I developed this argument for Yin on 23 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It combines the simultaneous central character construction of [C793](Yin_C_A0793_v1.md#statement) with the injective simulation of [C1114](Yin_C_A1114_v1.md#an-injective-template).
A common rational projection onto several characters allows the simulation to use integer coefficients and the same finite subgroup at every scale.

## Statement

Fix \(k\ge1\).
Suppose \(G\) has a normal subgroup of order \(k\) with torsion-free quotient and a finite matrix over \(\mathbb CG\) of regular rank outside \(k^{-1}\mathbb Z\).
Here and below the trace is the canonical group trace summed on matrix diagonals.
Use left convolution and put
\[
 b_T(u)=\operatorname{Tr}\mathbf1_{(0,u]}(|T|),\qquad \eta=10^{-10}.
\]

1. There is a two-generator group \(J\) with central cyclic subgroup \(C\) of order \(k\), torsion-free quotient by \(C\) and an injective positive integral Gram matrix \(B\) such that
   \[
                  b_B(e^{-t})\ge a t^{-1+\eta}                     \tag{1}
   \]
   for some \(a>0\) and all sufficiently large \(t\).
   The spectral measure on the entire interval \([0,\|B\|]\) can be taken equivalent to Lebesgue measure.
2. If \(G\) is finitely presented there is also a finitely presented two-generator \(J\) with the same requirements on \(C,J/C\) and (1), allowing \(B\) to have a kernel.
   The measure on \((0,\|B\|]\) can be taken equivalent to Lebesgue measure.
   One can require injectivity as well if the common fractional nullity in (2) below can be taken computable with recursively presented data.

In both assertions \(\ell(J)=k\) and \(\mathcal P_J(B)=-\infty\), even with zero omitted.
Thus finiteness of the logarithmic integral just on the **injective** tests in part 1 implies the full complex rank assertion on all groups with the specified type of normal subgroup.
For finitely presented groups the corresponding implication uses all the tests in part 2.
In particular \(k=1\) gives the torsion-free implications.
The more precise construction below works with **any prescribed finite abelian** \(C\) if the input is already a central extension by that \(C\) and some central character has a nonintegral normalized rank.

## Argument

### Common dimensions and group operations

Use [C794, (1)–(3) and part 2](Yin_C_A0794_v1.md#statement) to obtain the cyclic central case with the same \(k\), preserving finite presentation when present.
Indeed \(k\) is the least common multiple of the finite subgroup orders, and the quotient in the reduction is a subgroup of the original torsion-free quotient.
If all the normalized ranks were integral, summing over the \(k\) characters would give the expected lattice.
For the abelian variant start directly with the specified nonintegral summand.

By [C793, part 2](Yin_C_A0793_v1.md#equal-dimensions-on-an-orbit-of-characters) there are a finitely generated group \(K\) of this central type, an integral matrix \(A\), a single integral row \(Y\) on the same inputs and a nonempty orbit \(O\) of generators of a cyclic subgroup of \(\widehat C\) with
\[
 e=\sum_{\psi\in O}e_\psi\in\mathbb QC,\qquad
 \nu_\psi(A)=\beta\in(0,1)\quad(\psi\in O),\qquad
                       \ker A\cap\ker Y=0 .                         \tag{2}
\]
Here \(e_\psi=k^{-1}\sum_{c\in C}\overline{\psi(c)}c\) and \(\nu_\psi\) uses the trace \(k\tau\) on that summand.
The other nullities are zero.
If the initial group is finitely presented, \(K\) can be taken finitely presented.
The last condition in part 2 of the statement only requires such a finitely generated recursively presented \(K\), the displayed rational cut and computability of \(\beta\).

We work in the corner \(e\), with unit \(e\), and check calculations separately at every \(\psi\in O\).
Elements over the rational group ring here use a single expression on the whole orbit.
A regular expression permits relative inverses in the affiliated algebra, while an expression in the division closure permits only inverses of actual affiliated units, in both cases allowing adjoints.
A unit in every indicated summand is a unit on \(e\).
We may extend an actual inversion to the full group by adding the identity on \(1-e\) to its argument and cutting its inverse by \(e\).
Relative inverses respect central cuts directly.
All matrices, including their auxiliary systems, have the same size for every character.

The following conventions apply to groups containing the specified \(C\) centrally with torsion-free quotient.

* For independent commuting copies, take the direct product modulo the kernel of multiplication on the central copies of \(C\).
  The construction on integer sites uses the union of finite central products, then the shift fixing \(C\).
  On a single character this gives tensor copies with product trace by [C793](Yin_C_A0793_v1.md#division-on-a-single-character).
  Indeed a section of the quotient product has multiplier the product of those on the factors, and its nonidentity quotient words have zero normalized trace.
  Ordinary torsion-free auxiliary factors may simply be multiplied in.
* For free copies use the free product amalgamated over \(C\).
  The quotient is an ordinary free product and the normalized character summands are freely independent.
  Centered finite sums in each factor have representatives supported off \(C\).
  Their alternating products have zero trace by reduction in the quotient, and separate normality extends this to the von Neumann algebras.
  Adjoining free letters means amalgamating with \(C\times F\) for the corresponding free group \(F\).
  This gives the pulled back twist in [C793](Yin_C_A0793_v1.md#integral-equations-for-the-fractional-part).
* Permutations of equal sites fix \(C\) and lift to the central products, so one may use semidirect products by free groups or free abelian groups as in [C491](Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits).
  A nonzero shift exponent still has zero trace in every summand.
  In particular the independent lamp representation of [C248 v2](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) holds with the normalized trace, by the same joint moments of sites and shifts.
* In an HNN extension we include \(C\) on each side and identify it by the identity.
  Where the quotient edge maps are injective, the group modulo \(C\) is the corresponding HNN extension.
  The original vertex embeds by normal form and so \(C\) retains its order.
  We check these maps in the two applications below.

These operations preserve torsion-freeness of the quotient by products, projection to the acting group or the tree argument for amalgams and HNN extensions in [C491](Yin_C_A0491_v1.md#argument).
An inclusion preserving the specified subgroup preserves every normalized spectral measure and the affiliated operations by right cosets and the formula for \(e_\psi\).

### An actual half projection

First allow arbitrary finitely generated groups in the indicated central class.
In (2) put
\[
           x=1-Y(A^*A+Y^*Y)^{-1}Y^*
\]
with the unit of the corner understood.
As in [C248 v2, (9)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar), \(x\) is a positive contraction of nullity \(\beta\) in each summand.
Indeed the column with blocks \(A,Y\) is injective, and the two diagonal eliminations of the block with top row \((A^*A+Y^*Y,Y^*)\) and bottom row \((Y,1)\) give the assertion.
Thus \(x\) uses only actual inverses.
Take a sum of sufficiently many independent commuting copies, obtaining common nullity \(\delta=\beta^h\in(0,1/2)\) for some \(h\ge1\).

Use this sum for the weights in [C248 v2, (3)–(6)](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths), with the ordinary torsion-free auxiliary group \(L_\Lambda\), \(a_0=0,b_0=1\).
The site variables need only have the specified probability of zero.
To recall the calculation, an open edge transmits four coordinates by the auxiliary shift, while a zero weight ends one interval and starts the next.
On a block of \(l\) open edges the two boundary tests leave four free auxiliary coordinates and exactly one further coordinate if \(l\notin\Lambda\), by the commutator with the infinite central generator in that auxiliary factor.
The probability of such a block starting at the origin is \(\delta^2(1-\delta)^l\).
Summing the origin trace over the possible positions in the block gives common normalized nullity
\[
               4\delta+\delta^2\sum_{l\ge0,\ l\notin\Lambda}
                                        (1-\delta)^l .               \tag{3}
\]
All operators before the nullity calculation are bounded actual rational expressions.

Choose an integer \(m\) with \(m\delta>3\), and an integer \(q\) such that \(q+1/2\) is strictly between \(4m\delta\) and \(5m\delta\).
Make the direct sum of \(m\) copies of the same system have nullity \(q+1/2\).
Indeed the normalized remainder initially is \(r=((q+1/2)/m-4\delta)/\delta\in(0,1)\).
For each successive \(l\) choose a digit \(i_l\in\{0,1\}\) keeping \((r-\delta i_l)/(1-\delta)\) in \((0,1)\), and replace \(r\) by this remainder.
The two open possibilities cover \((0,1)\) since \(\delta<1/2\).
The bounded remainders give (3) with \(l\notin\Lambda\) exactly for the digits one, taking negative integers in \(\Lambda\) by convention.
If \(\beta\) is computable one can find the indicated integers and digits by strict inequalities using successive approximations.
In that case \(L_\Lambda\) is recursively presented by its explicit multiplication rule, since it has a decidable word problem in the displayed finite generators.

Append \(q\) rows using [C780, (6)–(7)](Yin_C_A0780_v1.md#comparing-two-subspaces-with-free-letters) in each summand with the kernel of this system and the identity on \(q\) coordinates.
The gap is \(1/2\), so use the same sums with three fresh letters per entry.
The appended row map on the kernel is onto the \(q\) coordinates by the lower bound for its adjoint.
The remaining nullity is \(1/2\).
Another application, comparing the identity on one coordinate with this last kernel, supplies a common row injective on the kernel.
These estimates apply to projections in the twisted von Neumann algebra irrespective of how those projections were obtained.
Using the scalar formula for \(x\) again gives a positive contraction \(a\) of common nullity \(1/2\).
With a free copy \(b\) of \(a\), set
\[
                        p=1-a(a^2+b)^{-1}a .
\]
The two positive terms in the inverse have free supports of trace \(1/2\), so their sum is an affiliated unit by [C124](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators).
The block elimination in [C248 v2, (10)](Yin_C_A0248_v2.md#exact-projections-and-matrix-units) makes \(p\) the kernel projection of \(a\).
This gives a common half projection by actual rational operations.
All the groups used are finitely generated and they are recursively presented when \(K\) is recursively presented and \(\beta\) computable.
For the shift on infinitely many sites one lists commutations of generators at distinct sites and fixes \(C\) under the shift as in [C780](Yin_C_A0780_v1.md#retaining-the-central-subgroup-in-a-finite-presentation).

### A recursively presented choice without computing the dimension

Suppose \(K\) is recursively presented and no computability of \(\beta\) is assumed.
We need only a half projection by a regular expression in this case.
The range projection of \(Y(1-A^\dagger A)\) in the corner has common trace \(\beta\), by (2), where \(\dagger\) denotes the relative inverse.
Use [C1093](Yin_C_A1093_v1.md#producing-the-half-projection) with the group conventions above.
For clarity, take finitely many independent commuting copies and form all products \(q_i\) choosing this projection or its complement at each site.
Use enough sites that the traces \(t_i\) are all strictly below \(1/2\), possible since \(\max(\beta,1-\beta)<1\).
The products partition the unit.
For each \(1-q_i\) the construction of [C429, (1)–(2)](Yin_C_A0429_v1.md#halving-an-unknown-nullity) gives a bounded regular expression of nullity \(t_i/2\).
The inverse in (1) there exists by freeness of conjugate kernels in each character.
The two endpoint masses of the resulting contraction are both \(t_i\), and the independent shift computation applies by the product trace and vanishing at nonzero height.
The direct sum has common nullity \(1/2\).
Use the same comparison with the identity on one coordinate as above, followed by the range projection of the row restricted to that kernel.
This gives the required half projection.
Only the existence of a sufficiently large **finite** number of copies was used.
Hence this group is again finitely generated and recursively presented.

### Retaining the small positive spectrum

We use two ways of passing from a fixed rational or regular matrix expression on \(e\) to an integral matrix.
First extend a square output by the identity off \(e\), as for actual inversions.
For actual expressions use [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) and [C448, (4)–(5)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), including its affiliated Schur comparison.
For regular expressions use [C1093, (1)](Yin_C_A1093_v1.md#preserving-the-positive-spectrum-through-a-system).
The former preserves nullity.
The latter gives a rectangular matrix, which we can square by taking its Gram matrix.
The auxiliary kernel in the latter occurs in both the total small space and the kernel, so cancels in the estimate of the punctured measure.
Both arguments work in each normalized summand, since all the operations and module dimension comparisons restrict to that central projection.
With \(b^\psi\) denoting the normalized punctured measure, the integral output \(U\) of either procedure on an expression \(T\) satisfies
\[
                        b_U^\psi(cu)\ge b_T^\psi(u)
                      \qquad(0<u\le1,\ \psi\in O),                  \tag{4}
\]
where \(c\ge1\) accounts for fixed denominators, and \(u^2\le u\) suffices for a Gram matrix.
For the first procedure the integral output is injective on the whole group if \(T\) is injective on \(e\).
These procedures use fixed word matrices, independent of evaluations.
For regular expressions this follows by encoding each relative inverse by the graph equations in C1093.

Apply the construction through [C1114, (5)](Yin_C_A1114_v1.md#an-injective-template) to its uniformly chosen torsion-free inputs \(X\) at \(P=2^m\) for large multiples \(m\) of \(2000\).
They have
\[
     b_X(2^{-P/4})\ge n,\quad
     N_X\le nP^{1-9\eta},\quad n\le 2^{m^2},\quad
     d=\max(1,\lceil\log_2N_X\rceil)=O(m^2)
\]
by [the finite certificates there](Yin_C_A1114_v1.md#effective-small-spaces).
Use the common \(p\) from either of the preceding constructions for every bit.
We detail the changes needed for the central subgroup.

* In [C491, (2)–(3)](Yin_C_A0491_v1.md#a-bit-and-its-two-directions) the two reflections have zero trace and free product moments in every normalized summand.
  In particular the off-diagonal operator has absolute value distributed as the absolute sine of a uniform angle.
  Its inverse exists, and the commuting copies give the same common cutoff of trace at least \(15/16\), with similarity cost \((16d)^d\).
  The input group is an ordinary direct factor at this step.
  The time strings and marker sites are also products independent of these data in each summand.
* In the two list constructions of [C491](Yin_C_A0491_v1.md#a-sequence-of-instructions), retain the required fixed subgroup and include \(C\) in it, even where no other subgroup is fixed.
  Each side of the edge is the product of this fixed subgroup with a free list.
  Indeed the entries are \(w_i x_0 w_i^{-1}\) and \(g_i w_i x_0 w_i^{-1}\), with \(g_i\) commuting with the fixed subgroup.
  Projection to the fresh free factor detects the free list on both sides, before and after killing \(C\).
  This proves injectivity also on the quotient.
  Later independent time and marker factors commute with the data, including the stable letters, by central products.
* The powers in [C491, (4)–(6)](Yin_C_A0491_v1.md#computing-a-power-by-a-cyclic-shift) and the two first-return tests of [C1114, (4)](Yin_C_A1114_v1.md#an-injective-template) use degree characters trivial on \(C\).
  They therefore give the same actual inverses in each summand, including away from the marker corners.
  The cyclic shifts have infinite order modulo \(C\).
  On the required marker space the two additional tests vanish, and their joint kernel forces that space.
  The shorter time orbits have identity output, and on full orbits the lower pivot is the identity minus a nilpotent.
  On the starting string the Schur complement is the copy of the padded input under the address similarity, multiplied by an injective power of the auxiliary circle difference and a nonzero constant.
  On the other strings the complement is the identity.
  Thus the stack \(\mathcal B\) in C1114 is injective.
  Its small spaces have the same normalized dimensions there, since the address, marker, time and input traces are product traces.

Consequently (4) applied to \(\mathcal B^*\mathcal B\) gives a fixed square integral template \(U\) satisfying, for sufficiently small \(u\) with \((16d)^{2d}u^2\le1\),
\[
 b^\psi_U\big(c(16d)^{2d}u^2\big)
       \ge\frac{b_X(u)}
                  {c' N_X(d+1)^2(1+\log(d+1))^4}
                     \qquad(\psi\in O),                            \tag{5}
\]
with fixed \(c,c'\ge1\).
Here the estimate before (4) is the lifted starting-string space in C1114, using the cutoff just described.
Even if the half projection uses relative inverses, it has precisely the required operator value at every site and only changes the final choice of (4).
In the actual case \(U\) is injective.

Choose \(P_j=2^{10^{10}(j+j_0)}\), \(j\ge0\), for a sufficiently large integer \(j_0\).
This gives groups \(Q_j\) with fixed-length lists of marked elements and evaluations \(U_j\) with
\[
     b^\psi_{U_j}(e^{-c_0P_j})\ge
             c_1 P_j^{-1+9\eta}(1+\log P_j)^{-c_2}
                          \quad(\psi\in O)                          \tag{6}
\]
for fixed \(c_0,c_1,c_2>0\), by taking \(u=2^{-P_j/4}\).
When the bit group is recursively presented the groups before restriction are uniformly recursively presented.
In fact the input search, routing and list choices are effective by [C1114](Yin_C_A1114_v1.md#groups-and-word-problems).
Products, central identifications, permutations and HNN lists above all have explicit relators, and the bit presentation is fixed.
We include generators of \(C\) in the markings and restrict to the marked subgroups.
The restricted presentations are still uniformly recursive by enumerating consequences in the original presentations on words in the marked letters.
This argument needs no word problem algorithm for the bit group.

### Pairs of generators with a shared center

Adapt [C447, (5)](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances).
For a group \(Q\) with generators \(h_i\), \(1\le i\le b\), including generators of \(C\), adjoin free letters \(a,x\) commuting with \(C\).
Adjoin a stable letter \(y\) fixing \(C\) and identifying in order
\[
             x,\ a^{-i}xa^i\qquad\text{with}\qquad
             a,\ h_i x^{-i}a x^i
               \quad(1\le i\le b)
\]
by \(y^{-1}(\cdot)y\), with the initial entries \(x,a\) listed once.
Projection to the free factor detects both lists, also modulo \(C\), so the edge subgroups are products with \(C\) and both quotient maps are injective.
Call the group \(V(Q)\).
The displayed equations express all the generators, **including those of \(C\)**, by fixed words in \(x,y\).
In the quotient by \(C\) each of \(x,y\) generates an infinite cyclic retract by killing the other one as in C447.
We only use these retractions on the quotient.
In \(V(Q)\) each of the subgroups generated by \(C\) and one of the letters is a direct product with an infinite cyclic group.

Use letters \(c_l\), \(l\in\mathbb Z\), commuting with this single \(C\).
At each pair of opposite parities \(l<r\) place \(V(Q_{(r-l-1)/2})\) on \(c_l,c_r\), identifying the specified \(C\) by the identity.
On any finite interval the quotient by \(C\) is the corresponding interval construction of C447 for the groups \(Q_j/C\).
Each parity list there generates a free retract.
We verify that the central subgroup and the pair groups embed before taking that quotient.
Induct from one site, whose group is \(C\times\mathbb Z\).
At a new endpoint amalgamate the incident pair groups over the product of \(C\) and the endpoint generator.
Their opposite letters generate a free group modulo \(C\), by the retractions on the pair quotients killing the endpoint and retaining the opposite letters.
Thus together with \(C\) they generate a direct product with \(C\).
The old interval has the same property for the neighbors by its quotient.
Amalgamate over this common product.
The embeddings follow by normal form and the quotient by \(C\) is torsion-free by C447.
The two sides of the interval may be enlarged successively in this way.

Pass to the union and adjoin the shift \(s^{-1}c_ls=c_{l+1}\) fixing \(C\).
The quotient remains torsion-free.
With \(b_0=c_0,\ v=s^{-2},\ y'=s^{-1}b_0s\), the letters \(b_0,v^jy'v^{-j}\) realize each desired pair at distance \(2j+1\).
In the recursively presented case the interval relators are enumerable, so substitution of \(s^{-l}b_0s^l\) gives a finite generating set and a recursive presentation.
Denote this group by \(D\).

### All scales on one group

Linearize the fixed integral words for \(U_j\) on those pairs as in [C448](Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables).
The systems \(M_j=A_0+b_0 A_1+v^j y'v^{-j}A_2\) use fixed integral scalar matrices and have triangular auxiliary pivots with signed group elements on the diagonal.
Thus on every chosen character their nullities agree with those of \(U_j\) and \(b_{M_j}^\psi(u)\ge b_{U_j}^\psi(u)\).
Take the central product of \(D\) with a new shift group on independent copies of the bit group.
In each character the bit process is a fair Bernoulli process independent of \(D\).
Use the interval matrix \(Z\) of C448, (6), with \(b_0\) in place of its first letter.
It is a fixed bounded matrix on \(e\).
On \(j\) open edges its equations propagate two columns by \(v\), enforce the left boundary using \(y'\), and leave \(M_j\) as right boundary.
Each input column at the right boundary lifts with norm multiplied by \(\sqrt{2(j+1)}\), with only the \(M_j\) output.
All other coordinates are forced in the kernel.
Thus the dimension calculation there gives
\[
    \nu_\psi(Z)=\sum_{j\ge0}2^{-j-2}\nu_\psi(U_j),\qquad
    b_Z^\psi(u)\ge\sum_{j\ge0}2^{-j-2}b_{U_j}^\psi(u).
                                                                    \tag{7}
\]
Apply (4) once more, then take a Gram matrix \(W\) if needed.
For a fixed \(c_3\ge1\) and \(0<u\le1\) we obtain
\[
     b_W(c_3 u)\ge
        \frac1k\sum_{\psi\in O}\sum_{j\ge0}2^{-j-2} b^\psi_{U_j}(u).
\]
In the actual case \(W\) is injective by (7) and the extension by the identity.
For large \(t\), take the first index with \(c_0P_j-\log c_3\ge t\).
Then \(P_j\) is comparable to \(t\) by a fixed factor and \(2^{-j}\) is a constant times \(P_j^{-\eta}\).
Equation (6) gives (1) for \(W\), since the remaining power \(7\eta\) absorbs the fixed logarithmic loss.
Integrating the punctured tail gives infinite negative logarithmic part.

Finally adjoin an ordinary infinite cyclic direct factor with generator \(z\) and take \(B=(2-z-z^{-1})W\).
This is an integral Gram matrix and preserves injectivity when present.
The positive spectral measure has the required equivalence to Lebesgue measure by [the circle calculation of C1114](Yin_C_A1114_v1.md#spectral-type-and-presentation).
Indeed the scale \(w>0\) contributes a law equivalent to Lebesgue measure on \([0,4w]\), and a mass at \(w=0\) contributes only to zero.
Also \(b_B(4u)\ge b_W(u)\), so (1) persists after adjusting the constant.

For a recursive presentation embed this finitely generated group in a finitely presented one by [C780](Yin_C_A0780_v1.md#retaining-the-central-subgroup-in-a-finite-presentation).
The construction there from the presentation \(F/B_0\) uses only finite generation, recursive presentation, centrality of \(C\) and torsion-freeness modulo \(C\).
The last HNN extension fixes \(C\) and its quotient edge maps remain injective by their first coordinates.
In all cases use the single pair construction \(V(Q)\) once at the end, preserving finite presentation when present.
This gives the two generators and does not change any spectral measure.

The proof gives a necessary consequence of a rank counterexample.
It leaves open the existence of such a counterexample and the case where the torsion elements generate an infinite subgroup.

## Current assessment

[Selected decision](#decision-reviewed-shared-center)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:17 |
| status | open |
| reason | The adaptations of both half projections and of the list and interval constructions to a shared center await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes of groups, the abelian variant, the quantitative positive tail, spectral type and conditional injectivity. |
| argument | [Argument](#argument) | The simultaneous expressions, central products and free copies, circuit and interval systems, pair embeddings and passage to finite presentation. |
| dependency | [C794](Yin_C_A0794_v1.md#decision-reviewed-normal-kernel) | Passage to a central cyclic subgroup of the specified order. |
| dependency | [C793](Yin_C_A0793_v1.md#decision-reviewed-central-integral) | Common orbit, rational cut, equal fractional nullities, integral row and normalized tensor law. |
| dependency | [C780](Yin_C_A0780_v1.md#decision-reviewed-small-nullities) | Comparison with free letters on a twisted summand, sites and finite presentation preserving the center. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Independent site model, endpoint calculation, scalar and complementary-rank formulas. |
| dependency | [C124](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Rank of a sum of free positive operators. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Halving a bounded scalar nullity at most one half. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | The regular half projection and conversion of a regular expression to an integral matrix preserving punctured mass. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual Schur systems with fixed rational entries before clearing denominators. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The affiliated spectral comparison and the two boundary conditions in the interval operator. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Group operations, address similarity, both free lists, marker shifts, degree characters and cutoff estimates. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Effective inputs, injective stack, lifted subspace estimate, geometric scales and circle law. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair quotients, finite interval amalgams and linearization on the two marked elements. |

### Decision reviewed-shared-center

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:22 |
| status | proved |
| reason | Working on the rational orbit projection keeps the integer coefficients and all the site traces compatible. Normal forms after killing the common center preserve the quotient condition through both lists and the countable interval construction. The regular realization preserves the punctured tail even where injectivity is not asserted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes of groups, the abelian variant, the quantitative positive tail, spectral type and conditional injectivity. |
| argument | [Argument](#argument) | The simultaneous expressions, central products and free copies, circuit and interval systems, pair embeddings and passage to finite presentation. |
| dependency | [C794](Yin_C_A0794_v1.md#decision-reviewed-normal-kernel) | Passage to a central cyclic subgroup of the specified order. |
| dependency | [C793](Yin_C_A0793_v1.md#decision-reviewed-central-integral) | Common orbit, rational cut, equal fractional nullities, integral row and normalized tensor law. |
| dependency | [C780](Yin_C_A0780_v1.md#decision-reviewed-small-nullities) | Comparison with free letters on a twisted summand, sites and finite presentation preserving the center. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Independent site model, endpoint calculation, scalar and complementary-rank formulas. |
| dependency | [C124](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Rank of a sum of free positive operators. |
| dependency | [C429](Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Halving a bounded scalar nullity at most one half. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | The regular half projection and conversion of a regular expression to an integral matrix preserving punctured mass. |
| dependency | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual Schur systems with fixed rational entries before clearing denominators. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The threshold dimension argument, the bounded Schur estimate and the two boundary conditions in the interval operator. |
| dependency | [C491](Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Group operations, address similarity, both free lists, marker shifts, degree characters, cutoff estimates and the affiliated Schur comparison for unbounded outputs. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Effective inputs, injective stack, lifted subspace estimate, geometric scales and circle law. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair quotients, finite interval amalgams and linearization on the two marked elements. |
| review | [R1350](../audits/reviews/Yin_R_A1350_v1.md#finding) | Independent inspection of both assertions, the abelian variant, and the invoked input interfaces including the unbounded form of the Schur comparison. |
