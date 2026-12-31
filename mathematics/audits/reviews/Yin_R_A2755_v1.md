---
author: Yin
---

# Scaled products under shifts and commuting changes of coordinates

## Finding

At 2026-12-31T16:00 UTC an isolated agent working for Yin independently checked the full statement and argument of [C2769 v1](../../claims/Yin_C_A2769_v1.md#statement).
The agent had no role in the proof development and received the fixed mathematics, the specified input passages and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without development discussions or earlier assessments.
The argument establishes the stated exclusion and conditional bounds.
The conclusion \(0<\nu_{[-n,n]}<1\) for all sufficiently large \(n\) retains the hypothesis of arbitrarily long gaps arbitrarily far to the left from the same bullet.
Injectivity alone supplies the upper bound there.

### Gram matrices

For \(R=A\gamma(A)^*\), the identities \(\gamma R=R^*\) and \(\mathrm t(R)=\mathrm t(X)/\lambda\ne0\) force \(\lambda\) to be real.
Thus \(Y=(\operatorname{sign}\lambda)R\) is positive and fixed by \(\gamma\).
In the algebra of operators affiliated with the finite matrix von Neumann algebra, as in [C2319](../../claims/Yin_C_A2319_v1.md#two-finite-computations), injectivity of the square gives full support on both sides.
With closed products, \(R^*X^{-1}R=\gamma X\).
For any positive solution \(Z\) of (4), the positive operator \(X^{-1/2}ZX^{-1/2}\) is the square of the absolute value of \(Z^{1/2}X^{-1/2}\).
Its own square is independent of \(Z\), so uniqueness of the positive square root and cancellation give \(Z=Y\).
Consequently \(g_1\) fixes \(X\), and every \(g_i\) fixing \(X\) preserves the two data in (4), hence \(Y\).
Conjugating by \(\alpha\) advances the index by one.
The identity \(g_j\alpha^n=\alpha^n g_{j-n}\) gives (5) for \(j>n\), while applying \(\alpha^{n-1}\) to (1) before projection gives exactly (8).

Separating the identity from the nonidentity labels of one fixed power preserves its trace.
The positive contraction bound and spectral convergence therefore allow one quotient with initial nullity \(<1/(2s)\).
Equation (8) makes the ranks nondecreasing there.
Stabilization puts \(\bar g_n\) in the tail starting at \(n+1\), which fixes \(M_n\).
This uses no descent of \(\alpha\).
For the resulting common Gram matrix the dense range in its support corner gives \(0\le UV^*\le p\).
Hence \(p-UV^*\) has the support of \(p-(UV^*)^2=U(I-V^*V)U^*\), of rank at most the common nullity.
Congruence by \(M_n^{1/2}\) and the difference Gram identity transfer that strict rank bound to \(P-Q_0\).
The coefficient Hilbert–Schmidt estimate in (7) gives the opposite weak bound \(1/(2s)\) for any nonzero difference, even after collisions.
Equality of the two matrices would force geometric decay of the nonzero \(M_n\), impossible since each coefficient entry is a subset sum from a fixed finite list and is bounded in modulus by the operator norm.

In the coordinate case the shifted site maps at \(r\) are \(\gamma_{r-i}\).
They commute and generate finite groups on each finite projection.
For the single swap, step \(j\) leaves its choice at site \(n+1-j\) after \(n\) steps, with the exceptional pair at \(n\) determining the length.
Thus that example and the comparison with the even-period restriction of [C2347](../../claims/Yin_C_A2347_v1.md#a-finite-list-in-one-direction) are consistent.

### Integral products

In (9), \(\alpha^{-1}\) reads site \(i+1\) at \(i\).
Each unchanged step multiplies the projected product by \(q\) after relabeling.
Integrality and the uniform coefficient bound force both ends of a run of length \(L\) to vanish.
In the Gram case a zero propagates forward even through a changed step because \(A_EA_E^*=0\) implies \(A_E=0\).
Each site separating two previously indistinguishable labels increases the number of classes by at least one, so \(s-1\) sites suffice for \(s>1\).
For \(s=1\) any single site works.
Every negative block of length \(L\) must then meet a changed translate.
Counting each site at most \(|E|\) times and shifting the endpoints by fixed amounts gives the claimed lower density.

For general factors the dimension lost on \(\overline{\operatorname{ran} B_E}\) is at most \(\dim\ker A_E\).
Thus the sum of the two factor nullities dominates \(\nu_E\), and (9) makes their maximum a lower bound for \(\nu_{E+1}\).
A gap accommodating the width of \(E\) and \(L\) steps starts the forward estimate at nullity \(k\).
Only shifts in \(D-E\) can reduce it, by at most a factor of two each by (11).
There are finitely many steps to the target, with at most \(|D||E|\) possible losses for finite \(D\), yielding positivity and the stated quantitative bound.
For injective \(T\), each fixed polynomial trace agrees on all sufficiently large boxes, so choosing the power first gives \(\nu_{[-n,n]}\to0\).
Under the gap hypothesis the resulting fractional nullity over a torsion-free direct power violates complex strong Atiyah, as required by the last implication of [C1114](../../claims/Yin_C_A1114_v1.md#statement).

The gain estimate needs no gap assumption.
Full product rank forces both factors to have full rank.
In [C1327 (4)–(5)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) the transformed product divided by \(c^2\) is \(q^{-1}\) times the original scaled product, with unchanged marginal laws.
Passing from normalized trace to summed trace multiplies the sum of the two tails by \(k\), and including the upper endpoint can only increase it.
For \(t=m\log q/8\) this gives \(\liminf_m m p(t)\ge8k\).
The kernel projection in [C2765](../../claims/Yin_C_A2765_v1.md#a-fixed-integral-comparison) vanishes for \(W\), so its [threshold (5)](../../claims/Yin_C_A2765_v1.md#two-thresholds) applies with size \(2k\) and the prescribed integer \(c\).
Since the supremum in C2765 (1) exceeds \(t-\log 2-1\), some admissible integral columns exceed this threshold even if the supremum is infinite.

The specified input statements and conventions match these uses.
[C2015 (1)](../../claims/Yin_C_A2015_v1.md#why-look-at-the-two-products) identifies the motivating equation.
This review covers the interfaces above and takes the cited results as inputs, without a new audit of their proofs or external sources.
It establishes neither existence of the two factors nor completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2769_v1.md#statement) | All hypotheses and conclusions, including the coordinate examples, gap condition and gain bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2769_v1.md#argument) | Entire proof, including the affiliated identity, quotient rank estimates, both integral cases and the specified input interfaces. |
