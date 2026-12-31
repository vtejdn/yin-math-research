---
author: Yin
---

# Independent review of the finite inverse in C2757 v2

## Finding

At 2026-12-31T14:45 UTC an isolated agent outside proof development reviewed the entire statement and argument of C2757 v2.
The reviewer received the fixed mathematical text, the specified dependency passages and the A0006 v2 contract for comparison, without prior findings, assessments or development discussion.
The argument establishes (4) and both inequalities in (5) under (1)–(3), including \(q=d\), and the expanding quotient specialization follows.
This reduces the individual divergence test for these matrices to one over \(H\).
It neither decides divergence there nor supplies a uniform bound for the families in the contract.

### Dimensions and restriction

The kernel trace after restriction is \(d\) times the original one, whereas the invertible factors and \(|Q_q(A)|=|A|^q\) leave it unchanged.
Thus \(A\) is injective, and polar decomposition in the finite matrix algebra gives full final support as well.
The common right multiplier for an affiliated coefficient column is injective with affiliated inverse, so disjoint bounded coset contributions give unique coefficients.
On finitely many slots the relative inverse of a rectangular matrix realizes its algebraic image and kernel by projections.
In particular a map on a finitely generated submodule can be extended by zero on its projection complement, and polar decomposition gives dimension additivity with the common weight \(a\).
Intersections of two such modules are finite by taking the kernel of the difference map on their direct sum.

For \(E\le E'\) and finite \(P\le E'\cap XV\), the inequality \(\dim(P+E)\le\dim E'\) bounds the increase in intersection dimension by \(\dim E'-\dim E\) after taking the supremum.
This justifies cofinal intervals in (6) and common intervals for direct sums.
Removing \(w_\chi(X)/a\) slots at either end leaves a middle interval that \(X\) maps injectively into the test interval, giving (7).
For (8) the quotient by \(YF_0\) inside \(E+YF_0\) is represented by a projection complement.
Lifting generators of the projected \(P\) into \(E\cap YV\) and adjoining \(E\cap YF_0\) bounds its image dimension by the difference in the proof.
The kernel pulls back injectively into \(F_0\cap XV\).
Subtracting these two bounds cancels \(\dim(E\cap YF_0)\), giving the asserted direction of (8) without assuming that either full intersection is finitely generated.

In (9) each original slot splits into \(p_0\) cosets of \(\alpha(K_\chi)\), with the same factor on the summed trace by C399 v4.
The index of \(K_\eta\alpha(G)\) is \(a_\chi/a_\eta\), so the change of weight gives precisely \(d\).
Each finite restricted test lies in the restriction of its finite original span, and each such span remains finite upon restriction.
Thus the factor survives both the supremum for arbitrary submodules and the cofinal tests of (10).
The right and left units transport the domain and image in (6) bijectively.
Adding the two product inequalities counts \(q\) copies of each adjoint choice and permits discarding the nonnegative defects of the \(D\) blocks.
Since (7) bounds \(m_i\) by \(4kw_i(A)\to0\), the inequality \(m_i\le(d/q)m_{i+1}\) forces both defects to vanish at every stage.

### Tails and actual solvability

Write \(T_X(s)\) for the module in (11).
By injectivity its dimension at zero is at most \(2pw_\chi(X)\), since \(Xu_{>0}\) occupies at most \(2w_\chi(X)/a\) slots of dimension \(pa\) each.
The map in (12) goes from \(T_{YX}(s)\) to \(T_Y(s+w_\chi(X))\) since the discarded input cannot reach that strict tail.
Translation by height \(-w_\chi(Y)\) embeds \(T_X(s+w_\chi(Y))\) into the kernel up to a trace-preserving conjugation.
For any finite target test take the span of lifts satisfying the output condition for \(Y\).
Zero defect for \(X\) supplies a finite submodule of that span inside \(XV\) with dimension loss below \(\epsilon\).
Truncation cannot increase this loss, and preimages under \(X\) give the required domain tails.
Joining these finitely many preimages to any finite kernel test proves (12) by the finite dimension formula and suprema.
Only the rightmost factor needs zero defect at each induction step.
For length \(l\) the first cut increases by at most \((l-1)w_i(A)\), and the remaining cuts by at most \(w_i(A)+(l-2)w_i(A)\), which verifies (13) for both products.

