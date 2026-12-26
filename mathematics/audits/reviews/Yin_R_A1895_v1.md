---
author: Yin
---

# Independent review of simultaneous left and right deletions

## Finding

At 2026-12-26T09:05 UTC I verified the full [statement](../../claims/Yin_C_A1929_v1.md#statement) and [argument](../../claims/Yin_C_A1929_v1.md#argument) of C1929 v1 for Yin.
I worked as an isolated agent outside proof development.
I formed my findings from the fixed mathematics, the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary arguments of the three direct inputs, without development discussion or prior review conclusions.
I then checked the selected decisions and review coverage of those inputs.
The proof establishes (1)–(4) and (C), including both equality tests and the adjoint reversals, under the stated counterexample hypothesis at \(k=m+1\).
It leaves the existence of such a counterexample and the general deletion question open.

### The two normalizations

The threshold \(m\) refers to the same marking throughout.
Reorienting inverse labels and grouping repeated occurrences costs no extra input rank.
Thus C167 v2 precludes fractional rank on at most \(m-1\) labeled columns, also after a constant quotient, and adjunction gives the row version.
On \(m\) rows a first fractional increment needs \(m-1\) preceding unit increments after redundant rows are discarded.
Each double deletion of \(K_0\) therefore has integral rank at most \(m-1\) and strictly greater than \(m-2\) by the single deletion bound.

For \(Bw=0\) put \(r=Cw\).
The constant maps in (5) have ranks \(m+2,m\) summing to \(2k\), so the graph correspondence with \(\ker K_0\) is bijective.
In particular \(Kr=(FD-JC)w=(w_2,-w_1,0,\ldots,0)^{\mathsf T}\), and \(lBw=0\) gives \(w_2=uw_1\).
On setting \(c_jw=d_jw=0\), the reversed \(A_j\) identifies the shorter kernel with \(e_1Q_jU\) via the coordinate \(-w_1\).
The map \(w\mapsto Cw\) and its inverse on this image are rational, since applying a constant left inverse of \(\binom C D\) to \(\binom{r}{\operatorname{diag}(g_t)r}\) recovers \(w\).
These injections preserve rationality of the image projection in both directions.
This proves both the dimension \(\beta_j\) and the asserted rationality equivalence for \(\mathcal Z_j\).

Removing \(b_i\) increases this dimension by at most one, and the remaining system has integral rank.
Hence \(\dim\mathcal Z_{ij}=1\).
Every additional constant row acts there with rank zero or one.
If a row independent of \(c_j,d_j\) vanished, restricting the \(m\) labeled rows off \(j\) to the joint constant kernel of dimension \(m-1\) would give rank \(m-1-\beta_j\), which is impossible.
The independence modulo the first two coordinates from C1924 applies to every nonzero linear combination of their coordinate functionals.
Also \(c_t\) for \(t\ne j\) cannot vanish on \(\mathcal Z_j\), since that would put its nonzero graph image in the double deletion kernel.
These tests give isomorphisms onto \(U\) by faithfulness of the trace and the relative inverse.

The first coordinate normalization thus gives a square affiliated unit using only the other \(m-1\) labels.
Right coset decomposition preserves its kernel, and Gram elimination in that subgroup gives rational entries for \(w^{ij}\).
The coordinate tests give units for all nonzero affine polynomials in \(v_{ij}\), while \(\mathcal Z_j=w^{ij}Q_jU\) gives \(uQ_j=v_{ij}Q_j\).
For a projection \(u\) and rational \(Q_j\), the two rational images under \(v_{ij},1-v_{ij}\) have trace \(\beta_j\) and lie under \(u,1-u\), respectively.
Equality in either trace bound would make \(u\) rational.

Adjoint reversal changes both tensor signs and inverts the labels.
Normalizing with indices \(j,i\) in that order gives the adjoint row \(\lambda\) with \(P_i u=P_i\lambda_2\).
Contracting \(JC-FD\) gives \(\lambda_2-w^{ij}_2=0\) because the \(i,j\) pairs vanish on opposite sides and the other terms cancel in their given order.
Keeping the factors separate gives \(\lambda_2\otimes1-1\otimes w^{ij}_2\) and exactly the claimed shorter tensor sum.

### The coordinate projection and the meets

The independent pairs in \(m\) coordinates imply \(m\ge2\).
The full column rank of \(A_i\) gives \(\dim\mathcal W_i=2\), and the \(c_j,c_h\) tests give an invertible antidiagonal matrix on \(w^{ij},w^{ih}\).
Their difference \(z\) freely generates the part with first entry zero.
After removing that entry the module is \(\ker A_i^*\), so the range projection of \(z_2\) is the right support of \((I-A_iA_i^{[-1]})e_1\), namely \(1-P_i\).
Reversal and the equality of the two normalized scalars give the right support \(1-Q_i\) in (2).

Subtracting a right multiple of the original solution reduces the \(b_i\)-image to \(TU\) with \(T=b_i z\).
The condition \(e_ix\in\operatorname{im}B'\) is equivalent to \(y_ix=0\) for every \(yB'=0\), hence to \(p_ix=0\).
It follows that \(s_\ell(T)=1-p_i\).
Rationality of either support of a rational matrix gives its rational relative inverse by the support correction to the Gram matrix, applying adjunction for a left support.
If \(p_i\) were rational, subtracting \(zT^{[-1]}b_iw^{ij}\) from \(w^{ij}\) would kill the sole remaining row error and preserve the first entry one.
Its second entry would then recover \(u\) rationally.

For \(j\ne i\), the kernel of \(b_iw^{ij}\) is \(Q_jU\), and its image is \((g_i-x_j)U\) since \(c_iw^{ij}\) is a unit.
The two support formulas give both the trace and rationality assertions for \(E_i^j\).
In the basis normalized by \(c_i\), the kernel of the pair \((c_i,d_i)\) on \(\mathcal W_i\) is \(\mathcal Z_i\), with coordinates \((a,-a)\) for \(a\in\ker(x_j-x_h)\).
The basis matrix has a rational left inverse by its full column rank.
This transfers rationality in both directions and gives trace \(\beta_i\) for \(E_i^i\).
The image along the second coordinate axis is intrinsically \(0\oplus(x_j-x_h)U\), so the projection is independent of the two auxiliary indices.
Each difference uses only the required subgroup, and rationality here is tested in the ambient closure.

The two images of \(b_i\) on the basis columns sum to \((1-p_i)U\).
Their generators after normalization differ by \(x_h-x_j\), so replacing either generator by this difference leaves the sum unchanged.
Taking orthogonal complements proves every meet in (3).
For two rational projections a zero intersection of the complementary ranges would make addition injective on their rational external sum, forcing a rational image projection \(1-p_i\).
Their intersection therefore has strictly positive dimension \(1+\gamma-\beta_j-\beta_h\).
This proves (4), and commutation would give the forbidden rational meet by multiplication.

### Character orders and source scope

For the character calculations write \(U\) locally for the affiliated algebra of the subgroup in use, with unchanged trace dimensions by right coset decomposition.
In the subgroup omitting \(j\ne i\), a twist trivial on the other remaining labels and with value \(\zeta\) at \(g_i\) fixes \(x_j\) and multiplies \(T=(x_jg_i^{-1})^*\) by \(\zeta\).
Since \(E_i^jU=\ker(1-T)\), the twisted spaces have distinct eigenvalues \(\zeta^{-1}\) and equal positive dimension \(\beta_j\).
Polynomial interpolation separates each finite family even for affiliated \(T\), and the injective sum map adds their trace dimensions.
This excludes infinite order and proves \(n_{ij}\beta_j\le1\).
Restriction of the full quotient map is onto because the surviving generator is \(g_i\), giving \(n_i\mid n_{ij}\).
If \(n_{ij}\beta_j=1\), the sum has full support, so interpolation at one gives a rational idempotent onto \(E_i^jU\).
For any idempotent \(Z\), \(\ker(1-Z)=\operatorname{im}Z\), which makes the two positive summands in the displayed inverse formula complementary in support and verifies that formula.
Thus \(Q_j\) is rational.

In the group of the full list the twists fix \(E_i^i\), and the image of \(p_iU\) under each twist lies in both \(E_i^iU\) and the corresponding eigenspace.
This gives \(n_i\gamma\le\beta_i\).
At equality, applying the interpolation polynomial after \(E_i^i\) fixes \(p_iU\) and maps onto it, so rational \(Q_i\) would again give a rational idempotent with forbidden range.
This includes order one and permits repeated labels.
Inversion preserves each cyclic order.

I checked the input scopes against [R1889](Yin_R_A1889_v1.md#finding), [R166](Yin_R_A0166_v1.md#maximal-rank-fibers) and [R174](Yin_R_A0174_v1.md#prescribed-list-rank-increments).
The inversion step uses only the Gram argument of C132, since every initial column block of a square unit is injective and each successive scalar Schur pivot is a unit.
The proof needs no torus factor or extension of subgroup characters to \(G\).
I found no missing source input in the inspected argument and did not re-audit external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1929_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T09:03 UTC and its three direct inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1929_v1.md#statement) | All hypotheses and conclusions, including affine units, strict bounds, subgroup membership and reversal. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1929_v1.md#argument) | Complete proof through (1)–(6) and (C), including the diagonal projection and both equality arguments. |
| [Finding](#finding) | [C1924](../../claims/Yin_C_A1924_v1.md#decision-reviewed-critical-lists) | Critical dimensions, fixed endpoint and change maps, both shorter kernel identifications and supported inverses. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Gram inversion over the division closure in the ambient group and each subgroup. |
| [Finding](#finding) | [C167 v2](../../claims/Yin_C_A0167_v2.md#decision-prescribed-list-rank-increments) | Prescribed occurrences, shorter rank bounds, constant quotients and character actions on the generated groups. |
