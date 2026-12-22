---
author: Yin
---

# Small singular values of a free sum over an arbitrary tracial base

## Finding

At 2026-12-22T21:57 UTC I independently checked the entire statement and argument of [C1317 v1](../../claims/Yin_C_A1317_v1.md#decision-initial) in the revision registered at 2026-12-22T21:54 UTC.
I reviewed it for Yin as a separate agent who took no part in developing the proof.
For this initial review I read the applicable rules, the fixed claim and the necessary dependency passages, consulting the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) only to distinguish scopes.
I received no development discussion, author defense or prior review conclusions for this claim.

**Mathematical finding.**
The argument establishes (2) under the two fixed tests and (3)–(4), injectivity under the stated decay, and uniform integrability under the stated uniform hypotheses in the variable case.
I found no missing step.
The estimates concern a normalized tracial state and include zero in the spectral tail.
They provide a sufficient criterion for these free sums and do not establish the tests for general group-ring matrices or decide the omitted-zero determinant questions.

### Resolvents and compressions

Grouping the other summands preserves freeness over \(\mathcal B\) by expansion into centered alternating words in the other factors.
For the resulting pair the interior formula gives
\(\omega_i(-s+\mathrm i y)=P_i+E_i((-s+\mathrm i y-T)^{-1})^{-1}\).
As \(y\downarrow0\) the expectation tends in norm to \(-E_i(R)\), whose negative dominates \(1/(q+1)\), so the limit of \(\omega_i\) is \(-H_i\in\mathcal B\).
All inversions here are at fixed \(s>0\).
The order comparison with \((P_i+s)^{-1}\) gives \(H_i\ge s\), and \(C^{-1}=E((P_i+H_i)^{-1})\le H_i^{-1}\) gives the other comparison.
The tower property and bimodularity give \(E(P_iR)=1-H_i C^{-1}\), with multiplication by \(C\) on the right after summation.
This verifies (5) without a dimension or expected-kernel assumption.

The scalar resolvent weight is at least \(1/2\) through \(s\), inclusive.
For the upper bound in (6) the inverse compression dominates \((P_i+P_i H_i P_i)^{-1}\) in the corner, hence \(P_i-P_iH_iP_i\).
The constant cancels by \(\sum_i\tau P_i=1\), and \(\sum_i\tau(P_iH_iP_i)\le\sum_i\tau H_i=(q-1)\tau C+s\).

The range of \(C^{1/2}v_i\) is closed and its support has trace \(\tau v_i\) by polar decomposition.
The projection formula for the corner inverse applied to \(R_i^{-1}\) gives (7), since \(P_i C^{-1/2}V_i=0\) and \(R_i=C^{1/2}E_i(R)C^{1/2}\).
Zero corners contribute zero.
For (8), writing \(U=E W_i\), the two mixed traces are conjugates bounded in modulus by \(\|F D_i\|_2\|F U\|_2\le\sqrt{\tau(F)\tau(FW_i)}\).
Alternatively their bound is \(\|F W_i^{1/2}\|_2\|D_i W_i^{1/2}\|_2\le\sqrt{\tau(FW_i)\tau W_i}\).
The latter estimate uses no contraction assumption on \(W_i\).

### The two spectral tails

Conjugation back gives \(Z_i=v_i Z_i v_i\) and \(E Z_i\le C^{-1}\).
On the upper side the right cut of \(pK_i\) has trace \(r_\epsilon(K_i p)\) by polar decomposition.
The inequalities \(v_i p v_i\ge\epsilon^2v_i\) and \(p C^{-1}\le p/T_0\) give \(\tau(F W_i)\le\alpha\tau W_i\).
The closed cut through \(t\) leaves precisely \(h(t)\) on the complement, so \(\tau W_i\le2h(t)\) for \(\alpha\le1/2\).
The second mixed-trace bound thus contributes at most \(4q\sqrt\alpha\,h(t)\) in (9).

