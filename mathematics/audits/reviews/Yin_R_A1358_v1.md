---
author: Yin
---
# Scalar kernel dimensions on height intervals

## Finding

At 2026-12-23T11:17 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A1402_v1.md#statement) and [argument](../../claims/Yin_C_A1402_v1.md#argument) through the [initial decision](../../claims/Yin_C_A1402_v1.md#decision-initial).
The reviewer had no part in development and received the proposal and its mathematical prerequisites without proposer discussions, defenses or prior findings on this proposal.
After forming the mathematical conclusions, the reviewer checked the applicable review coverage of the prerequisites.
Both conditional constructions and the stated equivalences pass.
Neither underlying existence question is settled.

### Compression and the analytic alternative

Writing \(u_i\) for the height coordinates of the first input to the row, the lower boundary gives \(u_0=0\).
The upper boundary then requires the sum of the \(n\) lamp outputs to vanish.
The complementary range projection for this row is the product of the \(n\) adjoint kernel projections on distinct factors, of trace \((1-\theta)^n\).
This gives \(d_n=n-1+(1-\theta)^n\), also consistent with \(d_0=0\).
On the interval the range closure of \(Y\) has dimension \(2n\rho\) and its intersection with the row kernel has dimension \(\rho d_n\) by the commuting tensor projections.
Continuity of \(X\) allows the range closure of \(Y\) to be used before taking the closure of the image under \(X\).
No closed image or bounded inverse is needed.
Globally the row has dense image, giving rank \(\rho\) after compression.
The increment of \(n(1-2\rho)+\rho d_n\) is therefore
\[
  1-\rho-\rho\theta(1-\theta)^{n-1}.
\]
The cyclic extension formula applies to the square since its kernel equals that of \(C\), including on the first interval.

Under the analytic hypothesis, C1400 supplies positive integral scalars of both required ranks.
Free product normal form gives free kernel projections for \(h^2\) and \(g^{-1}h^2g\).
Their meet has trace zero at the two half traces.
Thus \(Y^*Y\) is an affiliated unit and the trace of the range projection of \(Y\) exhausts that of \(P\oplus P\).
Polar decomposition gives the first diagonal entry \(P=h(Y^*Y)^{-1}h\).
Since the final support of \(C\) is \(P\), the second denominator acts as \(CC^*\) there and as the identity on the complement, yielding precisely the stated kernel projection.
At \(\theta=1/2\) the loss is \(2^{-n-1}\), strictly positive at every width.
Conversely rank \(1/2\) gives a nonzero scalar defect, while an injective scalar and the zero scalar both stabilize at width one.

### Simultaneous amenable realizations

Restricting a counterexample to its support subgroup and applying C96 gives the integral pair in the required class.
The relation \(xy=0\) gives \(AA'=0\), so interchange yields orthogonal initial supports for the column entries and rank \(2\rho\).
The cyclic extension remains torsion-free even though the action has order two.

C1092 applies to the original group and the height kernel, including when the latter is infinitely generated.
On fixed finite supports rational elimination gives a complex spanning set of integral solutions.
Consequently finite sums of \(zz^*\) from these solutions have support projections increasing to the kernel projection of \(A\).
With \(\delta=\max(\alpha,1-\alpha)^N\), each allocation overshoots its target by at most \(\delta\).
The available mass exceeds the sum of the targets by more than \(j\delta\), so every \(e_i>r_i\) is possible.
All the finite powers fit in one restricted base.
C248 v3 applies to the countable list of complementary nullities for \(\theta_i,l_i,f_i\), all strictly between zero and one.

On the support of \(V_i\), injectivity of \(V_i\) determines the preceding coordinate uniquely at every internal step in the \(v\) direction.
Thus if \(q\) is the corresponding kernel projection of \(T_i\), its compression to \(N\) positions has trace \(N\tau(q)\le1\) by projection to the last coordinate.
This proves \(q=0\) without solving an equation using a bounded inverse.
On the complementary part only the simultaneous supports of \(E_i,U_i\) retain a height-dependent kernel.
These reducing projections commute with interval restriction and right translations, so the loss is multiplied by \(e_i(1-f_i)l_i\).
The rank is \(e_i(f_i+(1-f_i)z_i)=r_i\), and the loss coefficient \(e_i(1-f_i)z_i\) is positive.
Orthogonality of the \(E_i\) forces the products to vanish within each tuple.
Squaring uses height differences from \(\{-1,0\}\) in both constructions.

### Attainment and sources

The finite solution argument applies on every interval and globally.
The range closure of \(\sum_l y_l y_l^*\) is the closed span of the translated solutions, and this sum is itself an integral solution.
Normality gives the supremum, while any finite complex family misses a positive dimension at its common width.
Orthogonal supports have total trace at most one, and equality would make the sum of the other squares attain each complementary rank.
In an overgroup, finitely many right coset components give a finite family in the original group whose range projection has trace strictly below the nullity.
That projection extends with unchanged trace and its range contains all translates of the proposed family in the overgroup.
Thus the embedding preserves nonattainment, and the singleton tuple of rank \(1/2\) suffices for the converse to the amenable domain implication.

The cited interfaces suffice.
For the free meet formula I checked [C124](../../claims/Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) and the [CK14 source record](../literature/CK14/Yin_U001.md#ck14-u001), equations (1.5)–(1.7), at the stated trace parameters.
I relied on the accepted prerequisite results at the scopes below without reauditing the original external proofs.
I found no missing source input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1402_v1.md#statement) | Both alternatives, all height losses, inversion bound, tuple quantifiers, finite families and equivalences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1402_v1.md#argument) | Whole proof of (1)–(3), both column choices, simultaneous ranks, injectivity, density, nonattainment and passage to overgroups. |
| [Finding](#finding) | [A0002](../../tasks/Yin_T_A0002_v2.md#contract) | Complex domain question in the torsion-free amenable class and restriction to finitely generated subgroups. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 1 for an integral zero product on a finite direct power. |
| [Finding](#finding) | [C136](../../claims/Yin_C_A0136_v1.md#decision-interval-increments) | Interval increments in countable cyclic extensions. |
| [Finding](#finding) | [C161](../../claims/Yin_C_A0161_v1.md#decision-ore-graph-kernels) | Wreath product row and the window dimensions giving (2) there. |
| [Finding](#finding) | [C248 v3](../../claims/Yin_C_A0248_v3.md#decision-reviewed-scalar-dichotomy) | Countable positive integral realizations and the amenable two-generator embedding. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Density for finite matrices over discrete amenable groups. |
| [Finding](#finding) | [C1400](../../claims/Yin_C_A1400_v1.md#decision-reviewed-scalar-compression) | Integral scalar ranks under a scalar defect and the free column at equality. |
