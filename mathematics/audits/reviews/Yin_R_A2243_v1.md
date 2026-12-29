---
author: Yin
---

# Independent review of scaling with vanishing regular values at exclusive poles

## Finding

At 2026-12-29T06:59 UTC I independently checked the full statement and argument of [C2278](../../claims/Yin_C_A2278_v1.md#statement) through its initial decision of 2026-12-29T06:57 UTC, Git blob `c72e6e27d8ce18a97f6da15a6941f9509e39586e`.
I was an isolated reviewing agent for Yin with no role in developing the proof.
I read the fixed proposal first, then the cited mathematical inputs at the scopes below and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) for context.
I received no development discussions, defenses or prior review findings.

The proof establishes (2) for the stated units and the entire indicated class of algebraic multipliers.
Exchanging the pair inverts the multiplier and exchanges the two square divisibilities.
For a simple exclusive pole, division by its single denominator factor leaves zero regular value exactly when the corresponding Laurent numerator on \(H\) has a second factor.
Thus the necessary condition at \(1/64\) follows for squarefree denominators.

In the simultaneous right cancellation, a full pole cannot become missing at a surviving root since a left factor of the new numerator would divide the old one on the left.
On the truncated coset module a kernel vector off \(H\) for right \(g-\xi\) would propagate along an infinite orbit.
On \(H\) cancellation at multiplicity \(e\) leaves order at least \(2e-1\ge 2(e-1)\) where the square is required.
If either exclusive set disappears, the remaining pair meets the nested hypotheses of C2271 in one order, including the constant case.

The separation and formal lift in C2262 precede its use of full poles for both members.
At each primary factor of \(u\), testing (3) at a unit \(b^y\) forces every \(d_x\) to vanish there, and the exchanged test works at \(w\).
Off \(H\) malnormality makes the left and right Laurent variables independent, so the two factors share no irreducible divisor and their product divides each corresponding double-coset component.
On \(H\) the squares supply exactly this product.
At a shared root the surviving right coefficient and (3) give a unit pair at one \(x\), hence the common ratio with the factor \(\lambda^{-1}\) on the right.
Thus \(u(b-fd)\) is left divisible by \(a\) and \((bk-\lambda d)w\) is right divisible by \(a\), also when \(v=1\) and \(f=k=0\).

I checked (6) before evaluation, with \(\lambda z=\lambda^{1-n}\) for crossings of \(n-1\) factors and \(z=\lambda^{-n}\) for \(n\).
In particular \(N=\lambda z uW\widehat Q w=zAk-zuWM\) uses (5) inside the expression.
In (7) the reduced inverse is \(1\) modulo \(z^2\), and successive monic divisions preserve that factor in both residual coefficients.
For \(A\) the two modulus terms are \(aIw,uIa\).
For \(V\) they are \(zbJw,NBw\), and the error \(-z^2fuJM\) has the needed factor since \(zfuJ=\lambda^{-1}uI-LW\).
Here \(Ir=WwT'\) and \(pJ=TuW\) give the complementary terms in (9).
The three pieces outside \(pDr\) factor through \(A,N,V\) respectively.
The sole remaining term \(TuWwT'\) gains the factor \(\lambda z\) at the preceding step, proving (10) with fixed regular maps.

Only group-ring multipliers remain when taking the quotient.
Two starting vectors suffice to bound the level for both parities, and minimality gives infinitely many nonzero projections when \(j>0\).
For \(j=0\) each \(W_n\) is nonzero because its image in \(U\) is a unit.
The identities specialize in a power basis, and avoiding the zero sets of the finitely many denominators at \(z=0\) keeps the maps bounded for all sufficiently late indices on the closed polydisks.
On each branch the permutation actions give a uniform bound \(C\alpha^n\) for the step of length two, with \(\alpha<1\) common to all embeddings.
The sum of the step indices is \(n^2/4+O(n)\).
The original \(2n+1\) operations each use fixed scalars times integral maps, so clearing their multiplication matrices costs linear degree regardless of support size.
Branch separation, denominator clearing and coefficient recovery on fixed polydisks therefore cost at most exponentially in \(n\), also in the point case.
All conjugates of every cleared coefficient eventually have modulus below one uniformly in the coordinate, forcing zero by the integer norm.

I found no missing substantive source for these steps.
The review uses the fixed dependencies at the stated interfaces without reauditing their earlier inputs.
It leaves open the case of nonvanishing regular values and the determinant questions in A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2278_v1.md#statement) | All pole orders, square divisibilities, multiplier quantifiers and squarefree consequence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2278_v1.md#argument) | Whole proof through (3)–(10), the common quotient and the arithmetic contradiction. |
| [Finding](#finding) | [C2262](../../claims/Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Right cancellation, separation before taking ratios, formal lift and integral bimodules with permutation quotients. |
| [Finding](#finding) | [C2271](../../claims/Yin_C_A2271_v1.md#decision-reviewed-nested-poles) | Missing poles under cancellation and nested exclusion in both orders, including the ordinary case. |
| [Finding](#finding) | [C2265](../../claims/Yin_C_A2265_v1.md#decision-reviewed-cyclic-shifts) | Power basis specialization, linear degree for original products and recovery of integral coefficients at every embedding. |
