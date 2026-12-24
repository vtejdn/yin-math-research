---
author: Yin
---
# A full norm neighborhood excluding restrictions from smaller matrices

The obstruction to an exact finite-index restriction in [C1621](Yin_C_A1621_v1.md#statement) persists under small errors in the full group norm, even when the groups, coset actions and changes by group elements vary.
For the kernel test we may first stabilize by invertibles and apply any fixed invertible changes over the full algebra.
We give integral examples with arbitrarily large losses per coordinate on one finitely presented torsion-free group, invertible on every regular \(\ell^p\) space with \(1<p<\infty\).

I obtained these results for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I use the full representation test of C1621 and the summable inverses of [C1620](Yin_C_A1620_v1.md#statement).

## Statement

### Approximate full restrictions

Let \(\Gamma\) be a finitely generated group.
Suppose \(X\in M_N(C^*(\Gamma))\) satisfies the [spectral condition of C1621](Yin_C_A1621_v1.md#full-restrictions-and-the-spectral-test), so for some \(\lambda\ge0\) and fixed unit vector \(w\) we have
\[
           \ker(X_\pi^*X_\pi-\lambda I)
                         =w\otimes\operatorname{Fix}\pi                \tag{1}
\]
in every unitary representation.
Here and below \(C^*\) of a group denotes its full group algebra.

Consider matrices \(Y\) obtained by full restriction as in C1621, including independent row and column permutations and group changes, from a square template of size \(k\) on a torsion-free group \(G\), at index \(d\) with \(kd=N\).
Allow any template over \(C^*(G)\), extending the restriction by continuity.
Compare \(X,Y\) over the full algebra of any common overgroup \(\Omega\), with no requirement that \(Y\) already lie over \(\Gamma\).
There is a constant \(\delta_X>0\) such that
\[
         \|Y-X\|<\delta_X
         \quad\Longrightarrow\quad
         \Gamma\text{ is isomorphic to an index }d\text{ subgroup
         of a finitely generated subgroup of }G .                    \tag{2}
\]
In particular the bounds in [C1621 (2)](Yin_C_A1621_v1.md#the-index-bound) hold under the same hypotheses on \(\Gamma\).

One may first replace \(X\) by a direct sum with any fixed square block over \(C^*(\Gamma)\) having no such eigenvalue for its input Gram in any representation, then make arbitrary fixed unitary changes on both sides over this algebra.
At \(\lambda=0\) arbitrary fixed invertible changes are allowed, in particular after adjoining any fixed invertible block.
The neighborhood may depend on the resulting matrix.
For an integral target \(X\) itself, the implication holds even if one assumes only that the supremum of the absolute errors of individual group coefficients over all positions and elements of \(\Omega\) is strictly below \(1/2\).
Use the coefficients in the regular action in this last assertion.

### Matrices with large negative logarithms

There is one three-generator finitely presented torsion-free group \(\Gamma\) and a sequence of integral \(N\)-square matrices \(Z\) on it with \(N\to\infty\) such that
\[
       \mathcal P_\Gamma(Z)\le -N^{1+\gamma}
\]
for some \(\gamma>0\), using the summed trace and the regular logarithm.
Each row and column has at most 54 signed terms, counting repetitions.
For every \(1<p<\infty\), \(Z\) has an inverse on \(\ell^p(\Gamma)^N\) in the operator norm closure of matrices over the group ring for this action.
On \(\ell^1\) and \(\ell^\infty\) it has no bounded inverse.

For each of these matrices, also after the fixed stabilizations by invertibles and invertible changes above, (2) forces \(d=1\) throughout the stated neighborhood.
The same is true with the coefficient bound before these changes.
No assertion is made for a window of a restriction, for approximation of only a part of the spectrum, or for arbitrary changes given only in the regular representation.

## Argument

### Passing to finite sums supported in the target group

Every inclusion of groups gives an isometric inclusion of full group algebras.
Indeed every representation of the subgroup occurs on restriction of a representation of the larger group by the coset construction in [C1621](Yin_C_A1621_v1.md#forcing-a-single-orbit).
This also proves the matrix norm assertion.
Projection of finite sums onto any subgroup is contractive in the full norm, since in this induced representation the compression to the original coset is precisely evaluation of that projection.
The same is true of projection onto a left coset by translation.
The restriction homomorphism in the statement is contractive because group elements go to unitary permutation matrices with group entries, with the multiplication rule given by cancellation of the intermediate representatives.
The subsequent permutations and group changes are isometries on matrices.

If (2) fails there are approximations with errors tending to zero but with no required subgroup at each step.
Replace each template by a finite sum at a further cost tending to zero.
We next remove a term from the template whenever one of its lifted copies after group changes has label outside \(\Gamma\).
This too has cost tending to zero, as can be seen as follows.

Fix an original position, and partition its sum according to the permutation of the \(d\) sheets induced by the label \(g\).
Each nonempty part corresponds to a coset of the kernel of that permutation action on \(G\).
In any one sheet \(s\) this part contributes to a single position after all changes, and its label map has the form \(g\mapsto a_s g b_s\) for two fixed elements of \(\Omega\) depending on the part and the position.
Its contribution is obtained by projecting the entry at that position onto the translated coset in \(\Omega\).
That translated coset is a left coset of a conjugate subgroup.
Indeed distinct permutations contributing in the same position use the same \(a_s,b_s\), and no other original position contributes there.
Thus the part violating membership in \(\Gamma\) at sheet \(s\) has norm at most twice the approximation error, by applying the coset projection to the complement of the subgroup projection of that entry.
The latter complement kills the entry of \(X\).

To count each deletion once, retain in this bad part only terms good on all earlier sheets.
Within the chosen permutation part each earlier condition cuts the labels by a set \(a_{s'}^{-1}\Gamma b_{s'}^{-1}\), again a coset, so cannot increase the norm when applied on the original labels.
Transport back and forth uses only multiplication by unitaries.
Summing the costs for the at most \(k^2 d!d\) choices gives a bound depending only on \(N\) times the error.
Contractivity of restriction then proves the assertion.
We now have finite lifted matrices over \(\Gamma\) converging to \(X\) in its own full norm.
All the original groups and indices are unchanged.

### Approximate eigenvectors in varying representations

Let \(\pi_j\) be representations of \(\Gamma\) and \(v_j\) unit vectors with \(N\) coordinates satisfying
\[
                        \|(X_{\pi_j}^*X_{\pi_j}-\lambda I)v_j\|
                                      \longrightarrow0 .
\]
Then the distance to \(w\otimes\mathcal H_{\pi_j}\) tends to zero, and every coordinate of \(v_j\) is asymptotically invariant under each fixed group element.
Indeed, on any subsequence pass to a further subsequence where all pairwise inner products of the translates of the coordinates converge, using countability.
The limiting positive semidefinite Gram form gives a Hilbert space after quotient by the null space and completion.
Translation of the symbols preserves the form, giving a unitary representation and limiting coordinates of total squared norm one.
Norms after application of any fixed group-ring matrix converge by construction.
This extends to the full group algebra by uniform approximation.
Thus the limiting vector satisfies (1) and has the asserted properties.
Both tests, orthogonal projection off \(w\) on the first factor and differences by fixed group elements, are detected by the limiting inner products.
This proves the claim on the whole sequence.
The same conclusion holds when using the approximating matrices in the residual, by full norm convergence.

### The orbit argument with errors

Pass to a subsequence so that the partitions of the input positions into lifted components of the incidence graph are fixed.
At augmentation the limiting Gram preserves each component subspace.
The simple eigenvalue in (1) therefore has its vector \(w\) on a single component.
On this selected component the vector \(w\) has residual tending to zero at augmentation for the finite approximants.

For each approximant let \(\Lambda_j\le\Gamma\) be the group of return labels in this component, with any chosen root.
As in [the tree normalization of C1621](Yin_C_A1621_v1.md#following-a-connected-component), tree changes over \(\Gamma\) put all its labels in \(\Lambda_j\) and leave augmentation unchanged.
In the representation on \(\ell^2(\Gamma/\Lambda_j)\), tensor the selected vector with the identity coset vector and undo the tree change on the input.
This gives a unit vector with the same residual, and its coordinates have the form \(w_i\delta_{x_{ij}}\) for individual cosets \(x_{ij}\).
Choose any \(i\) with \(w_i\ne0\).
The approximate invariance just proved forces this coset to be fixed eventually by each generator, since any move costs \(\sqrt2|w_i|\).
There are finitely many generators, so eventually \(\Lambda_j=\Gamma\).

Let \(D_j\le G_j\) be the return group downstairs and \(L_j\le D_j\) the stabilizer of the selected root sheet.
By the exact group calculations of C1621, \(\Lambda_j\simeq L_j\) and the evaluation on the permutation representation of \(D_j/L_j\) gives the selected component at augmentation.
If there is any other orbit over the same template component, [C1621's isometry for a second orbit](Yin_C_A1621_v1.md#forcing-a-single-orbit) intertwines the matrix and its adjoint into that other component after evaluation in a suitable representation of \(\Gamma\).
It uses restriction of that permutation representation to the other stabilizer and induction from its return subgroup to \(\Gamma\).
It therefore carries the unit vector and its Gram residual there without changing either norm.
Along infinitely many such indices this contradicts the preceding distance assertion, since vectors on another component are perpendicular to \(w\otimes\mathcal H\).
Eventually there is only one orbit, so \([D_j:L_j]=d_j\).
The group \(D_j\) is finitely generated from the finite template.
This contradicts the choice of approximations and proves (2).
The allowed stabilizations and changes preserve (1) with a possible change of vector, as in C1621, because entries act by augmentation on the fixed space.

For the coefficient assertion one can use finite templates by approximation in norm with error smaller than the strict margin.
The coefficient of each lifted term is precisely its template coefficient after collecting equal labels, since the maps on a fixed position and sheet are injective and different input sheets give different columns.
Rounding every coefficient to its nearest Gaussian integer in the template thus gives \(X\) exactly on lifting and applying the group changes.
Every coefficient that occurs has a unique such nearest value by the margin.
The exact assertion follows from C1621, with no need for a uniform norm estimate for this rounding.

### The logarithm and the regular inverses

Take the group \(\Gamma=V_* *\langle u\rangle\) of [C1621](Yin_C_A1621_v1.md#cubic-matrices), with infinitely many ends, nonfree and generated by three elements.
Apply that construction with fixed girth at least four to the [pencils of C1620 (2)](Yin_C_A1620_v1.md#size-depth-and-inverse-norm) on \(V_*\) with \(\theta=2/409\).
Their summable inverses imply full invertibility.
For the resulting cubic biadjacency \(B\) put \(Z=B(9I-B^*B)\).
Then (1) holds at zero for \(Z\), and (2) forces \(d=1\) by C1621.
The logarithmic correction there is \(O(N)\), while \(N\) lies between the input size and a fixed multiple of it.
Thus one can take \(\gamma=\alpha/410\) with \(\alpha\) of C1620 by discarding small sizes.
The bound of 54 is that of C1621.

The inverse of \(B\) is absolutely summable because the [elimination factors in C1483](Yin_C_A1483_v1.md#matrix-comparison) and their inverses outside the input matrix have finite support, also after replacing the second free letter by \(huh^{-1}\) as in C1621.
It is approximable by finite sums in every regular \(\ell^p\) operator norm by summing the norms of the translations.
Write \(C=B^*B/9\).
It is a symmetric nonnegative matrix on the countable set of spatial coordinates, with each row sum one.
By the regular gap of C1621 its \(\ell^2\) norm is some \(r<1\).
For \(2\le p<\infty\), Jensen's inequality gives pointwise
\[
           |C^j f|^{p/2}\le C^j(|f|^{p/2}),
           \qquad
           \|C^j f\|_p\le r^{2j/p}\|f\|_p
\]
by taking the \(\ell^2\) norm and then the power \(2/p\).
For \(1<p<2\) use the conjugate exponent and symmetry by duality.
The geometric series for \((I-C)^{-1}\) thus converges in each indicated operator norm, proving the inverse assertion for \(Z\).
At infinity the constant vector lies in the kernel.
On \(\ell^1\) every output has total sum zero since all row and column sums of \(B\) are three and \(C\) preserves the total sum.
This excludes a bounded inverse at both endpoints.

## Current assessment

[Selected decision](#decision-reviewed-norm-restrictions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:40 |
| status | open |
| reason | The simultaneous deletions, limits in varying representations, stabilized test and integral examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A neighborhood test for full restrictions in varying ambient groups, stabilization and fixed changes, a coefficient version for integral targets and sparse examples with large losses and inverses on the open range of exponents. |
| argument | [Argument](#argument) | Remove the terms with labels outside the group by contractive coset projections, pass to limits of almost eigenvectors, force a single orbit, round coefficients for integral targets and estimate the regular inverses by Jensen’s inequality. |
| dependency | [C1621](Yin_C_A1621_v1.md#decision-reviewed-full-restrictions) | Return groups, the second orbit isometry and induced representation, changes, index bound, cubic matrices, gap and logarithm. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Summable inverse pencils with superlinear logarithmic losses on the fixed group. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Finite support of all auxiliary factors and inverses in the graph construction. |

### Decision reviewed-norm-restrictions

| Field | Value |
| --- | --- |
| date | 2026-12-24T09:43 |
| status | proved |
| reason | I accept the proof after checking the common group approximations, the use of fixed generators on a moving coset vector, the transfer of a residual and the inverse estimates on the open range of exponents against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A neighborhood test for full restrictions in varying ambient groups, stabilization and fixed changes, a coefficient version for integral targets and sparse examples with large losses and inverses on the open range of exponents. |
| argument | [Argument](#argument) | Remove the terms with labels outside the group by contractive coset projections, pass to limits of almost eigenvectors, force a single orbit, round coefficients for integral targets and estimate the regular inverses by Jensen’s inequality. |
| dependency | [C1621](Yin_C_A1621_v1.md#decision-reviewed-full-restrictions) | Return groups, the second orbit isometry and induced representation, changes, index bound, cubic matrices, gap and logarithm. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Summable inverse pencils with superlinear logarithmic losses on the fixed group. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Finite support of all auxiliary factors and inverses in the graph construction. |
| review | [R1584](../audits/reviews/Yin_R_A1584_v1.md#finding) | Independent inspection of the full statement, both approximation criteria, the integral examples, stabilizations and inverse claims including the endpoints. |
