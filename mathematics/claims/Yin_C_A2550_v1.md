---
author: Yin
---

# Positive integral matrices with small determinant at the identity

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) I asked a strategy agent to look for reductions after the capacity bound in [C2541](Yin_C_A2541_v1.md#statement).
That investigation gave the primitive lattice restriction, the determinant two test, the qualitative support argument and the tests on the large negative examples.
I checked the argument, added a restriction using consecutive powers, made the compression effective using [C2549](Yin_C_A2549_v1.md#statement) and treated determinant three.

## Statement

Take an injective positive \(X=\sum_g X_g g\in M_n(\mathbb ZG)\) in the left regular representation, with \(G\) torsion-free.
Positivity here is needed only in that representation.
Use the group trace summed on matrix diagonals for \(\mathcal P\), omitting zero.
Consider
\[
                        D(X)=\det X_e.
\]
I obtain the following tests.

1. For \(D(X)\le2\), the logarithm is either \(0\) or \(\log 2\) in all sizes.
   The argument at two uses the right action on a system of integer inner products to force a cyclic support in the only nonconstant scalar case.
2. For \(D(X)=3\), either the logarithm is \(0\) or \(\log 2\), or it is the logarithm of a positive injective scalar with identity coefficient three and all other coefficients in \(\{0,\pm1\}\).
   The constant three is included.
3. For bounded \(D(X)\) the actual logarithm is that of an injective positive integral matrix of bounded size and coefficient sum over the same group, up to a bounded explicit additive correction.
   All bounds can be chosen effectively.
   The hypotheses impose no separate upper bound on the size, number of labels or ordinary capacity of the original matrix.
   Thus the existence of a finite uniform lower bound in the original torsion-free problem is equivalent to such a bound in terms of \(D\) alone for these positive matrices.
4. For a finite integral group-ring matrix \(Y\) of any shape, a bound on the summed trace norm \(\mathrm t|Y|\) bounds its entire coefficient sum, uniformly in the torsion-free group by [C2549 (2)](Yin_C_A2549_v1.md#statement).
   This supplies the arithmetic step in the third test.
   In particular the trace norm test can be applied to products with unrestricted cancellations as in [C2527](Yin_C_A2527_v1.md#products-and-pairings).

For the equivalence in the third test, the forward implication is the compression below.
Conversely apply the \(D\) bound to \(Y^*Y\) for any injective integral square \(Y\).
Its identity coefficient is \(\sum Y_g^*Y_g\), of trace at most \(\|Y\|_{\ell^1}^2\), hence of determinant bounded by the arithmetic and geometric mean inequality, and \(\mathcal P(Y^*Y)=2\mathcal P(Y)\).
The passage back to all inputs over the entire class, with the possible failure of complex strong Atiyah treated separately by C1114, is the [last step of C2541](Yin_C_A2541_v1.md#consequences-for-the-original-questions).
An explicit bound in either direction gives one in the other.

[C2540](Yin_C_A2540_v1.md#statement) and [C2541](Yin_C_A2541_v1.md#statement) control capacity after independent changes of scalar metric.
The present test uses a quantity **after** evaluating all the relations that determine the Gram at one site.
In particular it allows positive inputs without a given integral square root or integral Gram factorization.
For such an input its ordinary capacity is at least \(D^2\) by keeping \(X_e V X_e\) alone in the defining sum.
The opposite direction needs control of all other labels.
The analysis below eliminates a constant integral lattice and controls the actual finite support of the remaining positive Schur complement after multiplying by an integer.
This avoids the analytic power series in [C2543 (7)](Yin_C_A2543_v1.md#a-smaller-analytic-matrix-for-the-actual-negative-logarithm).

## Argument

### Reducing the determinant on a primitive sublattice

For this part no torsion restriction is needed.
Write \(A=X_e\), \(D=\det A\).
Every finite principal section is strictly positive definite by injectivity, so \(D\) is a positive integer.
For \(g\ne e\), let
\[
             T=A^{-1/2}X_g A^{-1/2},\qquad r=\operatorname{rank}T .
\]
When \(r>0\), its positive singular values \(s_i\) satisfy
\[
       s_i<1,\qquad
       \prod_{i=1}^r (1-s_i^2)\ge D^{-2},\qquad
       \prod_{i=1}^r s_i\ge 1/D.                                      \tag{1}
\]
Indeed the section on two sites has diagonal \(A,A\) and off-diagonal \(X_g,X_g^*\) in a suitable order.
Take its Schur complement and use its positive integral determinant for the first two assertions.

For the third assertion let \(K=\ker X_g,\ L=\ker X_g^*\) in \(\mathbb R^n\).
For a rational subspace \(E\) let \(D_E\) be the Gram determinant in metric \(A\) of a basis of \(E\cap\mathbb Z^n\), taking \(D_0=1\).
Extend the two primitive bases of \(K,L\) to integral bases, by the primitive basis property used in [C692](Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric).
The form \(v^{\mathsf T}X_g u\) has an invertible integral \(r\)-square residual block \(J\) in these bases and vanishes on the respective kernels.
The quotient bases on the two sides have Gram determinants \(D/D_K,D/D_L\), by orthogonal projection or the scalar Schur complement.
In orthonormal coordinates on the quotients the same block has determinant modulus \(\prod_i s_i\), since the ambient change to orthonormal coordinates gives \(T\).
Consequently
\[
                 \prod_i s_i=|\det J|\sqrt{D_K D_L}/D.
\]
This proves (1).
In particular \(4^{-r}\ge D^{-4}\) by multiplying the two product inequalities after squaring the last one.
More importantly, \(D_K D_L<D^2\) by strict contraction, so one of these two primitive sublattices **strictly decreases** the positive integer \(D\).
When \(D=1\) there are no nonidentity coefficients.

Restrict the whole form to the indicated sublattice and repeat whenever there is a nonidentity coefficient.
Restriction preserves positivity and injectivity since the embedding is given by independent scalar columns.
Primitivity is transitive, by the torsion-free quotient criterion.
After at most \(D-1\) steps we have a primitive sublattice on which **all** translates at different sites are orthogonal.
Its codimension \(h\) is at most \(2(D-1)\log_2 D\) by (1).
A zero sublattice is allowed.
In an integral unimodular basis extending it, the full matrix has the form
\[
                  \begin{pmatrix} C & B\\ B^* & F\end{pmatrix},
      \qquad C=C_e,\quad d=\det C,\qquad
                  Z=d(F-B^*C^{-1}B)\in M_h(\mathbb ZG).            \tag{2}
\]
Use \(d=1\) and zero correction if the first space is zero.
By triangular elimination \(Z\) is positive and injective.
By [bounded multiplicativity and triangular elimination](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization), including the scalar unimodular changes,
\[
                 \mathcal P(X)=\mathcal P(Z)+(1-h)\log d.           \tag{3}
\]
Indeed the two eliminating shears have logarithm zero, the constant block has logarithm \(\log d\), and scaling the second block contributes \(h\log d\).
The identity also holds for a divergent logarithm.
Use the empty logarithm zero when \(h=0\).

There is no need to estimate \(B\) separately.
The original quotient metric \(Q=F_e-B_e^*C^{-1} B_e\) satisfies \(\det Q=D/d\), and
\[
                0< Z_e=dQ-d\sum_{g\ne e} B_g^* C^{-1} B_g
                      \le dQ,\qquad
                \det Z_e\le Dd^{h-1} .                              \tag{4}
\]
Thus when \(h>0\) we have a positive integral form of bounded dimension and determinant at the identity.
An integral unimodular change makes its trace bounded in terms of \(D\).
For instance, take the lattice with this Gram matrix, which has minimum length at least one, normalize covolume to one, and use the elementary basis estimates in [C2541](Yin_C_A2541_v1.md#ranges-of-lattice-slopes).
After undoing the normalization the basis lengths are still bounded.
Apply [C2549 (2)](Yin_C_A2549_v1.md#statement) to the changed \(Z\), whose trace norm is its trace by positivity.
This proves the third test, since \(|(1-h)\log d|\le (h+1)\log D\).

### A stronger estimate on consecutive powers

Now suppose \(G\) torsion-free.
At a nonidentity label the second bound of (1) improves to
\[
             \prod_{i=1}^r (1-s_i^2)\ge 1/D,\qquad
             4^r D_K D_L\le D^3.                                     \tag{5}
\]
To see this take the determinants \(D_j\) on the first \(j\) sites \(e,g,\ldots,g^{j-1}\), with \(D_0=1\) for the empty section.
They are positive integers by independence of these sites and injectivity.
The ratio \(D_j/D_{j-1}\) is the determinant of the last \(n\)-by-\(n\) block after orthogonal projection off all preceding sites in the Gram representation by \(X^{1/2}\).
These ratios are nonincreasing, since one can right translate the last site back to the identity and then the preceding sites form an increasing list.
For each vector of last coefficients the squared distance to the increasing span is nonincreasing, so the positive matrices decrease in form order and hence in determinant.
A ratio below one would force the determinants to tend to zero.
Thus \(D_2\ge D_1=D\), proving the first assertion by the two-site calculation.
Multiply it by the square of the exact product involving \(|\det J|\) to obtain the second one.

At every nonconstant restriction in the earlier process we can therefore arrange
\[
      D_{\rm next}\le \frac{D^{3/2}}{2^r},\qquad
      D_{\rm next}\le D(1-D^{-1/r})^{r/2}.
\]
In this display \(D\) refers to the current determinant.
The second inequality follows by bounding the arithmetic mean of the \(1-s_i^2\) below by \(D^{-1/r}\), then applying the arithmetic and geometric mean inequality to the \(s_i^2\).
Use the smaller of \(D_K,D_L\) and its bound \(D\prod_i s_i\).
In particular \(D-D_{\rm next}\ge r/4\).
Indeed \(r\le 2\log_2 D\le2D\) by (1), and \(1-(1-D^{-1/r})^{r/2}\ge1-\exp(-r/(2D))\ge r/(4D)\).
Thus \(h\le4(D(X)-1)\) in (2), and we can use this throughout for torsion-free groups.

### At determinant two the nonconstant scalar is cyclic

Suppose \(D=2\) and \(X\) is nonconstant.
By (5) the first step has \(r=1\), and the smaller kernel determinant is one by strict decrease.
This gives a constant pivot and leaves a positive injective scalar with identity coefficient at most two and the same logarithm.
A constant original \(X\) gives \(\log D\).
The case of scalar identity coefficient one is already constant by (1).

Take now \(x_e=2\) with some other coefficient nonzero.
Let \(v_b=x^{1/2}\delta_b\) in the real Hilbert space, and write \(v_b\cdot g=v_{bg}\) for the action by right translation.
All the inner products are integers and depend only on the quotient of the two indices, since \(x\) acts by left convolution.
The vectors have squared norm two and every finite sublist at distinct sites is independent.
Choose \(t\ne e\) with \(x_t\ne0\) but \(x_{t^j}=0\) for \(|j|>1\), by taking the last positive power in the support along any nonidentity support element.
Torsion-freeness and finite support permit this choice.
Since \(|x_t|<2\), choose \(\epsilon=\pm1\) so that \(w_j=\epsilon^j v_{t^j}\) have inner product \(-1\) at adjacent indices.
Their Gram matrix is exactly that of \(e_j-e_{j+1}\) in \(\ell^2(\mathbb Z)\).
These differences span a dense subspace since a square summable constant sequence vanishes.
The corresponding isometry gives an orthonormal family \(a_j\) with
\[
                   w_j=a_j-a_{j+1},\qquad a_j\cdot t=\epsilon a_{j+1}.
\]
The second equality follows by applying the action to the dense family of differences.
Also \(a_j\) is the weak limit of \(\sum_{i=j}^N w_i=a_j-a_{N+1}\).

Every \(a_j\cdot g\) therefore pairs integrally with every \(v_b\), by this weak limit of integer pairings.
A second application of the weak limit gives integral pairings between any two translated \(a_j\)'s.
Their real lines thus coincide or are orthogonal.
Each \(v_b\) is supported on exactly two distinct such lines with coefficients of modulus one.

Every such line belongs to only finitely many of the pairs.
Fix an incident \(v_b\).
Only finitely many vectors have nonzero inner product with \(v_b\), by finite support.
Every other incident vector orthogonal to \(v_b\) must have the same pair of lines, and at most two vectors in total can have that pair by independence.
The stabilizer of the line permutes its finite nonempty list of incident sites and acts freely on sites.
It is finite and hence trivial.
All these lines form one orbit since \(a_j\cdot t=\epsilon a_{j+1}\).
Indexing by the right translates of the line of \(a_0\), the pair for \(v_b\) is exactly \(\{b,tb\}\).
It follows by intersecting with \(\{e,t\}\) that the only possible nonidentity labels of \(x\) are \(t,t^{-1}\).
Thus \(x=2\pm(t+t^{-1})\) and \(\mathcal P(x)=0\) by the infinite cyclic integral of \(2\log|1\pm z|\), as in [C2542 (8)](Yin_C_A2542_v1.md#integral-pencils).

### At determinant three it suffices to treat a signed scalar

A constant matrix of determinant three has the same logarithm as the constant scalar three.
Otherwise take a nonidentity label in (5).
Then \(r\le2\).
When \(r=1\) the smaller determinant is at most two, and when \(r=2\) both kernel determinants are one by \(16D_K D_L\le27\).
In the former case the chosen sublattice might still have nonconstant coefficients.
If so its determinant must be two.
We give the reduction in that case separately below.

First suppose the chosen sublattice has constant restriction.
When \(r=1\) we obtain a scalar as in (2)–(4), with \(h=1\) making the logarithmic correction zero and its identity coefficient at most three.
When \(r=2\) we have \(d=1\) and a positive injective two by two matrix of identity determinant at most three.
In the remaining case just mentioned, continue the restriction once more on the determinant two sublattice.
Its additional codimension is one and its new determinant is one.
Thus we reach precisely the same two by two problem, again with zero logarithmic correction.

For this last problem take a shortest nonzero integer vector in the identity metric, complete to an integral basis and reduce the other vector along the first so that the absolute inner product is at most half the first squared length.
The Gram determinant is at least three quarters of the fourth power of the shortest length by minimality.
Hence its square is one or two.
If it is one, its scalar diagonal entry is constant by (1), and (2)–(4) again give a scalar of identity coefficient at most three without a logarithmic correction.
Otherwise both squared lengths must be two and the absolute inner product one, since a second squared length of at least three would give determinant at least five.

Write the matrix in this basis as
\[
                        \begin{pmatrix}x&y\\ y^*&z\end{pmatrix}.
\]
If \(x\) is constant use (2)–(4) with \(d=2,h=1\).
Otherwise we have proved \(x=P^*P\), \(P=1\pm t\) for a group element \(t\) of infinite order.
Here \(P\) is injective with dense range.
Positivity gives a bounded operator \(W\) with \(P^* W=y\).
Indeed \(|\langle \eta,y\xi\rangle|\le\|P\eta\|\langle\xi,z\xi\rangle^{1/2}\), so representation of the bounded functional on the dense range gives \(W\xi\), of norm at most \(\langle\xi,z\xi\rangle^{1/2}\).
Uniqueness gives equivariance, and \(W\) is integral of finite support.
To see this apply \(P^* W=y\) to \(\delta_e\).
On every orbit of left multiplication by \(t\) the resulting square summable sequence for \(W\delta_e\) is constant up to sign on both tails and hence vanishes there.
It vanishes on all orbits missing the support of \(y\delta_e\), and the recursion from a zero tail on each remaining orbit gives only integers.

Put \(Z=z-W^*W\ge0\).
The original two by two matrix is \(A^*\operatorname{diag}(1,Z)A\) with \(A=\left(\begin{smallmatrix}P&W\\0&1\end{smallmatrix}\right)\).
It has full trace rank, so \(Z\) is injective by the rank bound on a product.
The triangular formula gives \(\mathcal P(A)=0\), hence the original logarithm equals \(\mathcal P(Z)\).
Now \(Z_e\le2\) and the result for determinant at most two applies.

Finally suppose a positive injective scalar \(x\) has identity coefficient three.
Every other coefficient has absolute value at most two by strict positivity on two sites.
If \(x_g=2\epsilon\) for \(\epsilon=\pm1\), use \(V=1-\epsilon g\).
The positive injective scalar \(V^* x V\) has identity coefficient \(6-4=2\), with logarithm unchanged since \(g\) has infinite order.
This proves the stated reduction.
It includes the original injective signed trinomials via their Gram elements, and it gives no general lower bound for the remaining scalars.

### What would make the transfer a counterexample

It suffices to realize increasingly negative logarithms on positive integral matrices of bounded \(D\) with no bound on width.
The following tests constrain direct uses of the existing examples.

For any injective integral \(B\) of order \(n\), with augmentation nullity \(a\) over \(\mathbb Q\),
\[
                          D(B^*B)\ge 2^a.                            \tag{6}
\]
To verify this, stack all \(B_g\) into an integral matrix \(W\).
One can select a basis of \(n\) rows with one from each output coordinate.
For any set of \(j\) output coordinates the available rows span at least \(j\) dimensions.
Otherwise the corresponding part of \(B\) factors through fewer than \(j\) scalar coordinates, contradicting dense range by trace dimension.
Apply the [independent row argument of C2054](Yin_C_A2054_v1.md#one-marked-letter-in-each-row), a special case of the [rank-one matroid intersection theorem in Gurvits, Theorem 2.7](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property).
Here each list contains the rows for all the labels.
The same induction applies since a tight proper nonempty set permits passage modulo its span, and otherwise every proper nonempty set has one dimension to spare.

The rows outside that basis have rank at least \(a\), since their sums in the respective coordinates added to the selected rows give the augmentation.
Choose \(a\) independent outside rows.
Any subset extends to a basis using only the first selected rows, giving at least \(2^a\) distinct nonzero maximal minors.
Cauchy–Binet gives (6) from \((B^* B)_e=W^*W\).

The [invertible pencils of C2542 (9)](Yin_C_A2542_v1.md#bounded-inverses-on-the-same-group) have augmentation nullity \(N\).
Indeed the pivot is nonzero over \(\mathbb Q\), whereas every \(2-h_i-h_{\sigma(i)}\) augments to zero, and the auxiliary steps on the generators have invertible augmentation pivots.
Thus even arbitrary invertible integral left and right changes, identity stabilizations, relabeling by group homomorphisms preserving injectivity and passage to overgroups cannot make \(D\) bounded for the resulting integral Grams.

The [congruence examples of C2495](Yin_C_A2495_v1.md#two-tests-on-a-fixed-finitely-presented-group) with identity augmentation avoid this nullity.
However, for any positive injective \(X\) congruent to a constant modulo \(q\ge2\), each nonzero \(X_g\) with \(g\ne e\) forces \(D>q^{\operatorname{rank}X_g}\).
Indeed the matrix \(J\) in (1) is then divisible entrywise by \(q\).
Thus growing moduli are also excluded as long as that congruence is retained.

A further obstruction applies even after losing every congruence.
Suppose \(X\ge sH\) for \(s>1\) and a nonzero positive integral \(H\) with no injectivity assumption on \(H\).
For every invertible integral change \(V\) over an overgroup,
\[
                     D(V^*XV)\ge s^{\operatorname{rk}H}.             \tag{7}
\]
Here rank uses the summed regular trace.
Put \(M=(V^* H V)_e\), \(A=(V^* X V)_e\).
The ordinary rank \(r\) of \(M\) is at least \(\operatorname{rk}H\), since a vector in its kernel placed at one site and every right translate lie in the kernel of \(V^*HV\) by positivity.
In a unimodular basis starting with the primitive kernel lattice of \(M\), the restriction of \(A\) there has determinant at least one.
The Schur complement of that restriction dominates \(s\) times the complementary block of \(M\), by minimizing the form inequality \(A\ge sM\) over the first coordinates.
The latter block of \(M\) has determinant at least one.
This proves (7) and also allows stabilizing by identities on \(X\) and zeros on \(H\).

Consider [C2495 (1)–(4)](Yin_C_A2495_v1.md#statement) with the fixed modulus \(r=1\), \(Q=2^m\), \(A=2^{-m}\), \(C=1\), \(\Lambda=1\), \(\delta=1/4\) and \(j=J\).
The coefficient sum is polynomial in \(m\), and (4) there gives an upper bound \(-Jm\log2+O(k\log(2+m))\) for the logarithm.
In [C2495 (11)](Yin_C_A2495_v1.md#integral-lifting-and-the-complementary-spectrum) any extra growing positive multiplier of the nonzero \(H_J\) incurs (7).
Instead take the **least integer** \(b\) for which \(I+Z_1+b H_J\) is strictly positive with bounded inverse.
Such a least integer exists and has polynomial absolute value, since \(H_J\) has a polynomial lower gap on the nonempty complement of \(E_J\) and \(I+Z_1\) acts by \(2^{-m}\) on \(E_J\).
The resulting \(X_m\) still has at least \(J\) units of mass at \(2^{-m}\) and polynomial norm, which suffices for the same logarithmic upper bound.
It cannot dominate \(sH_J\) for any \(s>1\), by minimality and the gap off \(E_J\).

The next test is to reduce this positive form by integral rows \(R\) satisfying \(\|R X_m^{-1/2}\|<1\).
Replace the current \(X\) by \(X-R^*R\), updating the test at each step.
The norm condition is exactly strict positivity with bounded inverse after subtraction, by conjugation by \(X^{-1/2}\).
Each nonzero row decreases the positive integer \(D\) strictly, and the logarithm cannot increase by the singular count comparison for ordered positive matrices.
Indeed the identity coefficient decreases by a nonzero positive semidefinite matrix, and positive spectral upper counts are monotone since the spectral subspace above a threshold for the smaller operator intersects the spectral subspace at or below it for the larger operator trivially.
Also allow identity summands, torsion-free overgroups, and congruences by products of elementary integral shears, signed permutations of group elements and constant unimodular matrices.
The latter changes preserve the logarithm.
Minimize \(D\) over all finite such sequences, including the empty sequence.
The minimum exists by well-ordering, without an assertion of computability.
At a minimum no such nonzero row exists even in any further torsion-free overgroup.

All subtractions admit a single simultaneous test.
Work in the final overgroup and pull each row back by the inverse of the product of the preceding changes, padding by zeros for later identity summands.
Indeed \(V^*YV-R^*R=V^*(Y-(RV^{-1})^*(RV^{-1}))V\).
Thus the final input is congruent to \(X_m\oplus I-S^*S\) for the stack \(S\) of pulled back integral rows.
Strict positivity forces every column of \(S\) at an added identity coordinate to vanish, since its squared norm on an identity-site vector would be an integer strictly below one.
Discard these zero columns.
Conversely any stack satisfying \(\|S X_m^{-1/2}\|<1\) works, since subtracting just a subset of its rows leaves a larger positive form.
In particular
\[
        \|S\|_{\ell^1}\le\mathrm t(S^* S)\le\mathrm t X_m,\qquad
                         \|S E_J\|<2^{-m/2}.                         \tag{8}
\]
The first inequality uses integral coefficients and the last uses \(X_m E_J=2^{-m} E_J\).
The entire stack therefore has polynomial coefficient sum, irrespective of how many changes, extra coordinates or overgroup labels are allowed.

Even the existence of a first admissible nonzero row can be tested on the subgroup generated by the coefficients of \(X_m\).
Call this subgroup \(K\).
Write an overgroup row as \(\sum_b b R_b\) over distinct left cosets \(bK\), with \(R_b\) over \(K\).
On inputs supported on \(K\), the outputs \(bR_b X_m^{-1/2}\) have disjoint supports.
Hence every nonzero \(R_b\) passes the original strict norm test on \(K\), and any such row over \(K\) works in the overgroup by right cosets.
This only settles existence of a subtraction.
It gives no reduction of the final change of basis to \(K\).

If these minima stay bounded on any unbounded subsequence of \(m\), (2)–(4) and the trace norm test give a fixed-size counterexample to uniformity.
Indeed \(J\ge3k/4\), so the logarithms tend to minus infinity even before division by the original size, and identity padding permits a common reduced size.
All final groups on the subsequence can also be taken inside their restricted direct product, which stays torsion-free.
A way to disprove this particular plan is to force large determinants of the integer inner products in every basis even after these subtractions.
The first concrete candidates for subtraction are the rows used to define \(H_J\) in [C2495 (10)](Yin_C_A2495_v1.md#gaps-for-a-nested-family-of-kernels), since they vanish on the expensive inverse part \(E_J\).
They still have to pass the norm test on its complement, and (7) for other positive minorants may continue to apply.
I have no bound on these minima.
A failure of this construction alone would leave both original questions open.
In particular the argument does not pass from unbounded losses on differing markings to an individual divergent matrix.

## Current assessment

[Selected decision](#decision-reviewed-identity-determinant)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:34 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four tests, effective reduction under a bound at the identity, the classifications through determinant three, obstruction estimates and conditional counterexample criterion. |
| argument | [Argument](#argument) | Primitive kernels, powers at one label, cyclic and two-dimensional cases, subtractions and tests (1)–(8). |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | The integral matrix bound (2) for the trace norm, uniform in all dimensions. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Lattice basis bound, rank reduction for the entire torsion-free class and the conditional use of C1114. |
| dependency | [C2540](Yin_C_A2540_v1.md#decision-reviewed-capacity-gap) | Capacity convention and the defining comparison. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Integral basis property of primitive sublattices. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Multiplicativity and logarithms of bounded triangular matrices, including a divergent case. |
| dependency | [C2542](Yin_C_A2542_v1.md#decision-reviewed-fixed-hyperbolic-prices) | Infinite cyclic factor, the fixed-group examples, prime power pivot and auxiliary steps. |
| dependency | [C2495](Yin_C_A2495_v1.md#decision-reviewed-low-spectra) | Projections, spectrum and positive complementary correction in (1)–(4) and (8)–(11) there. |
| support | [C2054](Yin_C_A2054_v1.md#decision-reviewed-fixed-marking) | The independent row selection applied to coefficient labels, with the induction recalled here. |
| support | [Gur04](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property) | Attribution for independent row selection in the rank-one matroid intersection theorem. |

### Decision reviewed-identity-determinant

| Field | Value |
| --- | --- |
| date | 2026-12-30T13:39 |
| status | proved |
| reason | I accept the effective reduction, the logarithms at determinant at most two, the remaining scalar test at three and the conditional criterion. The last criterion leaves the minima on the proposed sequence unbounded or bounded as an open question. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four tests, effective reduction under a bound at the identity, the classifications through determinant three, obstruction estimates and conditional counterexample criterion. |
| argument | [Argument](#argument) | Primitive kernels, powers at one label, cyclic and two-dimensional cases, subtractions and tests (1)–(8). |
| dependency | [C2549](Yin_C_A2549_v1.md#decision-reviewed-logarithmic-support) | The integral matrix bound (2) for the trace norm, uniform in all dimensions. |
| dependency | [C2541](Yin_C_A2541_v1.md#decision-reviewed-finite-tuples) | Lattice basis bound, rank reduction for the entire torsion-free class and the conditional use of C1114. |
| dependency | [C2540](Yin_C_A2540_v1.md#decision-reviewed-capacity-gap) | Capacity convention and the defining comparison. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Integral basis property of primitive sublattices. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Multiplicativity and logarithms of bounded triangular matrices, including a divergent case. |
| dependency | [C2542](Yin_C_A2542_v1.md#decision-reviewed-fixed-hyperbolic-prices) | Infinite cyclic factor, the fixed-group examples, prime power pivot and auxiliary steps. |
| dependency | [C2495](Yin_C_A2495_v1.md#decision-reviewed-low-spectra) | Projections, spectrum and positive complementary correction in (1)–(4) and (8)–(11) there. |
| support | [C2054](Yin_C_A2054_v1.md#decision-reviewed-fixed-marking) | The independent row selection applied to coefficient labels, with the induction recalled here. |
| support | [Gur04](../audits/literature/Gur04/Yin_U001.md#edmonds-rado-property) | Attribution for independent row selection in the rank-one matroid intersection theorem. |
| review | [R2529](../audits/reviews/Yin_R_A2529_v1.md#finding) | Independent verification of all four tests, estimates (1)–(8), the multiplicity calculation, changes of basis and simultaneous subtraction. |
