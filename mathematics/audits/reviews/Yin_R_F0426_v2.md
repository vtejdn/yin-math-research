---
author: Yin
---

# Signed minors in both parities and comparison at two random levels

## Finding

At 2026-12-15T18:40 UTC an isolated Codex reviewer outside proof development checked the complete [F0422 v2 candidate](../../claims/Yin_C_F0422_v2.md#decision-parities-candidate) of 2026-12-15T18:38 UTC for Yin.
Both inequalities in (1) and the extension of the area and probability estimates hold under the stated conventions.
The fixed pencil coefficients and fixed presentation of the multiplier enter the constants through the generator list.
This finding concerns an intermediate result for [F0012](../../tasks/Yin_T_F0012_v4.md#contract) and makes no completion assessment.

I formed the initial findings from the candidate, the mathematical inputs in F0422 v1 and F0423 v1, the Task and applicable rules, without prior review conclusions, strategy notes, development dialogue or author defenses.
I then checked the selected [finite matrix review](Yin_R_F0426_v1.md#finding) and [algebraic branch review](Yin_R_F0427_v1.md#finding) at their original scopes.

### Pivot signs and the least singular value

The empty minor gives \(D\ge1\) in every dimension.
For each order \(r>k\) a unit kernel vector of the restricted correction gives a least singular value at most \(M\) for the corresponding submatrix.
If invertible, its inverse has norm at least \(1/M\) and at most \(r\) times the maximum absolute cofactor divided by the absolute determinant.
The singular case has zero determinant, so iteration bounds all minors through order \(k+j\) by \(L^j D\), with \(L=dM\).
Orders stop at \(d\), also for \(k=d\), and for \(k=0\) the input identity is the pivot.

Ordering columns as \((J^c,J)\) leaves a block triangular matrix with diagonal blocks \(1_{d-r}\) and \(A_{I,J}\).
Both graphs therefore have the same row and permutation signs for each pivot and replacement.
The swapped graph contributes \((-1)^r a_{J,I}\).
For \(s=(-1)^d\) and \(\rho\le1/4\) the second pivot has modulus at least \((1-\rho)D\).
The difference \(b(a+s a')-a(b+s b')=s(ba'-ab')\) and \(|b|\le LD\) bound each normalized entry difference by \((1+L)\rho/(1-\rho)\).
Multiplication by \(\sqrt{2}d\) bounds the operator norm by \(8dL\rho\), including \(d=1\).

For invertible \(A\) the unnormalized outputs have determinant ratio \(s\).
Normalization gives
\[
  \left|\det(Y'Y^{-1})+1\right|
     =|s a/a'+1|\le \rho/(1-\rho)\le 1/3 .
\]
If \(s_1(Y)>32d^2L\rho\), then \(\|(Y'-Y)Y^{-1}\|\le1/(4d)\).
Expanding the product over eigenvalues puts the determinant within \(e^{1/4}-1<1/2\) of one, a contradiction even for \(\rho=0\).
The pivot identity gives \(\|Xv\|^2\ge1-s_1(Y)^2\) on a unit minimizing vector.
Thus \(s_1(Y)\le1/2\) implies \(s_1(A)\le2s_1(Y)\), while the other case gives \(64d^2L\rho>1\).
Singular \(A\) or \(\rho>1/4\) gives the lower inequality directly.

### Isotropic subspaces and projection

For orthonormal vertical columns \(U\), isotropy and dimension give the input space \(\ker U^{\mathsf T}=(\operatorname{ran}\bar U)^\perp\).
Choosing the output representative perpendicular to \(U\) and extending by zero on \(\operatorname{ran}\bar U\) gives \(U^*Y_0=0\) and \(Y_0\bar U=0\).
These are the missing mixed pairings for skew symmetry on the whole space.
In the graph of \(Y_0+tUU^{\mathsf T}\), swapping indices with factor \((-1)^r\) replaces \(t\) by \(-t\).
The rank bound gives degree at most \(h\).
For a basis \(V\) of the input space, \(U^{\mathsf T}\bar U=1_h\) gives the full limiting frame
\[
 \binom{1_d}{Y_0+tUU^{\mathsf T}}[V,t^{-1}\bar U]
  \longrightarrow \begin{pmatrix}V&0\\Y_0V&U\end{pmatrix}
  \quad (t\to+\infty).
\]
The common determinant factor \(t^{-h}\det[V,\bar U]\) retains only the coefficient of degree \(h\), so the signed pair has factor \(1+(-1)^{d+h}\) in the limit.
This includes \(h=0\) and vanishing leading coefficients.
Admissible spaces exist by taking the zero graph in odd dimension or vertical span of the first coordinate with inputs in the remaining coordinates in even dimension.

When \(2d^3L^2\epsilon\le1\), projection is injective on the graph and changes each entry by at most \(2dL\epsilon\).
Using the identity pivot rows, the expansion with \(j\) changed rows has at most \(\binom dj d^j\) terms bounded by \((2dL\epsilon)^jL^{1+j}\).
Summing for \(j\ge1\) costs at most \(L(e^{2d^3L^2\epsilon}-1)\le4d^3L^3\epsilon\) per coordinate.
The common pivot denominator has modulus \(D\), so cancellation gives \(\rho\le8d^3L^3\epsilon\).
For larger distances \(\rho\le2L\le4d^3L^3\epsilon\).
Taking the infimum proves the upper inequality with the stated common polynomial.

### Algebraic coefficients and conditioning

Conjugation by the site gauge preserves \(D_0\otimes1_N\), commutes with the restrictions and conjugates the Schur complement.
For \(d=q|O|>0\) the correction through \(T\) has rank at most \(k=\min(q|T|,d)\), also after left multiplication by \(C\otimes1_{|O|}\).
Write \(C=C_0/h_1\) after specialization and \(H=M_{T,T}\).
The bordered determinant in F0423 v1 has \(q|T|\) rows from \(M\) and \(r\) rows from \(C_0M\).
Multiplying by \(h_1^{k+1-r}\) clears the minor by \(h_1^{k+1}\det H\) for either ordering.
Since \(r\le\min(k+1,d)\), the total degree in the fixed list including \(D_0\) is \(O(1+|T|)\), uniformly in the numerical data, including \(T=\varnothing\).

The cleared empty denominator is the common factor, and the empty numerator is twice that factor for even \(d\).
For odd \(d\), \(\det M/\det H\ne0\) and \(\det C\ne0\) in the field imply invertibility of the transformed Schur complement.
The multiplication determinant of each nonzero field element is a nonzero rational function whose values are products over the sheets at regular points.
Thus one can avoid the finitely many exceptional points simultaneously for the denominators and determinants.
There the ordinary part has finite norm, so the lower inequality forces some signed minor to be nonzero.
This witnesses a nonzero cleared numerator in the field without any uniform bound on that norm or any irreducibility assumption.

Apply the area bound to each cleared maximum and subtract the two log normalizations.
The common factor cancels off a finite sample-dependent set of area zero, and the resulting \(\gamma\) works on both regions and all measurable choices of sheets.
Conditional on the same input data jointly independent of the two uniform levels, those exceptional points have probability zero.
On the admissible event with \(|T|\le\delta N\), the conditional expected absolute difference of the two logarithms divided by \(N\) is at most \(c(\delta+1/N)\), using the two fixed positive areas.
For each fixed \(\delta>0\) the excluded probability tends to zero under the hypotheses.
Markov's inequality followed by \(\delta\downarrow0\) gives convergence in probability.

The new argument introduces no unresolved external source dependency.
For the unchanged field and integral estimates I checked the arguments and reused the source inspection in [F0427 v1](Yin_R_F0427_v1.md#finding) for the primitive element theorem and connectedness attribution.
I did not re-audit the original external proofs.
The flag classification and its density theorem input are unnecessary here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0422_v2.md#statement) | Both inequalities for every dimension and integer rank allowance, area comparison and random levels. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0422_v2.md#chart) | Complete argument from the common pivot through the conditional limit. |
| [Finding](#finding) | [Cancellation and area](../../claims/Yin_C_F0422_v2.md#cancellation) | Vertical parity, perturbation, field nonvanishing, degree and conditioning. |
| [Finding](#finding) | [Graph convention](../../claims/Yin_C_F0422_v1.md#statement) | Projection distance, bilinear isotropy and orders of minors. |
| [Finding](#finding) | [Pivot bounds](../../claims/Yin_C_F0422_v1.md#chart) | Adjacent orders, signed coordinates and normalized minors in either parity. |
| [Finding](#finding) | [Output comparison](../../claims/Yin_C_F0422_v1.md#lower) | Determinant perturbation and transfer to the least singular value with the new output sign. |
| [Finding](#finding) | [Vertical frame](../../claims/Yin_C_F0422_v1.md#odd) | Skew extension and leading coefficient identity for all vertical dimensions. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0422_v1.md#upper) | Expansion using identity rows and both distance ranges. |
| [Finding](#finding) | [Area theorem](../../claims/Yin_C_F0423_v1.md#statement) | Uniform log estimate, fixed presentations, gauge and two-level conventions. |
| [Finding](#finding) | [Field evaluations](../../claims/Yin_C_F0423_v1.md#curve) | Connected covering and finite exceptional sets across the sheets. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0423_v1.md#basis) | Common coefficient bound independent of family size and branch. |
| [Finding](#finding) | [Log integrals](../../claims/Yin_C_F0423_v1.md#propagation) | Uniform control over measurable sheet choices. |
| [Finding](#finding) | [Minor clearing](../../claims/Yin_C_F0423_v1.md#minor) | Common factor, degree and conditional estimate with the new nonvanishing argument. |
