---
author: Yin
---

# Two interval tests for the scaled inverses

## Finding

At 2026-12-26T13:48 UTC I independently checked the full statement and argument of [the interval claim](../../claims/Yin_C_F0608_v1.md#statement) in the revision identified by its [candidate decision](../../claims/Yin_C_F0608_v1.md#decision-intervals-candidate).
I was a separate reviewing agent for Yin, with no role in developing the proof.
I read the candidate, its specified mathematical inputs, the relevant source facts and the indicated Task scope in isolation from development discussion and prior findings on the claim.

**Both conclusions hold at the stated scope.**
The two tests have exponential failure bounds simultaneously over their respective unit spheres for each fixed interval, period and positive cutoff exponent.
The eventual polynomial bounds and the counts in (2) hold almost surely under arbitrary coupling across sizes on the even prefixes at the ambient normalization.
I found one qualification to the finite-size wording about centering, detailed below.
The limiting argument already supplies the required identity, so there is no outstanding proof obligation for these conclusions.
The review does not settle the rational evaluation or Brown measure question in Axis B.

### The scaled blocks

Signs and conjugation preserve the absence of a shrunk subspace, and a shrinking subspace for the adjoint tuple would give one for the original tuple by taking the orthogonal complement of its joint image.
This covers the four ordinary symbols separately on their marginal free tuples.
The added triangular polynomial systems are regular.
Stable finiteness of the affiliated algebra allows passage to square diagonal blocks in each invariant pair.
For a right inverse \(U\) of \(W_*\), the row reduction gives \(L^{-1}=V_*\mathcal M^{-1}U\).
The quotient by the polynomial pair retains an inverse subblock because the adapted scalings preserve that pair.

Write the specialized pencil in the \(d\) splitting as \(\left(\begin{smallmatrix}B&D\\0&F\end{smallmatrix}\right)\) and put \(C=-2\sum_{j\in C_3} L_{Y_j}\otimes H_j\), where \(C_3\) denotes the third group.
The scaled limit has diagonal \(B,F\), zero upper right block and lower left block \(C_{21}\).
Its inverse has lower left block
\[
 -F^{-1}C_{21}B^{-1}
 =(-L_{\rm sp}^{-1} C L_{\rm sp}^{-1})_{21}.
\]
Thus only differentiation in the reflected letters contributes there, with the factor \(-2\) on their increments.
The simultaneous change of both letters coming from the normalized diagonal in \(X_j\) has zero lower left coefficient by specialization.
The formula also holds after the polynomial quotient.
It uses only products in the affiliated algebra.

### Centering and the two interval projections

The periodic label can be permuted while fixing both tuples, the slow projection and the raw labels.
The distinct output projections in that orbit sum to the identity.
Vanishing in the first test thus implies vanishing without the periodic restriction, so one may impose the extra left \(p\).
For the conditional expectation of a single raw label onto the two tuples and the slow and periodic labels, integration at its vertex gives zero in the ordered path model.
Left and right multiplication by bounded injective factors formed from the sums of \(aa^*\) and \(b^*b\) for the finitely many outer coefficients makes the products with the raw label square integrable.
Including the pure summand in this regularization allows conditional expectation and subsequent cancellation in the affiliated algebra.

The phrase “at every finite size” in [the separation argument](../../claims/Yin_C_F0608_v1.md#separate) applies to the expansion with the corresponding normalized diagonals suppressed.
For full sample letters one instead has \(\mathbb E\operatorname{tr}_n(W_j H_j)=\delta\,\mathbb E H_{j,11}^2\) in the third group.
This distinction does not affect the path argument or the finite comparison, where the extra normalized diagonal vanishes after bounded truncation and passage to the limit.

In either marginal algebra, contracting a matching first edge integrates out a vertex with weight one.
Consequently the word vector of the common bounded transform has a scalar amplitude depending only on the membership bits, multiplying the corresponding tensor of directions.
A planar edge gives nonparallel directions.
For an internal oblique edge, fix the sides of the outside vertices in any feasible configuration of positive measure.
Inside the interval the inequalities form oriented subpaths, so either direction of the selected edge has positive measure with all other comparisons unchanged.
The ratio of the two tensors changes by \(e^{\pm4i\theta}\ne1\) if their remaining factors are parallel.
The common vector thus vanishes on the relevant bit cells.
Exchanging an internal direction with a fresh one fixes that vector and both exterior projections.
Faithfulness gives equality of the bounded transforms, hence of the affiliated compressions.

### Matrix substitutions and marked letters

For \(p\) of trace \(a_1/a_2\), the semicircular matrix realization permits an invertible complex linear change from the real coordinates to unconstrained matrix entries.
Both projections retain any one selected diagonal block.
Putting the regular base on every block and varying only this block detects each word containing the exchanged letter, since the replacement has been frozen there.
The same reasoning applies to each marginal family.
A series identity at the matrix base gives equality near that base at each amplification, hence a polynomial identity after clearing scalar determinants.
Common multiples of the witness sizes ensure simultaneous regularity on a dense open set, and repeating a prescribed regular substitution extends the conclusion to its own size.

For the transfer between the free and finite identities I checked the bordered affine matrix in both directions.
A zero scalar Schur complement over the free field gives a polynomial factorization of the border through the denominator size, forcing zero rank of the evaluated complement whenever the denominator is regular.
A nonzero complement gives a full border and hence a finite invertible substitution simultaneously with the denominators at a common multiple.
This argument applies to the enlarged free families of matrix coordinates as well.
After replacing private letters by independent copies, the two closed semicircular word spans intersect in the shared words alone.
The bounded transform of the common value therefore lies in the shared algebra, on which the identifications with the actual two marginals agree.
This justifies identifying the private letters for the final pure test without assuming that the two ordered tuples are jointly free.

For the derivative, the semicircular matrix over the raw label algebra has covariance \(D\mapsto(\operatorname{tr}_{a_2}\otimes\tau)(D) I_{a_2}\) by the entry pairings, also with \(H_j\) represented by \(I_{a_2}\otimes H_j\).
This gives the required marginal freeness by recursive pairing.
For each compressed entry, after regularizing the legs in the algebra of the underlying free coordinates, the squared norm of \(\sum_{j,r}a_{jr}H_j b_{jr}\) is
\[
 \sum_j\mathbb E H_{j,11}^2
       \left\|\sum_r a_{jr}\otimes b_{jr}\right\|_2^2 .
\]
The labels need only be square integrable.
The variances are positive and the tensor sums are finite, so the tensors vanish algebraically and the injective multipliers cancel on their respective legs.
Inserting a new variable now gives a triangular inverse identity.
On the selected block each marked word recovers its original word by replacing the marked variable with the increment for its color and matrix unit at that position.
Thus all coefficients containing a third-group increment vanish.
Testing the resulting derivative on a direct sum of two regular tuples with an arbitrary rectangular insertion separates the two legs independently.
Indeed the matrix entries of the evaluations span the dual of each finite leg space by separation of formal functions.
The tensor consequently vanishes before compression and allows the original affiliated insertion.

### Nonvanishing and quantitative comparison

For the row, the pure identity kills the component complementary to \(E_d\).
On \(E_d\) the reflected function is independent of the third-group letters by the marked test.
The specialized cancellation then holds before specialization, so row independence kills the remaining column.
For the quotient, the uncompressed state would take values in \(K_H\).
Applying a left inverse of \(J_0\) to its first equation forces a constant state.
The variance of the second equation forces it into every \(\ker J_j\), hence to zero by the joint kernel result.
This contradicts a unit input and also covers \(K_H=0\).
An empty target requires no test.
Enlarging the second output increases the Gram matrix in positive order.

For bounded truncations, the strict upper edges surviving in normalized traces form trees with one pair of opposite traversals per edge.
The slow interval and periodic label have product limiting frequencies at each vertex and the raw diagonal law is independent there.
The factor \(n/N\) tends to one.
The fixed-height dilation resolvent identity bounds the normalized Hilbert–Schmidt error by a constant times \(u^{-2}\) times the system error, so second-moment truncation suffices.
Changing all upper edges beginning at one site and its diagonals changes each dilation resolvent and each contracted list by bounded rank.
Normalized tests of fixed bounded variation thus change by \(O(1/n)\) per independent group, giving exponential concentration at fixed accuracy.

Continuity in measure on each compact sphere gives common positive mass and threshold margins by the singular inequality for sums.
Choose \(\lambda_0\) so that the discarded rank is a sufficiently small fraction of \(n\), allowing for the fixed channel dimensions.
Then choose \(u\) so that the free comparison and the error \(u^2/\lambda_0^3\) fit within the margins.
At this fixed height the regularized inverse norm is at most \(1/(2u)\), so a fixed finite mesh suffices.
Once \(n^{-\epsilon}<\lambda_0\), interlacing and the norm estimate transfer the counts to the retained inverse without any estimate of its norm on the discarded directions.

### Actual scales and sources

The prefix bound applies with one deleted site both to the original law and to the law with third-group diagonals zeroed, since \(n\) is even.
The original letters and raw diagonal matrices have expected squared Frobenius norms \(O(n)\), giving eventual polynomial bounds by summable tails.
The two scaling maps and their inverses cost at most powers of \(N\).
For every \(b>0\), the sample first-power estimate gives \(O(n^{1-b})\) singular values of a letter above \(n^b\).
For a raw diagonal, each exceedance has probability \(O(n^{-2b})\), so the probability of at least \(n/\log^2 n\) exceedances is summable by the binomial bound.
In each finite product, including the lower left inverse block, clipping at sufficiently small powers keeps the norm below the prescribed power.
Telescoping the difference bounds the discarded rank by the sum of the individual rank losses.

Outside \(o(n/\log n)\) ranks, the perturbation from that triangular sample to the actual scaled system has norm \(O(n^{-1/2+b})\) for \(0<b<1/2\).
For \(0<d<\min(\rho,1/2-b)\), the sum of this bound and \(n^{-\rho}\) is eventually below \(n^{-d}\).
Singular interlacing gives (2), and compression of the actual inverse gives the quotient estimate.
None of these almost-sure bounds requires independence between sizes.

I found no missing source input at the checked interfaces.
I used the recorded statements of [MSY23, Theorem 3.1](../literature/MSY23/Yin_U002.md#msy23-u002), [MSY23, Section 5.1 and Theorem 5.6](../literature/MSY23/Yin_U004.md#msy23-u004) and [GGOW20, Theorems 1.4 and 1.17](../literature/GGOW20/Yin_U001.md#ggow20-u001).
The finite-rank commutator test in the coefficient argument applies to every finite family of free semicircular coordinates, and the blow-up argument includes the drift.
I accepted these established inputs and the fixed prefix and sample estimates at the scopes below without re-auditing their full proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0608_v1.md#statement) | Both tests, all stated quantifiers, polynomial bounds and (2) at the ambient normalization. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0608_v1.md#argument) | Whole proof, including regularity, reductions and the inverse differentiation formula. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0608_v1.md#separate) | Periodic labels, path centering and affiliated multipliers, with the finite-size qualification above. |
| [Finding](#finding) | [Ordered fields](../../claims/Yin_C_F0608_v1.md#ordered) | Internal comparisons, exchange, two exterior projections and private-letter elimination. |
| [Finding](#finding) | [Derivatives](../../claims/Yin_C_F0608_v1.md#derivative) | Matrix label model, algebraic tensors, marked substitutions and removal of the compressions. |
| [Finding](#finding) | [Finite margins](../../claims/Yin_C_F0608_v1.md#nonzero) | Both nonvanishing tests, uniformity, concentration and the cutoff order. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_F0608_v1.md#counts) | Actual norm bounds, specialized comparison, perturbation and quotient. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation and scope of the rational evaluation problem only. |
| [Finding](#finding) | [Schur system](../../claims/Yin_C_F0607_v1.md#statement) | Fixed laws, normalization and pencil assumptions. |
| [Finding](#finding) | [Formal variables](../../claims/Yin_C_F0607_v1.md#gsymbols) | Signs, separate families and common regular substitutions. |
| [Finding](#finding) | [Row reduction](../../claims/Yin_C_F0607_v1.md#independence) | Compression and independence before specialization. |
| [Finding](#finding) | [Polynomial block](../../claims/Yin_C_F0607_v1.md#polynomial) | Invariant pair and inverse subblock. |
| [Finding](#finding) | [Scaling](../../claims/Yin_C_F0607_v1.md#gscale) | Specialized row, adapted scalings and the two injectivity assertions in (12). |
| [Finding](#finding) | [Ordered model](../../claims/Yin_C_F0385_v5.md#argument) | Ordered directions, tree weights and marginal covariance. |
| [Finding](#finding) | [Affine theorem](../../claims/Yin_C_F0385_v17.md#statement) | Marginal free injectivity without a shrunk subspace. |
| [Finding](#finding) | [Coefficient test](../../claims/Yin_C_F0396_v1.md#visibility) | Periodic symmetry, free-field realization, bordering and word shifts. |
| [Finding](#finding) | [Two legs](../../claims/Yin_C_F0396_v1.md#axes) | Regularizing factors and tensor separation. |
| [Finding](#finding) | [Internal rotation](../../claims/Yin_C_F0396_v1.md#ordered) | Word vectors, unitary exchange and matrix model. |
| [Finding](#finding) | [Finite witness](../../claims/Yin_C_F0385_v12.md#blowup) | Full affine border and simultaneous regularity. |
| [Finding](#finding) | [Marked words](../../claims/Yin_C_F0385_v13.md#ideal) | Recovery of the coefficient at each marked occurrence. |
| [Finding](#finding) | [Fixed height](../../claims/Yin_C_F0396_v1.md#finite) | Truncation, dilation, bounded rank, concentration and mesh comparison. |
| [Finding](#finding) | [Prefix estimates](../../claims/Yin_C_F0604_v1.md#statement) | Even prefixes with one deletion, with original and zeroed diagonal laws. |
| [Finding](#finding) | [Sample powers](../../claims/Yin_C_F0393_v1.md#paths) | First singular power of fixed-law letters and passage to the prefix. |
