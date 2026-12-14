---
author: Yin
---

# Independent review of the common Haar coordinate example

## Finding

At 2026-12-14T02:14 UTC I independently reviewed for Yin the [open C543 candidate](../../claims/Yin_C_A0543_v1.md#decision-initial) at unfiltered Git blob `527782443f134c42ef8bb89c8191cd8a8740b962`.
I also inspected [C542](../../claims/Yin_C_A0542_v1.md#decision-initial) at unfiltered Git blob `da99a241cbe24e18d94a40a01e5afb92ae2acb9a` while it was open.
I worked in a separate agent context and took no part in developing either argument.
I received the candidate locator, the review scope and the applicable instructions without development dialogue, defenses or prior findings on the candidate.
I formed my findings from the candidate, the Task contract and the mathematical inputs before consulting the earlier reviews of supporting results.

The [whole argument](../../claims/Yin_C_A0543_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0543_v1.md#statement), including injectivity, both logarithmic conclusions, exclusion from the rank closure and failure of a common bound for finite actions.
The coefficient functions are measurable and the size bound concerns the circuit after their selection.
The [integral group-ring questions of A0006](../../tasks/Yin_T_A0006_v2.md#contract) remain outside this conclusion.

### Polynomial and circuit

The number of boxes is at most \(2^{2k^2/3}\), strictly smaller than the number of distinct values at a transcendental point.
Their diameters are at most \(4\sqrt2\,k2^{k-k^2/3}\), so \(\gamma:=(\log 2)/6\) works uniformly for large \(k\).
The coefficient differences fit in \(k\) signed binary places.
The first successful test from a finite list is Borel, and the exceptional algebraic points can use the constant polynomial.
For fixed \(z\) it is the resulting integer list that must remain fixed when evaluating at the fresh \(w\).

On the right array of columns \((w^j x_l)_j\), the seven products in C488 expand to the ordinary four blocks \(ae+bg,af'+bh,ce+d'g,cf'+d'h\) in its notation.
Only the right entries involve inputs.
At depth \(r\) the left integers are bounded by \(2^r\), so each of \(k^\rho\) leaves costs \(O(\log k)\) signed additions, including zero and negative multipliers.
The internal sums cost \(O(\sum_{r<\log_2 k}7^r(k/2^r)^2)=O(k^\rho)\).
Computing the powers successively and reconstructing the binary sums by doubling both cost \(O(k^2)\).

Every use gets a separate copy even for repeated gate arguments.
Putting each copy chain after its source gives unit triangular auxiliary equations, at most \(2s+k\) copies and total size at most \(2k+3s\).
Each copy has a defining row, one designated use and at most one successor.
This proves the degree bounds, and each edge has at most four conflicts even with multiplicity.
Completing the five matchings by zero weights places each multiplier at its input address, giving \(P_i D_i(w)\) in that order.
The common power-of-two padding costs at most a factor two.
Eliminating the auxiliary equations leaves \(P_z(w)I_k\), with the padding acting separately by the identity.
At \(w=z\) each vector in the graph over the \(k\) inputs with padding zero has norm at least that of its input, whereas its output norm is at most \(\exp(-\gamma k^2)\) times the input norm.
The graph meets the spectral space strictly above this threshold only at zero, giving the asserted multiplicity including a possible atom at the threshold.

### Group action and implementation

Conjugating \(a\) by negative powers of \(t\) generates the dyadic translations.
The acting group is thus finitely generated, and the orbit of one lamp generates the entire base.
Each extension preserves solvability and torsion-freeness by passing first to its quotient and then to its kernel, including the extension by the infinite cyclic group acting through a permutation of order three.
The first factor meets \(H,uHu^{-1},u^2Hu^{-2}\) in the whole factor and, in some order, \(B\) and \(\langle c\rangle\).
The \(u\)-exponent separates the three orbits.
At \(s=bc^j\) the two origin labels are therefore read at \(c^{-j}\) and \(b^{-1}\) applied to their respective origins.
Each array has distinct coordinates, independent of the other array and of \(z\).

In the Fourier coordinates of C468, the input row \(g^{-1}s\) and the phase \(\omega^{s^{-1}b_e}\) give exactly (1) of C542.
The cylinder characters generate the multiplication algebra, so the same representation admits bounded measurable row functions evaluated at \(s\omega\).
The identity vector gives the expected diagonal at the identity row, summed over all matrix coordinates.
The formulas also hold on the doubled lamp base.
Each right coset of the first factor is preserved by the shifts and uses the configuration translated by its representative.

The independent Haar labels are almost surely distinct, so exchangeability gives start probability \(1/(2l-1)\) for length \(l\).
Two starts less than \(l\) apart would each have to be smaller than the other.
Consequently each offset has that probability, including the last one.
The horizontal tests are time independent and the time tests common to all horizontal rows.
Conditionally on \(z\), the two sets of tests remain independent.

The paired input and output graph for a permutation has degree two on both sides.
Alternation around each even cycle, including a double edge, sends one member of each pair into each half.
Recursing simultaneously in the halves gives the same \(2d-1\) bit positions for all permutations, starting with one layer for \(d=1\).
At output \(b\), the middle step of \(L_t^j R L_t^{-j}\) reads the decision at \(t^j(t^{-j}b)=b\).
Choosing \(L_{a^{\pm1}}\) there reads input \(a^{\mp2^j}b\).
Extending each layer by the identity off the intervals makes this a global permutation even when the intermediate translations leave an interval.
The sum of \(2j+1\) over the layers is \(d^2+(d-1)^2\).
The diagonal step and initial time give exactly \(T=2+d^2+(d-1)^2\).

Since \(c\) commutes with the horizontal shifts, \(L_c\) reads the preceding time and \(L_{c^{-1}}\) the next.
In (8) the diagonal pivots, the shifted terms and the last sum occupy distinct positions within each row.
Each shifted term uses one allowed shift and a coefficient \(0,\pm1,\pm w\).
Offsets and the translated decisions use finite lists of relative positions at each scale, giving measurable coefficients and a uniform norm bound over all scales.
On a time interval a zero output kills every \(x_j\) with \(j>0\) and all \(v_{i,0}\).
The remaining equations propagate from \(x_0\) and the last sum acts there by \(D_z(w)\) on selected blocks and the identity elsewhere.
Both \(w=z\) and the independent \(w\) avoid roots of every nonzero integer polynomial almost surely, simultaneously on the countably many cosets.
Unselected times have the identity, so both full operators are injective without a uniform inverse bound.

### Trace and logarithm

At fixed scale the finite spectral blocks are Borel and implemented by bounded coefficients on shifts \(a^h\) with \(|h|<N_l\).
At the root, conditional on \(z\in I_l\), the probability of a time start and a specified horizontal offset is \(1/((2T_l-1)(2N_l-1))\).
For fixed \(z\) summing the corresponding diagonals over offsets gives the block rank, at least \(k_l\) almost surely.
Integration gives (9) with the factor \(2^{-l}\) and no division by six.

The forward lift from \(Q_l\) uses only finitely many products at that scale, retains the initial coordinate and has closed range of the same trace by polar decomposition.
The last output has norm at most \(\epsilon_l\) times the retained norm and all others vanish.
Projection onto \([0,\epsilon_l]\) for \(|Y|\) is therefore injective on the lifted range, since every nonzero vector in the complementary spectral space satisfies the strict reverse inequality.
Polar decomposition gives the trace inequality and injectivity of \(Y\) removes zero.
Multiplication of (9) by \(\gamma k_l^2\), using \(d=O(\log k_l)\), gives a lower bound proportional to \(2^{-l}k_l^{3-\rho}/(\log k_l)^3\) for the integral of the negative part of the logarithm at every scale.
For \(k_l=2^{l^2+l_0}\) the logarithm of this bound grows as \((3-\rho)l^2\log 2+O(l+\log l)\).
This proves divergence without adding overlapping spectral masses, while the positive part is bounded on the common spectral interval.

The entry from \(v_1\) into the first output is exactly the last-time indicator, of trace \(\sum_l2^{-l}/(2T_l-1)\) strictly between zero and one.
In [C505 (2)](../../claims/Yin_C_A0505_v1.md#statement) take the subgroup to be the entire torsion-free abelian base.
Site stabilizers fix each individual lamp pointwise, satisfying (1) there even for infinite stabilizers.
I checked this use against the [reviewed descent](Yin_R_A0448_v1.md#finding).
The resulting fraction field has only trivial idempotents, so the displayed entry lies outside \(E_G\).

### Finite actions and source scope

Reduction of dyadic translations modulo an odd prime \(p\) intertwines doubling.
Multiplication by two permutes the nonzero residues, so taking their product gives \(2^{p-1}\equiv1\bmod p\) and permits the cyclic image of \(t\) of order \(m_p\).
The order \(3m_p\) for the image of \(u\) respects the permutation action.
Nonzero fixed exponents and nonzero fixed dyadic translations survive for all sufficiently large primes.
Besides the group identity tests, testing membership in \(H_p\) requires precisely vanishing of the \(u\)-exponent, the second \(c\)-component and the third \(B\)-component.
Applied to relative elements this preserves each finite list of site coincidences.
The actions are transitive and \(|H_p|\) grows without bound.

At each cutoff and moment order, even paths with adjoint steps read only finitely many translated sites, since the adjoint uses the original coefficient at the corresponding output row.
Exact return and coincidence tests thus give exact equality of the expected root diagonals for large \(p\), also for two independent fields.
In the original action the probability of reading a discarded scale on any fixed path is bounded by the number of reads times \(2^{-j}\) at cutoff \(j\).
Uniform boundedness and finitely many paths give moment convergence, allowing one choice of increasing primes for both sequences and all orders through \(j\).

I checked the finite-action consequences needed from C542 (3) directly.
In a finite acting group the expected root trace is the expected ordinary fiber trace divided by the acting group order, by invariance.
For each fixed vector of colors, the fiber is an integer Laurent matrix.
At generic rank \(r>0\) a nonzero \(r\)-minor is nonzero almost everywhere and its modulus bounds the product of the positive singular values from below by the exterior power formula.
Successive circle means of its logarithm give a lower bound by the log modulus of a nonzero integer, using the leading coefficient each time.
Bounded positive part then gives integrability, and rank zero contributes zero.
An independent field preserves these means conditionally on the colors.
For the original field, restriction to each color event preserves integrability and there are only finitely many events.
This suffices for nonnegativity in the independent model and finiteness in the dependent one, without using the general entropy estimate of C542.

Choose one integer \(M\ge1\) bounding all squared norms.
In C466 (2) the coefficients decrease and the added coefficient is nonpositive.
The geometric and harmonic series give the limit \(\log t\) for \(0<t\le M\), while every polynomial vanishes at zero.
For each majorant, trace convergence bounds twice the limit superior of the model logarithms by its limiting Gram trace.
Taking the infimum by monotone convergence of the differences from the first majorant gives twice the omitted-zero logarithm of the limit.
Thus \(\mathcal P(Y')\ge0\), and the finite logarithms for \(Y\) tend to \(-\infty\).

I found no missing substantive source input at this scope.
For attribution I used the recorded checks of Strassen, §2, pp. 354–355 in [R430](Yin_R_A0430_v1.md#transcendental-rank-finding) and of Leiserson, Lecture 17, §3, Theorem 4 in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding).
I used [Luc22 U001](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) for the corrected spectral convention and the circle formula including the leading coefficient.
I did not re-audit the external proofs, the earlier descent theorem beyond its stated use or the general comparison in C542.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0543_v1.md#decision-initial) | Open proposal and declared inputs at the inspected revision. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0543_v1.md#statement) | Group properties, six registers, coefficient restrictions, both logarithms, rank closure and transitive finite actions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0543_v1.md#argument) | Whole argument including (3)–(9), injectivity, the summed trace and transfer by Gram moments. |
| [Finding](#finding) | [C542](../../claims/Yin_C_A0542_v1.md#statement) | Representation (1) and the two finite-action consequences of (3) used above. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#fourier-coordinates-and-the-effect-of-one-site) | Left multiplication, measurable functions and expected root trace for one and two fields. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#computing-many-copies-of-one-integer-linear-form) | Seven products, signed integer costs and independent columns. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Copy chains, elimination, degree bounds and five weighted permutations. |
| [Finding](#finding) | [C482 routing](../../claims/Yin_C_A0482_v1.md#permutations-and-the-number-of-steps) | Common bit order and layer count for arbitrary permutations. |
| [Finding](#finding) | [C505](../../claims/Yin_C_A0505_v1.md#statement) | Intersection in (2) with the affiliated algebra of the entire torsion-free base. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial majorants on the common Gram interval including zero. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Omitted-zero convention, sum trace and circle mean for nonzero Laurent minors. |
