---
author: Yin
---

# Cost of prescribing a pure unit on one orientation of a repeated type

## Finding

At 2026-12-27T04:59 UTC an isolated agent working for Yin independently reviewed the full [statement](../../claims/Yin_C_F0689_v1.md#statement) and [argument](../../claims/Yin_C_F0689_v1.md#argument) of the candidate dated 2026-12-27T04:55.
The reviewer had no part in developing the proof and received the fixed candidate, the permitted mathematical inputs and the review instructions.
The review used the linked definitions and comparisons below without consulting development discussions, strategies or prior findings.

**Verdict.** The argument establishes the stated lower bound for all fixed \(r,s\ge2\) and \(\kappa>0\).
I found no outstanding mathematical gap at this scope.
The bound applies to every solution of the exact prescription at every ordinary site, including sites where a right inverse is available.
It makes no assertion of solvability at every site.

### Realization and signs

The strict upper entries in both arrays are mutually independent, centered and of modulus \(1/\sqrt n\).
The diagonal averages in (D-trunc) are \(t_n^2\) and zero.
The free denominator has no atom at zero by the defining semicircle law.
Each even-order principal submatrix of \(Y\), divided by \(\mathrm i/\sqrt n\), reduces modulo two to identity plus a square-zero matrix.
This proves the claimed nullities in both parities, including nullity one in odd order by skew symmetry.
The two Gaussian kernel projections are nonzero almost surely simultaneously at all odd sizes, and the even sizes use the empty border.
In the homogeneous bordered equations the last auxiliary unknown \(u\) satisfies \((Y^3+E)u=-YBx\) for the output unknown \(x\).
Projection onto the kernel forces the scalar multiplier in the rank-one border term to vanish.
Hence \(Yu=-Y^\dagger Bx\), and \((R-z)x=0\) forces \(x=0\) for nonreal \(z\).
Transversality then forces all remaining unknowns to vanish.
The two Jordan summands are untouched by this border.

The ratios of drift to active coefficient on the two scalar \(x\)-types are \(-z,z\).
They give precisely the same-type and partner matches under signs \(+1,-1\), respectively.
The other middle pivot \(v+1/z\) has only the positive match, and the outer constant types are unselected.
The scalar noise equation forces \(G=S\) with minimum modulus \(1/2\).
For the negative sign every first minimizer is constant, and the resulting imaginary differences give weighted phase one, also the default on excluded edges.
The zero quantile implies a strict majority of identical minimizing phases, so both coordinate medians are fixed in every row.
The two gauges together preserve the imaginary off-diagonal entries up to signs, leaving defect \(t_n\).

For the positive sign the sum of squared singular values is at least \(2n-4\) for every diagonal unitary, by the expansion of the squared real parts in the candidate.
The net estimate has exponent \(2\log 9-25/4<0\) since the sum of squared sign coefficients is at most \(2/n\).
It gives eventual operator norm at most \(20\) for the difference under any cross-size coupling.
Thus at least \((n-4)/399\) singular values exceed one, enough for every \(0<\alpha\le1/1000\) eventually.
Conjugating the gauges for reversal preserves these bounds, as does replacing \(H\) by \(Y\) for the positive test.
This proves the minimum without selecting favorable ties or excluding sites.

### Admissible units and drives

At \((x,v)=(0,1)\) the unbordered substitution is invertible throughout the disk, also on the signed transpose with either sign of \(v\).
In \(L=U^{-1}A_x\) the two nonzero primary components have nilpotent parts of indices \(r,s\), since each is \(J_k\) times an invertible polynomial in \(J_k\).
This rules out splitting the copies.
The polynomial selector at \(-1/z\) vanishes at zero and is central by the direct sum, so its ideal is idempotent and contained in every noise power.
Inverting \(L\) on this component gives \(P_aU\) in the ideal, hence the pure output-to-input target \(P_a\).
The transposed orientation permits the corresponding ideal with zero target.
For the combined tuple one can take congruences of order \(\max(r,s)\) at both nonzero eigenvalues.
The selector at \(-1/z\) now picks plus \(a\) and minus \(c\), where the noise is identity, and the opposite selector sees minus identity.
This verifies the two pure paired maps in the normalized spaces even though the actual shifted array does not obey the negative sign on the diagonal.
The two-list prescription in the comparison requires neither exact signs nor the matching identity.

Restricting the full inverse equations contributes only omitted columns and the left Gaussian border column, or the conjugate right column on transposition.
The enlarged omitted space has dimension \(o(n)\), leaving enough available sites for every fixed \(b\ge4D_*^2\).
Distinct coordinate sources have stretch one.
Opposite equiprobable candidates preserve the sign law under independent marking, and disjoint groups of \(m_j\) leaves give orthogonal columns of lengths \(2\sqrt{m_j/n}\).
The reverse increments differ from the forward ones by a common minus sign, which can also be absorbed in the signed drive.
Only the increment convention is used here.
The same complex \(y\) occurs on both sides.

### Order of the loss and coordinate changes

The opposite \(c\)-block contains \(-W^{\mathsf T}-z=H-(z+t_n)\).
The diagonal and the \(s-1\) distinct subdiagonals therefore impose a zero of order at least \(s\) at \(w_1\) on the same scalar resolvent entry tested at \(w_0\).
After division by \((w-w_1)^s\), the Taylor coefficient of degree \(r-1\) at \(w_0\) is
\[
 e_i^{\mathsf T}R(w_1)^s R(w_0)^r Fy .
\]
Its modulus is at most \(\|y\|\) throughout the disk.
For the pure first target only the term of modulus \(\binom{s+r-2}{r-1}|\lambda|(2t_n)^{-(s+r-1)}\) can survive in the product expansion.
This gives the stated constant and also covers \(\lambda=0\).

For the transformed target with representative \(b(z)(x-z)\), taking traces in (8) gives \(r a_0=r\lambda b(z)\) because the selector and coefficient are triangular in the flag and the pure unit selects exactly those \(r\) positions.
The bounded inverse substitution bounds \(|b(z)|\) below, and pulling the target back gives \(|a_k|\le C|\lambda|\) for \(1\le k<r\).
Their total contribution in (7) is \(O(t_n|\lambda|)\), uniformly absorbable.
Rescaling the representative scales the unclipped test by \(|b(z)|\).
Conjugate site gauges with the transported forces contribute only unit phases, including the center phase for a single star.

Consequently a fixed power \(L<r+s-1\) costs at least a constant times \(e^{(r+s-1-L)\kappa n}\) for \(\lambda=d^L\).
The uniformity on a positive-area compact set prevents removal of the obstruction by the allowed exceptions.
The proof uses the fixed off-diagonal entries of the target and the zero opposite response.
It leaves open the cost when those entries can be chosen jointly with the diagonal, as well as the optimal upper exponent.

**Sources and limits.** The cited interfaces supply the conventions and hypotheses used here.
I found no unresolved source dependency in the lower bound.
The broader upper estimate and weighted determinant implication were checked for their scope only.
This finding gives no conclusion on convergence or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0689_v1.md#statement) | All quantifiers, exact target, cost, uniformity and stated limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0689_v1.md#argument) | Whole proof from the singular realization through the scope of the obstruction. |
| [Finding](#finding) | [Defect](../../claims/Yin_C_F0689_v1.md#defect) | Both signings, both gauges, singular count and reversal. |
| [Finding](#finding) | [Units](../../claims/Yin_C_F0689_v1.md#units) | Nonsplit flags, selected ideals and pure targets. |
| [Finding](#finding) | [Drives](../../claims/Yin_C_F0689_v1.md#drives) | Actual inverse lists, coordinate sources and edge groups. |
| [Finding](#finding) | [Multiple zero](../../claims/Yin_C_F0689_v1.md#jets) | Resolvent coefficients, constant and power for all target scalars. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_F0689_v1.md#coordinates) | Channel changes, rescaling and common site gauges. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose realization within the rational question. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling, truncations and cross-size coupling. |
| [Finding](#finding) | [Quantitative prescription](../../claims/Yin_C_F0675_v1.md#statement) | Second assertion, type selection, width and cost comparison. |
| [Finding](#finding) | [Defect definition](../../claims/Yin_C_F0674_v1.md#statement) | Eligible list, deterministic gauges, scalar minimization and clipping. |
| [Finding](#finding) | [Identity drive](../../claims/Yin_C_F0643_v1.md#prescription) | Full channel columns and shared axes. |
| [Finding](#finding) | [Marked directions](../../claims/Yin_C_F0664_v1.md#axes) | Star supports, directed increments and signed drive convention. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0621_v1.md#border) | Physical groups, transverse columns and inverse equations. |
| [Finding](#finding) | [Paired units](../../claims/Yin_C_F0653_v1.md#signed) | Algebraic signs, representatives and pure maps in (S1)–(S4). |
| [Finding](#finding) | [Second gauge](../../claims/Yin_C_F0584_v1.md#phase) | Quantile minimization, medians and square roots. |
| [Finding](#finding) | [Direction law](../../claims/Yin_C_F0584_v1.md#switch) | Weighted phases and excluded pairs. |
| [Finding](#finding) | [Normalized actions](../../claims/Yin_C_F0643_v1.md#actions) | Substitution and stable noise power. |
| [Finding](#finding) | [Ordinary units](../../claims/Yin_C_F0628_v1.md#units) | Polynomial selectors and repeated common units. |
| [Finding](#finding) | [Selected ideal](../../claims/Yin_C_F0643_v1.md#fewer) | Idempotent ideal and product with inverse substitution. |
| [Finding](#finding) | [Gaussian ranges](../../claims/Yin_C_F0631_v1.md#gaussian) | Availability and supplementary columns in each orientation. |
| [Finding](#finding) | [Source equations](../../claims/Yin_C_F0631_v1.md#statement) | Ordinary restrictions, stretch and complex linear lists. |
| [Finding](#finding) | [Linked bases](../../claims/Yin_C_F0653_v1.md#normalization) | Flag changes and preservation of the transpose convention. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Definition for the scalar layers. |
| [Finding](#finding) | [Candidate differences](../../claims/Yin_C_F0441_v1.md#statement) | Mark representation and size of directed differences. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Sublinear omitted set. |
| [Finding](#finding) | [Exact target](../../claims/Yin_C_F0626_v1.md#statement) | Meaning of prescribing the whole indicated site block. |
| [Finding](#finding) | [Weighted determinant](../../claims/Yin_C_F0667_v1.md#statement) | Distinction between the insertion hypothesis and the prescription under review. |