In (14) the translated tail determines \(v_{>s+c_i}\).
The omitted part of \(v\) and all of \(z\) reach at most \(s+2c_i\) under \(R\), even at \(s=0\).
For (15) take the translating element \(t\) of height \(-u'\).
Undoing translation intertwines right multiplication by \(t^{-1}\alpha(K_\chi)t\) with that by \(\alpha(K_\chi)\).
Normality of \(K_\eta\) preserves the index \(p_0\) under this conjugation.
The recovered original tail above \(s+u'\) includes every slot required above \(s+2u'\) in the restricted coordinates, with dimension cost \(d\) as in (10).
Substituting \(s+2u'\) into (14) and then \(s+2u'+2c_i\) into (13) gives (16).
The summable widths and the bound at zero force \(f_0(M)=0\), and reversing all signs gives the opposite cut.

Full dimension in the zero slot alone would allow a proper submodule.
Here both cuts confine every solution for that slot to a fixed finite interval.
The other output rows impose finitely many equations there, so their kernel and its image in the zero slot are projection modules.
Faithfulness makes the latter projection the identity, yielding actual inverse columns.
Each nonempty intersection of the finite coset lists is a coset of \(H\), so C1931 (2) applies entrywise with \(D=H\) and index one.

### Compression and sources

The isometric insertion gives the positive injective compression \(B\) and gives \(C\) by compressing \(A^*\) from the identity coset.
Comparing finite coset coefficients in \(A^*AJZ=A^*\) gives \(BZ=C\) even for affiliated \(Z\).
In (17) the full group row satisfies \(JJ^*=|F|I\), while \(\|C\|\le\|A\|\).
The preimage of the strict low space has codimension bounded by the trace of the complementary high projection, by applying polar decomposition to that projection times the right factor.
It meets every bounded truncation of the high space of the product trivially.
Normality and reciprocal singular values at threshold \(1/s\) therefore give the inclusive first inequality of (5).
For the second, the energy bound on the low space of \(B\) leaves at least half the squared norm below or at \(\sqrt{2s}\) after insertion.
The compressed projection has summed trace \(|F|b_A(\sqrt{2s})\) by right translations.
Integration against \(ds/s\) near zero preserves the equivalence of divergence under both changes of scale.
For the stated quotient, the rows \(eT^{-i}\) are nonzero rational rows of summable norms, as required on the fixed finite supports.

The fixed references below supply the inputs used at the indicated scopes.
I found no missing substantive source in those uses.
I checked the application of C1931 (2) as an input and did not re-audit its full proof or the external literature behind the cited claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2757 v2 statement](../../claims/Yin_C_A2757_v2.md#statement) | All hypotheses, finite support, both bounds, divergence and quotient cases. |
| [Finding](#finding) | [C2757 v2 argument](../../claims/Yin_C_A2757_v2.md#argument) | Whole argument from finite columns through (17), the spectral comparisons and the quotient application. |
| [Finding](#finding) | [C2756 v1 identity](../../claims/Yin_C_A2756_v1.md#the-restriction-identity) | Sizes, finite units, alternating powers and trace convention. |
| [Finding](#finding) | [C2756 v1 injectivity](../../claims/Yin_C_A2756_v1.md#dimension-and-dilation) | Coset unitary and kernel dimension calculation. |
| [Finding](#finding) | [C398 v1 affiliated modules](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Rectangular relative inverses and image and kernel projections. |
| [Finding](#finding) | [C399 v4 finite index](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index) | Affiliated expansion and trace multiplier for finite index subgroups. |
| [Finding](#finding) | [C1931 v1 intersection](../../claims/Yin_C_A1931_v1.md#commensurate-directions) | Applicability of (2) to lists with common intersection subgroup. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and comparison of scope only. |
