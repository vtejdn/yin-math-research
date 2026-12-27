---
author: Yin
---

# Independent review of the sharp criterion for Gaussian corrections

## Finding

At 2026-12-27T21:28 UTC an isolated agent for Yin reviewed the complete [candidate of 2026-12-27T21:25](../../claims/Yin_C_F0831_v1.md#decision-amplitude-test-candidate).
The reviewer had no part in proof development and received the fixed claim, the indicated support and dependencies, and the applicable rules.
The reviewer checked the arguments listed below without proposer discussion, author defenses or prior review conclusions.

**Verdict.** The proof establishes the stated equivalence for a uniform guarantee over the specified references, errors and couplings, including the operator norm variant.
Sufficiency extends to parameters chosen before the fresh Gaussian draws with the stipulated conditional law.
Necessity concerns deterministic parameters.
No mathematical gap remains in this scope.
The deterministic examples do not decide the original Wigner question or complete Axis B.

### Unequal amplitudes and the mode of convergence

At a regular level the nonincreasing factors \(s_i^\downarrow(L)e^{-b_i}\) give the maximizing prefix by retaining factors greater than one.
Its log product is exactly the sum in (3) since \(b_i\ge0\).
The exterior trace bound costs at most \(k\log(1+C)\) in logarithms on the norm event.
For \(k\le n\) the two nets have combined log size \(O_m(n)\), absorbed by the Gaussian scalar tail at a sufficiently large constant.

For the lower bound one can phase all \(k\) columns of \(G\) in the singular bases, taking degree one on the maximizing prefix and zero elsewhere.
The principal minor is then fixed, including its factor \(\prod_{i\le a}e^{-b_i}\).
Taking degree one on the first \(a\) rows of \(G\) and of \(\overline H\) forces the same row set in the diagonal Cauchy–Binet expansion.
Each phase acts separately through rank at most one.
For \(0<\alpha<1\) successive circle integrations cost at most \(C_\alpha^{k+2a}\).
The two independent Gaussian minors cost at most \(C_\alpha^{2a}(n^a/a!)^\alpha\) in the negative moment by the conditional gamma laws of squared column distances.
Here \(a\log(en/a)\le k\log(en/k)\) for \(1\le a\le k\le n\).
The constant term works for \(a=0\), including all amplitudes zero.
This proves the claimed uniform loss and tail by Markov's inequality.
The empty list gives equality.
On the event \(1\le k\le n\) the integrated failure bound gives probability \(O_R(n^{-10})\) for bad area exceeding \(n^{-2}\) in the radius \(R\) disk.
The remaining widths \(k>n\) occur only finitely often almost surely.
The first Borel–Cantelli lemma on disks of integer radius requires no independence across sizes.
The normalized loss vanishes since \((k/n)\log(en/k)\to0\) along positive widths.

For the unit correction of width \(r\), rank interlacing bounds the error in the negative log sum after dropping \(r\) terms by the reference \(J_{2r}\) of the inverse.
Truncation at \(\log M\) bounds the difference of the two centered normalized positive log sums by \(2r\log M/N+2R/M\).
Taking \(n\) large before \(M\) large justifies reuse without any nested representation.
Extra terms beyond \(r\) cost at most the reference \(J_{(k-r)^+}\) of the inverse.
The remaining loss is \(D_n/m\), including all missing directions by infinite padding.
For normal references Cauchy–Schwarz and the uniform disk integral of \((\log^-|z-y|)^2\) give the required \(L^2\) bound \(O_R(\sqrt{h/N})\).

Weak convergence implies convergence of potential differences by continuity of the centered kernel into disk \(L^2\), including at infinity.
Conversely the uniform \(L^2\) bound upgrades convergence of differences in product area to \(L^1\).
Averaging one variable removes a scalar, and testing the distributional Laplacian gives vague convergence.
The limiting probability has full mass, giving tightness and weak convergence.
In the harmonic example all \(r\) leading logs exceed \(n/\log r\) eventually at each fixed \(z\ne0\), so \(D_n\) equals the harmonic sum divided by \(\log r\) and tends to one.
Discarding scalars is essential.

### Two quantiles

Multiplication by the determinant turns the inverse exterior minors into signed complementary polynomial minors.
Write \(M_p\) for the maximum of the resulting norms, including the absolute determinant.
A scalar compression fixed at a maximizing point has the same positive maximum as \(M_p\) on the disk.
Its log deficit therefore dominates the log deficit of \(M_p\) pointwise.
Factoring this polynomial and the determinant after scaling the disk gives two \(O(N)\) integrated deficits, since each translated negative logarithm has uniformly bounded integral.
Their sum bounds the integral in (4) by the triangle inequality, uniformly in the chosen index.
The exterior bound for a sum costs \(N\log 2\) and \(J_N(\Delta_n)=J_r(\Delta_n)\) eventually.
The shifted reference costs \(O(n)\) on finite-budget sizes, so subtraction of the log determinant and integration give (5).

In (6) the unsaturated tail has average at most \(S_N/r\).
Its contribution after division by \(n\) is bounded by \(\omega_n\max(1,S_N/(n+B))\) for finite \(B\), and by \(\omega_n\) otherwise.
This tends to zero in area even for alternating budgets.
The two quantile events each have mass at least \(\delta\), including when the distribution has atoms.
Only the two fixed endpoints of the interval need (4).
A union bound with (5) when applicable leaves a point in each event with all required controls.
For \(D>0\) the upper endpoint is attained or exceeded off the spectrum, so all prefix costs through it are finite.
The difference of the two interval sums cancels both centering constants and gives (8) with four errors.

For finite \(B\), saturation through \(p_+\ge r/2\) bounds \(b_{p_+}\) by \(2C_\delta L\).
If \(0<p_+<r/2\), truncation there would force \(\omega_n\ge1/2\).
Thus the bound from (1) holds without truncation up to a fixed factor throughout this prefix.
It bounds \(b_{p_-+1}\) by \(O_\delta(\omega_n n/D)\), and (8) then gives \(b_{p_+}=O_\delta(n/D)\).
Reversing the interval, \(r-i+1\ge p_+-i+1\) yields the stated minimum bound.
When \(0<D\omega_n<1\), the sum is at most \(\omega_n(1+\log D)\).
Otherwise splitting at \(\lfloor D\omega_n\rfloor\) gives \(O(\omega_n(1+|\log\omega_n|))\) for \(0<\omega_n<1\).
Zero width or zero \(\omega_n\) costs nothing.
The exceptional product area has limit superior at most \(4\delta\) at each positive tolerance, proving the result as \(\delta\) decreases to zero.

### Sharpness and endpoints

Failure of (1) supplies the simultaneous lower bounds at a maximizing \(j\) on a subsequence.
The cycles have diverging minimum length since \(r=o(n)\), and the extra zero sites have vanishing relative mass.
It is the limiting uniform circle law whose potential vanishes in the open unit disk.
The corner entry, geometric series and rank-one resolvent difference give the asserted single large log per cut cycle with uniform bounded errors on the annulus.
For \(j/r\ge\eta/2\) the last \(j\) attenuations among the first \(r\) are at least \(16Nx_1/r\).
In the main term the other \(r-j\) summands can offset at most \((1-j/r)\Delta x\) of the decrease \(\Delta x\).
This leaves a gap of at least \(\eta(x_1-x_0)/6\) between the two outer thirds of the \(x\) interval.

For \(j/r<\eta/2\), \(B/r\ge(\eta-j/r)n/j>\eta n/(2j)\).
The added blocks therefore meet both budgets, with total error rank \(r\).
Their leading logs exceed the long-block upper bound by at least \((1/3-1/16)\eta n/j-O(1)\), which diverges.
Their second positive logs are bounded by rank-one comparison with the scalar inverse.
All remaining attenuations dominate the remaining logs.
Only a scalar survives beside \(-x\) up to uniform error \(O((r+k)/N)\).
In both cases the two subannuli have fixed positive area and separated potential differences, which (3) preserves in product area.
No further subsequence can converge almost surely to the circle law, excluding convergence in probability as well.

At \(r=0\) only the negligible extra terms remain.
For equal nonzero amplitudes the missing indices maximize their part at \(j=h\) when present, and the finite indices at \(j=r\) when present.
The cap \(1+B/n\ge1\) gives (2), and \(k=0<r\) already fails at \(j=r\).
The norm bound gives \(J_r(\Delta_n)\le rL_n\), and both constructions obey that norm bound with \(B=rL_n\).

**Source coverage.** The linked local proofs supply the substantive inputs at the scopes below.
The remaining steps use elementary matrix, probability and logarithmic potential facts.
No unresolved external input or attribution issue was identified at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0831_v1.md#statement) | Entire uniform criterion, random-parameter sufficiency, equal amplitudes and norm budgets. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0831_v1.md#argument) | Weighted determinant estimate, area limits, rank reduction and harmonic example. |
| [Finding](#finding) | [Oscillation](../../claims/Yin_C_F0831_v1.md#oscillation) | All estimates (4) through (8), quantile choices, budget truncation and product-area limit. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_F0831_v1.md#sharp) | Both constructions, admissibility and failure even in probability. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularization question and distinction from the original random inputs. |
| [Finding](#finding) | [Earlier comparison](../../claims/Yin_C_F0828_v1.md#statement) | Relation to the nested model and scope of the prior rank guarantee. |
| [Finding](#finding) | [Reference](../../claims/Yin_C_F0827_v1.md#reference) | Resolvent hypothesis and normal case. |
| [Finding](#finding) | [Gaussian tests](../../claims/Yin_C_F0627_v1.md#gaussian) | Norm tail, phase extraction and negative moments at one step. |
| [Finding](#finding) | [Two levels](../../claims/Yin_C_F0510_v1.md#centering) | Equivalence of weak convergence and potential differences for planar probabilities. |
| [Finding](#finding) | [Equal rank](../../claims/Yin_C_F0828_v1.md#same-rank) | Interlacing and centered positive logs for unrestricted errors of rank at most the width. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Continuity and boundedness on disk norms. |
| [Finding](#finding) | [Laplacian test](../../claims/Yin_C_F0418_v1.md#two) | Removal of additive constants and recovery of measure tests. |
