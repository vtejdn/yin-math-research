---
author: Yin
---

# Exact rank comparison for a generator commuting with a subgroup

## Finding

At 2026-12-26T21:48 UTC I independently reviewed for Yin the full statement and argument of [C2010 v1, initial decision of 2026-12-26T21:45 UTC](../../claims/Yin_C_A2010_v1.md#decision-initial).
I was an isolated reviewing agent outside proof development.
I formed my findings from the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary inputs before checking the eight selected dependency decisions and their review coverage.
I received no development discussion, author defense or prior assessment of this proof.

I find the statement proved at its full stated scope.
The finite intersection assumption enters the construction of the free letters and hence the comparison, while the substitution inequality is unconditional under the indicated group and commutation hypotheses.
For finitely generated torsion-free groups covered here, the numerical rank test concerns the existence of a single solution with both fractions and the additional rank property.
This leaves complete deletion and the general Task open.

### Substitution and the trace

For each entry of \(T\), the relations with \(k\) and \(k^{-1}\) make its closed graph reducing for \(k\oplus k\).
Its graph projection thus commutes with the diagonal copy of \(M_K\).
This permits substitution past every entry of the cut \(P\).
For \(F(w)=w^q B(w)P\) with all negative powers cleared, C22 gives a common maximal scalar rank outside a countable set.
Fourier decomposition in the cyclic factor integrates this rank against Haar measure, yielding precisely \(\operatorname{rk}(B(t)P)\).
In the extension amplified by \(d\), use the matrix trace divided by \(d\), so the diagonal coefficient inclusion preserves the original trace.
C1512 applies to the single commuting substitution \(T\) without normality or logarithmic integrability.
Indeed translation by \(T\) gives the lower bound \(N\operatorname{rk} F(T)\) for the rank of the multiplication matrix on degrees below \(N\), while scalar interpolation gives the upper bound \(N\max_w\operatorname{rk}F(w)+(\deg F)\operatorname{rows}(F)\).
Division by \(N\) and passage to the limit prove the comparison, with the zero polynomial immediate.
Removing the unit \(T^q\) and restoring the summed trace give (5).

The unit pivots and final stack of C1330 are algebraic, so they survive the homomorphism to affiliated matrices.
C7 v13 (4) applies before substitution to the bounded vertex rows with common input width \(a\).
The maximizing cut is the support of the expectation of the joint kernel projection, even for zero kernel.
The \(J\)-row on this cut repeats \(d\) times, and (5) bounds the other row.
The complementary input contributes at most \(d(a-\mathrm t(P))\), giving the bound \(d(r+h)\) before removal of the \(dh\) identity coordinates.
This uses no adjoint of a substituted group element.

### The free subgroup and the two paths

The shift presentation identifies all copies of \(K\) pointwise.
With shift \(t^m\) the sites \(m\mathbb Z\) give the embedded copy of \(G\).
Adjoining site \(1\) adds the disjoint orbit \(1+m\mathbb Z\) for \(m\ge2\).
Every finite reduced word in the sites stays reduced in the full amalgam, and the shift exponent is detected in \(\mathbb Z\).
This verifies the claimed embedding of \(H*_K J'\).

Each retained coset change gives \(a_i\notin K\), and equal left cosets give equal conjugates of \(K\).
Padding preserves the trivial intersection, including for trivial \(K\).
In both orientations the expanded letter starts with the \(a_i\) in order and ends with their reversed inverses, with powers of \(z\) interspersed.
At an inverse junction through \(h\in K\) the consecutive cancellations transport the separator to \((a_1\cdots a_i)^{-1}h(a_1\cdots a_i)\), since \(z\) centralizes \(K\).
The separator is nonidentity, so (6) forces a nonedge syllable by step \(s\).
At a noninverse junction through \(K\), a first cancellation exposes powers with equal signs or unequal magnitudes, leaving a nonzero shift.
Through \(H\setminus K\) the junction is already reduced.
Thus each middle power is protected on both sides, also for \(s=2\), and exterior elements of \(H\) cannot remove it.
This proves ordinary free independence from \(H\).

For \(d\ge2\), pairing coordinate one with each other coordinate using \(p=t^{d+1}\) changes the first exponent to \(1+(d-1)(d+1)=d^2\) and every other exponent to \(-d\).
The elementary paths and their inverses are polynomial and commute with the common subgroup.
All endpoint blocks are trace-preserving subgroup copies by the shift presentation and reversal of the generator.
For a nonzero trial space in C976, choose a coordinate functional nonzero there.
The coefficients for that column of \(V\) give all the columns of \(A(T_1)\) after restriction, and every coefficient image lies in its range.
Hence the trial value is \(k-\dim V_{\rm trial}+dr\), against \(k\) at zero, proving the endpoint maximum.

In both paths the endpoint at one tests \(A(T_1)V\) and that at zero tests \(B^*A(T_0)=B^*B\).
In the single-copy path \(1-\lambda+\lambda w\) has a zero on the unit circle only at the omitted parameter \(\lambda=1/2\), with \(w=-1\).
The triangular inverse blocks retain the order of factors and add a fixed rank on the permitted parameters.
C22 therefore gives both lower bounds together there, and directly for the polynomial path.
By (1) the restriction of \(B^*\) to the image of \(A(T_\lambda)\) has kernel of dimension zero.
Its image lies in the initial support of \(B\), where \(B\) is injective.
Thus neither step loses rank on \(A(T_\lambda)V\).
The chosen coefficient rings are closed under affine interpolation, so the countable exceptional sets permit a common choice for every finite list.

### Rational matrices and graph products

After taking adjoints the single-copy assertion supplies the row compression used in C2009.
For a rational realization stabilized by \(I_h\), interpolation toward an identity lower block keeps maximal rank while making that block invertible.
For any affiliated pencil with coefficients \(F_0,F_1\), left multiplication by the affiliated unit \((I+F_0F_0^*+F_1F_1^*)^{-1/2}\) bounds both coefficients for C22.
Rational Gram elimination gives a rational inverse of the invertible block, and Schur elimination subtracts exactly \(h\).
The same argument on \(C^*\oplus A^*\) with \(l\) output rows gives a stack of \(C,AV\) of rank \(\min(l,\operatorname{rk}C+\operatorname{rk}A)\).
Projection to its first output has kernel \(0\oplus AV\ker C\), proving (4).
Interpolation of these stacks gives simultaneity.

Schur realization preserves rank residues.
Adjoin a group-ring matrix of opposite rank residue to form \(D\) of integer nullity \(c\).
Then (4) supplies rational rows mapping \(\ker D\) bijectively to the free module of dimension \(c\), allowing empty rows.
The stacked image is then \(\operatorname{im}D\oplus U_G^c\), so its rational Gram projection recovers the first range projection.
Applying the argument to the adjoint and using the relative inverse formula proves sufficiency, and the kernel dimension supplies the necessary opposite residue.
Closure under relative inverses now gives the stated regularity criterion.
The dimension arguments of C1985 require only (4) here.
Independent rational columns remove any permissible integer from a rank by Gram projection, and surjective rational rows remove excess integer nullity.
To realize a kernel inside a prescribed range, inject it there by (4) and take a rational left inverse \(L\) of the stack \(F\) of its defining matrix and the injection.
Then \((I-FL)(0,y)^{\mathsf T}=0\) defines precisely the injected kernel.
Complementary idempotents give both residues, and equal-rank rational projections are identified by (4) and the rational relative inverse of the resulting map between them.
The relative inverse implication just verified is exactly C1985 (6).
A rational numerical rank has finite order modulo integers, so its negative residue occurs by taking block sums.
The finite-rank criterion of C1985 therefore gives sufficiency, and its full-row-rank solution for each rational element gives necessity.

For a finite graph, a boundary edge of a nonempty remaining set \(E\) in the noncommutation graph cannot end at the cyclic vertex.
Its other endpoint \(v\) gives \(B\subseteq J_0\), hence \(B\cap g_vBg_v^{-1}\subseteq K_v\) by reduced words.
Commuting retractions restrict the new intersection to a strictly smaller vertex set, and conjugation preserves the finite-intersection description.
An empty initial set already works.
For countable graphs, finitely many paths suffice to connect all finite expression supports to the chosen cyclic vertex and a neighbor.
Coset decomposition preserves both kernel traces and reflects invertibility at each inverse operation.
The comparisons therefore pass to the full group, where the arithmetic uses its own monoid.

### Scope of prior evidence

I checked the selected independent findings [R53](Yin_R_A0053_v1.md#whole-argument-finding), [R1471](Yin_R_A1471_v1.md#finding), [R1283](Yin_R_A1283_v1.md#finding), [R20 v13](Yin_R_A0020_v13.md#whole-finding), [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding), [R1976](Yin_R_A1976_v1.md#finding), [R934](Yin_R_A0934_v1.md#finding) and [R1952](Yin_R_A1952_v1.md#finding) at the uses bound below.
I rely on the recorded checks of BBL21 arXiv v2, Theorems 3.2 and 3.5(vii), for the meet formula with invertible expectation before spectral approximation, and DW13 arXiv v3, Proposition 3.3 and Example 3.11, for amalgam normal form.
I did not re-audit the original external proofs or certify the entire transitive chain for Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2010 v1 statement](../../claims/Yin_C_A2010_v1.md#statement) | All hypotheses and conclusions, including extensions, coefficient rings, finite lists, dimensions, projectives and graph products. |
| [Finding](#finding) | [C2010 v1 argument](../../claims/Yin_C_A2010_v1.md#argument) | Whole argument through (6), both deformations and transfer to rational matrices and countable graphs. |
| [Finding](#finding) | [C22 v1](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic scalar ranks after clearing powers, endpoint tests and finite interpolation. |
| [Finding](#finding) | [C1512 v1](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Single-variable upper bound for a commuting affiliated substitution with normalized amplification trace. |
| [Finding](#finding) | [C1330 v1](../../claims/Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Unit-pivot product splitting and the algebraic stack with identity stabilization. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Formula (4) on the original bounded rows over the amalgam, including arbitrary expected support. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam normal form for site inclusions, reduced letter products and graph subgroup intersections. |
| [Finding](#finding) | [C2009 v1](../../claims/Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Elementary paths, triangular inverse realizations, row compression argument and precise dimension conclusions. |
| [Finding](#finding) | [C976 v1](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Free Haar case of (1) with coefficients in the algebra of the subgroup of powers. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational operations, arithmetic and module deductions from exact comparison, and the conditional finite-rank criterion under (6). |
