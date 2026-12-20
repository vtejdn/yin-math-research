---
author: Yin
---

# Minimality and exact coefficient matching for complex lifts of a tracial rank

## Finding

At 2026-12-20T22:01 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A1042_v1.md#statement) and [argument](../../claims/Yin_C_A1042_v1.md#argument) of [C1042 v1 registered at 2026-12-20T21:56 UTC](../../claims/Yin_C_A1042_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, its mathematical inputs, the applicable rules and the human scope, with the Task contracts below available for comparison.
I received no development discussion, author defense or prior finding on C1042.
I checked the inputs directly, including C1041 while its initial decision was open, then compared the reviews of the dependencies after forming my findings.

**Mathematical conclusion.**
The argument proves parts 1–4 and the ICC application.
I found no missing inference.
Minimality is in the fiber \(\mathcal L\) over the prescribed rank of \(R\).
Extremality of the orbit points holds in the full rank space on \(T\).

### The restriction map and the two faces

C1024 applies with initial subring \(R\) and its rational coefficients.
Completeness in the affiliated ring and continuity of relative inversion give a complete regular \(E\).
The nonzero scalars in \(E\) have their inverses there, so the center hypothesis supplies the field center needed for simplicity.
For a generating subring in a factor, the bounded transforms \((I+z^*z)^{-1}\) and \(z(I+z^*z)^{-1}\) of a central \(z\) commute with the generators and are scalar.
The first is injective, so \(z\) is scalar too.
C1023 at \(F/F\) gives uniqueness of the normalized rank on \(E\).

The actual closure \(D\) is generated as a star-regular ring by \(R\), so JZ19 gives an epimorphism \(R\to D\).
In C1040 the next inclusion \(D\to E\) has dense image by definition.
Use the base field \(\mathbb Q\), the second algebra \(\mathbb C\) and the canonical tensor maps.
Every normalized rank on \(S\) restricts to \(r\) on \(E\).
The subtracted rank in C1040 (3) is fixed on the whole fiber, and the approximation of \(E\)-entries by \(D\)-entries is uniform over this fiber.
This verifies order reflection as well as the affine homeomorphism, even if the multiplication map into the affiliated ring has a kernel.

For a nontrivial convex decomposition of \(r|_R\), the face and injectivity in C1040 give a decomposition of \(r|_D\).
Each component \(u\) of weight \(a>0\) satisfies
\[
 |u(V)-u(W)|\le u(V-W)\le a^{-1}r(V-W)
 \le a^{-1}\sum_{h,l}r(V_{hl}-W_{hl}).
\]
Thus all matrix values extend uniquely to \(E\).
Finite products are continuous in the rank metric by telescoping and the product bounds, so every rank axiom passes to the limit.
Uniqueness on \(E\) forces the decomposition to be trivial.
The inverse image of the resulting closed singleton face under restriction from \(T\) is precisely \(\mathcal L\).

The first tensor factor of \(B\) makes it a nonzero commutative \(F\)-algebra, and \(e\otimes(f\otimes z)\mapsto ef\otimes z\) identifies \(E\otimes_F B\) with \(S\).
C1034 therefore gives (1), the closed face defined by the square identities and the affine identification with regular probabilities.
Its splitting by central powers also gives a unit mass for each extreme rank outside that face.
The restriction is injective on ranks, so distinct prime patterns on \(B\) still give distinct ranks on \(T\).

On \(B\) the twisted multiplication map takes \(\sum_i f_i\otimes z_i\) to \(\gamma^{-1}(\sum_i\gamma(f_i)z_i)\).
This checks the inverse in the orbit convention.
The evaluation inside the parentheses is onto by the second scalar factor.
Its kernel is maximal, and the zero and unit scalar ranks force the residue rank by C1034.
The two successive face inclusions preserve extremality.
If \(\eta\le r^\gamma\), the lower rank \(P\eta\) satisfies the square identities.
C1035 gives a coupling with first marginal \(\delta_{\mathfrak m_\gamma}\), second marginal \(\mu_\eta\) and inclusion from the first prime into the second almost surely.
Maximality forces equality of the primes, giving \(r^\gamma=P\eta\le\eta\).
This includes the identity automorphism.

### A countable list with arbitrary center

