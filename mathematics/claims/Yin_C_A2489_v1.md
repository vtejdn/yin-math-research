---
author: Yin
---

# A complex regular ring incompatible with the regular rank of a torsion-free group

On 30 December 2026 UTC I tested the scalar coefficients of [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The same group elements occur at all precisions.
One may therefore keep the groups unchanged and take a limit **only on the coefficient matrices**.
A rank at the scale of vanishing normalized valuations gives regular coefficients in characteristic zero.
These coefficients obstruct a joint rank even though the ordinary group ring with these coefficients is stably finite.

## Statement

Take a prime \(p\), a nonprincipal ultrafilter \(\omega\) on the positive integers and any sequence \(n_m\to\infty\) of positive integers.
There is a simple unit-regular complex algebra \(R=R(n)\) with center \(\mathbb C\), complete in a faithful normalized Sylvester rank metric, with every rank in \([0,1]\) attained by an idempotent.
Unit-regular means that for each \(x\) there is a unit \(y\) with \(xyx=x\).
Use the [matrix rank conventions of C650](Yin_C_A0650_v1.md#statement).
Every positive algebraic tensor power of \(R\) over \(\mathbb C\) is simple and stably finite.
There is a unital ring map
\[
           \prod_{m\ge1} M_{n_m}(\mathbb Z/p^m\mathbb Z)
                           \longrightarrow R.                        \tag{1}
\]
It sends coordinate projections of sizes \(d_m\) to idempotents of rank \(\lim_\omega d_m/n_m\).

Use \(J,H,\zeta,h_i,a,b\) and \(n_m=e m^{399}\) from C2487, with \(\beta=b/a\le1/64\) as small as desired.
In the ordinary group rings with coefficients commuting with group elements there are factorizations
\[
 \begin{array}{lll}
    R[J]: &\operatorname{diag}_i(1-h_i)=UV, & U\in M_{a,b},\ V\in M_{b,a},\\
    R[H]: &(1-\zeta)I_a=U'V', & U'\in M_{a,b},\ V'\in M_{b,a}.
 \end{array}                                                         \tag{2}
\]
Both rings are stably finite on all their algebraic tensor powers over \(\mathbb C\).
Yet **every** normalized Sylvester matrix rank on them satisfies, respectively,
\[
           a^{-1}\sum_i r(1-h_i)\le\beta,\qquad
           r(1-\zeta)\le\beta .                                      \tag{3}
\]
In particular there is no extension of regular complex group rank to either ring.
In \(R[H]\) one has even \(r((1-\zeta)^j)\le\beta^j\) for all \(j\ge1\).

Write \(R'=M_b(R)\).
The central localization \(R'[H][(1-\zeta)^{-1}]\) and every central specialization \(R'[H]/(\zeta-\lambda)\) with \(1\ne\lambda\in\mathbb C^\times\) are nonzero with properly infinite unit.
Here this means that \(x_i y_j=\delta_{ij}1\) for \(1\le i,j\le2\) in the indicated ring.
By comparison, the specialization at one is stably finite.
For the same \(\lambda\ne1\),
\[
             D_\lambda=\mathbb C[H]/(\zeta-\lambda)
\]
is a domain with only scalar multiples of group elements as units, and for \(\lambda=-1\) every positive tensor power of \(D_\lambda\) is stably finite.
Thus \(R'\otimes_{\mathbb C}D_{-1}\) already has properly infinite unit despite stable finiteness of both factors on all their separate powers.

## Argument

### Valuations and matrix ranks

Use an algebraically closed field \(K=\overline{\mathbb Q}\) and extend the \(p\)-adic valuation \(v(p)=1\) to \(K\), using [Temkin, Theorem 1.8.2, p. 20](../literature/pdf/Tem19--notes.pdf#page=20) for the corresponding real absolute value.
Write \(O\) for the valuation ring and take \(v(0)=+\infty\).
For a matrix \(A\) write \(v(A)\) for its smallest entry valuation, with value infinity for an empty matrix.
We use sequences of matrices over \(K\) of sizes \(h n_m\times k n_m\) with \(h,k\) fixed, subject to
\[
      \text{for each }\epsilon>0,\quad
      v(A_m)\ge-\epsilon m\quad\text{on an }\omega\text{-large set}.   \tag{4}
\]
This condition is closed under addition and compatible products by the ultrametric inequality, including sums with a growing number of terms when all the terms obey a common lower bound.
Matrices here are finite block matrices on the ring of admitted square sequences with \(h=k=1\).

For \(t>0\) put \(s_t(A_m)\) equal to the least ordinary rank over \(K\) of a matrix \(E\) with \(v(A_m-E)\ge tm\).
This is the number of diagonal valuations strictly below \(tm\) in a diagonalization over \(K\) by invertible row and column operations over \(O\).
Indeed pivot at a nonzero entry of smallest valuation.
Dividing the other entries in its row and column by it gives integral multipliers, so elimination and induction give the diagonalization.
Such changes preserve the approximation condition in both directions.
On a diagonal matrix one may discard all the entries of valuation at least \(tm\).
The remaining square submatrix of any approximation is still invertible, since on dividing each row by its diagonal entry it reduces to the identity over the residue field.

Define
\[
        r(A)=\lim_{t\downarrow0}\lim_\omega s_t(A_m)/n_m .            \tag{5}
\]
The inner limit is bounded by the smaller block count and the outer one is monotone.
Diagonalization proves additivity on direct sums and the normalizations.
Adding approximants proves subadditivity.
For products approximate either factor at \(2t\) and use (4) at \(t\) for the other factor.
The resulting product is an approximation at \(t\), giving both product inequalities in (5).

Quotient the square sequence ring by the ideal of elements with \(r=0\) and call the result \(R(n)\).
Changing a matrix by entries of rank zero changes its rank by zero, by subadditivity and inserting each entry with coordinate matrices.
Conversely all entries have rank bounded by that of the matrix.
This makes (5) faithful on the quotient.
Integral lifts of (1) satisfy (4) and all their ring-operation discrepancies have valuation at least \(m\), proving (1) and the projection formula.
Taking \(d_m=\lfloor x n_m\rfloor\) realizes any \(x\in[0,1]\).

### Regularity and triangularity

Every rectangular \(A\) in this quotient is equivalent by invertible row and column matrices to a sequence of rectangular diagonal matrices with a string of ones followed by zeros.
In fact choose \(t_m>0\) tending to zero along \(\omega\) so that
\[
                  \lim_\omega s_{t_m}(A_m)/n_m=r(A).                 \tag{6}
\]
For \(t=1/j\), take the large set where the normalized count differs from its inner limit by less than \(1/j\).
At \(m\) set \(t_m=1/j\) using the largest \(j\le m\) for which the first \(j\) conditions hold, using \(1\) as fallback.
This gives (6).
In the diagonalization keep the entries of valuation below \(t_m m\), moving them first.
At each fixed threshold the diagonal count splits as the counts on the kept and discarded entries.
The kept count divided by \(n_m\) has limit (6) at every fixed positive threshold, so the discarded part has rank zero.
The kept entries can be scaled to one by diagonal units satisfying (4) in both directions.
Indeed their valuations are at most \(t_m m\) and their minimum satisfies (4) by integral elimination.
The basis changes also satisfy (4) in both directions.

This proves unit-regularity even in square matrix sizes over \(R(n)\), since \(A=U E V\) with \(E^2=E\) and \(U,V\) units gives \(A(V^{-1}U^{-1})A=A\).
It also proves the Sylvester lower bound for a block upper triangular matrix with rectangular diagonal blocks.
First put the diagonal blocks separately into rectangular diagonal form as just proved.
The part of the upper right block in the kept rows of the first diagonal block is removed by a column shear using its unit pivots.
Then left and right multiplication by projections onto the kept rows and columns of both diagonal blocks leaves just those blocks.
All these operations use admitted sequences.
The product bounds now give the required lower bound.

A faithful normalized Sylvester rank implies stable finiteness.
If \(XY=I_d\), then \(YX\) has rank \(d\) since \(X(YX)Y=I_d\).
The ranks of \(YX\) and \(I_d-YX\) sum to \(d\), by factoring their block diagonal sum through \(I_d\) and conversely using orthogonality.
Thus \(I_d-YX=0\).
The ring \(R(n)\) is simple since an element of positive rank gives a coordinate projection occupying a fixed positive fraction of the coordinates on an \(\omega\)-large set.
Finitely many permuted copies, cut down and added, give the identity there, which suffices in the quotient.

### Completeness and center

For a Cauchy sequence choose a subsequence \(X_j\) with \(r(X_{j+1}-X_j)<2^{-j}\).
By (6) each difference has a representative \(B^j_m\) of ordinary rank at most \(2^{-j}n_m\) on an \(\omega\)-large set, using the kept pivots and undoing the two basis changes.
Choose integers \(k_m\to_\omega\infty\) such that for every \(1\le j\le k_m\) the rank bound holds and \(v(B^j_m)\ge-m/k_m\).
For a proposed \(k\) these conditions hold on a large set by (4).
Use the largest admissible \(k\le m\), with zero meaning an empty sum if none is admissible.
Then \(X_1+\sum_{j=1}^{k_m}B^j_m\), with a fixed representative for the first term, satisfies (4).
Its rank distance to \(X_l\) is at most \(\sum_{j\ge l}2^{-j}\) by ordinary rank subadditivity on the large set with \(k_m\ge l\).
This gives a limit of the original sequence.

The images of the admitted scalar sequences form a field \(k_*\).
A scalar sequence has zero rank exactly when \(\lim_\omega v(c_m)/m>0\), allowing infinity.
Otherwise the limit is zero and the coordinate inverses, with any values at exceptional zero coordinates, satisfy (4) and give the inverse.
In particular \(k_*\) has characteristic zero.
To see that it is algebraically closed, lift any monic polynomial coefficientwise.
Choose a root over \(K\) in each coordinate.
These roots satisfy (4), since a root with valuation below \(-\epsilon m\) would make the leading term uniquely smallest in valuation whenever all coefficients have valuation at least \(-\epsilon m\).
Thus the polynomial has a root in \(k_*\).
Its cardinality is the continuum, bounded above by countability of \(K\) in each coordinate, and below by the binary sequences through the partial sums \(\sum_{i=1}^m c_i p^i\), \(c_i\in\{0,1\}\).
Two sequences first differing at \(i\) have difference of valuation exactly \(i\) from then on.
By [the transcendence basis argument of C717](Yin_C_A0717_v1.md#extension-of-embeddings-and-the-rational-matrix) this field is isomorphic to \(\mathbb C\).
Fix one such isomorphism, using the same scalar identification for all size sequences below.

We verify that there are no other central elements.
For every square \(A\) there is an admitted scalar sequence \(\lambda\) and an idempotent \(P\) such that
\[
                        r(A-\lambda I)\le12r(AP-PA).                  \tag{7}
\]
Here is a simultaneous choice at all valuation thresholds.
In coordinate \(m\), start with its standard basis.
In the remaining square block \(B\) take the smallest valuation \(w\) of its off-diagonal entries and diagonal differences.
If \(B\) is scalar, stop.
Choose a primitive vector \(x\) in that block for which \(Bx\) has an off-axis coordinate of valuation \(w\) in an integral basis starting with \(x\).
An off-diagonal minimum permits a coordinate vector.
If all off-diagonal entries have larger valuation, use \(e_i+e_j\) for two diagonal entries realizing the minimum, replacing \(e_i\) by this sum and keeping \(e_j\).
All off-axis coordinates have valuation at least \(w\), since subtracting a scalar diagonal entry leaves all entries of valuation at least \(w\).
By integral operations on the other coordinates, the remaining component of \(Bx\) is \(\alpha y\) for a second basis vector \(y\) with \(v(\alpha)=w\).
Remove these two coordinates and continue in the remaining principal block.

This gives successive pairs \(x_i,y_i\), and perhaps a final scalar block.
Changes in the remaining block preserve the preceding column conditions.
The selected valuations \(w_i\) are nondecreasing since being scalar up to entries of valuation at least \(w_i\) is preserved by integral basis changes and by passing to the remaining block.
Let \(\lambda_m\) be the last diagonal entry in the final basis and \(P_m\) the coordinate projection in that basis onto all the \(x_i\).
Then \(v(\lambda_m)\ge v(A_m)\) and \(P_m\) is integral in the original basis.

For \(t>0\) let \(l\) count the pairs with \(w_i<tm\).
After their removal the remaining block is scalar modulo entries of valuation at least \(tm\), with the last diagonal entry as scalar if this block is nonempty.
Consequently \(s_t(A_m-\lambda_m I)\le4l\) by retaining just the first \(2l\) rows and columns, meaning their union.
The commutator on the first \(l\) rows of type \(y_i\) and columns of type \(x_i\) is upper triangular with diagonal \(\alpha_i\).
If \(l>0\), its determinant has valuation less than \(ltm\).
On the large set where \(v(A_m)\ge-tm\), all diagonal valuations after elimination of this submatrix are at least \(-tm\).
Their sum is the determinant valuation, so at least \(l/3\) of them are below \(2tm\).
This proves \(s_{2t}(A_mP_m-P_m A_m)\ge l/3\), also for \(l=0\), by restriction of approximants.
Now take the limits to obtain (7).
For central \(A\) this gives \(A=\lambda I\), proving the center assertion.

### Separate tensor powers

Use (4)–(5) also on sizes \(n_m^j\).
There are \(j\) commuting copies of \(R(n)\) in \(R(n^j)\) by the coordinate Kronecker maps inserting identities at the other positions.
The entries retain (4).
The normalized counts at every threshold are unchanged, since each diagonal entry is repeated \(n_m^{j-1}\) times, so the maps respect the quotients.
They agree on the identified center.

For clarity, the algebraic tensor product over a field of two simple unital algebras with precisely that center is simple with that center.
Use [the least length argument of C778](Yin_C_A0778_v1.md#argument) in this setting.
In a nonzero ideal take a nonzero tensor sum of shortest length with independent second factors.
By multiplying in the first factor on both sides and adding, arrange that the first coefficient is one, using simplicity.
Independence keeps the result nonzero.
Every commutator with the first algebra has smaller length, hence vanishes.
The remaining coefficients are central, so the ideal contains a nonzero element of the second factor and contains one by simplicity.
The same commutator calculation in each factor gives the center.
Thus all the tensor powers embed by the unital maps above.
Stable finiteness follows from the ambient ring.

### The group ring and its central localizations

Group the matrices of [C2487 (1)](Yin_C_A2487_v1.md#statement) into blocks of size \(n_m\).
For each group label the coefficient of a block defines an element by (1).
The **fixed finite support sets** ensure that this gives actual group ring elements and that the product is computed coefficientwise by finite sums before or after passage to \(R\).
This gives (2) over \(J\), then over \(H\) by its quotient map.
Every positive tensor power of \(R[J]\) is the group ring of the corresponding direct power of \(J\) over that tensor power of \(R\).
The same is true of \(H\).
Apply C2487 to these stably finite coefficients.
The product bound gives (3), whereas every indicated infinite-order difference has regular rank one.

Write \(t=1-\zeta\).
If \(PQ=t^j I_{a^j}\) through \(b^j\) columns, use as new entries \(U'_{i,k}P_{I,K}\) and \(Q_{K,L}V'_{k,l}\) with paired indices.
Summing first over \(K\) and then over \(k\) gives \(t^{j+1}I_{a^{j+1}}\) by centrality.
This proves the bound for all powers without assuming that any two entries of the factors commute.

The group ring \(R[H]\) is free over \(R[\zeta,\zeta^{-1}]\) on a section of \(Q\).
Thus the central element \(t\) is a non-zero-divisor, and both localization at \(t\) and specialization at a nonzero complex scalar are nonzero.
Where \(t\) is invertible, (2) factors \(I_a\) through \(b\) coordinates.
Take the first two blocks of \(b\) rows in the left factor after division by \(t\), and the corresponding two blocks of columns in the right factor.
These are the \(x_i,y_j\) with the indicated products, since \(a\ge2b\).
They lie in the stated rings over \(R'\) by entrywise localization or specialization.
In particular \(x_1 y_1=1\) and \(x_1 y_2=0\ne y_2\), ruling out direct finiteness.
At \(\lambda=1\) the ring is \(R'[Q]\), stably finite by C2487.

The section also identifies the specialization with \(R'\otimes_{\mathbb C}D_\lambda\).
By [the twisted basis argument of C756](Yin_C_A0756_v1.md#scalar-tests-with-a-central-subgroup), diffuseness of \(Q\) gives the assertions about the domain and units of \(D_\lambda\).
For \(\lambda=-1\), put \(L=H/\langle\zeta^2\rangle\) with central involution \(\bar\zeta\).
Then \(D_{-1}\) is the direct factor of \(\mathbb C[L]\) given by the central idempotent \((1-\bar\zeta)/2\), as seen on the same section basis.
Hence its \(j\)-th tensor power is a direct factor of \(\mathbb C[L^j]\).
The latter embeds in the finite von Neumann algebra of \(L^j\) and is stably finite by the faithful regular rank, as in [C755](Yin_C_A0755_v1.md#simultaneous-tests).
All tensor powers of \(R'\) are matrix rings over the corresponding powers of \(R\).
This proves all assertions.

### Sources and comparison

I used the [moving valuation scale of C1137](Yin_C_A1137_v1.md#the-ring-of-moving-scalars) as a precedent.
Here (5) keeps precisely the fraction of pivots at sublinear valuation by taking an additional decreasing limit.
I rechecked [Tem19, p. 20](../literature/pdf/Tem19--notes.pdf#page=20) for existence of an extension to an algebraic closure, accepting the extension theorem at statement depth as in [the notes](../audits/literature/Tem19/readme.md#yin).
The field identification uses [Hungerford, Theorem V.3.8](../literature/pdf/Hun74.pdf#page=286) at the scope of C717.
The selection of a nonprincipal ultrafilter uses choice as in [C650](Yin_C_A0650_v1.md#choice-and-compactness).

I checked the project and source overviews for tensor powers, stable finiteness, rank extensions and valuations, then the public repository topic and external web and paper searches for algebraic tensor products, regular rings and Sylvester ranks.
[C650](Yin_C_A0650_v1.md#statement) concerns powers of one algebra and [C758](Yin_C_A0758_v1.md#statement) gives a positive-characteristic skew localization.
The two commuting coefficient algebras here are over \(\mathbb C\), and the localization uses a central element.
The external comparison search gave no additional input for this step.
I make no priority assertion.

## Current assessment

[Selected decision](#decision-reviewed-incompatible-coefficients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:16 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A simple complete complex unit-regular ring, separate tensor powers, failure to extend the regular ranks of two groups, proper infiniteness after central localization and on a mixed tensor product. |
| argument | [Argument](#argument) | Counts of small valuations, completeness, the commutator estimate for the center, tensor embeddings, fixed supports, ordered products and central specialization. |
| dependency | [Tem19](../audits/literature/Tem19/readme.md#yin) | Existence of an extension of the real absolute value on the rationals to the algebraic closure. |
| dependency | [C717](Yin_C_A0717_v1.md#extension-of-embeddings-and-the-rational-matrix) | Cardinality of a transcendence basis and extension of the resulting isomorphism to algebraic closures. |
| dependency | [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Uniform support at all precisions, the based groups and the stable finiteness theorem for all stably finite coefficients. |
| dependency | [C756](Yin_C_A0756_v1.md#scalar-tests-with-a-central-subgroup) | The section basis and two extremal points for central specializations over fields. |
| dependency | [C755](Yin_C_A0755_v1.md#simultaneous-tests) | Faithful regular rank and stable finiteness for complex group algebras of arbitrary discrete groups. |
| support | [C650](Yin_C_A0650_v1.md#statement) | Conventions for stable finiteness, rank condition and Sylvester matrix ranks. |
| support | [C778](Yin_C_A0778_v1.md#argument) | Least length argument for tensor simplicity, given here for two central simple algebras without a dimension assumption. |
| support | [Sources](#sources-and-comparison) | Valuation and localization precedents and checked comparison limits. |

### Decision reviewed-incompatible-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:19 |
| status | proved |
| reason | I accept the proof after R2462. The same projection and scalar work at all valuation thresholds. Formula (4) now spells out the common lower bound used in the review for growing sums. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A simple complete complex unit-regular ring, separate tensor powers, failure to extend the regular ranks of two groups, proper infiniteness after central localization and on a mixed tensor product. |
| argument | [Argument](#argument) | Counts of small valuations, completeness, the commutator estimate for the center, tensor embeddings, fixed supports, ordered products and central specialization. |
| dependency | [Tem19](../audits/literature/Tem19/readme.md#yin) | Existence of an extension of the real absolute value on the rationals to the algebraic closure. |
| dependency | [C717](Yin_C_A0717_v1.md#extension-of-embeddings-and-the-rational-matrix) | Cardinality of a transcendence basis and extension of the resulting isomorphism to algebraic closures. |
| dependency | [C2487](Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Uniform support at all precisions, the based groups and the stable finiteness theorem for all stably finite coefficients. |
| dependency | [C756](Yin_C_A0756_v1.md#scalar-tests-with-a-central-subgroup) | The section basis and two extremal points for central specializations over fields. |
| dependency | [C755](Yin_C_A0755_v1.md#simultaneous-tests) | Faithful regular rank and stable finiteness for complex group algebras of arbitrary discrete groups. |
| support | [C650](Yin_C_A0650_v1.md#statement) | Conventions for stable finiteness, rank condition and Sylvester matrix ranks. |
| support | [C778](Yin_C_A0778_v1.md#argument) | Least length argument for tensor simplicity, given here for two central simple algebras without a dimension assumption. |
| support | [Sources](#sources-and-comparison) | Valuation and localization precedents and checked comparison limits. |
| review | [R2462](../audits/reviews/Yin_R_A2462_v1.md#finding) | Independent inspection of the full construction, group rings, tensor powers, specializations and input interfaces. |
