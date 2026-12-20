---
author: Yin
---

# Extracting indecomposable weights from Sylvester ranks

## Finding

At 2026-12-20T16:58 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A0990_v1.md#statement) and [argument](../../claims/Yin_C_A0990_v1.md#argument) of [C990 v1 registered at 2026-12-20T16:54 UTC](../../claims/Yin_C_A0990_v1.md#decision-initial).
**The argument proves the extraction, decomposition, extreme boundary and continuity assertions.**
The mass bound is one for normalized ranks and \(\rho(1)\) after scaling.
Finite modules defining normalized ranks have positive dimension.
I worked in a separate agent context and took no part in proof development.
For this initial review I received the claim, its mathematical inputs, the applicable rules and human requirements, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I received no prior finding on C990, proposer discussion or defense.
I read the argument and its inputs before comparing the independent findings on those inputs.

### The two formulas

The generator relations reduce all words on a basis to its scalar span, and evaluation in the given module prevents further scalar dependencies.
This works on the right for the dual as well.
Under the alternative presentation hypotheses, adjoining the basis and eliminating the previous generators uses finitely many substitutions.
Thus \(K\) has finite equations on the prescribed coordinates.

For \(T\in E\), stabilization gives \(\ker T^n\cap\operatorname{im}T^n=0\) since \(\ker T^{2n}=\ker T^n\).
The dimensions add to \(d\), so a nonunit is nilpotent by indecomposability.
A product involving a nonunit is singular as a linear map.
If a sum of two nonunits were a unit, multiplication by its inverse would give two nonunits adding to the identity, contrary to invertibility of the complement of a nilpotent.
Hence \(J\) is an ideal and \(E/J\) is a division algebra.

If \(vu\) is invertible, choose \(a\in E\) with \(\ell(a)\ne0\) and replace \(v\) by \(a(vu)^{-1}v\).
Conversely \(\ell\) kills \(J\).
For a functional \(b\) on the tensor product, the rule \(f(vx)=b(f\otimes x)\) defines \(vx\) by finite dimensionality of \(M\).
Balancing gives \(f(v(ax))=(fa)(vx)=f(a(vx))\), hence \(v\) is \(A\)-linear for every left module \(L\).
This identifies all functionals and proves (3) without a finiteness condition on \(L\).
With a right presentation \(A^p\xrightarrow{R} A^q\to M^\vee\to0\) on columns and lift matrix \(F\) of the \(f_j\), the vanishing is \(F(u(e_j))_j=Ry\) for some \(y\in L^p\).
The quotient defining the tensor product suffices here.
Thus \(H\) is a finite projected formula on all modules.

The [C982 dimension calculation](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) tests implication on the quotient by the equation rows, and its projection identity cancels the intermediate witness rank.
These apply on all the modules above and scale by the mass of the rank.
At a module rank one subtracts the dimension of the witness kernel from that of the full solution space and divides by the module dimension.
The resulting gap for \(K,H\) at \(M\) is \(s/d\).
On any other indecomposable a unit composition would give a retraction and split off \(M\), which is impossible.
Direct sums give dimension-weighted averages, verifying (4) on every finite decomposition even when \(s>1\).

### The dimension inequality and the residual

Endomorphisms transport both tuples and witnesses, so \(Q(M)/P(M)\) is a left \(E\)-module.
Every maximal left ideal equals \(J\) because it consists of nonunits and \(J\) is proper.
Thus each simple factor has dimension \(s\).
Evaluating the chosen lift \(w_j\) on \(K(M)=E\) adds exactly the next cyclic factor.
For arbitrary \(L\), the addition kernel consists of pairs \((-u(w_j),u)\) with \(u(w_j)\in P_{j-1}(L)\).
Projection to \(u\) is injective on this kernel, and a left inverse of \(u\) would carry \(u(w_j)\) back into \(P_{j-1}(M)\), contradicting the choice of \(w_j\).
This proves (6) on every module.
The dimension gain at each step is therefore at least \(d_\rho(K)-d_\rho(H)\).
Since \(P_l\subseteq Q\), summation gives (5) with factor \(l s/d\) multiplying the weight, also for \(l=0\).

Consequently the subtracted dimensions are increasing on every inclusion and vanish on the zero formula.
Their linear identities give \(\lambda(X)=d_\lambda(\operatorname{im}X)=n\lambda(1)-d_\lambda(\ker X)\) for \(n\) columns.
The image and kernel inclusions for \(XY\) give the bounds by \(\lambda(X)\) and \(\lambda(Y)\), respectively.
Projection of the triangular image onto the bottom block is onto its diagonal image and the kernel contains the top diagonal image with zero padding.
This proves triangularity, while separate images give additivity on direct sums.
The identity bounds give \(0\le\lambda(X)\le\min(m,n)\lambda(1)\) for \(m\) rows, covering mass zero and empty sizes.
For positive mass division by \(\lambda(1)\) normalizes the rank.
Applying (4) to any admissible subtraction gives \(w_M(\rho)-c\ge0\), proving maximality.

