---
author: Yin
---

# Sharp logarithmic errors for finite products of freely independent operators

## Finding

At 2026-12-25T01:21 UTC I completed an independent inspection for Yin of the entire statement and argument in [C1821 v1 at its initial decision](../../claims/Yin_C_A1821_v1.md#decision-initial), including the examples.
I was the isolated reviewing agent and took no part in developing the proof.
I read the fixed proposal, the indicated transform convention and comparison, and checked the relevant source statements and standard coupling result.
I received no development discussion, author defense or prior verdict.
This finding concerns the claim alone.

**Mathematical verdict.** The proof establishes (1)–(3) with the stated sharp bounds, including the case of nonintegrable logarithms.
Freeness here is freeness of the generated unital star algebras.
In (2) the proof and projection example specify the trace of the positive part, \(\tau\big((\log|Z|-c)_+\big)\).
Explicit parentheses would remove a possible ambiguity.
Taking the positive part after the trace would fail even for a projection of trace \(1/2\) and sufficiently negative \(c\).

**Multiplication.** For a nonzero factor, \(0<\tau(Y(I-Y))\le p(1-p)\) gives \(x'/x=-1/\tau(Y(I-Y))\), hence the stated monotonicity.
As \(x\to\infty\), \(px\to\tau(A)>0\), which gives the endpoint and makes \(a,b,t=O(p)\).
Traciality identifies the laws of \(WW^*\) and \(W^*W\).
In the displayed factorization the coefficient of \(BD\) is \(1+t/(ab)=1/p\).
The centered product divided by \(p(1-p)\) has norm \(O(p)\).
Each positive power begins with a centered \(P\)-term and ends with a centered \(Q\)-term, so the outside factors in the inverse preserve alternation after centering.
Only the constant degree contributes to the trace.
Cyclicity matches all powers of \(PQ\) with those of \(W^*PW\).
Real analytic continuation uses the latter positive operator and \(t(p)>0\) throughout the common interval.
The resulting trace yields \(p\le r_{XW}\) there, and range and kernel inclusion give the two reverse bounds on the support trace.
Thus \(x_{XW}=p x_X x_W/(1-p)\), proving the product formula by induction, including its zero extension.
A zero factor gives zero error everywhere.

**Smoothing and coupling.** For \(r>0\) the finite tail of \(Y+L\) decreases continuously from \(r\) to zero by the strict logistic tail on every finite fiber.
Inverting it gives \(m(p)=\tfrac12\log x_Z(p)=f(p)+\lambda(p)\) on \((0,r)\).
Consequently \(P\) conditional on finite \(Y\) is uniform on \((0,r)\), and filling the remaining interval on the kernel makes it uniform on \((0,1)\).
For real marginals the common rank makes the two events in the threshold integral opposite end intervals, attaining the minimum intersection even with atoms.
The hinge representation of the convex cost uses a nonnegative initial slope and measure, so Tonelli applies without separate moments.
Applied to the conditional laws of \(Y\) and \(f(P)\), the optimal cost is \(r^{-1}\int_0^r\phi(|E|)\).
For each finite \(y\), the two decreasing maps \(F\) and \(\lambda\) make \(L\mapsto\lambda(F(y+L))\) increasing.
Thus the second comparison with an independent copy preserves the conditional marginals and increases the cost weakly.
Adding the discarded kernel contribution on the comparison side gives (3), since \(\lambda(P)\) has the logistic law and is independent of \(L'\).
For linear cost, \(2G(1-G)=G'\) integrates to one.

**Upper integrals.** Below \(r\) all upper integrals are finite by boundedness above of \(Y\), finiteness of the thresholds and integrability of \(L\).
Selecting a top event for \(Y\) independently of \(L\) gives the lower bound on the integral of \(m\), and optimizing the two summands separately gives the upper bound.
Subtracting \(\int_0^a\lambda=B(a)\) yields the signs in (1).
The independent linear bound in (3) allows passage to \(a=r\) on the difference alone.
Taking suprema of the integrals shifted by \(-ca\) yields (2), since both positive parts vanish on the kernel and \(\max B=\tfrac12\log 2\).

**Sharpness.** For a projection the error below \(a\) is \(\tfrac12\log((1-p)/(a-p))\), integrating to \(B(a)\).
At \(a=1/2\) the integrand in the difference of positive parts increases to this error as \(c\) decreases to \(-\infty\).
Scaling the projection shifts both finite logarithms equally, so the supremum also holds at any prescribed \(c\).
For the separated diagonal levels the limiting tail at each shifted level is continuous and strictly decreasing across the required range, which traps the shifted quantile between \(\lambda(v)\pm\varepsilon\) for large \(N\).
With the specified independent uniforms, \(p\) is uniform at each \(k\) and \(|p-U|\le1/k\).
The two applications of Fatou therefore give the full lower bound on the supremum, even when it is infinite.
Scalar identity factors are free from every family and preserve all examples.

**Sources.** Equation (1) of C1694 supplies exactly the real branch used here.
In Haagerup and Möller, arXiv:1211.4457v2, I checked Theorem 2, Definition 1, Lemmas 1, 3 and 5, and Remark 2 on pp. 2–5 and 8.
Taking \(t=1-p\) and \(\mu\) the common squared singular law gives the coefficient \(p S_\mu(-p)^n/(1-p)\) in Lemma 5, with \(p<1-\mu(\{0\})\) in Remark 2.
This coefficient is \(1/x_Z(p)\) for identical inputs, and Theorem 2 gives the weak limit of the laws of \(|Z|^{2/n}\).
The cited comparison is accurate.
The proposal omits an attribution for the standard one-dimensional coupling theorem proved locally.
I checked [Panaretos and Zemel, Theorem 1.5.1](https://link.springer.com/chapter/10.1007/978-3-030-38438-8_1) for probability laws on the line with the nonnegative convex function \(h(s)=\phi(|s|)\).
Reversing the common uniform rank gives the decreasing quantile convention used here.
The source should be credited for this step.
These comparisons require no external proof as a premise, and I did not audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1821_v1.md#statement) | All finite lengths, support, quantile product, kernel convention, inequalities (1)–(3), scaling and sharp bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1821_v1.md#argument) | Whole proof including the resolvent calculation, both coupling comparisons, endpoint passage and every sharpness example. |
| [Finding](#finding) | [C1694](../../claims/Yin_C_A1694_v1.md#statement) | Negative real branch in (1) for a nonzero bounded positive operator. |
| [Finding](#finding) | [Haagerup and Möller](../literature/HM13b/readme.md#yin) | Real transform and identical-law comparison in the indicated preprint, including the atom at zero. |
