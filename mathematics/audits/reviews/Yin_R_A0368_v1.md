---
author: Yin
---

# Independent review of twisted polynomial coefficients and rank limits

## Twisted polynomials

At 2026-12-13T03:10 UTC I completed the independent mathematical inspection for Yin of the working revision identified by [C426 v1, decision of 03:06 UTC](../../claims/Yin_C_A0426_v1.md#decision-twisted-polynomials).
I was a separate reviewing agent with no role in developing or repairing the proof.
The assignment supplied the fixed candidate, review scope, human objective and operational conditions.
I reconstructed the argument from the candidate and mathematical inputs without the development dialogue, drafts, defenses or prior verdicts on C426.
I consulted earlier independent findings on the supporting results after forming my initial findings.

I find both statements proved at the stated scope, including the fixed rectangular matrix conclusion.
The ordinary rank lemma permits arbitrary fields and \(1\le r\le4\).
The polynomial construction requires a torsion-free sofic group already satisfying complex strong Atiyah and the indicated condition on the filtration quotients.
The four-dimensional bound applies to each small factor, with separate provision for finite image.
The proof gives neither a general five-variable rank lemma nor an identification of the fraction ring with an affiliated closure for a group extension.
It leaves the unrestricted [Atiyah](../../tasks/Yin_T_A0001_v1.md#contract), [zero-divisor](../../tasks/Yin_T_A0002_v1.md#contract) and [kernel projection](../../tasks/Yin_T_A0003_v1.md#contract) questions open.

### The ordinary rank lemma

Over the fraction field, independent columns stay independent on restriction to polynomial inputs, and projection to independent rows detects every image vector.
These give (1) with different dimensions \(h_{n-m}\) and \(h_n\).
Each cluster value of the bounded generic ranks therefore squeezes \(A-H(n)/h_n\) to that value as \(n\) increases.
This proves convergence before the integrality argument, also for \(r=1\).
If \(A=0\) or \(B=0\) the rank vanishes, and no growth of \(N_i\) is required in any case.

Since \(m>0\), the cokernel has \(AN_i\) minimal generators in degree zero.
Its first syzygy module is generated in degree \(m\), including when some of the given columns are redundant.
Positivity of the pure decomposition forces these same shifts in every occupied first and second column.
Normalizing at column zero and dividing by \(N_i\) gives total mass \(A\).
Multiplication of the Hilbert series by \((1-t)^{r-1}\) leaves the cumulative alternating sums \(F_d\), including the constant one for the free diagram.
At each nonfree diagram interpolation at zero makes the final sum zero.

The diagonal subsequence of prefix masses yields a measure even when the last several shifts escape together.
At each node the sum of the limiting child masses is bounded by the limiting parent mass by taking finite subsums first.
The differences exhaust the mass by finite depth.
For \(d_j\le n\), a factor from a shift above \(L>2n\) differs from one by at most \(2n/L\), and every other factor is at most \(n+1\).
Thus truncating the lists gives uniform approximation at each fixed \(n\), proving (2) without a uniform bound on the individual Betti tables.

I checked (3) on each interval.
The contribution of \(1\) and \(b_1\) before the last shift is bounded by a constant depending on \(m\) per place, sufficient for lengths \(s\le2\).
On \([a,b)\), the possible fourth shift contributes a factor at most \(a+1\) to \(b_2\), absorbed by \((a+1)/(a-m)\le m+2\).
The remaining \(b/(b-a)\) sums to at most \(b\) if \(b\le2(M+1)\), and is below two whenever the other case contributes.
On \([b,c)\), cancellation leaves magnitude \(b_4\), with
\[
 (c-b)b_4=\frac{mab}{(c-m)(c-a)}
 \le m(m+1)b
\]
by \(a/(c-a)\le c\) and \(c/(c-m)\le m+1\).
Here \(b\le M\) whenever the interval contributes.
The normalized absolute sums for each nonfree diagram tend to zero and are bounded uniformly, so integration gives (4).
Integer differences then force \(w\) to be integral.
For \(r=1\) the already convergent \(H(n)\) has this Cesàro limit, and otherwise the summation kernel in the proof is \(O_r((n+1)^{r-2})\), giving error \(o(h_n)\).
Thus \(\alpha=A-w\).
The proposed five-variable list gives \(b_2\) of order \(a^2\) already at \(M=a\), defeating precisely (3).

### Specialization and the same finite models

The finite scalar data generate a finite separable extension of a rational function field, and a linear combination separating all embeddings has degree equal to that extension degree.
Clearing denominators and inverting the discriminant makes the power basis free and gives distinct roots after each sufficiently late specialization.
The successive high degrees prevent a fixed nonzero denominator polynomial from vanishing, by applying the degree test to its nonzero coefficients in the remaining variables at each step.

After restriction of scalars the rank is multiplied by \(e\), and the fixed clearing factor affects no rank.
For a full current minor, a drop of \(l\) leaves at least \(l\) rows divisible by the reducing prime after unit pivots in the localization.
Primality removes the local denominator.
The coefficient norm bound from the sparse row sums forces \(p_i^l\le C_1^N\) at the first step, and the degree bound forces \(lp_i=O(N)\) at each subsequent step.
After splitting, every branch loses a nonnegative amount of rank because larger minors were already zero.
Their sum bounds the loss for any chosen root.
This proves (5) uniformly in the sizes, even when the joint finite image depends on the specialization.
The constants may depend on the fixed matrix or degree.

The diagonal enlargement preserves the fixed-point tests for the free group, and changing finitely many word representatives affects only \(o(N_i)\) columns per fixed block.
For \(y\cdot g=g^{-1}y\), the row matrix entry at \((y,y')\) equals the left permutation entry at the same pair.
Inversion of the regular basis and the trace-preserving conjugation in the transpose comparison give equal row and column ranks, with normalization by \(N_i\) alone.
Induction from a finitely generated subgroup preserves the regular trace on the identity coset.
Thus complex approximation followed by (5) gives the needed ranks of fixed group-ring matrices.
The change from \(h\) to \(\pi_i\rho(g)h\) across an edge cancels the inverse substitution at its output and gives (6).
For a nonzero homogeneous scalar the degree-zero input gives a nonzero column of regular rank one by integrality and faithfulness.
At \(n=m\), (1) gives a lower bound \(1/h_m\) for the limit, so integrality and the scalar size force one.
Degree zero uses approximation directly.
The highest-degree determinant term preserves every nonzero minor of the top part, and the product rank inequality excludes a zero product.

### Division coefficients, fractions and additional blocks

In the rank quotient, an error in a fixed number of blocks, each of rank \(o(N_i)\), has vanishing normalized rank.
An inverse modulo these errors preserves ranks up to the same type of error by multiplication in both directions.
Partial inverses on complements have precisely the required two defects when the rank is asymptotically full.
In the actual affiliated algebra, invertible row and column operations preserve rank, so elimination over its division subring computes the regular rank.
For each newly inverted \(a\), the equations \(av=u\) for successive inverse occurrences form a triangular system with invertible diagonal in both settings.
Eliminating that system subtracts its size from the block rank.
In particular equality of expressions is preserved by applying this to their difference, so finite iteration embeds \(D_0\) with the claimed matrix ranks.

Conjugation in (7) gives the group twist and fixes the older diagonal variables as scalar blocks.
If an image matrix over \(T\) is invertible in the larger ring, a nonzero right kernel column over \(T\) would persist there, a contradiction.
This proves closure under inversion over \(T\).
For the block at \((y,y')\), the substitution in (8) acts by \(h^{-1}hh'^{-1}=h'^{-1}\), which verifies the coefficient order for arbitrary representatives.
Conjugating multiplication on the degree spaces gives (9) over \(T\) for each fixed input degree.
The degree-zero column is now the coefficient column itself.
The rank lemma over \(k_i(Z)\) and the top-degree argument therefore prove independence and invertibility for every nonzero polynomial in this block.
No simultaneous convergence for changing degrees is used.

Left multiplication by a nonzero polynomial is injective and right linear over the coefficient division ring.
The ratio of the dimensions in degrees at most \(n+c\) and \(n\) tends to one, so two such images intersect nontrivially.
The denominator order is correct since \(bu=cv\ne0\) yields \(b^{-1}c=uv^{-1}\), hence the product denominator \(dv\).
Elimination over the resulting division subring reduces every fixed rectangular matrix to an identity block and zeros while preserving normalized ranks in the limit.

For finite image, the coset independence over the full subgroup closure restricts to \(D_1\), since the latter is generated inside it by the chosen scalars and \(K_0\).
Normality and the actual cocycle give a subring, and finite right dimension inside a division ring makes it a division subring equal to \(D_0\).
The regular-representation inclusion is equivariant by reindexing \(h\) and injective on the identity coordinate.
It extends to the symmetric algebras over the central scalar field and preserves the crossed product components.
I checked the [C393 polynomial argument](../../claims/Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) and the corresponding [independent finding](Yin_R_A0334_v1.md#finding).
Divisibility of the filtered left ideal dimensions by \(d\) uses only the displayed division ring decomposition.
The leading-term count forces every component to occur for a nonzero ideal, contradicting the dimension bound from projection off the identity component for a nonzero annihilating ideal.
This applies unchanged to the smaller scalar data and needs no splitting of the extension.

For \(0\ne x\in S_0\), the dimension excess \(dp_n-(d-1)p_{n+c}>0\) for large \(n\) gives \(0\ne xy\in D_1[W_0]\).
The \(K_0\) matrices preserve the reduced image coordinate and partial inverses can be taken separately on its blocks.
Within each block one can undo the common linear substitution before taking a leading monomial.
The leading coefficient minors give a rank lower bound summing to the rank of the full leading coefficient, even if some individual blocks have rank zero.
This gives full limiting rank first for \(xy\), then for \(x\).
The argument includes trivial image and allows all finite-image summands in one initial block.

### Tensor products, filtrations and passage to all coefficients

Successive independence over the enlarged division rings implies joint independence over \(D_0\), and the joint twist preserves coefficients in \(D_0\).
For each tensor summand, expansion in a dual tensor basis uses at most its dimension many simple covectors.
The disjoint copies therefore give surjectivity on dual points and injectivity on polynomial rings.
If a finite-image factor is allowed to be infinite dimensional, only finitely many factor vectors occur in the images of a basis of the quotient, and their finite orbits span a sufficient finite-dimensional subrepresentation.
Zero summands can be removed and a trivial tensor can use a trivial one-dimensional factor.
Scalar injectivity descends to the fraction field of \(\mathcal A\), and expansion over that central field preserves nonvanishing with \(D_0\) coefficients.
Equivariance makes the substitution commute with the reduced models, so a minor nonzero after substitution was nonzero before it.
No injectivity after reduction is necessary.

In an adapted basis both the action and its inverse preserve the filtration.
The highest possible weight part at every model entry uses exactly the diagonal graded action, since all other contributions lower weight and the coefficient matrices have weight zero.
The determinant of a size \(s\) minor at top weight \(q\) per entry has weight-\(sq\) part equal to the corresponding graded determinant.
The same enlargement and coefficient representatives work throughout, so the resulting lower bound transfers to the original action without a splitting.

Any two finite selections admit a common enlargement.
The twists on the smaller division rings are forced on rational expressions in this enlargement, so products agree there and conjugate correctly under scalar basis changes.
The fraction inclusions are faithful since clearing common right denominators tests equality inside the smaller polynomial ring.
Consequently finite-selection matrix ranks agree with ranks over the full fraction ring, as the same elimination works over the larger division ring.
For \(V=0\) only degree zero contributes and the extension is \(D\).

### Sources and limits of inspection

I find the substantive sources adequate for these uses.
I accept the stated external theorems at the following scopes without a new full proof audit of the papers or their foundations.

- I checked [BS12, arXiv v1, pp. 1–3](../../literature/pdf/BS12--arxiv-v1.pdf#page=2) and [Theorem 2 and its proof, pp. 10–11](../../literature/pdf/BS12--arxiv-v1.pdf#page=10).
  Standard grading and finite generation suffice for the positive decomposition used here, with arbitrary codimension and no characteristic restriction.
  I checked the normalization in Definition 1 and the Hilbert series formula.
  No uniqueness outside a chain or proof of the underlying Eisenbud–Schreyer inequalities is needed.
- I checked [JZ19, journal pp. 466–470](../../literature/pdf/JZ19.pdf#page=3), in particular Theorem 1.3 for every fixed matrix over the complex free group algebra and every sofic approximation of the quotient.
  For the recorded objections I used the [constant cases](../literature/JZ19/Yin_U001.md#constant-function-defect), the [corrected spectral interface](../literature/JZ19/Yin_U001.md#lemma-910-2-completion), its [independent review](Yin_R_A0003_v1.md#whole-argument-finding) and the [later source checks](Yin_R_A0334_v1.md#source-evidence-and-limits).
  Nonzero constants require no field-degree estimate, and the centralizer bound uses distinct eigenvalues and the full tensor codomain.
  The [historical citation issue](../literature/JZ19/Yin_U001.md#exact-rank-to-length) leaves the required mathematical input supported.
- I checked [LL18, arXiv v3, pp. 9–10](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) and the [journal version, pp. 45–46](../../literature/pdf/LL18--journal.pdf#page=14).
  The algebraic kernel in Definition 2.2 is the summand given by the kernel projection, of dimension its trace.
  Theorem 2.3(3) explicitly identifies \(D\) as division closure and applies with \(F=\mathbb C\).
  In Lemma 2.8 the direct summands are the subgroup closure times individual representatives, as in the [recorded correction](../literature/LL18/Yin_U001.md#normal-crossed-product).
- I checked [BJZ24, arXiv v2, pp. 1–6](../../literature/pdf/BJZ24--arxiv-v2.pdf#page=1).
  Theorem 1.1 concerns rank scaling of ordinary group-ring twists.
  Lemma 3.2 and Claims 3.3–3.5 provide the finite-image model and comparison for the algebraic case.
  The sparse comparison for the present scalar data and the extension to division coefficients are checked directly above.
- For attribution of standard steps I used the [recorded check of Stacks Project Tag 030N](Yin_R_A0323_v1.md#review-arrangement-and-inputs) for the finite separable primitive element assertion and [Lin06 on right fractions](../literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions) for the denominator convention.
  The local arguments give the needed generator and the common multiples directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Twisted polynomials](#twisted-polynomials) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Twisted polynomials](#twisted-polynomials) | [Statement](../../claims/Yin_C_A0426_v1.md#statement) | Both results, arbitrary fields in the rank lemma, all allowed representations, division coefficients, right fractions and fixed matrix rank limits. |
| [Twisted polynomials](#twisted-polynomials) | [Argument](../../claims/Yin_C_A0426_v1.md#argument) | Whole proof, (1)–(9), five-variable limitation, specialization, rank quotient, all block constructions, tensor products, filtrations and finite selections. |
| [Twisted polynomials](#twisted-polynomials) | [Pure Betti diagrams](../../literature/pdf/BS12--arxiv-v1.pdf#page=10) | Section 2 and Theorem 2 for arbitrary finitely generated graded modules over standard graded polynomial rings over fields. |
| [Twisted polynomials](#twisted-polynomials) | [Sofic approximation](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Complex coefficients, fixed word lifts, right and left action correspondence, normalization and Theorem 1.3 on the enlarged models. |
| [Twisted polynomials](#twisted-polynomials) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) at the actual torsion-free complex regular representation. |
| [Twisted polynomials](#twisted-polynomials) | [Finite-index decomposition](../literature/LL18/Yin_U001.md#normal-crossed-product) | Lemmas 2.7–2.8 for the normal action kernel, actual cocycle and independence over the smaller division subring. |
| [Twisted polynomials](#twisted-polynomials) | [Finite action](../../claims/Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Polynomial domain argument alone, including its application to the regular representation embedding. |
| [Twisted polynomials](#twisted-polynomials) | [Twisted ranks](../../literature/pdf/BJZ24--arxiv-v2.pdf#page=4) | Theorem 1.1, Lemma 3.2 and Claims 3.3–3.5 for comparison and the model construction. |
