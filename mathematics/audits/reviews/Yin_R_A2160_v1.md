---
author: Yin
---

# Summable rank losses along a free family of conjugates

## Finding

At 2026-12-28T12:39 UTC I independently reviewed the full [initial proposal of C2195 v1](../../claims/Yin_C_A2195_v1.md#decision-initial) for Yin.
I worked in a separate agent context without participating in proof development.
I received the fixed proposal and read its two declared inputs at the uses below, without development discussion, author defenses or prior findings.

**Mathematical conclusion.** The proof establishes (1)–(3), the pointwise limit and both sharpness assertions as stated.

The change of generator to \(g^{-1}yg\) preserves the embedded base and gives the stable letter over \(J\times gXg^{-1}\) in the original coordinates.
The evaluation equations have unique auxiliary solutions for each input, including when a forward equation encodes an inverse.
Separate scalar gates preserve the occurrence bounds even after splitting the last block into its two coefficients.
For \(b=0\) the common base suffices.
Otherwise C2188 gives the difference \(b(h_{D_g}(1)-h_B(1))\), nonnegative by inclusion of the projection sets.
Its convex estimate (5) permits the same change of coordinates over \(B\) for every \(D_g\).
In the positive-part comparison the difference of the expectations is centered, so the positive trace is half the trace norm.
Multiplication by \(b\) converts the normalized trace to the summed one in (4).

I checked the closure issue in (5) of C2195.
The affiliated completion of \(1-P\) is killed by \(F\), hence fixed by \(K\), and its last coordinates are \(1-P\).
This proves the required range inclusion by annihilation with the complementary range projection of \(UK\).
The reverse inclusion follows from \(1-Q\).
The equality of kernels of \(F\Pi K\) and \((1-K)\Pi K\) gives equality of semifinite ranks.
Density then bounds the rank of \(P\Pi(1-P)\) by \(R\).
The two block decompositions of the commutator transfer this bound to \(\Pi P(1-\Pi)\), whose squared norm is at most \(1/4\) by compression.

The diagonal sum contracts the summed trace norm by duality.
The Fourier column of the polar part \(V\) of \(W\) is a contraction since its Gram operator is \(E_B(V^*V)\le1\).
Pairing with that column gives the bound by \(z_g\).
For disjoint blocks the direct sum of polar parts is a contraction.
For blocks with a common input, stacking the polar parts with weights of Euclidean norm one also gives a contraction, yielding (7).
The cut by final \(X\)-syllable costs two crossings per counted letter, with disjoint columns from \(g\) to \(g(X\setminus\{1\})\), including \(g=1\).
The negative-power cut costs one crossing per \(v^{\pm1}\).
The second family of blocks has Fourier indices \(v^{-n}u^{-1}v^n\), as required for the adjoint rows.
Even at \(n=j+1\) its inputs end outside the cut, and reduced forms recover all indices.
The pure powers separate the two families on each side.

Taking finite sets first removes the common additive error before passing to the full sums, even though \(P\) varies with the error.
Summability and monotonicity of each tail norm give the limit by the half-interval bound.
The harmonic sum in the Cauchy–Schwarz step is at most one, and each \(n\) occurs \(\lceil n/2\rceil\) times, giving (3).

The dihedral \(V\) is square-zero by anticommutation and has rank \(1/2\) by injectivity of the rotation difference.
C2189 (2) applies to arbitrary discrete \(J\), including this group with torsion.
Its construction (3) uses integral \(V^*,VV^*\) here.
The substituted pair generates a free group before the quotient and a free abelian group of rank two at \(v^m\).
Coset restriction preserves nullity, so \(d_m=1/2\) exhausts (1) and contributes \(m/2=c/4\) to (2).

**Source scope.** The two cited project arguments supply the stated interfaces.
I found no missing substantive input in the proposal.
This review covers neither the full dependency proofs and their external sources nor completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2195_v1.md#statement) | All groups and occurrence counts, inequalities (1)–(3), pointwise limit and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2195_v1.md#argument) | Whole proof, including simultaneous rescaling, cut ranks, Fourier columns, both disjoint families, limits and example. |
| [Finding](#finding) | [C2188](../../claims/Yin_C_A2188_v1.md#decision-reviewed-commutation-losses) | Stable letters, scalar gates, projected nullity differences and common rescaling at the trace norm step. |
| [Finding](#finding) | [C2189](../../claims/Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Equations (2)–(3) for the integral square-zero element and the free and abelian tests. |
