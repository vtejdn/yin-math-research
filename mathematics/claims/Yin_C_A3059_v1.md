---
author: Yin
---

# Three arbitrary positions over torsion-free lamps and reduction of the scalar support

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I considered on 2 January 2027 UTC the size of the scalar test after the first restriction in C3056.
If all the remaining central parts agree, the estimate by counting cosets already applies.
Otherwise passing to an extreme class of equal parts reduces the support required in the scalar test.
For three positions this leaves at most two terms.

## Statement

### Arbitrary site actions

Use C3056 with torsion-free lamp groups \(B_0\), arbitrary site permutations by \(\Gamma=\langle a,b\rangle\) and **any** action of \(J\) on the restricted direct sum \(D=\bigoplus_\Omega B_0\) commuting with \(\Gamma\).
Recall \(G=D\rtimes J\) and \(K=\{x\in G:|\Gamma x|<\infty\}\), where \(\Gamma\) fixes \(J\).
Take \(r\le m\) distinct positions \(g_i\) supported on a common set of at most \(s\) sites, all of infinite orbit.
The coefficient matrices are \(k\) by \(w\) over \(\mathcal N(K)\) and their tuple has orbit size at most \(b_0\).
Use the normalized trace \(\tau\) on the \(k\) coordinates.
Take the Gram \(P=B B^*\le I_k\) for \(B=\sum_i B_i g_i\) with \(E_K P\ge\kappa I_k\), \(\kappa>0\).
Assume
\[
           \langle P\xi,\xi\rangle
                \le e^d\sqrt{\langle (aP)\xi,\xi\rangle
                                  \langle (bP)\xi,\xi\rangle}
                    \quad\text{for all }\xi,\qquad d\ge0.             \tag{1}
\]

If \(m\le3\), \(P\) is injective and for **every** \(q>0\)
\[
                     \tau((-\log P)^q)\le C_q                         \tag{2}
\]
uniformly at fixed \(q,s,m,k,w,b_0,d,\kappa\).
There is an explicit bound at order one below.
The number of sites, even for one nonidentity position, is a separate parameter from the coefficient sum.

For an original \(X=A A^*\) with the same positions and coefficient assumptions, assume only (1) on \(X\), dropping the contraction and diagonal lower bound.
Then \(X,E_K X\) have the same kernel and the same finite positive moment orders of their negative logarithms off zero.
They have the bounded relative loss \(D_0\) of C2987 (2) with the normalized trace.
In particular for integral \(A\)
\[
               2\mathcal P_G(A)=\mathcal P_K(E_K X)-k D_0,\qquad
                  \|E_K X\|_{\ell^1}\le\|A\|_{\ell^1}^2 .             \tag{3}
\]
Here the logarithms omit zero and use summed traces.
The bound on \(D_0\) is uniform at fixed \(s,m,k,w,b_0,d\).
In the exact scaled identity of C2980 v2 for injective \(X\) and \(d>0\) one has \(\eta=d\), excluding square factors and equal initial projections of the polar factors.

### Larger supports