For a fixed matrix on the list let \(\mathfrak q\) be the kernel of \(F[x]\to\kappa(\mathfrak p)\) sending coefficients by \(i\) and the variables to \(j(z)\).
Its fraction field after reduction embeds in \(\kappa(\mathfrak p)\) over \(F\).
The evaluation at \(\gamma^{-1}(z)\) over the actual \(F\) gives the analogous embedding of its own parameter residue field in \(\mathbb C\).
In both cases C1023 identifies the pulled back rank over that parameter field.
C1035 applies to \(E\otimes_F F[x]\) and its Zariski sublevels, including for rectangular matrices.
Each tuple is finite, so the ideal defining each rational sublevel has a finite generating set.
The union of these generators over the list and the rational thresholds uses only countably many coefficients.

For any subfield \(L\subseteq\mathbb C\) with \(|L|<\mathfrak c=|\mathbb C|\), a transcendence basis of \(\mathbb C/L\) has size \(\mathfrak c\).
Indeed an algebraic extension of a field generated over \(L\) by a set \(U\) has cardinality at most \(\max(\aleph_0,|L|,|U|)\).
Thus \(i(F_0)j(k_0)\) embeds over \(i(F_0)\) as stated, and the isomorphism from \(k_0\) to its image extends by matching bases of the same size.
An embedding over the resulting rational function fields extends across their algebraic closures by adjoining roots of transported minimal polynomials.
Its image is algebraically closed and the target algebraic over it, giving surjectivity.
For each chosen equation \(h\) the image under \(\psi\) of its value at \(j(z)\) with coefficients transported by \(i\) is \(h(\gamma^{-1}(z))\).
Injectivity preserves both vanishing and nonvanishing.
No identification of the two scalar copies on \(F_0\cap k_0\) is necessary.
All rational sublevels agree for every matrix on the list, which determines the real ranks exactly.

Finite lists suffice for orbit density in the set of residue ranks, which is compact by C1034.
On any finite clopen partition one point per nonempty part with weight its mass matches the integrals of all functions constant on the parts.
Uniform approximation on common refinements gives density of finite mixtures for continuous tests and hence the closed convex hull assertion.
These closure arguments require no countable neighborhood basis.

### Countable center and the stronger matching assertion

