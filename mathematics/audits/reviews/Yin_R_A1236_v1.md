---
author: Yin
---

# Uniform comparison with commuting copies in a central amalgam

## Finding

At 2026-12-22T17:05 UTC I found that the [argument of C1285 v1](../../claims/Yin_C_A1285_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1285_v1.md#statement) for either rank hypothesis.
I reviewed the [initial proposal of 2026-12-22T17:01 UTC](../../claims/Yin_C_A1285_v1.md#decision-initial) for Yin as a separate agent with no role in development or repair.
I read the fixed proposal and rules, then the required dependencies and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I formed my findings from these inputs before consulting the reviews of C1282 and C1114.
I received no earlier finding on C1285, proposer discussion or defense.
This review makes no Task completion decision.

### Passing to the fibers

The quotient defining \(P_m\) identifies the central copies of \(H\) and embeds each position, since a tuple in the dividing subgroup supported in one position is trivial.
Adding identity positions preserves these injections.
Modulo \(H\) the section cocycle on a finite commuting product factors over the positions, whereas a reduced word in the free product of the quotients stays nontrivial.
Thus at the same character the separate positions have product trace in one realization and the vertices are free in the other, with identical single-vertex laws.
C1284's section and spectral calculations here need no assumption on the full centers.

The support and its complement in the denominator test belong to the actual regular closure.
C399 v4 (8) applies with the initial star ring \(fP_{2kr}\), since the projection trace is a difference of two nullities there.
An intermediate fiber trace on a positive measure set gives a strictly positive product trace at most \(4^{-r}\), forcing every finite denominator at any \(m\ge 2kr\) to be at least \(4^r\).
Taking \(r=\lfloor m/(2k)\rfloor\) contradicts the liminf even when some denominators are infinite.
Countability covers the expressions and their operations simultaneously for each input.
Subsequent tests with arbitrary complex coefficients take place inside a retained fiber and require no further intersection of conull sets.

### The two scalar ranks

At a retained character a nonzero scalar expression has full initial and final supports by faithfulness and the trace identity.
Its relative inverse therefore gives an inverse, also for fixed expressions modulo equality along \(\omega\) when nonzero there.
Each finite list from \(D_a\) can be evaluated in the single vertex along \(\omega\), since the finitely many \(K\)-expressions involved are actual scalars there.

The first \(r-1\) columns of (4) are right independent by the initial square.
In a dependence their unique coefficients for the last column are fixed by permutations fixing the first \(r-1\) positions.
Moving the last position thus supplies the equations in all positions.
Permuting this whole system preserves the solution by uniqueness.
Moving the finite support of a coefficient to disjoint positions gives equal affiliated representatives in independent tensor factors on an ultrafilter set.
Their equal bounded transforms \(B\) satisfy \(\mathrm t(B^*B)=|\mathrm t(B)|^2\), so faithfulness and inversion of the transform give scalars.
The coefficients are therefore in \(K\), contradicting the original independence.
This works also at a single character, with the size-one case given by the division property.

For a normalized coefficient column \(c\), the common kernel of the entries of \(Mc\) is zero by invertibility and has trace the \(r\)-th power of the kernel trace in one position.
This proves ordinary full rank at a character and along \(\omega\), including arbitrary scalar sequences.
The Sylvester product lower bound makes each extension with full rank on nonzero elements a domain.
The spaces of scalar monomials in C496 grow polynomially, so two injective multiplication images must meet for some degree, on either side.
The resulting elimination uses only invertible additions and full-rank diagonal rescalings, which preserve matrix rank by both product inequalities.
Consequently these full scalar ranks are integral and unique among such ranks.
In particular the ranks of the finitely many projected vertex matrices at the individual indices are integers in fixed finite ranges and equal their ultralimits on a common ultrafilter set.

For the moving cutoff, the graph tests of C516 are fixed finite equations even for rectangular relative inverses.
The two tests for a fixed expression eventually occur in the enumeration, and \(\epsilon/(2n+1)>1/i\) eventually gives (5) for each fixed \(\epsilon>0\).
Thus nonzero scalars of \(K\) have order zero, as do the nonzero elements of \(K'\) by the root bound in both directions.
For C1283's residue rank construction only finitely many algebra relations at once need hold on representatives.
They hold exactly along \(\omega\), including the scalar action of \(K\).
By (5) truncation to norms \(e^{o(u)}\) costs vanishing rank, and changes of lifts of positive order then cost exponentially small norm.
This permits the product and triangular estimates of C1283 without a common representation of the whole algebra at every index.

For a nonzero tensor over \(F_0\) use the normalized lifted column \(c\) and the product \(P\) of the \(r\) low projections in C1285.
The map \(c\) on \(P\) is bounded below by one and preserves dimension of its image.
The composition of the closed operator \(M\) with the bounded map \(cP\) on the right is closed, so its bounded affiliated value with entries \(Y^{(i)}P\) gives the claimed domain inclusion.
Its norm is at most \(\sqrt r\,e^{-\epsilon u}\).
Thus the image misses the strict upper space of \(|M|\) above \(e^{-\epsilon u/2}\) along \(\omega\).
Invertibility removes the zero atom and (5) sends the remaining bound to zero.
Product trace now gives vanishing low mass, including zero, in one position for each fixed \(\epsilon>0\) before taking \(\epsilon\downarrow0\).
This proves full scalar rank for \(r_0\).

### The flag and the return to finite tests

Elimination gives agreement on \(K'\) and invariance under coefficient automorphisms fixing \(K'\) for both larger fields.
These are the uniqueness consequences needed in C1283.
The idempotent, interval and trace equations prescribe the subspace conditions and dimension in characteristic zero.
C1022 (2) applies to the two normalized Sylvester ranks.
The invariant echelon bases descend the closed constraints to \(K'\), so a proper ideal of these equations has a solution there by the weak Nullstellensatz.
Gram inverses exist on the full-column-rank indices, and the conjugation-stable field \(K'\) embeds by reduction, preserving the projection identities and dimensions.

For an arbitrary moving intermediate projection the rank of the component in the previous row image is bounded above by that image's ordinary rank.
Its value on the flag agrees with the residue rank by the preceding checks.
C1283 (4) therefore bounds the moving defect by the difference of the two scalar defects.
Minimal dimension excludes equality for proper trials on a first increment of positive defect and for proper nonzero trials on balanced increments.
Stopping excludes every nonzero trial in an appended block, including its whole space.
This includes \(h=0\).
Nested closed images give the ordinary rank differences required by C1282, exactly on an ultrafilter set.
The uniformly bounded free stack thus satisfies C1282 (3), and \(l\le n\) gives \(t_i\le e^{-(2l+1)u}\).

The graph test for each projected row uses only finitely many algebraic coefficients and their conjugates.
The separable multiplication matrices split over \(K'\) with the desired block among the summands.
Only finitely many identities must hold along \(\omega\), and the changes and their inverses cost at most \(e^{o(u)}\).
The resulting test over \(K\) uses fixed regular expressions on finitely many marked positions, hence (5) at exponent \(1/2\) applies.
The sum costs at most \(qh\,b_L(t_i)/i\), and \(b_L(t_i)>i e^{-T_i/i}\) absorbs the exponential error.
This contradiction gives a common finite list before integration.
The word splitting and shears of C1284 have bounds fixed by the template, and the input dimension covers the remaining thresholds up to one.

### Consequences and sources

Integration uses the same Haar probability on the two sides.
Clearing rational denominators costs only fixed factors.
The affine change of logarithmic depth preserves comparability of the weights at infinity for every \(p>0\).
The integral from \(x/2\) to \(x\) controls \((1-2^{-p})x^p b(e^{-x})\), including a possible endpoint atom, as needed for uniform integrability.
Power bounds compose over the finite list.
A fixed template has uniformly bounded positive logarithmic part, so unbounded determinant loss forces unbounded negative first moment.

With torsion-free vertices and quotients the amalgam is torsion-free by normal form and the commuting products by the extension with kernel \(H\).
Failure of (2) over \(\mathbb Q\) forces nonintegral rank at a finite stage, hence failure of complex strong Atiyah there.
The conditional matrix of C1114 has divergent first negative logarithmic moment on a finitely generated torsion-free group, possibly outside the family.
Otherwise the comparison gives the stated transfer for integral tests.
No conclusion chooses between these alternatives.

I found no unresolved source issue at the uses checked.
I checked the statement of [Theorem 10.34.1(1), item 00FW](../../literature/pdf/The26b/00FV--20261125.html#00FW) against The26b U002 and used the cited established inputs at their recorded scope without reauditing the external proofs.
I used [R1232](Yin_R_A1232_v1.md#finding) for the unchanged moving estimate and [R1068](Yin_R_A1068_v1.md#finding) for the conditional torsion-free construction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1285_v1.md#statement) | Both rank hypotheses, uniform comparison in fibers and groups, moment and power transfers and torsion-free alternatives. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1285_v1.md#argument) | Whole proof including (1)–(6), the two scalar ranks, actual dimensions, moving tests and return to integral templates. |
| [Finding](#finding) | [C1284](../../claims/Yin_C_A1284_v1.md#decision-reviewed-central-small-spectrum) | Central representations, freeness, word splitting, shears and spectral integration. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Formula (8) for the initial star subring and preservation under inclusion. |
| [Finding](#finding) | [C496](../../claims/Yin_C_A0496_v1.md#coordinate-fields-and-scalar-extension) | Common multiples on both sides by polynomial growth. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Positive small tails and large tails of affiliated expressions from graph equations. |
| [Finding](#finding) | [C1283](../../claims/Yin_C_A1283_v1.md#argument) | Enumeration, residue rank, descent, increments and scalar restriction with moving coefficients. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) | Closed sublevels for both ranks. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extension over the algebraically closed field of the flag. |
| [Finding](#finding) | [C1282](../../claims/Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Stack hypotheses, ordinary dimensions, all strict tests and threshold in (3). |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional injective positive integral matrix and divergent first moment. |
