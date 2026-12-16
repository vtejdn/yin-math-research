---
author: Yin
---

# Independent review of kernel interpolation and a moving subgroup character

## Finding

At 2026-12-16T16:39 UTC I completed an independent mathematical inspection for Yin of the [C807 v1 candidate](../../claims/Yin_C_A0807_v1.md#decision-initial), Git blob `16643ff61c490bffb66b3dea9b69ff62783c603d`.
I worked in a separate agent context outside development and repair.
I received the fixed input, scope and research requirements without proposer dialogue, defenses or prior verdicts.
I formed and reported my initial findings from the statement, proof, relevant contracts and mathematical dependencies before consulting the assessments and earlier reviews of the dependencies.

**The argument establishes the entire statement.**
Holomorphic coefficients suffice for kernel interpolation.
Algebraicity enters when the translated scalar functions must all lie in one finite extension for each coordinate.
The graph conclusions require the stated incidence hypotheses and retain the respective vertex assumptions.

### Evaluation of the kernel

For each strict rank sublevel below the supremum on the arc, some defining polynomial from [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) fails at a point of the arc.
Its holomorphic pullback has only countably many zeros.
This applies separately to the original system and each evaluation row times the fixed kernel projection, even for algebraically dependent functions.
The bounded matrix and tracial hypotheses are those checked in [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support).

The \(d_{n+1}\) independent evaluations test the identical equation on all coefficient lists, losing at most \((a-\nu)d_{n+1}\) in right module dimension.
The \(d_n\) independent evaluations on \(K_n\) give an injection into the sum of the closed evaluated images.
Polar decomposition thus gives
\[
          a d_n-(a-\nu)d_{n+1}\ \le\ \dim_M K_n\ \le\ d_n\rho_n .
\]
The two sets of evaluation points need not coincide.
If \(d_{n+1}/d_n\) stayed above \(1+\epsilon\) for some \(\epsilon>0\) from some index onward, it would contradict polynomial growth.
Along a subsequence the lower bound divided by \(d_n\) tends to \(\nu\), also when the functions span a finite-dimensional algebra.
The closed images increase outside one countable exceptional set and lie in the actual kernel.
Normality and faithfulness give equality of their closed union with that kernel.
The columns used in the proof suffice because right multiplication by bounded coefficients generates a dense subspace of each finite standard module.

### Subgroup field and graph of an affiliated element

On a fiber indexed by \(g\), the diagonal unitary used for the twist contributes \(v_z(hg)v_z(g)^*=v_z(h)\) after left translation by \(h\).
The product trace agrees on group elements, so normality gives a trace-preserving embedding, also after folding any family of copies.
The joint eigenspace reduces the commuting subgroup unitaries.
Spectral truncation therefore gives (5) for unbounded measurable functions as well.

For a fixed regular expression the auxiliary system for its kernel has input image equal to the affiliated kernel.
Subtracting the nullity with input forced to zero removes exactly the auxiliary freedom.
The relative inverse equations in [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) and [R459](Yin_R_A0459_v1.md#finding) use only supports and adjoints in the affiliated algebra.
They apply to the product algebra, with reflected scalar conjugates holomorphic near the circle arc.
The projection \(e_z\) is itself obtained from the support of the column defining (1).
Consequently the approximants to (6) have constant rank off countable sets, with error at most the original rank error before twisting and compression.
Taking a sequence and dividing by the generically constant positive trace of \(e_z\) gives generic constancy of the scalar rank distance.
For commuting projections this distance equals the squared Hilbert distance, continuous under rotations and zero at \(z_0\).
The arc differences generate the coordinate circle, so only constant projections survive all coordinates.

Relative inversion in the intersection now inverts every nonzero element.
Over this field a matrix projection is similar to a diagonal zero-one matrix.
Its matrix trace is a constant integer in the field, hence the unnormalized tracial dimension is that integer.
This supplies the gap one on the countable amalgam before any rationality conclusion.
In [C699 (3)](../../claims/Yin_C_A0699_v1.md#statement), as checked in [R650](Yin_R_A0650_v1.md#finding), a rank approximation within \(1/3\) bounds each one-sided graph defect by \(1/3\).
The resulting regular expression for \(f\) is available in the three-copy group, which still admits the fold fixing \(A\).
No determinant assumption occurs in this use.

For (8), the projection \(P=1\otimes e_z\) commutes with the spectral projections of the multiplier \(f_z\otimes1\).
Restricting the usual graph isometry to \(P\) gives a closed graph with the same affiliated image as the coordinate map on the auxiliary kernel.
Equality of left supports gives the claimed Hilbert closure, and cutting \(|f_z|\) at increasing finite levels gives dense input image in \(P L^2(M)\).
The individual polynomial pairs already lie on this graph.

Countably many coefficient vectors require only countably many cosets and a common separable space for their \(L^2(N)\) components.
Taking measurable representatives, including a Borel representative for \(f\), makes (9) jointly measurable without a choice of eigenvectors.
Vanishing of all input components on a set of positive Haar measure would annihilate their entire closed right span by left multiplication and would contradict the positive trace of \(1_{B_z}\otimes e_z\).
Fubini then gives a nonzero holomorphic component for almost every \(w\).
Its zeros on the arc are null, so division gives (10) in the same field for all these \(w\).

### From algebraic translates to the graph conclusion

The good open translates cover every point and admit a finite subcover.
The product equation has nonzero leading coefficient, and multiplying by \(p_m^{m-1}\) gives (11) with \(B=p_m F\).
For a monic equation whose lower coefficients have modulus at most \(C\), the geometric sum of their terms is strictly smaller than the leading term at modulus greater than \(1+C\).
This bounds \(B\) on the circle and bounds each specialized conjugate by \(O_w((1+|z|)^D)\) at infinity.
For each fixed \(u_i,b_w\) the discriminant of the primitive equation and the denominators of the power basis coordinates exclude only finitely many specializations, possibly depending on \(w\).
The trace of an integral product is integral and rational, hence polynomial by coprimality of its reduced numerator and denominator.
Its degree is at most \(2D\) uniformly in \(w\).
The nondegenerate pairing embeds the span of the \(b_w\) into \(d\) copies of this finite-dimensional polynomial space.
Restriction to the arc preserves this dimension bound, since each \(b_w\) agrees there almost everywhere with a bounded function.
Testing the Fourier integrals against the orthogonal complement of that span puts \(z^n\) in the span whenever \(\widehat B(n)\ne0\).
Distinct Laurent monomials remain independent on the arc, giving rationality after division by \(p_m\).

The fixed rotations in the other variables preserve Haar measure.
The [slice argument of C419](../../claims/Yin_C_A0419_v1.md#random-rows-and-rational-functions), checked in [R361](Yin_R_A0361_v1.md#divided-differences), needs a degree bound only on a positive-measure set of slices.
Interpolation at \(2m+1\) points there and uniqueness in the other variables give joint rationality.
Nonzero Laurent polynomials are affiliated units, and distinct fractions have rank distance one.
The rank-zero subgroup gives just the scalars.

Applying (2) to the countable amalgam supplies exactly [C417 (2)](../../claims/Yin_C_A0417_v1.md#conclusions) for \(A\le J\).
I checked the value criterion and the graph step with [R359](Yin_R_A0359_v1.md#rank-filtrations).
In C419's finite-index argument, reflection in \(VV^*\) splits the largest optimizer and compression by \(V\) preserves trace on that corner.
Equality of the two total maxima forces equality on each corner by inclusion.
The full coset representation multiplies the trace by \([B:A]\), so \(R_B\) is rank closed even without normality.
Thus each incidence qualifies separately for C417 (5).
Ranks and nullities generate the same group since they add to the column count and each group contains one.

For torsion-free vertices a finite cyclic subgroup fixes a vertex of the finite subtree spanned by an orbit, since the action has no inversions.
This gives the asserted transfer for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and its [finitely presented case](../../tasks/Yin_T_A0004_v2.md#contract).
For [A0003](../../tasks/Yin_T_A0003_v3.md#contract), the [C131 v1 decision](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) selected self-review.
I checked its equivalence and the [later independent inspection](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
The two outer denominators clear the same \(u\) and tensor lists, and negating the commutator tuple gives the required sign.
Conversely balancing and canceling the two units recovers the tensor equalizer.
Thus on a finitely generated torsion-free graph group with the asserted closure equality the unrestricted equation detects \(D_J\) for every affiliated input.
The general Tasks remain outside this conclusion.

### Source verification

I found no unresolved source input at these uses.
I checked the following original passages and their applicability, reusing the cited reviews for the unchanged underlying arguments.
I did not repeat full external proof audits.

* [Bekka, de la Harpe and Valette, 2007 draft, p. 413](../../literature/pdf/BHV08--draft-2007.pdf#page=419), Proposition E.2.5 and Corollary E.2.6(ii), identify the twist as Fell absorption after exchanging factors and inverting the intertwiner.
  The fiber calculation above verifies it directly for arbitrary cardinalities.
* [Anantharaman and Popa, Example 1.3.8](../../literature/pdf/AP18.pdf#page=15) uses \(z^n\) and probability Haar measure.
  [Theorem 7.2.8 and Example 7.2.9](../../literature/pdf/AP18.pdf#page=111) give the tracial affiliated operations and measurable multiplier domains in the same undated draft.
* [Jaikin-Zapirain, GAFA 2019, pp. 477–480](../../literature/pdf/JZ19.pdf#page=14) gives Propositions 3.2 and 3.4 on supports and iteration and Proposition 4.2 on the dominion of the regular subring.
  [Proposition 6.1](../../literature/pdf/JZ19.pdf#page=28) applies inside that generated regular closure before mapping the tensor identity into the larger affiliated bimodule.
* For the two-row input to C699 and C417, I checked [Belinschi, Bercovici and Liu, arXiv v2, Theorems 3.2 and 3.5(vii)](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6) with the [source qualifications](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
  [C7 v13](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) applies the identity with normalized trace and boundedly invertible expectation, using spectral cuts for mere full support.
* For the finite characteristic-zero extension \(L/\mathbb C(z)\), I checked the Stacks Project [Lemma 9.19.1](https://stacks.math.columbia.edu/tag/030N) for the primitive element and [Lemma 9.20.7](https://stacks.math.columbia.edu/tag/0BIE) for the trace pairing.
  The latter also follows here from the Vandermonde argument in C807.
* [Diekert and Weiß, arXiv v3, §3.3, pp. 25–26](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) supplies the coset action without inversions and its vertex stabilizers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0807_v1.md#decision-initial) | Fixed candidate at the stated blob, including all six declared dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0807_v1.md#statement) | Entire interpolation assertion, coordinate hypotheses, arbitrary receiving groups, finite-index enlargement and graph conclusions with their Task restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0807_v1.md#argument) | Complete proof including (1)–(11), affiliated graph domains, nonseparable spaces, uniform field, scalar translates and all transfers. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels of bounded polynomial systems and pullback to holomorphic parameter arcs. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite auxiliary equations, relative inverse, coordinate supports and Hilbert graph closure in the product algebra. |
| [Finding](#finding) | [C699](../../claims/Yin_C_A0699_v1.md#decision-reviewed-three-copies) | First inclusion in (3) with complex coefficients and trace gap one for the countable amalgam. |
| [Finding](#finding) | [C419](../../claims/Yin_C_A0419_v1.md#decision-reviewed-divided-differences) | Joint rationality, arbitrary finite-index enlargement, rank closedness and transfer of torsion-freeness. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Regular operations in rank closure, value criterion, countable-copy converse, subgroup intersection and (5) with rank-closed edge rings. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of regular-closure membership and the unrestricted equation with existential witnesses for every affiliated input on a finite marking. |
