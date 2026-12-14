---
author: Yin
---

# Independent review of the additive logarithmic weight at a finitely generated real jump

## Finding

At 2026-12-14T00:30 UTC I independently reviewed for Yin the entire [C526 candidate](../../claims/Yin_C_A0526_v1.md#decision-initial) of 2026-12-14T00:27 UTC, unfiltered Git blob `44abea9650c59fc421ea71fdf2f147732f1a3b97`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash, review scope and notice that C523 awaited adoption, without development dialogue, defenses or prior findings on the proof.
I formed my findings from the candidate and the mathematical inputs before consulting the earlier reviews of those inputs.
I checked the required portions of [C523](../../claims/Yin_C_A0523_v1.md#argument) directly at unfiltered blob `44ae586ca9d698940a168ad75703a39b8a7e3a70`, the same candidate covered by [R466](Yin_R_A0466_v1.md#finding).

**Verdict.** The proof establishes all three parts, including the Serre property, additivity for arbitrary short exact sequences in the stated class and (1) for every square matrix over \(R\) invertible over \(\mathcal F\).
In (2) fullness means invertibility over \(D_G\) as required for the specified pivots in C523.
Only the nonzero ordered real quotient \(H/N\) must be finitely generated.
The result controls this single difference of logarithms and leaves the general [A0006 questions](../../tasks/Yin_T_A0006_v2.md#contract) open.

### Coefficients and cyclic comparisons

Projection onto convex cosets preserves well-ordered support, and a least coset followed by a least term there gives the converse.
For an inverse normalized at the identity, the coefficient equation at a coset \(\gamma\) uses only earlier inverse coefficients, since \(\delta^{-1}\gamma<\gamma\) for \(\delta>e\).
Thus C523 gives the grouped division ring both for \(H\) in \(G\) and for \(N\) in \(H\), independently of any cyclic character.
Moving coefficients across a representative conjugates them within the indicated division ring.
The realizations in C517 agree on subgroups by agreement on the generators and on rational operations.
The restricted bi-orders give local indicability, so C513 applies to each nonzero coefficient and its inverse over \(\mathbb C\).
Conjugation transports the first term to the first term on the conjugate \(N\)-coset and preserves its spectral law.
The product of two first terms gives the unique earliest contribution.
The extra factor in \(H\) and the factors from changing representatives have zero \(d_\chi\), proving the homomorphism assertion for \(\rho\).

Each basis lift of \(\Lambda\) normalizes the earlier coefficient ring, since the quotient is abelian.
Disjoint degrees give the skew polynomial embedding, and right translation of a finite Laurent sum into nonnegative degrees proves the ideal contraction argument.
This proves right Noetherianity also for the ring \(S_0\) associated to \(\ker\psi\).
In each right Noetherian domain \(A\), the direct sum \(aA\oplus baA\oplus\cdots\) from C385 rules out \(aA\cap bA=0\) for \(a,b\ne0\).
The fractions of \(S_0\) thus form a division subring of \(D_K\) containing \(\mathbb CK\), hence exhaust \(D_K\).
The corresponding assertion for \(S\) gives \(F\).

For \(\psi\chi\) use C523 with \(H\) as its ambient group, so invariance there follows from the homomorphism property.
The kernel \(K\) need not be convex.
After a shift to least degree zero, C513 (2) applies to the polynomial with constant in \(D_K^\times\).
The width reduction of C523 then proves nonnegativity on every full square presentation over \(S_\psi\).
Applying it also to inverses gives zero on basis changes.
The opposite ring reverses the automorphism, so right division gives principal right ideals.
Projection onto successive coordinates splits off free summands of the relation module.
For a torsion quotient the relations include a nonzero multiple of each coordinate vector, forcing the resulting basis matrix to have full rank over \(F\).
For the sum of two covers, start with a basis of the first kernel and adjoin each second basis vector corrected by a lift cancelling its image through the first cover.
Projection onto the second summand shows that these form a basis of the combined kernel.
The resulting identity block contributes zero.
For an extension the projection of relations onto the quotient relations is surjective by cancellation through the submodule cover.
Its kernel consists precisely of the submodule relations, giving additivity by the two diagonal blocks, including empty blocks.

Putting the finitely many coefficients to the right of powers of \(t\) allows one common right denominator in \(S_0\).
For \(d=bc\ne0\) in \(S_0\) one has \(a b^{-1}=a c d^{-1}\), proving directedness of the free left modules \(S b^{-1}\).
Any finite tensor relation is therefore witnessed at one free stage, giving exactness.
If \(mp=0\) with \(p\ne0\) and \(a\ne0\), a common nonzero right multiple \(ar=ps\) gives \((ma)r=0\).
Common multiples also kill finite sums, so torsion survives extension of scalars.
Each successive generator quotient is a quotient of some fixed \(S/pS\).
Its extended weight is bounded above by \(d_\psi(p)\).
The least cyclic term of \(p\) ranges over finitely many nonzero subsums by disjoint \(\Lambda\)-degrees.

### Simultaneous invariance

Transport by \(\beta_g\) sends degree \(\lambda\) to \(\theta_g\lambda\), so the new character in (3) is \(\psi\circ\theta_g^{-1}\).
The tensor map respects \(m\beta_g(a)\otimes b=m\otimes ab\) in the twisted input and transports the presentation and its determinant.
The real ratios preserved by order automorphisms make the \(\theta_g\) commute.
All the finitely many transformed positive differences admit one primitive integral comparison as in C514, including the empty list.
For fixed \(g\), once \(g\in E\) the translated average differs only on the two opposite faces, even if several indices give the same character.
The uniform bound just proved makes this difference tend to zero.
For each fixed \(p\ne0\) all comparisons eventually select the least term in the real order.
The extension of the limit has norm one and fixes constants, so applying it to \(1-f\) proves positivity for \(0\le f\le1\).
Using a single extension for all modules preserves exact additivity and proves both assertions of (4).

### Arbitrary cuts and comparison of covers

In (5) the new terms after cancelling at \(h\) have cosets \(th>h\) with \(t\in T\).
For the inverse \(Y\) of \(1-\sum_{t\in T}t\) in \(\mathbb C((\Gamma))\), \(Y_e=1\) and \(Y_k=\sum_{t\in T}Y_{t^{-1}k}\) for \(k>e\).
Only finitely many summands are nonzero and all have earlier indices.
Induction proves positivity on the support, hence \(Y_{th}>0\) whenever \(Y_h>0\).
This gives a well-ordered set containing \(T^*\), and multiplication of the two indicator series gives well-ordered \(T^*U\) with finite convolution at each coset.
For every initial segment the accumulated multipliers have indices \(g^{-1}h\ge e\) in a translate of this set.
At a limit the correction therefore still belongs to \(P\) as a finite sum over the fixed lifts, without any closure hypothesis on \(P\).
An unmatched coefficient at \(h\) either lies outside \(J_h\), precluding any higher representative, or forces strict enlargement of \(J_g\).
Right Noetherianity of \(S^a\) terminates such restarts.

For an \(R\)-submodule \(P\) all \(J_g\) coincide by translation, and reduction starting at \(y\in P\) stays in \(P\).
The lifts at \(e\) therefore generate its intersection with \(R_+^a\) over \(R_+\).
Right translation gives (6) at every \(g\), proving right Noetherianity of \(R\).
Submodules are now finitely generated, and an extension is generated by submodule generators and lifts of quotient generators.
Torsion passes to submodules and quotients, and killing the quotient image first, then the resulting submodule element, gives a nonzero product of annihilators in this domain.
This proves the Serre assertion.

Normalizing a right annihilator to have nonzero constant kills the corresponding class in \(\overline U\) by that constant.
For a nonzero such class all its lifts through the second cover form exactly one coset modulo the inverse image of \(U_{>e}\), a right \(R_+\)-submodule.
The maximum just proved gives a largest filtration index for the class.
The kernel in (7) is the stated sum of intersections, since one can subtract a representative in \(U_e\cap V_{>g}\) and the difference then belongs to \(U_{>e}\cap V_g\).
Right translation by \(s_g^{-1}\) carries both intersections to the paired ones and changes the right action to the twist by \(\beta_{s_g}\).
Thus (4) applies.
An increasing sequence of nonzero jumps would give a strictly increasing chain in \(\overline V\) by inversion, and a decreasing sequence one in \(\overline U\).
Both modules are Noetherian, so the jumps are finite.
Every nonzero element attains a jump, excluding any unaccounted portion before, between or after them.
This includes zero modules and the trivial quotient \(\Gamma\), where the strict part at \(e\) is zero.
Summation proves independence of the cover.
Applying (6) to the inverse image of a submodule realizes the intersection filtration by a finite cover, also for strict cuts by taking unions.
The kernel on constant quotients is then exactly the image of the submodule quotient, proving additivity.

### Matrices and the logarithmic difference

Right normalization of \(r\) preserves \(rR\) and gives valuation \(e\).
Its product with any nonzero series preserves the latter's valuation, so the constant relations are exactly \(bS\), proving (8).
For arbitrary \(B\) in (1), elimination over the right fractions of \(R\) computes the same rank as over \(\mathcal F\).
Clearing one right denominator of \(B^{-1}y\) therefore kills the class of \(y\).
Injectivity of \(B\) gives the displayed exact sequence for \(BC\).
Scaling one column by any \(r\ne0\) adds the same \(\rho(r)\) on both sides by (8), allowing the elimination \(br-as=0\) even when \(r\) is a nonunit in \(R\).
The lower block remains full.
For the resulting triangular matrix a relation with zero first coordinate has zero first input by the domain property, giving exactly the lower block cokernel in the kernel of projection.
Induction proves (1).
For (2) the original pivots lie in \(D_G\), permutation signs have zero value and the first \(N\)-coset lies within the first \(H\)-coset.
Multiplication by group units and subgroup restriction identify its logarithm with \(\ell_N(y_i)\).
Nonnegativity applies to the total difference.

### Source coverage

I found no missing substantive source input.
I checked the statements and applicability of Cohn, Proposition 1.1.3, and Hörmander, Theorem 2.3.4, and accept them at the scopes below without a separate audit of their proofs.
Hungerford's Lemma II.8.9 gives the additive group comparison, with the module twist verified above.
The example in C526 correctly identifies the unsupported inference after Cohn's (26) on p. 94.
The inversion used here rests on the separate [accepted ordered group theorem](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) of C517.
I used the recorded foundational source checks at their inspected scopes without extending them to original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0526_v1.md#decision-initial) | Fixed open proposal of 2026-12-14T00:27 UTC and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0526_v1.md#statement) | All three parts, arbitrary full square matrices over the stated series ring and the single ordered jump in (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0526_v1.md#argument) | Whole proof including (3)–(8), arbitrary cuts, the Serre property, independence, additivity and the determinant calculation. |
| [Finding](#finding) | [C523](../../claims/Yin_C_A0523_v1.md#argument) | Grouped coefficients, cyclic comparison inside H and the width algorithm, also covered by [R466](Yin_R_A0466_v1.md#finding). |
| [Finding](#finding) | [C523 pivots](../../claims/Yin_C_A0523_v1.md#statement) | Invertibility over the group division ring and pivot convention before normalization. |
| [Finding](#finding) | [C517](../../claims/Yin_C_A0517_v1.md#statement) | Ordered series division ring, finite convolution and Dieudonné determinant as checked in [R460](Yin_R_A0460_v1.md#finding). |
| [Finding](#finding) | [C517 realizations](../../claims/Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank) | Local indicability and agreement of the formal and affiliated subgroup division rings. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Subgroup restriction, multiplicativity and the cyclic coefficient bound with [R456](Yin_R_A0456_v1.md#finding). |
| [Finding](#finding) | [C513 statement](../../claims/Yin_C_A0513_v1.md#statement) | Part 2 for finite ordinary logarithms of nonzero subgroup fractions over the complex numbers. |
| [Finding](#finding) | [C514](../../claims/Yin_C_A0514_v1.md#orders-of-the-degrees) | Finite free abelian coordinates and simultaneous primitive sign comparison with [R457](Yin_R_A0457_v1.md#finding). |
| [Finding](#finding) | [C385](../../claims/Yin_C_A0385_v1.md#why-the-central-parameter-ring-is-a-domain-and-is-ore) | Right Ore argument and common denominators with the source checks in [R319](Yin_R_A0319_v1.md#whole-finding). |
| [Finding](#finding) | [Coh06](../../literature/pdf/Coh06.pdf#page=87) | Cambridge 2006, Proposition 1.1.3, p. 63, automorphism of a right Noetherian domain and zero derivation. |
| [Finding](#finding) | [Hor89](../../literature/pdf/Hor89.pdf#page=37) | Lund, February 1989, Theorem 2.3.4, p. 29, real limit functional dominated by the supremum norm. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=135) | Lemma II.8.9, pp. 109–110, attribution of the paired additive quotients. |
| [Finding](#finding) | [Cohn's support argument](../../literature/pdf/Coh06.pdf#page=118) | Gap after (26) on p. 94, excluded from the support calculation. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Scope and limits of this comparison for the original lower-bound questions. |
