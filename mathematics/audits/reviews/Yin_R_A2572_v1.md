---
author: Yin
---
# Recovering input coordinates from a conditional mean

## Finding

At 2026-12-30T19:01 UTC an isolated agent independent of proof development checked the full statement and argument of C2593 v1, including both examples and the endpoint test.
The agent received the fixed mathematics, the A0006 v2 contract and the specified direct inputs before forming this finding, without development discussions, defenses or prior findings.
The argument establishes (2) in both settings and (4)–(6) with the stated restrictions.

### Exact and approximate tests

Write \(P_*=I-U\) and \(M=DJ_0+A\).
Faithfulness gives \(QP_*=0\) since the trace of \(P_*WP_*\) vanishes.
As \(P_*\) is over \(H\), the mean difference multiplied on the right by \(P_*\) equals \(-CMP_*\).
Injectivity of \(C\) suffices for (7) even without a bounded inverse.
In (3), \(C^*C\ge\nu^2T\) gives (8) with the entire loss \(\mathrm t(I-T)\le\alpha\) measured in the summed trace.

In the odd case C2591 gives finitely many actual rational formulas over the amalgam for \(P_*\) by selecting independent rows of the stack.
The infinite cyclic law gives no mass at zero and half the mass on each sign of \(g\).
For \(x\ne0\) the difference \(2g^rx\) forces at least one of the two rational scalars \(z_\pm\) to be nonzero.
Subtracting the invertible pivot size in C2591 (7) gives this scalar rank one, so both kernel projections vanish.
Multiplication on the left by the corresponding arc projection gives equal values for \(z_\pm\) and the selected entry of \(M P_*\) by oddness, contradicting (7) by density of the scalar range.