On the lower side the discarded cut of \(K_i p K_i\) starts at \(1-\epsilon^2>0\), including equality.
Its trace transfers to the cut of \(pP_i p\) through \(\epsilon^2\) in \(p\), including its kernel there.
This gives (10) with \(\sum_i\tau K_i=q-1\).
Here \(v_i(1-p)v_i\ge\epsilon^2v_i\) bounds \(\tau Z_i\) by \(\epsilon^{-2}\tau((1-p) Z_i)\).
The complementary cut of \(C\) begins at \(T_0\), so pairing \(E Z_i\le C^{-1}\) with it retains exactly the restricted inverse integral used in (11).
Summing \(\tau((1-F)D_i)\) costs at most \((q-1)(1-f(t))+s/t\).
After absorption in (12), the two contraction factors can be bounded by the maximum of
\((q-1-\delta)/(q-1-\delta/2)\) and \((q-1)/(q-1+\delta)\), strictly below one even for \(q=2\).
The additive constant in (13) can cover \(\alpha>1/2\) by \(h\le1\).

### Iteration and integration

The strict tails at \(\sqrt{s}\) sum to at most one, and the selected half-trace condition persists by monotonicity.
The backward gaps sum to at most \(u/4\), so \(s/t\le e^{-u/4}\) throughout.
Iteration from the far endpoint gives the weights \(\theta^j\) in the displayed order with \(c=1/32\), and a remainder at most \(\theta^n\) after \(n\) steps.
Cutting \(\tau C\) at \(s^{1/4}\) or \(s\tau(C^{-1})\) at \(s^{3/4}\) gives (3) via (6).
Boundedness of \(\psi\) permits dominated convergence for injectivity, using faithfulness at the kernel.

For \(X=(\log^-T)^b\), integrating the spectral tails against \(bu^{b-1}\) over \(u\ge U\) gives \(\tau((X-U^b)_+)\) by nonnegative integration, including infinite values.
The rescaling costs \(c^{-b}(j+1)^{2b}\), summable with the geometric weights for every \(b>0\).
For fixed \(q,\delta,b\), a common bound on \(\psi\) and uniformly small weighted integral tails bound all the full integrals uniformly.
One may thus discard the large indices uniformly before letting \(U\) grow at each remaining index.
Since \(X\mathbf1_{\{X>2U^b\}}\le2(X-U^b)_+\), this verifies both (4) and the uniform integrability assertion.

At fixed \(\epsilon\), the two small terms in (9) together cost at most \(\delta/2\) for large \(L,u\), giving the stated strict contraction.
On the lower side the half-open annuli in (11) have upper endpoint \(\sqrt{s} L^{-(j-2-l)}\), so their traces are bounded by \(f_{j-2-l}\), even with atoms.
The induction starts at all nonpositive indices with \(1\le B\rho^j\).
Substitution gives exactly \(b_0 B\rho^j\) for the recursive terms and \(A e^{-u/4}\le A\rho^j\) for \(j\le m\) since \(L\rho>1\).
With \(\theta<\rho<1\) fixed, \(b_0\) tends to \(\theta/\rho<1\) as \(L\) grows, so the stated \(B\) suffices.
Both final cuts cost at most \(s^{1/4}\) apart from the decaying tails, and \(r^m\le r^{-1}s^{-\log r/(4\log L)}\) for \(r=\theta_1,\rho\).
The bound one absorbs bounded \(u\), proving (2) with the claimed dependence.

### Source completeness

I found the recorded sources adequate for the uses below.
I checked the local regularization and grouping arguments and matched the external statements to their recorded source inspections.
I accept BBL21 in the selected arXiv v2 edition and AP18 in the selected 338-page draft at those scopes, without a new audit of the original proofs.
The grouping calculation transfers from the matrix setting because the interior identity already allows the general base.
No graph estimates, finite-dimensional compactness or logarithmic identities from the earlier claims are required.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1317 statement](../../claims/Yin_C_A1317_v1.md#statement) | Both tests and all conclusions (1)–(4), with normalized trace, constants, injectivity and uniform integrability. |
| [Finding](#finding) | [C1317 argument](../../claims/Yin_C_A1317_v1.md#argument) | Whole proof, including (5)–(13), endpoint choices, both iterations and moment tails. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | General-base resolvent part of (3) at positive regularization. |
| [Finding](#finding) | [C1282](../../claims/Yin_C_A1282_v1.md#several-summands-and-the-logarithmic-identity) | Grouping the other summands and deriving the sum in (4). |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Negative-axis limit and order calculation used by C1287 and C1282. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior (3.7), p. 8, for bounded selfadjoints and expectation onto the specified generated algebra. |
| [Finding](#finding) | [AP18 spectral calculus](../literature/AP18/readme.md#central-spectral-variables) | Sections 2.2 and 7.2 on spectral calculus and polar supports. |
| [Finding](#finding) | [AP18 expectation](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3 for nested tracial expectations. |
