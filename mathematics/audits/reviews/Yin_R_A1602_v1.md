---
author: Yin
---
# Independent review of increasing optimal submatrices and their logarithms

## Finding

At 2026-12-24T11:28 UTC I independently checked the complete statement and argument of [C1642 v1 through its initial decision](../../claims/Yin_C_A1642_v1.md#decision-initial) for Yin.
I was an isolated reviewing agent with no role in developing the proof.
I read the fixed proposal and then the necessary mathematical inputs without proposer discussions, defenses or prior findings on this submission.
The proof passes for the stated stationary operators over arbitrary countable groups, including the possibility of a divergent logarithm at full rank.

### Simultaneous order and individual laws

At each spectral value of \(TT^*\) the row kernel multiplier is nondecreasing in the parameter.
Each consecutive pair on a finite list therefore admits the stationary ordered coupling of C1638.
The joining in C1640 uses just the matching conditional law at the shared time.
The weak limit of conditional cylinder probabilities preserves each marginal and assigns probability zero to order violations at each fixed site and pair of times.
The same argument applies with this entire countable row field in the background, since the supports of \(T^*F_uT\) are measurable, covariant and nested by positivity.

For any finite column pattern the conditional probability in this larger background is a function of \(T,F_u\) alone.
Conditioning again on the original background and \(F_u\) preserves it, giving exactly the second step of C1635.
At the upper endpoint C1632 gives \(r(F_rT)=r\), so \(P-P_r\) is a projection of trace zero and vanishes almost surely.
The resulting column law depends only on the original background, as required for the independent support samples.

Taking coordinatewise right limits on the common event of countable order preserves all inequalities simultaneously and commutes with translations.
For the graph cross term the scalar multiplier \(z/(1+z^2)\), with \(z=e^{x/2}t\) at singular value \(t\), is bounded by \(1/2\) and tends to zero at both ends, including at \(t=0\).
Thus the diagonal block limits and finite determinant formulas give the required laws after testing pattern indicators against bounded background functions.
Admissibility follows at each specified dimension from C1633 and C1632, with the empty pair at zero.
For ordered bits the expected absolute difference equals the increase in the mean, a lower bound for every coupling.
Summation on both sides gives \(2(v-u)\).

### Entropy and the integral

Under the original conditioning the two marginals are determinantal, as is the pair after complementing the input sites.
This recoding preserves both the information in every past and the disagreement indicators.
Applying C1641 in both directions and averaging over the background and root types gives the three bounds in (2) by concavity of \(H\).
The mean disagreements are exactly \(\eta/n,\eta/m,2\eta/N\), so the bounds also apply above \(1/2\) and vanish uniformly as \(\eta\downarrow0\) for fixed sizes.

C1635 (3) gives \(2\mathcal P(F_uT)+h(F_u)=\Psi(x)-xu\) at \(u=d(x)\).
Taking adjoints preserves the positive singular law and exchanges row and column sampling, giving the column identity.
C1633 gives the joint identity, and C1632 supplies the one-sided endpoint costs even for an infinite loss.
The derivative of the integrand of \(d\) is \(z^2/(1+z^2)^2\), bounded by \(1/4\) and strictly positive on the positive spectrum.
Consequently \(L'(u)=-x(u)\) in the interior.
The bound on \(d(x)\) at \(-\infty\) gives \(L(0+)=0\), so the negative part of the integral is finite.
The limit \(L(r-)=2\mathcal P(T)\) allows divergence only towards \(+\infty\) for the integral.
Subtracting from a finite starting value is legitimate, and the entropy bounds with \(v=r\) give convergence of all three logarithms.

### Positive counts and scope

Each of the three operators has rank \(u\) by admissibility and the trace of the selected side.
On the high spectral space of \(A_u\) every nonzero vector still has norm ratio strictly above \(s\) for \(A_v\).
Intersecting the high space of \(A_v\) with \(\ker(A_v-A_u)\) costs at most \(r(A_v-A_u)\) in trace and leaves a space where the two maps agree.
These dimension comparisons use trivial intersection with the complementary low space and require no spectral gap at \(s\).
The high count thus increases by an amount in \([0,2\eta]\) for two selections and in \([0,\eta]\) for one.
Subtracting that increase from \(\eta\) proves both conclusions with atoms at \(s\) included in the low count.

I found no missing substantive source in this argument.
The bindings below use the established inputs at the indicated interfaces, including the joining argument in C1640.
This inspection does not independently recertify their full proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1642_v1.md#statement) | Simultaneous order, optimal conditional laws, fixed-dimension admissibility, minimum disagreement, all three logarithms and both count comparisons. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1642_v1.md#argument) | Both coupling stages, conditional and endpoint limits, entropy estimates, improper integration and high spectral spaces. |
| [Finding](#finding) | [C1632](../../claims/Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Ranks and one-sided and joint costs for the support samples. |
| [Finding](#finding) | [C1633](../../claims/Yin_C_A1633_v1.md#decision-reviewed-variational-minors) | Graph admissibility, marginal kernels, joint entropy identity and endpoint limits of the variational value. |
| [Finding](#finding) | [C1635](../../claims/Yin_C_A1635_v1.md#decision-reviewed-conditional-minors) | Conditional columns given rows, reversed procedure, row identity (3) and relative optimum at full rank. |
| [Finding](#finding) | [C1638](../../claims/Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Ordered conditional couplings of positive contractions in both stationary backgrounds. |
| [Finding](#finding) | [C1640](../../claims/Yin_C_A1640_v1.md#decision-reviewed-invariant-product-comparison) | Successive joinings and conditional cylinder limits on countably many dimensions. |
| [Finding](#finding) | [C1641](../../claims/Yin_C_A1641_v1.md#decision-reviewed-entropy-modulus) | Two directions of (1) for the actual coupled laws in the original background. |
