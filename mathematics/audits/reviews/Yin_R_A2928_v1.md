---
author: Yin
---

# Rank and denominators for both changes in a finite-dimensional twist

## Finding

At 2027-01-01T18:11 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A2938_v1.md#statement) and [argument](../../claims/Yin_C_A2938_v1.md#argument) of C2938 v1.
The reviewer had no part in development and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary inputs without development discussions, defenses or prior findings.
The argument establishes the stated comparison, both obstructions and the cyclic example.
The shear consequence uses the rank threshold in (3), as detailed below.
The comparison needs a separate bound on the real logarithmic cost to disprove uniformity and gives no individual divergence.

### Stationary coordinates and characters

In the [incidence graphs of C1108](../../claims/Yin_C_A1108_v1.md#partitions-and-their-incidence-graphs), the times at distinct sites on a line differ by a unit modulo its prime for either length, including the [longer length of C2801](../../claims/Yin_C_A2801_v1.md#a-longer-line-with-a-prescribed-initial-segment).
After fixing \(j\) coordinates, a cycle with \(l=2,3\) lines has \(O(P^{j+(21-j)l})\) point lists.
Each off-diagonal color costs \(P^{-(20-j)}\) up to a constant by the three-prime estimate, and a diagonal color saves exactly this power in the point count.
Consecutive colors differ, hence all differ in these two lengths.
Counting endpoint blocks and colors leaves \(O(P^{j+6+4\cdot10^{-6}})\) expected cycles.
Deleting all their off-diagonal lines costs at most three deletions per cycle.

Including sheets and sites, the total extra width per copy divided by \(r\) is \(O(P^{j+7+4\cdot10^{-6}-21(1-10^{-9})})=o(1)\) even at \(j=13\).
This controls both the extra selections and pivots at the [bit cost in C1108 (17)](../../claims/Yin_C_A1108_v1.md#circuit-conventions-and-the-scalar-middle-matrix) and their logarithmic cost at most the extra width times \(\log Q\).
The unchanged ratio \(m_0/(Rr)=O(P^{20\cdot10^{-9}-10^{-6}})\) and \(O(P^{0.1})\) tables keep the size \(O(nP^{0.1})\), so the polynomial multiplier contributes \(o(nP)\).
In [C1108 (8)–(13)](../../claims/Yin_C_A1108_v1.md#triangles-and-interpolation) zero directions preserve the polynomial degree bounds, and the corrections cancel removed terms before division.
The [equal-weight substitutions](../../claims/Yin_C_A2801_v1.md#line-identities-and-integral-division) still give the same vanishing and the required grid diagonal.

Omitting translations on the fixed coordinates preserves the full boxes and scalar lists for [C1107 (2)–(3)](../../claims/Yin_C_A1107_v1.md#statement).
In the [assignment of C1108](../../claims/Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms), the cell and position still recover the prime, path, intercept and sheet.
Different roles or times separate the positions on a line, and the omissions can be identical in all copies.
Thus [C1110](../../claims/Yin_C_A1110_v1.md#statement) applies with the original cost and preserves the tip links.
The original sheet difference distinguishes the primes, and auxiliary pairs never repeat.
The connected complex satisfies the [hypotheses of C787](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations), including the use of all edge generators without tree relations.
This gives infinite order of \(z\) and torsion-freeness of both \(H\) and its quotient by \(\langle z\rangle\).
The [final argument of C1108](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) therefore gives injectivity and the asserted cost and logarithm bounds.

As in [C2820](../../claims/Yin_C_A2820_v1.md#the-character-on-the-auxiliary-edges), every auxiliary vertex serves one position across copies.
Its block and fixed tuple determine its value, so the two point values and the two auxiliary values have the same right-minus-left difference on each assigned line.
Diagonal differences vanish and all face relations hold.
Taking the rational nullspace of at most \(bq\) integer equations on independent extensions and clearing denominators retains independence on restriction.
Coset representatives cancel in products, and the imposed equations make every listed label constant under \(\Phi\).

### Determinants and finite quotients

The [absorption calculation in C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) uses only unitarity at this step.
The inverse fibre action fixes the identity fibre and cancels \(\rho(s)\) on a left shift, giving \(D\) times the singular measure with the summed trace.
Right cosets preserve the input measure.
The rational group-ring units have bounded inverses, and the direct summands are injective by (1).
Thus [bounded injective multiplicativity](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and direct sums give (2) and finiteness.
The cost hypothesis gives \(\mathcal P(Y)\le -cnP/(2D)\).
Bounded order and total coefficient sum give a recurring signed template, with the same logarithms on the respective support subgroups and in their restricted direct product as in [C2814](../../claims/Yin_C_A2814_v1.md#loss-and-positive-spectral-mass).

Multiplying [C1108 (13)](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) by \(Q\) before reducing leaves \(-(Q/Q_g)U_gV_g=(1-z)D_{\rm grid}\) modulo \(p\).
Both grid weight choices are units there since \(N<p\).
In the regular representation of a finite quotient of size \(f\), one constant vector per cycle spans the kernel of \(1-z\) on that cycle, even when \(p\) divides its length.
A nontrivial image of \(z\) would force \(Rrf/2\le m_g f\), impossible.
Applying this to the restriction of every finite coset action of \(G\), including those for the kernels of \(\chi_a\bmod d\) in \(K\) for every \(d>0\), gives \(\Phi(z)=I_q\).

### The two reductions and the estimates

Choosing basis rows at a minor of least valuation gives an integral basis with identity rows, hence the whole [primitive lattice](../../claims/Yin_C_A2225_v1.md#primitive-lattices-and-lost-dimensions).
Dimension persists, projection ranks cannot increase and reducing the intersection shows that \(\partial\) cannot increase.
The coefficient valuation is multiplicative by reduction of primitive polynomials.
Integral Laurent units and their inverses specialize identically in both orders, so they preserve \(j_p\).
For a constant \(E_0\), a rank \(d\) difference from \(UC\) gives distance at most \(2d\) between the two images.
Each path contracts that distance and the two reductions of \(UCE_0\) agree, giving (5) after division by two.
On good columns the corresponding inverse rows remain a left inverse at every step.
Consequently \(A(E_0\cap W)\) reduces to the same subspace on both paths with codimension at most the number of bad indices, proving (6).

The vanished Schur complement gives (7) for columns and the transposed graph for rows, independently of the nonzero multiplier.
Exactly one pivot denominator has valuation one.
After reduction at \(p\) the outer projection consists precisely of residues killed by the corresponding numerator, since any lift of such a residue gives an integral graph vector.
Specializing variables first preserves the graph by its identity rows.
Specializing them last cannot increase projection rank, proving the sign and size of (8).
The first coset splits off for \(H\), and the complement contributes a nonnegative difference by specialization of minors.

On the first coset the [augmentation estimate of C2815](../../claims/Yin_C_A2815_v1.md#at-a-single-table) costs \(r+m_*\), with the actual enlarged correction width.
Independence of \(h\) exponent vectors makes their monomials algebraically independent even in characteristic \(p\), since distinct exponent sums remain distinct Laurent terms.
A nonsingular rank-\(t\) minor recovers the array from \(t(R+I_0-t)\) entries, giving rank at least \(a\) also for the reciprocal array.
In the [sheet calculation of C2820](../../claims/Yin_C_A2820_v1.md#separating-the-intervals), undoing the shifts on the first coset leaves exponents \(v^{a'}_{u,i}\) for the transpose of the evaluated \(V_g\) and \(-v^{a'}_{u,i}\) for the evaluated \(U_g\).
Every box is active.
Evaluation at \(2s-1\) distinct residues detects all polynomials of degree at most \(2s-2\), and the grid evaluations give independence.
Tensoring over the \(j\) coordinates and using the other grid indices with nonzero time weights gives \(s^{21}\) dimensions per independent block vector per sheet.
The rank is at least \(ar\) on each side.
Coordinate lattices split over direct sums, giving \(j_p\ge A_*\).

The evaluated right kernel of the output is constant, and multiplication by \(\Phi(M)\) transports it to the input kernel.
Transposing after evaluation gives \(\Phi(L)^{\mathsf T}\) for rows.
The same reasoning works at the stated triangular ends because the auxiliary coordinates are forced to vanish.
Only constancy on the labels is needed.
A rank \(e\) error costs at most \(2e\) in kernel distance by restricting to each kernel, hence at most \(2e\) in \(j_p\) after transport.
The [integral gate elimination](../../claims/Yin_C_A2814_v1.md#the-two-normalizations) preserves both tests on the input kernels.
Each good original index gives \(q\) good evaluated indices after the stated constant changes.
This proves (3) and (4), with fixed constants across primes when summing by \(\log p\).

For full extension and fixed \(b\) at \(q=1\), \(R-I_0+1>b\) eventually forces \(a=I_0\).
The powers follow from \(I_0\asymp P^{j\cdot10^{-9}}\) and \(\log Q\asymp P\).
In the shear consequence, “this bound” means the rank bound (3).
Telescoping controls rank by the sum of the off-diagonal ranks.
The intervening logarithmic bound (4) cannot serve as that threshold, since the example below uses at most \(n\) off-diagonal rank per side while the logarithmic lower bound grows faster than \(n\).

### The cyclic example and source scope

The central relation meets \(H\times\{0\}\) trivially, and \(g\) has infinite order since \(z\) does.
The quotient by \(\langle g\rangle\) is torsion-free, hence so is \(G\).
Every array extends by zero on \(g\), and the cyclic permutation representation respects \(g^m=z\).
Eliminating \(m-1\) consecutive variables leaves \(1-z\) per cycle.
The input shears give the two displayed diagonal blocks, whose normalizations evaluate to constants because the diagonal line values vanish.
The inverse cycle operations also evaluate to constants and act on the right of each tested change after the prescribed transpose.
One can adjoin \((m-1)n\) identities on the input side and take the pivot identities as the auxiliary block.

Only the table containing \(p\) requires a correction to either shear.
With its prescribed stack lifted over the integers, each sheet has at most \(I_0+1\) block vectors, including the outside value, each paired with at most \(s^{21}\) dimensions.
The mask for \(U_g\) is common to the blocks.
Keeping the extra positions adds at most \(m_*\) to the rank.
Subtracting the lifts leaves numerators divisible by \(p\), making both shears and their inverses integral there and giving (9) for every prime.
The [HS07 block formula (3)](../literature/HS07/Yin_U001.md#block-trace-weights) gives zero for both shears after converting to summed trace, with a block permutation for the lower shear.
The [circle calculation of C791](../../claims/Yin_C_A0791_v1.md#the-grid-in-the-original-matrix) applies to \(g\) by infinite order.
Thus the net cost equals \(-\mathcal P(X)\) even for \(m=o(P)\).

The cited fixed inputs and recorded trace formula suffice for these uses.
[C2821](../../claims/Yin_C_A2821_v1.md#bounds) supplies a comparison only.
This review checks applicability and the new deductions, without a fresh audit of upstream proofs or original publications and without a Task completion finding.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2938_v1.md#statement) | Both weight choices, all stationary dimensions, exact determinant comparison, rank and denominator bounds with their variants, rank threshold for shears and cyclic example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2938_v1.md#argument) | Entire proof including the construction and costs, input applicability, character extension, both reductions and kernel orientations, rank error, simultaneous prime estimates and cyclic realization. |