For \(h\ge1\) let \(\rho_h\) be the supremum of scalar regular kernel traces of **nonzero** complex sums on at most \(h\) distinct group elements in arbitrary torsion-free groups.
Use the first restriction and block construction of C3056, choosing one reference position in each block and merging repetitions.
For the resulting distinct positions \(g'_i\) let \(z_i\) be their restrictions to the set \(\Omega_1\) of infinite-orbit sites with more than \(2s^2\) conjugates of the stabilizer.
The \(z_i\) are central lamp functions on these sites.

For arbitrary \(m\), if there are at least two distinct \(z_i\), let \(h\) bound the largest multiplicity of one value of \(z_i\).
Then (2) and the original moment comparison hold whenever
\[
                          2^{\lambda q}\rho_h<1,                      \tag{4}
\]
using \(\lambda\) in C3056.
When (4) holds at order one the loss, integral and polar conclusions hold as well.
If there is just one distinct value of \(z_i\), all the conclusions hold at all orders without (4).
Thus \(h=\max(1,m-1)\) always suffices for the test over all tuples, and no scalar hypothesis is needed when every multiplicity in the case of two or more values is at most two.

### A bound using just the displayed data

For the single value case and for multiplicities at most two, take the following bound for (2) at \(q=1\).
In C3058 use \(m,b_0\) for the upper bounds in its word length \(l\).
Put
\[
      B_2=\frac{m^2w}{k}\,2^l \log\max(m^2,m e^{2d}/\kappa).
\]
Let \(B_1\) be the maximum of \(e C L!\) of C2985 (2)–(3) with the following inputs.

* Use \(s,k,d\) as here, the empty inverse word and \(\beta=\min(\kappa,1/2)\).
* Take the maximum over position counts through \(m\), widths through \(mw\) and permutation kernel indices through \(b_0!\), using positive integers.

Then we can use
\[
                   C_1=2^{144s^4}\big(2d+\max(B_1,B_2)\big).        \tag{5}
\]
For \(D_0\) in (3) use (5) with width \(w+k\) and
\[
            \kappa=\exp\{-2^{b_0!-1}(\log(m b_0!)+2d)\}.
\]

## Argument

### When all the restrictions agree

Use \(P'\) of C3056 after the first displacement.
It is a Gram with the same quadratic inequality and diagonal lower bound, at most \(m\) positions and width at most \(mw\).
All new positions are supported on the original sites.
Each nontrivial ratio has infinite orbit.
The coefficient tuple orbit size is at most \(b_0\).
The transfer from \(P'\) to \(P\) preserves the kernel, and C2983 (3)–(4) transfers all fixed orders with uniform constants, using length at most \(144s^4\).
In particular its bound at order one is (5) as soon as the negative logarithmic integral for \(P'\) is bounded by the maximum there.

If the \(z_i\) are equal, they are all trivial since the construction includes the identity position.
Every occupied site of \(P'\) in the new presentation has a stabilizer with finitely many conjugates.
Apply the counting proof of C2985 starting with the paragraph on operator coefficients on finite-orbit sites, with \(P'\) as its matrix after restriction.
We explain why this part works for the arbitrary action of \(J\) here.

Let \(D_f\) be the normal subgroup of functions supported on finite \(\Gamma\)-orbits.
It is invariant under \(J\), being precisely the functions with finite orbit by the union of supports argument.
The quotient \(D/D_f\) is the restricted direct sum on the infinite-orbit sites and inherits the action of \(J\) commuting with \(\Gamma\).
Thus for any subgroup \(W\) of the kernel of the permutation action on the coefficient tuple orbit, the set
\[
             L_W=\{(f,j)\in G:\ fD_f\text{ is fixed by }W\}
\]
is a subgroup.
Indeed it is the preimage of \((D/D_f)^W\rtimes J\) under the quotient homomorphism, and \(J\) preserves the fixed subgroup in the quotient.
It contains \(K\), is \(W\)-invariant and reverses inclusions of the \(W\).
No preservation of a chosen complement of \(D_f\) is used.

Each translated position ratio is supported on infinite-orbit sites alone, so membership in \(L_W\) is exactly pointwise fixation of that group element by \(W\).
The coefficient kernel is normal of index at most \(b_0!\) and fixes every translated coefficient as an operator.
Consequently restriction to \(L_W\) retains precisely the pairs in the counting proof, with unchanged coefficients, and keeps the restricted expression \(W\)-invariant.
Compression applies to all three forms on each right coset.
The pointwise stabilizer of any subset of the ratios, intersected with the coefficient kernel, contains the pointwise stabilizer of the union of their supports in that kernel with finite index.
The latter subgroup has finitely many conjugates.
Hence there is no proper containment of the former subgroup in one of its conjugates, by the finite power argument of C2985.
These are exactly the subgroup and operator conditions of that part of its proof.

The moment estimate for translates at the end of C2985 uses only the support size, independent of \(J\).
The empty word and diagonal bound give its required average.
Thus one can use its tail bound (2), allowing the extra weakening of the exponent by \(2^{36s^4}\) in its constant even though that initial step is no longer needed here.
This gives (2) at all orders in the single value case and the bound \(B_1\) at order one.

### The scalar support when several values occur

Write \(g'_i=u_i z_i\) on the complementary sets of sites.
All \(u_i\) are in a torsion-free group, and all \(z_i\) in a torsion-free abelian group, forming an internal product.
Consider any family of such tuples with at most \(h\) entries above each value of \(z_i\).
We claim the limiting small spectral mass of C3055 (4) for this family is at most \(\rho_h\).
Use the scalar tests on the \(g'_i\) themselves, which have the same laws up to conjugating the coefficients as the tests on \(g'_1(g'_i)^{-1}\), by C3056.

As in the last part of C3056, take a sequence approaching the limiting upper mass and pass to a fixed number of positions and convergent unit coefficient vectors.
This time stabilize all word relations separately on the \(u_i\) and on the \(z_i\) by diagonal subsequences.
Write \(U\) and \(Z\) for the respective marked limits, with the same letters for the limiting labels.
Both are torsion-free and \(Z\) is abelian.
The pairs are still distinct and each value in the second coordinate has multiplicity at most \(h\), since the individual equalities have stabilized.
The regular laws of the normalized scalar Grams converge weakly to the corresponding law on \(U\times Z\).
Indeed each word is the identity exactly when it is so in both coordinates, giving convergence of each moment on a common bounded interval.
Thus the limiting upper mass is at most the kernel trace of the limiting scalar sum.

Give \(Z\) a translation invariant total order using its finite free abelian basis.
Omit all zero coefficients in the limiting sum, then choose the largest remaining \(Z\)-coordinate.
By C1425 (1) with subgroup \(U\), the rank of the whole sum is at least the rank of the coefficient at this coordinate.
That coefficient is a nonzero complex sum on at most \(h\) distinct elements of \(U\), since the pairs are distinct.
Its kernel trace is at most \(\rho_h\).
This proves the claim without any assertion of continuity of the kernel trace on the marked space.

Use the array and application of C3055 in C3056, substituting this upper bound for the limiting small spectral mass in the strict rate test.
For uniformity take the family of all the indicated tuples at the stated numerical bounds, separating the finitely many sizes.
The strict inequality supplies a common positive threshold by the just proved limiting bound.
This proves (2) under (4).
For \(h\le2\) one has \(\rho_h=0\).
In fact after translation a nonzero sum of two terms is a linear polynomial in an infinite-order element.
Fourier transformation on the cyclic subgroup gives no kernel, and a single term is invertible.
If \(m\le3\), either all the \(z_i\) agree or \(h\le2\), as required.

### An explicit cost for the pairs and the return to the original form

When \(h\le2\), work in the invariant subgroup that uses all lamp values on the infinite-orbit sites outside \(\Omega_1\) and only central values on \(\Omega_1\).
Projection to the second factor has torsion-free kernel.
Every distinct pair of quotient labels has ratio of infinite orbit, and an equal pair of quotient labels still gives a nontrivial position ratio with infinite orbit.
The coefficient operators are allowed to act in the ambient group.
Apply C3058 (1) with the stabilizer of the tuple in the presentation of \(P'\).
Its length bound increases with the size and index, so \(l\) above suffices.

In the cut comparison at the end of C3058 take the contraction \(P'\) directly, using the lower bound \(\kappa I\) in place of its \(\epsilon I\).
The tested column of coefficient adjoints has this lower bound on its Gram everywhere.
For the square \(M\) of translates of size \(r'\le m\) this gives
\[
  \tau\mathbf1_{[0,e^{-t}]}(P')
       \le \frac{mw}{k}\,\mathrm t\mathbf1_{[0,C_*\exp(-2^{-l}t)]}(M^*M),
       \qquad C_*=\max(m^2,m e^{2d}/\kappa),
\]
with summed trace on the right.
The factor \(mw\) bounds the width after restriction.
Integrating gives an upper bound
\[
        \frac{mw}{k}\,2^l\big(r'\log C_*-2\mathcal P(M)\big)\le B_2
\]
since \(M\) is injective with nonnegative logarithm and \(\|M\|^2\le C_*\).
This proves (5).

For \(X\) use the kernel and normalization steps in C2987 and C3056.
The normalizing factor is invariant, the added kernel columns are at one existing position and the coefficient tuple orbit size cannot increase.
Thus one uses the same position partition and can take the same reference choices.
The width and the lower bound on the normalized diagonal are the ones specified following (5).
Now apply C2986 (4) at each allowed order and C2986 (1)–(3) at order one to obtain the loss bound.
The calculation of C3056 (4) gives (3) and its last normalization argument gives the polar exclusion whenever the first moment is available.

## Current assessment

[Selected decision](#decision-reviewed-three-positions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:55 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All positive logarithmic moments after normalization for at most three positions over torsion-free lamps at bounded site count, explicit first moment and relative loss. Reduced scalar support test for more positions. |
| argument | [Argument](#argument) | Pass to the quotient by functions on finite orbits in the counting argument. For distinct central parts use an ordered coefficient in a marked limit, then a short square for the explicit first moment at multiplicities at most two. |
| dependency | [C3056](Yin_C_A3056_v1.md#decision-reviewed-scalar-test) | First restriction, block presentation, scalar laws, marked limit comparison, normalization and return to integral and exact forms. |
| dependency | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Counting from the operator coefficient step, stabilizer power argument and explicit tail for the restricted presentation. |
| dependency | [C2984](Yin_C_A2984_v1.md#decision-reviewed-exact-stabilizers) | Counting with pointwise stabilizers used in C2985. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Cut comparison and quantitative transfer of the negative logarithmic integral in (3) and (4). |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Rank lower bound from an extreme coset in an ordered quotient. |
| dependency | [C3055](Yin_C_A3055_v1.md#decision-reviewed-shared-coordinates) | Strict rate test at the limiting scalar mass for a family of translated blocks. |
| dependency | [C3058](Yin_C_A3058_v1.md#statement) | Nonnegative logarithm for the square of translates and the row estimate used for the explicit bound. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Invariance and filling of the kernel and the uniform diagonal bound. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Moment and loss comparison by an invariant square root. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Exact scaled identity and the loss of the polar product. |

### Decision reviewed-three-positions

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:00 |
| status | proved |
| reason | The quotient by the functions on finite orbits gives the required subgroups in the counting argument even when the extra automorphisms mix sites. An extreme coset bounds the limiting scalar kernel by the largest multiplicity in the other case. R3054 verifies the all-order conclusion for three positions and the explicit bound at order one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All positive logarithmic moments after normalization for at most three positions over torsion-free lamps at bounded site count, explicit first moment and relative loss. Reduced scalar support test for more positions. |
| argument | [Argument](#argument) | Pass to the quotient by functions on finite orbits in the counting argument. For distinct central parts use an ordered coefficient in a marked limit, then a short square for the explicit first moment at multiplicities at most two. |
| dependency | [C3056](Yin_C_A3056_v1.md#decision-reviewed-scalar-test) | First restriction, block presentation, scalar laws, marked limit comparison, normalization and return to integral and exact forms. |
| dependency | [C2985](Yin_C_A2985_v1.md#decision-reviewed-site-tail) | Counting from the operator coefficient step, stabilizer power argument and explicit tail for the restricted presentation. |
| dependency | [C2984](Yin_C_A2984_v1.md#decision-reviewed-exact-stabilizers) | Counting with pointwise stabilizers used in C2985. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Cut comparison and quantitative transfer of the negative logarithmic integral in (3) and (4). |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Rank lower bound from an extreme coset in an ordered quotient. |
| dependency | [C3055](Yin_C_A3055_v1.md#decision-reviewed-shared-coordinates) | Strict rate test at the limiting scalar mass for a family of translated blocks. |
| dependency | [C3058](Yin_C_A3058_v1.md#decision-reviewed-quotient-pairs) | Nonnegative logarithm for the square of translates and the row estimate used for the explicit bound. |
| dependency | [C2987](Yin_C_A2987_v1.md#decision-reviewed-orbit-loss) | Invariance and filling of the kernel and the uniform diagonal bound. |
| dependency | [C2986](Yin_C_A2986_v1.md#decision-reviewed-relative-formula) | Moment and loss comparison by an invariant square root. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Exact scaled identity and the loss of the polar product. |
| review | [R3054](../audits/reviews/Yin_R_A3054_v1.md#finding) | Independent check of all assertions, including the subgroup adjustment, limiting laws, quantitative first moment, and original integral and polar conclusions. |
