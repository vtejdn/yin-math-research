---
author: Yin
---

# Signed bordered minors with a possibly singular marked block

## Finding

At 2026-12-15T19:03 UTC I independently checked the [F0425 v1 candidate](../../claims/Yin_C_F0425_v1.md#decision-border-candidate) dated 2026-12-15T19:01 UTC for Yin.
Both zero criteria and all estimates hold for every \(0\le k<d\) and every allowed common multiplier \(F\).
I was an isolated Codex reviewer outside proof development.
I formed the findings from the candidate and its mathematical inputs without earlier reviews, development dialogue or author defenses.
I then checked the [even-size review](Yin_R_F0426_v1.md#finding) and [two-parity review](Yin_R_F0426_v2.md#finding) for the unchanged pivot estimates.

### Zero criteria

Invertibility of \(F\) preserves the rank of the first \(k\) columns, and the first \(k\) rows are unchanged.
A deficiency on either side kills every bordered minor.
At full ranks, the first rows have a \(d\)-dimensional kernel, and any vector in the kernel mapping to \((0,0)\) has \(x=0\) and \(Hz=Sz=0\), hence \(z=0\).
The vertical outputs are therefore an injective image of \(\ker H\).

Let \(Q\) consist of the chosen right inverse followed by the kernel basis.
The right inverse maps onto a complement of the kernel, so \(\det Q\ne0\).
In the augmented determinant the \(J^c\) rows match their column positions after the ordinary permutation, giving
\[
  \det\binom{E_{J^c}X}{E_IY}
     =\det Q\,\operatorname{sgn}(J^c,J)p_{IJ}.
\]
Completing \(d-h\) independent input rows to a basis gives a nonzero order-\(h\) pivot, proving \(D_F>0\).

The functional with coefficients \((S^{\mathsf T}F^{\mathsf T}u,v+P^{\mathsf T}F^{\mathsf T}u)\) annihilates the kernel exactly when it belongs to the range of \([H,R]^{\mathsf T}\).
This gives the stated bilinear complement matrix \(M_F^{\mathsf T}\operatorname{diag}(1_k,-1_d)\), interchanging the rank tests and contributing \((-1)^r\) in each swapped minor.
If \(B_F=0\), the two arrays are proportional by \((-1)^{d+1}\) on the pivot and all single replacements, since these use at most \(h+1\) output rows.
The normalization removes both the common scalar and the frame determinants, with identical replacement signs.
Thus the subspaces coincide.

Conversely, isotropy of this half-dimensional space gives equality with its complement and proportionality at every order.
The inputs fill \(\ker U^{\mathsf T}\) by dimension.
If \(E_I U\) is invertible, then \(x_{I^c}=0\) forces \(x_I=0\) by the transpose of that submatrix.
Now \(y_I=0\) forces the vertical output to vanish.
The resulting nonzero diagonal coordinate fixes the factor as \((-1)^h\), including the empty pivot for \(h=0\).
It equals \((-1)^{d+1}\) precisely for odd \(d+h\), when comparison at order \(d\) forces \(\det F\det M=0\).

### Size estimates

For invertible \(H\), subtracting \(E_I FS H^{-1}\) times the marked rows from the selected output rows leaves \((FA)_{I,J}\) in the ordinary columns.
Thus both maxima have the same factor \(|\det H|\), even for singular \(A\).
In degree \(r\), the exterior power is diagonal in the induced singular bases with entries given by products of \(r\) singular values.
In coordinate bases its norm lies between its largest entry modulus and \(\binom dr\) times that modulus.
The exterior powers of \(F,F^{-1}\) have norm at most \(L^r\).
Maximizing through degree \(k\) gives the two bounds on \(D_F\) in (3), since degree zero contributes one and factors below one need never be included.

The correction to \(FP\) has rank at most \(k\), with \(\|FP\|\le V\).
Every invertible order-\((k+1)\) restriction therefore has inverse norm at least \(1/V\), so its determinant modulus is at most \((k+1)V\) times its largest cofactor modulus.
This gives \(\rho\le2dV\) in either parity.
The lower comparison in F0422 v2 applies to this same \(FA\), including \(d=1\), with exactly the sign \((-1)^{d+r}\) and cost \(64d^3(dV)^3\).

Let \(V_j(C)\) be the span of the first \(j\) right singular vectors of \(C\) in increasing order of singular value.
Intersecting \(V_{i+k}(P)\) with \(\ker(A-P)\) leaves dimension at least \(i\).
Intersecting \(V_{i+2k}(M)\) with the ordinary input space leaves dimension at least \(i+k\), and projecting the output of \(M\) can only reduce norms.
These dimension bounds give both increasing-index comparisons for \(1\le i\le d-k\).
They control the positive logarithms outside the largest \(k\) and the truncated products after discarding factors at most one above \(d-k\).
For \(j=1\) this yields the stronger unsigned bound.
For \(j=2\) the omitted factor costs at most \(L p(d,V)B_F/D_F\) by \(\|F^{-1}\|\le L\).
Dropping the first truncated factor in the unsigned bound allows the minimum in (2).
The signed product is empty when \(d=k+1\), and \(k=0\) uses \(D_F=1\).
Both determinant polynomials for the shift by \(tI\) are monic, including the constant one for the empty block.
Taking \(t\to0\) outside their finite zero sets preserves both bounds by continuity, with no division by a vanishing minor.

### Sources and scope

The signed coordinates and ratio match the cited project inputs.
The remaining steps are elementary finite-dimensional calculations with no unresolved external dependency or attribution issue identified.
The proposal supplies motivation only.
This finding gives a pointwise upper estimate and a sufficient test for singularity.
It gives no probabilistic converse or completion assessment for F0012, F0013 or F0014.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0425_v1.md#statement) | Both zero tests, determinant bounds, constants and comparison for invertible \(H\). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0425_v1.md#relation) | Complete proof from the rectangular ranks, including frame signs, orthogonality and both parity implications. |
| [Finding](#finding) | [Quantitative comparison](../../claims/Yin_C_F0425_v1.md#size) | Exterior norms, singular value indices, both products and extension to singular blocks. |
| [Finding](#finding) | [Two-parity ratio](../../claims/Yin_C_F0422_v2.md#statement) | Definition and least singular value bound for \(FA\) with rank allowance \(k\) and norm bound \(V\). |
| [Finding](#finding) | [Pivot estimate](../../claims/Yin_C_F0422_v2.md#chart) | Output determinant sign and polynomial cost of the lower comparison. |
| [Finding](#finding) | [Frame coordinates](../../claims/Yin_C_F0422_v1.md#chart) | Signed row convention and parity-independent adjacent order estimate. |
| [Finding](#finding) | [Output comparison](../../claims/Yin_C_F0422_v1.md#lower) | Perturbation and least singular value transfer used with the two-parity sign. |
| [Finding](#finding) | [Small-minor proposal](../../ledger/Yin_L_F0080_v6.md#local) | Identification of the marked coordinates and signed sums only. |
