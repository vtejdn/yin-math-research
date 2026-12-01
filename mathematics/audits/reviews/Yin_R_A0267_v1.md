---
author: Yin
---

# Independent review of central cyclic scalar cases and the fixed-pair orbit

Review time: 2026-12-01T19:48 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of C193 v7 and read no D5, development draft, proof-generation discussion or author explanation for the new argument.
Earlier independent inspections of the preceding fixed versions were available.
The statement and proof were checked and an initial mathematical judgment was formed before the candidate assessment was read.

## Inputs and scope

The target is the worktree revision of [C193 v7, Statement](../../claims/Yin_C_A0193_v7.md#statement) and [Argument](../../claims/Yin_C_A0193_v7.md#argument) inspected at the review time.
The entire statement and argument are covered, including equations (1)--(12), nonminimal common powers in the scalar assertions, both zero-or-unit cases, the ordered fractional-linear identity, transfer to the original witness, the complete pair-only matrix family, common right-basis freedom, and the degree-four cross-ratio obstruction.
The bindings below distinguish the exact dependency interfaces from conclusions not reused.
This is no review of full \(\operatorname{GL}_3(C_g)\) orbit recovery, unrestricted three-term recovery or completion of A0003.

## Central scalar cases and the exact fixed-pair obstruction

The complete bounded result is mathematically supported under its stated hypotheses.
No unresolved mathematical gap was found.
The scalar conclusions require only an actual nonzero common power.
Minimal intersection indices are used only where the proof identifies \(C_g=F\), classifies the normalized zero case, or describes the full pair-only coefficient family.
The character hypothesis and the actual original simultaneous coordinates are retained in the witness application.

### Centrality and finite cyclic expansions

Because \(z=h^m=v^n\) is a power of each generator, it commutes with both \(h,v\) and is central in \(L=\langle h,v\rangle\).
Its cyclic rational field \(F\) is central in \(U_L\).
This does not assert centrality in all of \(U_G\).

Infinite order gives faithful embeddings of the cyclic rational fields.
For any positive \(m\), the powers \(1,h,\ldots,h^{m-1}\) form a basis of \(\mathbb C(h)\) over \(\mathbb C(h^m)\).
Clearing a common coefficient denominator shows independence by the distinct exponent residues modulo \(m\), while the equation \(h^m=z\) gives the finite algebraic extension of degree at most \(m\).
For \(N=|n|\), the same argument applies to \(v\), since \(\mathbb C(v^N)=F\) also when \(v^N=z^{-1}\).
Thus the two expansions in (3) are unique and exact.

Only this separate cyclic-field basis calculation is reused from C258.
Its two-generator coset independence and later middle-product conclusions are not used for a nonminimal common power.
Neither expansion is claimed to have one nonzero coefficient in general.

### The two scalar cases, including dependent group generators

If \(\alpha\in F\), then both terms of \(\eta-\alpha\) lie in \(B_v\).
A nonzero difference is a cyclic rational unit.
The other central case is the same argument in \(B\).

For the single-term case, put \(w=h^{-r}v^s\).
Centrality of \(z\) shows that the actual subgroup \(A=\langle z,w\rangle\) is abelian.
It is finitely generated and torsion-free, hence free abelian of rank at most two.
No algebraic independence of \(z,w\) is required.
Their actual relations must be respected in \(\mathbb CA\).

The order of the factorization is correct:
\[
 h^r a(z)\left(w\,b(z)a(z)^{-1}-1\right)
 =v^s b(z)-h^r a(z).
\]
The movement of \(a(z)\) is justified by its centrality in \(L\), not by commutativity of \(h,v\).
The leading factor is a unit.
Clearing a nonzero denominator in \(\mathbb C(z)\) from the parenthesis gives an actual group-ring element of \(A\).
It may be zero because \(z,w\) may satisfy a relation.
If it is nonzero, a choice of a free-abelian basis for \(A\) realizes it as a nonzero Laurent polynomial on the appropriate torus.
In rank two, coefficientwise conditioning on one variable, with the null exceptional set removed, proves that its zero set is null; rank one is the cyclic calculation.
Thus it is an affiliated unit, and subgroup embedding preserves that conclusion in \(U_G\).
This proves zero or unit without a hypothesis on all of \(\mathbb CL\).

When \(z\) generates the actual intersection, v5 gives \(B\cap B_v=F\).
Equality of the two single terms then puts each in \(F\).
In the reduced residue ranges, the basis independence just checked forces \(r=s=0\), followed by \(a=b\).
That extra zero-case classification is not asserted for a nonminimal common power.

### Ordered common fractional-linear changes

Each nonzero denominator in (5) lies in one cyclic rational field and is an affiliated unit.
The nonzero determinant \(\Delta\) is also a unit in the central field \(F\).
Multiplying the proposed difference identity on the left by \(c_0\eta+d_0\) and on the right by \(c_0\alpha+d_0\) gives
\[
 (a_0\eta+b_0)(c_0\alpha+d_0)
 -(c_0\eta+d_0)(a_0\alpha+b_0).
\]
Expansion cancels the two \(\eta\alpha\) terms and the constant terms, leaving precisely \(\Delta(\eta-\alpha)\).
No \(\alpha\eta=\eta\alpha\) assumption is needed.
The denominators commute with their own single-field numerators, and all four coefficients commute with both elements.
This proves equation (6) in its stated order.

The outer factors are units, so zero and invertibility are each preserved and reflected.
A zero transformed value belongs to the central field and is handled directly by the one-field argument.
The inverse fractional-linear map recovers the original value and has coefficients in \(F\); hence a noncentral value cannot acquire a central value under a defined invertible transformation.
These statements include the necessary domain condition that both original denominators be nonzero.

### Transfer to the original witness without the scalar hypothesis

The actual character from v6 is still used.
Under hypothetical \(u\notin D_G\), the simultaneous fractions of v2 have a nonunit difference.
The character matrix argument then forces both coefficient matrices of their two-by-two pencil to have rank one.
It gives the same actual \(Q_1,Q_2\) and nonzero \(\alpha,\beta\) with
\[
 Q_2=\operatorname{diag}(\alpha,\beta)Q_1,\qquad
 \mathcal M Q_1^{-1}=
 \begin{pmatrix}1&g\\ \alpha&g\beta\end{pmatrix}.
\]
This interface uses no scalar-injectivity hypothesis on \(L\).

Put \(\eta=g\beta g^{-1}\).
The Schur residual is \((\eta-\alpha)g\).
For a pair in the newly proved scalar classes, including their common defined fractional-linear images, this residual is zero or a unit.
The unit alternative contradicts the original nonunit fractional difference.
Therefore \(\eta=\alpha\), giving
\(\alpha\in C_g\) and \(\beta=\sigma_g(\alpha)\).

Multiplication back by the actual \(Q_1\) yields \(d_2=\alpha d_1\) and \(n_2=\alpha n_1\).
The original projection coordinates, not arbitrary replacement fractions, therefore satisfy
\[
 w_3=(l_1+l_2\alpha)d_1=l_3d_3\ne0.
\]
The legal shear with this coefficient gives the indicated actual first/third-plane intersection, with the finite original \(h\)-correction and at most three external rank-one terms.
A vanished term instead invokes the at-most-two-term theorem.
Both alternatives recover the same \(u\).
The new scalar proof replaces exactly the old global scalar hypothesis at this step; it does not remove the actual character requirement or assert that all witnesses have coefficients in these classes.

### The entire pair-only matrix family acts by one common map

Here minimality of the intersection gives \(C_g=F\).
For \(\ell'=\ell M\), with \(M\in\operatorname{GL}_2(F)\), the coefficient columns of each retained third-plane vector are multiplied on the left by \(M^{-1}=(c_{ij})\).
The relation \(cg=g\sigma_g(c)\) makes the first constant row coefficient
\(c_{11}+c_{12}\alpha\) and the first \(g\)-row coefficient
\(\sigma_g(c_{11})+\sigma_g(c_{12})\beta\), with the corresponding second row as in (9).
Thus the two new bases are exactly
\[
 \operatorname{diag}(A_j,B_j)Q_1,\qquad j=1,2.
\]
Where these are bases, their ratio gives the two quotients in (10), in their respective commutative cyclic fields.

Conjugating the second quotient by \(g\) replaces each \(\sigma_g(c_{ij})\) by \(c_{ij}\) and \(\beta\) by \(\eta\).
Hence both multipliers undergo
\[
 \phi_M(X)=(c_{21}+c_{22}X)(c_{11}+c_{12}X)^{-1}.
\]
Its determinant is \(\det(M^{-1})\ne0\).
Conversely these coefficient positions represent every fractional-linear map over \(F\), by choosing the corresponding invertible inverse matrix.
This checks the full pair-only \(\operatorname{GL}_2(F)\), \(\sigma_g\)-dual family rather than only elementary shears.

If a transformed coefficient pair ceases to be a basis under the nonmembership premise, the necessary configuration has already failed and recovery follows.
Throughout an unsuccessful sequence the displayed normalization remains valid.
For noncentral \(\alpha,\eta\), a nonzero row over \(F\) cannot annihilate either value, so the denominators are automatically nonzero.
Finite composition remains one common member of \(\operatorname{PGL}_2(F)\), rather than independently chosen maps.

A common right \(B\)-basis change of the third plane multiplies both \(Q_1,Q_2\) by the same \(R\in\operatorname{GL}_2(B)\).
It preserves
\[
 Q_2R=\operatorname{diag}(\alpha,\beta)Q_1R,
\]
so the multipliers are unchanged.
Optional common outer denominator clearing likewise supplies no new relative coefficient freedom.
This verifies the exact fixed-third-plane normalization described in the Claim.
It does not classify unrelated operations or transformations that mix in the third plane.

### Degree four and the ordered conjugate cross-ratio

The extension \(\mathbb C(h)/\mathbb C(h^4)\) has the four cyclic automorphisms displayed in the target.
The four listed conjugates of \(h+h^2\) are pairwise distinct rational functions.
Its degree over \(F\) is consequently four.

The numerator of the ordered cross-ratio is \(4\mathrm i h^2\).
The denominator is
\[
 h^2\bigl((1+\mathrm i)^2-4h^2\bigr)
 =h^2(2\mathrm i-4h^2).
\]
Their quotient is exactly \(2/(1+2\mathrm i h^2)\), a nonconstant rational function.

A fractional-linear function over \(F\) commutes with all four automorphisms and preserves this ordered cross-ratio.
Its inverse also proves
\(F(\phi(\alpha))=F(\alpha)\), so the degree remains four.
All relevant denominators at these conjugates are nonzero: otherwise a degree-four conjugate would belong to \(F\).

For a nonzero single term \(h^r a(h^4)\), its generated field over \(F\) has degree \(4/\gcd(4,r)\).
Thus degree four forces an odd residue of \(r\).
For either odd residue, the ordered four conjugates are a common nonzero factor times the four powers listed in the target, and direct substitution gives cross-ratio \(2\).
The common factor cancels even when \(a\) is a nonconstant rational function in \(h^4\).
This contradicts the calculated nonconstant ratio.
No defined element of \(\operatorname{PGL}_2(F)\) can therefore send this \(\alpha\) to a single term.
It also cannot send it into \(F\), by degree preservation.

The consequence is an obstruction for an arbitrary cyclic coefficient under the complete fixed-pair family.
It excludes simultaneous conversion of this coefficient and any second coefficient to the two-single-term class.
It does not assert that every second coefficient avoids the separate central case.
No original nonmember witness, compatible simultaneous nonunit-difference data, or admissible full three-plane orbit is constructed.
The example therefore does not rule out a transformation mixing the third plane with the repeated pair, nor a restriction imposed by actual witness constraints.

### Source and verification limits

All ordered identities, coordinate transformations, degree calculations and the cross-ratio were checked directly.
The separate cyclic basis assertion from C258 was reused only at that scope, without its two-generator coset or middle-product hypotheses.
The needed original-witness, character and legal-change interfaces from v2--v6 were read at their exact fixed scopes.
The cyclic and finite-tracial affiliated foundations retain their previously stated limits.
No new full source audit, numerical argument, formal verification, strict enlargement of known group classes or Task-completion conclusion is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v7 statement](../../claims/Yin_C_A0193_v7.md#statement) | Entire scalar criterion, common fractional-linear extension, actual-witness transfer, fixed-pair orbit and precisely limited algebraic obstruction. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v7 argument](../../claims/Yin_C_A0193_v7.md#argument) | Whole argument and equations (1)--(12), including nonminimal common powers, dependent abelian generators, ordered identities, common right-basis invariance and degree/cross-ratio boundaries. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C258 cyclic basis](../../claims/Yin_C_A0258_v1.md#central-coefficients-of-the-middle-product) | Only the finite basis of one cyclic rational field over a nonzero power field; no reuse of two-generator coset independence or the later middle-product conclusions. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [Cyclic rational fields](../../ledger/Yin_L_A0002_v1.md#cyclic-rational-functions) | Faithful cyclic evaluation and affiliated invertibility of nonzero cyclic rational functions for infinite-order h, v and z. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v5 actual intersection](../../claims/Yin_C_A0193_v5.md#the-actual-coefficient-field) | Identification of the actual rational intersection, the minimal-index field C_g=F and its conjugation map. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v6 character matrix](../../claims/Yin_C_A0193_v6.md#the-actual-character-excludes-an-invertible-coefficient-matrix) | The actual character and the homogeneous matrix argument, without the later scalar-injectivity hypothesis. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v6 same-label reduction](../../claims/Yin_C_A0193_v6.md#two-simultaneous-fractions-at-the-same-label) | Rank-one coefficient rows, the actual Q_i, right multiplication by Q_1 inverse and the precise scalar Schur residual. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v6 original coordinates](../../claims/Yin_C_A0193_v6.md#return-to-the-original-simultaneous-coordinates) | The coordinate and legal-intersection interface after alpha g=g beta; the old P_0(L) premise is replaced only by the new proved scalar cases. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v6 matrix changes](../../claims/Yin_C_A0193_v6.md#the-allowed-coefficient-orbit-and-the-nonmembership-constraints) | Full GL_2(C_g) action with the sigma-dual second factors, finite h-boundary compensation and unchanged external rank budget. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v6 actual commensuration character](../../claims/Yin_C_A0193_v6.md#nonunimodular-commensuration-supplies-the-character) | Retained availability of an actual character when m differs from the absolute value of n; no removal of that requirement otherwise. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v2 original scope](../../claims/Yin_C_A0193_v2.md#statement) | Original finite-rank equation, individual binomial units and the external three-term budget. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v2 disjointness](../../claims/Yin_C_A0193_v2.md#a-necessary-four-dimensional-configuration) | Necessary complementary endpoint planes under nonmembership and recovery from an actual intersection. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v2 simultaneous bases](../../claims/Yin_C_A0193_v2.md#the-remaining-differences-of-two-subgroup-fractions) | The exact common projection coordinates and simultaneous nonunit-difference constraints. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v1 two terms](../../claims/Yin_C_A0193_v1.md#two-ranks-outside-the-subgroup) | Recovery when a legal transformation removes an external term, with the retained original binomial hypotheses. |
| [Central scalar cases and the exact fixed-pair obstruction](#central-scalar-cases-and-the-exact-fixed-pair-obstruction) | [C193 v4 subgroup correction](../../claims/Yin_C_A0193_v4.md#proof-of-the-coefficient-change) | The actual complex-tensor correction, finite h-boundaries and bounded original witness reconstruction. |
