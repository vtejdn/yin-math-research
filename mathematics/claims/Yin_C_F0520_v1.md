---
author: Yin
---

# Determinant growth under a one-site change of the inputs

<a id="statement"></a>
## A finite-dimensional test for the diagonal contribution

Let \(M(z,x)=D(z)+\sum_{j=1}^g B_j(z)x_j\) have polynomial coefficients in a commuting parameter \(z\), possibly unused, and \(b\) channels.
Assume a [two-sided strict block decomposition](Yin_C_F0424_v1.md#flag) over a fixed finite extension of \(\mathbb C(z)\), with each diagonal tuple strictly expanding at regular evaluations and no zero scalar block.
This includes the [numerators with injective free denominator](Yin_C_F0418_v6.md#generic), and the numerical nonshrunk case with constant bases.
Write \(B_{\alpha j}\) for the noise coefficients on each noisy diagonal block of order \(q_\alpha\).
For real \(y\in\mathbb R^g\) take the sum of the [diagonal terms](Yin_C_F0518_v1.md#strict)
\[
   F_M(y)=\sum_\alpha\max_{\omega\in E_\alpha}
       J\left(\sum_j y_j B_{\alpha j}(\omega)\right),\qquad
                 J(A)=\sum_i\log^+s_i(A).
\]
The finite sets \(E_\alpha\) separate the indicated product spans through degree \(q_\alpha\).
Use \(\log^+0=0\).

For all finite Hermitian tuples \(X\) of a common size \(n\ge1\) and all \(z\), consider the scalar polynomials
\[
       p_{X,z}(y)=\det M\big(z,(X_j+y_j e_{11})_j\big).
\]
Here \(e_{11}\) acts on the site space.
Let \(\mathcal P_M\) be their complex span.
Choose a finite basis \(p_1,\ldots,p_s\) from this family and put
\[
               \Psi_M(y)=\log\max(1,|p_1(y)|,\ldots,|p_s(y)|).
\]
Then
\[
                       |F_M(y)-\Psi_M(y)|\le C\qquad(y\in\mathbb R^g).  \tag{1}
\]
All sizes sufficiently large give this same span individually, allowing \(X,z\) to vary at that size.
In particular changing the strict decomposition, its extension or the finite separating sets changes \(F_M\) by at most a bounded function.
The same holds for replacing \(M\) by a pencil with the identical finite determinants at all sufficiently large sizes, up to nonzero scalar factors depending only on the size.

For any vector \(y(t)\) of real polynomials in one real variable, the largest degree of \(p_{X,z}(y(t))\) at every sufficiently large size is
\[
                   \sum_\alpha\max_{I,J,\ |I|=|J|}
                      \deg_t \det\left(\sum_j y_j(t) B_{\alpha j}\right)_{I,J}.   \tag{2}
\]
Use minors of all orders including zero, degree \(-\infty\) for an identically zero polynomial and degree zero for one.
On the right compute over the field.
The size threshold is independent of \(y(t)\).
In particular for \(y(t)=tv\) the degree is \(\sum_\alpha\operatorname{rank}\sum_j v_j B_{\alpha j}\) over the field.

<a id="invisible"></a>
## Directions absent from all finite determinants

Define the real subspace
\[
            \mathcal N_M=\{v\in\mathbb R^g:
                              \sum_j v_j B_{\alpha j}=0\text{ for all }\alpha\}.
\]
It consists exactly of the directions for which the determinant is unchanged under \(X_j\mapsto X_j+v_j H\) for all sizes, Hermitian tuples \(X\), Hermitian \(H\) and all \(z\).
One can equivalently test all sufficiently large sizes.

For a nonconstant **scalar** polynomial \(P\), use its [word-chain pencil](Yin_C_F0385_v15.md#linearization) for either a fixed shift or a variable characteristic level.
Then for both tests and every choice of the fixed shift,
\[
             \mathcal N_M=\{v:P(x_1+v_1 h,\ldots,x_g+v_g h)=P(x)\}       \tag{3}
\]
as a free polynomial identity with an extra letter \(h\).
Thus the zero directions of the diagonal term in the [scalar determinant problem](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions), in the sense of growth on rays, are the same as for its [planar potential](../tasks/Yin_T_F0012_v4.md#axis-c-modes).
These are deterministic statements with no law assumptions on the matrices being tested.

<a id="upper"></a>
## Finite tests and the upper bound

All polynomials in the definition have degree at most \(b\), by counting the rows at the first site.
It suffices to take regular levels in a fixed common chart of positive radius.
Indeed coefficients in \(y\) are polynomial in \(z\), so interpolation in \(z\) at each fixed size and tuple recovers all levels.
Take a basis from such tests.
At each of its levels one can evaluate \(M\) invertibly on Hermitian tuples of every sufficiently large size.
The strict diagonal tuples there have no shrunk subspace.
Apply the [fixed-law theorem](Yin_C_F0385_v17.md#statement) in each block on the same normalized GUE inputs.
Their planar entries exclude the alternating obstruction and the nonzero deterministic blocks are invertible.
This gives the desired witnesses and also nonzero determinants for all sufficiently large sizes at \(y=0\).
Taking a direct sum with such a witness multiplies a given test polynomial by a nonzero constant.
All finitely many basis tests therefore belong to the span at every sufficiently large size.
Changing bases in the common span changes \(\Psi_M\) by at most a constant by the triangle inequality in each direction.

At a fixed regular evaluation, pass to the two triangularizing bases.
In each noisy diagonal block the change at the first site is \(\sum_j y_j B_{\alpha j}\) at that site.
Multilinearity and expansion in its rows and columns express the new determinant as a fixed linear combination of all minors of the change, including order zero.
Indeed one chooses the rows using the change, then expands along those rows to choose the same number of its columns.
Each minor's absolute value is bounded by the corresponding maximum on \(E_\alpha\) times a fixed constant by separation of the product span.
At those evaluations its modulus is bounded by \(\exp(\max_{E_\alpha} J)\), since the maximum of the exterior operator norms over all orders is \(e^J\).
Multiplying the block estimates and absorbing the fixed basis factors proves
\(\Psi_M(y)\le F_M(y)+O(1)\).

<a id="lower"></a>
## A deterministic consequence of testing one arbitrarily large diagonal

Suppose the reverse bound fails.
For each \(n\) choose a deterministic \(y^{(n)}\) with
\[
                        F_M(y^{(n)})-\Psi_M(y^{(n)})>n^3.
\]
Use independent normalized GUE strict uppers with zero diagonals in \(X^{(n)}\), and insert \(y^{(n)}\) at the first site to obtain \(W^{(n)}\).
The resulting inputs have (L-off) by integrability of the squared raw Gaussians and (D-trunc) by the single exceptional site.
All colors satisfy the [direction tests by Gaussian coordinates](Yin_C_F0515_v1.md#examples) with weight one and \(a_n=O(\log n)\).
Condition (2) of the [column estimate](Yin_C_F0518_v1.md#statement) holds with \(d_n=\lceil(\log n)^2\rceil\) eventually, since the differences of the raw Gaussian copies have second absolute moment two and their cutoff \(\sqrt{n/d_n}\) tends to infinity.
All active letters together satisfy the two kernel conditions by [strict duality](Yin_C_F0424_v1.md#pairs).

Apply the diagonal formula (5) to each noisy block and use the finite determinant factorization at a common sheet.
On a compact regular disk of positive area this gives almost surely
\[
           \frac1n\big(\log|p_{X^{(n)},z}(y^{(n)})|-F_M(y^{(n)})\big)
\]
bounded in area measure along the sequence.
In fact it converges in measure to the sum of the fixed free block logarithms with their channel weights, the noiseless block terms and the log modulus of the inverse basis factors per site.
They are finite almost everywhere by the strict hypotheses and the fixed-law theorem.
All zero diagonal sites have zero diagonal contribution.

Choose finitely many fixed real vectors separating \(\mathcal P_M\), possible since values on \(\mathbb R^g\) determine a complex polynomial.
The norm of the coefficient vector in the chosen basis is bounded by a constant times the maximum absolute value at these vectors.
Almost surely eventually all entries of \(X^{(n)}\) have modulus at most \(n^3\) by the second moments, union bound and summability.
Thus at the fixed vectors and uniformly for \(z\) in the disk the determinants are bounded by \(\exp(O(n\log n))\) by Hadamard.
It follows that throughout the disk
\[
                 \log |p_{X^{(n)},z}(y^{(n)})|
                            \le \Psi_M(y^{(n)})+O(n\log n).
\]
The assumed gap now contradicts boundedness in area measure.
This proves (1).
For identical determinant families as in the statement the common spans agree by stabilization, so (1) yields the asserted invariance.

<a id="degree"></a>
## Degrees and free polynomial directions

Along \(y(t)\) the quotient \(\Psi_M(y(t))/\log t\) tends as \(t\to+\infty\) to the largest degree realized in the span after substitution.
There is at least one nonzero substituted polynomial, since at the initial vector \(y(0)\) one can subtract this first-site shift from an invertible Hermitian witness.
The largest degree in a span of a family is the largest in the family.
Stabilization gives the same answer at every sufficiently large size.

Each exterior norm in \(F_M\) lies between its largest absolute entry and a fixed multiple of that entry.
For each order, evaluation on the finite separating set detects every nonzero coefficient in \(t\) of every minor.
Consequently the corresponding maximum grows at the power given by the largest field degree, ignoring identically zero orders.
Including order zero and summing the log maxima gives (2) by (1).
On the ray the nonzero minors of order \(d\) have degree \(d\), giving the rank formula.

For \(v\in\mathcal N_M\), triangularization leaves every diagonal block unchanged under the indicated substitution.
Thus the determinants are equal at every regular level and hence at every level by polynomial identity.
Conversely, even invariance for \(H=t e_{11}\) at all sufficiently large sizes gives zero degree in (2), so every noise combination vanishes.

The word-chain determinant equals the scalar polynomial determinant with its shift at every finite evaluation.
For a nonconstant polynomial the fixed-shift pencils are nonshrunk by [the scalar theorem](Yin_C_F0385_v15.md#scalar) and its word-chain argument.
The variable pencil has the strict flag by the [matrix polynomial realization](Yin_C_F0394_v1.md#planar) and the numerator construction.
A free identity in (3) gives determinant invariance immediately.
If that identity fails, \(P(x+t v h)\) has positive degree \(d\) in \(t\) and a nonzero free polynomial \(Q(x,h)\) as leading coefficient.
There are Hermitian tuples of arbitrarily large sizes on which \(Q\) is invertible.
For a nonzero constant this is immediate, and otherwise use the scalar theorem at zero, with GUE inputs and finite free logarithm.
On such a tuple of size \(n\) the coefficient of \(t^{dn}\) in the shifted determinant is \(\det Q\ne0\) regardless of the shift.
This contradicts determinant invariance and proves (3).

## Current assessment

[Selected decision](#decision-growth-reviewed)

## Assessment history

### Decision growth-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:11 |
| status | open |
| reason | The uniform one-site test follows by applying the diagonal formula with a deterministic first-site value of arbitrary size. The degree identity then identifies all invariant scalar directions. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Determinant family](#statement) | Finite span, uniform growth comparison, stabilization and polynomial path degrees. |
| argument | [Regular tests](#upper) | Full proof starting with stabilization, separation and expansion by minors. |
| support | [Invariant directions](#invisible) | General directions and the free scalar polynomial identity. |
| support | [One-site test](#lower) | Contradiction from the diagonal formula and bounded-size evaluation set. |
| support | [Consequences](#degree) | Polynomial growth rates, rank and nonconstant top coefficient. |
| dependency | [Two-sided strict block decomposition](Yin_C_F0424_v1.md#flag) | Flag convention. |
| dependency | [Numerators with injective free denominator](Yin_C_F0418_v6.md#generic) | Existence for rational numerators and variable polynomial levels. |
| dependency | [Diagonal terms](Yin_C_F0518_v1.md#strict) | Definition of the scalar term, separating sets and limit formula. |
| dependency | [Word-chain pencil](Yin_C_F0385_v15.md#linearization) | Exact determinant and polynomial realization. |
| support | [Scalar determinant problem](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Prescribed scalar scope. |
| support | [Planar potential](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Planar potential scope. |
| dependency | [Fixed-law theorem](Yin_C_F0385_v17.md#statement) | Nonsingularity witnesses and finiteness of free logs. |
| dependency | [Direction tests by Gaussian coordinates](Yin_C_F0515_v1.md#examples) | Gaussian derivative test. |
| dependency | [Column estimate](Yin_C_F0518_v1.md#statement) | Truncated variance hypothesis. |
| dependency | [Strict duality](Yin_C_F0424_v1.md#pairs) | Joint kernels of the active noise coefficients. |
| dependency | [The scalar theorem](Yin_C_F0385_v15.md#scalar) | Free scalar finiteness and invertible witnesses on arbitrarily large sizes. |
| dependency | [Matrix polynomial realization](Yin_C_F0394_v1.md#planar) | Polynomial word-chain realization with a free inverse. |

### Decision growth-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:14 |
| status | proved |
| reason | The Gaussian test with one unrestricted diagonal gives the uniform reverse bound. Independent review confirmed stabilization, the polynomial path degree formula and the free scalar invariance test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Determinant family](#statement) | Finite span, uniform growth comparison, stabilization and polynomial path degrees. |
| argument | [Regular tests](#upper) | Full proof starting with stabilization, separation and expansion by minors. |
| support | [Invariant directions](#invisible) | General directions and the free scalar polynomial identity. |
| support | [One-site test](#lower) | Contradiction from the diagonal formula and bounded-size evaluation set. |
| support | [Consequences](#degree) | Polynomial growth rates, rank and nonconstant top coefficient. |
| dependency | [Two-sided strict block decomposition](Yin_C_F0424_v1.md#flag) | Flag convention. |
| dependency | [Numerators with injective free denominator](Yin_C_F0418_v6.md#generic) | Existence for rational numerators and variable polynomial levels. |
| dependency | [Diagonal terms](Yin_C_F0518_v1.md#strict) | Definition of the scalar term, separating sets and limit formula. |
| dependency | [Word-chain pencil](Yin_C_F0385_v15.md#linearization) | Exact determinant and polynomial realization. |
| support | [Scalar determinant problem](../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Prescribed scalar scope. |
| support | [Planar potential](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Planar potential scope. |
| dependency | [Fixed-law theorem](Yin_C_F0385_v17.md#statement) | Nonsingularity witnesses and finiteness of free logs. |
| dependency | [Direction tests by Gaussian coordinates](Yin_C_F0515_v1.md#examples) | Gaussian derivative test. |
| dependency | [Column estimate](Yin_C_F0518_v1.md#statement) | Truncated variance hypothesis. |
| dependency | [Strict duality](Yin_C_F0424_v1.md#pairs) | Joint kernels of the active noise coefficients. |
| dependency | [The scalar theorem](Yin_C_F0385_v15.md#scalar) | Free scalar finiteness and invertible witnesses on arbitrarily large sizes. |
| dependency | [Matrix polynomial realization](Yin_C_F0394_v1.md#planar) | Polynomial word-chain realization with a free inverse. |
| review | [Independent review](../audits/reviews/Yin_R_F0524_v1.md#finding) | All finite-dimensional, algebraic and free assertions, including the size quantifier in (2). |
