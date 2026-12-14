---
author: Yin
---

# Independent review of the logarithmic integral bound from row supports

## Finding

At 2026-12-14T00:25 UTC I concluded for Yin that the entire [C524 candidate](../../claims/Yin_C_A0524_v1.md#decision-initial) of 2026-12-14T00:21 UTC is proved at its stated scope.
The unfiltered working file had Git blob hash `dd04535097652ae1375c6a7728a1156f60bfdd0d`.
I was a separate reviewing agent with no role in developing the proof.
I received the fixed input and the review assignment without development dialogue, author defenses or previous findings on the candidate.
I formed my findings from the complete candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the cited originals before consulting the earlier reviews of the supporting claims.

The proof gives (1)–(8), the equality examples and both applications.
The positive singular spectrum has trace mass \(\operatorname{rk}B\), so the bound reaches the omitted-zero integral when \(R=\operatorname{rk}B\).
When \(R<\operatorname{rk}B\), the logarithmic loss on the remaining interval is uncontrolled.
Both unrestricted lower-bound questions in A0006 v2 remain open.

### Spectral mass of a row

The distribution tail is right continuous, so \(\mu_t(B)>u\) holds exactly for \(t<\operatorname{Tr}\mathbf1_{(u,\infty)}(|B|)\).
The polar part transfers positive spectral projections between input and output with equal trace.
For a row, additional input zeros therefore leave the integral through \(a\le1\) unchanged.

In the partition argument \(\tau(EY_jY_j^*)=\tau(EY_jY_j^*E)\) lies between zero and \(p_E\|Y_j\|^2\) without commutation.
The squared norm is at most \(m_jS_j\), and summing the numerators over \(E\) gives \(S_j\).
Thus \(a q_E\) lies in \([0,1]\) and its mean is \(a\).
For \(q_E>0\) the weights \(\theta_j x_{Ej}/q_E\) give the weighted mean \(\tau(EZ)/(p_E q_E)\) of the numbers \(S_j/\theta_j\).
Concavity of the logarithm and summation with weights \(p_E q_E\) leave the additional term \(\sum_E p_E q_E\log q_E\ge0\), including bins of zero weight.
Moving the selected mass to the largest endpoints can only increase the sum, with a fractional last bin allowed.
The dyadic upper endpoints decrease to the actual spectral values, including at zero.
Subtracting their logarithms from \(\log\|Z\|\) gives increasing nonnegative functions whose integrals on \((0,a)\) are bounded by the preceding estimate.
This proves finiteness there, excludes rank below \(a\), and gives (6) with the factor \(1/2\) from the square root.

### Triangular restriction and the endpoint

Each \(K_i\) is disjoint from the others and all earlier rows vanish there.
Since \(c a_i<a_i\le\operatorname{rk}Y_i\), the cutoff is positive.
The strict upper projection together with an interval fraction of the level projection has trace \(c a_i\), even at a spectral atom.
The diffuse tensor extension preserves the trace law of \(B\).
Each \(P_i\) commutes with \(|Y_i|\) and lies in its support, giving \(V_i^*Y_iP_i=P_i|Y_i|P_i\) bounded below on \(P_i\).
The off-diagonal part after division by this invertible diagonal is strictly triangular and nilpotent.
Reversing the order gives the invariant corners of HS07 with successive weights telescoping to \(a_i/R\).
Multiplication by \(cR\) restores each diagonal integral with the summed trace, also for a single block.

On the upper spectral space of \(|T|\) at \(u\) the output contractions give \(\|B\xi\|\ge\|T\xi\|>u\|\xi\|\) for nonzero \(\xi\).
The projection to the strict upper space of \(|B|\) is injective there, giving the tail inequality by polar decomposition without a gap above \(u\).
This is the same dimension argument as [C448, (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), checked also in [R390](Yin_R_A0390_v1.md#injective-determinants).
Hence the top \(cR\) integral dominates the sum on the diagonal, and decreasing averages bound that sum below by \(c\) times the right side of the first inequality in (1).
The integral of \(\log\|B\|-\log\mu_t(B)\) increases as \(c\) increases to one and has a finite upper bound.
This gives (1) at \(R\) without assuming a spectral gap there.
The coefficient floor gives \(S_{ij}/\theta_{ij}\ge\delta^2\), and shrinking the interval preserves the bound on the mean.

### Length and concentration

In increasing order of \(s_i\), each nonzero column first occurs at its minimum row count.
With \(K_i=J_i\) and uniform weights, \(a_i=|J_i|/\sum_{j\in J_i}m_{ij}\ge |J_i|/s_i\), giving \(R\ge R_0\).
In particular \(R_0\ge k/h\).
The finite cover of [C512](../../claims/Yin_C_A0512_v1.md#two-finite-matching-facts) and [R455](Yin_R_A0455_v1.md#finding) uses only the pattern of nonzero entries.
The covered rows contribute at most their number to rank, and the remaining rows use only the covered columns.
Thus the maximum matching has size \(l\ge\operatorname{rk}B\).
The matched columns contribute at least the sum of the reciprocal counts of their distinct matched rows, which is at least \(l^2/S(B)\).
The diagonal matching gives the square bound.

For \(r<a\), splitting the integral at \(r\) gives \(a\log(\delta/u)\le r\log(M/u)\).
For \(r\ge a\) both bounds in (3) follow from \(M\ge\delta>u\), including \(M=\delta\).
Substitution of \(r\le\epsilon n<a\) gives the stated proportional estimate.
For (4), shifting by a noninteger leaves every diagonal entry nonzero, adds at most \(n\) terms and gives rank at most \(\epsilon n\).
For (5), the two norm bounds on the same subspace imply \(\operatorname{rk}A\ge(1-\epsilon)n\) and upper tail at \(u\) at most \(\epsilon n\).
Together (2) and (3) then give
\[
 \epsilon n\ge \frac{(1-\epsilon)^2 n^2}{S(A)}
                    \frac{\log(1/u)}{\log(M/u)}.
\]
The strict condition \(v<|\lambda|\) ensures that the lower norm bound is positive.

### Simultaneous tests

The number of terms in each row of \(A^j\) is at most \(h^j\) by successive expansion.
If \(P(A)\) kills a coordinate vector \(\eta\) at the identity, the vectors \(A^j\eta\) for \(0\le j<d\) span a nonzero invariant space annihilated by \(P(A)\).
Its finite coordinate support allows compression of \(A\) to an integer matrix that agrees there with the restriction.
An eigenvalue of this restriction would be an algebraic integer and a root of \(P\), a contradiction also for the stated complex roots.
Hence every column survives and \(R_0(P(A))\ge n/H\).

On the \(j\)-th subspace, \(f(A)-f(\lambda_j)I=D_jf(A)(A-\lambda_j I)\) has restricted norm at most \(v|D_j f|_M\).
The errors in reconstructing the list \((\xi_i)_i\) from \((L_i(A)\xi)_i\) have joint norm at most \(v C_1 b\) by Cauchy–Schwarz in \(j\) followed by summation of squares in \(i\).
Thus summation from the external direct sum has lower bound \((1-v C_1)/C_0>0\).
Its closed image has the sum of the dimensions even though the original subspaces need not be orthogonal.
At zero this image lies in the kernel of \(P(A)\), proving (7).
For the rational test the restricted norm of \(P(A)\) is at most \(w\) on the image.
The integral polynomial gives coefficient floor one for \(P(A)\), and \(0<w<1\le |P|_M\).
The image dimension is at most the spectral mass through \(w\), whose complement satisfies (3) at \(a=n/H\).
This gives (8) and the uniform conclusion with fixed rational representatives, including \(d=1\) where \(C_1=0\).

### Examples and dependencies

The finite group average has trace \(1/h\), so its diagonal copies exhaust the available positive mass.
For a row of \(k\) group elements the sole output value of \(YY^*\) is \(k\), giving \((\log k)/2\) on both sides of (6) for uniform weights.
The identity attains the coefficient bound at \(\delta=1\).
The shear has determinant one and norm \(M>1\), so the strict upper mass at \(1/M\) is exactly one and both inequalities in (3) are equalities.

For [C485](../../claims/Yin_C_A0485_v1.md#integrality-and-spectral-bounds) I checked the subgroup projection ranks and the repetition factor against the [packing count](../../claims/Yin_C_A0477_v1.md#packing-without-a-splitting-field) and [R427](Yin_R_A0427_v1.md#finding).
Each prime costs at most \((2t/m_p)(m_p/p^4)=2t/p^4\) in rank.
For \(m=\lfloor\sqrt N\rfloor\) the sum of the reciprocal fourth powers is bounded by \(\int_m^\infty x^{-4}\,dx=1/(3m^3)\).
This gives \(\epsilon=2/(3m^3)\) in (4), hence at least \(t(3m^3/2-1)\) terms.
Right cosets preserve the dimensions in an overgroup, and restricting the first perturbation to the eigenspace costs at most its rank.
The second perturbation then gives the claimed error on that intersection.

For [C480](../../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) I checked the common kernel calculation against [R422](Yin_R_A0422_v1.md#torsion-free-polynomial-loss).
The dimension surplus over \(k_N(1-2/d)\) is at least \(t-3b+2b/d\ge0\) in that construction.
On the common kernel the scalar is \(-d^4/q_N\), with odd denominator \(q_N>1\) coprime to \(d\).
Taking \(\epsilon=2/d\) gives at least \(k_N(d/2-1)\) terms.
For both families the middle binomial coefficient estimate of [C478](../../claims/Yin_C_A0478_v1.md#one-involution-for-all-primes) and [R420](Yin_R_A0420_v1.md#scalar-determinant-loss) applies to the same primes for sufficiently large even \(N\).
At half the absolute eigenvalue as error, \(\log(1/u)\ge N/2-O(\log N)\) in both cases.
Thus the ratio in (5) stays bounded below when \(\log M=O(N)\), giving the two claimed orders with constants depending on the stated bounds.
For the [C482 circuit model](../../claims/Yin_C_A0482_v1.md#statement) checked in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding), adding a translate of the current value to itself costs one gate.
The \(l\) doublings of the support give distinct exponents from zero through \(2^l-1\).
The expanded term bound therefore supplies no corresponding linear lower bound on gate count.

### Source coverage

I checked Thom's Theorem 9 and its proof on printed pp. 8–9, including the range trace and coefficient norm comparison, and Fack and Kosaki's Definitions 1.3 and 2.1 and Proposition 2.2 on pp. 272–274, including the weak inequality in the infimum.
These supply the stated attribution and convention.
I checked HS07, Proposition 2.24, (2.60)–(2.62) on pp. 22–23 of the author edition against the bounded source unit.
I accept its bounded specialization with the normalized corner traces and did not re-audit the underlying general multiplicativity theorem.
I found no missing substantive source input at these scopes.
I used the previous project reviews only for the unchanged inputs cited above and did not reassess novelty or the unrelated parts of their constructions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0524_v1.md#decision-initial) | Fixed open proposal of 2026-12-14T00:21 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0524_v1.md#statement) | All row choices, coefficient floors, rectangular and square bounds, simultaneous tests, sharpness and applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0524_v1.md#argument) | Whole proof of (1)–(8), both limit arguments, interpolation, examples and perturbations. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded invariant corners in the tracial extension, reversed order and summed trace. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Polar comparison at every nonnegative threshold including atoms. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#two-finite-matching-facts) | Finite cover and rectangular rank bound for an arbitrary nonzero pattern. |
| [Finding](#finding) | [C485](../../claims/Yin_C_A0485_v1.md#integrality-and-spectral-bounds) | Rank per prime, kernel scalar and preservation in an overgroup. |
| [Finding](#finding) | [C478](../../claims/Yin_C_A0478_v1.md#one-involution-for-all-primes) | Prime product for sufficiently large even integers. |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Eigenvalue, common dimension, power of two and prime product. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Reuse of values and signed left translates in the circuit definition. |
| [Finding](#finding) | [Tho15](../../literature/pdf/Tho15.pdf#page=9) | Theorem 9 and (3)–(5) on printed pp. 8–9 for scalar group-ring elements. |
| [Finding](#finding) | [FK86](../../literature/pdf/FK86.pdf#page=5) | Distribution tail and singular numbers on printed pp. 272–274. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omission of zero and the remaining positive spectrum. |
