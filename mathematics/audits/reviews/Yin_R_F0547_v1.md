---
author: Yin
---

# Independent review of the bounded-rank skew determinant test

<a id="finding"></a>
## Scope and verdict

At 2026-12-26T04:02 UTC an isolated Codex reviewer for Yin checked the whole mathematical argument of [Yin_C_F0544_v1](../../claims/Yin_C_F0544_v1.md#statement) as submitted with the 03:58 UTC candidate decision of that date.
The reviewer had no part in development and saw the fixed Claim, its mathematical inputs, the applicable Task scope and rules without development discussion, author defenses or prior review conclusions.

**Verdict.** Equations (1)–(3) and the stated replacement in the Brown criterion hold under their hypotheses.
I found no mathematical gap requiring repair.
The proof gives a test for convergence and leaves the general vanishing of the oscillation open.
This review covers the cited input results at their points of use, without a new full-chain review of the earlier random matrix theorems or a completion finding for F0012.

### The signed ratio and the component of the isotropic plane

When \(H\) is invertible, each bordered minor is \(\det H\) times the corresponding minor of \(A=P-SH^{-1}R\).
Thus the common factor cancels and the perturbation of \(P\) in \(A\) has rank at most \(k\), as needed for the two-parity estimate.
On an isotropic plane the second coordinate modulo the vertical outputs defines an alternating form on the first projection.
Its kernel consists of the first coordinates admitting output zero, so horizontal dimension has parity \(d-h\), equivalently \(d+h\).
The signed frame identity determines this parity continuously on the isotropic locus by any nonzero frame coordinate.

In (4) the new form matrix is \(C+T+T^{\mathsf T}+T^{\mathsf T}\bar C T\).
For \(\delta=\|C\|<1/10\) the fixed point map has norm at most \((\delta+\delta^3)/2\) and Lipschitz constant at most \(\delta^2\) on the indicated ball.
The two directed projection errors are at most \(\delta\) and \(\delta/(1-\delta)\).
The fixed point transforms by unitary congruence, so the continuous correction also works along paths of planes.

For (5) the first inequality follows with the stated parity.
For the reverse one can take \(\rho<(512d^8 V^4)^{-1}\), since outside that range the unit bound for the gap suffices.
The two pivot frames have identity rows, so replacing a unit vector in the graph by the vector with the same coefficients in its bilinear orthogonal complement costs at most \(8d^2V\rho\).
The correction therefore has gap at most \(24d^2V\rho\).
This satisfies the smallness condition in the row expansion and changes each relevant coordinate by at most \(96d^8V^4\rho<1/4\).
The projected signed sum has modulus at most \(\rho+1/2\), whereas the opposite parity would give at least \(2(1-1/4)\) at the pivot.

### The linear estimate at fixed positive order

For (6), \(Y\) is injective on \(\ker X\).
The map \(v\mapsto Xv\) identifies \(\ker(Y+FX)\) with the kernel of \(x=Xv\mapsto [Yv+Fx]\) in \(\mathbb C^a/Y\ker X=W^*\), since a zero class allows a unique adjustment by \(\ker X\).
When \(W\ne U\), extending a common basis gives independent extra row and column vectors.
If the intersection has odd dimension, its last basis vector can pair with one extra column and one extra row, leaving invertible paired blocks and an identity on the remaining extra indices.
Thus an invertible restriction exists, and scaling it prevents identical vanishing.
When \(W=U\) has even dimension, an invertible alternating restriction exists, including the empty determinant case.
In odd dimension the coefficient of degree \(b-1\) in the displayed construction detects every diagonal value of the quotient form, including \(b=1\).
The vanishing condition is exactly that this form be alternating, which also suffices by odd dimension.

The compactness argument tests first derivatives even at planes where \(X\) drops rank.
The corrected frames differ by at most \(\epsilon_j\) and give zero determinants regardless of normalization.
Subtracting their form matrices and dividing by \(\epsilon_j\) gives \(\|Z^{\mathsf T}JE+E^{\mathsf T}JZ\|=1\).
Subtracting the determinants instead gives zero derivative on the skew ball, hence on the entire skew space.
For each \(x=Xv\ne0\), the prescribed alternating restriction with radical \(\mathbb Cx\) already forces \(w^{\mathsf T}Fx=-w^{\mathsf T}Yv\) for \(w\in U\).
Extending these values to a complement gives \(Fx=-Yv\), and the kernel identification proves corank one.
Since \(x^{\mathsf T}F=(Yv)^{\mathsf T}\), the adjugate is a nonzero multiple of \(v x^{\mathsf T}\).
The derivative therefore tests \((Zv)^{\mathsf T}J E v\) on a dense set.
Polarization forces \(Z^{\mathsf T}JE+E^{\mathsf T}JZ=0\), a contradiction.

### Rank, scaling and the two-dimensional tests

Unitary congruence on \(B\) acts by \((x,y)\mapsto(U^{\mathsf T}x,U^*y)\) on the graph, preserving the pairing and both axes.
Scaling the high singular columns gives \(\det T=1/\Lambda\) and least frame stretch at least one by orthogonality.
Projecting the isotropic null vector gives a parameter of norm at least \(1/(2(1+L))\) for gap below \(1/2\), with residual at most twice the gap.
On \(\ker(FBT)\) the scaled test matrix acts by the contraction \(T\), so at most \(b_p\) singular values exceed one.
This gives the claimed upper bound without a factor exponential in \(d\).

For \(p>1\), including \(\overline{Be_i}\) in \(E\) ensures that \(\bar U U^{\mathsf T}\) fixes the high images.
The compression retains their norms and orthogonality, and the lift \(UFU^{\mathsf T}\) is skew of rank at most \(2p+2\).
The rectangular determinant identity and the least stretch bound give \(f\le K_p/\Lambda\) on the compressed graph.
The two free vectors in the dimension count let one test every bilinear matrix element in (7), since the second coordinates belong to \(E\).
Along \(D_t\) the high axes and their images stay fixed in their respective halves.
The scaled form matrix becomes \(D_t^{\mathsf T}T(B+B^{\mathsf T})TD_t\), with no increase of norm upon orthonormalization.
At zero the correction respects the direct sum by uniqueness, and the compressed part has the required parity by separation in the finitely many positive dimensions used.
The vertical part adds zero horizontal dimension.
The continuous path thus retains the required parity in the full dimension.
When there are no high axes, \(K_p/\Lambda\ge1\) already suffices.

For (2), factoring the determinant after adding \(F\) gives \(\det(I+FB)\).
The linear coefficient in \(t\) is \(v^{\mathsf T}(B-B^{\mathsf T})u\) and the quadratic one is the two-column determinant.
The circle of radius \(1/2\) is admissible and bounds them by \(2K_1,4K_1\) respectively.
For the converse an orthonormal image basis \(U\) gives \(F=U(U^*F\bar U)U^{\mathsf T}\) with a skew middle matrix of norm at most one, proving \(K_1\le3K_*\).
In the large-\(\Lambda\) case symmetric polarization and the parallelogram identity justify both the choice of \(b\) and the estimate on the symmetric part of \(D\).
The corrected plane has \(x^{\mathsf T}w=0\) by cancellation of the two terms in \(x_1 c w'/b\), and \(w=0\) leaves exactly \(x_1\) free.
Both frames retain the parameters \(x_1,w'\) among their coordinates, so each directed gap is at most \((1+2K_*)/|b|\).
This proves the reverse bound also at \(p=1\).
The scalar case \(k=0,d=1,M=(t)\) has \(K_p=1,\rho=2|t|\) and \(\Lambda=\max(1,1/|t|)\), illustrating both unbounded quantities and zero padding.
For singular \(H\), invertibility of \(M\) guarantees positivity of both maxima by the bordered-minor criterion.
The perturbation of \(H\) alone preserves \(V\), and continuity of the maximum on the fixed compact skew set passes (1) to the limit.

### Algebraic levels and weak convergence

At \(r=1\) the first cutoff result supplies both indices \(1,2\).
At \(r\ge2\) the second supplies \(r-1\) and the first supplies \(r\).
Taking sums in each orientation preserves the dimension budget and enforces both inclusions for one pair \(X,Y\).
The bounded polynomial degree of \(D_O^{-1}\) gives a fixed finite list of coefficient columns per basis vector of \(W_0\) after taking the adjoint.
Their conjugates in \(E\) ensure \(W_0\subseteq D_O^*\bar E\) simultaneously at regular levels.
The rows \(v^{\mathsf T}D_O\) have the required adjoint convention and exterior degree \(O(\dim E)\) for every allowed enlargement.

Writing \(U_c\) for the unmarked columns, the tested inverse is \(U_c^*M_0^{-1}D^{-1}\bar U_c\).
The map \(D_O^{-1}\) carries \(\bar E^\perp\) bijectively onto \((D_O^*\bar E)^\perp\).
Consequently the positive singular logarithms change by at most \(\log^+(\|D_O\|+\|D_O^{-1}\|)\) each.
Subtracting the comparisons with **the same prescribed minor term** gives \(\log L=o(n)\) in every stated norm.
Only ordinary entries affect \(V\), and the union bound for exceeding \(n^3\) in normalized strict upper entries is \(O(n^{-5})\).
The diagonal cutoff and fixed channel factors thus give \(\log V=o(n)\).

Each bordered determinant uses at most \(2k+1\) entries per monomial, even when the omitted block has arbitrary height.
The uniform algebraic estimate in the maximum norm applies separately to the two nonzero families, giving \(\log\rho=a_n+o(n)\) with a single real scalar across disks and sheets.
The polynomial loss in (1) contributes \(o(n)\) in the same norms.
Adding \(a_n/n\) to the scalar for the original prescribed minor term proves (3) with the original determinant and normalized channel factor \(q\).

The finite block sum changes the residual only by scalars and vanishing local errors.
Since \(K_p\ge1\), the proposed subexponential upper bounds in area imply vanishing differences in product area.
The affine criterion gives weak convergence on the sphere for nonzero projective sizes and on the plane for exact sizes.
For the summability test characterizing convergence in every coupling one uses a fixed measurable single-size choice satisfying the stated hypotheses in those couplings, including independent sizes.
Finite basis selection, compact maximization and integration then give single-size events for the errors centered by the unit disk mean on the indicated sizes.
Summable probabilities force eventual success at every positive rational tolerance in any coupling, while divergent sums force infinitely many failures under independent sizes.
The pathwise comparison itself allows marks depending on the whole sample.

**Source coverage.** The fixed project inputs below supply the substantive earlier estimates and the affine criterion.
I checked their hypotheses and conventions at each use and found no missing substantive source for this deduction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Numerical statement](../../claims/Yin_C_F0544_v1.md#statement) | (1) and (2), both parities, all positive cutoffs and arbitrary marked principal block. |
| [Finding](#finding) | [Graph estimates](../../claims/Yin_C_F0544_v1.md#argument) | Correction, parity and both inequalities in (5). |
| [Finding](#finding) | [Fixed dimension](../../claims/Yin_C_F0544_v1.md#finite) | Zero set and linear estimate (6) in positive dimension. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0544_v1.md#compression) | Uniform rank, (7), homotopy, rank two and singular principal block. |
| [Finding](#finding) | [Planar statement](../../claims/Yin_C_F0544_v1.md#brown) | (3), exact and projective weak criteria and single-size summability. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0544_v1.md#transfer) | Projection choices, degree and norm estimates, centering and coupling quantifiers. |
| [Finding](#finding) | [Task scope](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original arrays and almost-sure weak question only. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0425_v1.md#statement) | Positivity and Schur specialization with identity multiplier. |
| [Finding](#finding) | [Two parities](../../claims/Yin_C_F0422_v2.md#statement) | Signed ratio bounded by the gap. |
| [Finding](#finding) | [Pivot frames](../../claims/Yin_C_F0422_v2.md#chart) | Identity rows and quantitative comparison to the complement. |
| [Finding](#finding) | [Isotropic signs](../../claims/Yin_C_F0422_v2.md#cancellation) | Both vertical signs and local constancy. |
| [Finding](#finding) | [Frame perturbation](../../claims/Yin_C_F0422_v1.md#upper) | Row expansion through order \(k+1\) before cancellation. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0509_v1.md#statement) | Simultaneous spaces, omitted sites, channel trace and local norms. |
| [Finding](#finding) | [Space conventions](../../claims/Yin_C_F0508_v1.md#statement) | Definition of the prescribed minors and adjoint row exterior products. |
| [Finding](#finding) | [First cutoff](../../claims/Yin_C_F0540_v1.md#statement) | Rank and higher indices, common minor and measurable choice. |
| [Finding](#finding) | [Second cutoff](../../claims/Yin_C_F0542_v1.md#statement) | Rank minus one with both inclusions for rank at least two. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_F0511_v1.md#pairing) | Domain bijection and singular value comparison only. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Diagonal bound and negligible omitted count. |
| [Finding](#finding) | [Area estimate](../../claims/Yin_C_F0506_v1.md#statement) | Uniform vector norm estimate across all sheets and disks. |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0510_v1.md#statement) | Block normalization, centering, exact and projective events, every-coupling summability. |