For (8), the meet in the single row with \(T\) retains trace at least \(\theta=1/2-\alpha\) since the complementary projection has rank at most \(\alpha\).
Its scalar projection \(q\) satisfies \(\mathrm t(qz_\pm z_\pm^*)\le(\delta/\nu)^2\) by restriction to the chosen column.
The trace weight above \(2\delta^2/(\theta\nu^2)\) for \(z_\pm z_\pm^*\) is at most \(\theta/2\), with no commutation required.
Linearizing \(z_\pm^*\) with clearing factor \(d'\) therefore puts mass at least \(\theta/2\) in the positive spectrum of its integral Gram matrix through \(2(d')^2\delta^2/(\theta\nu^2)\).
The graph retains the input coordinate and elimination gives zero kernel.
The finite formulas bound \(d'\), order and coefficient cost, hence the positive logarithmic integral.
The forced negative logarithmic cost diverges as \(\delta\) decreases, contradicting even the specified uniform finite lower bound.
At \(\alpha=1/2\) the cyclic example has \(CM=0\) and \(U=0\).
Its amalgam is cyclic, with integral ranks by C1436 for the trivial normal subgroup and the determinant sign by C2535 since sufficiently large finite cyclic quotients separate each finite test.

For locally indicable \(K\), C2591 supplies the ranks on \(J\).
C1596 applied to \(Q^*\) with trivial normal subgroup and bound one computes \(U\) over \(H\), since \(Q^*Q\) and its support have the same null compressions by subgroup projections.
The finitely many word choices in \(H\) give a fixed finite list of regular column pairs.
As \(H\) is locally indicable and contains \(\Delta\), C2592 (1) gives \(ex=x\) whenever \(Dx=-y\).
For a scalar outside the division ring any nonzero rational coordinate would recover the scalar by right division.
In the approximate test C2592 (2) gives a common lower norm \(\gamma\) if \(ex\ne x\).
The normalized stack has norm at most one by \(t/(1+t^2)\le1\).
Thus \(\alpha<\gamma^2/(4(\|D\|+1)^2)\) and \(\delta<\nu\gamma/2\) force \(\|Z'\|_2^2<\gamma^2\) by (8) and the complementary trace bound.
Here \(D,\Delta\) are fixed and no upper bound on the varying operators enters.

### Original input and scope

Taking adjoints gives (2), hence \((I-e)J_0UFP=P\).
The bounded coordinate contraction gives the lower norm bound on the domain of the closed product, whose right support is contained in \(P\).
This proves \(|UFP|\ge P\), so the affiliated projection comparison of C2591 gives (4) directly with its single factor two, including a singular Gram matrix.
For bounded \(F\), Fourier restriction gives \(Z^2=F^*WF\).
On \(I-e\), \(UF\) is bounded below by one and maps into \(U\), where \(W^{1/2}\) is injective.
This proves the kernel assertion.
On the positive spectral space of \(Z_0\) through \(s\) one has \(\|W^{1/2}UF\xi\|=\|Z_0\xi\|\le s\|\xi\|\le s\|UF\xi\|\).
Its image under \(UF\) has unchanged dimension and intersects the spectral space \(W>s^2\) trivially.
It lies in \(U\), so only positive spectrum is counted.
For \(Z\) the initial intersection with \(I-e\) costs at most \(\mathrm t(e)\).
Substituting \(v=2t\) in the clipped integral gives the factor \(1/2\).

C2591 bounds \(J_\infty(W)\) uniformly under the stated alternatives.
Its direct estimate gives \(\mathrm t(P_t)\le 2J_\infty(W)/(2t-\log 2)\) for \(2t>\log 2\) by monotonicity.
For the integral the fixed realization includes the subgroup expectation, so the same \(W\) applies throughout.
Integrating \(2b_W(2e^{-2t})\) then costs at most \(b\log 2+J_\infty(W)\) for measurable traces, independently of the lifts.

In the two-block example the upper rows of \(P_*\) vanish by (2) and the remaining rows vanish by (7), giving injectivity of the Gram matrix.
In the three-block example C2571 (9) gives the required bounded rational lift before averaging because \(g^{r-1}|g|=|g|^r\).
The opposite last coordinates cancel in every copy, while \(e=0\) by the cyclic case of C2592.
Over \(L\) itself the column \((1,-R,0)^{\mathsf T}\) even gives exact cancellation with first coordinate one.
The estimates concern inputs over \(G\) and do not resolve the unrestricted integral determinant questions of A0006 v2.

The cited project inputs cover the substantive uses checked here.
No missing direct source was identified.
The review takes those inputs at their stated scopes and does not certify their full upstream proofs, the background discovery search or Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2593 statement](../../claims/Yin_C_A2593_v1.md#statement) | Both settings, quantifiers, uniformity, projections, counts and integrals. |
| [Finding](#finding) | [C2593 argument](../../claims/Yin_C_A2593_v1.md#argument) | Whole argument including (7)–(8), sharpness, both examples and all direct uses. |
| [Finding](#finding) | [C2591 statement](../../claims/Yin_C_A2591_v1.md#statement) | Support, affiliated input comparisons, integral Gram matrix and uniform logarithmic bounds. |
| [Finding](#finding) | [C2591 argument](../../claims/Yin_C_A2591_v1.md#argument) | Finite choices, rational scalar ranks, graph comparison and cutoff applicability. |
| [Finding](#finding) | [C2592 rational columns](../../claims/Yin_C_A2592_v1.md#the-subspace-where-the-values-are-rational) | Overgroup identity, finite-list separation and cyclic example. |
| [Finding](#finding) | [C1596 statement](../../claims/Yin_C_A1596_v1.md#statement) | Finite rule for the support of the expectation with bound one. |
| [Finding](#finding) | [C1436 statement](../../claims/Yin_C_A1436_v1.md#statement) | Integer ranks for locally indicable groups. |
| [Finding](#finding) | [C2535 conclusions](../../claims/Yin_C_A2535_v1.md#conclusions) | Determinant sign for the cyclic example. |
| [Finding](#finding) | [C2571 mean](../../claims/Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary) | Formula (9) on two independent circles. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero and comparison with the original questions only. |
