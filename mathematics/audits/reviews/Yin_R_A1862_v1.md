---
author: Yin
---

# Independent review of paths with two terms at each step of a fixed convolution matrix

## Finding

At 2026-12-26T03:24 UTC I independently checked the full statement and argument of [C1898 v1](../../claims/Yin_C_A1898_v1.md#decision-initial), dated 2026-12-26T03:21 UTC, including (1)–(7) and the two applications to the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I formed my findings from the fixed mathematics, the contract and the relevant input passages before checking the selected decisions and their review coverage.
I received no development discussion, author defense or prior verdict on this proof.

The argument proves the statement at all the indicated injective evaluations.
I found no mathematical gap or unresolved source use in this scope.

### From paths to cycles

Restriction of the convolution to \(L\otimes\ell^2(G)\) has initial support of trace \(\dim L\) by injectivity.
Its final support lies under the projection onto \((\sum_i A_i L)\otimes\ell^2(G)\), giving (2) with the summed trace.
This uses just one evaluation and also excludes a common coefficient kernel.

The total dimension of the descending central spans starts at \(rk\), so equality occurs at some step \(t\to t+1\) with \(t\le rk\), possibly at zero.
At that step the span of the pairs for each incident relation projects onto the whole central span in each coordinate, since the neighbor still has radius at least \(t\).
Each basis for \(D\) or \(R\) chosen from the respective generators has at most twice its size in nonzero coordinate projections.
On the other hand, (2) on \(A^{-1}(A(F)\cap E)\) bounds \(\dim(A(F)\cap E)\) by \(\dim\beta(E)\) because \(A_i\) takes this preimage into \(W_i\).
Thus the two lower bounds of \(\dim E/2\) must both be equalities, giving (3).
Every basis element has two nonzero projections, and those in each coordinate are independent.
A pair supported on \(i,j\) therefore cannot involve any basis element meeting a third coordinate.
This proves the exchange rule even for repeated coefficient labels and rules out a step from zero to a nonzero value inside \(E\).
Rational bases suffice since each finite system of path equations has rational coefficients.

For fixed radius the transport to each position is the same invertible product of \(P,Q\) for all words.
Transporting a relation, projecting by index and transporting back splits the relation by that index.
Iterating the splitting gives directness, without requiring the word spaces to exhaust \(E\).
For a parent of dimension \(d>0\), the loss \(2(d-d')+h-1\) is strictly positive even for no children, when it is \(2d-1\).
Zero loss requires exactly one child of full dimension.
Thus a simultaneous equality occurs for \(n\le2rk\).
Reversing about either adjacent step now maps each whole word space into a new one, using its full extension by one position.
Applying the same involution twice gives inclusion in a space meeting the original nontrivially, hence in the original word space by directness.
Applying the involution to the reverse inclusion now gives \(P E_w=E_{p(w)}\) and likewise \(Q E_w=E_{q(w)}\).

The two matchings have no fixed points, so an alternating traversal returns with its original orientation in the even cycle length, at most \(\dim E\le rk\).
Parallel edges give length two.
The values need not return, as the multiplier \(-1/2\) in the scalar example confirms.
The bound \(t+n+1\le 3rk+1\) puts the entire required interval in \(E\).
A zero center forces the adjacent input to vanish and extends by zeros for \(r\ge2\).
For \(r=1\) the positive-radius hypothesis is empty.

### Integral restriction and logarithms

On a cycle with \(2l_c\) vertices, the \(P\)-fixed space has dimension \(l_cd_c\) by free choice of one endpoint on each input edge.
The \(Q\)-fixed space is precisely the kernel of \(\beta\) there and splits over the output edges, including across cycles.
Thus each output endpoint maps isomorphically to its edge image, with opposite signs at paired endpoints, and these images are independent.
Coordinate projections preserve the cycle spaces, proving \(A_i U_c\subset V_c\).
The central input pair belongs to the corresponding \(P\)-fixed space.
Each endpoint contribution between an input and an output edge is a composition of two isomorphisms times one label.

Each rational flag cuts out a saturated lattice in the next lattice, since membership persists under division by a nonzero integer when the divided vector is integral.
Extending bases through the free quotients gives the two unimodular changes.
The successive diagonal maps identify with the cycle restrictions via the rational direct sums.
Injectivity on the first input block is immediate.
The full range is dense because its support has full trace, and projection onto the remaining output gives dense range for the square quotient, hence injectivity by the same trace comparison.
This iterates through all flags.
For a block of size \(j\), the normalized logarithm acquires weight \(j/k\) in size \(k\), so restoring the summed trace adds the block logarithms exactly.
The two constant changes contribute the sum of their log absolute determinants, zero for unimodular changes.
Injectivity permits ordinary logarithms, and boundedness excludes \(+\infty\) even if the remaining quotient contributes \(-\infty\).

The tree gauge works in the given multiplication order since \(h_b^{-1}g_i h_a=e\) on each tree edge.
Deleting the last edge leaves an even path with a forced invertible leaf block at each elimination, so \(f_c(0)\ne0\).
Only \(d_c\) rows contain the variable.
A trivial loop gives the all-identity comparison.
A nontrivial loop and its free lift both have infinite order, so the trace on their cyclic algebras is normalized circle measure, with the original summed matrix trace.
The comparison transfers injectivity in incidence coordinates and then the logarithm in integral coordinates, since the rational changes contribute the same finite constant on both sides.
The two comparisons can differ from one cycle to another.

The trivial comparison has nonzero integer determinant.
For the free comparison the extended permutations realize each nonempty reduced word of length at most \(N\) along its successive suffixes from the identity, including inverse steps.
Its nonidentity image has no fixed points in the finite regular action.
Thus all fixed Gram moments converge with trace divided only by the finite group order, giving weak convergence on a common compact interval.
Finite positive Gram eigenvalues have product at least one, including an empty product.
The mass at zero tends to zero by the closed-set inequality and limiting injectivity.
For each fixed \(\epsilon\) the lower bound for the continuous truncated logarithm therefore tends to zero.
Subtracting the truncations from a common upper bound justifies monotone convergence and gives the sign independently of the small-value bound.

### Spectral and error estimates

A small singular value forces \(|f_c|\le K_c^{m_c-1}s\).
For degree \(h>0\), factoring out the fixed leading coefficient confines the circle points to \(h\) disks of radius \(O(s^{1/h})\).
The chord estimate and \(h\le d_c\) give the claimed bound after counting at most \(m_c\) singular values per point.
A constant nonzero polynomial and an injective trivial-loop evaluation each give a gap.
For \(SLT\) the image under \(T\) of its low spectral space preserves dimension and meets the spectral space of \(|L|\) strictly above \(\|S^{-1}\|\|T^{-1}\|s\) trivially.
Projection onto the complementary spectral space bounds its dimension, with no requirement of commutation.

At thresholds \(v^{d_c}\) the total discarded dimension is \(O(v)\).
Backward substitution on the retained direct sum costs at most \(K v^{-\sum_c d_c}\), since each increasing chain of block indices uses every inverse threshold at most once.
The spectral space below or at \(v^{\sum_c d_c}/(2K)\) intersects this sum trivially.
This proves (5) for small \(s\), and the total size bound handles the rest.
As \(\sum_c d_c\le m_*\), the asserted weaker exponent follows.
Each nonempty removal decreases the size and leaves an injective integral quotient, so this also covers repeated removal, including an empty final quotient.

The projections of \(x_0,u_0\) onto \((W_{i_0}')^\perp,U^\perp\) vanish on \(\ker H\) by the cycle construction.
Factoring through the orthogonal complement of this kernel gives a finite constant for each word, hence a common constant by finiteness.
Tensoring preserves it.
Across an output step \(R_j S_j^{-1}\) takes the twisted sum to the untwisted one exactly when \(R_{j+1}=R_j S_j^{-1}T_j\).
An input step uses the same unitary on all variables.
This proves (6) even for a repeated visit treated as a separate position.
At termination any surviving word space would give a positive-dimensional \(U_c\), so both target spaces vanish.

For (7) the input residual at a paired vertex consists exactly of the discarded components.
At an output vertex Cauchy–Schwarz bounds the squared norm of the sum of the discarded terms by \(r'-2\) times their squared mass.
Subtracting that sum from \((Z\xi)(h)\) therefore costs at most \(2\|(Z\xi)(h)\|^2+2(r'-2)d((y_{i,g_i^{-1}h})_i)\) in squared error.
Breaking a path at an unpaired incidence costs just that incidence's squared norm by setting the new variables to zero.
For either direction and fixed step, partial involutions inject the surviving centers into the arriving edges.
Each paired vertex is thus counted at most twice and each failed incidence at most once, even with coincident group labels.
All sums are nonnegative and the radius is fixed.
The common coefficient kernel is zero, so \(\sum_i B_i^* B_i\) has strictly positive least eigenvalue and controls the input norm.
A sole coefficient is invertible, giving the separate one-term case.

### Dependency scope and consequences

I checked the bounded finite-tracial multiplicativity and triangular formulas against the FK52 and HS07 source units below, using their recorded source inspections without reopening the original papers.
I checked the cited passages of the seven fixed Claims and their selected independent findings at the uses below.
The Fourier and root estimates in [R1722](Yin_R_A1722_v1.md#finding) apply here by the direct one-variable calculation, without a norm threshold or a logarithmic mean formula.
The finite models and integral estimate agree with [R1534](Yin_R_A1534_v1.md#finding) and [R393](Yin_R_A0393_v1.md#determinants-and-center).
The coset label \(u_{gc}^{-1}g u_c\) acts unitarily as required.
The local incidence bijections in [R1373](Yin_R_A1373_v1.md#finding) and the growing sizes in [R1725](Yin_R_A1725_v1.md#finding) concern comparisons only.

I used [R403](Yin_R_A0403_v1.md#uniform-nullities) for the unconditional individual comparison in C461, where the supplement matches the actual nullity and the group can change.
I used [R1352](Yin_R_A1352_v1.md#finding) for C1397's unconditional equivalence for existence of uniform bounds, including the rank failure alternative.
These are the unchanged reviewed inputs at their stated scopes.
Every removed logarithm is finite and nonnegative, so divergence or unbounded loss persists on a nonempty final quotient.
For bounded initial size and coefficient sum, collecting labels and omitting zero coefficients leaves finitely many possible coefficient lists up to ordering.
Fixed choices on these lists keep the resulting sizes and coefficient sums bounded.
This proves the two reductions for the torsion-free class.
It gives neither a general bound on the final quotient nor completion of A0006.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1898_v1.md#statement) | All four assertions, including the evaluation, radius, period, basis, trace and uniformity conditions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1898_v1.md#argument) | Whole argument through (1)–(7), including iteration, degeneracies and both torsion-free applications. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity for the two constant changes, including a zero ordinary determinant. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#block-trace-weights) | Invariant coordinate corners, summed trace weights and extended logarithms. |
| [Finding](#finding) | [C1762](../../claims/Yin_C_A1762_v1.md#decision-reviewed-norm-threshold) | Cyclic Fourier trace and polynomial sublevel estimate with a fixed rational leading coefficient. |
| [Finding](#finding) | [C1574](../../claims/Yin_C_A1574_v1.md#decision-reviewed-common-cut) | Extending partial translations on balls and taking the regular action of the finite image. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Finite integral Gram products, moment convergence and logarithmic truncation for the free comparison. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Unconditional class-wide reduction of individual finiteness to injective integral Gram matrices. |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Existence of uniform finite bounds on the torsion-free class via injective square matrices. |
| [Finding](#finding) | [C1416](../../claims/Yin_C_A1416_v1.md#decision-reviewed-coset-realization) | Coset translations in (2) and the local incidence comparison for the specified pencils. |
| [Finding](#finding) | [C1765](../../claims/Yin_C_A1765_v1.md#decision-reviewed-critical-norm) | Motivating subdivision and loss in (3) at growing matrix sizes. |