For countable \(R\), finite expressions with relative inverses give countable \(D\).
The disjoint balls about the scalars meet \(D\), proving countability of \(F\).
With \(F\) countable the second factor makes \(B\) countably generated over \(\mathbb C\), independently of the size of \(R\).
C1041 permits this scalar structure together with the first factor \(F\).
I checked its finite restrictions using [C1036](../../claims/Yin_C_A1036_v1.md#atoms-and-components-of-the-rank).
The Noetherian spectra at each finite stage give countably many positive mass nodes covering almost every branch simultaneously.
Compatible embeddings kill the node ideals because their generators use a common countable coefficient field.
The clopen probabilities determine regular couplings, and each fixed clopen involves only finitely many coefficients, giving eventual agreement.
Thus one sequence works for all continuous residue rank tests, even when the spectrum is nonmetrizable.

By C1041 the minimal extreme ranks correspond to the maximal ideals, which are evaluations over the second copy of \(\mathbb C\).
The first copy of \(F\) then maps by an embedding, recoverable from the vanishing of \(f\otimes 1-1\otimes z\).
Each embedding extends to an automorphism by the basis argument above.
Every minimal rank equals its integral rank by (1), so C1035 bounds every minimal rank below \(\rho\) by \(P\rho\).
The sequence of minimal ranks below \(\rho\) in C1041 converges to \(P\rho\) after restriction to \(T\).
This gives (2) for each matrix and gives sequential density by taking \(\rho=P\rho\).
Closedness of the face gives the reverse inclusion.

For (3) the dimension of \(B\) over the second factor is \(\dim_{\mathbb Q}F\).
Each vector of a basis of \(\mathfrak p\) needs only finitely many second coordinates, so \(|k'|\le\max(|k|,\aleph_0)<\mathfrak c\).
There is room to embed \(i(F)j(k')\) over \(j(k')\) since the extension is countably generated.
Only \(\phi i\) on \(F\) must extend to \(\gamma\).
On \(B'=F\otimes_{\mathbb Q} k'\) the evaluation \(f\otimes z\mapsto\gamma(f)z\) is the original residue evaluation followed by \(\phi\).
It kills the chosen basis and hence, by linearity over the second \(\mathbb C\), all of \(\mathfrak p\).
This gives the inequality in the indicated direction by C1035.
Injectivity of \(\phi\) gives \(\mathfrak p\cap B'=\mathfrak m_\gamma\cap B'\).
The fraction field of this common quotient embeds over \(F\) into both residue fields.
C1023 gives equality after restriction to the tensor product of \(E\) with that field, hence on every matrix from \(R\otimes_{\mathbb Q} k\) for the same \(\gamma\).

For extreme \(\rho\), the unit mass gives \(P\rho=s_{\mathfrak p}\le\rho\), so the exact agreement above concerns \(P\rho\).
For integer values the rank group is \(\mathbb Z\) by normalization and remains so by C1040.
Every scalar rank \(t\) of the lift is then zero or one, and the bounds \(2t-1\le\widehat\rho(b^2)\le t\) together with nonnegativity force equality with \(t\).
This gives \(\rho=P\rho\), a residue rank in the extreme case.

### ICC groups and scope

For \(R=\mathbb Q G\) the group basis gives \(T=\mathbb C G\).
In the ICC case a central bounded operator has square summable coefficients constant on conjugacy classes, hence only the identity coefficient can survive.
C1024 gives the center condition and C1025 identifies the scalar intersection on this same group with \(F(G)\).
Countability of \(G\) gives countability of \(R\) for the classification.
Twisting the coefficients uses only ring maps.
The normalization gives nullity \(n-r(V)\) on \(n\) inputs.
This is a result on the rank spectrum in [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
It provides no general integer or denominator bound for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
I make no Task completion assessment.

### Sources and limits

I compared the unchanged coverage of [R982](Yin_R_A0982_v1.md#finding), [R983](Yin_R_A0983_v1.md#finding) and [R984](Yin_R_A0984_v1.md#finding) for field extension, the initial ring and the ICC field, [R993](Yin_R_A0993_v1.md#finding) and [R994](Yin_R_A0994_v1.md#finding) for the measure and order, and [R999](Yin_R_A0999_v1.md#finding) and [R1000](Yin_R_A1000_v1.md#finding) for restriction and minimal ranks.
I checked [JZ19, Proposition 6.1, pp. 491–492](../../literature/pdf/JZ19.pdf#page=28) in the journal edition with \(U=D\).
I checked [Lemma 31.1, p. 63](../../literature/pdf/The26b--algebra-20261002.pdf#page=63) and [Theorem 35.11(1), p. 71](../../literature/pdf/The26b--algebra-20261002.pdf#page=71) in the Stacks Project chapter on commutative algebra, version ed88ff78, for finite generation of the sublevel ideals and the maximal residue fields in C1041.
I also checked [Lemma 9.26.3](../../literature/pdf/The26b/030D--20261220.html#030F) for transcendence bases.
I used the recorded [BS24](../literature/BS24/Yin_U001.md#bs24-u001) and [BHV08](../literature/BHV08/readme.md#regular-probability-measures) inputs at the simplicity and compact probability steps.
I accept these source statements at the indicated scope without a fresh audit of the full external proofs.
I found no unresolved source issue at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1042_v1.md#statement) | All four parts, both cardinality regimes, all simultaneous quantifiers and the ICC application. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1042_v1.md#argument) | Whole proof including both faces, (1)–(3), both field embeddings, the closure statements and integrality implication. |
| [Finding](#finding) | [C1040](../../claims/Yin_C_A1040_v1.md#statement) | Face for the epimorphism, order and homeomorphism for the canonical tensor maps, discrete rank group transfer. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Proposition 6.1 for the actual star-regular closure. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) | Complete regular ring, scalar center in a factor, simplicity and ICC hypothesis. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#statement) | Uniqueness among all normalized ranks over the unchanged center and arbitrary residue field extensions. |
| [Finding](#finding) | [C1034](../../claims/Yin_C_A1034_v1.md#statement) | Integral rank, regular probability, square identities, scalar patterns and both extreme point assertions. |
| [Finding](#finding) | [C1035](../../claims/Yin_C_A1035_v1.md#statement) | Polynomial sublevels, specialization direction, ordered couplings and greatestness below a given rank. |
| [Finding](#finding) | [C1041](../../claims/Yin_C_A1041_v1.md#statement) | Countable generation over the second scalar field, maximal ideals, minimality, the sequence and order reconstruction. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | Identification of the rank field for the original ICC group. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-countably-generated-algebras) | Noetherianity for finite polynomial rings and algebraicity at maximal ideals as used above. |
| [Finding](#finding) | [Transcendence bases](../literature/The26b/readme.md#yin-on-transcendence-degree) | Existence of bases for the two extension arguments. |
