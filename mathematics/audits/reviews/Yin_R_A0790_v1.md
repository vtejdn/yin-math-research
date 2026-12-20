---
author: Yin
---

# Independent review of the two windows for ascending extensions

## Finding

At 2026-12-20T01:51 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A0836_v1.md#statement) and [argument](../../claims/Yin_C_A0836_v1.md#argument) of C836 v1 as registered in the [initial decision](../../claims/Yin_C_A0836_v1.md#decision-initial) of 2026-12-20T01:44 UTC.
I had no role in proof development and received the claim, its mathematical inputs, the applicable rules and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I used prior findings only on the two established input claims and saw no prior verdict on C836, development discussion or author defense.
After checking the argument I checked the added Hansen and Pedersen attribution against the original statement and reread the claim.

The argument establishes all four parts, including (1)–(12), at the stated quantifiers.
It gives inclusion and ascending extension results for Axiom (A6).
It leaves amalgamations and the wider Task completion criteria outside this finding.

### Inclusions and the natural extension

Restriction to the smaller cyclic subspace is faithful because the common trace vector separates the larger von Neumann algebra.
Normality then preserves spectral projections, including the spectral projection at zero of each modulus.
In the product estimate the extra restriction on the second factor has codimension bounded by the trace of the discarded range of the first factor, by applying polar decomposition to the map into that range.
This justifies passage from bounded cuts to affiliated products, and the support and polar factors give the relative inverses.
The tensor-square inclusion over \(\mathbb C\) respects multiplication, hence restricts to the universal differentials.

