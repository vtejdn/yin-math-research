---
author: Yin
---

# Spectral tests for products of distinct Wigner colors

## Finding

At 2026-12-26T11:05 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_F0590_v1.md#statement) or the [whole argument](../../claims/Yin_C_F0590_v1.md#argument) of the candidate dated 2026-12-26T10:57 UTC.
The proof supports all seven rows for each fixed \(d\ge2\), the additional assertions with fixed strict upper laws, and the examples.
There is no outstanding mathematical correction for this version.

I performed an initial independent review in a separate agent context for Yin, without participating in proof development.
I received the fixed candidate and the scope of its mathematical inputs, then checked the specified Task passages, fixed Claim inputs and the linked affine definitions.
I did not consult development discussions, strategies, author defenses or prior review findings.
I checked the use of the established weak convergence results at their stated interfaces.
The review does not reprove their underlying theorems or assess completion of either Task.

The guarantees quantify over admissible laws and every coupling of sizes.
For almost-sure convergence the event can depend on the model, coupling, product and envelope, and works for every dominated test.
Failure of a guarantee needs one admissible example, for which independent sizes are allowed.
The probability conclusion for \(V\) is pointwise in the test.
In the sharpness arguments unbounded growth ratios refer throughout to \(t\to\infty\), as required by failure of the table's asymptotic bounds.
Behavior near zero has no bearing on the choices of large levels.

### Weak limits and normalization

The diagonal contribution to (D-trunc) is at most \(D/n\).
The selfadjoint polynomial comparison applies to \(S\), whose free spectral and Brown laws agree.
For \(V\), the trailing unit triangular inverse has top right entry \(W_2\cdots W_{d-1}\), interpreted as the empty product for \(d=2\).
Thus the Schur complement is \(V-z\), including at the free inputs, and the numerator determinant has degree \(n\).
For \(z\ne0\) the drift already maps each subspace onto an image of the same dimension.
Equality for the whole tuple implies invariance under the drift-normalized noise maps, nonzero multiples of the cyclic matrix units.
Starting from a vector with any nonzero coordinate, successive applications generate all coordinate vectors.
This verifies the single strict block, with rank one in every active color, over the field and away from zero on specialization.
The realization theorem imposes no extra condition on entry directions, and exactness holds through all sizes.
The fixed-law alternative has the same independence, normalization and coupling conventions.

### Determinants and exterior powers

In (2) the only repeated unordered entries within a color arise from transpositions.
Fixing the loops also removes the potentially noncentered diagonal entries.
After they are fixed, an edge in the symmetric difference of two colored supports contributes a centered singleton.
Orienting the remaining support determines all rows, columns and bijections.
Grouping by support therefore costs at most \(2^{dk}\) in the squared norm even for nonzero pseudovariances.
The choices of row sets number at most \(n^{dk-U}/\prod_j(k-u_j)!\), and the remaining permutations cost at most \(\prod_j(k-t_j)!\).
Their product times \((D/n)^{dk-T}\) gives (2) after taking the square root and absorbing exponential factors.

Each physical pattern has \(m!\) numberings even when some labels have the same roles.
The pairing count is bounded by \(m^a\) by choosing the partner of the first remaining endpoint in each layer.
Only after taking expectations at distinct labels does the proof drop injectivity in the deterministic loop weights.
Since \(T=2a+\sum_b\ell_b\), the exponent of \(n\) is half the sum of \(2-u(b)+(\ell_b-2)_+\).
Even for \(d=2\) a marked layer forces two distinct set positions.
Thus \(u(b)\ge\max(2,\ell_b)\), and replacing \(n\) by \(k\) in its nonpositive power leaves at most \(d^a k^{m-L/2}/m!\) apart from exponential factors.
This proves the claimed exponential bound after summation.
With no transpositions the same calculation in \(L^2\) uses only independent loop second moments, covering \(c_1\) and the corresponding part of \(c_2\).

