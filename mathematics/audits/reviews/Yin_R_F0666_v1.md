---
author: Yin
---

# Independent review of the quadratic obstruction for a six-channel inverse

<a id="finding"></a>
## Independent finding

At 2026-12-26T20:19 UTC an isolated agent working for Yin reviewed the complete [statement](../../claims/Yin_C_F0662_v1.md#statement) and [argument](../../claims/Yin_C_F0662_v1.md#argument) of the fixed first version, including the singular realization.
The reviewer had no role in developing the proof and received the candidate with access to the fixed inputs below, without development discussion, author defenses or prior review findings.

**Verdict.** The argument establishes the stated obstruction for the specified rank-one target.
I found no unresolved proof obligation at this scope.
The common equations are homogeneous complex-linear equations, as specified by their use as rows in (5) and by the derivative test.
The estimates hold for each choice of rules made with the permitted data, simultaneously over the assignments in those families.
Taking a union over all possible rules after observing the hidden rectangle would change this quantifier.
The example leaves open the prescriptions on the nonconstant types and the convergence question in Axis B.

### The two orders of a comparison

The normalization gives \(2a_n^2 n(n+1)/3=1/n\).
Reflection of the independent entries, zero diagonals and the uniform bounds give the stated array conditions.
Flipping independent symmetric signs by independent marks preserves the joint law, with candidate differences of modulus \(2/\sqrt n\).
At the primary site the expected number of marks among the available neighbors grows as \((\log n)/2\), with variance bounded by the mean, and the number of unmarked neighbors also suffices with probability tending to one.
This existence statement has a different error bound from the simultaneous estimates for all admissible \(F\).

The two summands of the change in \(L\) each have rank at most three, and multiplication by the inverses gives the displayed difference with the stated sign.
In column zero of \(Z_t\beta\) the path from channel one to channel five applies \(U,V,W_t,W_t\) successively to \(-Fy\).
Columns three and four enter at channels four and five and never use \(V\).
The two entries in (2) therefore have the signs shown.
For a fixed choice of primary data one may take \(q\) outside \(\mathcal C\cup P\) before exposing \(U,V\).
Leaving one entry of \(U\) free for each \(D_{qj}\), then \(V_{iq}\) for each \(R_{ij}\), bounds the probability that any of these entries vanishes by \(b(1+|\mathcal C|)/(2n+1)^2\).

In the units \(2a_n^2/n\), each entry of \(S_t\) has at most \(2n^2\) summands of modulus at most \(2n^2\) in the Gaussian integers.
The two integer coordinates of each sum of squares in the squared units are thus \(O(n^9)\), yielding at most \(O(n^{18})\) possibilities per axis.
Maximizing conditional mass gives the asserted lower bound without any independence of the observables.
On the leaves the change in column \(j\) is \(d R_{ij}\).
Ordinary squares give a factor \(R_{ij}\) in both terms of the difference, so division gives (3) for every axis.
Reversing the order replaces \(d\) by \(-d\) and gives the same positive factor at the other member.
Thus \(R_i y=1\) forces the unwanted entry to be \(2k'/n\), and an error of at most \(1/2\) leaves modulus at least \(k'/n\).
Primary switches miss the leaf rows, and right multiplication of (3) by a common matrix preserves the identity even if a new entry of the transformed \(R_i\) vanishes.

### Uniform bounds and simultaneous perturbations

The quadratic-form exponential moment follows from \(2\sum_{j<l}x_j^2x_l^2\le1\) for real unit \(x\).
The norm test consequently absorbs the approximation error on the stated nets.
For a signed sum of coefficient norm \(a\), Cauchy–Schwarz bounds the second moment above the threshold by \(\sqrt3 a^2\) times the square root of the tail probability.
This gives \(1/12\) before translation and at least \(1/24\) afterwards by symmetry.
For small \(\|v\|\) the restriction to \(G\) has norm at least \(c_0\|u\|-K^2\|v\|\).
For the other net points the translation and \(W_{H,D}v\) are fixed before exposing \(W_{G,H}\), whose rows remain independent.
The translated row count precedes the use of the norm test to extend the net bound, preserving conditional independence.
The independent row counts on sets of order \(n\) dominate the net costs and the subset entropy for sufficiently small absolute \(\delta\).
Real and imaginary parts give (4) over \(\mathbb C\), with the first input controlled after subtracting the last two.

For fixed \(F\), rows of \(UF\) outside \(P\) use disjoint entries of \(U\).
Every nonzero linear functional sees a free complex entry because the column supports of \(F\) are disjoint.
Conditioning on at most \(b-1\) spanning rows bounds rank failure on a fixed \(J\) by \(n^{O_b(1)}(2n+1)^{-2(|J|-b+1)}\).
This absorbs the choices of \(J,F\).
The lattice spacing \(2a_n/\sqrt n\) is of order \(n^{-2}\), so the minor and cofactor estimates give the claimed inverse bound.
The choice of \(Q\) can be made from these data before exposing any further part of \(V\).

Take \(\tau<\min(\eta,\delta/(4(k+1)))\).
Then \(D_*\) fits in (4) for large \(n\), even with all of \(J\) included.
Real symmetry of \(W_t\) makes the transpose of (4) precisely the map imposing the three row restrictions on \(M\), with a uniformly bounded right inverse.
In the complexification the increment of \(V\) has only columns \(Q\), with values \(MYD_Q^{-1}\), since \(M\) vanishes on \(J\cup P\).
It changes \(R\) by \(MY\) while the tested rows of \(W_tR,W_t^2R\) stay fixed.
The rows of \(R\) on the changed leaves also stay fixed.
On the opposite side the only left factors before \(V\) are \(F^{\mathsf T}\) and \(F^{\mathsf T}W_t\), both annihilating \(M\).
Thus the target entries vary freely and every other tested row for \(i\in I\) stays fixed.
The change is made in independent complexified coordinates solely for the algebraic count.

### Counting and ordered alternatives

There are at most \(4\cdot 6^2-1=143\) scalar response rows besides the target.
The norm of \(R_i\) on the joint kernel is its distance to the complex row span, so scaling a maximizing direction proves (5) on failure.
Freezing the witnessing common rows and multipliers gives an exact relation at an adjusted point.
In integer coordinates the displacement is at most \(O_b(n^{2b}\sqrt n\,n^{-2b-10}/a_n)=O_b(n^{-8})\).
For fixed failed sites and deletion sets, split off the affine target coordinates using the right inverse just checked.
All other response rows are affine in the complementary coordinates.
Solving for the target coordinates introduces only products with the multipliers, so the degree is at most two with \(r|I|\) multiplier variables and just \(s_0b\) common variables.
No coefficient bound on either group is needed.

At the adjusted point for \(a\), each differing coordinate in the quotient of grid polynomials contributes at most \(2C_b n^{-8}\).
The sum of off-diagonal ratios is \(O_b(Nn^{-7})=o(1)\), giving independence by strict diagonal dominance.
The pullbacks have degree at most \(4nN\) in \(N'\) variables with \(N/2\le N'\le N+O_b(1)\).
The logarithm of the resulting probability bound is at most
\[
 -\big((b-r)|I|-s_0b\big)\log n+O_b(n).
\]
The linear saving in the dimension absorbs the site and deletion choices, all \(F,J\), and the prescribed family sizes.
The tests on \(W,U\) precede this conditional estimate.
The final exponential error is summable under arbitrary coupling across sizes.
For the average test, at each fixed realization with a witnessing common system, sampling gives at least \(\eta n/2\) failures with probability at least \(\eta/2\) by boundedness of the fraction.
The existence event for such a system is covered by the same uniform estimate, including the reverse exchange law on the given graph.

After freezing the exterior data, Markov's inequality permits removing conditional mass at most \(n^{-20b-2}\) for the menu failure on a set of exposures of probability tending to one.
The retained event and the center labels are defined on unordered marks.
The zero assignment controls all deletions at each positive center since a witnessing deletion could otherwise be selected separately at each negative center.
The complete graph to the leaf set supplies a positive linear number of neighbors, and independent row tails exclude \(\lceil n/\sqrt{\log n}\rceil\) exceptional rows at superpolynomial cost.
In the ordered grid theorem the exponent \(20b+5\) covers the binary label together with the three dimensions.
A support bound twice the fixed group size suffices for differences.
Subtracting the grid and degree errors leaves mass at least \(n^{-20b}/2\) with a positive fraction of positive centers admitting a distinct alternative to the common base.
Every distinct pair in each such grid obeys (3).
After observing the array one can select such comparisons from the common base on at least \(\eta n\) centers.
On the retained event no single assignment in the previously specified families can do this, since all those centers would fail at the same member.
Listing all supports and signs costs at most \(n^{O_k(n)}\), consistent with the lower bound for covering failures on a fixed positive fraction.

### Singular realization and scope

For the additional letter the off-diagonal Lindeberg tail is bounded by \(\mathbb E[g^2{\bf1}_{|g|>\epsilon\sqrt n}]\to0\) for each \(\epsilon>0\).
The free semicircular law has no atom at zero, giving injectivity of the triangular denominator.
For odd \(n\) the principal even minors of the alternating Gaussian matrix are nonzero almost surely by evaluation on invertible two-site blocks.
This gives nullity one and excludes a zero coordinate of \(k\).
The two displayed kernels follow by substitution, and the fixed last component \(k\) makes the change \(d k_i\) on the leaves a genuine change of kernel line.
Each of the four noise coefficients already violates the first annihilation requirement of (38) at every site.
The six-channel summand contributes \((1+U)WUV W^2(1+V)\) to the denominator correction through its upper triangular inverse.

Inverting the drift on \((p,q,s,t)\) gives \((t,q-e_5t,s,p+zt-q_0)\), verifying all four normalized coefficients.
For \(z\ne0\) the vector \((1,-e_5,0,z)\) generates the \(y,e_5,e_4,t,x\) axes as stated, then \(e_3,e_2,e_1,e_0\) by the displayed sequence of noises.
An invariant subspace confined to \(t=0\) first has \(r_0=y=x+r_1=0\), then \(r_1=x=0\), then \(r_2=r_3=r_4=r_5=0\) by the same coefficient formulas.
This proves generic strict expansion because the normalized drift is identity.
The trace \(z\) survives similarity, and the two active colors of zero pseudovariance give a signed separation lower bound of \(2(1-1/n)\).

A common transverse border exists by avoiding finitely many proper subspaces.
For a source on the first six channels, projection onto \(\ker Q\) forces the border term to vanish, giving exactly \(L^{-1}\) on those channels.
The preliminary square subsystem for \(\xi,a,b'\) has zero forcing and the subsequent equations for \(w,b\) leave this solution unchanged.
The \(W\) coefficient has no coupling across the six-channel boundary in this group, so restricting both indices gives all four responses.
This verifies the restriction alone.
The first six channels form a quotient of the physical pencil since their equations in the unbordered first group read only those channels.
On that quotient an invertible substitution has lower triangular inverse, so every normalized noise generator is strictly lower triangular in the channel indices.
Every word containing six noise factors vanishes there, excluding a nonzero restriction from an ideal in every noise power.
In the full normalized triangular algebra the subspace with first \(Q^*\) group zero is invariant and contains the image of \(\iota\).
Thus the nonzero target cannot come from that lift.
The failure of direct vanishing supplies no estimate from below for a relative derivative on the projected middle inverse.

The cited project statements and constructions supply the interfaces used here.
I found no missing substantive external input in this example.
The comparison references below were checked for their indicated uses only, without reauditing the general convergence theorems or assessing Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0662_v1.md#statement) | Full obstruction, probability, target and limitations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0662_v1.md#argument) | Whole proof, including both orientations, order of choices and singular embedding. |
| [Finding](#finding) | [Event](../../claims/Yin_C_F0662_v1.md#returns) | Lattice range, conditional mass and exact row identity. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_F0662_v1.md#menus) | Family information, linear constraints, deletions and average. |
| [Finding](#finding) | [Small subsets](../../claims/Yin_C_F0662_v1.md#frame) | Uniform lower bound and conditioning. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_F0662_v1.md#rank) | Minor and simultaneous perturbation of target coordinates. |
| [Finding](#finding) | [Count](../../claims/Yin_C_F0662_v1.md#count) | Approximate relations, degree, dimensions and union bounds. |
| [Finding](#finding) | [Ordered changes](../../claims/Yin_C_F0662_v1.md#ordered) | Conditional event, label agreement, pool and support count. |
| [Finding](#finding) | [Singular system](../../claims/Yin_C_F0662_v1.md#singular) | Kernels, strictness, separation and restricted inverse. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_F0662_v1.md#limit) | Exclusion from the required target and limits of the example. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular rational evaluations as context only. |
| [Finding](#finding) | [Eligible marks](../../claims/Yin_C_F0441_v1.md#statement) | Candidate representation and difference bounds for the real letter. |
| [Finding](#finding) | [Ordered grids](../../claims/Yin_C_F0497_v1.md#statement) | Product hypotheses, order of packet choices, labels, score, failure mass and shared pool. |
| [Finding](#finding) | [Border](../../claims/Yin_C_F0621_v1.md#border) | Transversality and forcing on the first group. |
| [Finding](#finding) | [Square system](../../claims/Yin_C_F0624_v1.md#pencil) | Order of auxiliary solves, common dimensions and physical coefficient. |
| [Finding](#finding) | [Derivative test](../../claims/Yin_C_F0624_v1.md#derivative) | Site and leaf equations and linear common conditions. |
| [Finding](#finding) | [Paired responses](../../claims/Yin_C_F0624_v1.md#paired) | Placement of the nonzero target in the column orientation. |
| [Finding](#finding) | [Grouped axes](../../claims/Yin_C_F0624_v1.md#selection) | Common changes of base and primary axes. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_F0626_v1.md#algebra) | First component of the generated input space. |
| [Finding](#finding) | [Exchange](../../claims/Yin_C_F0630_v1.md#exchange) | Reverse exchange distribution and normalization. |
| [Finding](#finding) | [Abstract comparison](../../claims/Yin_C_F0630_v1.md#obstruction) | Distinction between the abstract pair test and an inverse response. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_F0636_v1.md#cancellation) | Role of the two unwanted terms in the comparison. |
| [Finding](#finding) | [Stable ideal](../../claims/Yin_C_F0643_v1.md#actions) | Noise powers on the triangular block. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0647_v1.md#statement) | Signed phase sum only. |
| [Finding](#finding) | [Selected ideal](../../claims/Yin_C_F0647_v1.md#support) | Definition of the nonconstant target space. |
| [Finding](#finding) | [Two prescriptions](../../claims/Yin_C_F0647_v1.md#prescription) | Target orientations and scope of the comparison. |
| [Finding](#finding) | [Polynomial derivative](../../claims/Yin_C_F0648_v1.md#polynomials) | Meaning of the relative derivative on the initial inverse. |
| [Finding](#finding) | [Kernel condition](../../claims/Yin_C_F0649_v1.md#stable) | Failure of (38) for the displayed coefficients. |
| [Finding](#finding) | [Determinant comparison](../../claims/Yin_C_F0650_v1.md#arrays) | Use of the initial inverse derivative only. |