For a pulled-back rank the full pivots map to units in the target localization.
The bordered matrix and the pivot have identical ranks before and after applying the inclusion.
Thus the inverse image of the rank-zero ideal is precisely the smaller ideal, giving injectivity on the rational stalks.
I checked the fraction calculation of [C814](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units) and used [R767](Yin_R_A0767_v1.md#finding) for its unchanged localization input, including Li21, arXiv v2, Theorems 2.4 and 8.4 at statement and applicability depth.
This part of C814 applies to every unital ranked ring.
Conjugacy of the diagonal matrix units and equivalence of their block sum to \(I_2\oplus0\) force both ranks to be \(1/2\), excluding extension of a coordinate evaluation.

The conjugates \(u^{-m}Bu^m\) satisfy the direct limit identifications, and the inverse shift on the limit advances the stage by one.
Faithfulness gives injectivity of \(\alpha\) and norm preservation at every stage.
The zero-degree functional is tracial by invariance under the shift, and orthogonality of heights gives faithfulness by the sum of squared coefficient norms in \(L^2\).
Conjugation reduces its vanishing condition on every stage to the one on \(B\).
For an abstract invariant rank, passage to a later stage preserves all matrix values, and every competing extension is forced by conjugation to have that same invariant restriction.
I checked [C679](../../claims/Yin_C_A0679_v1.md#decision-reviewed-greatest-extension) with [R630](Yin_R_A0630_v1.md#finding) for greatest extension, pullback, affinity and continuity at this automorphism.
In its [cyclic calculation](../../claims/Yin_C_A0679_v1.md#further-consequences), the coefficient at degree \(j\) in \(u^iM\) is \(\beta^i C_{j-i}\), agreeing with the [truncation convention](../literature/JZLA20/Yin_U001.md#natural-extensions).
Deleting the final \(d\) blocks of columns costs at most \(dq\) in rank.
The formula therefore gives (1) on the original ring, with no discreteness assumption.

### The two increments

Left multiplication from height \(s\) to \(h\) has entry \(\beta^{-h} C_{h-s}\).
For \(s=-d-j\) the possible outputs are exactly within the stated full window, and the last \(n\) block rows give \(\alpha^d T_n\).
This also matches the [group calculation](../../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-inner-rank-and-integer-dimension-embeddings) after reversing both orders and translating.
For any finite family one common stage shift suffices.
The power map on the Haar generator preserves the trace and needs no inverse on \(B\).

The trace derivative along the unitriangular congruence vanishes because its logarithmic derivative is strictly triangular.
In the row Schur complement for \(T_n\), appending zero preserves the old objective, so the supremum increases.
In the input Gram compression for \(W_n\), the shorter block is a trace-preserving translate, and appending a free coordinate decreases the infimum for fixed first coordinate.
Finite propagation bounds the number of exceptional sites for each polynomial independently of \(n\).
The common norm bound then gives convergence for every fixed regularization, so the monotone increments have the indicated limits.

The Schur complement bounds the inverse of a compression by the compression of the inverse.
Integration gives the required direction for the logarithm.
For attribution I checked [Hansen and Pedersen, arXiv v1, Theorem 2.1(ii), p. 3](../../literature/pdf/HP03--arxiv-v1.pdf#page=3) on arbitrary Hilbert spaces, beyond the finite-dimensional use in the [source unit](../literature/HP03/Yin_U001.md#hp03-u001).
Its unital pair \(\pi,I-\pi\), inputs \(X,I\) and function \(-\log\) give the same inequality in the \(\pi\) corner.
The local integral proof suffices and I did not audit the original theorem's proof.
Extending \(W_nW_n^*\) by zero gives \(M\pi_{\rm in}M^*\le MM^*\).
The remaining \(d\) diagonal traces of the full logarithm each equal \(2G_\epsilon(M)\).
This proves the upper gap in (2), and restriction of rows gives the lower gap.
The decreasing nonnegative increment gap is bounded by its average.
Taking the leading logarithmic coefficient at fixed \(n\) preserves the bounds, identifying the tracial rank with the greatest extension.
The shift \(u^d\) loses exactly \(\min(n,d)\) sites, with equality of the windows at \(d=0\).

### Omitted logarithms and sharpness

For (3) we have \(r(T_n)\log\epsilon\ge nr\log\epsilon\) when \(0<\epsilon\le1\), so each trial bounds \(P(M)\) from above.
Fixing \(\epsilon\) before taking the upper limit in \(n\) proves both infimum formulas and the increment variant even when \(P(M)=-\infty\).
In (4) the error is \(O((1+|\log\epsilon|)/n)\) for \(0<\epsilon\le1\).
Weak convergence together with convergence of zero masses gives convergence of the capped positive-spectrum integrals.
Their exact excess over the uncapped values proves (5) for finite \(P(M)\), and the fixed-cap upper bound handles \(P(M)=-\infty\).

In (6) the rank equality persists and cancels all subsequent residues.
The finite starting value permits subtraction, and for finite \(P(M)\) the resulting finite increments decrease to the limit of their averages.
Injectivity saturates the input width from the first site.
In (7) the preceding regularized positive integral only needs a uniform upper bound for the finiteness conclusion.
These agree with the rank and transfer conventions of [C509](../../claims/Yin_C_A0509_v1.md#statement).
On a common rank grid it is the difference of the two increments that belongs to \(D^{-1}\mathbb Z\) before knowing \(r\).
For \(n>Ddr\) this difference is strictly below \(1/D\), so both equal \(r\).
For the zero matrix the rank, \(G_\epsilon\) and the omitted logarithm all vanish.

In (8) the traced products of projections define positive measures by cyclicity.
The support-weighted measure vanishes at zero by positivity of the Gram operator and has mass \(nr\) by normality of the diagonal traces.
On summing the bands the error is \((1+\eta)r(W_n)-nr\), and the left integral is \(2nP(M)\).
Bounded positive logarithms permit the sum even with an infinite negative part.
Taking the square root halves the error, and the resulting submeasure is admissible for \(L_{nr}\).
Columns \(d,\ldots,n-1\) of \(T_n\) give \(W_{n-d}\), so output Gram order gives the second lower bound in (9).
Removing a further \(o(n)\) mass costs at most \(o(n)\) in positive logarithms, while each fixed cap gives the upper limit.
The suggested rank-based choices follow from (2).

For fixed \(c>0\) and \(r>0\), splitting a threshold atom realizes \(k_n\) for large \(n\).
Positive subsequential limits of the threshold give the corresponding capped integral.
At a threshold tending to zero the mass of \((0,\sqrt{h_n}]\) is \(o(n)\), so replacing the positive-part logarithm by \(G_{h_n}\) costs \(o(n)\).
Choosing \(N\) after \(c\) gives \(k_n\le(n-N)r+r(W_N)-c/2\).
The negative sign of \(\log h_n\) then leaves a lower-bound term asymptotic to \((c/2)\log(1/h_n)\), even if the fixed section has divergent omitted logarithm.
This establishes the fixed deletion with no uniform rate assumption on the threshold.

For \(u^d-a\) the full spectrum of the modulus is bounded below by \(1-a\) and the convergent logarithm series has zero mean.
Each of the \(d\) chains leaves a singular value at most \(a^{\lfloor n/d\rfloor}\).
After the central scaling the mass at these values is at least \(dr\), and deleting less leaves a strict normalized loss in addition to the integral away from zero.
For \(d=1\) and \(a>e^{-c}\) the bound on \(\epsilon_n\|T_n^{-1}\|\) tends to zero on the designated subsequence, preserving the loss \(\log a\).
In the coisometric row example distinct output rows use disjoint scalar columns.
The boundary factor \(e^{-1/x}\) has divergent negative logarithm.
For each prescribed vanishing deletion the disjoint sets fit in total measure \(1/2\), and more than \(2^{-j-2}\) mass survives at the indicated value at \(n_j\).
This costs at least \(n_j\), with no positive logarithm to offset it.
Writing \(b_j\) for that value, the coefficient \(b-b_j\) has rank \(1-2^{-j-1}\), precluding a common denominator.

### Joint graph projections and normal directions

For each fixed polynomial matrix the full-output kernel and range projections are dominated by the corresponding compressions of the global projections.
The two rank bounds differ by at most \(w r(D)\), and the same-height restriction and polynomial evaluation cost bounded rank at the ends.
This yields the zero-atom convergence needed in the joint \(L^2\) approximation of kernel projections.
In (11) the witnesses give \(Zy=ZZ^\dagger x\) and \(y\in\operatorname{im}Z^*\), hence \(y=Z^\dagger x\), and conversely these witnesses exist by the support identities.
They are equations on affiliated columns, avoiding any common domain assumption.
The projected solution module is the column image of \(\binom{I}{Y}\), whose first coordinate gives a left inverse.
Its exact rank at every size permits the second projection approximation, applied to the adjoint of \(J\pi_{\ker D}\).
The graph corner \((I+Y^*Y)^{-1}\) then gives the upper counts at positive continuity points.

Each boundary meets at most \(d_i^-+d_i^+\) block rows and as many columns, so overlaps between cuts do not increase the sum of the bounds.
Expanding the three relative-inverse terms gives cancellation using the initial and final projections.
Restricting the difference to either kernel gives the common kernel as its null space there.
These facts justify the factors three and two under arbitrary finite nesting.
The spectral intersection argument works on the stated bounded cuts before sending \(K\) to infinity.
Passing to long multiples and then using right continuity proves (10) at every threshold including zero.
The negative logarithmic layers subtract the zero atom and hence incur twice the positive-layer error.
Sublinear caps recover the two integrals separately even for nonmonotone schedules.

For the normal map the two kernel factors and the middle factor give \(5b\).
After the triangular operations the range of \(C\) is orthogonal to the range of \(A\), and its initial space lies in \(\ker A\).
Thus the rank discrepancy is the difference of two deficits in \([0,2b]\).
Integrating the counts up to \(\|B\|\) gives the claimed \(G_1\) bound.
For (12) the two dilation ranks cost \(2b\) each per cut, and the scaled resolvent is contractive.
The product difference has norm at most \(2\|B\|\), with the factor \(1/2\) outside the trace from the two diagonal blocks.
The long-window passage uses fixed \(\epsilon\), leaving the bound \(4b\|B\|/n\) independent of \(\epsilon\).
At the normal limit the bound \(1+\|B\|\) permits strong convergence of the inverses and dominated trace integration.
The kernel corner contributes \(\tfrac14\mathrm t\log(I+(KD_BK)^2)=G_1(C)\) by the matching positive spectra of \(C^*C\) and \(CC^*\).
This agrees with [C832](../../claims/Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale) and establishes the unrestricted simultaneous limit even at divergent \(P(A)\).

I found no unresolved proof input or source attribution at the inspected uses.
The group and normal comparisons supply context for arguments checked directly here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0836_v1.md#statement) | All four parts, the canonical trace, coefficient rank hypotheses, truncation choices, examples and simultaneous quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0836_v1.md#argument) | Complete proof of (1)–(12), including the inclusion maps, rank comparisons, both window estimates, extended logarithms, relative inverses and normal limit. |
| [Finding](#finding) | [C679](../../claims/Yin_C_A0679_v1.md#decision-reviewed-greatest-extension) | Greatest extension for the direct-limit automorphism, cyclic matrix formula, naturality, affinity and continuity. |
| [Finding](#finding) | [C814](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Localization at full pivots, fraction ranks and the faithful quotient for pulled-back ranks. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Group interval and finite increment comparison. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Comparison with its first normal limit under the summed matrix trace. |
| [Finding](#finding) | [HP03](../../literature/pdf/HP03--arxiv-v1.pdf#page=3) | Theorem 2.1(ii), equation (5) as attribution for logarithmic compression. |
