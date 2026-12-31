---
author: Yin
---
# Kernel vectors supported on cosets at a tracial limit

## Finding

On 2026-12-31T13:46 UTC an isolated agent outside proof development independently checked the full statement and argument of C2750 v1.
The reviewer received the fixed mathematics and the inputs identified below, without proposer discussion, author defenses or prior findings.
The argument establishes (2) and (3), including the adjoint estimate and the stated conditional logarithmic consequence.

**Simultaneous approximation.**
The injectivity direction of C2747 applies to every member, since intersections remain amenable and the translated functions in the prescription for \(W\) belong to right group-ring modules.
For a part of the partition with representative \(t\), a summand on \(K a\) restricts to \(b t\) with \(b\) on the intersection subgroup and \(t a^{-1}\in K\).
In \(K\) the function to which the map applies is \(b t a^{-1}\), so compatibility and right linearity give \(P(b)t\) using the intersection map.
Restriction and translation preserve square summability, and summing the finitely many restricted relations uses only linearity.

The join \(q\) captures every column \(c\) with \(xc\in W\), so \((I-q)c=0\) gives exactly the consistency needed for the row prescriptions.
For a finite join, adjoining one column amounts to adding the range projection of its component orthogonal to the previous ranges.
For such a component \(v\) the projection \(v(v^*v)^\dagger v^*\) has entries in the regular closure, also when \(v=0\).
Normality then gives finite joins \(p\le q\) with \(\operatorname{rk}(q-p)=\mathrm t(q-p)\) arbitrarily small.
The new row maps vanish on all smaller members, so maximality permits zero maps elsewhere.
Each of the \(N\) translated errors in \(xB\) costs at most the inductive tolerance, since the same left multipliers serve every list.
After the row correction the error on \(p\) factors through \((x-y)B\), and the rest costs at most \(\mathrm t(q-p)\).
The zero column also covers the case of no nonzero relations.

**Rank limits.**
In the quotient by sequences whose ranks tend to zero, strict bounds on successive upper limits give the eventual bounds required by the diagonal construction.
The geometric tail controls the distance to every fixed subsequence term, and the rank inequalities give continuity of the ring operations even for unbounded representatives.
The relator condition identifies word lifts there.
Separately, convergence of word traces gives weak convergence for every polynomial Gram matrix by the common norm bound, hence the upper bound on nullity at zero.
On an amenable subgroup the finite labels generate an amenable group to which C1 v2 (3) applies.
Normality gives a finite set of polynomial kernel columns with joint rank arbitrarily near nullity, unchanged upon extension along right cosets.
Their lifted products with the matrix have vanishing rank.
For (4), the kernel of \(A'\) on the affiliated image of \(Z\) has dimension at most \(\nu(A')\), and the restricted image has dimension \(\operatorname{rk}(A'Z)\).
This yields the opposite bound on nullity.

For C516 (3) the two inverse equations force \(y\) into the initial support and \(ay\) to equal the range projection applied to the input.
They still do so under consistent word substitution before imposing any limiting relations.
Subtracting the nullity with output zero eliminates all freedom in the auxiliary coordinates.
Applied also to differences, this gives well-defined isometries compatible under subgroup inclusion.
The sum of the entrywise rank distances bounds the matrix distance, so approximation in the complete quotient transfers convergence of matrix ranks to each \(E_H\).

For (5), projection of the combined solution module onto its input is surjective.
At zero input, translation forces every local input to vanish and each local output is uniquely zero.
Separate auxiliary coordinates therefore give a direct sum of the local kernels with input zero.
Their dimensions converge by the single-subgroup result.
Imposing zero total output instead gives a polynomial system over \(G\) whose nullity has the required upper limit bound.
Subtracting it from the converging unconstrained nullity gives the lower limit in (5).
For a fixed presentation, the total rank error of finitely many regular approximations can be made arbitrarily small on both sides.

**Kernel dimension and scope.**
For trace \(L^2\) columns, multiplication by the bounded word matrix agrees with left convolution.
For each such column \(\xi\), a projection \(p\) fixes its affiliated representative exactly when \(\tau_G(\xi^*(I-p)\xi)=\|(I-p)\xi\|_2^2=0\).
The least such projection is the projection onto the closed span of the right translates, since that span reduces the right regular representation.
Taking adjoints turns the left cosets into right cosets.
The partition computation above applies after right multiplication by each polynomial label, and its subgroup identities persist in the quotient.
Only the resulting stack must be lifted, since the left multipliers already give the rank lower bound for the stack at \(G\).
Applying (4) to its lifted adjoint and using (5) gives the nullity bound for each finite list, hence for \(h\) by normality.
Faithfulness excludes any nonzero such vector when ranks tend to \(n\), and applying the result to the adjoint exchanges the input and output sizes.

Under C2733 assertion 1, the ranks in the torsion-free marked case are integral, so convergence gives eventual equality.
The same-rank bound and individual finiteness cover the tail and the finitely many exceptions with zero omitted.
This additional hypothesis enters only the logarithmic conclusion.

**Sources.**
The cited project results supply the indicated interfaces.
C2749 and C811 serve only as comparisons.
I found no missing direct source for these steps.
The review does not re-audit the underlying literature or assess completion of the broader lower-bound questions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2750 v1 statement](../../claims/Yin_C_A2750_v1.md#statement) | All hypotheses and conclusions, including simultaneous approximation and the conditional bound. |
| [Finding](#finding) | [C2750 v1 argument](../../claims/Yin_C_A2750_v1.md#argument) | Entire proof, rank limits, mixed subgroup systems and the kernel dimension. |
| [Finding](#finding) | [C2747 v1 module criterion](../../claims/Yin_C_A2747_v1.md#the-module-criterion) | Right module injectivity for amenable subgroups. |
| [Finding](#finding) | [C2747 v1 injectivity](../../claims/Yin_C_A2747_v1.md#injectivity) | Extension into the rank closure in the amenable direction. |
| [Finding](#finding) | [C2747 v1 compatibility](../../claims/Yin_C_A2747_v1.md#compatibility-on-finite-families) | Partition of translated functions and use on square summable restrictions. |
| [Finding](#finding) | [C1 v2 localization](../../claims/Yin_C_A0001_v2.md#rational-kernel-localization) | Equation (3) for polynomial matrices on finitely generated amenable groups. |
| [Finding](#finding) | [C516 v1 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Equation (3), substitution, and auxiliary variables in affiliated modules. |
| [Finding](#finding) | [C2733 v1 marked groups](../../claims/Yin_C_A2733_v1.md#marked-groups-and-low-mass) | Conditional integrality, individual finiteness and the same-rank test. |
| [Finding](#finding) | [C2749 v1 statement](../../claims/Yin_C_A2749_v1.md#statement) | Comparison with the rational kernel test. |
| [Finding](#finding) | [C811 v1 statement](../../claims/Yin_C_A0811_v1.md#statement) | Comparison with the stabilizer hypothesis. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, omitted zero and the scope of the conditional consequence. |
