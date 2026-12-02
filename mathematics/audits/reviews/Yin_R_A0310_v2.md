---
author: Yin
---
# Independent review of complex strong Atiyah for the Laurent control group

## Review context

Review performed at 2026-12-02T08:47 UTC for Yin by a separately assigned proof-review agent.
The fixed object is [L87 v2](../../ledger/Yin_L_A0087_v2.md), dated 2 December 2026 in its scope section and inspected from the working copy based on commit fa61e3d4a7294782a1fc0eda73785a3de9d8236b.
The review covers its complete statement, coefficient construction, whole-group embedding, source application, regular-action conventions and final comparison.
The reviewer did not participate in developing this calibration and received no development conversation, author explanation or previous conclusion about its new argument.
No development draft or strategy summary was read.

The same reviewer's [R310 v1 finding](Yin_R_A0310_v1.md#whole-finding) is reused only for the exact four Laurent matrices, their inverse formulas and basepoint, and the explicit represented-quotient comparison.
The new coefficient embedding, fixed transcendental evaluation and all regular-rank deductions were checked independently.
The [C377 v5 congruence-group lemma](../../claims/Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime) was read and checked at \(p=5\), with the corresponding part of [R304 v5](Yin_R_A0304_v5.md#general-prime-finding).
No graph-of-groups, free-embedding, pullback or marked-limit conclusion of that Claim is used.

The retained [JZ19 journal original](../../literature/pdf/JZ19.pdf), printed pp. 467--468 / PDF pp. 4--5, was read directly for the source theorem, subgroup inheritance and rank conventions.
The relevant source-unit statements, its stated corrections and its proof-inspection limits were consulted.
This review accepts the precise established corollary at that scope and does not newly audit all of JZ19 or its FL06 foundation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Result and scope](../../ledger/Yin_L_A0087_v2.md#scope) | One faithful whole-group embedding, every finite complex rectangular matrix, the domain consequence and the one-group limitation. |
| [Whole finding](#whole-finding) | [Exact inputs](../../ledger/Yin_L_A0087_v2.md#inputs) | Actual v1 group, the precise K5 lemma and the external journal theorem with its conventions. |
| [Whole finding](#whole-finding) | [Coefficient embedding](../../ledger/Yin_L_A0087_v2.md#coefficient-embedding) | Root lifting, field injection, one transcendental point and injectivity on the entire Laurent ring. |
| [Whole finding](#whole-finding) | [Whole-group embedding](../../ledger/Yin_L_A0087_v2.md#whole-group-embedding) | Integrality of all words and inverses, reduction at the basepoint, simultaneous injectivity and the involution boundary. |
| [Whole finding](#whole-finding) | [Regular ranks](../../ledger/Yin_L_A0087_v2.md#regular-ranks) | Exact external application, subgroup and abstract group-algebra transport, left/right actions, trace normalization and domain deduction. |
| [Whole finding](#whole-finding) | [Quotient boundary](../../ledger/Yin_L_A0087_v2.md#quotient-boundary) | Continued noninjectivity of the represented algebra map and the precise strengthened calibration. |
| [Whole finding](#whole-finding) | [v1 actual group](../../ledger/Yin_L_A0087_v1.md#unitary-enlargement) | The four specific Laurent matrices, their inverses, generated actual group and common identity value at minus one. |
| [Whole finding](#whole-finding) | [v1 quotient comparison](../../ledger/Yin_L_A0087_v1.md#group-algebra-gap) | Reuse of the nonzero linear kernel, trace discrepancy and nonzero lifted-square coefficient. |
| [Whole finding](#whole-finding) | [Earlier independent finding](Yin_R_A0310_v1.md#whole-finding) | Only the preceding v1 construction and comparison; no prior coverage of this 5-adic calibration. |
| [Whole finding](#whole-finding) | [Congruence group](../../claims/Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime) | Exactly K5 equals I plus 5M2(Z5), with torsion-freeness, compactness, analyticity and pro-5 structure. |
| [Whole finding](#whole-finding) | [Congruence-group review](Yin_R_A0304_v5.md#general-prime-finding) | Reuse restricted to the preceding exact group lemma, whose proof is also checked here at five. |
| [Whole finding](#whole-finding) | [JZ19 corollary interface](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Journal Corollary 1.2(4), p. 468, and same-lcm subgroup inheritance, with the discrete convention on p. 467 and the actual source-proof limits. |
| [Whole finding](#whole-finding) | [JZ19 rank conventions](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Right multiplication on row vectors, arbitrary finite complex matrices, noncountable groups and unnormalized trace only. |
| [Whole finding](#whole-finding) | [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) | Matching the left-column kernel dimension and full complex matrix scope for this one group, not completing the all-group assertion. |
| [Whole finding](#whole-finding) | [A0002 contract](../../tasks/Yin_T_A0002_v1.md#contract) | Exact scalar domain consequence and preservation of the original all-torsion-free-groups question. |

## Whole finding

The complete calibration is supported.
No gap was found in the single faithful 5-adic embedding or in the passage from the exact published group-class theorem to all complex regular ranks and the domain property for \(\Gamma\).
The argument uses the actual Laurent matrix group from v1 and retains its separate represented quotient.
It proves the indicated one-group cases of A0001 and A0002 without changing either Task's universal contract.

### One coefficient field embedding

The integer \(\iota_1=2\) satisfies \(5\mid\iota_1^2+1\).
At step \(n\), \(2\iota_n\equiv4\pmod5\) is invertible, so the stated residue equation has exactly one solution \(c_n\) modulo five.
The expansion
\[
 \iota_{n+1}^2+1
 =\iota_n^2+1+2\iota_n5^nc_n+5^{2n}c_n^2
\]
is divisible by \(5^{n+1}\), since \(2n\ge n+1\) for \(n\ge1\).
The coherent residues are Cauchy in \(\mathbb Z_5\), and continuity gives a limit \(\iota\) with square \(-1\) and residue two.

Irreducibility of \(x^2+1\) over \(\mathbb Q\) identifies \(\mathbb Q(i)\) with a field quotient.
Evaluation at \(\iota\) is a nonzero unital homomorphism from that field, hence injective.
Its image \(\mathbb Q(\iota)\) is countable.
The set of its algebraic elements in \(\mathbb Q_5\) is a countable union of finite root sets.
The ball \(-1+5\mathbb Z_5\) is uncountable, so it contains a point transcendental over this image field.
Every point of that ball is a unit.
The construction therefore legitimately selects a single \(w\) before considering any group word or complex matrix.

For any nonzero Laurent polynomial, clearing negative powers gives a nonzero ordinary polynomial over \(\mathbb Q(i)\).
The coefficient injection keeps that polynomial nonzero over \(\mathbb Q(\iota)\), and transcendence keeps its value at \(w\) nonzero.
Multiplication by a power of the unit \(w\) reflects this back to the original Laurent polynomial.
This proves injectivity on the entire Laurent ring with the same choices, not a family of finite-word separation statements.

### Integrality, inverses and the complete group

All entries of the four matrices lie in \(\mathcal O[z,z^{-1}]\), where \(\mathcal O=\mathbb Z[i,1/2]\).
The v1 inverse identity \(U_\zeta^{-1}=U_\zeta^*\) stays within this ring because coefficient conjugation preserves \(\mathcal O\) and \(z^{-1}\) is present.
Finite products therefore put every group word, including negative powers, in the same coefficient ring.
The coefficient map sends \(\mathcal O\) into \(\mathbb Z_5\), since \(\iota\) is integral and two is a unit; both \(w\) and \(w^{-1}\) are integral as well.
This verifies integrality for the whole group.

Reduction of this map modulo five sends \(z\) to \(-1\) and \(i\) to two.
The original identity \(U_\zeta(-1)=I_2\) holds in the Laurent coefficient ring before reduction, and the same is true of its inverse.
Thus every evaluated group word is congruent to \(I_2\), giving one homomorphism into \(K_5\).
Distinct actual Laurent matrices have at least one nonzero entry in their difference; the Laurent injection preserves that entry.
Hence this entire-group homomorphism is faithful.

The star operation is used here to supply inverse matrices, not to put a complex star operation on \(\mathbb Q_5\).
Only \(\mathbb Q(i)\) is mapped into \(\mathbb Q_5\).
The proof neither embeds the complex coefficient field there nor transfers analytic ranks by coefficient specialization.

### The precise congruence group and external theorem

At five, the cited group lemma uses depth one.
Products preserve \(I+5M_2(\mathbb Z_5)\), and the geometric inverse series converges entrywise.
It is a compact open matrix ball in \(\mathrm{GL}_2(\mathbb Q_5)\), with analytic group operations.
The filtration \(I+5^jM_2(\mathbb Z_5)\), \(j\ge1\), has normal layers with additive quotient \(M_2(\mathbb F_5)\), because the product error has depth at least \(j+1\).
Its finite 5-group quotients separate points and give the compact inverse-limit structure, proving that it is pro-5.

For \(g=I+5^jC\ne I\), with some entry of \(C\) a unit, the leading term of \(g^5-I\) has valuation \(j+1\).
Every other term has valuation at least \(j+2\): the middle binomial coefficients are divisible by five, and \(5j\ge j+2\).
The leading matrix stays nonzero modulo five after division.
For an exponent prime to five, the leading valuation is \(j\), with all higher terms of greater valuation.
Iteration yields \(v_5(g^{5^rm}-I)=j+r\) for \(5\nmid m\), excluding finite order.
This directly checks every property of \(K_5\) used by L87 v2, independently of the unused graph construction.

The original JZ19 journal page 468 states Corollary 1.2(4) for torsion-free \(p\)-adic analytic pro-\(p\) groups and gives complex strong Atiyah.
The same page states inheritance for subgroups having the same least common multiple of finite-subgroup orders.
Page 467 defines the rank for arbitrary complex rectangular matrices by right multiplication on rows and explicitly includes noncountable groups through finite-support subgroups.
Thus the corollary applies to the whole \(K_5\) regarded as a discrete group.
It does not use a von Neumann algebra of the compact group with its compact Haar measure.

The image \(H=\eta(\Gamma)\) is a torsion-free subgroup, so both relevant least common multiples are one.
No closedness of \(H\) in the compact topology is required by the subgroup statement.
The exact corollary and inheritance statement are accepted published inputs after these source and hypothesis checks.
The source unit's corrections, the stated local completion of its weak-injectivity step and its external-foundation limits remain at their recorded scope.
This review does not newly re-prove the FL06 input or re-audit the full coefficient-change paper, and uses no marked-group limit corollary.

### Arbitrary complex coefficients and the regular actions

The map \(\eta:\Gamma\to H\) is an abstract group isomorphism onto its image.
It therefore induces a bijection of group bases, extended with unchanged complex coefficients to an isomorphism \(\mathbb C[\Gamma]\to\mathbb C[H]\).
The corresponding unitary of regular Hilbert spaces sends \(\delta_g\) to \(\delta_{\eta(g)}\), preserving the identity vector and the canonical trace.
No complex linear combination is being interpreted as a numerical \(2\times2\) matrix over \(\mathbb Q_5\).
Consequently the published complex-coefficient assertion covers every later finite rectangular matrix, without any restriction to \(\mathbb Q(i)\) coefficients.

For the left-column convention, on finitely supported vectors the componentwise antiunitary satisfies
\[
 J_m(M\xi)=(J_n\xi)M^*.
\]
This follows term by term from \((a b)^*=b^*a^*\); boundedness extends it to all vectors.
It identifies the kernel projection for left \(M\) with that for right \(M^*\).
The identity-coordinate vectors are fixed by \(J_n\), and diagonal entries of an orthogonal projection in those vectors are real, so conjugation by \(J_n\) preserves the sum of canonical diagonal traces.

The source rank of the \(n\times m\) matrix \(M^*\) is \(n\) minus the dimension of this right kernel.
Its integrality therefore gives the left kernel dimension in \(\{0,\ldots,n\}\).
The trace is the unnormalized \(n\)-fold sum, exactly matching (3) and A0001.
There is no matrix-size rescaling or stronger uniformity assertion hidden in this conversion.

For a nonzero scalar \(A\), the kernel projection has trace zero or one.
Trace one would force it to be the identity by faithfulness, making the operator vanish, although its value on \(\delta_1\) is the nonzero coefficient vector \(A\).
Thus the projection has trace zero and is zero by faithfulness.
If \(AB=0\), the finite vector associated with \(B\) lies in this zero kernel, proving \(B=0\).
This establishes the scalar domain consequence.

### Meaning of the new calibration

The new embedding does not change the original represented quotient \(\rho:\mathbb C[\Gamma]\to\mathcal S\).
Its nonzero linear relation still evaluates to zero as a matrix relation after any coefficient homomorphism.
The v1 calculation of the coefficient \(1/4\) in \(X^2\) and the canonical-versus-represented trace discrepancy remain unchanged.
The new result now rules out every nonzero zero-divisor pair in the actual \(\mathbb C[\Gamma]\), rather than only checking that one attempted lift.

The conclusion comes from the abstract group embedding and the external group-class theorem, not from an injective map of the complex group algebra into numerical 5-adic matrices.
It is a result for this particular actual group.
It neither resolves the universal A0001 or A0002 contracts nor changes the valid prime-algebra controls of v1, and it asserts no new trace or projective-class statement for an inverse closure.
