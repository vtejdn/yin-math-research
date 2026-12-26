---
author: Yin
---

# Independent review of the principal deletion estimate for \(0\le h<r\)

<a id="finding"></a>
## Finding on the full candidate

On 2026-12-26T06:24 UTC an isolated Codex reviewer for Yin checked the full statement and argument of the [fixed candidate](../../claims/Yin_C_F0563_v1.md#decision-minors-candidate), including the use of the inputs bound below.
The reviewer had no part in development and received the candidate, its direct mathematical inputs and the Task scope without development discussion, author defenses or prior review findings.
The established inputs were checked for applicability at the indicated interfaces.
Their complete earlier proof chains and Task completion lie outside this review.

**Verdict.** The proof establishes (2) at the stated scope, with no outstanding gap.
The signed transpose test uses the active colors of the joint observation theorem, with both choices of the common sign.
The extension to a measurable correction applies for each prescribed rule using the frozen data and evaluation.
Selecting a correction after observing the remaining marks falls outside this scope.
The comparison is with \(M_h\) even if \(M_r\) is much larger.

### Probability and common sites

The omitted set is determined before exposing its remaining incident edges.
Those edges and the diagonals suffice, together with the initial exposures, to fix the available sites and both off-diagonal blocks of the ordinary Schur correction.
Hermitian reflection puts the range of its transpose in the conjugated site space.
For the selected color the unrevealed eligible marks inside the available set therefore still have the product law before the event is imposed.
The cut losses are exponentially small in the original experiment, so a joint failure with the array tests of probability greater than \(n^{-6}\) leaves some frozen data with conditional probability at least \(n^{-8}\).
This argument never subtracts the probabilities of failing the polynomial tests.

For \(h>0\), put \(S=\prod_{t>h}s_t>0\).
In the exterior power of order \(N-h\) the largest singular value is \(S\).
After removing its rank-one term, orthogonality of the singular bases bounds the remaining operator norm by \(S s_h/s_{h+1}\).
The two complementary coordinates at a site have the moduli of the first \(h\)-row determinants of the small right singular frames for \(L\) and \(L^{\mathsf T}\), by the complementary minor identity for unitary matrices.
Their residual norms are at most \(s_h\).
Off the two exceptional fractions this gives \(|\det E_j|\ge S(e^{-2b^3}-e^{-2b^4})\), sufficient for (3) since \(M_h\le S\).
This includes singular \(L\).
For \(h=0\) the base determinant is nonzero and has modulus \(M_0\).

The marked cut from the remaining good centers to \(V_0\) supplies the required ordered edges.
In the resulting cube discard the center and at most \(2km'\) changing leaves at every corner.
Extend the bad-site indicators by zero to all other excluded indices in \([n]\).
The box inequality followed by Jensen gives expected common fraction at least \((\eta/2)^{2^m}\), of which coincident strings cost at most \(m2^{-L_0}\).
A distinct pair in each group retains a nonempty change because the original axes use disjoint sets of edges.
Maximizing \(M_h\) on this smaller cube bounds every common bad determinant by \(e^{-4b^3}M_h(0)\), giving (4) with the one fixed pivot \(E\).

### Border and forced columns

In the enlarged determinant the last \(p+r\) rows and columns delete exactly the duplicate central coordinates and the \(r\) coordinates of \(i\) inside \(E\).
The remaining determinant is the desired principal minor up to sign, and eliminating \(E\) gives all nine blocks of (5).
This uses no inverse of \(D_*\).
The identity \(J^{\mathsf T}B(0)=e^{\mathsf T}E\) gives \(J^{\mathsf T}B_1(0)=-I_p\).
The alternating sum over \(p+1\) axes vanishes by degree, yielding (6) in each group independently of the observed site.

On the rows of \(E\), the padded columns at \(x^a\) give
\[
 C(0)(I_r-JJ^{\mathsf T})-C(x^a)+EeJ^{\mathsf T}=C(0)-C(x^a).
\]
The transposed equation uses \(B(0)^{\mathsf T}J=E^{\mathsf T}e\) in the same identity.
In each orientation the first \(p\) forces are supported on the retained central coordinates, and each other group has its own leaf with a scalar multiple of \(I_r\) of modulus at least \(1/(3n)\).
The restricted forces thus have least singular value at least \(1/(3n)\), including when \(h=0\).
All additional output rows belong to the center.
Applying the force inequality to every linear combination gives the lower bound \(1/(3n^5)\) for each column list.
Consequently the map \(U\) from the first \(r\) rows at one site of the two orthonormal frames to raw observations is complex linear and invertible with \(\|U^{-1}\|\le 3n^5\).
The transpositions only permute entries.

### Elimination and limits

Grouping permutations by their occupied rows and columns in \(R_i\) gives (7), with \(2(r-s)\) observation factors for order \(s\).
At actual rank \(v\), the chosen columns span the coefficient table, so replacing the final column by the actual determinant values leaves \(H\) unchanged at that site.
Every cofactor in this expansion is bounded by the maximal minor modulus, proving (8) even at \(v=0\) with the empty minor.
An extra row exists also at \(v=l\).

Only the appended row uses the raw variables of \(F_i(x^a)\).
Taking its \(r\) diagonal derivatives eliminates every positive-order coefficient and leaves \(\pm\Delta Z\) from the constant term in \(R_i\).
In the matrix defining \(Z\), match the top \(h\) and bottom \(p\) rows bijectively to the last \(r\) columns.
The coefficient of the resulting monomial is \(\pm\det(J^{\mathsf T}B_1(x^a))\).
The chosen entries are distinct formal variables even for \(h=0\).
By (6) and composition with \(U^{-1}\), \(|Z^\circ|_c\ge c n^{-5r}\).
The raw derivatives become directions \(U^{-1}e_t\) after substitution.
In fixed dimension and degree the resulting bounds are
\[
 C n^{5r}|H^\circ|_c\ \ge\ | \Delta^\circ Z^\circ |_c
 \ \ge\ c'|\Delta^\circ|_c |Z^\circ|_c .
\]
The second inequality follows by minimizing the product norm on the compact pair of coefficient unit spheres, since nonzero polynomials have nonzero product.
This proves (10) with only a polynomial loss, independent of the forward norm and of the size of the pivot minor.

For the fixed sample, every index choice defines one common polynomial across sites.
Its degree is fixed by the selected columns, and the final column contributes \(2r>0\).
Ignoring the unused site rows preserves the coefficient norm in the joint test.
The finite union of exceptional sets leaves a common bad site where its selected minor is nonzero and (10) contradicts (8), since \(e^{b^3}\) dominates every fixed power of \(n\).
Thus the failure probabilities intersected with the tests are summable.
The tests hold eventually almost surely, so the first Borel–Cantelli lemma suffices under arbitrary coupling, including on the indicated deterministic subsequences.
The measurable range tests and the measurable correction permit Fubini for the failure indicators on bounded regular patches.
Bounded convergence and the finite union over sheets give exceptional base area tending to zero, with no asserted rate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0563_v1.md#statement) | All smaller indices, site count, gap, corrections, separation, coupling and evaluation quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0563_v1.md#argument) | Whole proof through the area conclusion, including exposure, complementary coordinates and common corners. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0563_v1.md#border) | Fixed pivot, determinant quotient and disjoint nonempty changes. |
| [Finding](#finding) | [Frames](../../claims/Yin_C_F0563_v1.md#frames) | Both forced lists and inverse substitution bound. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0563_v1.md#elimination) | All actual ranks, derivatives, coefficient comparison and simultaneous contradiction. |
| [Finding](#finding) | [Area](../../claims/Yin_C_F0563_v1.md#area) | Summability, measurability and exceptional sets. |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the application only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, Lindeberg and diagonal conditions, cross-size coupling. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Choice of sites and the two correction ranges. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0561_v1.md#statement) | Active signs, both frames, simultaneous polynomials, subsequences and sheets. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0540_v1.md#ordinary) | Ordinary Schur formula and deterministic change only. |
| [Finding](#finding) | [Forces](../../claims/Yin_C_F0523_v1.md#statement) | Available sources and both force bounds. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | One color, product law, cuts and increment bounds. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_F0542_v1.md#central) | Conditional experiment and fixed omitted correction. |
| [Finding](#finding) | [Separate observations](../../claims/Yin_C_F0539_v1.md#statement) | Leading determinant coordinates in both orientations. |
| [Finding](#finding) | [Successful cube](../../claims/Yin_C_F0442_v1.md#statement) | Common center and disjoint packets under polynomial event probability. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Expected common fraction after grouping axes. |
| [Finding](#finding) | [Measurability](../../claims/Yin_C_F0539_v1.md#area) | Rank strata, restricted ranges and compact tests. |
