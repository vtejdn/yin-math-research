---
author: Yin
---

# Matrix summands in the tracial limit of varying rational expressions

## Finding

At 2026-12-29T19:54 UTC I found all three assertions of [C2432 v1](../../claims/Yin_C_A2432_v1.md#statement) proved under the stated hypotheses.
I performed an initial independent review as an isolated agent outside proof development.
I received the fixed Claim and the scope in [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract), then inspected the argument, its dependencies and the applicable source passages without prior verdicts on the Claim or development discussion.
The reviewed Claim had Git blob ID `cf232991a0218d189023455b639c001949b763f4` in the working tree based on `e4ff48d6aa3ad94580679e02e5faa77cce125fcf`.
The finding covers the whole Claim as a comparison between ranks and tracial limits within the analytic and tracial part of the Task.
It gives no verdict on reconstruction or Task completion.

### Operations and limits

The order of evaluation matters even for the introductory example.
The exponential is injective on the indicated interval for every positive integer \(j\), so its distribution has no atoms although its distance from the identity is at most \(1/j\).
Fixed finite expressions can be composed at the level of families, and the uniformly bounded outputs are closed under sums, products and adjoints.
Scalar indicators allow restriction to a set in \(\omega\) throughout.

The trace on the bounded quotient is faithful by the defining ideal.
For completeness one can first approximate each term of a Cauchy sequence in the ball by a strict contraction with error tending to zero, then pass to the indicated subsequence.
Strict contractions have contractive representatives by the quotient norm.
Each reset changes just the new representative outside a set in \(\omega\), giving a uniform summable bound on successive coordinate \(2\)-distances.
The coordinate ball limits therefore represent the required limit without any countable intersection in \(\omega\).
For a positive contraction lift \(x\) of a projection, the bound \(\lvert\mathbf 1_{[1/2,1]}(t)-t\rvert\le 2t(1-t)\) on \([0,1]\) gives the rounding in \(2\)-norm, also after compression inside a lifted corner.
Trace preservation implies normality of the inclusions by testing the positive difference between the two candidate suprema of a bounded increasing net.

Polar decomposition in a matrix amplification gives the affiliated inverse between the supports by taking the reciprocal on the positive spectrum and zero at zero.
This construction persists in a larger tracial algebra since the inclusion preserves spectral projections.
The support traces agree on the two sides by polar decomposition, with summed diagonals on matrices.
The left support of a product is bounded by that of the first factor and the right support by that of the last, while the range of a sum lies in the join of the ranges.
In [C2422, (3)](../../claims/Yin_C_A2422_v1.md#passing-to-a-complete-regular-ring), put \(a:=X^\dagger\) and \(b:=Y^\dagger\).
The outer terms in the difference identity are \(aa^*(X^*-Y^*)(1-Yb)\) and \((aX-1)(Y^*-X^*)b^*b\).
Together with \(a(Y-X)b\) these give the factor three for rectangular matrices.
Thus conjugation by a repeated reflection changes each fixed expression by rank tending to zero, even with arbitrarily large scalar coefficients or intermediate inverses.
For the difference \(d\) at the output, \(\|d\|_2^2\le\|d\|^2\operatorname{rk}(d)\) now applies with a uniform norm bound.
The reflection commutes with the resulting classes and hence with their generated von Neumann algebra, which proves the assertion for the projection.

### From coordinate summands to the limit

The simultaneous kernel in [C2419](../../claims/Yin_C_A2419_v1.md#the-simultaneous-kernel) detects intertwiners into the normal left representation.
A nonzero intertwiner from the irreducible tuple gives a reducing copy and hence a normal quotient onto \(M_n(\mathbb C)\) supported on a central summand.
Two equivalent copies on different central summands would force the generated algebra to act diagonally there.
In the defining matrix representation on the selected summand, the projection onto the normalized identity vector has partial trace \(I_n/n\) with the second trace summed.
This proves the formula for \(z_j\), also for one letter, where only size one occurs.
The kernel projection is an allowed output by the relative inverse formula.
The word spans grow strictly until stable in dimension at most \(n^2\), so one fixed list suffices for arbitrary matrix units after varying scalar coefficients and cutting by \(z_j\).
At positive limiting weight the trace metric on the corner detects all entries, giving exactly \(M_n(\mathbb C)\) in the limit.
Distinct families modulo \(\omega\) give orthogonal nonzero projections.

### Exact levels and common subprojections

For a minimal \(f\) of the matrix summand, any specified self-adjoint test \(u\) commuting with \(f\) satisfies \(uf=cf\) for a real scalar \(c\).
The coordinate laws are probabilities by positivity and normality of the compressed trace, even when the lifts \(f_j\) do not commute with the spectral measures.
Their first two moments for the test converge to \(c,c^2\) since \(\tau_j(f_j)\) tends to \(\tau(f)>0\).
The exact level projections and the rational contractions are available for every choice of parameters, including in the corner with its own identity.
If the largest point mass has positive ultralimit, testing a maximizing singleton forces that limit to be one by the variance formula for a projection.
Such a maximum exists whenever there is an atom by summability.
Faithfulness then gives (1).

In the other case compact support and upper semicontinuity give the shortest closed interval of mass at least \(1/10\), with positive radius once all singleton masses are smaller.
Four intervals of half its length cover the double, so at least \(6/10\) of the mass lies outside the double.
The variance of the chosen rational contraction is half the mean squared difference of two independent copies, hence at least \((1/10)(6/10)(1/2-1/5)^2\).
This contradicts vanishing variance even when the radii approach zero.

The image of the output algebra on the central matrix summand is dense and finite dimensional, hence surjective.
For the self-adjoint lift of \(e_{11}\), the tests commute with \(f\) because they commute with the lift on the summand.
The selected level projection contains \(f\) in the limit, so it is nonzero on a set in \(\omega\).
On that set its eigenvalue is bounded by the norm of the lift and tends along \(\omega\) to one by the eigenvector equation.
The same equation puts the image of the projection under \(e_{11}\), giving equality.
Every corner test thereafter acts as a scalar on \(f\).

Suppose \(T_j=T_jp_j=Q_jT_j\) for a column of bounded outputs and a matrix projection \(Q_j\) whose image under the amplified representation is zero.
If the selected level \(\lambda_j\) of \(T_j^*T_j\) is positive on a set in \(\omega\), its level projection \(E_j\) gives a partial isometry \(T_jE_j/\sqrt{\lambda_j}\) of norm at most one regardless of how small \(\lambda_j\) is.
Its initial projection has image \(e_{11}\) while its final projection lies under \(Q_j\) and has zero image, an impossibility.
Thus the zero level retains \(e_{11}\).
Stacking columns and using their block diagonal target applies this argument to the exact common kernel.
In particular each complement of a chosen corner level projection can serve as both a column and its own target.
This justifies imposing finitely many exact scalar actions without interchanging intersections and tracial limits.

### Recovery of the whole summand

The common subprojection \(p'_j\) is nonzero on a set in \(\omega\).
There the scalar Gram matrix is positive, and applying \(\pi\) to the compressed products gives entrywise ultralimit \(I_n\).
The inverse square roots are uniformly bounded on a set in \(\omega\) and converge there along \(\omega\) to \(I_n\), preserving the images \(e_{i1}\) and giving exact orthogonality.
The remaining range complement has zero image, so the common kernel argument applies again to the components of \(X_{j,s}V_{lj}\) in that complement.
At the same time it enforces exact scalar action for the real and imaginary parts of all \(V_{ij}^*X_{j,s}V_{lj}\).
This gives (2) on \(p''_j\) with limiting trace at least \(\tau(f)\).
Taking inner products in (2) gives \(C_{sj}^*C_{sj}=I_n\) wherever \(p''_j\ne0\), hence surjectivity.
Applying \(\pi\) gives the asserted limits of their entries.

Consequently the range of \(h_j\) reduces each letter.
The compressed letters belong to the finite dimensional span of the displayed matrix units, and those units themselves belong to \(A_jh_j\).
Weak closure proves equality, independently of irreducibility of the limiting tuple.
The forward direction makes \([h_j]\) a central atom, and its image under \(\pi\) is the identity, forcing \([h_j]=z\).
Finally a positive lower bound on \(\tau_j(z_j)/n_j^2\) bounds \(n_j\), permitting one fixed maximizing size on a set in \(\omega\).
Summability of central weights gives the maxima whenever the supremum is positive.
This proves the reverse inequality for \(a(B)\), and the correspondence gives the forward inequality even at zero.
A minimal projection has atomic central support and the corresponding tracial factor is a matrix algebra, proving the diffuseness criterion.

### Source verification

I checked and accept the following established statements at the indicated uses, without auditing their full source proofs.
In the undated Anantharaman–Popa draft, [Corollary 2.4.14 and Proposition 2.4.15](../../literature/pdf/AP18.pdf#page=46) apply to the tracial factor cut and the weakly closed kernel above.
[Proposition 2.6.4](../../literature/pdf/AP18.pdf#page=53) supplies the faithful trace metric criterion used in [§5.4](../../literature/pdf/AP18.pdf#page=81).
That section treats free ultrafilters on the integers, and the representative argument above verifies the extension to arbitrary ultrafilters.
The cut includes one, avoiding the half-open interval printed in the proof of [Lemma 5.4.2(i)](../../literature/pdf/AP18.pdf#page=82).
[Propositions 7.2.1 and 7.2.3 and Theorem 7.2.8](../../literature/pdf/AP18.pdf#page=108) supply polar decomposition, affiliation and the algebra operations for the finite tracial amplifications.
For bounded self-adjoint tests I checked [Conway, second edition, Theorems IX.2.2–2.3, pp. 263–264](../../literature/pdf/Con90.pdf#page=278) directly.
These give the spectral measure and bounded Borel calculus needed here beyond the passages listed in the Claim's linked edition note.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2432_v1.md#statement) | All hypotheses and all three assertions for finite tuples, arbitrary ultrafilters and fixed expressions with varying scalars. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2432_v1.md#argument) | Whole proof including both directions, common exact levels, observable, diffuseness and commutation in larger algebras. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Analytic and tracial comparison only. |
| [Finding](#finding) | [C2419 v1](../../claims/Yin_C_A2419_v1.md#decision-reviewed-rank-cost) | Matrix weights, simultaneous kernel and minimal projection argument, including the direct one-letter check. |
| [Finding](#finding) | [C2422 v1](../../claims/Yin_C_A2422_v1.md#decision-reviewed-joint-limits) | Coordinatewise rectangular inverse estimate (3) and its support identities. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#tracial-ultraproducts) | Tracial construction, completeness criterion and projection lifting with the closed endpoint. |
| [Finding](#finding) | [AP18 on affiliation](../literature/AP18/readme.md#central-spectral-variables) | Polar and spectral data and affiliated algebra operations in finite tracial amplifications. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Second edition, Theorems IX.2.2–2.3 on spectral measures and bounded Borel calculus. |
