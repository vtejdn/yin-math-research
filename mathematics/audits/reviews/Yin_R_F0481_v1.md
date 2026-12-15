---
author: Yin
---

# Nested Moore–Penrose expressions and the transfer of rank

<a id="finding"></a>
## Independent finding

At 2026-12-15T23:28 UTC I independently checked the entire [F0477 v1 candidate](../../claims/Yin_C_F0477_v1.md#decision-nested-candidate) for Yin.
I worked in a separate Codex context outside proof development.
I formed my findings from the candidate, its mathematical inputs, the Task and the applicable rules, without earlier verdicts, strategy notes, development dialogue or proposer defenses.
I then checked the existing reviews of the inputs at the scopes used here and the added source attributions.
The proof establishes (1), the identity assertion and the stated array conclusions.
This is an intermediate result for [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).

### Affiliated evaluation and rank

The left and right supports of an affiliated rectangular matrix have equal unnormalized trace by polar decomposition.
Multiplying a product by the left support of its first factor on the left or the right support of its last factor on the right fixes it in the affiliated algebra.
This proves the rank inequalities even for closed products, and applying them to inverse multipliers gives rank invariance.
Full initial support for a square matrix gives full final support by faithfulness and finiteness.

The affine initial block and direct sums have the indicated corners.
The triangular product pivot has upper right inverse block \(L_1^{-1}V_1U_2L_2^{-1}\), and the inverse step has Schur complement \(-UL^{-1}V\).
The adjoint construction stays affine because the letters are selfadjoint.
The [affine criterion](../../claims/Yin_C_F0385_v15.md#statement) and its [review](Yin_R_F0389_v15.md#all-affine-scalar-contracts) apply to arbitrary complex coefficient matrices, including the constant coefficient.
For a nonzero scalar value with a kernel the bordered pencil would have rank strictly between \(h\) and \(h+1\) by elimination.
Its kernel forces zero determinant and hence a shrunk subspace, which would cost at least one whole channel.
This proves scalar division.
The zero and nonzero pivot tests depend only on the expression since a scalar value is nonzero precisely when its border is injective, a coefficient criterion.

Entry selection and assembly by constant matrices give ordinary representatives throughout elimination.
Left row operations and right column operations give the claimed rank \(r\) and the one-sided inverses in the factorization through \(r\) channels.
For \(r>0\) the initial supports of \(A\) and \(B^*\) are full, so both Gram matrices admit affiliated inverses.
With \(X=AB\) and \(Y\) given by (2), the products \(XY=A(A^*A)^{-1}A^*\) and \(YX=B^*(BB^*)^{-1}B\) are selfadjoint and fix \(X\) and \(Y\), respectively, on the left.
These are the four equations, also satisfied by the polar reciprocal.
The uniqueness calculation uses only multiplication and the involution, and rank zero gives the zero solution.
This covers the induction at singular inputs of either shape.
Injectivity of the final affine pencil excludes shrinkage, so its bounded free value has finite log.
The [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [reviewed Brown representation](Yin_R_F0398_v1.md#finding) apply to the inverse and the constant products after square amplification, giving a Brown probability with finite positive log moment for square output.

### Scalar relations and a uniform estimate

For a scalar zero the same border has rank \(h\) at the free tuple, hence a shrunk subspace and rank at most \(hn\) at every finite substitution.
After the shear, the lower input restricted to \(\operatorname{ran}L^*\) supplies the subspace \(0\oplus\operatorname{ran}L\).
Projection onto the upper channel also sees the image of \(-UL^\dagger V\).
The dimensions add as a lower bound, including when \(L=0\), proving (3).

For positive scales \(t_i\), the sequences of rank \(o(t_i)\) form a two-sided star ideal even with unrestricted norms.
For fixed channel sizes, taking corners and summing their ranks prove both directions of the block criterion.
For a square pencil the two inverse defects of its pseudoinverse have equal ranks given by the nullity.
Thus each listed denominator with nullity \(o(t_i)\) is a unit in the quotient.
The inverse step uses the invertibility of both the lower pivot and the border to invert the Schur complement.
The singular borders used in (3) only bound ranks.
Applying (3) entrywise to each ordinary difference therefore transfers all the prescribed equations.

At each nested step the actual finite pseudoinverse satisfies the equations exactly, and the ordinary representative satisfies them in the quotient.
Uniqueness identifies their classes even at an input of deficient free rank.
For the diagonal reduction, if \(P_i\) has inverse representative \(S_i\), then
\[
 \operatorname{rank}(P_iH_i)\le\operatorname{rank}H_i
 \le\operatorname{rank}(P_iH_i)+\operatorname{rank}(I-S_iP_i).
\]
The right multiplier obeys the corresponding estimate.
The diagonal representative has rank \(rn_i\), and changing representatives costs \(o(t_i)\).
The list is fixed before choosing the violating tuples, since only finitely many subexpressions, changes of basis, inverse laws and scalar differences occur.
Taking \(t_i\) equal to the positive left side of (1) forces both summands to be \(o(t_i)\), also ruling out a violation with zero total nullity or bounded sizes.
Applying this to the difference proves the exact identity assertion.

### Simultaneous limits and selected sizes

I checked the [polynomial comparison](../../claims/Yin_C_F0397_v1.md#weak) and [its review](Yin_R_F0401_v1.md#finding) for the two stated negligibility assumptions and arbitrary coupling.
The countable family of matrix polynomials with coefficients in \(\mathbb Q(i)\) and their selfadjoint parts suffices.
On their common event, clipping the inputs above a fixed large norm costs arbitrarily little relative rank by tightness.
Each word costs at most the sum of the changed ranks over its occurrences, with fixed channel factors.
On the clipped tuple coefficient approximation is uniform in size, and the bounded free inputs need no change for a sufficiently large cutoff.
Hence every fixed polynomial comparison holds there, including those for the auxiliary pencils chosen separately for each expression.
Absence of a free zero atom for each injective pencil gives nullity \(o(n)\).
The bound yields the rank limit and the limiting singular mass \(1-r/q\) at zero on the \(q\)-channel domain.

I checked the truncation and intersection argument of [F0461](../../claims/Yin_C_F0461_v1.md#proof) and [its review](Yin_R_F0465_v1.md#finding) only for the inverse approximation used here.
On a compact interval of positive singular values, \(p(L^*L)L^*\) has the required reversed polar direction and scalar multiplier \(u p(u^2)\).
The discarded proportion can be fixed before the uniform error and is controlled on both sides by continuity endpoints.
Constant products preserve the two error bounds up to fixed factors, and (1) adds only \(o(n)\) to the rank error.
On each successful square inversion the ordinary and Moore–Penrose prescriptions agree exactly.
Padding adds a known zero count, and each polynomial combination is itself an allowed expression.
For selfadjoint outputs the symmetrized approximation has at most twice the rank error.
Intersecting a spectral subspace below a cutoff with the kernel of that error bounds the other quadratic form there up to the norm tolerance.
Using bounded spectral intervals for both operators before sending the extra endpoints to infinity justifies this comparison for affiliated values.
These arguments are pathwise after the countable intersection.

For each fixed list, the [reviewed fixed-law theorem](Yin_R_F0395_v2.md#finding) gives eventual invertibility on the common sizes by finite intersection.
They lie among the allowed sizes for \(L\) itself.
Equation (1) now gives exact equality, so the [reviewed Brown theorem](Yin_R_F0398_v3.md#finding) applies with \(D=0,\ C=-U,\ Q=L,\ B=V\) and normalized output trace.
This transfers all the stated logarithmic tests and finite local potential norms.
The event for these conclusions can depend on the expression.
An extraneous obstructed pencil can even be appended to the list for a constant expression.
The selection is sufficient, and this argument gives no general Brown limit at the excluded sizes or for arbitrary triangular arrays.

### Sources

The recorded MSY23 results cover scalar realizations, rational matrix ranks under full linear invertibility and the equivalence between the division property and integral polynomial ranks.
I checked those statements in the source units below.
I checked [CMM+24, arXiv v4, Theorem 1, p. 3](https://arxiv.org/pdf/2103.05962v4#page=3) as a comparison for ordinary inverses with almost sure star-distribution convergence, maximal \(\Delta\) and almost sure well-definedness at each sufficiently large size.

I checked [Penrose, Theorem 1, p. 406, (3)–(6)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/5F4516D6B9989BB6563A4B267CC7D615/S0305004100030401a.pdf/div-class-title-a-generalized-inverse-for-matrices-div.pdf#page=1) for rectangular complex matrices and [Egerváry, pp. 320–321, (5) and (10)](https://real.mtak.hu/200638/1/cut_MATKUTINT_1_3_1956_pp315_-_324.pdf#page=7) for the full rank factorization.
Taking \(A_1=A\) and \(A_2=B^*\) gives the order in (2).
These are attributions for finite matrix statements.
The affiliated and quotient arguments were checked directly.
I found no outstanding source issue at this scope and did not re-audit the underlying external proofs or the full predecessor chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Deterministic comparison](../../claims/Yin_C_F0477_v1.md#statement) | Arbitrary finite nesting and shapes, free rank, the uniform bound and exact identities. |
| [Finding](#finding) | [Array conclusions](../../claims/Yin_C_F0477_v1.md#arrays) | Simultaneous ranks, weak singular and selfadjoint spectral limits, zero masses and fixed-law conclusions. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_F0477_v1.md#sources) | MSY23 statements and the ordinary-inverse comparison in CMM+24. |
| [Finding](#finding) | [Matrix attributions](../../claims/Yin_C_F0477_v1.md#attribution) | Penrose equations and Egerváry factorization at their finite matrix scopes. |
| [Finding](#finding) | [Ordinary realizations](../../claims/Yin_C_F0477_v1.md#proof) | Complete proof including all block operations, scalar division, elimination, the four equations and logarithmic class. |
| [Finding](#finding) | [Quotients](../../claims/Yin_C_F0477_v1.md#relations) | Scalar zero estimate, quotient induction, rank preservation, finite list and arbitrary scales. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_F0477_v1.md#limits) | All polynomial comparisons, truncation, pathwise extension and exact transfer on selected sizes. |
| [Finding](#finding) | [Triangular inputs](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, centering and variances, (L-off), (D-trunc) and arbitrary coupling. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0385_v17.md#statement) | Hypotheses, obstruction and eventual invertibility on the common eligible dimensions. |
| [Finding](#finding) | [Rational question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Inverse prescriptions and limits of the result within Axis B. |
| [Finding](#finding) | [Affiliated rules](../../claims/Yin_C_F0394_v1.md#proof) | Matrix logarithmic class, inverse and Brown probability with finite positive log moment. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0385_v15.md#statement) | Finite free log exactly in the absence of shrinkage, for arbitrary complex coefficients. |
| [Finding](#finding) | [Dimension estimate](../../claims/Yin_C_F0385_v15.md#blocks) | Loss of one or more unnormalized channels at the free and finite tuples. |
| [Finding](#finding) | [Weak comparison](../../claims/Yin_C_F0397_v1.md#weak) | Fixed matrix polynomial singular laws and selfadjoint spectral laws. |
| [Finding](#finding) | [Inverse approximation](../../claims/Yin_C_F0461_v1.md#proof) | Truncation and projection estimates for the inverse alone. |
| [Finding](#finding) | [Brown limits](../../claims/Yin_C_F0394_v3.md#statement) | Exact realization, simultaneous continuous log power tests and all finite local potential norms. |
| [Finding](#finding) | [MSY23 representations](../literature/MSY23/Yin_U003.md#theorem-43-constructive-existence-of-representations) | Theorem 4.3 for the scalar construction. |
| [Finding](#finding) | [MSY23 ranks](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) | Theorem 5.6 and (5.2) for square rational matrices. |
| [Finding](#finding) | [MSY23 division](../literature/MSY23/Yin_U005.md#theorem-525-the-complete-equivalence) | Theorem 5.25 for the evaluated rational closure. |
| [Finding](#finding) | [CMM+24](../literature/CMM+24/readme.md#unaudited-discovery-overview) | Ordinary-inverse comparison against the v4 statement. |
| [Finding](#finding) | [Pen55](../literature/Pen55/readme.md#unaudited-discovery-overview) | Theorem 1 in the Cambridge edition. |
| [Finding](#finding) | [Ege56](../literature/Ege56/readme.md#unaudited-discovery-overview) | Ordered factors in (10) for the decomposition in (5). |
