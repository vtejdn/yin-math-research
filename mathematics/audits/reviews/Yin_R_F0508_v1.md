---
author: Yin
---

# Common subspaces for large singular losses of a strict algebraic pencil

## Finding

At 2026-12-16T01:50 UTC I independently reviewed the full [F0504 v1 candidate of 2026-12-16T01:47 UTC](../../claims/Yin_C_F0504_v1.md#decision-rank-candidate) for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my initial findings from the candidate, the applicable rules, the Task scope and the necessary mathematical inputs, without prior review conclusions, strategy notes, development dialogue or proposer defenses.
I then checked the earlier findings for those inputs at the scopes below.

The proof establishes (1) for both orientations with the indicated common dimension budget and exceptional area, including the case \(j=2r\).
It requires no lower probability of field invertibility.
It leaves the first \(2r-1\) losses uncontrolled and does not bound the integral over the exceptional set or establish Task completion.

### Regular charts, heights and pivots

Choosing basis columns over the field gives a left inverse for \(B\) and a right inverse for \(C\).
These and the two factors are bounded on the enlarged compact charts after the finite exclusions.
The observation fraction in F0503 comes from the packet count and can precede those bounds and the exclusions for recovery.
Transposition preserves strict expansion by annihilators and exchanges the two inverse requirements.

The block determinant identity multiplies each minor of \(L\) by exactly one \(\det H\), including for empty \(T\).
The resulting minors use at most \(qn\) entries per monomial.
Field invertibility gives a nonzero minor at every required order on each branch, with singular evaluations negligible.
The maximum norm thus meets F0500 (4) without a cost for the number of minors.
On an enlarged fixed disk the comparison radius can cover \(8D\) from every point of each grid disk \(D\), including disks meeting the original boundary.
The area cost after summing the height tests is \(O(b n^{-3/2000})\).
A disk without a surviving point lies in this exceptional set up to null sets, so bounded overlap controls their total area.

At an invertible evaluation the log exterior norm with the common determinant factor is
\[
 G_j=\log|\det H|+\sum_{a=j+1}^N\log s_a(L).
\]
Thus \(0\le G_j-F_j\le\log\binom Nj=O_q(b^2)\), and \(G_j-G_{j-1}=-\log s_j(L)\).
Taking the positive part is Lipschitz, giving (3) on (2).
The slack from \(w/20\) to \(w/10\) permits the dense pivot search.
Replacing one pivot column gives the signed entries of the adjugate product, and bordering by one row and one column gives the residual entries.
Consequently the two scaled entry bounds are \(1\) and \(e^{-t}\), even across poles by extension, and the matrix norms satisfy (4).
The disk of triple radius centered at the chosen point contains \(D\) and lies in \(4D\).
There the nonnegative deficit \(-\log|p|\) has mean at most \(w/10\) by submean, giving the asserted relative cost \(O(w/g)\).

### Visibility and conditioning

The correction maps into \(\mathcal J\otimes\mathbb C^q\) through \(M_{O,T}\), and its adjoint has the same range inclusion through \(M_{T,O}^*\) by Hermitian reflection.
For \(L^{\mathsf T}\) the range space is conjugated.
At the chosen point the nonpivot entry of \(W\) gives the normalized residual bound \(e^{-t+3w/5}\le e^{-b^4}\) eventually.
Testing the normalized column of \(B\) in F0502 uses the bilinear transpose.
Undoing both normalizations gives a lower bound \(c e^{-b^3-w/10}\ge e^{-w}\) outside fewer than \(n/100\) sites.

Use F0441 for the selected color alone.
After revealing the marks at \(A\), the omitted sites are known, so the exposure at \(T\) fixes \(H\) and both cross blocks.
The split depends only on \(A,T\) and the center restriction uses the already known eligible graph.
A set of at least \(n/100\) low-degree centers would have average degree at least \(0.4n/3>n/10\) into the leaves.
Exposing all marks outside the retained graph leaves independent Bernoulli marks there, with the two weights in the required modulus range by (2) of F0441.
On the event tested, at least \(n/4-n/100>n/5\) centers are positive.
Each member supplies its own score and holomorphic column.
The common background includes the fixed Schur correction, and every selected \(Y\) satisfies the degree and norm requirements.
The bound \(n^{-20}\) from F0503 applies to failure together with membership, without conditioning on the score, invertibility or visibility.

### Transfer to arbitrary couplings

Field nonvanishing and the suprema can be tested on countable dense sets by the regular extensions.
The leaf part is fixed by \(A,T\).
The conclusion can search among all its subsets of the required size without referring to the eligible graph.
For a unit coefficient matrix the observation norm is bounded by the Hilbert–Schmidt norm of \(Y\), hence by \(\sqrt{2r}\,e^{w/2}\) uniformly.
The positive slack between \(e^{-t+22g}\) and \(e^{-t+23g}\) therefore permits rational basis approximations of the same dimensions for each finite score, however large.
For each proposed list of spaces the minimum distance over unit coefficients is measurable by continuity in those coefficients and a countable dense test.
Integration of the uncovered indicator and a countable union over lists give a Borel implication on the original arrays.

The graph and size failures are summable, as is \(O(n^{1/100} b n^{-20})\) for the remaining tests.
The single-size representation suffices by summability.
Intersecting with the eventual visibility and recovery events requires no independence.
For the transpose, the conjugated arrays obey the same hypotheses and the original choice of \(T\) still uses only diagonals and edges touching \(A\).

### Dimension and precision

For the \(q\) copies \(Y u_i^{\mathsf T}\) formed from rows of \(u\), the squared residuals modulo the allowed range sum to at most \(\|LY\|^2\sum_i\|u_i\|^2=\|LY\|^2\).
Their trace is precisely the observed scalar.
The omissions fit the fixed allowance of F0495 eventually.
Its enlargement is common to every observed set and space, and the added spaces are independent of the level.
Projecting onto the copies costs at most a factor \(q\).
Beyond the common sites the dimension is \(O(n^{17/100}(1+h_n)^{2r+1})=o(n)\).
The coordinate fraction can be chosen after the finite chart cover and split between the two orientations.
Taking a row of norm at least \(q^{-1/2}\) costs at most \(\sqrt q\) on normalization, and \(b^2=o(g)\) absorbs the recovery multiplier in (6).

Put \(d=2r\) and \(P=(1-\pi_V)Z\).
For the matrix \(Q\) of the top \(d\) right singular directions, the wedge of its orthonormal rows has norm one and coordinates \(\det Q_I\).
Thus \(\sum_{|I|=d}|\det Q_I|^2=1\).
The selected submatrix is a contraction, so its smallest singular value is at least its absolute determinant.
For the unit witness supported there, \(\|Pv'\|\ge\sigma_d(P)\|Qv'\|\) with \(\sigma_d\) in descending order.
This gives the claimed upper bound on \(\sigma_d(P)\), including ties and zero singular values.
The last \(j-d+1\) right singular directions give a space whose image under \(Z\) has the same dimension by the block \(pI_j\).
A unit vector in that image costs at most \(e^g\) in coefficient norm.
Since \(\log\binom jd=O_r(\log b)\), both estimates fit \(e^{-t+26g}\).
For the required losses, (3) gives \(t\ge\ell_j-w/4\ge n/(2b^3)\) eventually, and \(26g+w/4=o(n/b^4)\).

The relative exceptional area still vanishes after summing over the column sets and indices since \(w/g=n^{-1/1000}b^6\).
The sum of the disk areas is bounded, and the finite union over chart branches covers all sheets in base area.
At one fixed point the first \(h_n\) singular directions per orientation cost \(2h_n=o(n)\) in total, and their first \(j\) directions already have residual at most \(s_j\).
For the contextual tail estimate one may define the correction as zero on singular \(H\), so it uses only the permitted data everywhere.

### Sources and scope

I verified the coverage of [the ordinary sites](Yin_R_F0506_v1.md#finding), [the reflected test](Yin_R_F0507_v1.md#finding), [partial recovery](Yin_R_F0499_v1.md#finding), [the chart estimates](Yin_R_F0496_v1.md#finding), [oscillation](Yin_R_F0504_v1.md#finding), [pivot minors](Yin_R_F0439_v1.md#finding) and [the mark representation](Yin_R_F0445_v1.md#finding) for their respective uses.
The project inputs and elementary calculations above account for the new argument.
I found no unresolved source identification in this scope and did not re-audit the underlying external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common spaces](../../claims/Yin_C_F0504_v1.md#statement) | All hypotheses, both orientations, index range, dimensions, precision, area and fixed-point assertion. |
| [Finding](#finding) | [Heights and pivots](../../claims/Yin_C_F0504_v1.md#heights) | Full argument from the chart choices and simultaneous height comparison through recovery and (1). |
| [Finding](#finding) | [Alternative configurations](../../claims/Yin_C_F0504_v1.md#application) | Visibility, adaptive exposure, arbitrary events and scores, measurable transfer and summability. |
| [Finding](#finding) | [Dimension recovery](../../claims/Yin_C_F0504_v1.md#dimension) | Copies, common coordinates, projected rank estimate, all scales and final exceptional sets. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#statement) | Information fixing the sites, correction ranges, uniform visibility for both orientations and contextual tail hypotheses. |
| [Finding](#finding) | [Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the almost-sure comparison only. |
| [Finding](#finding) | [Regular charts](../../claims/Yin_C_F0492_v1.md#statement) | Degree conventions, fixed branches, margins and finite covers. |
| [Finding](#finding) | [Reflected changes](../../claims/Yin_C_F0503_v1.md#statement) | Graph, weights, background, event, column and frame hypotheses, constants and observation families. |
| [Finding](#finding) | [Scalar recovery](../../claims/Yin_C_F0495_v1.md#statement) | Uniform omissions, common sites, copywise residuals, fixed spaces and precision. |
| [Finding](#finding) | [Local oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Estimate (4) for maximum norms of all bordered minors at a given order. |
| [Finding](#finding) | [Adjugate pivot](../../claims/Yin_C_F0435_v1.md#pivot) | Algebraic identities and nonpivot block only. |
| [Finding](#finding) | [Independent marks](../../claims/Yin_C_F0441_v1.md#statement) | Single-color specialization, product representation, eligible cuts and both weight bounds. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, (L-off), (D-trunc) and conjugation. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_F0424_v1.md#pairs) | Strict expansion of the transposed tuple. |
| [Finding](#finding) | [Trace convention](../../claims/Yin_C_F0493_v1.md#statement) | Site order and the trace of the \(q\) copies. |
