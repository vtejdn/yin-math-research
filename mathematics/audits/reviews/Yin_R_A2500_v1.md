---
author: Yin
---

# Finite subgroup heights and minimizing projections for a wreath product with infinite cyclic lamps

## Finding

At 2026-12-30T08:22 UTC I independently checked the full statement and argument of the working version of [C2523 v1](../../claims/Yin_C_A2523_v1.md#statement) dated 30 December 2026.
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the claim and the necessary mathematical inputs without prior findings, development discussions or author responses.
I find the argument valid for every discrete \(B\) satisfying \(D(\mathbb Z\wr B)\), including groups with torsion.
The last assertion holds almost everywhere in the parameter for each indicated metric and countable locally finite subgroup.

### Simultaneous choice and scalar comparison

The subgroup inclusion of \(B\) in \(U=\mathbb Z^{(B)}\rtimes B\) preserves the trace and regular operations by decomposition over right cosets, giving \(D(B)\) and the restriction of any height.
The simultaneous twist choice used in [C2522](../../claims/Yin_C_A2522_v1.md#choosing-a-height-on-the-larger-group) is available under \(D(U)\) alone by [C2352](../../claims/Yin_C_A2352_v1.md#the-height-and-the-infimum) and [C730 (14)](../../claims/Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations).
Doubling is injective and commutes with every twist pulled back from \(B\).
Its pullbacks preserve the height axioms because they preserve integral maps and their singular distributions.
Compactness and the coordinate bounds in C676 give a cluster point of the averages fixed by doubling and by all these twists.
This choice precedes the choice of finite subgroup and matrix size.
These steps of C2522 work without its countability or torsion restrictions.

For \(A=\{1\}\) in C1286 (2), the first condition is automatic.
Conjugating a label with top component \(g\ne1\) by lamp powers at the identity changes its lamp vector by \(k(\delta_1-\delta_g)\) for every integer \(k\).
Thus the finite conjugacy subgroup lies in the torsion-free lamp group even for finite \(B\).
C1286 (3) gives the scalar minimum on \(U\) for the chosen height.
In (1) of C1286 the primitive exterior vector for the trivial subgroup is the wedge of a basis of the saturated lattice, whose norm is its Euclidean covolume.

### The two restrictions of the integral map

For \(g\in K\) the entry in row \(gx\) of \(\Delta(g)V\) uses \(g u_x^i=u_{gx}^i g\), and conjugation by \(S\) gives the coefficient \((gx)^{-1}g x\) there.
These identities verify (4) with the left action.
Only \(K\) acts on the \(m\) copies in this calculation.
The determinant on the lamp torus is a product of differences of independent circle coordinates.
Every factor has integrable log modulus of mean zero by the [circle calculation used in C704](../../claims/Yin_C_A0704_v1.md#a-change-of-basis-using-commuting-group-elements), and the empty product for \(m=1\) is one.
This gives dense range, injectivity and zero logarithm.

Write \(Q=P^{\oplus m}\) and \(G=V^*V\).
The entries of \(G\) are sums of lamp powers fixed by \(K\), so \(G\) commutes with \(Q\).
For a bounded truncation of \(\log G\), the trace on \(Q\) factors as \(d(P)\) times the trace on the copy indices, since the top and lamp subgroups intersect trivially.
Removing the truncation gives (5) with the factor two from the Gram operator.
For rational \(P\), (4) gives \(VQ=\Delta(P)V\) and \(V^*\Delta(P)=(VQ)^*\).
Density of the range of \(V\) gives \(\overline{\operatorname{ran}(VQ)}=\operatorname{im}\Delta(P)\).
The two restrictions have zero kernel on their respective domains, dense image in the opposite space and the same zero singular logarithm.
The ambient integral matrices \(V,V^*\) therefore give opposite inequalities in C676 (1).
Additivity and invariance under \(S\) give \(m h(P)=h_U(P_0\otimes I)\), proving the normalization in (1).

### Infimum and attainment

At a differentiability point of \(j_D^U\), the general rank limit in C1286 applies before its subgroup hypotheses.
Doubling and conjugation by the product of lamps on \(K\) preserve the objective, so both fix that limit by uniqueness.
The intersection of the iterated doubled groups removes every nonzero lamp vector.
A remaining top label \(g\) with \(gK\ne K\) has an infinite orbit under the conjugation, excluding its Fourier coefficient by square summability.
Thus the limit projection \(P\) is over \(M_K\).

In [C730 (4)](../../claims/Yin_C_A0730_v1.md#changing-the-inner-product), as extended in [C1286](../../claims/Yin_C_A1286_v1.md#locating-a-minimizing-projection), the source and target metrics are \(D^{\oplus m}\) and \(\Delta D\).
The transformed map is \(V\) by (4), and injectivity preserves the dimension term.
Conjugation by \(S\) identifies the target infimum with \(b_{D_0}(t)\).
The invertible change by \(D^{1/2}\) preserves the dimensions of intersections and sums, giving rank convergence of the projections onto the transformed trials.
The resulting compressed maps converge in rank with uniformly bounded norms, so their Gram moments converge and their singular distributions converge weakly.
Injectivity of \(V\) gives convergence of the zero masses, preserving weak convergence after subtraction of those atoms.
Truncating the logarithm from below bounds the upper limit by the logarithm on the transformed limit over \(M_K\), which is zero by (5).
This yields \(b_{D_0}(t)\le m j_D^U(t)\le m j_D^B(t)\), first on a dense set and then everywhere by continuity.

The largest ordinary minimizer from C2521 is invariant under right translations, which preserve the metric and lattice.
Its rational orthogonal projection is left convolution by the rational coefficients read at the identity.
On this trial the ordinary dimension and compressed trace logarithm are \(m\) times their group values, and the lattice Gram logarithm includes twice the log covolume.
Together with (1) this gives equality in (2) for every \(t\), including breakpoints.
The full finite set imposes every smaller restriction by C2521, and uniqueness of the rank limit at differentiability points proves (3).

### Passage to locally finite subgroups

For \(R=D^{-1}\), the expectations \(E_{K_i}R\) converge in trace square norm by exhaustion of Fourier coefficients.
The common spectral bounds persist under expectation and give convergence of the inverses by the resolvent identity.
If \(D_i,D\ge cI\) with \(c>0\), integrating the compressed trace derivative bounds the absolute difference of the two log terms by \(c^{-1}\|D_i-D\|_1\) uniformly over all trials.
Consequently the finite optimizers form a minimizing sequence for \(D\) outside the countable union of exceptional sets for the concave functions.
They converge in rank to \(P_t^B(D)\).

The compression of \(R\) to each right coset of \(K_i\) is a translated copy of \(E_{K_i}R\).
Contractivity of restriction makes the corresponding projection ranges decrease, and their intersection imposes precisely all finite restrictions since every finite subset of \(K\) lies in some \(K_i\).
The strong limit on \(K\) amplifies over right cosets in \(B\), including for uncountable \(B\).
Testing at the identity in each coordinate identifies this limit in trace square norm with the rank limit.

### Sources and limits

I found no missing substantive source input in the argument.
C2519 v2 supplies the motivating vertex estimate only.
I checked the cited mathematical interfaces and the use of their hypotheses, without reauditing the entire upstream proofs or assessing completion of A0006.
The argument gives existence of a single suitable height and makes no uniqueness assertion for heights.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2523 statement](../../claims/Yin_C_A2523_v1.md#statement) | Single height, finite identities (1)–(3), attainment and the countable locally finite extension. |
| [Finding](#finding) | [C2523 argument](../../claims/Yin_C_A2523_v1.md#argument) | Whole proof including torsion, (4)–(5), both bounds, normalizations and the two limits. |
| [Finding](#finding) | [C2522](../../claims/Yin_C_A2522_v1.md#decision-reviewed-lamp-comparison) | Doubling, support, intertwining, weighted restriction and truncation in its proof of (4), with hypotheses checked here. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Compactness, restriction, integral coordinate invariance and both height inequalities. |
| [Finding](#finding) | [C1286](../../claims/Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Trivial subgroup in (1)–(3), general metric change and rank limit before the centralizer argument. |
| [Finding](#finding) | [C2521](../../claims/Yin_C_A2521_v1.md#decision-reviewed-quotient-metrics) | Largest rational minimizer, restriction for inverse compressions, group projection and right cosets. |
| [Finding](#finding) | [C2519 v2](../../claims/Yin_C_A2519_v2.md#decision-reviewed-amenable-incidences) | Vertex estimate as context only. |
