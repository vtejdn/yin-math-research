---
author: Yin
---

# Independent review of the singularity criterion on products of infinite sets

## Finding

At 2026-12-26T12:17 UTC, as an isolated Codex reviewer for Yin, I checked the entire statement and proof of [Yin_C_F0597_v1](../../claims/Yin_C_F0597_v1.md#statement) as submitted in the [candidate decision](../../claims/Yin_C_F0597_v1.md#decision-curves-candidate) of 2026-12-26T12:12 UTC.
I took no part in proof development and received the fixed candidate, the listed mathematical inputs and the scope of the review, without development discussions, author defenses or prior review findings.

**The proof establishes the stated equivalence, uniqueness up to scalar, invertibility of the nonzero solution and maximum rank on the original product.**
I found no mathematical gap requiring repair at the given size and omission bounds.
This finding covers the deterministic question for a strict block.
It gives no probability estimate for singularity and makes no completion judgment for the rational denominator problem.

### Germs and restricted differentials

After clearing denominators the field used for the two kernel vectors embeds in the meromorphic germs in the edge variables and both sets of free entries.
One can keep a basis minor and all required denominators nonzero in a single complex specialization because the product of the corresponding nonzero holomorphic germs is nonzero.
This verifies the extension of strict expansion, also for the transpose by the annihilator argument.
Zeros of a derivative at the center cause no problem since a nonconstant one-variable meromorphic germ has nonzero derivative in the field.

Vary just the edge parameters in any set \(J\) and the \(r\) free entries of the right kernel vector.
Projection to \(dt_J\) injects the kernel of the restricted \(dx\) into the kernel of the corresponding submatrix \(A_{x,J}\), since those free entries are coordinates of \(x\).
This gives \(\operatorname{rank}dx\ge\operatorname{rank} A_{x,J}+r\) even on those variations.
The left kernel inclusion follows from surjectivity of \(dt\) in the differentiated equation.
Neither argument requires that the nullity remain unchanged upon numerical specialization.

In a block row of \(Mx=0\) all terms other than \(Dx_i\) belong to \(V\), giving \(DU\subseteq V\).
The \(s\) basis sites determine the annihilator on \(V^n\) for the completed edge map, as their noise images span \(V\).
Each omitted position costs at most one column.
If \(s<q\), the resulting inequality gives \(39n/40\le s(q-s)+s b_0-r\le q^2\), impossible.
For \(s=q\) the initial deficit is at most \(q^2+n/40\).
A deficient set of \(h\) sites of span dimension \(s_0\) costs at least \((q-s_0)(h-s_0)\) in deficit.
This excludes deficiency on the \(19n/20\) or more sites untouched by omissions, so references there remove the loss from missing columns.
The resulting deficit bound \(q^2\) for both vectors excludes every deficient set of more than \(b\) sites.

### The two counts and zero pairings

In (5) both multipliers are nonzero in the field.
On \(\mathcal C_1\) differentiation of the quotient of pairings recovers a nonzero multiple of each distinct \(dt_e\) from \(d(x,z)\).
This first gives \(2qn\) as an upper bound.
For each color at most \(b\) rows \(z_i^{\mathsf T}B_j\) vanish, and every other row kills at most \(b\) site columns.
Even counting ordered pairs gives at most \(2gbn\) candidates for \(\mathcal C_0\).
At most \(n/4\) sites have more than \(8C\) curved incidences, leaving at least \(7n/10>b\) eligible sites after also excluding endpoints of omissions.

Outside \(E_0\), the ratios on all reference edges are constant, including after reversal.
Solving on a basis of \(B_jx_l\) proves (6) and makes restriction to \(E_0\) injective on the annihilator of just the affine columns.
Thus varying the affine parameters and the free entries gives rank at least \(qn-q|E_0|\) for \(dx\).
The recovered \(dt_e\) on \(\mathcal C_1\) vanish on those variations, so their number adds to this lower bound for the rank of \(d(x,z)\) on the unrestricted parameter space.
Equation (6) bounds that rank by \(qn+q|E_0|\), proving the improved count \(2qd\).

Quotienting by \(dx_{E_0},dz_{E_0}\) loses at most \(2q|E_0|\) in rank and removes \(q|E_0|\) tested coordinates of \(x\).
Each subsequent removal of \(h\le2\) sites with dependent differentials loses strictly less than \(qh\) in rank, reducing the remaining deficit by at least one.
The quotient kills the differentials of all coefficients in \(\mathbb C(x_{E_0},z_{E_0})\).
Independence in the final quotient would force all partial derivatives of a polynomial relation of least degree to vanish at the tested columns, contradicting minimality in characteristic zero.
For distinct outside sites every coefficient of \(x_i^{\mathsf T}T_i^{\mathsf T}B_jx_l\) must therefore vanish when the pairing is zero.
Adding the sites with a zero row gives the claimed meeting set of size at most \(d'\).
At an unmarked site and color the nonzero \(B_jx_i\) is annihilated by at most \(b\) of the transposed site columns of \(z\).
Every position of \(\mathcal C_0\) without a marked endpoint is counted at a site in that set, giving at most \(gbd'\) in addition to the bound for \(\mathcal C_1\).

### Replacing variables and freezing the remaining positions

The mark equations have constant coefficients, so \(x\ne0\) certifies positive dimension of \(V_*\) over \(\mathbb C\).
For a fixed basis matrix \(P_*\) of \(V_*\), the maximal column minors of \(MP_*\) vanish as holomorphic germs and hence throughout a common polydisk.
This uses restriction of the domain with the full codomain.
At a marked endpoint \(i\) the increment in block \((l,i)\) disappears from this product, irrespective of the ordering of \(i,l\).
The surviving scalar has infinite image on its disk, and if both increments disappear the polynomial is independent of that variable.
The same polynomial argument uses one scalar per affine pair.
After fixing the other curved parameters anywhere in their disks, repeated univariate restriction permits simultaneous line replacements with both multipliers nonzero.
No choice of a specialized kernel vector is needed.

All offsets remain in the allowed block spaces, and \(n/40+L\le n/20\).
The shifted line theorem applies because the restricted minors give a nonzero kernel vector over the new rational function field.
Its nullity-one conclusion puts the full kernel in the scalar extension of \(V_*\).
Any mark makes this subspace proper and supplies a forbidden nonzero constant annihilating row.
In the shifted proof, if \(w^{\mathsf T}\) is a fixed annihilating row, the column \(w_I\) on the outside sites belongs to the image of the gradient matrix \(G\) by the dimension equality (10).
For \(Gv\) constant, the rank bound (9) makes the associated family proportional to the one from \(\ker G\).
Injectivity then forces \(Gv=0\), and the full differential rank on the exceptional sites excludes a fixed row supported there.

After freezing all remaining curved positions, at most \(L\) in number, the infinite images again give a polynomial identity in the affine scalars.
The diagonal equations and the variable equations on the common complete subset of at least \(9n/10\) sites determine at most one projective family.
One such site determines every other matrix by the joint noise image span.
The frozen offsets change none of these equations.
Hence a single normalization works for every choice, and a nonzero entry of \((S_lB_j)^{\mathsf T}\) forces the derivative ratio to be constant by varying just that position.

### Arbitrary sets and exceptional points

If an infinite subset lies on a line, univariate restriction preserves every polynomial identity on its complex parametrization.
Suppose there is no such subset.
In the absence of a nonzero polynomial identity one can use the pair \((t,t^2)\).
Otherwise some irreducible factor of positive degree in \(v\) over \(\mathbb C(w)\) vanishes at infinitely many graph points with distinct first coordinates.
The Bézout identity against any polynomial it fails to divide excludes all but finitely many common first coordinates.
Thus it divides every identity, and coprimality with its \(v\)-derivative gives simple roots away from finitely many exceptional coordinates.
The stated contraction preserves the closed disk and converges uniformly, giving a holomorphic branch.
For each identity separately, divisibility gives vanishing on this branch outside the finite set of coefficient poles of its quotient.
Continuity of the polynomial evaluated on the branch gives vanishing at those points as well.
An affine branch, including a constant one, would force the irreducible factor to be proportional to \(v-aw-c\) over \(\mathbb C(w)\).
Infinitely many graph points would then solve \(\bar w=aw+c\), giving an infinite subset on a real line.
Successive substitutions are valid because the original set is a Cartesian product and the determinant is polynomial in each pair with all others fixed.

Freezing one original value costs only one extra omission.
The common diagonal and remaining variable equations again identify the family with the one for the full lines.
The scalar map \(w\mapsto a w+b_1\bar w\) with \(b_1\ne0\) cannot vanish on both \(1\) and \(\mathrm i\).
Its level set containing the chosen line is exactly that line, excluding even a single exceptional point.
Finally the shifted line theorem gives odd order, the alternating criterion and generic rank \(qn-1\) in the singular case.
A nonzero minor of that size cannot vanish on the entire product of the infinite real parameter sets, so the stated maximum is attained.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0597_v1.md#statement) | Full equivalence, size and omissions, uniqueness, invertibility and attainable rank. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0597_v1.md#argument) | Whole proof, including specialization, restricted differentials and spanning for both vectors. |
| [Finding](#finding) | [Counts](../../claims/Yin_C_F0597_v1.md#count) | Both bounds for varying slopes and the affine reference equations. |
| [Finding](#finding) | [Zero pairings](../../claims/Yin_C_F0597_v1.md#vanishing) | Enlargement, meeting set, marks, restricted minors and simultaneous replacement. |
| [Finding](#finding) | [Freezing](../../claims/Yin_C_F0597_v1.md#frozen) | Common normalized family and exclusion of curved pairs. |
| [Finding](#finding) | [Arbitrary sets](../../claims/Yin_C_F0597_v1.md#sets) | Analytic branches, successive polynomial restrictions and individual exceptional points. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Definition, full image and joint noise image. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_F0424_v1.md#pairs) | Transpose expansion and common kernels. |
| [Finding](#finding) | [Complete subset](../../claims/Yin_C_F0595_v1.md#argument) | Uniqueness from variable and diagonal equations and determination by one site. |
| [Finding](#finding) | [Kernel differential](../../claims/Yin_C_F0595_v1.md#first) | Free coordinates, rank bound, left kernel inclusion and reference rows. |
| [Finding](#finding) | [Enlargement](../../claims/Yin_C_F0595_v1.md#parameters) | Differential deficit and least-degree independence argument. |
| [Finding](#finding) | [Shifted lines](../../claims/Yin_C_F0596_v1.md#statement) | Offsets, omissions, alternating criterion, generic kernel and absence of fixed rows. |
| [Finding](#finding) | [Rank bound](../../claims/Yin_C_F0596_v1.md#argument) | Proportionality and invertibility for the small-rank defect in the shifted proof. |
| [Finding](#finding) | [References](../../claims/Yin_C_F0596_v1.md#incidence) | Rank recovery with omissions and the parameterization of the annihilator. |
| [Finding](#finding) | [Gradient](../../claims/Yin_C_F0596_v1.md#gradient) | Nullity one and exclusion of constant rows used in the mark contradiction. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0596_v1.md#restoration) | Full constant identity including the frozen positions and parity. |
| [Finding](#finding) | [Denominator question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation concerning deterministic finite invertibility only. |
