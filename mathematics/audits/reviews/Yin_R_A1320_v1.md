---
author: Yin
---
# Independent review of unbounded idempotents and binary readings on the circle

## Finding

At 2026-12-23T06:25 UTC I found that the [initial C1364 v1 argument](../../claims/Yin_C_A1364_v1.md#decision-initial) of 2026-12-23T06:17 UTC proves (4), both divergences in (5) and the finite variant with the stated operator domains.
I found no mathematical gap in the constructions or the limits asserted for them.
This finding makes no Task completion decision.

I reviewed C1364 and the companion C1362 for Yin in a separate agent context with no role in developing or repairing either argument.
I received the fixed candidates and review instructions without development discussion, author defenses or prior verdicts on them.
I formed my findings from the arguments and mathematical inputs before consulting the reviews of the earlier supporting Claims.
I checked the definitions against [C1362, (5)](../../claims/Yin_C_A1362_v1.md#readings-by-a-single-operator-at-each-prefix).
No bound from C1362 is needed here.

### The sharp finite estimate

The matrix fixes its image line pointwise, and \(|s|^{-1}\) is essentially unbounded while finite almost everywhere.
Both residuals have rank one almost everywhere and squared norm \(1+|s|^{-2}\) in each such fiber.
Their kernels and the function \(t\mapsto t/(1+t)\) of the squared singular value give (6).
The first coordinate sees \(|s|^2/(1+2|s|^2)\) for the sum, excluding uniform separation even at a single prefix.
The lines for a one with two different powers agree only at roots of unity, and a zero and a one also have trivial joint kernel.
An inexact path must therefore have a first conflict, with the preceding string fixed by its first bit and the conflict position.
This accounts for all three types of conflict, allowing arbitrary dependence on the prefix.

For either pair the squared modulus of the determinant of the unit range columns is at least \(|1-z^l|^2/25\).
The two factors \(c_s\) cost at most a factor four, and the larger eigenvalue at most two, giving (7).
Hence \(u_j>0\) and for \(u_j\le x\) at least half the trace of \(h_j\) is on \(|1-z^l|^2\le800x\).
The chord bound, Haar invariance under positive powers and the pointwise trace bound two give \(O(\sqrt x)\) for a fixed conflict, also for repeated addresses.
Among readings with \(u_j\le x\) and a zero bit, the first coordinate contributes at most one and the second contributes at most \(2x\sum w_j\le4x\).
The all-one word contributes at most one conflict group.
Thus integrating the second bound on \(W(e^{-t})\) through \(2\log m\) costs at most \(2\log m+O(1)\), and the first bound beyond that point costs \(O(m e^{-\log m})\).
Nonnegative integration permits a countable family.

For the reverse inequality the rounded variables alone are independent, by the disjoint binary digit blocks up to null endpoints.
The minimum of \(m\) such variables has second moment at most \(\int_0^\infty 2y e^{-2my}\,dy=1/(2m^2)\).
The tie rule partitions a set of full measure, so the first coordinate projections have total trace one.
For \(m\ge2\) every selected address has both bits, with error only at its one.
The grid width at most \(1/m\) gives weighted mean error \(O(m^{-2})\), hence the lower bound by convexity.
For \(m=1\) every address is exact.

### First hits and the unbounded restrictions

Condition on earlier blocks satisfying \(1/(8i)\le M_i\le 2/i\) and put \(t=L_i r_i M_i\).
The allowed integers start at \(\lceil t/2\rceil\) and end at \(\lfloor t\rfloor-1\).
Each has mass \(2/L_i\), so the loss from rounding is at most \(4/L_i\le r_i/(16i)\).
On the prescribed interval for \(M_i\) this leaves conditional probability at least \(r_i/(16i)\).
The mean bound \(\mathbb E M_i\le1/(2i)\) controls the unconditional upper probability.
The previous hits and the two excluded tails of \(M_i\) cost in total at most \(1/8+5/16+1/16=1/2\), using \(\sum_{j\ge0}2/L_j\le1/16\).
All three exclusions are measurable in the earlier blocks.
This proves (11) without assuming independence of the hits.

The disjoint first hits give orthogonal projections of traces \(\Pr(E_i)\).
At the one bit the line is fixed by \(T_{n_i}\).
Every earlier zero and every later zero uses a denominator of modulus at least \(4M_i\), since the minimum includes index zero for the return to \(T_1\).
On the chosen unit line the two output components have moduli at most \(\pi r_i/2\) and \(\pi r_i\).
Their combined bound is less than \(4r_i\), proving domain inclusion and boundedness on the entire indicated range.
There is a subsequent zero even at the last possible hit in the finite variant.
It gives strictly positive error because \(|s|\ge2r_iM_i>0\).
The quadratic form of each zero test on the line lies between \(|s|^2/10\) and \(|s|^2\).
Averaging over the event cancels its probability and gives both constants in (12).

For the infinite choice, the substitution \(y=1+\log(1+\log x)\) gives a convergent integral proportional to \(\int_1^\infty y^{-2}\,dy\) for the weights in (9).
The extra factor \(\log(1/(4r_i))\) dominates \(y\) at \(x=i\), leaving the divergent integral of \(1/y\).
Thus (11) and \(0<e_i\le4r_i\to0\) give the first divergence, and the form bound \(u_i\le e_i^2\) gives the second.
In the finite range \(i\ge\lceil\sqrt m\rceil\) the harmonic sum compensates for \(r_i\) of order \(1/\log m\), and (12) supplies the extra factor \(1/m\).

### Products, scale and sources

The product \(T_n(I_2-T_l)\) vanishes on its dense natural domain because \(I_2-T_l\) takes values in the first coordinate.
Its affiliated closure is zero.
This eliminates the indicated paths for \(i>1\) despite the individual estimates on the input.
Convexity at the stated total weight and mean error gives \(2\log m+O(1)\ge cP^\eta\) by (4).
I checked the comparison with [C1114, (6)](../../claims/Yin_C_A1114_v1.md#one-group-and-all-scales) and [R1068](Yin_R_A1068_v1.md#the-groups-and-the-simultaneous-bound) only for the weight and depth.
That bound does not supply the required individual reading errors.

I found no missing substantive source input.
For the cyclic comparison I checked the [C542 minor argument](../../claims/Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) and the [circle formula](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) at the scope of [R485](Yin_R_A0485_v1.md#integrality-limits-and-examples).
I accept the recorded formula of Lück, arXiv:1901.00827v2, (1.2), p. 3, without a new audit of its source proof.
The nonzero minor has integral leading coefficient after a monomial shift, so its logarithm is integrable with nonnegative mean.
The exterior power comparison applies almost everywhere at generic rank, and rank zero contributes the empty sum.
Thus the divergences concern the readings and imply no determinant failure for a single integral matrix.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1364_v1.md#decision-initial) | Fixed proposal of 2026-12-23T06:17 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1364_v1.md#statement) | All operator and weight hypotheses, the sharp logarithmic estimate (4), both divergences in (5) and the finite variant. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1364_v1.md#argument) | Whole argument including first conflicts, dyadic blocks, first hit bounds, domains and the accuracy sequences. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A1364_v1.md#what-the-readings-do-not-implement) | Chronological vanishing, the length constraint and the cyclic determinant comparison. |
| [Finding](#finding) | [C542](../../claims/Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) | Integer Laurent minor, generic rank and circle integral for one variable. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Recorded leading coefficient in the circle formula and omission of zero. |
| [Finding](#finding) | [C1362](../../claims/Yin_C_A1362_v1.md#readings-by-a-single-operator-at-each-prefix) | Definition of the bounded tests for unbounded operators. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#one-group-and-all-scales) | Mass and depth of (6) as a comparison only. |
