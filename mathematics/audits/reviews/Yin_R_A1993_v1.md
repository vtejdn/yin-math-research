---
author: Yin
---

# Independent review of the pair tests, two triples and the graph at period six

## Finding

At 2026-12-27T05:18 UTC I found the full statement and argument of [C2026 v1 submitted at 2026-12-27T05:16 UTC](../../claims/Yin_C_A2026_v1.md#decision-initial) correct under the stated hypotheses.
I worked for Yin as an isolated review agent outside proof development.
I formed my mathematical judgment from the fixed statement and proof, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs, without drafts, development discussion, author defenses or prior findings on C2026.
I then checked the selected decisions and review coverage of the direct dependencies.

### Common dilation and matrix evaluation

In (5) the extra diagonal weights on the first, intermediate and return arrows give total multipliers \(\rho^{1-m_j}\rho^{m_j}\), \(\rho^{l+1-m_j}/\rho^{l-m_j}\) and \(1/\rho^{-1}\), respectively.
Each equals \(\rho\), as does the multiplier of every loop with \(m_j=1\).
The expanded matrix and its dilate are in the matrix logarithmic ring, so C1504 applies even if the diagonal conjugator has no logarithmic control.
Invariance forces the Brown measure off zero to vanish by disjoint dilations of an annulus.
Thus \(\ell(I-T)=0\) with the summed trace.
Eliminating the paths gives one contribution \(B_jX_j\) per cycle with the minus sign in the Schur complement, and the triangular auxiliary block and elimination matrices have logarithm zero.

Factoring the constant part of a pencil therefore gives its ordinary log absolute determinant when that part is invertible.
Scalar shifts exclude at most finitely many parameters, so the two potentials have equal distributional Laplacians.
The Brown formula then identifies their values at every parameter, including a singular constant term.
For monomials the intermediate column equations are triangular in the order of application.
For inversions one can first check each pivot at the preceding inversion depth.
An invertible constant evaluation gives finite logarithm and hence an inverse in the logarithmic ring.
In the enlarged system each evaluation of an inverse on a column contributes that pivot on the diagonal, with only earlier intermediate columns as inputs.
Its finite logarithm cancels on both sides of (5), even when the final logarithm is \(-\infty\).

### From all pairs to a sum

The scalar for conjugation by the monomial of vector \(v\) on the direction \(w\) is \(q^{-\det(v,w)}\).
Every nonzero difference has a transverse dilator, so C1988 applies to (1) with parameter \(-1\).
Repeated directions give identical sign choices up to reversal and arbitrary nonzero rescalings preserve the idempotents.
On each nonzero product range the open half-plane gives an integral functional by rational approximation and clearing denominators.
Writing it as \(w\mapsto\det(v,w)\) provides the single conjugator for (5).
It and its inverse preserve that range.
The forward ratios have positive degrees, while the backward resolvents are rational expressions in forward ratios with invertible constant denominators.

For (6), moving \(X_{is}\) to its own resolvent changes only the other scalar parameters, which stay nonzero.
The factor it meets becomes \(1-(1+X_{is})^{-1}\).
Thus every \(D_iW_s\) is globally in \(\mathcal L\).
When \(s=i\) its constant evaluation is one precisely when no index precedes \(i\).
When \(s\ne i\) it is one precisely when \(s\) is the sole predecessor of \(i\).
Consequently the first \(s\) gets exactly two contributions, including for \(d=2\), and every other \(s\) gets zero.
This proves the factor \(1/2\) and gives constant evaluation one for \(DF\).

The affiliated addition map on the direct sum of the range modules has inverse given by the list of idempotents.
Both \(DF\) and the direct sum of its restrictions are already logarithmically controlled, so C1504 gives global logarithm zero.
It follows that \((DF)^{-1}\in\mathcal L\), and \(F\) is injective and hence a unit in the finite affiliated algebra.
The formula \((DF)^{-1}DW_s\) now gives global membership of every normalized entry and its rational formula in each corner.
For right normalization each entry uses the conjugated sum with the coefficient at its own index unchanged.
These rescalings all use the same oriented ratios up to scalars, so (5) applies jointly to the entries even though the sums may differ.
Applying the addition map again to a polynomial matrix and all its shifts proves (3) and the Brown formula with total mass equal to the matrix size.
The dimension weights sum to one by the module isomorphism, and a unique minimum of a linear functional must be a vertex.
Only nonzero ranges enter, so even \(\det D(e_i)=0\) has no effect when \(p_i=0\).

### The converse for noncollinear triples

For \(A_i=F^{-1}W_i\) the ratios are \(X_{ij}\), and \(\det(v_j-v_i,v_k-v_i)\ne0\) at each vertex \(i\) with other indices \(j,k\).
Thus C2025 applies with a nontrivial positive commutation scalar and the finite initial sum \(\sum A_i=1\).
It gives logarithmic units for all full combinations.
This justifies changing the scalings independently for the two tests.
Taking adjoints turns a right test into a left test with reciprocal commutation scalar, also allowed by C2025.

The idempotents of either triple commute with all the ratios of the other, since these are scalar multiples of their inverses.
Commutation with the other ratio sums gives commutation with their idempotents by C1988.
On a nonzero same-index intersection a ratio and its inverse would both lie in the corner logarithmic ring.
Its Brown probability would be \(\delta_0\) by dilation with the other ratio, contradicting finite logarithm.
For \(l\ne r\) and remaining index \(h\), the two controls give \(X_{lh}\) and \(X_{hr}\), the latter from \(W_rW_h^{-1}\) up to a scalar.
Their product is \(X_{lr}\).
If \(A=X_{lh}, B=X_{hr}\) and \(AB=\eta BA\), conjugating by \(AB^{-1}\) scales both by \(\eta\ne1\).
Choosing the contracting direction gives degrees \(1,1,2\) in (5).
Factoring the two sums at \(l\) and \(r\) gives constant evaluations \(e_l\) and \(e_r\), respectively.

In (7), \(T_i^+X_{ij}=T_j^+\) and \(T_j^-X_{ij}=\theta T_i^-\) with \(\theta>0\) from conjugation by \(W_j^{-1}\).
The right side therefore evaluates to
\[
   \mathbf1_{l=i}+\mathbf1_{l=j}+\mathbf1_{r=j}+\theta\mathbf1_{r=i}>0,
\]
since only one index lies outside \(\{i,j\}\).
This right side is globally in the logarithmic ring before recombination, and has finite logarithm by the corner calculation.
Multiplication of its inverse by \(Z\) on the right gives the required resolvent.
The argument uses no global integrability of an inverse ratio or of the idempotents.

### Projection and integral matrix

With \(V=WC\), the identity \(V^*V=1\) gives a bounded isometry whose affiliated image equals the graph because \(C\) is an affiliated unit.
The bounded entries of \(V\) are affiliated units and their ratios are the original ones conjugated by \(C^{-1}\).
C2025 gives injectivity of \(H_t=tV\) for each nonzero row.
Finiteness of its logarithm at any one nonzero row, even with missing terms, gives finiteness at every full row.
Then \(B_t=H_tH_t^*\) is injective and \(\ell(B_t)=2\ell(H_t)\), allowing \(-\infty\).
For a full row the column of right ratios without the scalar numerators is \(VH_t^{-1}\).
Applying \(V^*\) recovers \(H_t^{-1}\), proving both directions of the logarithmic test.

The cube of the rotation in C1990 inverts the three entries and preserves trace.
The three ratios in increasing index order are \(Y_0,Y_1,\lambda^{-3}Y_2\), using \(Q^{-1}PQ=\lambda^{-6}P\).
The single resolvent property therefore suffices by rotation and C1988, and it is one of the pair tests.
In the six consecutive ranges of C1990 the signs of those comparisons run through
\[
               +++,\quad -++,\quad --+,\quad ---,\quad +--,\quad ++- .
\]
These are six distinct total orders, each of dimension \(1/6\).
Each index comes first twice.
The right normalization in (3) applied to \(H_tH_{(1,1,1)}^{-1}\) thus gives the coefficient \(2/3\) in (4), with a divergent logarithm whenever a coordinate vanishes.
If the single test fails, even a finite partial combination would imply a finite full one and hence both triple tests, a contradiction.

In the six-factor construction of C1960 the two rows give \(X=T\otimes T^{-1}\) with \(T=P\otimes Q\otimes(PQ)^{-1}\) for the initial fractions.
The commuting permutations give \(R^3=\alpha\), so the two lifted actions are trivial and \(Y_0\) is \(T^{-1}\otimes T\) times an independent group unitary.
The inverse conjugator in the first slot dilates \(T^{-1}\), as required by C2003 (2) with \(m=1\).
Only this failure of the resolvent property is needed from C2003.

The two rows of \(L\) cut out the graph by the separate affiliated inverses of \(a_0,a_1\).
Since \(K_tV=(0,0,H_t)^{\mathsf T}\), the square matrix \(K_t\) is injective for \(t\ne0\).
For \(s>0\), \(V\) carries the spectral space of \(|H_t|\) up to \(s\) isometrically onto a space disjoint from the spectral space of \(|K_t|\) strictly above \(s\).
Projection onto the complementary low space is injective there, giving the threshold inequality with summed trace.
Integration against \(ds/s\) from zero to one transfers divergence of the negative logarithm.
Both matrices are bounded, and injectivity makes the omitted-zero convention agree with the full logarithm.
The torsion-free application remains conditional on the specified fractions and gives no completion of A0006 v2.

### Sources and limits

I checked the selected Claim inputs against [R1992](Yin_R_A1992_v1.md#finding), [R1463](Yin_R_A1463_v1.md#finding), [R1955](Yin_R_A1955_v1.md#finding), [R1957](Yin_R_A1957_v1.md#finding), [R1970](Yin_R_A1970_v1.md#finding), [R1927](Yin_R_A1927_v1.md#finding) and [R1068](Yin_R_A1068_v1.md#finding) at the uses below.
I found no missing source input at these interfaces.
I used the HS07 author-edition inspections in U001 and U002 for Lemmas 2.3–2.4, Propositions 2.5–2.6, Theorem 2.7 and Proposition 2.24 at statement and applicability depth without a fresh audit of the original proofs.
The finite corners use normalized traces before restoring their masses.
The comparison in C1114 is also proved directly here, and none of its group constructions is required.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2026 v1 statement](../../claims/Yin_C_A2026_v1.md#statement) | All lists and rescalings, both normalizations and matrix measures, the exact two-triple converse, graph dichotomy, six factors and conditional integral matrices. |
| [Finding](#finding) | [C2026 v1 argument](../../claims/Yin_C_A2026_v1.md#argument) | Whole proof including (5)–(7), restrictions and global inverses, complementary ranges, weights, graph isometry and the threshold transfer. |
| [Finding](#finding) | [C2025 v1](../../claims/Yin_C_A2025_v1.md#decision-reviewed-three-coefficients) | Injectivity at every nonzero row, propagation of finiteness, ratio restrictions and idempotents, polynomial linearization and module recombination. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Affiliated similarities of logarithmically controlled matrices, including singular matrices, and full-support rectangular intertwiners with summed traces. |
| [Finding](#finding) | [C1988 v1](../../claims/Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | All nonzero resolvent parameters, sign reversal, commuting idempotents and the open half-plane on each nonzero product range. |
| [Finding](#finding) | [C1990 v1](../../claims/Yin_C_A1990_v1.md#decision-reviewed-six-summands) | Lift and rotation on the six monomials, inversion at the third power and six ranges of dimension one sixth under the resolvent hypothesis. |
| [Finding](#finding) | [C2003 v1](../../claims/Yin_C_A2003_v1.md#decision-reviewed-independent-resolvents) | Equation (2) on the lifted letter with independent opposite tensor factors and an independent unitary. |
| [Finding](#finding) | [C1960 v1](../../claims/Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Specified six-factor realization from three ordinary fractions with commuting permutations and trivial lifted actions. |
| [Finding](#finding) | [C1114 v1](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Only the low singular space dimension comparison for an injective bounded matrix. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Matrix and corner logarithmic rings, full determinant multiplicativity and the logarithmic inverse criterion. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and uniqueness including singular shifts, triangular logarithms and trace weights. |
