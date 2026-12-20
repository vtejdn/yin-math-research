---
author: Yin
---
# One-threshold normality and the exact area excess

## Finding

On 2026-12-20T12:41 UTC a separate agent for Yin independently checked the full statement and argument of [C945 v1](../../claims/Yin_C_A0945_v1.md#decision-initial) registered at 2026-12-20T12:38 UTC.
The reviewer had no part in proof development and received the fixed claim, its mathematical inputs, the applicable rules and the [Task scope](../../tasks/Yin_T_A0009_v1.md#contract).
The initial findings were formed without proposer discussion, author defenses or prior review conclusions.
The argument supports (1)–(4) as stated, including single-cut rigidity for arbitrary affiliated operators and the positive endpoint in (2).
This is an intermediate result for the given involution.
The [weighted similarity criterion](../../claims/Yin_C_A0938_v1.md#two-charts) serves only for comparison, and this review makes no Task completion assessment.

### The segment measure and its normalization

I checked the needed argument of C944 directly.
The spectral projections for right multiplication by \(H_z\) and left multiplication by \(K_z\) commute on the trace Hilbert space.
Their vector measure at \(D'(z)=I\) has the claimed rectangle traces and equal probability marginals by polar decomposition, including equality of the kernel traces.
For bounded translates the mixed derivative of \(\tau(H_z^a)\) yields the kernel \(a\sum_{j=0}^{a-1}x^jy^{a-1-j}\) for \(a\ge1\).
This is the segment average of \(a^2u^{a-1}\), including the diagonal.
Integrating the uniform polynomial approximation to \(h=(ug')'\) twice as in C944 controls the error in \(g\) on \([0,b]\) by \(b\) times the error in \(h\) at fixed initial value.
For \(g(x)=\int h(u)\log\max(x,u)\,du\), the half logarithm and the Riesz normalization give \(\Delta\tau(g(H_z))/(4\pi)\), hence the area factor \(1/\pi\).
The local logarithmic bound permits product tests meeting \(u=0\).
Positive approximate identities at each \(u>0\) give positive Laplacians there, and testing against a smooth majorant of a compact set gives integrability of their masses down to zero.

For the [dimension comparison](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices), projection from the test subspace to the discarded summand has kernel equal to the intersection with the retained summand.
Polar decomposition bounds the codimension of that intersection by the discarded trace.
This gives the quantile formula by spectral truncation, and comparison at indices shifted by \(\pm\delta\) when the perturbation has norm at most \(\delta\) after discarding trace at most \(\delta\).
The anchored logarithm is bounded in absolute value by \(\log(1+|z|/\sqrt u)\), locally integrable up to zero.
Thus truncation passes through the distributional identity.
In detail, [FK86, §§1.2, 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) applies in finite trace to the products and adjoints.
The resolvent difference identity gives convergence in measure of the two contractions \((I+H_z)^{-1},(I+K_z)^{-1}\) under truncation or translation.
Their mixed moments converge by uniform boundedness, determining weak convergence on the compactification, with neither marginal charging infinity.
This verifies measurability of the coupling and of the singleton masses used below.

At each interior quantile index the rescaled singular value of the translate tends to one at infinity.
Dominated convergence gives unit logarithmic growth of the anchored potential.
The [circle mean identity](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) applies by smoothing on compact disks, with the continuous annular logarithmic kernel in (8).
The logarithmic averages of increasing disk masses therefore tend to one, forcing total mass one.
Under the positive logarithmic moment, the unsubtracted potentials decrease to the log determinant in local \(L^1\) by their common local upper bound and [HS07, Theorem 2.7](../literature/HS07/Yin_U002.md#affiliated-brown-probability).
The theorem uses the same finite state and \(1/(2\pi)\) normalization.
Unit mass upgrades vague convergence to weak convergence.
I accept these two external inputs at their recorded statement and applicability depth without re-auditing the source proofs.
No further substantive source dependency was identified for this use of C944.

### The tests and the central projections

The support inverse gives the kernel summand on affiliated columns, and finite scalar interpolation separates any finite set of distinct eigenspaces.
Their trace dimensions sum to at most one for a state, so exceptional translates are countable.
Away from them both coordinates are positive almost surely, and the polar unitary identifies the law of \(|R_z|\) with that of \(H_z^{-1/2}\).
Splitting the endpoint average into the segment average and the nonnegative chord gap before integrating proves the Borel comparison even at infinite mass.
The two scalar integrals are \(s^2/2\) and \(t(2/t-t/t^2)=1\).
Their normalized supports shrink to zero in the respective limits, which gives both lower bounds against bounded nonnegative continuous tests.

For fixed imaginary part the quadratic pencil has leading coefficient \(I\) in the affiliated algebra.
Its kernel maps into the companion eigenspace by \(h\mapsto(h,rh)\), with a left inverse on the image.
This preserves summed dimension, and the normalized matrix trace gives half this dimension, still positive for a nonzero atom.
Countability on each line and Fubini exclude the fixed level almost everywhere.
A strict crossing gives positive chord gap for either test.
For the two lower projections \(P,Q\), the vanishing crossing masses are \(\|P(I-Q)\|_2^2\) and \(\|(I-P)Q\|_2^2\), so \(P=Q\).
Intertwining then gives commutation with \(T\).
Conjugation by the unitary \(2P-I\) fixes the closed operator and hence its polar data, verifying centrality in \(W^*(T)\).

On \(P_z(I-P_w)\), both \(H_z,K_z\) lie between \((r_0-d)^2I\) and \(r_0^2 I\), so the self-commutator has norm at most \(2r_0d-d^2\) there.
Interchanging the points gives the same estimate on \(P_w(I-P_z)\).
Consequently the cuts agree on \(1_{[\epsilon,\infty)}(|C|)\) for the stated small steps.
This projection commutes with the central cuts, and a finite subdivision with nearby dense points connects every pair.
Widely separated translates force zero meet.
On the complement of the join, lower bounds for the operator and its adjoint give a bounded inverse at each dense center.
The local Neumann series agree by uniqueness and give a norm holomorphic resolvent bounded by \(2/r_0\) throughout the plane.
Scalar Liouville applies after every continuous linear functional, and the resolvent identity would force a square-zero unit in a nonzero corner.
Hence the join is full, so each restricted common cut is both zero and the whole restriction.
This forces \(C=0\).
For a normal input the diagonal coupling gives zero gap.

### The bounded case

For \(r>0\) the positive lower block in \(rI-Q_\theta\) leaves the Schur complement \(r^{-1}(H_z-sI)\).
The inertia comparison uses injectivity of orthogonal projection restricted to a strictly negative summand, with no surjectivity needed.
Polar decomposition compares its dimension with that of the negative spectral space in each direction under the invertible congruence.
Using summed trace, radial integration gives half the positive square, and the opposite angle exchanges positive and negative squares.
Thus \(F(s)=\tfrac12(4\tau(T^*T)/2+2(s-\tau(T^*T)))=s\) for \(s>\|T\|^2\).
Translation handles \(s>a^2\), and the fixed-level atom exclusion with a common bounded disk gives continuity at each positive endpoint.

Height integration now makes \(L\) constant on the asserted range.
For \(x<y\), integrating the gap over the crossing heights gives \((y-x)^2\int_0^1 v(1-v)\,dv/2=(y-x)^2/12\), also valid by symmetry or zero on the diagonal.
The mixed moment is \(\tau(H_zK_z)\), so the squared difference integrates to \(\tau(C^2)\) by cyclicity.
The two annuli bounding the height integral on \([R,2R]\) have areas \(\pi R\pm2\pi(1+\sqrt2)\|T\|\sqrt R\) for large \(R\).
Tonelli and division by \(\pi R\) squeeze the constant to \(\|C\|_2^2/12\), including the zero case.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C945 statement](../../claims/Yin_C_A0945_v1.md#statement) | All quantifiers, extended integrals, rigidity, both limiting comparisons and the two bounded identities. |
| [Finding](#finding) | [C945 argument](../../claims/Yin_C_A0945_v1.md#argument) | Whole proof through the annular average, including the unbounded corner and the summed trace. |
| [Finding](#finding) | [C944 statement](../../claims/Yin_C_A0944_v1.md#statement) | Segment formula for translates, equal marginals, positive-scale probabilities, continuity and Brown limit used here. |
| [Finding](#finding) | [C944 argument](../../claims/Yin_C_A0944_v1.md#argument) | Direct check of those inputs, including bounded differentiation and passage to affiliated translates. |
| [Finding](#finding) | [C938 exceptional points](../../claims/Yin_C_A0938_v1.md#exceptional-points-continuity-and-necessity) | Countability for the operator and the companion matrix. |
| [Finding](#finding) | [C837 affiliated columns](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support inverses, kernel summands and dimension under the graph embedding. |
