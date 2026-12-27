---
author: Yin
---

# Kernel projections and descent through abelian denominators

## Finding

At 2026-12-27T06:59 UTC I independently reviewed the full statement and argument of [C2041 v1](../../claims/Yin_C_A2041_v1.md#decision-initial), dated 2026-12-27T06:54 UTC, for Yin.
I was the separate Codex reviewer and had no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the mathematical inputs before checking the selected dependency decisions and their review coverage.
I used no development discussions, drafts, strategy records, author defenses or prior verdict on C2041.

**The argument proves all three assertions at their stated scopes.**
In particular, the polynomial construction needs only the indicated inverses for its formal lift.
Condition (3) gives surjectivity on projective classes, while (4) permits the general lift from (1) to keep the specified denominator list.
The argument leaves open integrality for arbitrary denominators and does not resolve A0001.

### Detecting the intersections

The finitely many representatives and subgroup generators lie in a countable subgroup.
Every inclusion used here preserves and reflects zero for affiliated operators, since restriction of the regular representation to the subgroup is a sum of copies indexed by right cosets, preserving supports and the trace at the identity.
This also gives the subgroup inclusions of C1934 in the lamp extensions.
A nonzero Laurent polynomial has Haar-null zero set by induction on the number of variables and the one-variable root bound, so its affiliated inverse exists in each copy.

Each right lamp commutes with the corresponding subgroup and its fractions.
Translation by the representative takes that lamp to the left lamp, so the associated difference kills the whole summand.
The different families commute on both sides.
After translation by \(g_i^{-1}\), the two sites for \(j\) lie in the same \(H\)-orbit exactly for \(j\in J\), and their relative position in that orbit is \(h_j E_j\).
This gives (5) with the stated left and right factors.

For (5) with \(n\) expanded terms the group-ring border has diagonal pivot \(b I_n\) and Schur complement the negative of the sum.
The pivot has rank \(n\) before and after the assignment because the canonical crossed product trace restricts to the regular trace of \(H\).
Invertible row and column operations on affiliated modules therefore give rank \(n\) before specialization and at least \(n\) afterwards.
The cyclic sites form a countable complete graph on which \(H\) acts by permutations.
On a common orbit the stabilizer of the base site is \(E_j\), so the character assignment is well defined and covariant.
On disjoint orbits the two constants are invariant, and all assigned unitaries commute in a finite tracial algebra.
C1905 (4) gives specialized rank at most original rank, as division by the negative logarithm reverses the comparison for nullities.
Thus the specialized Schur complement vanishes without any extension of the specialization to arbitrary affiliated elements.

The covariance convention gives \(v_j h v_j^{-1}=\chi_j(h)^{-1}h\).
Consequently the multiplier on the coefficient of \(h\) in (6) is
\[
                     \prod_{j\in J}(1-\chi_j(h_jh^{-1}))
\]
after removing the nonzero factors \(2\) for the disjoint orbits.
Characters of \(H/E_j\) separate elements even on its finite cyclic factors, and each choice is independent of the others.
Outside the union of the specified cosets the product can therefore be made nonzero.
The empty product forces \(f_i=0\) when there are no intersections.

The series field requires a two-sided order only on \(H\).
Character multiplication acts diagonally there since each convolution coefficient is a finite sum.
Restriction of a series to a part preserves the support condition.
In C1419 the compatible retractions on the intersection family agree on each translated piece by linearity over the corresponding smaller field.
Clearing a common denominator then gives the extension to the fraction span.
Applying the retraction on \(H\) to the partition of \(f_i\) gives (7), even when one \(E_j=H\).
No support assertion about the retracted series is necessary.
Since \(g_i h_j=g_j s_j\) with \(s_j\in H_j\), the transferred coefficient \(s_j f_{ij}\) belongs to \(K_{H_j}\).
This reduces the number of summands, with all transfers valid in the formal ring by uniqueness of the common inverses.
The involution exists by the universal property since each denominator family is closed under adjoints, and exchanges the two coset conventions.

### The restricted inversions and the two projections

After collection, meeting cosets must have distinct denominator indices.
For a prime divisor \(d\) of a reduced denominator we have \(d\mid p_i\) in the Laurent unique factorization domain.
If its support lies in a coset of \(F_j\), translating gives a nonunit in \(R_{F_j}\) dividing every complementary coefficient of \(p_i\), contrary to (4).
For a nonempty subset of \(J\), if a twisted denominator factor is associated to \(d\), their finite supports determine the translating monomial uniquely by torsion-freeness.
For any chosen \(j\) in the subset there are two matched exponents whose quotient survives in \(H/F_j\).
Fixing the other characters, association forces the value of the remaining character on this quotient, a Haar-null constraint since \(H/F_j\) is free abelian.
There are finitely many matches to exclude.
At such a simultaneous choice all nonempty-subset terms are regular in \((R_H)_{(d)}\), while the empty-subset term has negative valuation, contradicting (6).
Thus the collected terms are polynomials, with those identities valid in their own localizations.
Taking adjoints back uses selfadjointness of the selected \(p_i\).

The entries of \(CAA^*-A^*\) are finite sums of the allowed type by right multiplication over \(R\).
The resulting formal relation gives \(PA^*=0\), hence \(PP^*=P\), which by adjunction forces \(P=P^*\) and then \(P^2=P\).
After evaluation \(AP=0\) and \(P\) fixes the kernel, giving precisely its orthogonal projection.
The relative inverse satisfies (1) since \(A^\dagger A\) is the initial support of \(A\).

For C2037 the count (6) supplies the finite tree, and formal polynomial independence forces \(d\ge M-1\ge1\).
The retained coefficient rows have at most \(bk^2\) coordinates.
Clearing their dependence gives the group-ring identity (8) there, with nonzero polynomial by the scalar minor witnessing independence.
At zero shift each node needs only left division by \(h_r\).
At substitution depth \(m+r\), a surviving \(W\) has at least \(m+r\) right powers of \(X\).
Every child error at that requested power is still killed on the right by \(X^{ad}\) after further left multiplication and additional right powers of \(X\).
Thus the error for \(B_p\) is killed by \(X^{ad+r}\), including \(r=u\) and the leaf case.
At the root \(m=N\) gives \(CB^2=B\) for \(B=X^N\).
Its adjoint gives \(B^2 C^*=B\), whence \(CB=CB^2 C^*=BC^*\) and \((CB)^2=CB^2C^*=CB\).
It fixes the image of \(B\) and kills its kernel.
Spectral calculus identifies the latter with \(\ker A\).
Divisors of an inverted product of commuting factors are invertible, also after conjugation, which verifies the stated ways of covering the finite inversions.

### Descent and the converse on the heart

Tensoring the line resolutions over the field and untwisting the diagonal action gives the finite projective dimension bound for all modules over each \(R_H\).
Noetherianity then gives finite projective resolutions with finite terms for finitely generated modules.
The condition of annihilation by some power survives subquotients and extensions, with exponents added for extensions.
Consequently truncations stay perfect and give a bounded \(t\)-structure on the thick subcategory.
The power cones are generated by the first cone by composition triangles.
For a fixed power, taking the cone of its central action is exact in the perfect object, and an annihilated module splits off that cone since the action is zero there.
Truncation now proves generation.
Induction is exact by subgroup freeness and takes the generating cones to the required cones on \(R\).

By adjunction the orbit of \(gH_j\) contributes the target \(R_H\otimes_{R_E}W=Z[T]\).
The action of \(D\) on \(Z\) uses the two tensor factors, so no additional commutation in \(G\) is implicit.
Modulo the coefficient ideal in \(D\), (3) makes \(1\otimes q\) a unit.
Since its \(b\)-th power kills \(Z\), the common annihilator in \(Z\) of all \(a_t\) is zero.
If \(p_i v=0\) with \(v\ne0\) of minimal support, the top product label forces the leading coefficient of \(p_i\) to kill the leading coefficient of \(v\).
Multiplying \(v\) by that scalar gives a shorter vector killed by the original \(p_i\), hence zero.
Deleting that leading term and continuing forces every coefficient of \(v\) into the common annihilator.
This works also for trivial \(T\).
Thus the tested targets admit no maps from \(p_i\)-power torsion.
The identity double coset gives exactly the original maps, including for infinite ambient groups since the projections to individual summands separate points.

If (3) fails, \(F/E\) is finite by saturation in a finite rank lattice.
The nonzero quotient \(W\) in the proof is therefore finite over \(R_L\) and belongs to the transported heart since \(qW=0\).
In the direct sum indexed by \(F/E\), the identity component of \(z\) is \(\overline 1\ne0\).
Balancing over \(R_E\) permits reindexing multiplication by \(f_0\in F\) on the first factor to multiplication by \(f_0\) on \(\overline 1\) in the second.
Thus all \(a_t\) kill \(z\) and the extra map from \(R_H/(p_i)\) is nonzero.
This proves necessity for full faithfulness on this heart only.

For the enlarged \(B_i\) the stated ring hypotheses and centrality give the same resolution, cone and truncation arguments.
Restricting the extra double coset to \(H_i\) gives stabilizers \(H_i\cap bgB_jg^{-1}b^{-1}\) for \(b\in B_i\).
The representative \(bg\) remains among the tested ones, and the stronger coefficient ideal condition works on any fiber.
Thus the injectivity argument applies to every orbit.

In both versions the source and target are essentially small, stable and idempotent complete.
The mapping spaces on the source heart and between its induced modules are discrete by vanishing of negative Ext.
The Hom calculation therefore gives full faithfulness there.
The image includes all shifts of the generating cones, so finite colimits and retracts suffice.
I checked and accept Burklund and Levy, arXiv v1, Theorem 1.3 on p. 2, with the conventions on p. 4 and Definition 3.4 and Remark 3.7 on p. 8, at statement and applicability depth.
This gives \(K_{-1}(\mathcal T)=0\).
In C424 (2) the opposite endomorphism ring of the quotient generator receives \(S\).
Splitting idempotents gives the map from \(K_0(S)\) into the group of the completed quotient, with scalar extension as a left inverse.
It agrees with the quotient map on classes from \(R\), so exactness gives the asserted cokernel injection and hence (2).
No stable flatness, faithful evaluation or control of positive Ext is required.
For the empty list the map is the identity.

### Trace, examples and sources

Taking adjoints of rows converts the left projective represented by \(e\) to the right image of \(e^*\).
Isomorphisms of such images over \(U\) identify their support projections up to equivalence by polar decomposition, and direct sums add their traces.
For an algebraic \(e\), its adjoint and the range projection \(Q\) satisfy \(Qe^*=e^*\) and \(e^*Q=Q\), so cyclicity identifies their summed traces.
I checked the [trace convention](../../literature/pdf/Ope26g.pdf#page=2), [Corollary 1.2(i)](../../literature/pdf/Ope26g.pdf#page=3) and [equation (10.1)](../../literature/pdf/Ope26g.pdf#page=30) in the September 2026 preprint.
I accept Theorem 1.1 at the independent scope of R308.
For torsion-free \(G\) only the identity class survives, and summing the finitely many coefficients gives the trace of the augmented idempotent, an integer.
This works on differences of algebraic classes and hence, by (2), after evaluation from \(S\).
For the lifted kernel projection the rank is its complementary trace in width \(k\).

Changing a section of \(H/F\) multiplies the coefficients by units.
In rank one a common root would give a common linear divisor and hence a binomial divisor of \(p_i\).
In the example a reduced word outside the cyclic free factor conjugates it to a subgroup meeting it trivially, leaving exactly the central \(z\)-factor in the intersection.
Subtracting \((1+z^{-1})(1+z)\) from the constant coefficient gives \(1\).
In the quotient by \(1+z+x\), the orders at \(0\) and \(-1\) of \(z^a(-1-z)^b\) are \(a,b\), excluding every nonzero binomial of the indicated form.
A single central cyclic nonunit instead gives the same proper ideal on both sides of (3).

For the six project inputs in binding order I checked the indicated mathematical passages and the corresponding coverage in [R1901](Yin_R_A1901_v1.md#finding), [R1869](Yin_R_A1869_v1.md#finding), [R1375](Yin_R_A1375_v1.md#finding), [R2004](Yin_R_A2004_v1.md#finding), [R366](Yin_R_A0366_v1.md#formal-vertex-localization) and [R606](Yin_R_A0606_v1.md#finding).
I used the [recorded series foundation](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) and the localization sequence at the scope checked in R366.
I did not re-audit the original proofs of those inputs, the Burklund–Levy theorem or the support theorem.
For attribution, the minimal-support argument above is the module case of McCoy's theorem.
I checked [Peyman Nasehpour, arXiv:1702.00810v2, Theorem 1.1 and proof, p. 4](https://arxiv.org/pdf/1702.00810v2#page=4) with commutative ring \(R_F\), module \(Z\) and cancellative torsion-free commutative monoid \(T\).
C2041 supplies the proof locally.
With that attribution I found no unresolved source issue at the uses reviewed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2041 v1](../../claims/Yin_C_A2041_v1.md#decision-initial) | Fixed proposal of 2026-12-27T06:54 UTC and its input selection. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2041_v1.md#statement) | All three parts, the two distinct denominator tests, their quantifiers, the polynomial hypotheses and the empty list. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2041_v1.md#argument) | Whole argument including (5)–(8), formal inversions, the converse on the heart, enlargement, the trace and examples. |
| [Finding](#finding) | [C1934 v1](../../claims/Yin_C_A1934_v1.md#decision-reviewed-two-directions) | Actual subgroup inclusions and the independent difference construction, with the cyclic variant checked here. |
| [Finding](#finding) | [C1905 v1](../../claims/Yin_C_A1905_v1.md#decision-reviewed-orbit-logarithms) | Inequality (4) and its rank direction on the finite border under covariant commuting substitutions. |
| [Finding](#finding) | [C1419 v1](../../claims/Yin_C_A1419_v1.md#decision-reviewed-coset-expansions) | Ordered expansion and compatible linear retractions inside a single free abelian group. |
| [Finding](#finding) | [C2037 v1](../../claims/Yin_C_A2037_v1.md#decision-reviewed-finite-polynomial-test) | Exact test (1), count (6), cleared recursion (8) and exponent in (9) at zero shift. |
| [Finding](#finding) | [C424 v1](../../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | Cokernel injection (2) for the universal localization with left modules. |
| [Finding](#finding) | [C656 v1](../../claims/Yin_C_A0656_v1.md#decision-reviewed-formal-localizations) | Induced categories, double cosets and generation for the vanishing argument, with the new tests checked here. |
| [Finding](#finding) | [BL23, p. 2](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Theorem 1.3, the bounded source, generation, full faithfulness on the heart and vanishing of the first negative group. |
| [Finding](#finding) | [Ope26g U001](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i) and the trace convention applied to an algebraic adjoint idempotent on a torsion-free group. |
| [Finding](#finding) | [R308](Yin_R_A0308_v1.md#support-theorem) | Independent coverage of the support theorem in the September preprint, with the trace deduction checked separately here. |
| [Finding](#finding) | [BL23, p. 8](../../literature/pdf/BL23--arxiv-v1.pdf#page=8) | Supporting interpretation of generation by finite colimits and retracts in Definition 3.4 and Remark 3.7. |
| [Finding](#finding) | [Nasehpour, Theorem 1.1](../../literature/pdf/Nas21--arxiv-v2.pdf#page=4) | Attribution for the Laurent module annihilator argument proved in the claim. |
