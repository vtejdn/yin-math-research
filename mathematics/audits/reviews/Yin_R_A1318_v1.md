---
author: Yin
---
# Independent review of the accuracy bounds for binary addresses

## Finding

At 2026-12-23T06:24 UTC I found that the [initial C1362 v1 argument](../../claims/Yin_C_A1362_v1.md#decision-initial) of 2026-12-23T06:09 UTC proves the full statement, including both choices of constants in (3).
I found no mathematical gap in the application at its stated accuracy on individual addresses.
This finding makes no Task completion decision.

I reviewed the two address arguments C1362 and C1364 for Yin in a separate agent context with no role in developing or repairing them.
I received the fixed candidates and review instructions without development discussion, author defenses or prior verdicts on either candidate.
I formed my findings from the arguments and necessary mathematical inputs before consulting the reviews of the earlier supporting Claims.
C1362 uses no result of C1364.

### Kernels, tails and paths

I checked [C516, (1) and (3)](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) against [R459](Yin_R_A0459_v1.md#the-two-spectral-comparisons).
For a relative inverse of \(a\) at \(v\), the equations put the output \(y\) on the initial support of \(a\) and impose \(ay=fv\) for the final support projection \(f\) of \(a\).
Independent auxiliary variables therefore realize the full graph, including for singular substitutions.
Clearing denominators in the equations leaves the coordinate rows unchanged.
On the kernel of \(B_y\), the input map has kernel \(\ker B_{yx}\) and its image has closure \(\ker Z\), by the affiliated image identity.
This gives the difference of nullities in (6).
For the positive tail the restriction to \(\ker D\) contains the entire kernel of \(B_y\), so subtracting that dimension in C516 gives the comparison even with nonunique lifts.
Zero padding preserves the positive tail and changes nullity only by an integer.
Right cosets preserve the summed trace on passing to \(G\).
The coefficient bounds are uniform because the graph has at most \(K\) test expressions from a fixed finite list.

At a nonzero prefix at most \(K-1\) strict drops have occurred, so the next rank comparison still uses at most \(K\) tests.
Faithfulness makes a nested pair of equal trace identical.
This proves stabilization on every infinite path.
Addition from the direct sum of the two child spaces is injective even when the spaces are oblique, giving the width bound \(K\) and hence the exact address count.
The finite grouping has at most \(2Km\) first zero prefixes.
After compressing equal kernels, a chain of weight \(r=d\,\mathrm t(\pi)\) has at most two positive children.
A single child has integer weight at most \(r-1\), while two have total weight at most \(r\).
Induction gives at most \(2r-1\) chains including the starting chain, also when it continues forever.
Each chain needs at most one group of exits opposite a retaining child and two terminal groups.

### Weighted estimates

At a retaining step the test for the retaining child is at most \(I_k-\pi\), so separation forces at least \((\gamma-u_j)w_j\) outside \(\pi\) for the other child.
If \(\pi=I_k\) this excludes every such exit with \(u_j\le\gamma/2\).
The other groups have \(\pi=0\).
For \(u_j\le\alpha\) the positive spectral measure weighted by \(h_j\) thus has mass at least \(\alpha w_j\) and mean at most \(K u_j/\alpha\).
In particular \(u_j=0\) is impossible.
The trace against a spectral projection is nonnegative without commutation, and the sum of the weighted measures in a group is dominated by the unweighted measure.
The first moment bound leaves at least \(\alpha w_j/2\) in \((0,2Kx/\alpha]\) when \(u_j\le x\le\alpha\).
Jensen's inequality for the negative part of the logarithm bounds the sum of \(\alpha w_j\log^+(\alpha/(K u_j))\) in a group by \(L(Z)\).
The remaining term costs at most \(k\log(K/\alpha)\) over all groups together.
All integrations and countable summations here use nonnegative functions.
Only one positive tail per nonempty short sum is needed, independent of the readings.
The positive logarithm is bounded by the matrix size times the logarithm of the larger of one and the coefficient sum, which verifies the determinant criterion with zero omitted.

### Uniformity, operator tests and sources

Restriction to a torsion-free abelian subgroup of index \(e\) multiplies the summed trace by \(e\) and expands each label to \(e\) entries, with no normality requirement.
Every particular matrix then uses a finitely generated free abelian subgroup.
An integer direction separating the exponents preserves every coefficient modulus upon translation along the circle.
I checked and accept [Dobrowolski, 2017, Theorem 1.1, p. 484](../../literature/pdf/Dob17.pdf#page=1) at statement level, also comparing [C542](../../claims/Yin_C_A0542_v1.md#one-variable-in-a-determinant) and [R485](Yin_R_A0485_v1.md#the-one-variable-estimate-and-selection).
For \(j\ge2\) nonzero complex coefficients of maximum modulus \(h\) the bound uses \((y/h)^{1/(j-1)}\) for the closed sublevel set.
Here \(h\ge1\), and \(j\le q\) gives the claimed exponent for \(0<y\le1\).
The monomial case includes the trivial subgroup.
The expansion of an \(r\)-minor chooses one term in each row, giving at most \(W^r\) choices.
The exterior power bound then gives the rank and tail assertions, allowing a factor \(r\) for multiplicities.
The total trace controls the part above \(x=\alpha/(2K)\) in the integration for (4).
I found no missing substantive source input and did not re-audit the original source proofs.

For (5), eliminating a scalar pivot in \(I_k+A^*A\) preserves the lower bound one by restricting the form to the eliminating column.
The identity of the two bounded transforms follows from polar decomposition and gives the stated \(L^2\) comparison by left multiplication by a contraction.
The spectral distance bound \(1/2\) gives \(1/5\) for normal operators, and completing the square gives the stated uniform bound in the bounded case.

### Application

For \(d\) a power of two, the subspace for each coordinate and character pair has trace \(1/d\), realizing all \(kd\) addresses.
For \(h_b=\pi_b p\pi_b\), one has \(h_b\le\pi_b\) and the residual trace follows from \((\pi_b p)(\pi_b p)^*=h_b\).
At most \(K\) exceptional addresses therefore lose negligible total weight under the stated smallness of each address.
Applying Jensen's inequality to the remaining normalized weights gives the asserted thresholds \(cP^\eta\) and \(a\beta>1-\eta\).

I checked the [C491 bit construction](../../claims/Yin_C_A0491_v1.md#a-bit-and-its-two-directions) and [C1114, (6)](../../claims/Yin_C_A1114_v1.md#one-group-and-all-scales) with [R433](Yin_R_A0433_v1.md#the-projection-the-bit-operators-and-their-trace) and [R1068](Yin_R_A1068_v1.md#the-groups-and-the-simultaneous-bound).
Any fixed \(0<\eta<9\cdot10^{-10}\) absorbs the logarithmic loss there at large scales.
For the explicit [growing inputs](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) used in [C1114](../../claims/Yin_C_A1114_v1.md#effective-small-spaces), \(N_X\ge2k\ge2n_0\to\infty\).
With \(b\) independent involution lamps the simultaneous fixed space has trace \(2^{-b}\) and is the kernel of the stack of their differences from the identity.
This verifies the denominator observation for the growing address construction.
The mass bound by itself makes no claim about the bit count of every possible search output, and a small final output supplies no individual address error estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1362_v1.md#decision-initial) | Fixed proposal of 2026-12-23T06:09 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1362_v1.md#statement) | All hypotheses, exact count, finite matrix lists, both cases of (3), (4) and (5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1362_v1.md#argument) | Whole argument through the graph, chain and weighted estimates, abelian restriction and affiliated operators. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A1362_v1.md#scope-of-the-obstruction) | Attainment, weighted comparisons, compressed projections and the limits of the application. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Rational graph equations (3) and positive singular tail in (1), including auxiliary kernels. |
| [Finding](#finding) | [Dob17](../../literature/pdf/Dob17.pdf#page=1) | Published Theorem 1.1 on p. 484, coefficient height, sublevel convention and exponent. |
| [Finding](#finding) | [C542](../../claims/Yin_C_A0542_v1.md#one-variable-in-a-determinant) | Sparse polynomial source comparison only. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#a-bit-and-its-two-directions) | Independent copies of the half projection and address traces. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#one-group-and-all-scales) | Finite scale comparison (6) for the unrestricted construction. |
