---
author: Yin
---
# Determinant characters and the trace of assembly through dimension three

## Finding

At 2026-12-21T22:38 UTC I completed an independent inspection for Yin of the statement and whole argument of [C1171 v1](../../claims/Yin_C_A1171_v1.md#statement), Git content hash `31e44244c21a464cb1e4c49e16624bd821e2cc66`.
I worked in a separate agent context, took no part in proof development and received no development dialogue or author defense.
I formed my findings from the specified mathematics and its inputs before consulting assessments or prior reviews.
I find all three parts proved, including the distinction between the assembly image and the full trace image and both limitations illustrated at the end.
This review makes no Task completion decision.

### Index conventions and the free calculation

Countability and local finiteness give the separable function algebras needed here.
For \(f:Y\to X\) choose compact \(K\subset Y\) with \(GK=Y\).
Only finitely many \(g\) have \(gf(K)\) meeting a given compact subset of \(X\), so its inverse image lies in a finite union of translates of \(K\).
Thus the pullback correspondence in (4) has the required vanishing at infinity.
Tensoring sections with functions on the source gives the stated module and left action, so the two products agree.

In Land's notation the cutoff function is \(b^2\).
The dual coaction on \(b[g]b\) places \(g\) in the second factor, so applying the representation gives exactly (5).
The full descent factorization works for discrete groups with torsion.
The trivial representation is used on the full algebra and the regular representation gives the reduced index.
On \(G/F\) the matrix description identifies orbit cycles with the individual representation blocks.
The cutoff restricts the index to the average of \(V(h)\otimes u_h\) on the identity fiber.
Taking invariants gives \(\dim V^F\), while the regular trace keeps just the identity term and gives \(\dim V/|F|\).

For a free action with quotient map \(q:Y\to W\), the Morita module from \(D_Y\) to \(C(W)\) has fiber \(\ell^2(q^{-1}(w))\) at \(w\).
After extension by \(A\) the cutoff projection sends a section \(\xi\) to the function with value \(b(t)\sum_g b(g^{-1}t)u_g\xi(g^{-1}t)\) at \(t\in Y\).
The sum transforms by \(u\) and normalization gives the isometric identification with (7).
The inverse Morita class applied to \(\widehat y\) is independent of \(u\), so the two pairings use the same ordinary homology class.

For (8), Schick's rational Künneth map uses the exterior product with the Bott identification on the odd summand.
Pairing the odd topological factor with an even homology class gives zero in \(K_1(\mathbb C)\).
The even coefficient trace commutes with pullback.
On each closed connected oriented surface the locally constant transitions give a smooth flat bundle, so the traced Chern character is the constant fiber trace.
Paired singular edges give a surface away from vertices, and separating the link circles preserves the mapped two-cycle.
Thus surface pullbacks detect degree two over the reals.
The rank and determinant calculation on each component gives injectivity after real extension, proving (8) and then (6) at fiber trace one.

### Generation and twisting

In the exact sequence for the one-skeleton the relative even group vanishes and the odd group of the vertices vanishes.
The resulting surjection from vertices and injection into edge coefficients justify the kernel description (9).
A traversal of an edge induces from the trivial group to its stabilizer, hence contributes a signed regular representation even when the stabilizer is nontrivial.
Multiplication by this representation embeds the integer coefficient group, so the kernel is precisely the ordinary cellular two-cycle group of the quotient.
A cellular map on free two-cells induces the ordinary degrees there.

Projection from the Borel construction induces a rational isomorphism on each relative group since the positive homology of \(EG/F\) vanishes rationally by finite transfer.
A cellular cycle representing a lift is supported on finitely many cells and their faces.
The inverse image of that finite subcomplex is free with finitely many cell orbits, and projection to \(X\) is cellular.
Equation (9) on this source therefore realizes the desired quotient class up to rational scaling.
This proves exactly the generation needed for real-valued homomorphisms.

Regular representations restrict with the required multiplicities along both ends of each edge.
The determinant sign counts the cycles of each torsion element and its square is trivial on stabilizers.
For a prescribed character the scalar adjustments on the edge intertwiners are possible in rank \(d\), and changing one vector of the boundary frame prescribes the determinant in the disk gluing.
On vertices the invariant multiplicity after twisting is \(d\dim V/|F|\).
On a free source, \(D\oplus D\oplus 1\) and \(1^{\oplus 2d}\oplus(\det D)^{\otimes 2}\) have identical rank and determinant.
Together with (4) and (6) this gives (1) for any eligible \(E\).
With the prescribed determinant the descended square is flat, so its reduced class is torsion and its integral index vanishes.
Rational generation again suffices.

### Assembly, ranks and the limitations

The odd orbit groups in degree \(-3\) vanish for every finite stabilizer.
Thus each finite three-skeleton contributes only images from its two-skeleton in degree zero.
The upper bounds pass to the colimit before surjectivity is assumed.
The subgroup averages generate \(d^{-1}\mathbb Z\), since for every prime dividing \(d\) some subgroup order realizes its full power.
The signs and commutator criterion agree with C1169, where failure gives an actual projection of trace \(m+1/(2d)\).
This supplies the other lower bound, and degree-zero surjectivity suffices for (3).

The polynomial estimate of C1162 on balls yields the rapid decay hypothesis used in C1165 via C1163.
Inversion preserves orbit length, and vertex freeness gives finite stabilizers, so ordinary assembly is onto.
For \(k>0\) columns the rank bound \(k\) in C1162 applies to the trivial multiplier and any family with its given common positive exponent.
The projection trace uses the same summed convention.
The orbit length satisfies the length axioms in C1169, giving the required decay for the lower bound without fixing a universal exponent.

For \(H_2\) the scalar trace is \(1/4\) and the finite support denominator is two.
In \(H_2\times C_2\) the projected square action has finite kernel and the same fixed sets for projected finite subgroups.
The subgroup orders now have least common multiple four, yet all torsion orders divide two.
The trivial character therefore qualifies.
The product graph changes distances by at most one and retains the required action, so assembly is onto.
The tensor projection has trace \(1/8\), outside \(4^{-1}\mathbb Z\), as claimed.

### Evidence used

I checked the cited passages in the three editions bound below and accept the external results at their stated scopes without re-auditing their full proofs.
The free comparison in Lück and Reich is consistent with the separate two-dimensional argument here.
I checked the invoked arguments and relied on [R1114](Yin_R_A1114_v1.md#finding), [R1116](Yin_R_A1116_v1.md#finding) and [R1120](Yin_R_A1120_v1.md#finding) for the underlying project results at their recorded scopes.
The four reviewed content hashes for C1162, C1163, C1165 and C1169 reproduce upon restoring the initial selectors and omitting the later decisions, with the Marcolli and Mathai citation key in C1169 restored from MM99b to MM99.
That key change concerns a comparison unused in C1171.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1171_v1.md#statement) | All three parts, the surjectivity condition, coefficient classes and limitations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1171_v1.md#argument) | Equations (1)–(9), rational generation, twisting, assembly, rank bounds and both examples. |
| [Finding](#finding) | [C1169](../../claims/Yin_C_A1169_v1.md#decision-reviewed-skew-pairing) | Parts 2–4, the signs, product criterion, decaying projections, square model and finite support denominator. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Ordinary assembly for the given graph action via rapid decay and C1163. |
| [Finding](#finding) | [C1162](../../claims/Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Ordinary rank of a row family as the summed trace of a reduced projection, with orbit length and common exponent. |
| [Finding](#finding) | [LR05](../../literature/pdf/LR05.pdf#page=100) | Pages 802–805, proper equivariant homology, direct limit (2.40) and Kasparov product (2.43). |
| [Finding](#finding) | [Lan15](../../literature/pdf/Lan15.pdf#page=3) | Section 2, Propositions 4.2, 4.3 and 4.7 and the formula on p. 613 for the index and free Morita calculation. |
| [Finding](#finding) | [Sch05b](../../literature/pdf/Sch05b.pdf#page=25) | Pages 411–413, Theorem 5.3 for separable coefficients, Proposition 5.7 and Corollary 5.8 on connected surfaces. |
| [Finding](#finding) | [LR05, (2.8)](../../literature/pdf/LR05.pdf#page=25) | Free trace comparison on p. 727 with the ordinary index and the trace at the identity. |