For (6), fixing a minor row and orienting its remaining edges also determines the minor column in \(FA\).
Conversely, for a fixed column the preimages of its unmarked labels cost at most \(n^{k-h}\), cancelling the variance scale.
Each squared row norm of \(A\) occurs for exactly \(\binom{k}{2a}\binom{k-2a}{\ell}\) choices of endpoint and loop sets.
The squared weights sum to at most \(n^{2a}D^\ell/((2a)!\ell!)\).
After Cauchy–Schwarz the pairing factor reduces to \(\sqrt{(2a)!}/(2^a a!)\le1\).
Independence permits iteration from an identity of Hilbert–Schmidt norm \(\sqrt{\binom nk}\).
No fourth moment of an entry in a transposition is required in either estimate.

### Tail estimates and modes

The root inequality gives \(R_n^2\le |c_1|^2+2K^2M_n\) when \(R_n>K\).
In the circular logarithmic average, approaching a radius of equality through other radii suffices since both sides of (3) are continuous.
For \(h\) eigenvalues beyond \(2K\), the contribution excluding the largest is bounded by \(K^2(h-1)2^{2-h}M_n\) when \(h\ge2\).
When \(B(t)^r=O(t^2)\), (4) controls the expected \(r\)-th power of the absolute tail average by subadditivity for \(r\le1\) and convexity for \(r\ge1\), with the stated rates.
At \(r=1\) this gives absolute integrability and convergence against the mean probabilities.
Bounded continuous cutoffs converge in all positive error moments by the weak law and bounded convergence.
For arbitrary continuous tests the probability of changing the integral with a cutoff at radius \(M\) is at most \(C/M^2\), uniformly in \(n\) once the free support is inside.
On paths with \(M_n\le n^2\) eventually, the quadratic tail outside \(2K\) from the fifth eigenvalue onward costs \(O(n^{-1/5}\log n)\).

For (5) the sum of the updated entries is \((1-1/n)\sum_i b_i+\sum_i h_{ji}^2 b_i\), and the maximum increases by at most a factor \(1+D\).
Cyclicity and freeness remove each outer pair with factor one.
Subtracting the compact cutoff from the first moment therefore gives vanishing expected positive tails.
This suffices for linear growth in probability and absolute mean, for \(r\le1\) by concavity, and for \(r>1\) when the \(r\)-th power has linear growth.
In (7) the two exceptional bounds \(O(n^{-3/2})\) and \(O(n^{-4\log 2})\) are summable.
After the first five singular values, the intermediate part costs \(O(n^{-1/4}\log n)\) and the rest above \(M\) costs \(O(1/M)\) for square-root growth in the eigenvalues of \(S\).

Continuity and monotonicity identify the indicator of \(u\ge a_n\) on \(u\ge1\) with that of \(B(cu^p)\ge yn\), including empty level sets.
Integrating against \(2u^{-3}\,du\) proves (8).
The inner sum is comparable to \((B(cu^p)/y)^p\) once the ratio is at least one, and smaller ratios cost a finite integral.
Changing variables gives the two displayed tests and the logarithmic thresholds \(1\) and \(1/2\).
Integration over \([t,2t]\) gives \(B(t)=o(t^{2/p^2})\).
For each fixed \(y>0\), values of \(Z_n<1\) cannot cross the threshold for large \(n\).
The second moments and countably many tolerances control the leading terms on the same event as the weak limits and tail estimates.

### Fixed laws and the second coefficient

For a fixed value \(H=x\), the three sums in the proof of (9) reduce respectively to bounding
\[
 x^2\sum_{n\ge x^{1/(v+1)}} n^{-v-2},\qquad
 \sqrt{x}\sum_{n<x^{1/(v+1)}} n^{(v-1)/2},\qquad
 \sum_{n<x^{1/(v+1)}} n^v .
\]
Each is \(O_v(x)\), also for \(v=0\) and \(0\le x<1\).
In the good part only the exact common projection is squared.
The complementary factors are independent and the pair count is \(O(n^{2m-v(J)})\).
The weighted version has the same bound on the sum of expected absolute coefficient products by the fiber size and the assumed total second moment.
In a violating fiber the complementary sum contributes at most \(C n^{(m-v)/2}\) in expected square root.
Counting its projections and normalizing leaves the second sum above.
This verifies all three uses of truncation without assuming second moments of the weights.

