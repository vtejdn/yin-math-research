---
author: Yin
---

# Brown limits in probability for fixed affine realizations with affiliated inverses

<a id="statement"></a>
## The denominator determines the admissible dimensions

Use the [fixed-law Wigner model](Yin_C_F0385_v15.md#statement), with centered diagonal laws and any cross-size coupling.
Let \(s\) be the free standard semicircular family in a finite von Neumann algebra with faithful normal tracial state \(\tau\).
Consider the fixed realization
\[
 R=D-CQ^{-1}B
\]
with complex affine blocks in the selfadjoint letters, of compatible sizes, with \(D\) of size \(m\) and \(Q\) of size \(h\), both square.
Assume \(Q(s)\) has trivial kernel.
Equivalently here, its normalized Fuglede--Kadison determinant is positive.
Use the affiliated algebra for the inverse and normalized traces in all square corners.
The finite evaluation means this particular Schur complement where the inverse exists.

Apply the [fixed-law parity criterion](Yin_C_F0385_v16.md#statement) to \(Q\).
Use all dimensions in the absence of an obstructed block and the even dimensions otherwise.
On the latter branch \(Q(W^{(N)})\) is singular almost surely at every odd size.
On the selected dimensions the probability of invertibility tends to one.
If \(Q(s)\) has bounded inverse, all dimensions are selected.

On the selected dimensions let \(T_N=R(W^{(N)})\) on invertibility and set \(T_N=0\) otherwise.
Write \(\mu_N\) for its probability eigenvalue measure and \(\mu\) for the Brown measure of \(R(s)\).
Then
\[
 \mu_N\Rightarrow\mu\quad\text{in probability},\qquad
 \frac{1}{mN}\log|\det(T_N-wI)|\longrightarrow
 (\operatorname{tr}_m\otimes\tau)\log|R(s)-wI|
 \quad\text{in probability in }L^q(D_\rho)
\]
for every finite \(q\ge1\) and every disk \(D_\rho=\{w:|w|<\rho\}\) of finite positive radius.
Weak convergence in probability uses the topology of weak convergence of probabilities.
Consequently the mean measures converge weakly as well.
Any measurable finite matrix assignment on the exceptional singular event gives the same conclusions on the selected dimensions.

This includes every fixed matrix polynomial through all dimensions.
It gives a partial result for [F0012, Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
It leaves open eventual invertibility in the bounded free regime without universal invertibility, behavior on obstructed odd sizes after regularization, and almost-sure convergence in general.

<a id="proof"></a>
## The affiliated Schur identity

A shrunk coefficient subspace for \(Q\) would send its free module into one of strictly smaller trace dimension, giving a kernel by polar decomposition.
Conversely a nonzero kernel forces zero determinant.
The [affine determinant theorem](Yin_C_F0385_v15.md#statement) thus gives the asserted equivalence for the free semicircular inputs.
The [affiliated logarithm rules](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) give \(Q(s)^{-1}\) and \(R(s)\) finite positive logarithmic parts.
These rules apply to all the matrix amplifications here.
In particular [Haagerup and Schultz, Theorem 2.7, pp. 7–8](https://arxiv.org/pdf/math/0605251#page=8) gives a probability Brown measure with finite positive logarithmic moment, its stated logarithmic potential and the distributional Laplacian identity.
We use the established theorem at that statement, checked in the author text for operators of determinant class in a finite von Neumann algebra with faithful normal tracial state.
Its proof was not re-audited.

Put \(L_w=\left(\begin{smallmatrix}D-wI&C\\ B&Q\end{smallmatrix}\right)\).
The factorization
\[
 L_w=
 \begin{pmatrix}I&CQ^{-1}\\0&I\end{pmatrix}
 \begin{pmatrix}R-wI&0\\0&Q\end{pmatrix}
 \begin{pmatrix}I&0\\Q^{-1}B&I\end{pmatrix}
\]
holds in the logarithmic class at the free input and at each invertible finite evaluation.
Each shear is conjugate to its inverse by the diagonal sign unitary, so its determinant is one by multiplicativity.
Writing \(l(A)\) for log determinant with normalized trace in its own size gives
\[
 m\, l(R-wI)=(m+h)l(L_w)-h\,l(Q).                         \tag{1}
\]
The denominator term is finite in these uses.
The free left side is finite for almost every \(w\) by the Brown representation and local integrability of the kernel.
In particular for those levels \(L_w\) has no shrunk subspace.

<a id="parity"></a>
## Odd sizes and a bounded free inverse

Since \(l(Q(s))\) is finite, the [parity criterion](Yin_C_F0385_v16.md#statement) proves the assertions on finite invertibility probabilities.
In the all-size case fix one odd size with an invertible realization satisfying the axis and zero-diagonal restrictions of the laws.
Such a choice exists by positive probability and the almost-sure restrictions.
At that tuple \(\det L_w\) has leading coefficient, up to sign, the nonzero determinant of \(Q\).
Outside its finite root set, an obstruction for \(L_w\) would force zero at this very tuple by the transpose identity in the criterion.
Thus the selected dimensions for the denominator work for \(L_w\) at almost every level.
In the even-only case the even dimensions already suffice for any such pencil.

To exclude an obstruction for a boundedly invertible \(Q(s)\), suppose one of its blocks is obstructed.
Test the whole pencil on auxiliary independent real Gaussian symmetric matrices for the real colors of that block, and purely imaginary Gaussian Hermitian matrices for its imaginary colors.
Take real Gaussian symmetric matrices for unused colors.
Use the exact \(\mathrm{GOE}(N,1/N)\) and \(\mathrm{GOE}^*(N,1/N)\) conventions of [Schultz, definitions (iv)–(v) and Theorem A, pp. 2–3](https://arxiv.org/pdf/math/0308192v1#page=3).
The identity on the obstructed block only uses the transpose signs, so the new tuple still forces singularity for every odd \(N\).

The cited theorem gives almost-sure norm convergence of every scalar polynomial to its norm at free standard semicirculars.
Its hypotheses concern precisely these independent Gaussian families and a faithful free model.
We accept this established input after checking the statement and ensemble conventions, without re-auditing its proof.
On a path of this convergence, evaluation defines a unital isometric star homomorphism of the generated free \(C^*\)-algebra into the bounded matrix sequences modulo the norm-null sequences.
Indeed the quotient norm is the limsup, so polynomial evaluation descends and extends by continuity.
Matrix amplification is contractive and the amplified quotient identifies with the corresponding quotient of block matrices by taking entries in the fixed auxiliary size.
Consequently, for \(c>0\) sufficiently small,
\[
 \limsup_N \|I-cQ_N^*Q_N\|
 \le\|I-cQ(s)^*Q(s)\|<1
\]
on the auxiliary path.
This contradicts the forced odd singularities.
The Gaussian argument only excludes an algebraic obstruction in the original block test.

<a id="planar"></a>
## From typical levels to the plane

At almost every fixed \(w\), apply the [probability limits](Yin_C_F0385_v16.md#statement) to the two affine pencils on the same selected dimensions.
The singular-denominator event has probability tending to zero.
Thus (1) yields convergence of the ordinary potential in probability at each such level.
For any fixed disk, bounded convergence and Fubini give convergence to zero in expectation of the area integral of the absolute potential difference clipped at one.
Ignore planar null sets where a difference is undefined.
Every subsequence therefore has a further subsequence with convergence in planar measure almost surely on all integer disks, by choosing summable expectations on increasing disks.

On such a path the [centered kernel estimate](Yin_C_F0393_v1.md#kernel) bounds the potentials minus their respective scalar positive logarithmic moments in every finite disk \(L^p\), uniformly in the probabilities.
These scalar moments are bounded along the subsequence.
Otherwise along a further subsequence they would tend to infinity, and the bounded centered \(L^1\) norms would force the potentials to tend to infinity in measure on the unit disk, contradicting the finite almost-everywhere limit.
For \(p>q\) the resulting uniform \(L^p\) bound and convergence in measure give \(L^q\) convergence by truncation.
The distributional Laplacian divided by \(2\pi\) yields convergence against smooth compactly supported tests.
By uniform approximation and total mass one this is weak convergence to the probability \(\mu\).
The subsequence criterion proves both probability conclusions, and bounded continuous tests give the assertion for mean measures.

Finally, [word chains](Yin_C_F0385_v15.md#linearization) work entry by entry for a matrix polynomial.
For each nonlinear word in entry \((i,j)\) insert the chain's row at output index \(i\) and its column at input index \(j\).
Use the direct sum of its unit upper triangular auxiliary blocks over all such terms.
The ordered products then give precisely the desired Schur complement, with constant and linear terms in \(D\).
An identity block with zero ports suffices if no chains are needed.
The denominator is invertible on all tuples with polynomial inverse, so every dimension is selected.

## Current assessment

[Selected decision](#decision-realization-reviewed)

## Assessment history

### Decision realization-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T11:22 |
| status | open |
| reason | The proposed fixed-law probability result uses the shifted affine pencil and one odd witness. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Realization limit](#statement) | Selected dimensions, bounded free inverse, matrix polynomials and planar probability conclusions. |
| argument | [Schur identity and proof](#proof) | Complete argument including the cited external inputs. |
| support | [Parity and gap](#parity) | Odd witnesses and auxiliary Gaussian comparison. |
| support | [Planar limits](#planar) | Subsequences, scalar constants, weak convergence and word chains. |
| dependency | [Affine probability theorem](Yin_C_F0385_v16.md#statement) | Structural parity criterion and probability limits on the allowed dimensions. |
| dependency | [Affine determinant dichotomy](Yin_C_F0385_v15.md#statement) | Positive determinant versus shrunk subspace. |
| dependency | [Centered logarithm](Yin_C_F0393_v1.md#kernel) | Measure-independent norm bound. |
| dependency | [Affiliated arithmetic](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Positive log class, inverse and multiplicativity. |

### Decision realization-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T11:27 |
| status | proved |
| reason | Independent review verifies the selected dimensions and the local potential and weak probability limits. The bounded free inverse excludes odd obstructions by the auxiliary Gaussian test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Realization limit](#statement) | Selected dimensions, bounded free inverse, matrix polynomials and planar probability conclusions. |
| argument | [Schur identity and proof](#proof) | Complete argument including the cited external inputs. |
| support | [Parity and gap](#parity) | Odd witnesses and auxiliary Gaussian comparison. |
| support | [Planar limits](#planar) | Subsequences, scalar constants, weak convergence and word chains. |
| dependency | [Affine probability theorem](Yin_C_F0385_v16.md#statement) | Structural parity criterion and probability limits on the allowed dimensions. |
| dependency | [Affine determinant dichotomy](Yin_C_F0385_v15.md#statement) | Positive determinant versus shrunk subspace. |
| dependency | [Centered logarithm](Yin_C_F0393_v1.md#kernel) | Measure-independent norm bound. |
| dependency | [Affiliated arithmetic](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Positive log class, inverse and multiplicativity. |
| review | [Independent review](../audits/reviews/Yin_R_F0398_v1.md#finding) | Full proof including affiliated arithmetic, the fixed-law criterion, external theorem interfaces and matrix polynomial realization. |
