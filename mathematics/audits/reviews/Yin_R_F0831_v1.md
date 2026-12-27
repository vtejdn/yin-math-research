---
author: Yin
---

# Independent review of the scalar interpolation test for weighted Moore–Penrose evaluations

## Finding

At 2026-12-27T21:16 UTC an isolated agent for Yin independently checked the full [candidate](../../claims/Yin_C_F0827_v1.md#statement) dated 2026-12-27T21:13 and the interfaces in the bindings below.
The reviewer had no part in developing the proof and received the fixed candidate, its specified inputs and the review instructions without development discussion, author defenses or prior findings.

**Verdict.** The argument establishes the stated comparison, its sharpness for general scalar families and the sufficient reference criteria with both array examples.
I found no mathematical gap requiring repair.
For a specified weight in the exceptional set, the comparison alone gives no almost sure conclusion.
The examples of failed convergence do not use the Hermitian array model.
This review does not certify completion of Axis B.

### The projection and the degree

Since \(S_t\) is invertible, the minimizing vector selected by the Moore–Penrose rule lies in \((\ker Q)^\perp\).
The residual lies in \(M_tL\) by the normal equation and has prescribed \(V^*\)-coordinate \(V^*b\).
The positive definiteness of \(V^*M_tV\) therefore gives the stated unique residual.
Applying \(Q^\dagger\) kills its component in \(L\), and subtracting the solution term in the output gives the plus sign in the formula for \(F_t-F_1\).
The squared singular values of \(\pi_{L^\perp}EV\) are the \(\lambda(1-\lambda)\) for the compression eigenvalues \(\lambda\).
Thus the surviving columns have exactly the indicated count, including multiplicities.
When none survive, the output is constant in \(t\).
The last \(a\) columns in (1) are affine and the others constant, and the Schur complement has the required minus sign in \(zI-F_t\).
Its scalar multiplier is positive for \(t>0\).
At the free tuple, square injectivity gives an affiliated inverse, so the weights cancel.
The rank limit uses division by \(n\), giving \(\dim L=o(n)\), while the output potential uses division by \(mn\).

### The exceptional set and the quantifiers

At a fixed sample the exceptional levels where the parameter polynomial vanishes identically are among the roots at \(t=1\).
They have zero area.
For the other levels, \(M+|\alpha_j|\le 2M+|t-\alpha_j|\) on the comparison interval.
Averaging (5) over \([0,1]\) controls the change of maxima by \(C_M a_n\).
For \(a_n\ge\delta n\) the summand inside the expectation in (2) is at least \(e^{-c/\delta}\), so the change divided by \(n\) vanishes almost surely under every coupling.

For degree \(b>0\), exponentiation at \(\alpha/b\) followed by the arithmetic-geometric mean inequality produces an average of \(b\) terms.
Replacing \(b\) by \(a_n\) in the exponential upper bound cannot decrease it.
The projected root measure at each level has mass one before weighting, even with multiple roots.
Consequently (2) controls both the constant term and the full mass integrated over the disk and the one-size laws.
Degree zero contributes no bad area.
Taking real parts can only enlarge the inverse powers used in the upper bound.

For \(\beta>\alpha\), eventual mass at most \(2^{-j\beta}\) in the indicated balls excludes an atom at the center and gives a convergent annular bound of order \(\sum_j 2^{-j(\beta-\alpha)}\).
Otherwise the enlarged heavy intervals cover the center infinitely often, with summable costs in every dimension above \(\beta\).
The set where the sum of expected bad areas diverges is defined independently of \(\alpha\), so bounding its dimension for arbitrarily small \(\alpha\) suffices.
The remaining countable union preserves dimension zero.
For each fixed remaining parameter, Tonelli gives summable bad areas on almost every path without any independence across sizes.

In the two-level difference both the leading coefficient and the scalar used to center the kernel cancel.
The centered differences are uniformly bounded in local \(L^2\), so convergence in product area measure gives local \(L^1\) convergence of the differences.
Averaging one variable and testing the Laplacian gives vague convergence, and the full mass of the limit gives tightness.
The reverse implication follows by continuity of the centered kernel.
For each coupling the envelope is common to all weights.
One good weight outside the deterministic exceptional set that works under every coupling thus suffices for every other fixed weight outside it, without intersecting uncountably many events.

### Sharpness

The least block length tends to infinity, including the convention of a full cycle at degree zero.
For a positive degree, small closing modulus below \(\eta\) requires \(|b_n-u|\le 2\eta/3\).
Conversely \(|b_n-u|\le\eta/3\) suffices for modulus at most \(\eta\), with at least length \(\eta/3\) inside the sampling interval for \(u\) in that interval and \(0<\eta\le1\).
These bounds yield the probability conclusion and the divergent lower bound, including at the endpoints.
Equal angular spacing handles the phases, and \(l\le2n/d_n\) gives the common upper radius \(e^{-c/2}\) on the bad events.
Independence gives infinitely many such events almost surely for each fixed \(t\in[1/2,2]\) when the series diverges.
For random degrees one first conditions on the one-size degree and then uses independence of the pairs across sizes.

The norm bound controls ordinary potential norm moments by compact support and kernel continuity.
The reference at zero supplies the lower envelope bound.
The upper bound costs at most \(d_n\log 6\) in excess of \(n\log^+|z|\) at positive degrees, so the two bounds agree after normalization off the circle.
This verifies the good envelope even along paths with infinitely many failures.

### References and realizations

The Schur complement at \(zI-F_1\) is a contraction plus the displayed product for \(0\le t\le1\).
The singular value bound for addition and submultiplicativity of each exterior power give the stated log bound, also for rectangular factors by padding.
Evaluation at \(t=1\) supplies the lower bound.
The pathwise quantifier in (6) accommodates the realized sublinear rank.
For a normal matrix, squaring the sum of the \(h\) largest negative logarithms of eigenvalue distances costs at most \(h\) times the sum of all their squares.
Integration gives the claimed \(O(\sqrt{h/N})\) norm bound.

For a polynomial of degree \(r\ge1\), setting the diagonals to zero meets the raw diagonal moment hypothesis of the input estimate.
Adding the pathwise bounded normalized diagonals preserves the half-power tail bound.
Word truncation gives power \(1/(2r)\) for singular and eigenvalue tails, with bounded shifts absorbed in the constant term.
Constant polynomials need only the uniform norm bound.
Thus ordinary potentials converge, and subtracting them from the positive singular log averages gives convergence of the negative averages in area measure.
The Brown identity makes the limiting negative average finite almost everywhere.
After truncation at height \(j\), the part retained among the largest \(h\) terms costs at most \(jh/N\).
The excess is bounded by the entire excess above \(j\), whose limit in measure tends to zero as \(j\) increases.
This proves (6) with the limits in the required order.

Minimizing over the first block leaves the projected residual and a strictly positive quadratic penalty on the second block.
The unique second component is \(u\pi b\), so the minimum-norm selection in the first component cannot change the output.
For (7), the determinant degree uses \(\operatorname{rank}(X\pi Y)\), whereas \(k\) suffices for the log estimate.
The inverse parameter map preserves zero dimension on a countable compact exhaustion.
The fixed-expression theorem applies at each fixed positive weight because \(\pi=I-L_0L_0^\dagger\).

In the prescribed-kernel model the variance and centering assertions concern the strict upper edges.
The exceptional edges have the correct second moment and contribute \(O(k_n/n)\) to the Lindeberg average.
Their probability of any activation is at most \(n^{-3}\).
The complement determinant has a nonzero highest diagonal monomial, so its zero event is null.
The diagonal truncation average is at most \(k_n/n+n^{-2}\).
These estimates give the claimed eventual kernel dimension for any coupling and allow use of the deterministic degree bound outside summable failures.
For \(W_1W_2\), \(J_k(W_2\pi)\le J_k(W_2)\) supplies the perturbation bound.
In the spike example the diagonal truncation cost is \(1/n\), the positive eigenvalue log average is at least \(n\), and \(J_k(\mathrm i\pi)=0\).

**Source scope.** The fixed theorem statements and cited arguments below supply the inputs used at these interfaces.
The earlier weight comparison serves as context only.
I found no missing substantive source at this scope.
I did not re-audit the upstream proof chains or original literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Parameter theorem](../../claims/Yin_C_F0827_v1.md#statement) | Full statement, normalizations, coupling order and limits. |
| [Finding](#finding) | [Effective degree](../../claims/Yin_C_F0827_v1.md#argument) | Weighted residual, compression rank, determinant and free value. |
| [Finding](#finding) | [Scalar comparison](../../claims/Yin_C_F0827_v1.md#transfer) | Summability, comparison of maxima, exceptional set and two-level equivalence. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_F0827_v1.md#threshold) | Deterministic and random degree constructions and all stated modes. |
| [Finding](#finding) | [References](../../claims/Yin_C_F0827_v1.md#reference) | Schur bound and normal and polynomial resolvent tails. |
| [Finding](#finding) | [Weighted block](../../claims/Yin_C_F0827_v1.md#realization) | Realization, change of parameter, moment consequences and array examples. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular regularized evaluations and free normalization only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, Lindeberg and diagonal conditions. |
| [Finding](#finding) | [Earlier comparison](../../claims/Yin_C_F0821_v1.md#exceptional) | Earlier kernel bound and determinant comparison as background. |
| [Finding](#finding) | [Nested theorem](../../claims/Yin_C_F0799_v1.md#statement) | Fixed expressions, probability, means and centered moments. |
| [Finding](#finding) | [Ranks and singular limits](../../claims/Yin_C_F0477_v1.md#arrays) | Free log moment, kernel dimensions, selfadjoint limits and shifted singular laws. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0510_v1.md#centering) | Kernel continuity and the two-level probability criterion. |
| [Finding](#finding) | [Polynomial theorem](../../claims/Yin_C_F0592_v1.md#statement) | Almost sure weak Brown convergence under the qualitative hypotheses. |
| [Finding](#finding) | [Pathwise estimate](../../claims/Yin_C_F0393_v1.md#paths) | Half-power tails after removing the diagonals. |
| [Finding](#finding) | [Word truncation](../../claims/Yin_C_F0393_v1.md#proof) | Singular and eigenvalue tails for polynomials and bounded shifts. |
