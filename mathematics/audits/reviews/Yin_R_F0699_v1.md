---
author: Yin
---

# Uniform recovery through an idempotent and the two sparse source tests

## Finding

At 2026-12-27T05:51 UTC an isolated agent working for Yin independently checked the entire [candidate of 2026-12-27T05:47](../../claims/Yin_C_F0695_v1.md#decision-bounded-products-candidate).
The reviewer took no part in development and received the fixed candidate, its specified inputs and areas to check.
The assignment identified the second version of the finite equations as the repaired input.
The reviewer assessed its mathematics directly, without consulting other reviews, development discussions or defenses.

**Verdict.** The proof establishes (2), (3), (8), the ensuing fixed-row assertion and (9) with the stated simultaneous choices.
I found no unresolved mathematical step or source issue in these uses.
The bounds concern expressions of prescribed complexity through the specified idempotent.
They give neither a bound on arbitrary unit vectors in the evaluated ideal nor a conclusion on Brown convergence for the full rational evaluation problem.

### Bounded representations in both orders

The finite lists can retain their word labels at every specialization, including repetitions and zeros.
I checked the statement of [The Stacks Project, Lemma 10.31.3](../../literature/pdf/The26b/00FM--20261101.html#00FO) used in the polynomial module argument.
It applies to the ring on the finitely many complex matrix entries, with the entries of the inverse blocks treated as variables.
I accept this Noetherian property without auditing its proof.
Projection onto one coordinate gives a finitely generated ideal, and lifting generators leaves a submodule in one fewer coordinate.
A finite set of original products thus suffices.
Only finitely many further words arise within the fixed bounds, so their polynomial coefficients are uniformly bounded on the allowed entries.

For the right products \(T'N_0\), the \((r,s)\) block of \(\mathcal U^{-1}\mathcal U\) replaces \(F_{rs}N_0\) by a scalar identity term and normalized noises.
Expanding the second copy in \(e^2\) ensures a last \(F_{pq}N_j\) strictly after the retained copy even in the identity term.
Removing just \(N_j\) leaves a product in (4), proving (5) after bounded reduction.
The same last factor exists for the tested elements of \(\mathscr R e\mathscr R\).
For the opposite order, expanding the first copy ensures that a term of \(T'\) starts with \(F_{pq}N_j\) before the retained \(e\).
The block identity
\[
 N_0 F_{pq}N_j=\delta_{pq}N_j-
       \sum_{k>0,t}(U_k)_{pt}N_kF_{tq}N_j
\]
checks the left multiplication and subtraction in the amplified argument.
In both terms the factor following the leading noise still contains the retained \(e\) and ends in an inverse block.
Thus \(N_0T'\) is controlled by the \(N_kT''\) with \(k>0\), as needed for the maximum over output images.
For \(e=0\) all products through \(e\) vanish.

### Dual substitution and limits

In the quotient metrics the synthesis matrices of the full lists satisfy \(Q Q^*=I\).
Consequently evaluation in the complex linear dual is isometric, since \(\overline Q Q^{\mathsf T}=I\).
This controls all dual coordinates by the finitely many evaluations even modulo copies of one site subspace, using the same left inverse at every site.
Right multiplication by \(N_j\) from \(\mathscr T\) into \(\mathscr R\), and by \(F_{rs}\) in the reverse direction, has a bounded lift to list coefficients.
For the drift use the right identity above, and expand the occurrence of \(e\) when mapping back to the full input list.

A row \((T_r)\) acts on the amplified dual substitution by forming \((\sum_{j,r}(U_j)_{rs}T_rN_j)_s\).
The inverse row action is \((R_s)\mapsto(\sum_s R_s F_{sr})_r\).
These are mutual inverses by the two block identities, so the two channel dimensions agree and the inverse is uniformly bounded.
Starting with \(R\) in coordinate \(s\), applying the inverse and then \(B_j\otimes E_{rt}\) gives \(RF_{sr}N_j\) in coordinate \(t\).
Starting at \(b\) therefore reproduces the full input list by fixed row products.

In any converging sequence of fixed dimension these products converge, including the inverse factors.
Their synthesis remains a coisometry onto the full row space.
If \(E\subseteq\ker b\) in the limit has joint image \(E'\) of dimension at most \(\dim E\), the amplified substitution maps \(E\otimes\mathbb C^a\) onto \(E'\otimes\mathbb C^a\) by dimension and injectivity.
The blocks of the inverse followed in row order by the individual noise factors thus preserve \(E\) as column operators.
Every row from \(b\) kills \(E\), forcing \(E=0\).
This proves cyclicity on the compact closure for each of the finitely many dimensions, even if direct evaluation at the limiting matrices would give a smaller algebra.

### Which coordinates the site estimates recover

The finite system in the second version of the uniform equations is fixed for each dimension and \(\rho\).
Its strict weighted inequality applies to the two types of sites.
I checked in particular that the minimizing pair there gives the strict gain at \(\nu\) by decreasing total dimension in a putative equality.
Taking \(E_0=\pi_{K^\perp}E_1\) gives the strict joint image inequality on \(\ker T_{\rm obs}\), hence nonnegative gain on type one for arbitrary pairs and the required interpolation in the weight.
For a space of dimension at most the tuple order \(l\), a joint dimension loss outside \(K\) would give gains at most \(-1,l\) using only its projection on type zero, impossible for \(\nu<1/(l+1)\).
Together with injectivity on \(K\), this proves the low-dimensional bound.
Specialization by limits of jointly normalized maps preserves the identities and nonzero normalization.
The substitution on \(\ker Y\) and the low-dimensional bound on \({\rm ran}\,Y\) give opposite rank inequalities for \(Y,Z\).
Equality and the strict gain on \(\ker T_{\rm obs}\) force \(u\ne0\), and cyclicity kills \(\ker Y\).
Thus \(Z\) stays injective throughout the compact normalized solution set.

On the ordinary sites the equation for \(y_i=\phi_i\) has components \(\psi_i(T')\) by (6).
List evaluation and its left inverse bound its discrepancy by \(C\Delta\).
After omitting \(T\cup P_*\cup S\), at least \(\lceil\rho n\rceil\) observed sites remain for large \(n\).
The enlarged free columns in the first inverse restore the deleted ordinary inputs and absorb the translations, including the omitted columns in both orientations.
On type zero the discarded part of \(Yy_i\) contributes only to \(D_0K\), killed by the projection.
On type one the observation is \(u b_i\).
The first inverse and subsequent projection thus recover \(\pi_{K^\perp}Yy\) off at most \(\xi n\) ordinary sites within \(C n^2\Delta\) modulo the indicated extra space.
Taking site coordinates of its images under the fixed matrix units costs only a constant dimension factor.
Since \(D_j\pi_{K^\perp}Y=ZB_j\) for \(j>0\), the uniformly bounded left inverse of \(Z\) recovers all \(B_j y\) there.
This argument never inverts \(\pi_{K^\perp}Y\) or the original noise stack, whose kernel may change.

For \(w_{T',j}\) the drift in (7) uses the right products from (5).
Stacking the noise maps simply permutes the coordinates indexed by \((T',j)\), irrespective of linear dependencies among the evaluated products.
For an unrecovered set \(R\) take \(l=\lceil |R|/2\rceil\).
The first exterior range tests on \(A\cap(O\setminus R)\), disjoint from \(S\).
In the other range \(l\le |R\cup S|\le 3l\), and extension by zero on \(S\setminus R\) preserves the tested order statistic.
Both projections kill the translations.
The scalar exterior inverse, tensored with the output identity, leaves fewer than \(l\) sites and has norm at most \(C n\sqrt{\log n}\).
Together with the ordinary letter norm bound \(n^3\) this gives the stated \(C n^6(\Delta+\delta')\) error at each step.
At most \(1+\log_2 n\) steps give the claimed exponential factor.

All site maps can be fixed before choosing any channel data.
The first approximation and a single tuple of extra force terms range in spaces of total dimension \(O(\dim U+\dim Z')\).
Each update raises the polynomial degree in the fixed number of drift coefficients by at most one.
The sum of the images of their monomial coefficient matrices, followed by coordinate projections and a finite sum over dimensions, gives the common space of the asserted dimension.
The fixed finite number of site tests uses the same almost-sure preparation under arbitrary coupling across sizes.
For \(U=Z'=0\) the resulting bound controls the full norm of \(w\).
Equation (7) then controls even the values of \(\psi\) at sparse sites, proving (3).

### Actual forces and unrestricted inputs

For identity drives all tested forces lie in \(\mathcal E+\mathbb C^S\).
Projection off \(\mathcal E\) has stretch at least \(1/2\) on the entire supported part, including corrections on \(S_0\).
Restricting that part to \(S\setminus S_0\) leaves precisely the combination of \(a_h\) in (8).
Its left inverse costs at most \(n^{C_1}\).
For a stacked output functional with \(M>0\), the left product estimate gives a single positive noise index attaining at least \(cM\) on one axis and one list product.
Compose the functional with this noise on all axes.
If at least \(\eta n\) ordinary sites failed the lower bound, (8) on those sites would give \(cM\le e^{C_2(\log n)^2}\sqrt n\,e^{-(\log n)^3}M\), impossible eventually.

For (9), \(\mathbb C^{O_1}\cap\mathcal E^\perp\) has dimension at least \(k+1\).
For an orthonormal frame of that width, the squared moduli of its maximal minors sum to one by determinant expansion.
The selected square restriction and its adjoint have least stretch at least \(\binom n{k+1}^{-1/2}\), since all singular values are at most one.
Projection onto the frame is dominated by projection off \(\mathcal E\), giving the stated stretch on that coordinate support.
In each input channel the supported space meets the good subspace nontrivially by codimension.
For a unit vector there, every force in (1) is a translation plus a column on this support, so \(\Delta\le M\) with zero extra spaces.
Applying (3) to \(T'p\) and using \(p q_{r\beta}=q_{r\beta}\) bounds the coefficient of this actual supported column with the reciprocal stretch loss.
No half-projection assumption is needed here.
The coefficients are fixed as the input varies, so summing over the fixed channels bounds the force discrepancy for every input with \(S=\varnothing\).
Now (2) with the original \(Z'\) proves (9) with a space independent of \(k\) and the successful tests.
The sufficient expansion for \(p\) works because \(T'N_jL\) is a bounded input expression also at \(j=0\).

The probability estimates for the ordinary preparation and first inverse are used at their fixed stated scope.
This review checks their application and the deterministic recovery argument, without a new audit of all earlier random matrix estimates.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0695_v1.md#statement) | All hypotheses and uniform estimates (1)–(3), with bounded expressions and arbitrary sample-dependent channel choices. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0695_v1.md#argument) | Whole proof, including both drift inclusions, quotient norms, finite and site maps, iteration, dimension and sparse consequences. |
| [Finding](#finding) | [Cyclic system](../../claims/Yin_C_F0695_v1.md#orbit) | Dual substitution, coisometry and cyclicity throughout each compact closure. |
| [Finding](#finding) | [Identity sources](../../claims/Yin_C_F0695_v1.md#drives) | Equation (8) and the fixed-row noise test including the drift maximum. |
| [Finding](#finding) | [Sparse test](../../claims/Yin_C_F0695_v1.md#operator) | Equation (9), the common space and the sufficient condition on the output idempotent. |
| [Finding](#finding) | [Singular evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope of the rational singular-evaluation question only. No completion assessment. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0680_v1.md#statement) | Array, preparation, translations, supports, quantifiers and ordinary bounds. |
| [Finding](#finding) | [Normalized actions](../../claims/Yin_C_F0643_v1.md#actions) | Amplified generators and inverse blocks used in the channel spaces. |
| [Finding](#finding) | [Polynomial modules](../../claims/Yin_C_F0688_v1.md#words) | Finite polynomial generating lists and uniform specialization. |
| [Finding](#finding) | [Drift inclusion](../../claims/Yin_C_F0643_v1.md#prescription) | Output noise span comparison, with the bounded version verified directly. |
| [Finding](#finding) | [Finite equations](../../claims/Yin_C_F0693_v2.md#statement) | Weighted inequality, specialization, cyclicity and uniform injectivity of the normalized maps. |
| [Finding](#finding) | [First inverse](../../claims/Yin_C_F0680_v1.md#first) | Fixed two-type inverse with free columns and a common exceptional set. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0680_v1.md#initial) | Projected recovery up to the point before inversion of the projected channel map. |
| [Finding](#finding) | [Exterior iteration](../../claims/Yin_C_F0680_v1.md#exterior) | Both site ranges, scalar inverses, tensor extension and error recurrence. |
| [Finding](#finding) | [Monomial count](../../claims/Yin_C_F0693_v2.md#array) | Dimension bound for fixed scalar parameter count and logarithmically many steps. |
| [Finding](#finding) | [Identity-drive comparison](../../claims/Yin_C_F0626_v1.md#linear) | Separation of the actual supported force, source contractions and fixed-row test. |
| [Finding](#finding) | [Sparse forcing](../../claims/Yin_C_F0647_v1.md#forcing) | Coordinate selection, restricted channel tests and passage to all inputs. |
