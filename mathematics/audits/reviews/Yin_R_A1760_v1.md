---
author: Yin
---

# Independent review of the common approximation of sparse logarithms

## Finding

At 2026-12-24T23:30 UTC, I found that both estimates in [C1798 v1](../../claims/Yin_C_A1798_v1.md#decision-initial) follow with the stated uniformity.
I reviewed the whole proposal through its initial decision as an isolated agent with no role in developing the proof.
I read the statement and argument, then the invoked sublevel estimate in C1790 and its proof.
I received no proposer discussion, defense or earlier review of this proposal.

Length-two tests compare every pair of labels, including the constant.
Keeping one representative of each class therefore preserves both restrictions and gives the ambient bound needed even off the groups.
On each group the retained labels generate a finitely generated torsion-free abelian group, and Haar integration gives exactly the character moments used in [C1790 (4)](../../claims/Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies).
In that proof the circle specialization preserves coefficient moduli, and after the extreme frequency shift the derivative divided by the span has a coefficient of modulus at least \(1/2\).
The induction and monotone-interval estimate thus apply uniformly with \(s=r+1\) for \(r\ge1\).
In particular zeros are Haar null regardless of multiplicity, and the negative tail in (3) controls every fixed finite moment.
This justifies the bounded-\(N\) case, while a single surviving term has zero logarithm under the normalization.
Multiplication by an inverse character preserves the modulus, with the relations then tested on the difference labels.

For a translation of positive size \(\delta\), each angular frequency traverses at most \(2\pi/5\) on the indicated interval.
The centered cosine is strictly positive, and two applications of Rolle's theorem give at most \(2k-1\) distinct zeros for a nonzero derivative with \(k\) frequency pairs.
The zero derivative gives zero variation.
Truncation preserves monotonicity on each piece, so the sum over integer steps costs \(O_r(A+1)\) even if the intervening path leaves the group.
Only the integer translates use Haar invariance.
The two truncation errors cost \(O_r(e^{-A/r})=O_r(\delta^2)\), proving (4) together with the immediate zero shift.

The kernel has length at most \(rq(m-1)\le N/2\).
Its nonnegative Fourier coefficients sum to one and are individually bounded by the constant coefficient, which proves the stated lower bound for \(Z\).
Outside the small box a geometric sum divided by \(m\) has modulus at most \(1/2\) in some coordinate, so \(q\) proportional to \(L\) gives the required decay after normalization.
For large \(N\), multiplying by a test of length four stays within the common relation range.
Every surviving Fourier mode then has phase one at the conditioning point, proving (5) for each fixed \(y\) and both marginals for the constant test.
The coupling is independent of the coefficients.

On the compact translation set the determinant argument works in the restricted space even when its dimension drops.
Row replacement bounds each interpolation coefficient by one, and the number of points is at most the number of lattice vectors of length at most two in \(\mathbb Z^r\).
Since \(D_y\) is real of length at most two, (5) transfers its square.
The near part is bounded by \(C_r\max_i |D_y(v_i)|^2\) and the far part by \(C_r N^{-2A_0-4}\) using the ambient bound.
Taking square roots gives (7).
The fixed translations and (4) give \(\mathbb E B_y\le C_r\delta\log(2/\delta)\le C_r L^2/N\).
Twice the positive log difference is at most \(\log(1+|D_y(y'-y)|/|f(y)|^2)\) almost surely.
Conditional Jensen and (7) bound the contribution of the sample points by \(C_r B_y\), since their squared modulus ratios lie between \(e^{-2B_y}\) and \(e^{2B_y}\).
For \(T=(A_0/2)\log N\), the remaining logarithm is bounded by \(C_r N^{-2}+2(-F(y)-T)_+\), whose mean is \(O_r(N^{-2})\) by (3).
Evenness of the kernel permits the reverse estimate in the same joint law, giving (1).

Integrating the real kernel against the truncated logarithm on \(G_1\) gives a single real polynomial with the claimed support.
The pairings \((G_1,G_1)\) and \((G_2,G_1)\) supply the two supremum and mean bounds, including the equal-group case.
Multiplying the mean error for the truncated function by the uniform error bound raised to \(p-1\) gives \(O_{r,p}(L^{p+1}/N)\).
Integration of (3) gives \(O_{r,p}(N^{-A_0/r})\) for the discarded \(p\)-th moment, so the same polynomial works for all stated \(p\).

The cited C1790 passage supplies the only substantive prior estimate used here.
I found no missing source input in the argument.
This review covers neither the other conclusions of C1790 nor completion of a broader task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1798_v1.md#statement) | Both uniform estimates, common grouping, equal groups and change of labels. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1798_v1.md#argument) | Whole proof, including short translations, conditional tests in both orders, finite interpolation and simultaneous approximation for all finite exponents. |
| [Finding](#finding) | [C1790 decision](../../claims/Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Only the frequency-independent sublevel estimate (4) for a normalized polynomial with at most \(r+1\) terms. |
| [Finding](#finding) | [C1790 sublevel proof](../../claims/Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) | Circle reduction, derivative induction and transfer of the estimate to each Haar law. |
