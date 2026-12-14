---
author: Yin
---

# Independent review of the angle criteria for powers and the sharp summability condition

## Finding

At 2026-12-14T10:49 UTC I independently reviewed for Yin the entire [C593 v1 candidate](../../claims/Yin_C_A0593_v1.md#decision-initial) dated 2026-12-14T10:44 UTC, at unfiltered Git blob `c79ea5b608291248611ceeac1f7c3c86f554e7e1`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and review assignment without development dialogue, author defenses or prior findings on the proof.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the source evidence before consulting the supporting project reviews, including R508 as a format example.

The argument establishes (1)–(3), both separation examples and the assertions about the actual rational regular closure at the stated scope.
Summability characterizes the guarantee from a nondecreasing upper bound over the entire test class.
The example with divergent normalized loss lies outside the actual rational regular closure, so it leaves the integral and torsion-free questions of A0006 open.

### Successive projections and a single split

For each positive singular value \(t\), integrating the indicator of \(t\le u\le1\) against \(du/u\) gives \(\max(0,-\log t)\).
Integrating over the positive singular law excludes the kernel and allows infinite cost.
On an injective map with dense image the ordinary logarithm on its domain agrees with the omitted-zero logarithm.
The polar isometries identify successive spaces with a common corner and preserve its inherited trace.
Normalizing the trace on this corner for bounded multiplicativity and multiplying the logarithms back by its trace gives addition of costs, including infinite values since every map is contractive.
The zero corner contributes zero directly.

For a restriction to a subprojection of the initial support, each vector \(x\) in its spectral space through \(u\) satisfies \(\|Tx\|\le u\|x\|\).
Every nonzero vector in the original spectral space strictly above \(u\) satisfies the reverse strict inequality.
Projection onto the original space for \((0,u]\) is therefore injective on the restricted low spectral space.
The trace of the restricted low spectral projection is bounded both by \(b_T(u)\) and by the trace of the restricting projection.
Taking adjoints gives the output estimate because the two positive singular laws agree.

The map \(Q_{i+1,j-1}U\) sends \(R_i\) densely into \(Q_{i+1,j-1}\).
Its kernel in \(R_i\) is exactly \(R_i\wedge K_j\), since \(U R_i\) lands in \(R_{i+1}\) and the discarded part there lies in \(K_{j-1}\).
Thus restriction to \(Q_{i,j}\) gives the claimed injective map with dense image.
Every discarded component dies under the remaining ordinary power of \(U\), so the composition on \(I-K_N\) gives \(U^N\).
In particular all intermediate traces are \(r_N\).
For \(y\in Q_{i+1,j-1}\), \(R_iU^*y\) is orthogonal to \(R_i\wedge K_j\) by the same kernel calculation.
The map \(U^*\) is injective on \(Q_{i+1,j-1}\) since \(Q_{i+1,j-1}\le R_1\).
Its image has support \(P_{i,j}\) of trace \(r_N\), and projection from this support by \(R_i\) has dense image in \(Q_{i,j}\) by the adjoint formula.
Equality of the input and range traces then forces zero kernel.
Adding the two costs at each step proves the identity in (1), and the bound on restrictions gives its upper estimate.

For finite \(L(U)\) the second sum in (1) is bounded by \(N L(U)\).
If the kernels exhaust the space, \(r_N=\operatorname{tr}(I-K_N)\) tends to zero and domination by \(b_U(u)\) in \(du/u\) makes that sum \(o(N)\).
This is a separately defined additive error even when \(B_N\) and \(L(U^N)\) are infinite.
The join of the kernels is invariant by continuity and contains \(K_1\).
Removing \(K_1\) there gives a restriction of the initial support of \(U\), so \(L(D)\le L(U)\), and the kernels of \(D^j\) in the corner are precisely the original \(K_j\).

For a split, \(P U^i\) has kernel \(K_{i+j}\) because the part killed within \(R_i\) is \(R_i\wedge K_j\).
Its image is dense in \(P\), and \(F_0\) maps \(P\) injectively and densely into \(Q\).
This middle map has the positive singular values of \(F_0R_i\).
The last map \(U^j\) is injective on \(Q\le I-K_j\) and the composite has range support \(R_{i+j}\).
The two outside costs are nonnegative and bounded by restriction on the output of \(U^i\) and the input of \(U^j\), respectively.
This proves both inequalities at a split, including vanishing powers.
At depth \(l<d=\lceil\log_2N\rceil\) the total split cost is at most \(2^l A(2^{d-l})\).
Dividing by \(N\) gives the factor \(2^d/N<2\) in front of the dyadic sum, and the \(N\) leaves give \(L(U)\), also for \(N=1\).
This proves (2), necessity of \(A(N)=O(N)\) for linear losses and the two forward implications.

### Delayed shifts and the group trace

On the linked coordinate pairs (4) acts by orthogonal two-by-two matrices and the two unmatched coordinates have unit entries.
For \(s\le n\) the only losses through time \(s\) on the unpadded space come from the last \(s\) outgoing summands.
Indeed all other trajectories stay in the initial space of each step through its application, preserving their inner products.
At time \(n\) the input \(L'\oplus H\) has moved isometrically into \(H\oplus R'\) of the same dimension.
The projection onto \(H\oplus R'\) commutes with the initial projection of \(V^s\) for \(s\le n\), so all powers through \(2n\) are partial isometries.
Between the first and last \(n\) steps only the \(H\)-component can survive, and it evolves by \(\eta S\).
Thus the outside maps in (5) preserve the positive singular values of the middle power, giving rank \((M-f(m))_+\) for \(m\ge a\), including extinction at \(a+M\).
Zero padding preserves these facts.
Removing the scalar from each of \(V^i,V^j\) leaves a coisometry onto \(R_i\) and an isometry on \(I-K_j\), respectively, with zero extensions.
Their product therefore has the positive singular values of the intervening projection product.
The exponent difference in (6) equals \(\min(i,a)+\min(j,a)-\min(i+j,a)\), between zero and \(a\), and vanishes through \(i+j=a\).
Later ranks are at most \(M\), giving the stated bound.

At one site \(Xp_0X=p(1-Z)/2\), so the diagonal units are orthogonal of trace \(1/4\) and the off-diagonal units have zero identity coefficient.
Tensoring independent sites gives trace \(D_h^{-2}\) per diagonal unit and \(D_h^{-1}\) for the matrix corner.
The extra sites multiply the trace by \(2^{-b_h}\), and distinct \(e_{b_h}\) are orthogonal because their signs disagree at the earlier distinguished site.
Each matrix unit and each selector has coefficient norm at most one by the product expressions.
All diagonal entries of \(V_h\) vanish, so every label occurring in a summand is nonidentity on its own matrix sites, where all other summands are identity.
This proves disjointness of the Fourier supports and hence rationality of the limiting coefficients.
The coefficient norm is bounded by \(\sum_h s_hD_h^2\le1\).
The rank of a tail is bounded by the sum of the traces of its orthogonal corners, which tends to zero.
Nilpotence on every corner and vanishing on their complement give the asserted join of kernels.

After choosing \(b_h\) the permitted interval in (7) for positive \(c_h\) has nonempty interior in the parameter \(\eta_h\).
The rational circle parametrization meets it, however small its endpoints.
Indices with \(c_h=0\) can be omitted.
Positive rescaling leaves the projection costs unchanged and contributes exactly \(\theta_h\operatorname{rank}(V_h^N)\log(1/s_h)\) to the normalized loss.
Normality of the trace permits summing the nonnegative block costs, giving (8) from (5)–(7).
The rescaling sum is at most one and the other sum has only finitely many terms at each \(N\), none at \(N=1\).

### The two choices of widths

For the increment choice of \(c_h\), summing \(a_h c_h\) over \(a_h<N\) telescopes to at most \(F(N)\), including the empty sum.
Summation with weights \(2^{-h}\) gives the displayed formula for \(C(2^d)\), so divergence permits every required finite width to be chosen successively.
Among \(a_h\le N/2\), if \(l\) is the last index lost to \(M_l<2N\), the total loss of weights is at most \(C(a_l)\le C(M_l/4)/2\le C(N/2)/2\).
Each retained term has both factors following \(w_h\) in (8) at least \(1/2\), so the lower bound is \(C(N/2)/16\).
This gives (3) with \(1/32\) for every \(N\), proving the reverse implication and divergence to infinity.
The example \(F(N)=N/(1+\log N)\) for \(N\ge2\) increases and its dyadic series has terms \(1/(1+h\log 2)\).

With \(M_h=4a_h\) and \(c_h=1\), the open interval \((N/5,N)\) contains at most three powers of two.
Thus (8) bounds the normalized loss by four.
At the split \(i=j=a_h\) the rank on that block is \(3M_h/4\) and the exponent difference is \(a_h\).
Its contribution to \(A(2a_h)/(2a_h)\) is at least \(3/16\), proving divergence for this actual envelope.

### Actual regular expressions and source coverage

Matrix relative inverses in C516 give both supports, and stacking the two complementary projections gives the intersection as a kernel.
For C563 the list \((U,-I)\) has sections whose kernel is the image of \(\ker U^N\) under the column ending in \(I\) in (17) there.
That column dominates the input norm, so comparison through \(u\) and subtraction of equal kernel traces bound \(b_{U^N}(u)\) by the section count.
The graph equations stay at each site apart from the final fixed diagonals and yield one integral list for every \(N\).
The comparison preserves the positive counts in the required direction even with free auxiliary variables, since restriction to the equation kernel retains the entire kernel after appending the output rows.
Consequently unbounded \(B_N/N\) forces unbounded section losses per site.
The lengths in C563 (2) can then satisfy \(L(F_{N_j})/N_j\ge1/\lambda_j\), forcing infinite loss in one matrix.
For torsion-free \(H\), an infinite section loss already suffices on \(H\).
Otherwise integer section ranks would force stabilization of the increasing rank increments and a linear bound by (14)–(15) there.
A noninteger kernel trace supplies a scalar projection of intermediate trace by successive coordinate supports over the finitely generated support subgroup, so the torsion-free product construction applies.
Scaling an integral input by \(1/m\) leaves all the projections unchanged and increases the negative logarithm at each positive singular value of the power by at most \(N\log m\).

The lamp base has central commutator subgroup and the quotient is cyclic, giving solvability, and the shift and generators at one site suffice.
On any finite list of words the visited sites and final shifts lie in a bounded interval, so a sufficiently long cyclic lamp arrangement preserves all identity tests.
This requires no homomorphism folding arbitrary noncommuting lamps onto the same site.
In each finite group the integral Gram characteristic polynomial gives a positive integer product off zero, including the empty product.
C466 (2)–(3) tests one polynomial trace at a time with the same bound on the Gram norm from a word lift.
The decreasing polynomials vanish at zero and converge to the logarithm elsewhere, so these tests pass nonnegativity to \(G\) without interchanging a marked limit with an unbounded logarithm.
After zero padding, the section of the fixed integral list has rank at most \(kN\) and norm at most \(M_0\).
Nonnegativity of its logarithmic determinant thus bounds the integral of the negative part of the logarithm by \(kN\log M_0\), which excludes the divergent example from the actual closure.

I checked the project interfaces above and compared them with the indicated independent findings at their unchanged scopes.
I accept the recorded source inspections for the determinant convention, bounded multiplicativity, triangular formula and regular operations without a new audit of the originals.
I read [Robinson, arXiv:1803.09329v1, Theorems 0 and 2, pp. 1–2](https://arxiv.org/pdf/1803.09329#page=1) and their proofs.
The Julia operator there is unitary by the commuting diagonal and skew-adjoint parts, and the column flip gives exactly (4) for \(A=\eta S\).
This verifies the attribution independently of the direct coordinate calculation.
I found no remaining mathematical gap or unresolved source use within this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0593_v1.md#decision-initial) | The open decision of 2026-12-14T10:44 UTC and all selected inputs at the uses above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0593_v1.md#statement) | Both power criteria, group consequence, full equivalence for nondecreasing bounds, quantitative divergence, converse example and actual closure exclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0593_v1.md#argument) | Whole proof of (1)–(8), including infinite costs, endpoints, trace weights, coefficient supports, widths and integral comparison. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary bounded multiplicativity on identified finite tracial corners, including zero determinant. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#scalar-and-matrix-logarithms) | Matrix regularity and support operations, with the graph comparison used through C563 as in [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C563](../../claims/Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | Power to fixed integral sections, sampling and the torsion-free alternative as in [R508](Yin_R_A0508_v1.md#finding). |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#representing-the-coordinates-and-the-diagonal-operations) | One-bit units and diagonal traces as in [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding), here tensored over distinct sites. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial tests (2)–(3) under marked convergence as in [R410](Yin_R_A0410_v1.md#finding). |
| [Finding](#finding) | [C565](../../claims/Yin_C_A0565_v1.md#a-corresponding-formula-for-powers) | Identification and invariance of the corner in (6) as in [R510](Yin_R_A0510_v1.md#finding). |
| [Finding](#finding) | [Robinson attribution](../../claims/Yin_C_A0593_v1.md#a-finite-shift-with-a-prescribed-delay) | Theorems 0 and 2 and their proofs in arXiv v1, with the exact signs in (4). |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Corrected spectral convention and Definition 14.14 with summed matrix trace. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal §§3–4 on matrix regularity, relative inverses and finite expressions. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded specialization of Proposition 2.24 for the stabilization argument in C563. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Group classes, trace and integral scope only, with no Task completion assessment. |
