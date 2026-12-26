---
author: Yin
---

# Rational kernels in projections and transfer of the ideal at maximal points

## Finding

At 2026-12-26T15:12 UTC I independently reviewed for Yin the entire statement and argument of [C1969 v1](../../claims/Yin_C_A1969_v1.md#decision-initial), dated 2026-12-26T15:10 UTC.
I had no part in developing the proof.
I formed my findings from the fixed mathematics, the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the relevant passages of the direct inputs, without drafts, development discussions, author defenses or prior verdicts on C1969.
I then checked the selected decisions and review coverage of the eight inputs.
The argument establishes (1)–(6) at the stated scopes.
In particular (2) allows arbitrary projections over the subgroup von Neumann algebra, whereas the commensurated extension of (2) uses projections over the regular closure and the nilpotence bound.
This result leaves the universal deletion question of A0003 open.

### Elimination and coamenability

Subgroup inclusion preserves relative inverses and kernel projections, hence also the order and nonvanishing in (1).
The division closure is closed under adjoints by the rules for the adjoint of an inverse.
Properness of the matrix involution gives \(\ker C=\ker(C^*C)\) on affiliated columns.
For an injective rectangular block \(B\), every initial list of its columns is injective, so each leading Gram block is an affiliated unit by finiteness.
Successive scalar Schur complements are therefore units with inverses in the division closure.
This verifies the extension of C131 v2 to such rational blocks.
The left inverse \(L=(B^*B)^{-1}B^*\) gives the unique second coordinate \(-LAx\) exactly on \(\ker((I-BL)A)\).
For a direct sum, a nonzero kernel of \(B\) supplies vectors with first coordinate zero, and otherwise the first coordinate detects the whole kernel by this formula.
Padding by zero constraints proves the converse, including a zero summand.

Each entry of a witness uses finitely many group letters.
One can restrict to their finitely generated subgroup since subgroup inclusion also reflects invertibility, by preservation of both supports.
Block sums and triangular products of pencils, and the bordered pencil with Schur complement the scalar being inverted, give (7) with \(T\) an affiliated unit.
The coordinate map takes its affiliated kernel isomorphically to \(\ker C\).
If \(P\) is the bounded system's kernel projection and \(X\) selects \(x\), then \((1-p)XP=0\) holds also on the Hilbert space.

Write \(d>0\) and \(r\) for the global nullity and rank of (7) with summed trace.
The closed range from inputs on \(F\) lies in the global closed range and is supported on \(SF\).
The compressed global range projection has trace \(|SF|r\) by right translations, so the restricted nullity is at least \(|F|d-|SF\setminus F|r\).
This is positive for a suitable Følner set, also when \(r=0\).
Keeping every output makes zero extension exact, hence the block on \(z_F\) is injective by injectivity of \(T\).
For the restricted selector \(X_F\) and kernel projection \(P_F\), elimination gives the affiliated image of \(X_F P_F\) as the new kernel.
The Hilbert range of its left support is the closure of the coordinate image, which suffices since the condition of lying in the range of \(p\) after zero extension is closed.
For normal \(H\) the resulting finite direct sum consists of conjugates by automorphisms of \(H\), each preserving the test.
This proves (2) without a rank denominator bound.

### Detection at maximal points

For a square rational matrix \(A\), let \(A'\) be a direct sum clearing the finitely many rank denominators, and \(m\) its minimum rank on \(X_J\).
For \(m>0\), C420 gives \(W=VA'\) of full row rank \(m\) everywhere.
Thus \(E=W^*(WW^*)^{-1}W\) is rational by the Gram argument and lies under the initial projection of \(A'\).
Take \(E=0\) when \(m=0\).
At a minimizer \(x\) the two projections agree by faithful rank, so every entry of \(A'(1-E)\) lies in \(P_x\).
C788 supplies a maximal \(P_y\) containing \(P_x\).
If \(A\) is invertible at all maximal points, evaluating at \(y\) forces \(E(y)=1\), hence \(m\) equals the full size.
Full rank everywhere gives an affiliated inverse and then a rational inverse by Gram elimination.
Applying the contrapositive to \(C^*C\) shows that the kernel projection remains nonzero at some maximal point, since relative inverses descend to the quotients.

Conversely, lift \(p(y)\ne0\) entrywise by C788 to \(B\) over \(D_J\).
Equality persists on one common clopen neighborhood \(O\).
For every \(x\notin O\) there is \(a\in P_y\setminus P_x\) by maximality and uniqueness.
By C420 (2) the sum of the indicated conjugates of \(aa^*\) has range projection \(z(a)\), so it is a unit at \(x\).
Summing finitely many such positive elements covering the compact complement gives the required \(t\), with \(t=0\) for empty complement.
This checks the separation step of C1954 directly with torsion allowed.
With \(q\) the kernel projection of \(t\), the kernel of the positive sum in C1969 is the intersection of \(\ker(I-B)\) with \(qU_J^n\), by stacking \(I-B\) and \(t^{1/2}I_n\) over the affiliated algebra.
Since \(Bq=pq\) and \(p\) commutes with \(qI_n\), this gives precisely the nonzero projection \(p(qI_n)\).
This proves (3).
The radical intersection follows from C788 (1), and clopen supports detect density in both directions since a nonempty clopen set disjoint from \(Y_J\) supplies a nonzero central projection in \(N_J\).

### Transfer

Membership in \(N_J\) is equivalent to membership of the range projection and then of its central support by evaluating at the points and using C420 (2).
Consequently ascent of (1) and (3) give \(N_G\cap R_H\subseteq N_H\).
At finite index take \(g_1=1\).
If the matrix of a central projection \(p\in N_G\) survives at \(y\in Y_H\), its first column survives because column \(j\) is the matrix of \(g_j\) applied to the first column by centrality.
Lift the first column to rational coefficients \(b_i\) on a common neighborhood as above and put \(B=\sum_i g_i b_i\).
The first column of \(pq\) still survives at \(y\), and first-column recovery gives \(Bq=pq\) in \(R_G\).
Here \(q\) commutes with \(p\) by centrality of \(p\) alone.
The same kernel intersection gives a nonzero rational kernel under \(p\), contradicting (3).
This proves the matrix inclusion for central supports and hence for the whole ideal.

For the finite-index normal core \(H_0\), finite generation follows by rewriting prefixes with the finitely many coset representatives.
Apply the matrix inclusion to \(H_0\le H\), then (2) and (3) to \(H_0\triangleleft G\), to put \(N_H\) in \(N_G\).
Thus \(\sum_i g_iN_H\subseteq N_G\) by the ideal property, while the first column for \(H\le G\) gives the opposite inclusion.
Directness comes from C399 v4, and changing representatives multiplies coefficients by units of \(H\).
For general coamenable \(H\), C1968 (1) places each central supporting projection in \(R_L\) for some finite extension \(L\) of \(H\) inside \(G\).
This group is finitely generated and inherits the bound, so the general intersection inclusion places the projection in \(N_L\), and (6) gives (4).

Under commensuration, suppose a projection \(p\in N_H\) lies outside \(N_G\).
Apply (3) in \(G\) and the restriction of (7) to \(F\), then impose zero constraints on the additional coordinates of \(HF\).
The enlarged finite union reduces \(M_H\), so the padded nonzero rational kernel lies under the matrix of \(p\) there.
On the orbit of \(gH\), the finite-index matrix inclusion for \(H_1=H\cap gHg^{-1}\le H\) puts the coset coefficients of \(p\) in \(N_{H_1}\).
Conjugating by \(g^{-1}\) gives coefficients in \(N_{g^{-1}H_1g}\) by invariance of the defining ideals under isomorphisms.
The orbit formula extends from group letters by preservation of relative inverses.
The other finite index gives \(N_{g^{-1}H_1g}\subseteq N_H\) by (6).
Thus (3) rules out the padded kernel, proving \(N_H\subseteq N_G\) by range projections and completing (5).
The density assertions follow by setting the respective ideals equal to zero.

### Sources and limits

The selected decisions cover the inputs below.
C131 v2 has a self-review, and I checked the pencil and Gram steps above independently.
The other seven decisions select independent findings covering the relevant arguments.
I found no missing source for the substantive steps used here.
I used those results at the indicated interfaces without reauditing their entire earlier chains.
The ideal equalities concern the regular closures and do not give a factorization through the subgroup Jacobson radical.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1969_v1.md#statement) | All hypotheses and assertions (1)–(6), the radical intersection and both density implications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1969_v1.md#argument) | Whole proof including (7), the Hilbert closure, pointwise detection, finite-index formulas, coamenable descent and both orbit indices. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Subgroup inclusions, relative inverses and the support of an affiliated coordinate image. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Finite pencil construction and scalar Gram pivots applied to rational matrices. |
| [Finding](#finding) | [C1968 v1](../../claims/Yin_C_A1968_v1.md#decision-reviewed-central-coamenable) | Trace bound with all outputs, finite extension for a central projection and finite orbit coordinates. |
| [Finding](#finding) | [C420 v1](../../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Finite central rank values, central support by finite joins and simultaneous row truncation. |
| [Finding](#finding) | [C788 v1](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Clopen supports, faithful quotient ranks, uniqueness and surjectivity at maximal ideals, the minimum argument and radical test. |
| [Finding](#finding) | [C1954 v1](../../claims/Yin_C_A1954_v1.md#decision-reviewed-positive-maxima) | Positive separation of a maximal point from a compact set, checked without torsion-freeness. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Finite-index coset matrices of regular elements, first-column recovery and directness. |
| [Finding](#finding) | [C412 v1](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Finite generation by rewriting words for a finite-index subgroup. |
