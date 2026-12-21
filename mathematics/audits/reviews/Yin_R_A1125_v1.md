---
author: Yin
---
# Cyclic fixed sets and the denominator of the assembly trace

## Finding

At 2026-12-21T22:50 UTC I completed an independent inspection for Yin of the statement and full argument of [C1173 v1](../../claims/Yin_C_A1173_v1.md#statement), Git content hash `f76807ff94406b98a95c76f26d3f4d209d88e44c`.
I worked in a separate agent context and took no part in developing the proof.
I received the specified claim and scope without the proposer's dialogue or defenses.
I formed my findings from the mathematics and necessary inputs before consulting assessments or prior reviews.
I find all three parts proved with the stated hypotheses, including the sharpness for every positive \(t\mid d\).
This finding concerns the claim alone.

### Integral face coefficients

For \(C=\langle h\rangle\), changing \(a\) to \(za f\) with \(z\in Z_C\) and \(f\in F_s\) conjugates \(a^{-1}ha\) by \(f\), and such conjugacy gives exactly this equivalence of representatives.
Thus each fixed orbit contributes finitely many cells modulo the centralizer.
Restriction of a regular fiber to any incident stabilizer \(F\) gives \(m/|F|\) regular copies.
Connectedness of the unitary groups of the multiplicity spaces gives the disk gluings.
Finite stabilizer averaging preserves a nonzero value of a local frame at the chosen point when the stabilizer acts trivially there.
This verifies descent for the indicated powers, including the pullback of (2) to free sources.

For the full crossed product, extension of representations of the ideal and passage to the quotient give the two exact skeletal extensions.
The cell terms are finite sums of stabilized suspensions of finite matrix blocks, so the bootstrap and finite generation arguments apply.
In degree zero the universal coefficient map with scalar second argument is evaluation on \(K_0\), is onto, and has torsion kernel.
The group on the one-skeleton embeds in the vertex group in \(K_0\), hence is free.
It is the cokernel of the map from the open faces, so every functional killing the connecting image extends integrally.
The edge group in \(K_1\) surjects onto that of the one-skeleton, and restriction to an attaching disk sends each traversed winding to its signed Bott generator.
The orbit pullback on projections is dual to induction on representations by the section description of C1171.
Consequently the annihilator is exactly the cycle group in (4), independently of the common boundary sign.
Functionals zero on the face image come from vertex functionals over \(\mathbb Q\), which suffices for the stated kernel.
The Chern number \(+1\) fixes the degree under cellular pullback and the sign in (5) for ordinary bundles.
This also covers the absence of faces.

### Realizing and separating the tests

The transfer for the Borel projection uses only the finiteness of the stabilizers of the centralizer action.
Each lifted rational two-cycle has finite cellular support in the quotient and therefore supplies the required finite free source after taking the inverse image of a finite subcomplex.
On \(T\) the stabilizer at \([1,y]\) is \(C\) and acts on the line by \(V\).
The equality \([1,zy,v]=[z,y,v]\) explains why the change of lift uses only the action on the other tensor factor.
On each open face a minimal projection in the matching block has rank one on the orbit module.
Thus \(y_V\) carries the coefficient \(V\) times the ordinary face multiplicity.

In the cutoff calculation the sum of \(b^2\) over the distinct points of each orbit is \(1/|C|\), giving the factor \(|C|^{1/2}\).
The invariant projection on \(V\otimes C_r^*(G)\) has trace \(1/|C|\) since only its identity coefficient contributes.
Its range is a finitely generated projective module, and the centralizer acts by constant unitaries preserving that range.
C1171 (8) applies on the finite two-complex \(W\).
For the integer index, applying the full counit to Land's coaction recovers dual Green–Julg.
Product compatibility then identifies the cap action with left multiplication by the descended correspondence.
Translation of the second section by \(g\) in the displayed tensor map gives precisely the inner product with \([g]^{-1}\langle s,s'\rangle[g']\).
The scalar cutoff now leaves the \(C\)-invariants of \(E\otimes V\).
Their rank \(m/|C|\) cancels the reduced trace term in (6), leaving (7).
On vertices the same cancellation follows from the regular fiber.