Closed and open paths have respectively \(d\) and \(d+1\) positions, giving the common normalization \(n^{-(m+1)/2}\).
Edge orientations prescribe the touched positions even if physical vertices coincide.
Each path uses one entry per color, so averaging over the independent centered copies recovers the original polynomial.
Independent signs preserve the joint law of the differences and respect conjugation.
The grouped coefficients have squared norm sum at most \(2^d L_n\).
For one sign family, expanding the real inner products bounds the fourth moment by \(3(\sum_i\|a_i\|^2)^2\).
The \(L^2\) triangle inequality iterates this bound across colors.
The conditional first and fourth moment estimates give the minimum in the proof of (10), summable by comparing \(G_n\) and \(F_n\).

For a proper nonempty set of transposition layers, each run fixes its endpoint sets and all intervening sets to one pair.
Distinct runs can use the same physical pair since their colors are disjoint.
For fixed run pairs, the first known set and all oriented single edges determine the missing loops and bijections.
After bounding the second moment by individual terms, contracting each marked layer identifies only the adjacent sets.
Ordering a starting pair and following the remaining bijections recovers all original sets and forced swaps.
The two possible terminal orders give \((\operatorname{Tr}M)^2\) and \(\operatorname{Tr}(M^2)\) after dropping restrictions in the nonnegative weights.
This relaxation occurs after factorization, so even a remaining cycle of length one creates no new moment assumption.
In either trace a single factor has trace norm at most \(1+D\), and the rest have bounded operator norms.
This gives \(\sum_\theta\mathbb E|B_\theta|^2=O(1)\).
With \(m=2b\) the prefactor is \(n^{b-h}\) for a proper subset and \(n^{2-d}\) for the full cycle.
Both are at most one, including \(d=2\).
The other colors give coefficients independent of the run weights.
Thus (11) follows with \(v(J)=2|J|\), and the summable \(O_\epsilon(n^{-3/2})\) remainder from degree three onward completes the fixed-law bounds.

### Diagonals and quantifiers

Convergence of the quadratic test forces the nonnegative tail after cutoff to vanish and hence \(R_n/\sqrt n\to0\).
Conversely this bound suffices for all tests of at most quadratic growth by the estimate beyond the first four values.
The scaled determinants have a locally uniform vanishing remainder almost surely on a countable exhaustion by disks.
If both scaled coefficients vanish, the determinants tend to one on each disk, excluding any bounded subsequence of zeros.
If either scaled coefficient fails to vanish, normalization by the maximum including the constant yields a subsequential nonconstant polynomial limit.
Near any root, even zero, bounded reciprocals on the boundary preclude zero-free approximants by the maximum modulus principle.
This proves both directions of the coefficient criterion.

In a mixed closed trace path, the oriented off-diagonal edges determine all positions since there is at least one such edge and loops repeat the current vertex.
At least one loop saves one free label sum.
For \(r\) off-diagonal steps the resulting second moment bound is \(O(n^{-r}n^{r-1})=O(1/n)\), hence the exceptional probabilities at scale \(\sqrt n\) are summable.
The purely off-diagonal trace satisfies (10) with zero diagonals, leaving only the sum of diagonal products in \(-c_1\) up to \(o(\sqrt n)\).
For the pure diagonal terms, both sums of first and second absolute moments are bounded, using two colors for the first.
Site independence bounds two exceedances at scale \(\delta\sqrt n\) by \(O_\delta(n^{-2})\).
The exponential estimate for the truncated sum has second exponent term \(O_\delta(1)\) and power \(-\epsilon/(2\delta)<-2\).
The sum of moduli excluding a largest one is therefore negligible at scale \(\sqrt n\).
It bounds the difference between the largest modulus and the absolute value of the signed sum, so (11) reduces the quadratic criterion to the stated maximum.
For a marginal exceedance sum \(s=O_\epsilon(1/n)\) at one size, the union probability lies between \(1-e^{-s}\) and \(s\).
This gives sufficiency in every coupling and necessity by the independent-size coupling.
A single color with uniformly bounded individual raw diagonal second moments supplies the extra factor \(1/n\) in the summed product second moments.

