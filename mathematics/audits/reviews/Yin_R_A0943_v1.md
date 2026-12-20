---
author: Yin
---

# Sharp Doob inequalities for the spectral supremum on a chain

## Finding

At 2026-12-20T16:35 UTC an independent agent for Yin reviewed the complete [initial C985 submission](../../claims/Yin_C_A0985_v1.md#decision-initial) of 2026-12-20T16:32 UTC.
The reviewer had no part in proof development and received the fixed statement and argument, their specified inputs, the applicable rules and the [Task scope](../../tasks/Yin_T_A0009_v1.md#contract) in isolation.
The reviewer formed findings before comparing the applicable parts of [R942 on C984](Yin_R_A0942_v1.md#finding).
No proposer discussion or earlier review of C985 entered this review.

**The argument establishes the full statement of C985.**
The conclusions concern the conditioning defined by intersection dimensions.
In the [three-dimensional example](../../claims/Yin_C_A0984_v1.md#a-repeated-conditioning), direct conditioning gives the constant \(1/3\), whereas averaging the diagonal entries of the line projection on the two initial blocks gives \(1/2\) and \(1/4\).
The argument needs the maximizing cuts, so it supplies no corresponding assertion for ordinary noncommutative conditional expectations.
Completion of A0009 is outside this review.

### From finite joins to the spectral supremum

The single homomorphism preserving all matrix ranks makes \(m_Y\) identical on common trials.
In the [image lattice of C932](../../claims/Yin_C_A0932_v1.md#the-image-lattice), the [relative inverses of C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) allow transport of ranges of rows of generators by the inner inverse identity.
Their support convention agrees with the [JZ19 inspection](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
Transport of these ranges preserves joins, and the dimension formula then gives equality of the transported meet with the ambient meet.
No preservation of adjoints is needed.
[Rank closure](../../claims/Yin_C_A0417_v1.md#operations-and-limits) includes ambient increasing joins since the rank difference is the trace increment.

In [C984](../../claims/Yin_C_A0984_v1.md#construction-and-comparison-on-a-trial-subspace), the bound (6) makes the integrated supermodular objective continuous on monotone nets by first controlling the integrable tail of \(Y\).
The [maximization argument](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) applies also below a trial projection.
Its restricted maximizers lie below the global largest ones by testing the meet and join.
This gives C984 (3) after integration, with equality at the closed cuts by C984 (2).

At each step in a finite subchain containing \(B_0\), the accumulated join \(U\) is admissible in the next algebra.
The maximizing value at \(V\) dominates the values at both \(U\wedge V\) and \(U\vee V\).
Supermodularity therefore bounds each of the latter values below by \(F_t(U)\).
The directed net of finite joins now gives \(F_t(J_t)\ge F_t(W_t^{B_0})\ge0\) in \(B_1\).
The trial bound at \(J_t\), equality at \(W_t^{B_0}\) in its own algebra and \({\rm t}(D_1)=\mu\) yield (1) at every positive level.

The bound \(\dim J_t\le\mu/t\) excludes a subspace at infinity.
Interchanging the two joins over \(s>t\) and \(B\) gives the least possible open cut at each level.
These cuts are decreasing and right continuous since taking their right limits repeats the same join.
The closed and open cuts sandwich \(J_t\), so any discrepancy requires a jump of the bounded dimension function.
This gives a single countable exceptional set even for an uncountable chain.
If \(\mu=0\), all positive cuts vanish.

### Truncation and the two integrations

The commuting left and right spectral actions at the identity give a positive measure of mass \(n\) with the stated trace marginals.
Truncating \(D_1\) converges in trace norm, which permits pairing with either bounded function of \(X\) used here.
All terms integrate separately on the truncated intervals, since \(p t^{p-2}\) is integrable at zero for \(p>1\).
The two power integrals of an indicator up to a value \(z\) give \(z_R^p\) and \(p z_R^{p-1}/(p-1)\) with and without the extra factor \(t\), respectively.
The initial cross term dominates \({\rm t}((D_0)_R^p)\), leaving coefficient \(p-(p-1)=1\) on this moment.
Hölder on the joint measure gives the uniform bound on \(\|X_R\|_p\), including the zero case.
Separate monotone convergence gives (2).

The larger trial set yields [C984 (4)](../../claims/Yin_C_A0984_v1.md#refinement), so the positive entropy integral at \(D_0\) is finite and the negative integrand is bounded by \(1/e\) in absolute value.
Logarithmic integration cancels \(n\delta\) and \(\mu\log\delta\) on the respective sides.
The bound for \(y\log x-cx\) uses its maximum at \(y/c\) for \(y>0\) and remains valid at \(y=0\).
For \(0<\delta<1<R\), the absolute initial logarithmic integrand is bounded by \(|z\log z|\).
Also \(0\le {\rm t}(Z_{\delta,R})-{\rm t}(Z_R)\le n\delta\).
Thus \(c=1/e\) bounds the increasing upper truncations in trace and gives (4) without assuming integrability of \(X\).
The open cuts dominate those of \(D_1\), hence \(r\ge1\) when \(\mu>0\).
Taking limits for arbitrary \(c>0\) and minimizing \(cr-\log c\) at \(1/r\) gives (3).

### Attainment and sources

The scalar rings are closed in rank because a limit in measure has an almost everywhere convergent subsequence and the sigma fields are completed.
The [scalar formula](../../claims/Yin_C_A0984_v1.md#the-ordinary-expectation) gives \(u^{-a}\) on the unresolved interval and \(Y\) outside it.
Rational \(u\) decreasing to \(x\) recover the supremum \(x^{-a}\) almost everywhere.
In (2) both sides equal \(p(1-a)/(1-pa)\) at unit initial norm.
The final norm varies continuously from one to infinity, and rescaling gives every prescribed pair.
The ratio of maximal to final norm tends to \(p/(p-1)\) as \(a\uparrow1/p\).
Integrating \(Y(-\log x)\) gives \(1/(1-a)\), verifying the entropy equality.
As \(r\) runs from one to infinity, \(r-1-\log r\) increases from zero to infinity, with equality in (4) at \(r=e\).

I checked [ABP+13, Theorem 1.1](../../literature/pdf/ABP%2B13--arxiv-v4.pdf#page=1) and [Theorem 3.1](../../literature/pdf/ABP%2B13--arxiv-v4.pdf#page=7) in arXiv:1202.0447v4.
For scalar conditional expectations the initial term in Theorem 1.1 is \(\mu-H(D_0)\), and clearing the positive maximal norm denominator in Theorem 3.1 gives (2) in the nonzero case.
The source supplies the classical comparisons in its submartingale settings.
C985 proves the bounds and attainment directly, including (3).
I found no missing substantive source input and did not re-audit the external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0985_v1.md#statement) | All hypotheses and conclusions, including arbitrary chains with endpoints, the spectral supremum, (1)–(4) and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0985_v1.md#argument) | Entire proof, including both truncation arguments, entropy optimization and countable scalar examples. |
| [Finding](#finding) | [C984](../../claims/Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Image lattice, supermodularity, continuity, maximizing cuts, trace identities, trial comparison and equality, positive parts and scalar specialization. |
| [Finding](#finding) | [ABP+13](../literature/ABP%2B13/readme.md#unaudited-discovery-overview) | Theorems 1.1 and 3.1 for comparison with the classical power and logarithmic bounds. |
