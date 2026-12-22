---
author: Yin
---
# Small singular values of a stacked pair free over a finite-dimensional algebra

## Finding

At 2026-12-22T14:27 UTC I independently reviewed the mathematics in the [initial decision](../../claims/Yin_C_A1274_v1.md#decision-initial) of 2026-12-22T14:23 UTC for Yin.
I worked in a separate agent context and took no part in proof development.
I read the statement and full argument first, then checked the cited mathematical inputs and the scope of the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I received no development discussion, author defense or prior finding on this claim.

**Mathematical conclusion.**
The argument establishes the asserted nullity, (2) with the specified convergent real remainder and (3), including eventual uniformity under (1).
The estimates concern a fixed limiting pair and sequence, with no bound uniform in arbitrary group-ring templates or conclusion on completion of A0006.

### Free sums and uniform estimates

Matrix amplification preserves freeness by centering entries, and compression by a fixed base projection preserves it because the ambient expectation of a compressed element already belongs to that corner.
Bounded spectral approximations and trace continuity allow the indicated support projections in the generated von Neumann algebras.
On a nonzero corner normalizing by its mass \(m\) leaves the expectation unchanged.

For [C515, (2)](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum), the projection dimension formula bounds every defect above by the common nullity.
If \(Q\) supports the expected common kernel projection, adjoining \(I-Q\) to both kernels cut down to \(Q\) gives a meet with invertible expectation by finite dimensionality.
In the [join calculation](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) this is exactly the hypothesis for [BBL21, Theorems 3.2 and 3.5(vii)](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface).
Both shifted kernel equations force zero shifts by bimodularity and invertibility, so the trace identity gives full join and equality at \(Q\).
For a Gram matrix the kernel is that of its row, giving [C515, (10)](../../claims/Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) without any graph assumption.

[BBL21, (3.7)](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) applies to the bounded selfadjoint pair at \((-s+i\varepsilon)I\) without a kernel assumption.
At fixed \(s>0\) the expected resolvent stays invertible in the norm limit, giving the base shifts used in C515.
The inverse order bounds and the sum of the shifts give (4) of the claim.
In particular the traced logarithmic derivative in C515 agrees on both sides, the difference vanishes at infinity, and the total cost of increasing the shifts to \(C_s\) is at most \(m-s\mathrm t(C_s^{-1})\).
The Schur complement on the support of each projection dominates its corner identity, giving the required upper bound on \(F(C_s)\).

I checked the [ray calculation](../../claims/Yin_C_A0515_v1.md#the-lower-bound-when-all-defects-are-nonpositive) independently of the graph application.
The second derivative is nonnegative by the complementary range projection in the trace.
For each spectral cut the component ratio on the truncated complementary space is bounded by \(\varepsilon^{-1}e^{-u(\lambda_j-\lambda_{j-1})/2}\).
Taking the large-time limit before removing the truncation gives the stated derivative limit.
All cuts are nonzero and in the balanced normalization all are proper.
At each fixed time the uniform spectral interval for the logarithms permits polynomial approximation with compact base coefficients.
A finite cover thus preserves a positive minimum of finitely many local secant lower bounds at late indices, and convexity propagates it to every larger time.

The scalar cost of dividing by three is bounded since \(|d(I)|\le m\).
In the balanced case the cost of norm normalization vanishes by exact trace equality, and in a scalar base the condition number is already one.
The trace estimate uses \((P_a+H_a)^{-1}\ge (1+v)^{-1}I\) inside the compression to \(P_a\).
It yields \(s(1+v)\le v^2\), sufficient with the condition number bound.
The spectral mass on \([0,t^2]\) is at most \(2t^2\mathrm t((T+t^2I)^{-1})\), proving injectivity and both power estimates.
For general positive summands compactness and upper semicontinuity give a strict margin at the limit.
The two cutoff errors in intersection dimension are bounded by the added traces, and a common non-atom gives mixed moment convergence by trace norm approximation.
Inverse order with scale \(s/\epsilon\) therefore gives the asserted strict estimate.

### The flag and the triangular decomposition

The increments are nonzero orthogonal projections in the fixed base, giving the length bound.
Orthogonally removing the old closed image makes the rank increment exactly the rank of the projected new columns, also for every subprojection \(X\) in (5).
By (1) the two Gram measures of each old row have stable zero masses.
Continuous cutoffs at zero therefore approximate their supports in trace norm uniformly at late indices.
This applies first to \(Q_{aj}\), then to \(S_{aj}\) using the stabilized rank differences.
Mixed moments follow by telescoping bounded products, even though the support corners vary.

For the first increment with \(\nu>0\), the complement defect is strictly negative since \(V_1-X\) has smaller trace for \(X\ne0\).
The difference of the two projections intertwines the reflected sums, and its absolute value has support exactly the open spectral part.
Thus there is no atom at two, and the open part has first moment equal to its mass by reflection.
The trace \(\mathrm t(V_1)-\nu\) fixes the zero atom at \(\nu\), including the case of zero target.
On every balanced increment (1) gives equality of the source and total target traces, while minimality rules out equality on proper nonzero subprojections at the limit.
In both cases the rank exhausts the target by faithfulness.
At the appended increment strictness includes its whole unit by the stopping rule, also when \(h=0\) since then \(\nu=0\).
Its stacked Gram thus has the strict estimate without any separate small-value cost.

Earlier columns vanish in later output blocks, so reducing the final target to its closed image loses no column.
Back substitution leaves exactly the first kernel.
After removing it, each polar identification uses an actual partial isometry between the supports.
On these corners the [ordinary determinant](../literature/MS24/Yin_U001.md#determinant-convention) gives the omitted-zero logarithm after restoring the corner mass.
The shear and its inverse are unitarily conjugate and their determinants multiply to one.
Bounded multiplicativity thus gives (2) without dividing by any possibly vanishing determinant.
Zero corners contribute zero, including the empty input case.
The uniform \(Ct(1+|\log t|)\) tail bound and weak convergence off zero give convergence and finiteness of every term of \(R\).

For (3) the constraints are kernels of maps into the indicated small spectral projections, so their combined codimension is bounded by the sum of the target traces.
The components of \(U_jx_j\) already lie in the initial supports of \(D_{aj}\), giving both successive factors of \(t\).
The last block needs only one.
At most \(l\) back substitutions with uniformly bounded off-diagonal blocks cost at most \(C't^{-2l}\).
Choosing \(c<1/C'\) excludes intersection even at the closed upper endpoint.
Both subspaces lie in the kernel complement, so the dimension comparison incurs no nullity cost.

### Source coverage

I used the recorded BBL21 arXiv v2 and FK52 source inspections at their stated scopes, including the [boundary trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) and the finite tracial adaptation of bounded multiplicativity.
I did not re-audit the original analytic foundations.
The source identifications suffice for the uses checked, with no unresolved mathematical input.
The initial link to C515 (10) omitted the leading word of its heading in the fragment, a locator issue only.
The exact section is linked above.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1274_v1.md#statement) | Fixed limiting flag, eventual rank hypothesis (1), nullity, remainder in (2), and uniform distribution estimate (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1274_v1.md#argument) | Whole proof including uniform coercivity, compression and support convergence, singular and balanced increments, terminal block, logarithms and spectral comparison. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Nullity in (2) and (10), positive regularization through (4) and its comparison, convexity and the derivative limit from (8). |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and multiplicativity for bounded products in finite tracial corners including zero determinants. |
