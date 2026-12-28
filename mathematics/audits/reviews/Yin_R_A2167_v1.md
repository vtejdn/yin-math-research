---
author: Yin
---

# Independent review of the prescribed increases for a scalar of rank one half

## Finding

At 2026-12-28T14:07 UTC I found the full statement and argument of [C2202 v1](../../claims/Yin_C_A2202_v1.md#decision-initial) valid, including the four equivalences with the [complex zero-divisor assertion for torsion-free amenable groups](../../tasks/Yin_T_A0002_v2.md#contract).
I was the isolated reviewing agent for Yin and took no part in developing the proof.
I read the fixed proposal, the question it invokes and the relevant passages of the six declared inputs without prior findings on the proposal, development discussion or author defenses.
I checked those inputs at their uses and relied on their accepted results within those scopes.
This review leaves the zero-divisor question open.

### Bounds and the positive implications

The identity of the two kernels survives restriction of the inputs because all output heights are retained.
Thus C136 applies to \(c\) with width at most one, giving increasing increments \(w_n=d_n-d_{n-1}\) and \(\sum D_n\le \operatorname{rk}B\).
Summing the nonnegative tails \(D_n=\sum_{h\ge n}a_h\) gives the weighted series, and summing \(D_h\) over the last half of each initial interval gives \(nD_n\to0\).
Both the finite window over \(J\) and the original operator over \(G\) satisfy the amenability and finite support hypotheses of C1092.
Integer equations on each finite set give the integral spanning assertion by clearing denominators.
The supremum of the normalized finite kernel dimensions is the nullity, so enumerating finite sets needs no effective choice of Følner sets.
The trace powers give the opposite bounds by spectral convergence, with all finite calculations decidable in \(W_J\).
Strict lower tests for the sum and for any violation after a cutoff are therefore enumerable in that oracle, enough for both jump bounds.
Under A0002 a nonzero \(c\) has no nonzero finitely supported annihilator, hence has zero nullity, and \(c=0\) gives \(w_n=1\) throughout.
Both give zero increases, including all cases relevant to the restricted tests.

### The action and the returns

Under failure of A0002 the singleton rank \(1/2\) is admissible in C1402.
In the coset action the \(A,S\) exponents distinguish the sites by level and position.
The element \(f\) separates the pair since an element of \(H\) with all \(t_i\) exponents zero is an even power of \(f\).
The relation \(t_i^{2^i}H=fH\) and \(f^2\in H\) give the required exchange.
Membership in \(H\) is decidable by the exponent conditions, so the finitely supported permutations and the endpoint and edge counts can all be computed.
The signed counts distinguish oriented labeled edges even for involutory labels.
For a torsion pair, summing over the orbit of its endpoint forces zero signed counts on every quotient edge.
The labels \(r_B s r_{Bs}^{-1}\) commute in the cyclic endpoint group and telescope along the word, forcing the endpoint to be trivial.
The remaining edge group is torsion-free.
The locally finite permutation group, solvable \(P\), abelian kernel of the lift and amenable lamps give amenability through the extensions, and the finite generators and finite number of site orbits suffice.

For (3) the transposition on \(CE_{jj}\) supplies \(1-j\) to the first stream at zero and touches no later position.
Conjugating the diagonal event \(R\) therefore tests precisely the subsequent first disagreement there.
Although these transpositions move the spare sites, the three shifts preserve \(C\).
Conditionally on \(C\), the comparisons at different levels use disjoint independent streams and have probability \(1/2\), with permanent ties null.
For \(0<h<N_j\), the valuation of \(h\) at two lies among the prescribed positions and gives a complementary bit.
This verifies orthogonality, and \(N_j\tau(E_j)=1/4\) verifies exhaustion of \(C\).

The two-sided first returns of C2196 apply on the marker corners, with a weight \(s^{h+1}\) for \(h\) intervening nonmarkers.
On \(1-C\) the extra inverse exists since \(As\) has infinite order and this summand reduces it.
The corrected powers act on the two initial partitions with the array labels in an independent factor.
The difference of array indices in C2197 gives exactly the exponent in (4), so division by \(d-1\) after subtraction gives the indicator on each cylinder.
For distinct \(l\) the \(t\)-fixed \(F_l\) separate the translates, and the graph condition leaves at most one period for each \(l\).
Thus C2201 applies even for an empty graph or when the translates exhaust only part of the identity.

### From the windows to the scalar

The terminal equation removes precisely the last \(\min(n,N_j)\) input coordinates on each \(F_lE_j\) in (5).
All other equations used in evaluating \(p_e\) act separately at each height.
After cutting each bit witness by \(b\), its pivot \(a^2\) is invertible there and the output equals \(b x_0\).
Its discarded component is free and invisible to every other equation, even when an actual unit exchanges input and output in a calculation.
The window nullity is consequently
\[
 d_n(L_e)=n(1+m/2)-
    \sum_{(l,j)\in D^{(e)}}\min(n,N_j)\tau(F_lE_j).
\]
The sum is bounded by the trace of the disjoint translated sectors, so the increments tend to \(1+m/2\).
This gives the stated \(r_*\), independent of the graph and index.

Since \(s\ge3+m\), one has \(0<4^{-s}r_*<1/2\), making the second rank tuple strictly admissible in C1402.
The rotated supports are disjoint by the \(h_0,h_1\) positions and miss \(h_2^{[0]}\) in the first factor.
The row of partial isometries in (6) preserves height on both inputs and outputs, and on the initial corner the closure of the tensor range multiplies each restricted rank by \(\rho\).
Thus \(\operatorname{rk}B_e=\alpha+\rho r_*=1/2\) and
\[
             d_n(B_e)=n(1-\alpha-\rho s)+\rho d_n(L_e).
\]
Second differences give (1) with \(\gamma=\rho/4\) because \(\tau(F_l E_j)=2^{-l-2}/(4N_j)\).
All these choices precede the choice of array, and \(w^e\) is the sole varying label.

### Simultaneous coding and analytic continuation

The binary weights sum to \(1/2\) including the all-ones endpoint.
For a noncomputable domain the resulting binary expansion is unique, and in the dyadic case either expansion is computable.
The slow convergence prescription gives ratios exceeding \(\gamma 2^{l+2}\) at the selected indices.
The negative array slice is disjoint from all queried nonnegative triples and recovers \(X\) by testing a commutator.
Conversely \(X\) computes the finite array products and the lamp and action tests since \(K_0,K_1\) are fixed before coding.
First occurrence at a specified stage is decidable in \(X\), so the entire list of \(X\)-enumerable domains and the additional graph fit one group.

The even positions of the additional domain recover \(X'\), while \(h\mapsto N_{2h+1}\) reduces nonhalting to the zero set.
Positivity is enumerable in \(W_J\), giving the matching upper bound.
A cutoff at accuracy less than \(\gamma 2^{-2h-2}\) must exceed \(N_{2m}\ge m\) whenever the machine halts at step \(m\), so simulation with \(X\) decides the jump given any rate.
A finite second moment would bound \(nD_n\) by a fixed integer divided by \(n\), contradicting this obstruction.
At each dyadic root of unity the nonzero terms of the second Euler derivative are eventually positive along the radius because all supported exponents are powers of two.
Their sum tends to infinity by monotone convergence.
Density excludes continuation through any point, giving all four failures for the same scalar.

### Source scope

I checked the six local citations at the mathematical interfaces below.
I did not re-audit their full proofs, external sources or Task completion.
The signed edge construction is justified locally.
Its possible attribution to the Magnus construction for a free presentation remains to be checked separately.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2202 statement](../../claims/Yin_C_A2202_v1.md#statement) | All scalar tests, prescriptions, degrees, rate and common witness. |
| [Finding](#finding) | [C2202 argument](../../claims/Yin_C_A2202_v1.md#argument) | Whole argument from finite solutions through the natural boundary. |
| [Finding](#finding) | [C136](../../claims/Yin_C_A0136_v1.md#decision-interval-increments) | Window increments, limit and width bound for the unsquared operator. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite kernel densities over both amenable groups. |
| [Finding](#finding) | [C1402](../../claims/Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) | Positive integral scalars for both rank tuples under failure. |
| [Finding](#finding) | [C2196](../../claims/Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) | First returns, comparison and variable powers on the indicated corners. |
| [Finding](#finding) | [C2197](../../claims/Yin_C_A2197_v1.md#decision-reviewed-common-kernel-determinants) | Array law, bit witnesses and rotation of the matrix corner. |
| [Finding](#finding) | [C2201](../../claims/Yin_C_A2201_v1.md#decision-reviewed-central-windows) | Period calculation with the terminal equation and the dyadic singularities. |