The indicator of a conjugacy class multiplied by the centralizer order pairs with each irreducible by evaluation of its conjugate character.
Restriction therefore shows that induction takes this basis element to the corresponding larger class with coefficient one, even if several classes merge.
With the lifted incidences this gives (8) on chains.
Weighting by \(\overline{V(h)}\) selects the class of \(h\) on each source face.
Its image is \(p_*u(w)\) in exactly the chosen summand.
These combinations span the complexified cycles, so the original integral tests and vertices span rationally.
This proves (9) with the bilinear pairing and the rationality needed below.
Testing the characters individually detects each rational class (2).

The quotient of the face group by the cycle lattice is free as a subgroup of the edge group.
If \(mB_X\) is integral, (4) and (9) thus give an integral extension of the difference functional.
In (10) the winding on a multiplicity space is repeated once for each invariant in \(V\otimes{}^a\rho\).
The power \(d\) cancels the division in (2).
Induction and restriction are adjoint for this invariant tensor pairing, so the windings realize the coordinates dual to the dual irreducibles.
Every multiplicity is positive, allowing the negative of the extended functional.
This proves the asserted equivalence and equality of indices.

### The arithmetic bound

For \(m=d\), restriction to \(\langle C,g\rangle\) gives \(d/(nk)\) regular copies.
In each regular copy the \(k\)-cycle on the \(\nu^{-j}\)-eigenspace has last multiplier \(\nu(g^k)^{-j}\), giving (11).
The sign cancels in the first differences, the phase disappears after multiplication by \(n\), and subtracting the linear term eliminates both in \(A_j\).
This verifies descent in (12) and the geometric sum in (13).
The identity sector uses the square of the determinant, and the determinant itself descends for odd \(d\).

The factor \(q\) clears every face centralizer order.
For a character value \(\chi\), the difference \(\chi-\dim u_s(x)\) is divisible by \(1-\omega\) since all eigenvalues are powers of \(\omega\).
The remaining dimension term divided by \(1-\omega\) adds to its complex conjugate to give the dimension.
Hence \(2q\Delta_E(x)\) is a rational algebraic integer.
If the order has an odd factor greater than one, some power of \(\omega\) has nontrivial odd order.
Its geometric sum prevents reduction to one at a prime above two.
For order \(2^a>2\) the half-period sum reduces to an even number of ones.
Thus \(2/(1-\omega)\) vanishes in the residue field in both cases.
For odd \(d\) the identity contribution is even and there are no involutions.

For even \(q\), the two eigenspaces of each involution give \(2\Phi_h=4c_0-\pi_C^*B\), where \(4c_0\) is twice an integral class.
Each class above a face occurs with the factor converting the centralizer denominator to the class size divided by the stabilizer order.
This gives (14).
Odd stabilizer orders leave an even quotient of \(q\).
For even orders, pairing inverses leaves an odd number of involutions, each contributing the dimension modulo two.
The total is again even.
When \(d\) is even and \(q\) odd, the first integrality bound already gives \(b_X=2q\).
Thus \(b_X\Delta_E(x)\) is integral in every case, and the integer index gives \(d b_X B_X(x)\in\mathbb Z\).

### Assembly, ranks and sharp examples

Three-cells have zero relative even homology by odd orbit vanishing.
Passing to the colimit therefore permits separate bundle choices on finite two-skeleta.
The subgroup traces generate \(d^{-1}\mathbb Z\), since for each prime dividing \(d\) some subgroup order attains its full exponent.
Together with the upper lattice this proves (3) and identifies the least multiplier by part 1.

Freeness on the graph vertices and the orbit length estimate of C1162 give the ordinary assembly surjectivity used in C1165.
For \(k>0\) columns, the trivial multiplier and rank bound \(k\) give the projection trace for every family with its given common positive exponent.
The zero-column case has rank zero.
Conversely C1169 applies to this symmetric subadditive length.
The two approximation errors give distance less than one between projections, and the holomorphic deformation gives some positive exponent for the replacement.
Taking those projections as matrices and using differences in \(K_0\) proves minimality for the indicated class of coefficients.

The quaternion quotient detects the order-two vertex stabilizers of the square model.
Its kernel acts freely, with four vertex orbits, sixteen edge orbits and eight squares.
Opposite edge orientations give a closed orientable surface of Euler characteristic \(-4\).
A separating collection of faces for the proposed dual tree would have nonzero boundary carried by a tree, which is impossible.
The resulting polygon has six paired generators and one vertex, so an adjacent inverse pair is impossible and two pairs alternate.
Deleting the other four generators leaves a commutator word up to signs and cyclic order.
The cocycle in the multiplication law contributes \(\pm a_0\) to that word, proving (15).

