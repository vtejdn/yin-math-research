---
author: Yin
---

# Observing the two scaled inverses on an interval

The [last-site comparison problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) involves a row of an inverse, its conjugate and its two transposes, with the original dependence between all these copies.
A raw diagonal may give a first derivative when a reflected letter agrees with the original one up to sign away from that diagonal.
We test the resulting row and a quotient of the system, allowing either end of the ordered list to supply the input interval.

<a id="statement"></a>
## Positive singular counts

Use the [fixed law and Schur system](Yin_C_F0607_v1.md#statement), including the [three groups of letters](Yin_C_F0607_v1.md#gsymbols), [independent observation row](Yin_C_F0607_v1.md#independence), [polynomial part](Yin_C_F0607_v1.md#polynomial) and [scaled matrices](Yin_C_F0607_v1.md#gscale).
Use \(n=N-1\) even old sites at normalization \(\delta=N^{-1/2}\).
The observation is \(c\), the two matrices are \(M_\delta,M'_\delta\), and \(P_H\) is projection off the fixed kernel \(K_H\) in the domain of the latter.
All channel coordinates refer to the fixed adapted bases with the Euclidean norms there.

Let \(p\) denote projection on sites \(i\) with \(i/n\) in any fixed positive-length interval \(J\subset(0,1)\) with rational endpoints.
For any fixed periodic residue class \(I\) put \(C_I=\pi_I(c\otimes I_n)\), where \(\pi_I\) restricts scalar outputs to \(I\).
Write \(G_\epsilon(M)\) for the inverse retaining only the singular values at least \(n^{-\epsilon}\), zero on the others, with \(\epsilon>0\) fixed.
For some \(a>0\), except with probability \(O(e^{-a n})\), each of the two matrices
\[
           C_I G_\epsilon(M_\delta)(t\otimes p),
         \qquad
           (P_H\otimes p) G_\epsilon(M'_\delta)(t'\otimes p)            \tag{1}
\]
has at least \(a n\) singular values at least \(a\), simultaneously over all unit channel columns \(t,t'\) in the respective target spaces.
A test with empty target space is vacuous.
One may enlarge the second output interval to any set containing the indicated interval by projection.
The constants can depend on the fixed interval, period, systems and laws.

With arbitrary coupling across sizes, both matrices \(M_\delta,M'_\delta\) and their inverses have polynomial norm almost surely eventually.
For each fixed \(\rho>0\) one has, for both matrices, almost surely,
\[
                   \#\{i:s_i(M)<n^{-\rho}\}=o(n/\log n).             \tag{2}
\]
The assertions about the whole inverse are separate from the exponential failure bound for (1).

<a id="argument"></a>
## Splitting the limit into pure and differentiated terms

To prove the tests, first take the free ordered model of [the ordered path calculation](Yin_C_F0385_v5.md#argument) with the independent raw diagonal labels of the third group and set \(\delta=0\) in the scaled coefficients.
Write \(s,\tilde s\) for the two tuples with the indicated signs absorbed, so their shared coordinates agree.
Use \(\mathcal G,\mathcal G'\) for the limiting inverses.
They exist in the affiliated algebra.
Indeed the specialized direct sum before reduction is regular there by free injectivity of each separate symbol, the diagonal changes of signs and conjugations and the triangular polynomial summands.
The row reductions and the indicated invariant pairs give square diagonal blocks of this system up to fixed basis changes.
In particular each ordinary diagonal symbol has no shrunk subspace and its signed or conjugate version is regular on a marginal free tuple by the [affine theorem](Yin_C_F0385_v17.md#statement).
A triangular operator of square blocks invertible in the affiliated algebra of a finite tracial algebra has invertible diagonal blocks there.
For instance injectivity implies injectivity on the first invariant block, which gives its affiliated inverse by equality of the source and target traces, and one can eliminate that block.
At \(\delta=0\) the scaled system has those specialized diagonal blocks with only a lower left raw diagonal term in the \(d\) splitting.

Each entry of \(\mathcal G\) is a sum of the following two types.

1. A sum \(f(s)+g(\tilde s)\) from separate rational functions of the two families.
2. A first derivative of a second-family rational function in the third-group letters, applied to the raw diagonals and multiplied by \(-2\).

Indeed the unscaled inverse is a channel compression by fixed maps of the original direct sum inverse, as follows by multiplying \(W_*\mathcal M=L V_*\) and using a right inverse of \(W_*\).
The same is true of its inverse subblocks defining the quotients.
In the scaled inverse only the lower left block in the \(d\) splitting has a factor \(\delta^{-1}\).
The corresponding unscaled block vanishes identically at specialization.
Replace \(Y_j\) by \(X_j-2\delta H_j\) in the third group keeping the \(X\)'s fixed.
The first derivative there is precisely the surviving lower left block, by differentiation of the inverse at the triangular specialized matrix, or direct block multiplication in the limiting system.
This is an algebraic identity of products with a single inserted raw diagonal.
No norm differentiability at an unbounded inverse is required.

<a id="separate"></a>
### Separating the diagonal insertions

We detail why vanishing of a scalar combination of these entries compressed on both sides by \(p\) forces the corresponding formal identities.
One can first remove an additional periodic projection on the left by permutations as in [the label argument](Yin_C_F0396_v1.md#visibility).
The pure sum and the derivative sum vanish separately.
Indeed the centered independent raw labels \(H_j\) have conditional expectation zero onto the algebra generated by the two tuples and the slow and periodic labels.
For bounded path polynomials this follows by integrating the centered independent label at the marked vertex of each closed path pairing, with every other factor independent of that label.
Equivalently the [ordered trace expansion](Yin_C_F0385_v5.md#argument) for bounded truncations with the corresponding normalized diagonals suppressed has zero expectation term by term at every finite size with one centered raw diagonal insertion.
Approximate in \(L^2\) for the raw diagonals and use density for the bounded tests.
When applying this to affiliated coefficients, first multiply on the two sides by bounded injective common denominators in that algebra making every outer coefficient and the pure sum bounded, as in the [two-leg argument](Yin_C_F0396_v1.md#axes).
After conditional expectation undo the two multipliers.

<a id="ordered"></a>
### The ordered fields with two interval restrictions

For \(p(f(s)+g(\tilde s))p=0\), use the [ordered intersection test](Yin_C_F0396_v1.md#ordered) with \(p\) on both sides.
Here are the changes and the resulting identity.
The bounded transform of \(p f(s)p=-p g(\tilde s)p\) belongs to both algebras with the same slow projection.
In the ordered path representation its vector for each color word has the corresponding product of creation directions times a function only of the membership bits of the vertices, by the calculation there.
In any bit pattern with a second-group edge internal to the interval, the two tensor directions are either nonparallel for a planar color or have nonconstant phase ratio for an oblique color.
For the latter, fix the other edge comparisons and reverse that internal comparison in the interval.
Both choices have positive measure whenever the pattern and the other comparisons are feasible, since within the interval the adjacent inequalities orient subpaths.
Comparisons with outside vertices can be preserved by keeping those vertices fixed on their respective sides.
Thus the corresponding vector vanishes on that bit pattern.
Exchanging the creation direction of that color with an extra free direction on edges internal to \(p\) preserves the bounded transform.
This gives (7) of the cited ordered test with an extra \(p\) on the left.

Represent \(p\) as a diagonal projection of rank \(a_1\ge1\) in size \(a_2\) with \(a_1/a_2\) its trace, and use the free semicircular matrix model there.
Only one of its selected diagonal blocks is needed for the word shifts.
Put a common regular matrix base on all diagonal blocks and all independent word increments on this one selected block.
Freeze the extra direction at the base of the replaced color.
The two exterior \(p\)'s retain the block.
All series coefficients of \(f\) containing any private second-group letter vanish by this test, and similarly for \(g\).
In particular the values are unchanged under replacement of those letters by a separate copy at simultaneous regular substitutions.
For this last implication the formal expansions at the common base in the two sets of variables agree, hence agree near that base at each amplification, and clearing scalar determinants and substituting the desired repeated blocks gives the identity by the matrix expansion used for the independent observation row.
One can thus replace the private letters of \(\tilde s\) in \(g\) by the corresponding letters of \(s\) for the pure test.
To justify this passage, consider the formal identity \(g(X_A,Y_B,X_C)=g(X_A,X_B,X_C)\) on a free tuple with independent copies of the private letters.
An identity of the indicated inverse combinations on all regular finite substitutions holds also on a free semicircular tuple with these independent letters.
Indeed a nonzero combination would make the augmented affine matrix with this Schur complement full over the free field.
By the [matrix substitution criterion](Yin_C_F0385_v12.md#blowup) the augmented matrix would admit a regular finite substitution, simultaneously with the denominators by polynomial openness at a common multiple.
This contradicts the finite identity.
The free-field identification with the semicircular model is the one in [the coefficient test](Yin_C_F0396_v1.md#visibility).
In that model the bounded transform of the common value of \(g\) belongs to the algebra of the shared semicirculars alone.
Indeed it belongs to both marginal algebras and their closed word spans intersect exactly in the closed span of the shared words by the free semicircular word basis.
The identifications with the two marginal semicircular tuples agree on this shared algebra, including its affiliated operators.
Finally the vanishing of \(p(f+g)(s)p\) gives the zero identity by the same selected diagonal block test with all letters varying.
Thus the sum is formally zero on the specialized alphabet.
The subscripts \(A,B,C\) in this paragraph refer to the first, second and third groups of letters.

<a id="derivative"></a>
### Detecting every marked occurrence

For the derivative terms only one tuple \(\tilde s\) is involved.
It is a free semicircular tuple free from the commutative label algebra by the scalar covariance calculation, with independent \(p\) and raw labels.
In the same finite matrix model realize the \(H_j\) as \(I_{a_2}\otimes H_j\) with their joint law free from all underlying semicircular coordinates.
This realizes the required joint law with \(p\).
Indeed the matrix semicircular covariance on a matrix of label entries is the scalar normalized trace including expectation of the label entries, times identity, by entrywise free Wick pairing.
Recursive pairing gives freeness from this label algebra.
In each entry of the compressed derivative, the centered raw labels therefore have vanishing algebraic tensor coefficients by the [two-leg calculation](Yin_C_F0396_v1.md#axes).
This allows arbitrary inserted variables in place of each raw label, after passage to the free field of the matrix coordinates.
More explicitly, bounded injective factors make the legs bounded, and the squared \(L^2\) norm is the sum of tensor squared norms weighted by the positive variances.
Cancel the injective factors on both legs.
Each zero algebraic tensor stays zero after insertion of a new variable.
The resulting products are inverse blocks of triangular linear systems, so the [finite substitution proof](Yin_C_F0396_v1.md#visibility) applies.
Again take all blocks at a common regular base with arbitrary increments only on one selected diagonal block.
Reading that entry isolates the derivative identity of the original function at the base, with arbitrary marked increments.
Every third-group occurrence is detected because the marked word and its position determine the original word, exactly as in the [diagonal derivative proof](Yin_C_F0385_v13.md#ideal).
Thus vanishing with the projections implies zero derivative formally, and in particular vanishing without the projections.
For the latter implication one can test the derivative on two independent regular finite tuples in a block diagonal sum with an arbitrary inserted rectangular block between them in the marked direction.
All matrix coefficient evaluations of the corresponding algebraic tensor on the two tuples vanish.
Such evaluations separately span the duals on the finite-dimensional spaces of the legs since finite evaluations separate the formal functions by definition.
Hence this tensor is zero, also after evaluating both legs on \(\tilde s\) by the preceding finite identity criterion.
The zero tensor allows insertion of the actual raw label, whether bounded or affiliated.

<a id="nonzero"></a>
## The two tests and their finite margins

For the scalar row \(c\mathcal G\) these two conclusions imply linear independence of its coordinates.
The pure part is the specialized inverse row on the complement of \(E_d\), where independence was already proved.
The derivative part is evaluated on \(e\in E_d\), for which the two pure functions cancel after specialization.
Zero derivative of its second-family function forces that function to be unchanged by replacing its third-group letters by independent copies, by the marked word test and the regular-base identity argument above.
Hence the original unspecialized sum on \(e\) is itself zero, forcing \(e=0\) by the unspecialized independence of the inverse row.
This proves the first test at the free level, since right restriction followed by left restriction still detects every input after removing the periodic class.
For the second, \(pP_H\mathcal G't'p=0\) first implies \(P_H\mathcal G't'=0\) by applying the two conclusions entrywise.
Then \(\mathcal G't'\) has values in \(K_H\) and the limiting equation on this subspace is just multiplication by (12) of the scaled construction.
Its first block \(J_0\) forces the state to be a constant column, and the second block with the independent centered diagonals forces that column to be zero.
This contradicts \(\|t'\|=1\).

The [fixed-height comparison](Yin_C_F0396_v1.md#finite) applies also with the simultaneous slow, periodic and raw diagonal labels here.
For bounded inputs the opposite traversals of each edge in a leading tree give the same ordered covariances as before, and the factors at each vertex include the joint raw diagonal moments independent of the order and periodic labels.
The coefficients converge in finite dimension, so the polynomial, dilation resolvent and \(L^2\) truncation arguments there transfer the two tests.
A single row group change still has bounded rank effect on every fixed list.
Compactness on the indicated channel spheres and the bounded norm at fixed positive height give the uniform margins and exponential failure.
These are assertions at fixed accuracy, followed by removal of a small fixed rank fraction for the powers used as singular cutoffs.

For clarity, the limiting list in each test depends continuously in measure on the channel column, since the entries are fixed affiliated elements.
Every nonzero list has a positive spectral mass above a positive singular threshold.
By the singular inequality for sums, a smaller positive margin in count and threshold persists in a neighborhood, so a finite cover gives common margins.
At a small fixed singular cutoff \(\lambda_0\) each system loses an arbitrarily small fraction of directions, with exponential fixed-accuracy failures by the cited comparison, since the respective limiting systems are injective.
On the remaining directions the fixed-height inverse at height \(u\) differs from the retained inverse by at most \(u^2/\lambda_0^3\) for large \(n\), once \(n^{-\epsilon}<\lambda_0\).
Choose the cutoff first, then the height.
Convergence in measure to the free inverse as \(u\downarrow0\) on the finite list of channel basis vectors is uniform on the sphere after allowing the sum of the discarded ranks.
A fixed finite mesh at the chosen height suffices on the sample by the norm bound at that height.
This gives (1) with the stated order of quantifiers.

<a id="counts"></a>
## Low singular counts at the actual scale

We record the old bounds needed here because the scaled system is no longer an ordinary Wigner pencil.
On the old prefix it and its quotient have polynomial norm and polynomial inverse norm almost surely eventually.
For the unscaled system the inverse is a fixed channel compression of a direct sum of the four original inverses and polynomial entries.
Apply the [polynomial inverse bound](Yin_C_F0604_v1.md#statement) to the original pencil and take its adjoints, conjugates and transposes.
The diagonal scalings cost only powers of \(N\).
The quotient inverse is a fixed subblock of the resulting inverse.

The counts (2) also hold for these systems at every fixed power.
First evaluate the specialized direct sum with third-group diagonal entries zero.
Its inverse has norm at most \(n^\rho\) up to \(o(n/\log n)\) ranks for every \(\rho>0\) by the same prefix count on the original pencil with these diagonals zero and the [sample power bound](Yin_C_F0393_v1.md#paths) on the polynomial factors.
Indeed one may replace each letter in a polynomial by a version clipped above \(n^{\rho'}\), with rank cost of this order, choosing \(\rho'\) sufficiently small.
The bound passes to the specialized inverse after row reduction and to each diagonal inverse in the \(d\) splitting by fixed compressions.
Restore the raw lower left block in the limit form of the scaled system, still at the original sample, keeping zero normalized diagonals in the third group there.
The inverse uses one additional product of those two diagonal inverses with a linear combination of raw \(H_j\).
The counts above \(n^{\rho'}\) for each raw \(H_j\) are \(o(n/\log n)\) almost surely by the second moment and the binomial tail.
Consequently this triangular matrix has (2) at every power.
The actual scaled matrix differs from it by terms with coefficients \(O(\delta)\) times identity, old letters and raw diagonal matrices.
These errors have norm \(O(n^{-1/2+\rho'})\) up to \(o(n/\log n)\) ranks, by the same estimates.
Comparing at a smaller positive exponent than \(1/2-\rho'\) gives the desired count, and larger exponents follow by inclusion.
For the quotient use the inverse subblock again.

## Current assessment

[Selected decision](#decision-intervals-reviewed)

## Assessment history

### Decision intervals-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:39 |
| status | open |
| reason | The ordered fields and raw diagonal derivatives give two proposed tests for the scaled inverse. Independent inspection of these deductions and of the finite comparisons is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Inverse observations](#statement) | Both positive singular counts at fixed intervals, norms and low singular counts on ambient even prefixes. |
| argument | [Free model](#argument) | Whole proof starting from the scaled matrices and decomposition of the limiting inverse. |
| support | [Separation](#separate) | Raw diagonal insertions and bounded common multipliers. |
| support | [Private letters](#ordered) | Ordered intersection with an interval projection on both sides, matrix bases and formal identities. |
| support | [Marked terms](#derivative) | Matrix model for the diagonal labels, tensor identities and derivative substitutions. |
| support | [Finite tests](#nonzero) | Detection of the two systems and exponential fixed-accuracy comparison. |
| support | [Low counts](#counts) | Actual polynomial bounds and the singular lists through the diagonal rescaling. |
| support | [last-site comparison problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation in the rational evaluation question. |
| dependency | [fixed law and Schur system](Yin_C_F0607_v1.md#statement) | System and law conventions. |
| dependency | [three groups of letters](Yin_C_F0607_v1.md#gsymbols) | Letters, signs and specialization. |
| dependency | [independent observation row](Yin_C_F0607_v1.md#independence) | Inverse row functions and independent coordinates before specialization. |
| dependency | [polynomial part](Yin_C_F0607_v1.md#polynomial) | Invariant polynomial pair and quotient coordinates. |
| dependency | [scaled matrices](Yin_C_F0607_v1.md#gscale) | Diagonal derivative, projection and scaling identities. |
| dependency | [ordered trace expansion](Yin_C_F0385_v5.md#argument) | Ordered path representation and single centered insertions. |
| dependency | [affine theorem](Yin_C_F0385_v17.md#statement) | Free injectivity on each separate family. |
| dependency | [finite substitution proof](Yin_C_F0396_v1.md#visibility) | Finite matrix tests, free field realization and word shifts. |
| dependency | [two-leg calculation](Yin_C_F0396_v1.md#axes) | Elimination of common denominators and diagonal tensor tests. |
| dependency | [ordered intersection test](Yin_C_F0396_v1.md#ordered) | Ordered path intersection and internal rotation. |
| dependency | [matrix substitution criterion](Yin_C_F0385_v12.md#blowup) | Finite witnesses for full affine systems. |
| dependency | [diagonal derivative proof](Yin_C_F0385_v13.md#ideal) | Detecting every marked occurrence from its derivative. |
| dependency | [fixed-height comparison](Yin_C_F0396_v1.md#finite) | Fixed heights, simultaneous labels, concentration and rank deletions. |
| dependency | [polynomial inverse bound](Yin_C_F0604_v1.md#statement) | Original-scale even prefix bound and low counts. |
| dependency | [sample power bound](Yin_C_F0393_v1.md#paths) | Upper tail ranks for each letter in a polynomial. |

### Decision intervals-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:51 |
| status | proved |
| reason | The independent review verifies the matrix substitutions, the two ordered tests, the marked derivative and the transfer at a fixed cutoff. The finite centering illustration now explicitly uses the zeroed normalized diagonals as in that review. The free conditional expectation argument and both test conclusions are unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Inverse observations](#statement) | Both positive singular counts at fixed intervals, norms and low singular counts on ambient even prefixes. |
| argument | [Free model](#argument) | Whole proof starting from the scaled matrices and decomposition of the limiting inverse. |
| support | [Separation](#separate) | Raw diagonal insertions and bounded common multipliers. |
| support | [Private letters](#ordered) | Ordered intersection with an interval projection on both sides, matrix bases and formal identities. |
| support | [Marked terms](#derivative) | Matrix model for the diagonal labels, tensor identities and derivative substitutions. |
| support | [Finite tests](#nonzero) | Detection of the two systems and exponential fixed-accuracy comparison. |
| support | [Low counts](#counts) | Actual polynomial bounds and the singular lists through the diagonal rescaling. |
| support | [last-site comparison problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation in the rational evaluation question. |
| dependency | [fixed law and Schur system](Yin_C_F0607_v1.md#statement) | System and law conventions. |
| dependency | [three groups of letters](Yin_C_F0607_v1.md#gsymbols) | Letters, signs and specialization. |
| dependency | [independent observation row](Yin_C_F0607_v1.md#independence) | Inverse row functions and independent coordinates before specialization. |
| dependency | [polynomial part](Yin_C_F0607_v1.md#polynomial) | Invariant polynomial pair and quotient coordinates. |
| dependency | [scaled matrices](Yin_C_F0607_v1.md#gscale) | Diagonal derivative, projection and scaling identities. |
| dependency | [ordered trace expansion](Yin_C_F0385_v5.md#argument) | Ordered path representation and single centered insertions. |
| dependency | [affine theorem](Yin_C_F0385_v17.md#statement) | Free injectivity on each separate family. |
| dependency | [finite substitution proof](Yin_C_F0396_v1.md#visibility) | Finite matrix tests, free field realization and word shifts. |
| dependency | [two-leg calculation](Yin_C_F0396_v1.md#axes) | Elimination of common denominators and diagonal tensor tests. |
| dependency | [ordered intersection test](Yin_C_F0396_v1.md#ordered) | Ordered path intersection and internal rotation. |
| dependency | [matrix substitution criterion](Yin_C_F0385_v12.md#blowup) | Finite witnesses for full affine systems. |
| dependency | [diagonal derivative proof](Yin_C_F0385_v13.md#ideal) | Detecting every marked occurrence from its derivative. |
| dependency | [fixed-height comparison](Yin_C_F0396_v1.md#finite) | Fixed heights, simultaneous labels, concentration and rank deletions. |
| dependency | [polynomial inverse bound](Yin_C_F0604_v1.md#statement) | Original-scale even prefix bound and low counts. |
| dependency | [sample power bound](Yin_C_F0393_v1.md#paths) | Upper tail ranks for each letter in a polynomial. |
| review | [Independent review](../audits/reviews/Yin_R_F0612_v1.md#finding) | Independent review of the two scaled inverse observations, polynomial bounds and small singular counts. |
