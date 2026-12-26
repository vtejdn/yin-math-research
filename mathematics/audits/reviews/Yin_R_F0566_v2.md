---
author: Yin
---

# Principal deletions and the first \(r\) inverse singular values

## Finding

On 2026-12-26T06:27 UTC an isolated agent outside proof development independently reviewed the full [exterior comparison](../../claims/Yin_C_F0563_v2.md#statement) and its argument for Yin.
The inputs were the fixed candidate, its mathematical dependencies, the indicated Task scopes and the governing rules.
The earlier deletion Claim included its own assessment, but I checked the steps used at \(h=0\) directly.
I consulted no other review, development discussion or strategy.

**Verdict.** The proof establishes (1) and (2) for invertible ordinary evaluations under the stated assumptions.
I found no remaining mathematical gap in this scope.
The estimate holds eventually almost surely at each fixed admissible point, and on compact regular regions off base area tending to zero simultaneously across retained sheets.
It gives neither uniform control at every point of a chart nor a conclusion for singular evaluations beyond the earlier Claim.

### Exterior size and common sites

Write \(L=X\operatorname{diag}(s_l)Y^*\) with increasing singular values.
Then \(L^{-\mathsf T}e=\bar X\operatorname{diag}(s_l^{-1})Y^{\mathsf T}e\).
For the selected \(a>0\) the first \(a\) columns of \(Y\) have residual norm at most \(e^{-b^4}\), even if the cutoff at \(r\) splits a tied subspace.
The separate site test applies to the determinant of their first \(a\) rows at a site, whose coefficient norm is \(\sqrt{a!}\).
Projecting onto the first \(a\) columns of \(\bar X\) and using the first \(a\) columns of \(e\) thus bounds the product of the largest \(a\) stretches from below by \(e^{-b^3}\prod_{l\le a}s_l^{-1}\) outside the stated exceptions.
The transpose force estimate gives every stretch at least \(n^{-4}\).
Relative to \(\prod_{l\le r}\max(1,s_l^{-1})\) the total loss in the logarithm is at most
\[
 b^3+4(r-a)b+(r-a)b^4\le (r+1)b^4
\]
eventually, also with the empty projected minor for \(a=0\).
Paired bases can be chosen measurably by orthogonalizing projected coordinate vectors on each multiplicity stratum.

The omitted sites and available sources are fixed before the marks inside \(V_0\).
The principal correction stays fixed, as must any allowed alternative correction satisfying the two range conditions and the frozen data rule.
Intersecting failure with the simultaneous member tests first avoids any rate assumption on their eventual validity.
From mass above \(n^{-6}\), the exponentially small cut losses and averaging leave a product experiment with success probability at least \(n^{-8}\).
The ordered cut from the passing centers to \(V_0\) supplies a positive multiple of \(nb_n\) designated marks in every success.
The cube therefore retains the center test at every corner.
Removing the bounded set of touched sites leaves bad density at least \(\eta/2\) at each corner.
The box inequality averaged over sites gives common density at least \((\eta/2)^{2^m}\) in expectation before discarding coincidences, which cost at most \(m2^{-L_0}\).
The remaining subcube has disjoint nonempty changes and the asserted common bad set.
Maximizing \(H_r\) there gives (4) by division by \(|\det E|\), with the single factor \(\Lambda\) at the base.

### Corner determinant and elimination

At \(h=0\) expansion along the selector rows and columns removes the duplicated center and the chosen site channels in the border.
Eliminating \(E\) gives the displayed block determinant of the earlier proof up to sign, without inverting the center deletion.
Since \(B(0)=e^{\mathsf T}E\), the added \(e\) makes \(V(0)=0\).
For \(U=Q_U R_U\) with \(Q_U\) isometric, \(W=\bar Q_U\) gives \(U^{\mathsf T}W=R_U^{\mathsf T}\), attaining the exterior norm.
Only \(r\) affine rows vary in \(Z_x(W)\), so the alternating sum on each group of \(r+1\) axes vanishes.
This proves (6) with one \(W\) for all groups and sites.

Applying \(E\) and \(E^{\mathsf T}\) to the respective lists gives the central force and the disjoint leaf differences, each difference containing a scalar multiple of \(I_r\) of modulus at least \(1/(3n)\).
The force bound therefore gives minimum stretch at least \(1/(3n^5)\) on each list.
Orthonormalization preserves the source supports of their residuals.
For the transpose list \(QR\), the formal row substitution \(W^{\mathsf T}Q\) has entries bounded by one and reproduces \(V(x)^{\mathsf T}W,U^{\mathsf T}W\) after multiplication by \(R\) and transposition.
It need not be an actual site restriction.
Bounded monomial count now gives (7) without dividing by the norm of the forward substitution.

At each site let \(v\) be the rank of the coefficient table and choose a \(v\)-minor \(\Delta\) of largest modulus.
Its \(v\) columns in the full table span all the coefficient columns.
Adding the terms involving the common unknown block to the appended column leaves the determinant unchanged there.
All cofactors in that column are bounded by the chosen minor in modulus, also for rank zero with empty minor one.
In the formal observations the \(r\) diagonal derivatives in the appended \(F_i\) kill every coefficient of a nonempty minor and leave \(\pm\Delta Z\).
Only the inverse first-list transformation enters the derivative cost.
Compactness on the fixed coefficient spheres and absence of zero divisors give the product lower bound after substitution.
The appended determinant has positive homogeneous degree since each coefficient column has fixed degree and the last column has degree \(2r\).
Only finitely many index choices occur for fixed \(r\), so the simultaneous joint test leaves a common bad site outside their combined exceptions.
There \(\Lambda|\Delta^\circ|_c>0\) cancels from the two estimates, which would require \(1\le C_r n^{C_r}\exp(b^3-b^4)\).
This is impossible eventually.

### Probability, responses and limits

Summation uses only the single-size failure bound with the tests imposed and their almost-sure eventual validity, so arbitrary coupling across sizes is permitted.
The measurable correction rule, finite determinant comparisons and rank-stratum tests permit Fubini and bounded convergence on bounded patches with finitely many sheets.
Cramer's numerators are order \(N-r\) minors.
For an order \(k\) Schur minor the corresponding bordered determinant has order \(N-r+k\), and
\[
 H_r(L)\prod_{a=r-k+1}^r\min(1,s_a)
 =\prod_{a\le r-k}\max(1,s_a)\prod_{a>r-k}s_a .
\]
This dominates the exterior norm at that order, including \(k=r\), and division by the passing deletion bound proves (2).

The fixed force, separate and joint polynomial estimates are used at their stated scopes, with separation for both signs on the active colors.
I found no missing substantive source in the new argument.
This review checks the use of these inputs and does not re-audit their entire source chains or establish the planar convergence requested in F0012.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0563_v2.md#statement) | Both estimates, invertibility, separation, coupling and evaluation quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0563_v2.md#argument) | Whole proof including the leading plane, designation and choice of base. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0563_v2.md#selection) | Full columns, maximizing isometry and common corners. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0563_v2.md#elimination) | Coefficient scale, differentiation, simultaneous tests and contradiction. |
| [Finding](#finding) | [Responses](../../claims/Yin_C_F0563_v2.md#response) | Entry and Schur minor bounds through order \(r\). |
| [Finding](#finding) | [Planar question](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of intermediate progress only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within sizes, (L-off), (D-trunc) and arbitrary coupling. |
| [Finding](#finding) | [Earlier scope](../../claims/Yin_C_F0563_v1.md#statement) | Normalization, ordinary operator, correction and evaluation conventions. |
| [Finding](#finding) | [Conditional experiment](../../claims/Yin_C_F0563_v1.md#argument) | Exposure, costs and common bad sites at \(h=0\). |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0563_v1.md#border) | Identity (5) with \(J=I_r\). |
| [Finding](#finding) | [Lists](../../claims/Yin_C_F0563_v1.md#frames) | Both source-supported equations and inverse substitutions. |
| [Finding](#finding) | [Minor table](../../claims/Yin_C_F0563_v1.md#elimination) | Rank selection, homogeneity, raw derivatives and product estimate. |
| [Finding](#finding) | [Exceptional sets](../../claims/Yin_C_F0563_v1.md#area) | Summability, measurability and area transfer. |
| [Finding](#finding) | [Joint test](../../claims/Yin_C_F0561_v1.md#statement) | Active signs, both frames, fixed degrees and simultaneous coefficient tests. |
| [Finding](#finding) | [Force](../../claims/Yin_C_F0523_v1.md#statement) | Available sources and stretch in both orientations. |
| [Finding](#finding) | [Separate test](../../claims/Yin_C_F0539_v1.md#statement) | Determinant of the leading right frame at each positive width through \(r\). |
| [Finding](#finding) | [Cube](../../claims/Yin_C_F0442_v1.md#statement) | Designated outgoing marks and disjoint groups of changes. |
| [Finding](#finding) | [Box inequality](../../claims/Yin_C_F0442_v1.md#box) | Averaging over common bad sites. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Site selection and allowed output ranges. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0540_v1.md#ordinary) | Normalized channels and fixed principal block convention. |
| [Finding](#finding) | [Exposures](../../claims/Yin_C_F0542_v1.md#central) | Conditional product within the available sites. |
| [Finding](#finding) | [Marks](../../claims/Yin_C_F0441_v1.md#statement) | Single active color, cut counts and lower change magnitude. |
| [Finding](#finding) | [Range tests](../../claims/Yin_C_F0539_v1.md#area) | Joint measurability on regular sheets. |
