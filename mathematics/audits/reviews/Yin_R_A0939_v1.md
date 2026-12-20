---
author: Yin
---

# Extreme projections and restricted images for a tracial graph

## Finding

At 2026-12-20T16:11 UTC I independently reviewed for Yin the whole [C981 v1 proposal](../../claims/Yin_C_A0981_v1.md#decision-initial) registered at 2026-12-20T16:08 UTC.
I worked in an isolated agent context and took no part in development or repair.
I received the fixed statement and argument, their mathematical inputs, the applicable rules and human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I read the claim and the relevant input arguments and consulted the findings on those inputs at the uses below.
I received no previous verdict on C981, development discussion or author defense.

**The argument proves (3)–(5) at the stated generality.**
This is a rank formula for the indicated incidence systems in the reduced graph law.
It makes no integrality assertion and this finding gives no completion judgment for A0009.

### The upper bound and the two cutoffs

For \(L=\operatorname{lp}Z\), the trace of \((I-d)L\) is the squared trace Hilbert space norm of \((I-d)L\).
By the trace pairing it is also the squared norm of \((I-d)E_D(L)^{1/2}\).
Thus the least projection property holds at each matrix size, and conjugation transporting the algebra transports the least projection.
Applied in each coordinate this gives \(P\le(p^-)^\beta\) and \(Q\le q\).

On affiliated columns the identities \(XX^\dagger=\operatorname{lp}X\) and \(X^\dagger X=I-\pi_{\ker X}\) identify the exact image and kernel modules.
The initial support of \(Tp^\beta\) is \(p^\beta-(P\wedge p^\beta)\), with the same summed trace as its final support.
The latter is bounded by \(R(p)\) because \(U_e\beta_e(p_e)=\alpha_e(p_e)U_e\).
Consequently
\[
 f(p)\le {\rm t}(P\wedge p^\beta)\le {\rm t}(P).
\]
Faithfulness gives precisely (6) at equality.
Then \(p^-\le p\), and \(R_v(p)J_v^*Q=0\) gives \(q_v\le I-R_v(p)\) by the vertex least projection property.

### Varying an edge

In the auxiliary amalgam the two traces agree on \(D\).
The symmetry \(s\) commutes with \(D\) and has zero expectation onto it.
For \(E_D(z)=0\), testing \(szs\) against an element of \(\mathcal N\) and splitting the test element over \(D\) leaves alternating centered words in both terms.
For \(z\in D\) one has \(szs=z\), proving (7) also entrywise.
Normal trace-preserving inclusion carries spectral projections and hence the original supports and dimensions to the larger algebra.

In the linear order along a path, \(s\) occurs just before a selected forward crossing or just after a selected reverse crossing.
Each intervening segment therefore starts and ends at \(v\).
A segment containing at least one original crossing inherits centering at every internal reversal.
The reduced path rule gives zero expectation onto \(M_v\) and then onto \(D\).
An empty segment requires a reverse crossing immediately followed by a forward one, with coefficient centered over \(\alpha_e(D_e)\).
This counts crossings even for \(u_e=I\) and distinguishes the two signs even on a loop.
Splitting the outside blocks over \(D\) leaves a nonempty alternating centered word whenever at least one \(s\) was inserted.
The term without insertions uses the original reduced path rule.
At a reversal the edge part shortens the word by two since \(\exp(its)\) centralizes \(D\), while the centered part settles that reversal.
This terminates in reduced paths or vertex terms.
The conclusion concerns closed paths and requires no preservation of the tree identity under variation.

For fixed \(p,d\), the same-incidence Gram terms use only vertex coefficients, and the other terms contain exactly one crossing in the appropriate direction.
This holds for two incidences in a single output block as well.
Matrix multiplication joins the paths at matching vertices and the diagonal closes them.
The coefficient norm sum bounds \(dT(t)p^\beta\) in the bounded case, so its square bounds the Gram operator.
Its moments determine the measure on that compact interval, including the mass at zero.
After incorporating \(d\), the weight for the concatenation \(Y\) has affiliated inverse \(I+YY^*\) and gives norm at most \(1/2\) on \(Y\) by the bound on \(x/(1+x^2)\).
It acts on every incidence in the same output block, preserving each kernel and proving (8) without taking moments of an unbounded operator.

### Both restricted images

In [C976](../../claims/Yin_C_A0976_v1.md#a-first-variation) the rescaling by \(I-F+t^{-1}F\) on the right, with \(F\) the full kernel projection at zero, is invertible for \(t\ne0\).
For a path \(X(t)\) with derivative \(D_0\) in measure it gives limit \(X(0)+D_0F\).
The complementary input summands supply the two images independently, so projection off the first gives the rank increment \(\operatorname{rk}(\pi_{\ker X(0)^*}D_0F)\).
The [C973 cut](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) on \([\delta,M]\) loses at most the discarded trace when intersected with a cut of error at most \(\delta/2\).
Exhausting the initial support gives lower semicontinuity and forces this increment to vanish at constant rank.
Norm differentiation of the exponential and continuity of multiplication and adjoint in measure give the required derivatives for both paths.

For (10) the two support inverses give \(lSk=0\).
Its product with its adjoint is bounded, so (7) gives \(lE_D(k)l=0\).
The square root of \(E_D(k)\) thus vanishes on \(l\), whence \(L[Z]_D=0\).

For \(X(t)=T(t)(p^-)^\beta\), the full kernel at zero contains \(P\) and the adjoint kernel is \(Q'\).
The fixed right cutoff disappears on \(P\).
In (9) the least projection for \(Z=U_eJ_e^*P\) is \(\alpha_e(p^-_e)\), so (10) kills the first incidence after applying \(Q'\).
Subtracting it from the annihilated column kills the second, even for equal endpoints.
Thus \(R(p^-)\le I-Q'\), giving equality by the original image inclusion and proving attainment and leastness.

Testing \(A_e^*J_v^*Q\) against \(I-c\) for an edge projection \(c\) tests containment in a vertex kernel, which is equivalent to containment of \(q_v\) there.
The terminal test gives the same conclusion for \(B_e^*q_w\).
Equation (11) carries one least projection to the other, giving a common \(h_e\) and \(\operatorname{lp}(T^*q)\le h^\beta\).
For \(X(t)=T(t)^*q\), (8) applies to the adjoint with \(d=q\) and identity input cutoff.
The full kernel contains \(Q\), and the opposite kernel is \(P'\).
The derivative of the reverse crossing has factor \(-iU_e^*S\), so (10) gives \(P'J_eU_e^*\alpha_e(h_e)=0\).
Right multiplication by \(U_e\) gives \(P'J_e\beta_e(h_e)=0\), proving the reverse image inclusion.

Inside \(q\) the kernel is exactly \(Q\), hence \({\rm t}(q)-{\rm t}(h^\beta)={\rm t}(Q)\).
The endpoint annihilations give \(R(p^+)\le I-q\).
The resulting lower bound \(b-a+{\rm t}(Q)={\rm t}(P)\) forces equality of the projections by faithfulness.
For any optimum, \(R(p)\le I-q\) makes the complementary edge projections contain \(h_e\), proving greatestness.
Zero blocks contribute zero dimensions throughout, and with no edges \(q=I\) and the unique family is empty.

### Source coverage

I found no unresolved source use.
I checked the relevant arguments with [R793](Yin_R_A0793_v1.md#finding) for the tracial construction, [R791](Yin_R_A0791_v1.md#finding) for affiliated columns, [R934](Yin_R_A0934_v1.md#finding) and [R931](Yin_R_A0931_v1.md#finding) for the variation and the measure cutoff, and [R339](Yin_R_A0339_v1.md#strict-free-rank) for the weight.
I used R793's checks of Fima and Freslon, Section 6, and [Ueda, Proposition 2.1](../literature/Ued08/Yin_U001.md#ued08-u001) for the construction and incidence conventions.
I accepted [JZ19, Proposition 3.2](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for the support inverse convention and [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for the finite tracial measure topology, including finite amplifications.
I used the recorded source inspections without a new audit of the original external proofs.
The two rows in C7 v13 with the [existing review](Yin_R_A0020_v13.md#whole-finding) give the one-edge comparison for group amalgams.
The present proof uses no rank conclusion from that comparison.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0981_v1.md#statement) | Entire incidence system, arbitrary affiliated coefficients, (3)–(5), loops, parallel edges and zero sizes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0981_v1.md#argument) | Whole proof including (6)–(11), both fixed restrictions, kernel and image equalities and both order extrema. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Trace pairing, amalgamation and the expectation of reduced closed paths at the initial vertex. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses between supports, column images and dimensions on projection summands. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#a-first-variation) | The measure derivative at constant rank for rectangular affiliated matrices. |
| [Finding](#finding) | [C976 weighting](../../claims/Yin_C_A0976_v1.md#argument) | The common left weight after the vertex cutoff. |
| [Finding](#finding) | [C397](../../claims/Yin_C_A0397_v1.md#graph-of-the-free-translations) | Support calculation for that weight only. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Rank lower semicontinuity in measure. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of the affiliated operations with finite trace. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#statement) | Earlier bounded two-row formula for comparison only. |
