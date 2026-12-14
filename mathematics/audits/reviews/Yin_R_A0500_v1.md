---
author: Yin
---
# Independent review of central element orders for nested Kazhdan subgroups

## Finding

Reviewed at 2026-12-14T04:06 UTC for Yin.
I independently reviewed the entire [open candidate C556 v1](../../claims/Yin_C_A0556_v1.md#decision-initial) of 2026-12-14T03:59 UTC, unfiltered Git blob `97788031a59148662a5d6c0ad24c5d99a6c4d21c`.
I worked in a separate agent context and took no part in developing the proof.
I received the candidate locator and hash, the scope and the necessary input references without the proposers' dialogue or defenses.
I formed my findings from the candidate, the mathematical passages of C553 and the original source editions before consulting the selected decision of C553, [R496](Yin_R_A0496_v1.md#finding) or an example review.
I relied on no prior verdict.

**Verdict.** The proof establishes all the stated rules on a common subsequence of any one sofic approximation of the indicated finitely generated subgroup.
For inclusion it gives divisibility and equality of the exponents of two at the same vertex.
For conjugation it gives equality of the full orders at the corresponding vertices.
The lower bound in (3) holds separately for each test on these models.

### Component groups and uniform estimates

Multiplicativity at the identity and at inverse pairs identifies the permutations for identity and inverse words up to vanishing Hamming error.
Testing the quotient of two fixed words then gives the claimed agreement or separation.
This passes to every listed subgroup and survives the finite sums of edit errors along the words.
[AT26, Definitions 2.1–2.2 and Theorem 2.5](../../literature/pdf/AT26.pdf#page=3) give the free group convention, the directed boundary count and the edits on the original sets.
Singletons satisfy the boundary inequality, and the finitely many positive expansion constants have a positive minimum whenever any edits are needed.

The sum of the relative errors for the fixed tests has vanishing mean with vertex weights in each decomposition.
The square root threshold in C556 therefore discards vanishing weight before applying [BJ26, Lemma 2.1](../../literature/pdf/BJ26.pdf#page=4).
I checked the scale choice also in [AT26, Lemmas 3.2 and 3.4 and Proposition 3.3](../../literature/pdf/AT26.pdf#page=7).
For successive tolerances \(a_r\rightarrow0\), the local ball conditions can be imposed at indices large enough that \(\delta_n\le a_r^2\).
The repair threshold eventually exceeds \(2a_r\), and on one component the defect bounds both missing fractions.
Successive subsequences for the finite list preserve all earlier estimates without requiring identical repair scales.

The failures of a composition occur among failures of the inner map and preimages of failures of the outer map.
Injectivity thus makes factor \(2\) sufficient.
Inversion of a full permutation preserves the defect by changing variables.
For each fixed product, successive repairs cost at most the sum of their agreement errors.
Consequently the four-fifths criterion gives the center identities and distinguishes each positive power below a fixed order \(u\) from the identity, while the power \(u\) represents the identity.
This includes \(u=1\).
For a nonzero signed power \(a\), the least positive \(b\) with \(m\mid ab\) is \(m/\gcd(m,|a|)\).
The least common multiple kills a commuting sum.
At a unique positive maximum \(p\), the product of the odd parts times \(2^{p-1}\) annihilates all other terms and leaves a term of order two.
If the maximum is zero the sum has odd order.

For (4), a successful test for a partial map remains successful after completion.
Agreement of the raw product with its repair and of the repair with the chosen output costs at most \(2\eta_n\) together, uniformly in the indices.
For a nonidentity class at most \(\eta_n\) of the points already agree with the identity and at most \(\varepsilon_n\) more can be added by completion.
An identity class already fixes a fraction at least \(1-\eta_n\).
The conventions at \(0,1\) are compatible even for order one since \(M\ge2\), and the trivial choices on discarded components satisfy (4) exactly.

### Inclusion and the choice of shifts

Each smaller generator is close to a fixed word preserving every larger component \(C\).
Commuting past the letters and paying twice the generator replacement error proves (5) uniformly in \(i\).
Each directed edge between distinct colors in (6) costs a replacement error.
Summing the boundary inequalities for the colors other than a largest one controls the exceptional weight without requiring an injective assignment \(D\mapsto C_D\).

The means of \(b_D,c_D,q_D(1)\) vanish by (4), (5) and comparison of \(P_{i+1}\) with \(P_iP_1\) and then \(P_iQ_1\).
One can discard a single family of vanishing weight to make all three uniformly small.
For each remaining \(D\), independence of \(i,i+h\) bounds the mean absolute deviation of \(r_{D,i}(s)\) by the mean absolute difference between the two samples.
Left multiplication by \(P_h\) preserves distances into the full vertex set, and \(Q_s\) permutes \(D\).
Thus both error terms in (8) average to \(b_D\), even if \(P_iD\ne D\).
An edge leaving the agreement set forces a failed commutation test for at least one map.
For \(P_iQ_s\) the test for \(P_i\) is at \(Q_sv\), uniform in \(D\).
Since \(u\mapsto\min(u,1-u)\) is \(1\)-Lipschitz, the resulting uniform bound is
\[
 \min(q_D(s),1-q_D(s))\le \alpha_D
 :=2b_D+(2c_D+\varepsilon_n)/\kappa .
\]
The triangle inequality through \(P_{i+s}Q_t\) and \(P_iQ_sQ_t\) adds at most \(2\eta_n\) to subadditivity.
Once \(2\alpha_D+2\eta_n<1/2\), the shifts with \(q_D(s)<1/2\) are closed under addition.
They contain \(1\) since \(q_D(1)\) tends uniformly to zero on the chosen components.
They exhaust the cyclic group, proving (7) for arbitrary periods.

For a choice \(s_C\) on each larger component, replace the shift by \(s_{C_D}\) on \(D\) at the cost in (6) to use (7).
For the product \(P_iP_{s_C}\) the original choice is constant on \(C\), so (4) applies there.
After cancellation of the injective \(P_i\), the two permutations being compared use shifts constant on their respective components.
Their fixed point indicators therefore differ with vanishing probability, and (4) converts each to the corresponding divisibility indicator with vanishing error.
Restoring the original shift on the smaller side costs at most (6) again.
This proves (9) without summing errors over the possible orders.

The first choice \(s_C:=m_C\bmod M\) gives \(m_D\mid m_C\) since \(m_D\mid M\).
For even \(m_C\), a divisor of \(m_C\) divides \(m_C/2\) exactly when its exponent of two is smaller.
The second choice \(s_C:=m_C/2\bmod M\) on the even components excludes that event up to vanishing weight.
Odd \(m_C\) already forces both exponents to vanish.
For finite \(\Theta\), the order of \(z\) is finite, so the fixed order tests give equality of the orders themselves.
An element central in each larger subgroup is central in the indicated common subgroup containing it, so (1) applies to each inclusion.

Pulling the second decomposition back by \(\tau_g^{-1}\) preserves all its estimates.
The first powers agree up to vanishing error, and the conjugacy of subgroups gives the fixed generator words in both directions.
Applying the comparison twice yields both divisibilities at the same point after pullback.
Finite conjugate subgroups give order equality by isomorphism.
Since \(\tau_gv\) is uniform, the inclusion tests at \(v\) and \(\tau_gv\) give the asserted transport between the two larger centers.
There are only finitely many exceptional sets to discard.

### Odd orders and the commutator

I checked the [odd root comparison](../../claims/Yin_C_A0553_v1.md#odd-roots-for-two-approximate-actions) and [even mass argument](../../claims/Yin_C_A0553_v1.md#a-lower-bound-for-the-mass-of-components-where-the-central-class-has-even-order) in C553 v1, unfiltered Git blob `a4d4b7653bb6535bb8b5f4a1d6dd5a4456baa508`.
For each index, the forward and inverse largest color choices give a partial injection between components with vanishing error by expansion in both directions.
For fixed \(v,s\) in C553, the disagreement indicator for \(w_v(i+s),w_v(i)\) is unchanged by translation by \(h\) whenever both matching equations (6) hold.
The two failures cost at most \(2e_v\) in probability, giving \(2r_v(s)(1-r_v(s))\le2e_v\) by independence of \(i,i+h\).
Matching at \(v,P_2v\) and the product estimate make the mean of \(r_v(2)\) vanish.
Off a set of vanishing weight the shifts with \(r_v(s)<1/2\) thus contain \(2\) and exhaust the odd cyclic group by subadditivity.
Injectivity in the comparison with \(w_v(h)\) then bounds the probability of leaving \(D(v)\) by \(e_v+f_v+\mathbb E_i r_v(i)\).

Completing the restrictions within components consequently changes the maps by vanishing mean distance.
The global product and commutation errors still have vanishing means by bi-invariance and bounded generator count.
The same comparison for the increments at \(1,2\) gives (8) of C553 before restriction to good components.
Inside them, the exact increment identity gives subadditivity, and cancellation of the common right factor in (10) bounds the mean change of each increment under translation by twice the mean product error.
Each increment has mean commutation error at most twice that of its family since both factors preserve the component.
Applying expansion to the agreement set gives the uniform dichotomy again.
Either the squares disagree almost everywhere on the component or the shifts with mean increment distance below \(1/2\) contain \(2\), hence \(1\), and the first powers agree almost everywhere.
This proves (5) of C553 independently of its coloring hypotheses.

For infinite \(\Theta\), put \(X:=\tau_x\) and use the odd multiple on \(O\), taking \(3\) if \(O\) is empty.
Conjugating the family by \(X^{-1}\) adds at most \(2d(Xt,tX)\) to each generator commutation error.
The edited \(\Theta\)-word for \(j^2\) preserves each smaller component and almost commutes with \(X\).
It agrees up to vanishing global error with the first family's square on \(O\) and the conjugate square on \(X^{-1}O\).
Each square is the identity off its respective set, verifying the component condition for both families.
On the intersection the odd root comparison forces agreement of the first powers up to vanishing error, whereas sofic separation of \(xj,jx\) bounds all such agreement there by \(o(|V_n|)\).
Discarded components change the zero set by vanishing weight.
Inclusion-exclusion for this set and its inverse image gives (3).
For finite \(\Theta\), the order of \(j\) is finite and must be even since otherwise \(j\in\langle j^2\rangle\) would commute with \(x\).
The fixed order rule suffices in this case.

### Source completeness and limits

I found no missing substantive source input.
I accept Alekseev and Thom, arXiv:2608.05362v1, Theorem 2.5 and Burton and Juschenko, arXiv:2612.02968v1, Lemma 2.1 at the applications above.
I inspected the scale, multiplication and completion estimates in AT26 without independently proving the underlying decomposition or repair theorem.
The normalizer precedent in C553 uses the injective pullback of [BJ26, Lemma 2.2](../../literature/pdf/BJ26.pdf#page=5), which preserves full orders.
The argument for (2) in C556 needs only the two comparisons above.
I leave full order equality for arbitrary proper inclusions undecided.
This review covers C556 alone and establishes no kernel dimension or determinant bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0556_v1.md#decision-initial) | Open decision of 2026-12-14T03:59 UTC and its precise inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0556_v1.md#statement) | All finite lists, simultaneous center rules, (1)–(2) and the separate bounds (3) on the same models. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0556_v1.md#argument) | Whole proof including (4)–(9), varying shifts, both directions under conjugation, finite cases and the commutator test. |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=4) | ArXiv v1, Definitions 2.1–2.2 and Theorem 2.5, pp. 3–4, for each restricted approximation. |
| [Finding](#finding) | [Component estimates](../../literature/pdf/AT26.pdf#page=7) | AT26 v1, pp. 6–12, partial maps, scale choice and multiplication underlying BJ26, and Proposition 4.5(a)–(b), p. 14, for comparison with completion in (4). |
| [Finding](#finding) | [BJ26](../../literature/pdf/BJ26.pdf#page=4) | ArXiv v1, Lemma 2.1, p. 4, with factor two, agreement, repair, finite group and product. |
| [Finding](#finding) | [C553](../../claims/Yin_C_A0553_v1.md#decision-reviewed-odd-comparison) | Selected input for (3) only, specifically the comparison (4)–(10) and the implication (12). |
| [Finding](#finding) | [Odd roots](../../claims/Yin_C_A0553_v1.md#odd-roots-for-two-approximate-actions) | Component matching, odd cyclic shifts and comparison of increments proving (5). |
| [Finding](#finding) | [Even mass](../../claims/Yin_C_A0553_v1.md#a-lower-bound-for-the-mass-of-components-where-the-central-class-has-even-order) | Hypotheses needed for (12) and both cases for the smaller subgroup. |
| [Finding](#finding) | [Normalizer precedent](../../literature/pdf/BJ26.pdf#page=5) | BJ26 v1, Lemma 2.2, pp. 5–6, source for the historical comparison with C553 only. |
