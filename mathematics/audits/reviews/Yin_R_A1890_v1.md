---
author: Yin
---

# Direction of the cyclic generator in the six-entry factorization test

## Finding

At 2026-12-26T08:28 UTC I independently examined the full [C1925 v1 proposal](../../claims/Yin_C_A1925_v1.md#decision-initial) of 2026-12-26T08:26 UTC, including its applications and nine direct inputs.
I was an isolated reviewing agent for Yin with no role in developing the proof.
I formed my mathematical findings from the fixed statement, argument, relevant Task contracts and mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I received no development discussion, defense or earlier verdict on this proposal.

**The displayed identity \(Z=Tg\) in the argument is false for the specified label \(g\).**
The character action there has the same reversal.
I cannot endorse the argument as printed.
The reversal leaves the stated width, nullity, projection and logarithm conclusions and the applications intact, as the following checks show.

### The last edge

Write \(B\) for the normalized matrix and \(c_j\) for the right multiplier at column \(j\), with \(c_1=e\).
In a row solving for coordinate \(j\) in terms of \(i\), the multiplier is \(-B_{\ell j}^{-1}B_{\ell i}\).
It equals \(c_j^{-1}(-C_{\ell j}^{-1}C_{\ell i})c_i\).
The row factors disappear, and the column factors cancel around the cycle.
Thus the composite in the order \(1\to2\to3\to1\) really is \(\beta^2(X)\beta(X)X/8=Z\).
The first two multipliers \(M_1,M_2\) lie in \(D_K^\times\) by injectivity and the subgroup inclusion.
But the last row is \(ag\,v_1+B_{33}v_3=0\) with \(a=B_{31}g^{-1}\in D_K^\times\).
Consequently
\[
 Z=-(ag)^{-1}B_{33}M_2M_1=g^{-1}D,\qquad
 D=-a^{-1}B_{33}M_2M_1\in D_K^\times .
\]
The entire product belongs to \(D_J^\times g^{-1}\) because \(g^{-1}Kg\le J\).

For example, take \(\Gamma=\langle t\rangle\cong\mathbb Z\), \(\alpha(t)=t^{-1}\), \(\beta=\mathrm{id}\) and \(u=t\).
The three row multipliers are \(t^{-1},t^{-3},t^{-5}\) and the column multipliers are \(e,t^2,t^4\).
The transformed label is \(g=t^{-6}\), with \(K=J=\{e\}\) and \(Z=t^6/8\).
No scalar multiple of \(t^{-6}\) equals \(t^6/8\).
Even at finite order in the quotient one can take the permitted enlargement \(K=\langle t^{18}\rangle\), giving \(q=3\) and \(Zg^{-1}=t^{12}/8\notin U_J\) by its action on the identity vector.

### Nullity, width and the projection

Twisting the group basis by \(\chi\) acts on \(Z\) by \(\chi(g)^{-1}\).
Thus it carries \(\ker(I-Z)\) to the eigenspace of eigenvalue \(\chi(g)\) and preserves the trace.
The set of possible values is unchanged by inversion.
Interpolation in \(Z\) separates any finite list of distinct character values on right affiliated columns.
The sum map is injective there, so polar decomposition bounds the sum of their dimensions by one.
The first-coordinate maps of C1922 are mutually inverse on the kernel modules, and the subgroup trace is unchanged on passing to \(\Gamma\).
Hence each summand has dimension \(\nu\), forcing \(\nu=0\) for an infinite quotient.
At finite \(q\), normality and \(g^{-q}\in J\) give \(Z^q\in D_J\).
The polynomial \(x^q-1\) has simple roots, so the interpolation projections span exactly the kernel of \(I-Z^q\), also for \(q=1\).
Right cosets preserve its dimension, giving (2).
The summed matrix trace gives \(\operatorname{rk}(C^{\oplus s})=(3-\nu)s\).
Subadditivity and \(\operatorname{rk}(UV)\le r\) give (1), and an exact product with \(r<3s\) forces \(0<3-r/s\le\nu\le1/q\).

For the kernel projection \(P\) of \(I-Z^q\), the proposed average \(S\) satisfies \((I-Z)S=(I-Z^q)P/q=0\) and fixes every vector in \(\ker(I-Z)\).
No commutation of \(P\) with \(Z\) is needed.
The stacked map \(E\) therefore fixes its image, precisely \(\ker C\).
The left support of \(E\) and the right support of \(I-E\) are complementary, giving the asserted formula \(A(A+B)^{-1}\) with the notation of the projection calculation.
When \(P\in D_J\), subgroup inclusion and adjoints put all matrix entries before inversion in \(D_\Gamma\).
The Gram matrices of the initial columns of a square affiliated unit have zero kernel, so successive scalar Schur pivots are affiliated units.
This verifies the use of C132 without assuming that \(D_\Gamma\) is a division ring.

### The tails and locally indicable groups

Polar inversion and \(\alpha(X)=X^{-1}\) give symmetric logarithmic tails before any integrability assumption.
Each clipped factor has inverse norm at most \(e^T\), logarithmic determinant zero and rank cost at most \(2f(T)\).
The \(3q\) replacements thus cost at most \(6qf(T)\), and bounded multiplicativity gives \(\tau\log|W|=0\).
Intersecting the kernel of \(W-8^q Z^q\) with \(\ker(I-Z^q)\) gives a space of dimension at least \(q\nu-6qf(T)\) on which \(W=8^q I\).
It has zero intersection with the spectral space of \(|W|\) strictly below \(8^q\).
If the latter has trace \(p\), then
\[
 0\ge -3qTp+3qb(1-p),\qquad
 \frac{b}{T+b}\le p\le1-q\nu+6qf(T).
\]
The strict cutoff permits an atom at \(8^q\).
When \(q\nu=1\), integration of the resulting lower bound for \(f\) diverges.
Truncating \(\alpha(u)^{-1}\) on the right at \(e^T/\|u\|\) gives a product of norm at most \(e^T\) and discarded rank at most \(\tau\mathbf1_{(0,\|u\|e^{-T})}(|u|)\).
Integrating this last tail amounts to integrating \(\log(\|u\|/t)\) against the positive singular law, so finite logarithm excludes equality.
In a division ring \(I-Z^q\) is either zero or invertible, exhausting the alternatives in (2).

For locally indicable \(J\), C513 over \(\mathbb C\) gives both the division property and determinant class.
The first transformed entry is a nonzero translate of \(u\) in the smaller group.
It supplies both injectivity and finite logarithm.
For finite \(q\) only determinant class needs to pass to the finite extension \(L\).
For infinite \(q\), a finitely generated subgroup with nonzero image in the quotient surjects onto an infinite cyclic group, and the remaining subgroups lie in \(J\).
The unitary transformations preserve the singular law of \(C\).
Under (4) the originally generated \(K\) lies in \(N\) by normality, as do all its conjugates by powers of \(g\).
One uses this \(K\) or an enlargement inside \(N\) for that application.

### The incidence examples and source limits

The based section of C754 conjugates the omitted boundaries, which have trivial polynomial label even before imposing them.
In both punctured systems the labeling kernel is free and the quotient is separated by finite reductions.
The retained terms on a line are \(g_x\), and the omitted terms are \(h_{y,u}g_x\) with precisely the indicated multiplication order.
The sum of interpolation weights vanishes over the construction field by the line degree bound.
No vanishing for arbitrary characteristic-zero lifts follows from that identity.
When the assembled marked terms give the specified target, (1) bounds the rank of the full difference, including any additional errors.
Splitting off \(a\) rows and the remaining parts of \(c\) columns bounds that rank above by \(a+c\), ruling out the strict deficit required for the omissions in C1922 (6).

In C756 and C1091, the full center of the torsion-free group is characteristic and torsion-free abelian, so the coset test applies even if an automorphism moves the selected central generator.
For the punctured groups the finite residual is characteristic and contained in the free kernel.
Taking one finite quotient detecting all individually detectable indices is legitimate because their list is finite.
For order \(o_i\) in a quotient of size \(d\), the regular permutation has \(d/o_i\) cycles and exactly that nullity for the difference from the identity in every characteristic.
Each detected block costs at least \(d/2\) of the available \(md\) rank.
This proves the \(2m\) bound with repetitions and the claimed special case.

I checked the selected decisions and relevant independent coverage in [R1887](Yin_R_A1887_v1.md#finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R166](Yin_R_A0166_v1.md#maximal-rank-fibers), [R456](Yin_R_A0456_v1.md#finding), [R706](Yin_R_A0706_v1.md#finding), [R707](Yin_R_A0707_v1.md#finding), [R708](Yin_R_A0708_v1.md#finding) and [R1048](Yin_R_A1048_v1.md#finding).
I reuse these inputs only at the scopes below.
In the hyperbolic application, finite support meets the common exponential bound of [BMM26 v1, Theorem B](../literature/BMM26/Yin_U001.md#theorem-b-and-its-scope).
With the explicit assembly surjectivity and integral index pairing of §8.1, the projection trace is integral, hence so is the nullity for the three columns.
Positive nullity would then equal one and force divergence by C1922 (5), contrary to C513 on the translate of the free kernel.
I used the existing source inspection and left these external assumptions conditional.
I found no other missing source input at the reviewed scope.
This review covers neither a later repair nor completion of any of the three Tasks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1925 v1 proposal](../../claims/Yin_C_A1925_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T08:26 UTC with the label on the transformed last edge. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1925_v1.md#statement) | All hypotheses and assertions, including enlargements, (1)–(4) and the applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1925_v1.md#argument) | Whole argument including the false orientation identity, the character action and the consequences of the reversal. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Ordered substitutions, clipping, bounded multiplicativity, tail comparison and modular lifting with omissions. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Right cosets, affiliated units and inclusion of the actual division closures. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Scalar Gram elimination for a square affiliated unit over the division closure. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division and determinant class for locally indicable groups and determinant class at finite index. |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#decision-reviewed-free-kernel) | Polynomial labels, free kernel, based omitted words, finite reductions, line identities and rectangular width. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Projected lines, punctured torsion-free hyperbolic examples and diagonal modular factorization. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Identification of the omitted words and infinite central generator in the torsion-free extension. |
| [Finding](#finding) | [C1091](../../claims/Yin_C_A1091_v1.md#decision-reviewed-line-precision) | Common infinite central generator for all moduli in the torsion-free group. |
| [Finding](#finding) | [BMM26 §8.1](../literature/BMM26/Yin_U001.md#bmm26-section-8) | Conditional integral nullity on the C755 group for the finite-support matrix under assembly and index assumptions. |
