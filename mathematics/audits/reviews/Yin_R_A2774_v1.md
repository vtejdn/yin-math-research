---
author: Yin
---
# Independent review of the cubic test with varying intermediate dimensions

## Finding

At 2026-12-31T18:17 UTC an isolated agent who had no part in developing the proof independently checked the full [statement](../../claims/Yin_C_A2788_v1.md#statement) and [argument](../../claims/Yin_C_A2788_v1.md#argument) of C2788 v1.
The reviewer received the fixed mathematical inputs and scope without development discussion, author defenses or prior findings.
The argument establishes both the stated alternative and its integral and asymptotic consequences.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) supplies the determinant convention and the scope comparison.
The result excludes the specified approximation regime under two hypotheses on \(H\) and leaves the general lower-bound questions open.

### Coefficients and affiliated columns

I checked the [C1574 v1 setup](../../claims/Yin_C_A1574_v1.md#setup) and [coset argument (7)](../../claims/Yin_C_A1574_v1.md#cosets) at the level of coefficient separation.
Projection onto \(F\) detects freeness of each list, since successive distinct addresses in a reduced product of powers of conjugates leave nonempty words between powers of \(x\).
The domain of the conjugation meets the address group trivially by the retraction killing \(x\) and the other factors.
As a direct check of the needed normal form implication, let \(B\) act by left translations on countably many copies of itself.
Realize \(h\) by pairing domain-subgroup orbits with image-subgroup orbits equivariantly under the specified isomorphism, fixing the identity in copy zero and sending all other domain orbits of that copy into copy one.
Both subgroups have countably infinite index by the retraction, and the remaining orbit sets on each side are countably infinite, so the pairing extends to a permutation.
For a nonidentity address difference \(w\), the element \(hwh^{-1}\) then moves the identity out of copy zero and cannot belong to \(B\).
Applying this to the quotient of two differences proves separation, followed by ordinary left cosets of \(B_0\).

Cancellation of the maximal common suffix leaves a unique reduced pair with distinct last bits unless the words coincide.
The commuting \(H\) coefficients give \(P_uY_{v,\lambda}\) in that order, with \(Y_{v,\lambda}\) of size \(k_i\) by \(k_0\).
The finite meet of right spectral cuts increases to the identity because its complementary trace is bounded by the sum of the complementary traces.
Right multiplication by these cuts over \(B_0\) preserves each coset, and normality applied to squared norms permits the limit together with the countable sum.
This proves (3) without bounded gates or a bounded total target.

### Dimension and size checks

I checked the [projection formula (1)](../../claims/Yin_C_A0837_v1.md#projecting-a-solution-space) and [graph equations](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) of C837 v1.
For a system \(S\) and coordinate selector \(C\), the selected dimension is \(\dim\ker S-\dim(\ker S\cap\ker C)\), so any freedom of auxiliary variables cancels.
The equations for \(y=X^\dagger v\) place \(y\) on the initial support and specify \(Xy\) on the final support.
They give exact graphs on affiliated columns, including at a zero support.
Polar decomposition identifies the finitely presented images with projection modules and the quotients used here with orthogonal remainders.
Under subgroup inclusion the support projections and inverses persist by the copies of the regular representation on right cosets.

Appending the last bit gives \(N_i=\bigcap_b T_{i,b}^{-1}N_{i-1}\), with \(N_i\subseteq L_i\) by construction.
Thus each allowed gate descends injectively on \(D_{i,b}/N_i\), and these two domain summands intersect trivially.
Their images span \(V_{i-1}\).
At equal dimensions faithfulness forces both a full domain sum and zero image intersection, even for rectangular gates.
The unwanted images land in \(N_{i-1}\), proving (5), and doubling the gates preserves the isomorphism from the pair of child classes onto the parent.

I checked row and column counts and total absolute coefficient sums together.
Each fixed graph clears its own denominators, and private slots keep scalar entries bounded even with shared inputs.
Adding selector equations costs at most the number of selected coordinates, and square padding changes nullity by an integer.
Each prefix test needs at most \(m=kj\) product chains and costs \(O(d)\), since each strict drop on the grid costs at least \(1/j\) and \(m\) drops exhaust even dimension \(k\).
In the backward tests, trying (4) before deciding equality uses at most \(2^{m+1}\) copies per level, each adding \(O(d)\) for gates and kernels.
Thus each backward dimension test costs \(O(d^2)\) and puts the next \(r_i\) on the grid or exhibits a failing square.
Starting at \(r_d\le k\) gives at most \(m\) strict steps.

On an equality interval (6) forces the unique child classes, and arbitrary representatives lift them because the equations hold modulo the indicated kernels.
Testing endpoint membership in \(N_{h_0}\) therefore computes precisely the joint kernel after subtracting \(\dim N_i\).
Trying at most \(m\) paths per test costs \(O(d^3)\), including both siblings' memberships at every step.
The full descendant map is injective, so keeping only strict drops suffices.
There are at most \(m+1\) equality intervals and \(m\) strict steps along a path, giving at most \(2^m m^{m+1}\) retained leaves and boundedly many recorded states per depth.
Zeroing just the retained leaves forces the root class to vanish by backward induction, also at a stop of dimension zero by membership alone.
Since \(N_0=0\), the input vanishes on the whole exact kernel.
The final system has the same cubic bound, and neither its choice nor the exceptional set depends on trial inputs or targets.
These bounds are per matrix and allow exponentially many candidates.

### Residuals and trace

With states \(2^{-i}Y_{v,\lambda}\), the doubled parent equations hold exactly.
In each equality membership call the correction subtracts both doubled cross terms, while strict calls use the two separate child sums.
The recursive sets of child prefixes have no repetitions.
All graphs can take their exact affiliated values, with residuals confined to the input equality and the separate kernel output equations.
For one wrong bit and one selected row, Cauchy–Schwarz costs at most \(2^{-2i-2}2^i\epsilon^2\) after summing labels by (3).
The bounded row count and two doubled cross terms change only the constant.
At each depth boundedly many calls begin, each with at most \(2^m\) descendants at a later level.
Thus the squared residuals cost at most \(C\epsilon^2\) by summing \((i+1)2^{-i}\).

I compared the [suffix calculation](../../claims/Yin_C_A2787_v1.md#common-suffixes-give-the-separate-errors) and [horizontal cut](../../claims/Yin_C_A2787_v1.md#passing-to-the-trace-estimate) of C2787 v1 and checked the cut directly.
On a finite horizontal concatenation, \(XX^*\le I\) and \(J_0=J_0M^\dagger M\).
The part of the inverse above \(1/t\) has rank at most \(b_M(t)\), which cannot increase upon composition.
On the right kernel of that contribution, the squared trace norm of the output is at most \(t^{-2}\|M\Xi\|_2^2\).
On the complementary projection the contraction costs at most the trace of that projection.
Taking finite suprema proves (1).
Substitution of \(t=e^{-s/2}\) gives \(2L_-(M)\) and an integrable error \(Ce^{-s}\), proving (2) by monotonicity.
Under the sign hypothesis the summed trace of \(M^*M\) bounds the negative logarithmic integral and is \(O(d^3)\) by the entry and total coefficient bounds.
At \(a=cP\) the proposed lower mass would give \(a\Theta(a)\ge cc'P^\eta\), contradicting the bound when \(d^3=o(P^\eta)\).

The cited local passages cover the interfaces used above.
This review did not audit external bibliographic attribution, other conclusions of those materials or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2788_v1.md#statement) | All hypotheses, alternatives, uniform quantifiers, complexity bounds and consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2788_v1.md#argument) | Entire proof including coset separation, affiliated systems, dimension tests, path selection, residual estimates and spectral integration. |
