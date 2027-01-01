---
author: Yin
---

# Independent review of the inverse estimate for singular mass on one orbit

## Finding

At 2027-01-01T23:27 UTC an isolated agent for Yin reviewed the complete statement and argument of [C2981 v1](../../claims/Yin_C_A2981_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary dependency passages without prior findings or development discussion.
The estimate, its spectral consequences and the every-size necessary condition hold in the cited setting, with the size of the two product factors specified below.
They give a restriction on one proposed mechanism for divergence and leave the general and torsion-free lower-bound questions open.

### Induction and trace estimates

The [subgroup argument of C2980](../../claims/Yin_C_A2980_v1.md#subgroups-and-the-order-for-the-induction) uses only its first test.
Finite-index replacement preserves both directions of almost inclusion by transitivity.
A strict chain repeating a list member up to conjugacy would compare it strictly with a conjugate, contradicting that test.
The empty subset supplies the finite-index top class, so the rank is zero exactly there.
Appending a strict step increases the rank, and commensurable groups permit the same chains by replacing the endpoint.
This proves the asserted bound by \(r\), including \(S=\varnothing\).
Orthogonality of distinct group elements gives \(n\delta^2 s\le1\) for each qualifying average, and the extra value 1 keeps \(N(s)\) defined even for an empty collection.

In [C2980 (9)–(10)](../../claims/Yin_C_A2980_v1.md#averaging-over-a-subgroup) only the retained ratios and the coefficient tuple need finite orbits under the averaging subgroup.
Joint convex averaging preserves the quadratic inequality by Cauchy–Schwarz.
At finite index the restriction to \(K\) leaves precisely the diagonal sum, and iterating the inverse-letter estimate to a word with mean at least \(\beta\) gives the uniform initial bound.
For \(j>0\), \(B_i(s/2)\le B_j(s)\) for \(i<j\) by monotonicity of \(N\).
Thus \(L\) applies simultaneously to every earlier coset and every projection of trace at least \(s/2\).
The average below \(pe^{-L}/8\) puts more than half the representatives below \(pe^{-L}/4\).

On each [preliminary piece](../../claims/Yin_C_A2980_v1.md#covering-the-representatives) the coefficients and intrablock ratios are fixed, hence so are \(D_C,Y,Q'\) and \(R\).
If \(Q-Q'\) had trace at least \(p/2\), its normalized mean against \(Y\) would be strictly below \(e^{-L}\) by the spectral cut in the corner, contradicting the earlier rank bound.
Consequently \(p'\ge p/2\), and \(RYR=Q'\) gives the claimed sum of squares.
Traciality and positivity allow \(R^2\le e^L Q\) against the retained operator even without commutation.
The diagonal trace \(p'\) must lose at least \(p'/2\) through at most \(m^2\) ordered cross terms.
For any finite collection of distinct images of one such pair, phase alignment and Cauchy–Schwarz give
\[
 \frac{p'}{4m^4}\le\|ZV_{C'}\|_2^2
 \le\delta^2 p'+\frac wk\,\tau_G\mathbf1_{(\delta,\infty)}(|Z|).
\]
The last term uses \(V_{C'}V_{C'}^*\le I_w\) with divisor \(k\).
This implies the stated threshold \(ks/(32m^4w)\) independently of \(L\), hence the image count is at most \(B_j(s)\).

### Cover and consequences

The chosen image has infinite \(W_1\)-orbit and finite \(H\)-orbit.
Intersecting \(W_1\) with its stabilizer therefore strictly raises the rank while preserving \(H\preceq W_2\).
All representatives giving this image in the piece lie in one \(W_2\)-coset.
The preliminary splittings preserve rank and have uniformly bounded multiplicity from the finite list.
Thus at most \(j\) selections give \(O(B_j(s)^j)\) terminal cosets.
Each contributes total fraction \([W:W\cap H]/[H:W\cap H]\), uniformly bounded by C2980 (8).
This uses the equal-index part of the stabilizer test.
For \(q\) exceptional vertices the [energy argument](../../claims/Yin_C_A2980_v1.md#counting-cosets-and-estimating-the-maximum) gives \(t^2/4\le12t(d+M)q^2\) at any attained or exceeded level \(t>2M\), since a simple exit path has length at most \(q\) in the infinite coset graph.
This also rules out infinite values and adds \(2j\) to the exponent \((j-1)j\).
The final stabilizer fixes the translated product through all its ratios and coefficients.
Taking \(s=p\) and increasing the rank bound to \(r\) gives (1) with the stated \(\kappa\).
Testing the kernel projection proves injectivity for every rank.
For \(r=0\), the uniform bound excludes any nonzero spectral projection at sufficiently small positive cutoffs.
For \(r>0\), (2) bounds \(N(\kappa p)\) by a constant times \(p^{-1/A}\), giving the asserted tail and finite moments of each positive order below \(A/D\) by integration.
The second moment supplies \(A=1\).

### Product factors and exact sizes

The [normalization in C2980](../../claims/Yin_C_A2980_v1.md#applying-the-estimate-to-7) uses the [dense-range factorization](../../claims/Yin_C_A2977_v1.md#factoring-out-an-invariant-form) with all positions.
The inverse words average the finite tuple orbit, \(E_KX\) is injective by compression, and the invariant square dominates \(X,aX,bX\).
Cancellation gives (3)–(4) of C2980 with \(\beta=1/(m|I|)\).
Injectivity of the normalized \(P\) follows from the estimate just checked.
No concentration assumption or spectral conclusion of C2980 is needed.

The product identity uses \(U,V\in M_k(\mathcal N(G))\), as in [C2979](../../claims/Yin_C_A2979_v1.md#testing-the-actual-action) and [C2948](../../claims/Yin_C_A2948_v1.md#products).
Only the Gram presentation permits arbitrary width.
For square factors, equality of left and right support traces gives injectivity of \(U',V'^*\), whose singular laws coincide with that of \(P^{1/2}\).
Applying [C1327 (4)–(5)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) to \(U'V'^*=e^{-d}P^{1/2}P^{1/2}\) at \(t/2\) gives [C2978 (5)](../../claims/Yin_C_A2978_v1.md#a-dirichlet-estimate-on-the-acting-group) with normalized trace even for finite \(\Gamma\).
The strict tail in C1327 is bounded above by the closed cut here.
The size convention matters because C2980 (7) leaves it implicit.
For arbitrary rectangular product factors the conclusion would fail already on the trivial groups with \(k=1,w=2,m=1\), \(A=U=(1,0)\), \(V=(e^{-d},\sqrt{1-e^{-2d}})\) and \(d>0\), where \(X=1\) and \(r=0\).

The lower bound \(p(t)\ge d/(2t)\) excludes both a gap and \(A>D\) at threshold \(\delta\).
Monotonicity of \(N\) and \(t=Cn^D\) force an actual witness of size at least \(n>1\).
Uniform sampling without replacement preserves the mean with the original phases.
Convexity of the squared norm after right multiplication by \(E\) and \(|Z|^2\le(\delta/2)^2 I+\mathbf1_{(\delta/2,\infty)}(|Z|)\) give (3) with \(c_0=3\delta^2\kappa d/(8C)\).
This works separately for each large integer, allowing the orbit to vary.

The cited project passages supply the inputs used here.
I found no missing source for a new non-elementary step.
This review checks applicability of the upstream results and the reused arguments at the stated interfaces, without a separate audit of the general product inequalities or a completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2981 v1 statement](../../claims/Yin_C_A2981_v1.md#statement) | All hypotheses and conclusions, including the square product factors and the every-size quantifier. |
| [Finding](#finding) | [C2981 v1 argument](../../claims/Yin_C_A2981_v1.md#argument) | Complete proof, trace normalization, induction, covering and sampling. |
| [Finding](#finding) | [C2980 v1 statement](../../claims/Yin_C_A2980_v1.md#statement) | Setup and tests (1), (3), (4) and identity (7). |
| [Finding](#finding) | [C2980 v1 argument](../../claims/Yin_C_A2980_v1.md#argument) | Order, averaging, initial bound, block decomposition, fractional counting, energy and invariant normalization independent of (2). |
| [Finding](#finding) | [C2978 v1 lower limit](../../claims/Yin_C_A2978_v1.md#a-dirichlet-estimate-on-the-acting-group) | Product-law application in (5) with normalized trace. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