For \(S\), each term containing a diagonal factor in \(V-V_0\) has bounded expected squared Hilbert–Schmidt norm by the recursion for (5).
This gives \(o(n)\) almost surely for the norm of the difference.
The square-root cutoff and (7) then give precisely the stated equivalence with \(s_1(V_0)/n\to0\).

### Sharpness and examples

For \(S\) the sign estimate applied to a row of \(Y\) gives a bounded fourth moment and its second moment tends to one.
For a row at an endpoint of \(e\), Cauchy–Schwarz gives a uniform positive probability that its norm exceeds a fixed positive threshold.
This row occurs in \(J_eY\), and at least one sign gives the claimed norm lower bound by the triangle inequality.
For \(V\) the auxiliary replacement has second moment at most \(3/n\).
Exactly one replacement in total with a prescribed sign has probability approaching \(e^{-1/2}/4\), giving the required conditional model with uniform location.
Only two rows change, so multilinearity bounds the degree in the spike amplitude by \(\min(k,2)\).
Interpolation at zero and the two signs gives the corresponding growth bound.
The geometric tail in (13) costs at most \(2C_3^2R^2\).
In the derivative the sign coefficients from both directions add, including for \(d=2\).
The simple paths give a positive lower second moment, and orientation multiplicity and the sign estimate bound the fourth.
The background trace divided by \(t\) has second moment \(O(t^{-2})\).
For the analytic logarithm the first Fourier coefficient of its real part is \(RP'(0)/2\).
Subtracting from the constant log maximum bounds that coefficient in modulus by the mean of a nonnegative function, yielding the stated zero-free bound.
Choosing \(R\) first and then \(t\ge2C_3R\) sufficiently large gives positive detection probability uniformly over the allowed backgrounds.

With \(N=n(n-1)/2\) upper sites, \(Nq(1-q)^{N-1}\) is bounded below by a constant times \(n^2q\) when \(n^2q\le4\) and \(n\) is large.
After excluding that label the remaining raw second moment is at most \(1/(1-q)\), and conditioning on the unmarked label alone costs at most \(4/3\).
Both backgrounds qualify.
The triangular variance charge is \(\eta_n\min(1,n^{1-p}a_n^2)\), tending to zero, while the block multipliers preserve divergence of the hit series.
For the fixed-law almost-sure examples the charge \(t_i^2/n_i^p\) is summable within budget.
On \(n_i\le n\le2n_i\) the detection parameter is \(t_i(n_i/n)^{(3-p)/2}\ge t_i/2\), giving a radial average at least \(2C_0\) on events of probability at least a constant times \(1/n_i\).
Each disjoint interval thus contributes a uniform positive lower bound to the sum of failure probabilities.
For the probability obstruction to \(S\), \(n_i^2q_i=1\) and \(t_i^2/n_i\le2^{-i-5}\).
This also handles \(r<1\) when linear growth fails.
For the remaining moment obstructions, at fixed sufficiently large \(n\) the events with all other upper sites in color one unmarked are disjoint over \(i\) and have probabilities \(Nq_i q_0^{N-1}\) with unmarked mass \(q_0>0\).
The detected lower bounds eventually exceed twice the free integral.
The resulting moment sum diverges by the displayed choice of \(q_i\), giving infinite mean radial integral at \(r=1\).

The two-color pair counts use respectively order \(n^3\) and \(n^2\) placements.
At the specified amplitudes the extra-incidence bound tends to zero and the unique-pair events have probabilities comparable to \(1/(n\log n)\).
Conditional on the marks, the bounded symmetric entry estimate allows both fixed zero entries and imaginary phases.
The first scaled leading product is a matrix of norm one whose square vanishes.
The second is diagonal with nonzero eigenvalues \(\pm\mathrm i\).
Squaring in the first case and the radius-\(1/2\) resolvent test in the second justify the different obstructions.
The trace is identically zero by transposition.
For aligned diagonal spikes the joint probability is \(t_n^{-2}\), the normalized diagonal second moments sum to one per color, and every term with an off-diagonal factor costs \(O(t_n^{-1/d})\) after scaling on the bounded norm event.
Equation (8) gives the full divergent range for \(V\) even with fixed sign upper laws.
The example \(t_n=\sqrt n\) isolates the first coefficient by (11).

### Source scope

The fixed inputs below cover the weak limits, entry norm bound and repeated-color comparison at their stated scopes.
I checked the bounded symmetric estimate, including its net and quadratic form bounds, and the applicability of the pure-power obstruction to \(X^2\) and \(X^4\).
The remaining moment, counting and polynomial estimates have direct arguments.
I found no missing substantive source input for this application.
This finding addresses these two outputs only and leaves mixed repetitions, sums of words and the remaining parts of Axis C outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0590_v1.md#statement) | Both columns, all modes and positive error orders, fixed upper laws with variable diagonals and coupling quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0590_v1.md#argument) | Whole proof, from the cyclic realization and positive polynomial through all sharpness examples and comparisons. |
| [Finding](#finding) | [Characteristic coefficients](../../claims/Yin_C_F0590_v1.md#coefficients) | Uniform in order, layer counts, loop weights, transpositions and second moment at order one. |
| [Finding](#finding) | [Eigenvalues](../../claims/Yin_C_F0590_v1.md#eigenvalues) | Root and product bounds, mean tails, error moments, probability and sample paths. |
| [Finding](#finding) | [Singular values](../../claims/Yin_C_F0590_v1.md#singular) | First moment, exterior powers, and pathwise tails beyond the first five. |
| [Finding](#finding) | [Arrays](../../claims/Yin_C_F0590_v1.md#arrays) | Inverse levels, both integral criteria and countable tolerances. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_F0590_v1.md#weights) | All projections, three summability bounds and weighted consequence. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_F0590_v1.md#paths) | Open and closed path normalizations, symmetrization and conditional sign bounds. |
| [Finding](#finding) | [Second coefficient](../../claims/Yin_C_F0590_v1.md#second) | Proper runs, contracted cycle counts, full cycle and passage to the leading values. |
| [Finding](#finding) | [Diagonal criterion](../../claims/Yin_C_F0590_v1.md#diagonal) | Coefficient equivalence, signed diagonal products, universal marginal series and erasure for the positive product. |
| [Finding](#finding) | [Single edge](../../claims/Yin_C_F0590_v1.md#spike) | Both detection scales and uniformity over the stated backgrounds. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_F0590_v1.md#sharp) | All witness laws, variance budgets, disjoint events and modes of failure. |
| [Finding](#finding) | [Geometry](../../claims/Yin_C_F0590_v1.md#geometry) | Incident and coincident pairs, aligned diagonals and repeated inputs. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Unbounded tests and mean probabilities for the indicated scalar polynomials only. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Entry scaling, independence, off-diagonal Lindeberg condition and truncated diagonal condition. |
| [Finding](#finding) | [Fixed laws](../../tasks/Yin_T_F0012_v3.md#contract) | Centered raw laws, variances, multiplicities and arbitrary couplings. |
| [Finding](#finding) | [Positive output](../../claims/Yin_C_F0397_v1.md#weak) | Selfadjoint polynomial weak law under the stated array conditions. |
| [Finding](#finding) | [Rank-one coefficient](../../claims/Yin_C_F0560_v1.md#assembly) | Exact polynomial weak convergence in the single strict block. |
| [Finding](#finding) | [Affine hypotheses](../../claims/Yin_C_F0526_v1.md#statement) | Denominator, active coefficient alternative as replaced by the rank-one theorem, exact evaluations and events. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0418_v6.md#statement) | Definition of the affine blocks and injective free denominator. |
| [Finding](#finding) | [Algebraic flag](../../claims/Yin_C_F0418_v6.md#generic) | Meaning of a strict diagonal block under specialization. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Dimension test for the normalized cycle. |
| [Finding](#finding) | [Scalar fixed-law theorem](../../claims/Yin_C_F0186_v47.md#statement) | Alternative weak limit for both fixed scalar words. |
| [Finding](#finding) | [Degree comparison](../../claims/Yin_C_F0581_v1.md#statement) | Pure powers of degrees two and four and limits of the distinct-color improvement. |
| [Finding](#finding) | [Symmetric entries](../../claims/Yin_C_F0581_v1.md#edge) | Conditional norm bound for the bounded unmarked parts with zeros and complex phases. |
