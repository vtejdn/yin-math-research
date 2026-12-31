---
author: Yin
---

# Independent review of the logarithmic cost of moving spectral projections

## Finding

At 2026-12-31 17:03 UTC an isolated agent outside proof development reviewed the entire statement and argument of C2777 v1 for Yin.
The initial inputs were the mathematical text, the specified interfaces below and the A0006 v2 contract, without prior findings or development discussion.
The argument establishes the stated comparisons and the finite-set conclusion.
The uniform comparison requires control of the coefficients in (2), including \(1/\kappa\).
The result supplies a criterion and leaves the existence of suitable actions and cost bounds for the general contract open.

### Directed overlaps and finite cutoffs

For \(S=rT\) and \(\epsilon=e^{-S}\), the scalar integral of the small spectral indicator at \(x\ge0\) is \(\log^+x-\log(x\vee\epsilon)\), with value \(S\) at zero.
Thus \(A=P^r\le I\) and \(D=A+aP\) give the negative sign on \(\mathrm t\log^+D\) in the difference of the integrals.
Replacing the two maxima by regularized sums costs at most \(k\log 2\) in the upper bound.
Writing \(u=p_s(A)\), \(v=p_s(D)\) and \(q=p_s(aP)\), one has
\[
 \mathrm t(u(I-v))=\mathrm t(u-v)+\mathrm t(v(I-u)).
\]
The two terms with \(v\) first, against \(I-u\) and \(I-q\), each integrate to at most \(k\) by compression of \(e^sD\) to \(v\).
The scalar integral is \(1-d\) for \(0<d\le1\) and vanishes elsewhere, including at zero.
Splitting \(u(I-q)\) through \(I-v\) and \(v\) and squaring gives the constant \(2\log 2+4<6\).
At \(s=rt\), \(u=p_t\) and \(q=a p_{rt}\), which gives the direction and the factor \(r^{-1}\) in (6) without any ordering of the spectral projections.

Congruence by \((A+\epsilon I)^{-1/2}\) uses multiplicativity only for bounded invertible factors.
Exchanging the Gram products then puts the resolvent between the two copies of \((aP)^{1/2}\), proving positivity and monotonicity of the cost.
The numerator is bounded by \(3I\) inside the logarithm and the denominator dominates \(A\vee\epsilon I\), giving the upper estimate even on the kernel.

### Words and compression

Removing the common prefix of consecutive projections gives (6) at cutoff \(r^{j-1}T\) with Jacobian \(r^{1-j}\).
Monotonicity and \(r\le1\) yield \(r^{-j}(2d_T(a_j)+6k)\) for that step.
Squaring the sum costs the factor \(n\), and independence averages the endpoint to \(M^n p_{r^nt}\).
Fourier restriction to \(H\) commutes with every letter.
For \(r^nt\ge\log(2/\delta)\), the averaged restriction of the endpoint is bounded by \((1-\delta/2)I\) since \(1-\delta\le(1-\delta/2)^2\).
The initial interval costs at most \(kr^{-n}\log(2/\delta)\).

Let \(Q\) project onto the labels in \(K\setminus H\).
The two untransported projections have support in \(K\), so the remaining pairing uses \(QM^nQ\).
Intermediate labels may leave \(K\), which precludes replacing this operator in general by \((QMQ)^n\).
The same norm applies to the direct sum over matrix entries.
Since \(\int_0^T\|p_{r^nt}\|_2^2\,dt=r^{-n}L_{r^nT}(P)\le r^{-n}L_T(P)\), Cauchy–Schwarz gives exactly the subtraction \(r^{-n/2}\rho_n\) in (1).
This includes \(Q=0\).
The spectral radius formula on the invariant complement bounds the upper limit of \(\rho_n^{1/n}\), and even the stated strict lower-limit bound makes \(r^{-n/2}\rho_n\) tend to zero along a subsequence.

### Infinite cutoff, normalization and action

C2770 (3) is stated for group-ring inputs.
Its argument applies here with \(A=P^r\) injective and \(W=(aP)^{1/2}\) bounded because \(A(A+\epsilon I)^{-1}\) increases to \(I\) in measure.
Sandwiching by \(Z_a\) and \(Z_a^*\) gives convergence in measure with upper bound \(Z_aZ_a^*\).
Truncating \(\log(1+x)\) gives the reverse limiting trace inequality even for infinite trace logarithm.
The two Gram laws and \(0\le\log(1+x^2)-2\log^+x\le\log 2\) give (3).
Finite support with positive weights and monotone integration of \(L_T\) now give both directions of the finiteness test.

In (4), \(P\) is the square of the injective contraction in C2762 (3), explaining the factor two with zeros omitted.
If \(F\) has rank \(m>0\), the product of its positive eigenvalues is the absolute value of a nonzero integer coefficient of its characteristic polynomial.
Each of these eigenvalues is at most \(c^2\), so the least positive eigenvalue of \(F/c^2\) is at least \(c^{-2m}\ge c^{-2k}\).
On \(\ker F\) the identity coefficient of the kernel projection fixes every vector by the single-site quadratic form, so its cross terms vanish by self-adjointness.
This proves the expectation bound and includes \(A=0\), when \(P=I\).

For \(r=1\), cancellation in the affiliated algebra gives \(a(Z_b)Z_a=Z_{ab}\), and applying \(a\) to the regularized difference gives \(d_T(a^{-1})=d_T(a)\).
The logarithmic ring and (3) therefore give the subgroup assertion.
The equal traces of \(p_t\) and \(a p_t\) turn twice the directed overlap into the squared distance.
For each fixed finite list its sum is integrable while \(\mathrm t p_t\) has infinite tail integral, forcing a common sequence as in (5).
Parseval and Cauchy–Schwarz bound the transported weight difference in \(\ell^1\) by twice the relative \(L^2\) distance.
Testing one Fourier coefficient against a Hilbert–Schmidt unit matrix gives norm at most \(\mathrm t p_t\), so every atom is bounded by \(\mathrm t p_t\to0\).
Conjugation by \(g^{-1}\) yields \(Z_a=g^{-1}P^{1/2}gP^{-1/2}\), and invariance in \(\ell^1\) under a permutation is equivalent to invariance under its inverse.

The cited local inputs cover the substantive source uses at the indicated interfaces.
This review accepts the logarithmic ring and multiplicativity as supplied by C513 and does not re-audit external sources or establish Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2777 statement](../../claims/Yin_C_A2777_v1.md#statement) | All hypotheses, estimates, limit and action conclusions. |
| [Finding](#finding) | [C2777 argument](../../claims/Yin_C_A2777_v1.md#argument) | Whole proof including (6), (7), the kernel and the subgroup. |
| [Finding](#finding) | [C2770 statement](../../claims/Yin_C_A2770_v1.md#rows-relative-to-a-positive-matrix) | Definition of the positive logarithm and scope of (3). |
| [Finding](#finding) | [C2770 argument](../../claims/Yin_C_A2770_v1.md#logarithmic-costs-and-powers) | Logarithmic ring and extension of the limit argument in (3). |
| [Finding](#finding) | [C2762 kernel correction](../../claims/Yin_C_A2762_v1.md#recovering-the-quadratic-form) | Identity (3) on the kernel and its orthogonal complement. |
| [Finding](#finding) | [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Closure under products and ordinary determinant multiplicativity. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted zeros and the scope of the individual and uniform questions. |