Finite successive subtractions leave the other weights unchanged and bound each finite sum by \(\rho(1)\).
Only finitely many weights reach \(1/n\) for each positive integer \(n\).
The size bound ensures absolute convergence on each matrix, and the rank axioms pass to the pointwise limit of the remainders.
The finite linear expression for each weight commutes with this limit, yielding zero residual weights and forcing every coefficient in any such decomposition.

### Topology and free extension

Weight one forces residual mass zero after removing \(M\), exposing \(\rho_M\).
Intermediate weight gives distinct components of weights one and zero after normalization.
Thus the positive-weight open set isolates the point among extremes.
A proper mixture with any distinct rank belongs to the nonempty open set \(0<w_M<1\), which misses all extremes.
For a finitely generated algebra a nonzero finite representation supplies an indecomposable summand satisfying both presentation conditions.
For a nonempty finite free generating set, the trivial rank and the greatest rank differ on \(u-1\) by the rational function extension in [C988](../../claims/Yin_C_A0988_v1.md#testing-every-rational-threshold).
The generators and their inverses form a finite algebra generating set in this case.
For infinite sets the unused letters permit an extreme extension agreeing on each finite family of matrices.
The threshold proof there uses distinct powers for squarefree monomials in every characteristic, then fixes the restriction of each convex component before invoking greatestness.

For a finite set carrying more than \(1-\epsilon\) of the limiting mass, eventually the absolute differences on this set sum to less than \(\epsilon\).
The two remainders then have masses below \(\epsilon\) and \(2\epsilon\), giving \(\Delta\le4\epsilon\) by the size bound, uniformly in both matrix sizes.
This uses only finitely many coordinate tests at a time and applies to nets.

In the [C983 linearization](../../claims/Yin_C_A0983_v1.md#general-matrices-and-the-value-on-subgraphs) the leaf can be full because its image gain is bounded by its trial gain.
The loop ranks restrict to ordinary scalar rank by elimination.
Each loop basis enters the root matrix twice on independent columns, once per incidence.
Only the root image rank varies, so for height \(h\) each trial changes by at most \(h\Delta\), including zero-width trials.
The infimum has the same bound, and the unit pivots give a fixed shift.
Only finitely many letters occur in a fixed matrix, and the empty family gives the identity extension.

### Source scope

I checked the input arguments at these uses and the unchanged coverage in [R940](Yin_R_A0940_v1.md#finding), [R941](Yin_R_A0941_v1.md#finding) and [R946](Yin_R_A0946_v1.md#finding).
The [rank conventions](../literature/JZLA20/Yin_U001.md#rank-and-closures) and [elementary inequalities](../../claims/Yin_C_A0820_v1.md#right-submodules-and-the-value-of-a-system) apply to rectangular matrices.
No regularity or tracial realization is required.

I verified [Elek, arXiv v1, Sections 3–4](../../literature/pdf/Ele17--arxiv-v1.pdf#page=8) on pp. 8–11, particularly Proposition 4.1, equation (1), Corollary 4.1 and Proposition 4.2.
These concern finite-dimensional algebras over finite fields and identify the earlier isolating-pair calculation.
The last display of [Lemma 3.1 on p. 9](../../literature/pdf/Ele17--arxiv-v1.pdf#page=9) reverses the intermediate dimension difference.
Its exact sequence gives \(\dim_S\ker A-\dim_S Q\), consistent with the final rank expression there and the witness subtraction used here.
I also checked [Liu and Zhang, arXiv v1, Corollary 4.11](../../literature/pdf/LZ26--arxiv-v1.pdf#page=11) with Definitions 4.1, 4.4 and 4.8 and Lemma 4.9.
Their image class gives the same rank for an increasing additive family of valuations vanishing at zero.
Here the valuation identity passes by linearity and (5) gives increase.
Both references serve as comparisons, with the needed inferences established in the project arguments.
I found no unresolved source issue at these uses.
This review does not audit the complete external proofs or assess completion of A0009.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0990_v1.md#statement) | All presentation, extraction, decomposition, extreme boundary and continuity assertions, including the free group cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0990_v1.md#argument) | Whole proof from the tensor criterion and composition series through the residual axioms, limits and uniform trial estimate. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Formula implication, projection, images and products on all left modules, and the extension with rational function ranks used in C988. |
| [Finding](#finding) | [C983](../../claims/Yin_C_A0983_v1.md#decision-reviewed-graph-maximum) | Greatest rank with scalar loops, separate endpoint images, full leaf, fixed pivot shift and finite restriction. |
| [Finding](#finding) | [C988](../../claims/Yin_C_A0988_v1.md#decision-reviewed-free-extremes) | Distinct rank on a free unit and density by extreme extension on unused letters over every field. |
| [Finding](#finding) | [Ele17](../literature/Ele17/readme.md#yin) | Earlier normalized weights and their recovery and limits using pp-pairs in Sections 3–4 of arXiv v1. |
| [Finding](#finding) | [LZ26](../../literature/pdf/LZ26--arxiv-v1.pdf#page=11) | Corollary 4.11 and its valuation hypotheses as a comparison for rank recovery. |
