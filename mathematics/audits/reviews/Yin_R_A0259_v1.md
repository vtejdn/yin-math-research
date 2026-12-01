---
author: Yin
---

# Independent review of full expected graph support in the congruence double

Review performed at 2026-12-01T18:55 UTC for Yin.
The fixed input is the complete [Statement](../../claims/Yin_C_A0121_v2.md#statement) and [Argument](../../claims/Yin_C_A0121_v2.md#argument) of C_A0121 v2 as present at this time.
The reviewer was outside development of this proof and received no draft, development discussion or proposing-agent mathematical explanation.
The initial read excluded assessment history; mathematical findings were formed from the fixed proof and necessary dependencies before a later scoped read exposed the open candidate assessment.
No previous review of this new candidate was consulted.
A second agent, supplied only the fixed candidate, necessary interfaces and applicable rules, separately checked the four-block specialization, bounded elimination and both coset restrictions and found no error.
The primary reviewer independently checked the entire argument, including those steps.
Neither reviewer repaired or modified the proof.

## Full support for the specified marked input

The complete argument establishes \(s(E_H(P))=I_3\) for every finite generating set and isolated exponent satisfying the stated conditions.
The explicit Schreier choice supplies such an input.
The resulting zero Hardy defect, graph trace one and two vertex ranks one are correct.
No mathematical correction is required for acceptance at this scope.
The proof does not establish a bounded inverse for the expected projection, rationality of its entries, or the same support conclusion for an arbitrary unmarked input.

### The actual double and the specified finite input

The group, edge and matrix elements agree with C_A0121 v1, rather than with a quotient or an abstract pair of vertex representations.
The retained torsion-free proof for the principal congruence subgroup uses the lowest nonzero 3-adic order of a prime-order element; its two binomial cases apply at every order \(k\ge1\).
The infinite order of \(b\) and the amalgam normal form give the stated embeddings and vertex intersection, and the Bass--Serre tree argument excludes torsion in the double.
The property-(T) input for \(\operatorname{SL}_3(\mathbb Z)\) and the absence of an amenable action free on \(H\) are reused at the exact scope recorded in C_A0121 v1.
Its finite-index induction argument and infinite-orbit argument match this same vertex and edge.
The published property-(T) theorem is retained as an established input, not newly source-audited here.
No step of the new support proof assumes an amenable action or changes this obstruction.

The elementary generators used in (5) generate \(\operatorname{SL}_3(\mathbb Z)\) and their reductions generate the finite quotient.
Hence every prescribed shortest lexicographic representative exists, including the empty representative for the identity.
For each quotient element and elementary generator, the product \(r_q e r_{q\bar e}^{-1}\) lies in the congruence kernel.
The usual Schreier telescoping over a word in the elementary generators proves that the finite set of distinct nonidentity products generates \(V\).
Thus (5) is a definite finite input; computing its full list is unnecessary for this existence and specification argument.

The matrices \(E_{12},E_{13}\) have zero products in either order, so (7) holds also for negative powers.
Comparison of their \((1,3)\) entries proves that the cosets \(Ha^k\) are pairwise distinct.
For the integer \(M\) of (6), the exponent \(N=5M+2\) is at least two and is congruent to two modulo five.
Every element of the two indicated cosets has entry \(9N\) or \(9(N+1)\), larger than \(M\), so neither meets \(S\).
The vertex embedding preserves those distinctions inside the actual amalgam.
The positive sums in (2) retain the generating supports, and the added marker occurs with coefficient one because it is excluded from \(S\).

### Paired representation and normal twists of bounded edge functions

Modulo five, \(\bar b,\bar a\) generate the subgroup of order twenty-five used in C_A0121 v1.
Its paired Fourier coordinates have equal \(b\)-eigenvalue and \(a\)-eigenvalues \(x,y\) with \(y=\omega x\).
The sum-and-difference bases therefore give exactly the three diagonal matrices \(B_0,r,c\) in (8), with \(c=(x-y)/2\ne0\) on every coordinate.
The finite representation has \(\pi(a)^5=I\).
For the selected exponent,
\[
 c_N=c(x+y),\qquad
 r_N-rc^{-1}c_N
 =\frac{x^2+y^2-(x+y)^2}{2}=-xy.
\]
Both matrices in (9) are invertible: \(xy\ne0\) and \(x+y=x(1+\omega)\ne0\).
The two invertibilities are distinct requirements and both were checked.

For every unit phase, the right-vertex conjugation commutes with the common edge image, so it defines a representation of this actual double.
The fiberwise unitary intertwines the amplified regular representation with the twist, fixes the identity fiber, and extends the group-ring homomorphism normally to \(\mathcal N(G)\).
The image lies in the matrix group von Neumann algebra by normal closure of the twisted group operators.
Applying the same conjugation to the range projection of any bounded rectangular matrix gives the factor \(2d\) in (10), with the unnormalized auxiliary trace.
Thus no approximation of a measurable edge coefficient by finite Fourier sums is required to preserve its rank.

Since \(H\) is generated by \(b\), bounded functional calculus of \(\lambda(b)\otimes\operatorname{diag}(B_0,B_0)\) gives two identical diagonal auxiliary blocks for every \(\eta\in\mathcal N(H)\).
Each scalar diagonal entry is a bounded function of a scalar phase times \(b\), has Fourier support in \(H\), and commutes with both \(a_j\) because \(a_jb=ba_j\).
The asserted constant diagonal matrices commute with it as well.
The resulting map \(\eta\mapsto\alpha\) is injective by the faithful twist.
These facts verify (11) for all bounded edge coefficients, not only for polynomials or rational functions.

### Rank of the row and the complete specialization

The first entry of \(L_{12}\) and the second entry of \(R_{21}\) are the stated invertible group-unit multiples of \(c\).
Consequently both rectangular corners have rank \(d\), and the C_A0123 corner inequality forces the original one-row matrix \(L+R\) to have rank one.
Its kernel therefore has trace one.
For a bounded edge row annihilating the graph projection, the second row in (12) kills exactly the required graph images of that kernel.
Because the first row is still \(L+R\), the two kernels agree and \(T_\eta\) has rank one.
Its second row belongs to the first vertex algebra, since every edge coefficient does.

With the declared block order, direct expansion gives the entire polynomial
\[
 F(t)=\begin{pmatrix}
 tL_{21}+R_{21}&t(L_{22}+R_{22})\\
 t\alpha_3L_{21}&t(\alpha_x+\alpha_3L_{22})\\
 L_{11}+R_{11}&L_{12}+tR_{12}\\
 \alpha_x+\alpha_3L_{11}&\alpha_3L_{12}
 \end{pmatrix}.
\]
Every row block has \(d\) rows and each column block has \(2d\) columns.
All coefficients are bounded, the degree is at most one, and the zero specialization is precisely (14), including its zero second row block.
For every unit phase the rank is \(2d\).
The C_A0022 finite-evaluation inequality with any \(k>1\) distinct unit phases gives \((k-1)\operatorname{rk}F(0)\le2dk\).
Letting \(k\) increase proves (13); no representation at zero or continuity of rank is used.
The finite-evaluation argument applies to bounded coefficients in the finite matrix von Neumann algebra, not only to group-ring entries.

### Exact bounded elimination and the ordered vertex equation

Write \(A=L_{11}+R_{11}\), \(B=L_{12}\), and \(C=\alpha_x-\alpha_3R_{11}\) for this paragraph only.
Subtracting \(\alpha_3\) times the third row block from the fourth gives \((C,0)\).
Take the bounded right inverse \(J_L\) of \(B\) through its invertible first entry.
Right multiplication by
\[
 \begin{pmatrix}I&0\\-J_LA&I\end{pmatrix}
\]
is boundedly invertible, transforms the third row block to \((0,B)\), and leaves \((R_{21},0)\) and \((C,0)\) unchanged.
The resulting separated blocks give the exact rank sum (15), not just an inequality.
Together with (13) and the surjectivity of \(R_{21}\), this makes the stacked rank exactly \(d\).
Its kernel is contained in the kernel of \(R_{21}\), and both have trace \(d\); faithfulness gives equality.

The second-entry right inverse is
\[
 J_R=\binom{0}{(\lambda_G(a_2)\otimes c)^{-1}}.
\]
The operator \(I-J_RR_{21}\) takes values in that common kernel, so \(C=CJ_RR_{21}\).
This proves (16) with its stated bounded coefficient \(X=CJ_R\).
No replacement of a dense row space by a bounded algebraic row span, or unbounded division, is being made.

For (17), set \(\beta=\alpha_2+\alpha_3(\lambda_G(b)\otimes B_0)\).
The second entry of (16) gives
\[
 X=\beta c^{-1}\lambda_G(a)^{-1}-\alpha_3rc^{-1}.
\]
Substitution into \(\alpha_1-\alpha_3U_{11}=XU_{21}\) yields exactly (17).
The calculation preserves the order of every noncommutative factor.
In particular it never commutes \(U_{21}\) with the edge coefficients or with its auxiliary coefficient matrices.

### Both right-coset restrictions

A bounded edge coefficient belongs to \(L^2(\mathcal N(H))\), and its right product by \(s\) is supported on the right coset \(Hs\).
Thus the first group of terms in (17) is supported on the cosets \(Hs\), while the second is supported on \(Ha^{-1}s\).
Distinct cosets are orthogonal in the regular Hilbert space, and the finite outer sum permits entrywise restriction even though each edge coefficient may have infinite Fourier support.

At \(Ha^N\), the left side vanishes and the first group contributes only the marker \(s=a^N\).
For the second group to contribute one would need \(s\in Ha^{N+1}\), by commutation of \(a\) with \(H\).
This is excluded for the generating set, and the marker itself lies in the different coset \(Ha^{N-1}\) for that second group.
Removing the group monomial therefore gives \(\alpha_3(r_N-rc^{-1}c_N)=0\), and the first invertible matrix in (9) forces \(\alpha_3=0\).

After this vanishing, restrict the remaining identity to \(Ha^{N-1}\).
This coset differs from \(H\) since \(N\ge2\).
Only the marker contributes, because every other contributing label would lie in the excluded coset \(Ha^N\).
The resulting equality is \(\alpha_2c^{-1}c_N=0\), so the second invertibility in (9) forces \(\alpha_2=0\).
The full identity then gives \(\alpha_1=0\).
Faithfulness of the edge twist proves that the original three bounded edge coefficients vanish.
No condition excluding \(S\) from \(Ha^{N-1}\) is needed: the entire first group has already vanished when that coset is used.

### Expected support, Hardy defect and graph dimension

For \(Q=s(E_H(P))\), bimodularity and faithfulness applied to \((I-Q)P(I-Q)\) give \(P\le Q\).
Every row of \(I-Q\) is a bounded edge row annihilating \(P\), and the preceding proof covers all such rows.
Hence \(I-Q=0\), proving full expected support.
This conclusion concerns the support of the expected positive matrix; it does not give a positive spectral lower bound for that matrix.

The cyclic compression satisfies \((PJ)^*(PJ)=E_H(P)\), so its kernel is zero when the support is \(I_3\).
The Hardy defect space is therefore zero directly from its definition in C_A0120, without any inverse of the expected matrix or new application of a rational-function theorem.
The map \(x\mapsto(x,Y_1x)\) on the original kernel is bounded below, right equivariant and onto the closed graph; its polar decomposition preserves regular dimension.
The graph trace is consequently one.
Each vertex row has the bounded surjective last-coordinate block \(-I\) or \(I\), so both vertex ranks are one independently of any general integrality result for \(V\).
C_A0007 v13 applies to these actual bounded vertex rows and \(Q=I_3\), returning \(3-1-1=1\) with the same unnormalized trace convention.
The general theorem in C_A0007 is reused at its established graph interface; its underlying subordination theorem is not re-audited here.

### Scope and remaining limits

The marker \(a_2^N\) is part of the defined input and is used twice in the proof.
Adding it to another matrix does not preserve that matrix's kernel or graph.
The conclusion therefore supplies no assertion for arbitrary generating sums, arbitrary matrices over the double, or a quotient where the phase representations cease to exist.
It also does not imply rationality of the entries of \(E_H(P)\); only its support is the rational constant matrix \(I_3\).
The actual property-(T) obstruction remains unchanged.
The complete selected proof and all its used interfaces have been inspected at the scopes recorded here.
No numerical computation, formal verification or fresh whole-proof audit of the older general comparison theorems is claimed.
No unresolved mathematical or source-applicability issue was found within the selected argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Statement](../../claims/Yin_C_A0121_v2.md#statement) | Entire statement, finite input, full support, defect, dimensions and explicit limitations. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Argument](../../claims/Yin_C_A0121_v2.md#argument) | Whole argument including all bounded edge coefficients, all four specialization blocks, exact bounded row elimination and both isolated cosets. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Actual congruence double](../../claims/Yin_C_A0121_v1.md#statement) | Fixed group, edge and elements; reuse of the stated property-(T) obstruction at that actual group. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Torsion and action obstruction](../../claims/Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Torsion-free and infinite-edge arguments, finite-index property-(T) transfer and unchanged amenable-action obstruction; published property-(T) input not newly source-audited. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Paired finite representation](../../claims/Yin_C_A0121_v1.md#the-finite-quotient-detecting-the-commutator) | Actual mod-five subgroup, paired Fourier bases, equal edge blocks and invertible off-diagonal a blocks. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Generating and twisting interface](../../claims/Yin_C_A0121_v1.md#the-regular-rank-computation) | Elementary generation, finite-index Schreier input, admissible phases and trace normalization; no transfer of the earlier unmarked graph. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Regular intertwiner](../../claims/Yin_C_A0118_v1.md#regular-trace-identity-and-the-specialization) | Fiberwise unitary and identity-fiber trace calculation, extended normally to the bounded coefficients used here. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Corner inequality](../../claims/Yin_C_A0123_v1.md#statement) | Rectangular corner ranks applied to the one-row matrix L plus R. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Normal twist and polynomial](../../claims/Yin_C_A0123_v1.md#a-polynomial-with-affiliated-coefficients) | Normal bounded twist, rectangular block order and degree-one specialization; no affiliated denominator clearing needed for the new proof. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Finite-evaluation rank bound](../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Bounded finite-von-Neumann-algebra polynomial inequality at zero with arbitrarily many unit phases. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Graph rank formula](../../claims/Yin_C_A0007_v13.md#statement) | Established formula at m equal to one, n equal to two, full expected support and the two independently computed vertex ranks. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Expected support and graph map](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Faithful-expectation support inclusion, vertex-rank interface and graph dimension preservation. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Hardy defect](../../claims/Yin_C_A0120_v1.md#statement) | Definition of the ordinary defect space for the actual cyclic edge and graph projection. |
| [Full support for the specified marked input](#full-support-for-the-specified-marked-input) | [Kernel of the edge compression](../../claims/Yin_C_A0120_v1.md#proof-of-the-cyclic-criterion) | Identity between the kernels of PJ and its positive edge compression; zero-defect consequence only. |
