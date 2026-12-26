---
author: Yin
---

# Independent review of finite joins in extensions with amenable quotient

## Finding

At 2026-12-26T03:45 UTC I completed the mathematical review for Yin of the [initial C1900 v1 submission](../../claims/Yin_C_A1900_v1.md#decision-initial) dated 2026-12-26T03:43 UTC.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input and scope without drafts, proposer discussion, defenses or prior verdicts on C1900.
I formed my findings from the statement, argument, relevant Task contracts and mathematical inputs before checking the selected dependency decisions and their review coverage.

**The argument proves all three assertions, the extra root criterion and the stated conditional consequences.**
The obstruction in the second alternative of part 3 concerns coverage in the whole group.
The converse from a root produces a nonfull projection in the indicated subgroup.
Neither an example of failure nor a completion of either Task follows.

### The two multiplication actions and finite systems

For the row \(W=(gx)_{g\in V}\), a projection annihilates \(WW^*\) on the left exactly when it annihilates every entry, by properness in the affiliated matrix algebra.
Thus the support of \(WW^*\) is the stated join.
Full support makes this positive element an affiliated unit, giving a right inverse \(W^*(WW^*)^{-1}\) over the chosen ring.
Conversely a representation of one in \(N_x=\mathbb CG\,xA_G\) gives a finite row with a right inverse after expanding the group coefficients.
This proves (2), even for unbounded \(x\), and gives \(N_y\subseteq N_x\) whenever \(y\in N_x\).
For \(x\in R_G\), its left support belongs to the ring and has the same coverage test as \(x\).

The common multiplier \((1+\sum_q c_qc_q^*)^{-1/2}\) makes all left coefficients bounded and is cancellable in \(U_B\).
The resulting vectors on distinct cosets are orthogonal.
For finite index, the [first column calculation](../../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) works because vanishing of the first column places the first summand under the kernel projection by relative inversion in the ambient matrix ring.
Right translations of that summand span the whole space.
For \(D_B\) a kernel projection for the first Gram pivot annihilates the corresponding column, so injectivity and finiteness give a unit pivot and Schur elimination applies recursively.
For \(R_B\) positive definiteness gives matrix regularity, including rectangles by placing them in an off-diagonal block.
These arguments justify the two finite expansions and the bounded coefficients for bounded inputs.

In the graph of a relative inverse, \(y=a^*z\) places \(y\) on the initial support of \(a\), and \(a^*(ay-v)=0\) then fixes \(y=a^\dagger v\).
The image of the output map on the kernel of the resulting finite system is the range module of \(x\), and setting the output to zero gives its kernel.
This accounts for the difference of the two nullities with summed traces.
For a section without a splitting, the block \(u_{sf}^{-1}gu_f\) still belongs to \(B\).
The projection on the restricted range has trace at most \(|SF_0|\operatorname{rk}_G T\) by compression of the global range projection.
Zero extension of the restricted kernel of \(T_0\) gives trace at most \(|F_0|\nu_G(T_0)\), since every diagonal coset has the same trace by right translation.
Subtracting gives the claimed error term.
The positive difference for a Følner set forces a column with nonzero output, and coset separation preserves this nonvanishing after reinsertion.
This checks the extension of the arguments covered by [R1860](Yin_R_A1860_v1.md#finding) and the matrix input of [R340](Yin_R_A0340_v1.md#whole-finding).

### Minimal support and the central projection

Right translation permutes cosets.
Normalization of the identity coefficient uses only left group multipliers from \(B\) and right factors from \(A_B\).
The new element remains nonzero, so minimality forces its commutators with \(B\) to vanish.
For a nonzero coefficient \(c\), the relation \(bc=c\sigma_q(b)\) makes \(cc^*\) and \(c^*c\) commute with the base unitaries.
Coverage and equality of support traces make \(c\) a unit.
Its positive polar factor commutes with \(M_B\), so conjugation by \(c^{-1}\) on \(A_B\) agrees with the inverse polar unitary's conjugation and preserves relative inverses.
Outerness leaves only the identity term.

The same support argument gives the field \(F\).
Elements commuting with \(B\) commute with \(U_B\) by their polar and spectral decompositions, and the ratio of two invertible homogeneous terms of the same degree in \(P\) belongs to \(F\).
Hence (4) holds.
For \(a=yy^*\), the relation \(a^k f(a)=0\) gives \(s(a)f(a)=0\) by relative inversion in the ambient ring when \(k>0\), and \(f(a)=0\) implies invertibility of \(a\) when \(k=0\).
On \(1-s(a)\) one has \(f(a)=f(0)\) after compression.
The formula for \(s(a)\) therefore has zero constant term with coefficients on the right, keeping it in \(N_x\) even for \(D_G\).

Normality keeps all conjugates in \(P\), and invariance under \(B\) makes the orbit finite.
The support of its sum is central.
Iteration stays on the central complement and stops by linear independence over \(F\) of the nonzero orthogonal projections.
The sum \(z\) supports \(x\) and is dominated by every central support of \(x\) since it belongs to \(N_x\).
A finite expression for \(z\) places it below the corresponding finite join, while centrality gives the opposite inequality.
Zero uses the empty join.
For \(z\ne1\) the complementary central projection annihilates the two-sided ideal generated by \(x\).
For nonzero \(x\) this also supplies a nontrivial central projection, which itself fails coverage.
This proves all equivalences of part 1.

### The two alternatives

Normality of \(B\) preserves the finite orbit condition under conjugation by \(G\).
In a finitely generated subgroup of an FC subgroup with center of index \(k\), a commutator has central \(k\)-th power and the coset determinant kills that power while raising it to the \(k\)-th power.
Thus torsion-freeness suffices for abelianness in [R354's calculation](Yin_R_A0354_v1.md#comparison-of-block-ranks), without any rank denominator.
Powering in \(\Delta\) is injective, so \(h\delta^n h^{-1}=\delta^n\) gives centrality of \(\Delta\) in \(H\).
The extension by \(\Delta\) preserves amenability and also elementary amenability when \(Q\) has it.
I accept KLM88 Theorem 1.4 at the recorded statement scope for the ordinary group ring of torsion-free elementary amenable \(H\) over the field \(\mathbb C\).
I did not re-audit its proof.

The bounded transform of a central base element has square-summable coefficients constant on conjugacy classes, giving \(F\subseteq U_\Delta\).
The polar unitary of \(c_qu_q\) is the polar unitary of \(c_q\) times \(u_q\), so a nonzero Fourier coefficient yields a finite \(B\)-orbit within that coset.
Its orbit sum has an invertible base coefficient by the intertwiner argument, proving (5).
For [right strong primeness](../literature/HL76/readme.md#unaudited-discovery-overview), expanding insulators into group elements preserves the implication from simultaneous annihilation.
For each fixed finite \(V\), a nonzero common kernel projection gives a nonzero group-ring vector in its image by the graph argument with trivial base.
Taking adjoints and replacing \(V\) by \(V^{-1}\) gives exactly the coverage test.
For \(x\in R_H\setminus\{0\}\) the same graph argument supplies a nonzero \(xv\in\mathbb CH\) with smaller or equal left support.
This verifies the quantifiers in the first alternative and its negation.

For a shortest sum \(z\), properness gives some \(za_1^*\ne0\).
Changing one positive weight avoids zero for \(z'\) without changing the support of \(d\).
Since \(d\in\mathbb CH\), both \(dtz'\) and \(z'td\) lie in \(N_x\).
The difference has an expression with at most \(r-1\) terms, so vanishes without any independence assumption on the coefficients.
Taking \(t=1\) first gives \(d^{-1}z'=z'd^{-1}\), and then \(tz'd^{-1}=d^{-1}z't\) gives centrality in \(U_H\).
Coset comparison with \(wd=z'\) now gives (6) since a nonzero coefficient of \(d\) is a Laurent polynomial on a finite torus with null zero set.

Over the finitely generated free abelian subgroup of \(C/L\), the lifted basis gives a direct product with \(L\).
For almost every point of \(\widehat L\) the Laurent polynomial on the other factor either vanishes identically or has null zero set, according as all coefficients vanish or some coefficient survives.
Fubini gives exactly the join of coefficient supports, including rank zero.
Right multiplication by a relative inverse and then a coefficient support keeps that support in \(N_x\).
The \(B\)-orbit is finite because \(B\) fixes \(F\) and each label has finite orbit.
The join lies in \(R_E\cap U_{E\cap L}\), commutes with the generators of \(E\), and cannot be covered in \(G\) by the inclusion of the spaces \(N_y\) above.
The finite generating set in \(L/\Delta\) gives the finite abelian quotient.
If \(Q\) is torsion-free or \(\Delta=1\), then \(L=\Delta\) and coverage in \(B\) rules out this alternative.
In the latter case the commutators of \(B\) with \(H\) lie in the trivial intersection, giving the asserted centralizer.

### Roots and consequences

For finite \(G/B\), an element has finite \(G\)-orbit exactly when it has finite \(B\)-orbit, since the former is a finite union of translates of the latter.
In both applications of (7), the intersection \(K\cap B=\Delta\) identifies \(V\) with a subgroup of \(E/B\).
Fourier support in \(K\) places the bounded coefficients in \(M_\Delta\).
The commuting character twists give finite-valued components, each invariant under \(B\) by uniqueness of the coset expansion.
Thus \(a_1\) is a scalar in \(|V|^{-1}\mathbb Z\), equal to the trace.
A nontrivial projection needs a nonidentity component.
Its \(m\)-th power is nonzero by commutativity of \(M_K\) and belongs to the field \(F\), hence is a nonzero scalar \(\mu^m\).
This gives \(u=\mu a_v^{-1}\) and \(\xi=\mu^{-1}a_v h\), verifying both requirements in (8).
Injective powering on \(K\) excludes \(h^m\in\Delta^m\).

Conversely \(h\) commutes with \(U_\Delta\), so \(\xi\) is central in \(M_J\) with \(\xi^m=1\).
The distinct cosets make all intermediate powers traceless.
This proves (9) with trace \(1/m\), and reading the coefficient at \(h\) gives the reverse rationality implication.
For even \(m\), \(h^{m/2}\) has order two modulo \(\Delta\) and satisfies (8) with \(u^{m/2}\) and exponent two.
No transfer of nonfullness to the ambient group is needed.

A nonconstant projection in \(M_K\) has a nonzero Fourier coefficient at a nonidentity label commuting with it.
This label has infinite order, and the projection already lies in the actual regular closure, so [R645](Yin_R_A0645_v1.md#finding) applies to the torsion-free class.
On \([2^{-j},2^{1-j}]\) the integral of the positive singular count against \(ds/s\) is at least \(c\log(2)/j\) for the same injective Gram matrix at every \(j\).
The positive logarithm is bounded on its spectrum.
This verifies the conditional divergence in [A0006](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) with the summed matrix trace.
For the two exclusions, \(u\) belongs to the rank closure on \(B\) intersected with \(U_\Delta\).
[R662](Yin_R_A0662_v1.md#finding) excludes the root under the single-group bound.
Under failure of relative property (T) for every indicated cyclic pair, [R1330](Yin_R_A1330_v1.md#finding) makes the algebraic \(u\) a fraction \(P/Q'\).
The least monomials of \(P^m=h^m(Q')^m\) force \(h^m\in\Delta^m\), again impossible.

For [A0003](../../tasks/Yin_T_A0003_v3.md#contract), [R1861](Yin_R_A1861_v1.md#finding) supplies sufficiency for recovery when both symbols are full and necessity for the specified block operations alone.
[R165](Yin_R_A0165_v1.md#group-algebra-criterion) is a self-review.
I checked the needed implication independently.
A finite regular expression for \(p_0\) restricts to a finitely generated torsion-free subgroup, and division closure there embeds in \(D_J\).
Over its group algebra the [epic regular closure](../literature/JZ19/Yin_U001.md#epic-rank-linearization) gives \(p_0\otimes1=1\otimes p_0\) after balancing.
Telescoping words expresses the unbalanced difference as a finite sum of generator relations.
Clearing the first factors on the left and the second on the right gives \(a\otimes t-s\otimes b\) with the same fractions as in the contract.
The negatives of the corresponding finite-rank operators give the required commutator sign \(sP_e b-aP_e t\).
Thus the nonrational case would contradict deletion.
The [half-circle comparison](../../ledger/Yin_L_A0093_v1.md#canonical-torsion-free-trace-alone-does-not-give-finite-conjugate-coverage) is consistent with the proof since the elementary amenable wreath group has a domain group ring and the finite translates leave positive complementary trace.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1900 v1 statement](../../claims/Yin_C_A1900_v1.md#statement) | Both rings, coverage, all three assertions, the two alternatives and their consequences. |
| [Finding](#finding) | [C1900 v1 argument](../../claims/Yin_C_A1900_v1.md#argument) | Whole proof including (1)–(9), the converse, both exclusions and both Task applications. |
| [Finding](#finding) | [C1896 v1](../../claims/Yin_C_A1896_v1.md#decision-reviewed-compressions) | Coset separation, finite graph systems and compression bounds for a section, Gram inversion and minimal support with restricted left multipliers. |
| [Finding](#finding) | [C398 v1](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Matrix regularity and rectangular relative inverses for the actual regular closure. |
| [Finding](#finding) | [C412 v1](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Determinant at finite index over the center and torsion of commutators. |
| [Finding](#finding) | [KLM88](../literature/KLM88/Yin_U001.md#klm88-u001) | Accepted Theorem 1.4 for an ordinary complex group ring of a torsion-free elementary amenable group. |
| [Finding](#finding) | [C694 v1](../../claims/Yin_C_A0694_v1.md#decision-reviewed-cyclic-trace-divergence) | Nonzero commuting cyclic pairing and the rate on one injective integral Gram matrix over a possibly different finitely generated torsion-free group. |
| [Finding](#finding) | [C711 v1](../../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope) | Part 3 for the abelian subgroup of the base under the single-group determinant bound. |
| [Finding](#finding) | [C1374 v1](../../claims/Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Algebraic intersection in (2) under the entire family of cyclic hypotheses in (1). |
| [Finding](#finding) | [C1897 v1](../../claims/Yin_C_A1897_v1.md#decision-reviewed-full-symbols) | Necessity for the specified block operations and sufficiency of complementary fullness for the two-run projections. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular membership implies existence of the unrestricted finite-rank certificate for the chosen finitely generated subgroup. |
