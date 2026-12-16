---
author: Yin
---

# A marked letter in an arbitrary polynomial background

<a id="statement"></a>
## Scalar polynomials and rectangular rational factors

Use the [independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc), with arbitrary dependence across sizes.
Split the letters into \(x=(x_1,\ldots,x_r)\) and \(y\).
For every \(x_j\) suppose the [minimum phase energy](Yin_C_F0526_v1.md#statement) has positive lower limit.
For example, the strict uppers in these colors may all be real and discrete.
There is no direction condition on any of the \(y\)'s.

For any scalar noncommutative polynomials \(A,B,C\) in \(y\) with \(B,C\) nonzero, and \(r=1\), let
\[
                         P=A(y)+B(y)x_1 C(y) .                          \tag{1}
\]
Then
\[
                \mu_{P(W)}\Longrightarrow\mu_{P(s)}^{\rm Br}
                                  \qquad\text{almost surely}            \tag{2}
\]
through all sizes, with the same weak convergence of mean measures.
Here \(s\) is a free standard semicircular tuple and \(W\) uses all the colors in the prescribed order.
For instance (1) includes
\[
             y_1^3+i y_2 y_1+(1+i y_2) x_1(y_1y_2-y_2y_1) .
\]
No hypothesis on the Brown convergence of \(A(W)\) is used.

More generally take
\[
    P=A(y)+B(y)X C(y),\qquad X=\operatorname{diag}(x_1,\ldots,x_r)
\]
with fixed matrix sizes \(m\times m,m\times r,r\times m\) for \(A,B,C\) respectively.
Use any affine realizations
\[
             H(y)=D_H-F_H Q_H^{-1}G_H,\qquad H=A,B,C ,
\]
with \(Q_H(s)\) injective in the free model.
Use affiliated inverses and normalized matrix traces.
This permits arbitrary polynomial matrices via [word chains](Yin_C_F0394_v1.md#planar), including rectangular ones by inserting each row and column in its indicated position.
Assume that at every sufficiently large size \(n\), there is a complex matrix substitution of that size with
\[
                    Q_A,Q_B,Q_C,\ B X C\quad\text{all invertible}.       \tag{3}
\]
Substitution here need not be Hermitian.
One sufficient condition when \(r=m\) is injectivity of \(B(s),C(s)\) as well.
In (1) no separate test is needed.

Almost surely (2) holds along all sizes with all three finite denominators invertible.
For the realization below, the projective root probabilities also converge almost surely along all nonzero numerator sizes.
The [regularizations and centered potential conclusions](Yin_C_F0526_v1.md#statement) hold as well, including all finite positive moments of centered disk norm errors with the same event convention.
In particular for polynomial matrices using word chains, (2) holds through all sizes with weak convergence of the mean probabilities.
This is a class of [almost-sure limits](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with no restriction on the number of occurrences of the unmarked letters or on the directions of their entries.

<a id="test"></a>
## A determinant coefficient test

Consider any [affine realization and algebraic flag](Yin_C_F0418_v6.md#generic) of a numerator \(L_z\) as there, with injective free denominator and the same input assumptions.
In the full affine pencil require the coefficient of each marked \(x_j\) to have rank at most one.
At each sufficiently large \(n\) take tuples of generic \(n\)-square matrices \(X',Y'\), meaning distinct commuting indeterminates for all entries.
Suppose some coefficient in \(t\) of
\[
                         \det L_z(t X',Y')                             \tag{4}
\]
is a **nonzero polynomial independent of \(z\)**.
Its degree in \(t\) can depend on \(n\).
Then all the conclusions of the rank-one energy theorem hold.
The point is that a diagonal block missing all the marked letters admits the same scalar centering as the moving blocks, even when the realization has no invertible scalar base point.

<a id="proof"></a>
## Factoring before specializing the entries

Use one fixed algebraic decomposition into strictly expanding diagonal blocks \(M_\alpha\), with the same source and target changes across sizes.
The marked coefficients on the diagonal have rank at most one since each is a submatrix of a transformed coefficient of rank at most one.
Every block with at least one marked coefficient nonzero therefore satisfies the [strict determinant limit up to a scalar](Yin_C_F0526_v1.md#strict) along all sizes where it is invertible over the field.
For an unmarked diagonal block \(M\) of order \(q\) in channels put
\[
                           f_n(z,Y')=\det M(z,Y') .
\]
This polynomial in the entries has coefficients in the fixed extension.
Let \(H_n(X',Y')\ne0\) be the coefficient in (4) independent of \(z\).
After any regular specialization on the sheets,
\(f_n\) is a nonzero polynomial dividing \(H_n\) in the complex polynomial ring in the entries.
Indeed the triangular determinant, including the nonzero basis factors, holds identically in the entries and \(t\).
The factor \(f_n\) does not involve \(t\) and therefore divides every coefficient.
This also applies to a block with no active noise.

There are only finitely many such divisors up to scalar, by unique factorization of complex polynomials in finitely many variables.
For this standard statement see [The26b, Lemma 10.120.10, Tag 0BC1](https://stacks.math.columbia.edu/tag/0BC1), checked in the official online text on 2026-12-16 for a polynomial ring in finitely many variables over the field \(\mathbb C\).
The reference attributes the result proved here.
This elementary fact can be seen inductively by adjoining one variable at a time.
Over a factorial coefficient ring a primitive product is primitive, by reducing modulo each prime.
Clearing denominators and dividing contents therefore transports factorization over the fraction field in one variable to primitive factors, unique up to units, and contents factor in the coefficient ring.
Starting from \(\mathbb C\) gives the assertion.

Fix a regular evaluation \(\omega_0\) on one chart for the tuple and changes.
The projective coefficient vector of \(f_n\) is continuous there and takes only finitely many values, so it is constant on a connected disk about \(\omega_0\) on this sheet.
Every cross product of two coordinates testing equality with this fixed vector therefore vanishes over the field by [the algebraic zero test](Yin_C_F0423_v1.md#curve).
It follows at all regular evaluations on every sheet that
\[
                    f_n(\omega,Y')=a_n(\omega) f_n(\omega_0,Y')        \tag{5}
\]
for a scalar \(a_n\) in the field with no zeros there.
This argument is per size and uses no uniform bound on the number of divisors.

For each fixed regular \(\omega\), apply the [fixed-law determinant theorem](Yin_C_F0385_v17.md#statement) to auxiliary GUE matrices in place of \(Y'\) at \(\omega,\omega_0\).
Both tuples are nonshrunk and the GUE color laws preclude skew obstructions.
The determinant ratios in (5) on those substitutions are eventually defined almost surely.
Hence deterministically
\[
          \frac1n\log|a_n(\omega)|
             \longrightarrow q\,l(M(\omega,s))-q\,l(M(\omega_0,s)),
\]
where \(l\) uses the normalized trace for the block.
The argument needs no event common to uncountably many levels since the left side is deterministic.
The convergence holds in area measure on bounded disks with maximum error over the sheets, by bounded convergence of error indicators.
It holds also in all the finite local norms by [the centered exponential bounds](Yin_C_F0506_v1.md#statement) and [their norm consequence](Yin_C_F0506_v1.md#limit).
Indeed \(a_n\) is a nonzero coefficient of \(f_n\) divided by its value at \(\omega_0\), so has polynomial degree \(O(n)\) in the fixed generators.
At the actual arrays, wherever the block is invertible over the field, (5) now gives its strict determinant limit with centering
\[
                  \frac1n\log|f_n(\omega_0,Y)|-q\,l(M(\omega_0,s)).
\]
In particular that value at \(\omega_0\) cannot vanish on the indicated sizes.

Apply the [assembly and input noise argument](Yin_C_F0526_v1.md#assembly) with these strict limits.
The determinant coefficient condition is algebraic and unchanged by the input laws, and all minimum energy lower bounds persist after normalized Gaussian input noise.
This proves the determinant coefficient test.

<a id="realization"></a>
## A pencil with a rank-one coefficient for each marked letter

Use
\[
 L_z=\begin{pmatrix}
  D_A-zI_m&0&D_B&F_A&F_B&0\\
  -D_C&I_r&0&0&0&-F_C\\
  0&-X&I_r&0&0&0\\
  G_A&0&0&Q_A&0&0\\
  0&0&G_B&0&Q_B&0\\
  G_C&0&0&0&0&Q_C
 \end{pmatrix}.                                                       \tag{6}
\]
The lower-right block omitting the first block row and column becomes triangular after simultaneous permutation.
Order the auxiliary variables for \(Q_C\), the second block, the third block, those for \(Q_B\), and those for \(Q_A\).
Thus the finite denominator determinant is the product of the three denominator determinants and the free denominator is invertible in the affiliated algebra by triangular substitution.
For an input column \(u\) in the first block, solving the lower rows gives second and third columns of unknowns \(C u,\ X C u\), respectively.
The remaining first row then gives \((A-zI_m+BXC)u\).
Every marked coefficient has rank one.
Replacing \(X\) by \(tX\), the coefficient of \(t^{mn}\) in the generic numerator determinant is
\[
             (\det Q_A)(\det Q_B)(\det Q_C)\det(B X C).
\]
This follows by the Schur identity wherever the denominators are invertible, and identifies the polynomial coefficient on the generic tuple by clearing denominators.
It is independent of \(z\) and nonzero by (3).

When \(r=m\) and \(B(s),C(s)\) are injective, the affine matrices
\[
              \begin{pmatrix} D_H&F_H\\ G_H&Q_H\end{pmatrix},
                                           \qquad H=B,C
\]
are invertible in the free affiliated algebra by the same Schur identity.
Use the fixed-law theorem on auxiliary GUE substitutions simultaneously for these two pencils and the three denominators.
Injectivity rules out shrinkage, since a shrunk coefficient subspace would give a map into a strictly smaller trace dimension.
The finitely many pencils are thus all invertible on common substitutions for each large size.
Taking \(x_j=I_n\) now proves (3).

For (1) one may verify (3) directly.
For a nonzero scalar polynomial of degree \(k\), put at each letter a cyclic one-step shift with independent commuting weights for that letter and starting site.
When \(n>k\), each length-\(k\) word in a fixed row ends at the same column and gives a distinct monomial there, since its successive sites are distinct.
Thus the highest homogeneous part evaluates to a weighted \(k\)-step shift with all weights nonzero polynomials.
Its determinant is nonzero and is the top homogeneous part of the determinant of the full evaluation.
The assertion includes \(k=0\) by the constant term alone.
Apply this to \(B,C\) on the same weighted shifts and specialize away from the zero set of their determinant product.
The word-chain denominators are always invertible and \(x_1=I_n\) suffices.
This proves all the claims.

## Current assessment

[Selected decision](#decision-letter-reviewed)

## Assessment history

### Decision letter-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:44 |
| status | open |
| reason | The determinant coefficient independent of the level fixes the unmarked divisors up to scalar. This removes their effect on centered potentials, while marked blocks retain a rank-one channel. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Marked products](#statement) | Scalar polynomial, matrix and rational cases with exact and projective limits. |
| argument | [Fixed divisors](#proof) | Proof of the coefficient test, fixed-law comparison and all disk norms. |
| support | [Coefficient criterion](#test) | General sufficient test without an invertible scalar base point. |
| support | [Rectangular realization](#realization) | Signs, domains, coefficient, generic invertibility and scalar shifts. |
| support | [Independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) | Moments and Lindeberg hypotheses. |
| dependency | [Minimum phase energy](Yin_C_F0526_v1.md#statement) | Energy, limit modes and perturbations. |
| dependency | [Word chains](Yin_C_F0394_v1.md#planar) | Polynomial realizations and rectangular insertions. |
| support | [Almost-sure limits](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of matrix and rational extension. |
| dependency | [Affine realization and algebraic flag](Yin_C_F0418_v6.md#generic) | Strict algebraic decomposition with fixed channel changes. |
| dependency | [Strict determinant limit up to a scalar](Yin_C_F0526_v1.md#strict) | Rank-one determinant comparison. |
| dependency | [The algebraic zero test](Yin_C_F0423_v1.md#curve) | Extension from one connected branch. |
| dependency | [Fixed-law determinant theorem](Yin_C_F0385_v17.md#statement) | Numerical GUE determinant ratios and generic substitutions. |
| dependency | [The centered exponential bounds](Yin_C_F0506_v1.md#statement) | Degree and scalar centering. |
| dependency | [Their norm consequence](Yin_C_F0506_v1.md#limit) | All finite disk norms. |
| dependency | [Assembly and input noise argument](Yin_C_F0526_v1.md#assembly) | Passage to the full numerator, exact events and both regularizations. |

### Decision letter-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:49 |
| status | proved |
| reason | The level-independent coefficient fixes every unmarked determinant up to a scalar function. The inspection confirms the specialization at the reference level, the strict limits, the rectangular construction, the cyclic substitution and the local factorization argument with its attribution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Marked products](#statement) | Scalar polynomial, matrix and rational cases with exact and projective limits. |
| argument | [Fixed divisors](#proof) | Proof of the coefficient test, fixed-law comparison and all disk norms. |
| support | [Coefficient criterion](#test) | General sufficient test without an invertible scalar base point. |
| support | [Rectangular realization](#realization) | Signs, domains, coefficient, generic invertibility and scalar shifts. |
| support | [Independent Hermitian array model](../tasks/Yin_T_F0013_v2.md#input-model) | Moments and Lindeberg hypotheses. |
| dependency | [Minimum phase energy](Yin_C_F0526_v1.md#statement) | Energy, limit modes and perturbations. |
| dependency | [Word chains](Yin_C_F0394_v1.md#planar) | Polynomial realizations and rectangular insertions. |
| support | [Almost-sure limits](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of matrix and rational extension. |
| dependency | [Affine realization and algebraic flag](Yin_C_F0418_v6.md#generic) | Strict algebraic decomposition with fixed channel changes. |
| dependency | [Strict determinant limit up to a scalar](Yin_C_F0526_v1.md#strict) | Rank-one determinant comparison. |
| dependency | [The algebraic zero test](Yin_C_F0423_v1.md#curve) | Extension from one connected branch. |
| dependency | [Fixed-law determinant theorem](Yin_C_F0385_v17.md#statement) | Numerical GUE determinant ratios and generic substitutions. |
| dependency | [The centered exponential bounds](Yin_C_F0506_v1.md#statement) | Degree and scalar centering. |
| dependency | [Their norm consequence](Yin_C_F0506_v1.md#limit) | All finite disk norms. |
| dependency | [Assembly and input noise argument](Yin_C_F0526_v1.md#assembly) | Passage to the full numerator, exact events and both regularizations. |
| review | [Independent review](../audits/reviews/Yin_R_F0531_v1.md#finding) | All statements, generic coefficient and substitution tests, numerical comparison and exact, projective and perturbed scopes. |