All finite subgroups lie in the cyclic kernel.
The zero rational Chern class of the descended power gives triviality since the surface has torsion-free \(H^2\).
A root of the pulled-back section exists on the contractible cover, and its translates differ by constant roots of unity.
The resulting character kills \(z^{a_0}\) while taking \(z\) to \(\exp(-2\pi i r/d)\), forcing \(t\mid r\).
In the other direction the diagonal and shift matrices commute up to exactly \(\zeta^{a_0 j}\), including the wraparound since \(a_0t=d\).
The direct sum of the resulting representations has regular multiplicity \(t\) on the kernel.
For each cyclic subgroup the \(d\)-th power of every eigenspace determinant kills the kernel and descends as a flat line.
This attains \(dt\), including \(t=1\) and \(d=1\).
The graph construction replaces each vertex by a finite clique and lifts all adjacencies, preserving bounded valence and changing distances by at most one.
The right action upstairs is free.
For finite support the projected square action has finite stabilizers and no flat, so C1167 at the first power gives exactly \(d\).
The trace conventions for range and initial projections agree by polar decomposition.

### Source evidence

I verified the cited statements and their applicability in Land, Blackadar and Lück–Reich at the editions and passages below.
Land's full descent and coaction formulas apply to discrete groups with torsion.
Blackadar's universal coefficient theorem applies with separable bootstrap first algebra and scalar second algebra.
Lück–Reich's theorem assumes Baum–Connes and gives a comparison after localization or rationalization.
The integral realization and denominator calculation here are separate.
I also checked [Schick, pp. 411–413](../../literature/pdf/Sch05b.pdf#page=25) for the flat trace input of C1171, including the use of connected surfaces in Corollary 5.8.
I accept these external results at their stated scopes without a new full audit of their proofs.
I found no unresolved source issue for these uses.

I checked the project interfaces and used [R1114](Yin_R_A1114_v1.md#finding), [R1116](Yin_R_A1116_v1.md#finding), [R1118](Yin_R_A1118_v1.md#finding), [R1120](Yin_R_A1120_v1.md#finding) and [R1122](Yin_R_A1122_v1.md#finding) for the underlying arguments at their recorded scopes.
The six reviewed content hashes reproduce after restoring the initial selectors and omitting subsequent decisions, with the original citation keys for Schreve in C1167 and Marcolli–Mathai in C1169.
I checked [Schreve's arXiv v2](../../literature/pdf/Sch14b--arxiv-v2.pdf#page=2) for the integral formulation and Theorem 1.2.
The Marcolli–Mathai comparison is unused here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1173_v1.md#statement) | All three parts, the bundle criterion, assembly image, rank conventions and every positive divisor pair. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1173_v1.md#argument) | Whole proof, (1)–(15), analytic realization, integral correction, arithmetic, examples and both coefficient classes. |
| [Finding](#finding) | [C1171](../../claims/Yin_C_A1171_v1.md#decision-reviewed-character-test) | Index conventions, (4)–(8), orbit induction, regular fibers, finite transfer and three-cell reduction. |
| [Finding](#finding) | [Lan15](../../literature/pdf/Lan15.pdf#page=3) | Lemma 2.1, Proposition 4.2 and Proposition 4.7 on pp. 605, 608 and 611–612 for descent and the full counit in (6). |
| [Finding](#finding) | [Bla06](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=438) | Author revision of 8 February 2017, V.1.2.19–22 and V.1.5.4–8, periodicity, six terms, bootstrap closure and integral evaluation in (4). |
| [Finding](#finding) | [C1169](../../claims/Yin_C_A1169_v1.md#decision-reviewed-skew-pairing) | Projection approximation and deformation for the orbit length, square surface, stabilizers and hyperbolic Cayley graph. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Ordinary assembly surjectivity under the graph hypothesis via rapid decay and C1163. |
| [Finding](#finding) | [C1162](../../claims/Yin_C_A1162_v1.md#decision-reviewed-projection-tests) | Trivial multiplier, exponential square summability, finite column bound and summed projection traces for arbitrary row families. |
| [Finding](#finding) | [C1167](../../claims/Yin_C_A1167_v1.md#decision-reviewed-square-actions) | Part 3 for one hyperbolic square complex with finite vertex stabilizers at the first power. |
| [Finding](#finding) | [LR05](../../literature/pdf/LR05.pdf#page=115) | Comparison only with Theorem 172 on p. 817 and the cellular spectral sequence and Chern characters on p. 823. |
