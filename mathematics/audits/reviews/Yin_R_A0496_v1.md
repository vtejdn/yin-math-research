---
author: Yin
---
# Independent review of odd roots on expanding components and recovery of local colorings

## Finding

Reviewed at 2026-12-14T03:30 UTC for Yin.
I independently checked the entire [open candidate C553](../../claims/Yin_C_A0553_v1.md#decision-initial) of 2026-12-14T03:23 UTC, unfiltered Git blob `c474c6aacb1eb98d9a787f9c0b7b2fc6e52f28cd`.
I was a separate agent outside proof development and received the candidate locator and hash, the review scope and the applicable instructions without the proposers' dialogue or defenses.
I formed my findings from the candidate, the relevant mathematical sections of C492, the source passages and the original question before reading the assessment of C492 and the [earlier review of the extraction](Yin_R_A0434_v1.md#recovering-the-colors).
I relied on no prior proof verdict.

**Verdict.** The hypotheses in (1)–(2) with the stated subgroup, centrality, normalization and relator conditions imply (3) for every positive tolerance.
In particular, the comparison (5) holds uniformly for sequences of odd periods with no size restriction, and (12) supplies enough vertices to recover the coloring.
This establishes the conditional implication in C553.
It supplies neither an example of a group satisfying the hypotheses nor a determinant conclusion for [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### Odd periods and the component of a point

In (4), for a fixed \(h\) an edge crossing the colors \(D(P_hv)\) is a commutation failure.
Summing the directed boundaries of the classes other than a largest class in each \(D\) costs at most the total number of failures.
The same bound for \(P_h^{-1}\) follows by bi-invariance of Hamming distance.
Evaluating the reverse choice at \(P_hv\) preserves the uniform law, so mutual choices give a partial injection with uniform error in \(h\).
This is the two-sided matching estimate also used in [AT26, Lemma 4.4](../../literature/pdf/AT26.pdf#page=12).

The mean of \(f_v\) is bounded by the matching error.
For \(e_v\) one adds the product error in (4) to the matching error at the uniform point \(P_iv\).
For fixed \(v,s\) let \(I(i)\) indicate \(w_v(i+s)\ne w_v(i)\).
Simultaneous success in (6) at \(i,i+s\) gives \(I(i+h)=I(i)\) in both directions by injectivity.
The two tests have the same failure probability \(e_v\) since \(i+s\) is uniform and independent of \(h\).
The bijection \((i,h)\mapsto(i,i+h)\) gives the left side of (7) exactly.
Matching \(P_i\) at \(v,P_2v\) and testing \(P_{i+2}=P_iP_2\) costs \(o(1)\) on average, so \(\mathbb E_v r_v(2)=o(1)\).
Here \(P_2v\) is uniform even though its component usually equals that of \(v\).

Taking \(t_n\) to be the square root of the mean of \(e_v+f_v+r_v(2)\) bounds this sum by \(t_n\) off a set of mass at most \(t_n\).
There (7) gives \(\min(r_v(s),1-r_v(s))\le 2t_n\) for every \(s\).
The shifts below \(1/2\) contain zero and are closed under addition once \(4t_n<1/2\), hence form a subgroup by finiteness.
They include \(2\) and therefore exhaust the odd cyclic group.
To identify the common component, compare (6) with the test defining \(f_v\).
If \(w_v(i)\ne D(v)\), successful tests force \(w_v(i+h)\ne w_v(h)\), whose probability over \(h\) for fixed \(i\) is \(r_v(i)\).
Thus the exceptional mass for the original component tends to zero after averaging.
This argument uses a single exceptional set of vertices for all shifts.

### Comparing the two families inside each component

Completion changes \(P_i\) exactly on the points sent outside their own component.
Consequently \(a_F=\mathbb E_i d(F_i,P_i)=o(1)\), and likewise for \(G\).
With weights \(|D|/|V|\), the mean product defect is at most the original uniform defect plus \(3a_F\), and the mean commutation defect increases by at most \(2|T|a_F\).
The product test permits both orders since the index group is abelian.
For (8), right multiplication by \(F_i\) reduces the comparison to \(F_{k+i}\) and \(P_kF_i\), costing at most \(2a_F\) beyond the original product error on average.
All these estimates use the global distance before restriction.
Even when \(P_k\) moves points between components, the restricted distances to \(P_k\) still average to their global values.

After discarding components of vanishing weight for these finitely many errors, the increments preserve \(D\), so the triangle inequality and bi-invariance on \(D\) give (9).
In (10) the right factors \(F_h\) cancel, and translation of \(i\) leaves the mean defect unchanged for each \(s\).
For \(z_i\) as in C553, the function \(z\mapsto\min(z,1-z)\) is \(1\)-Lipschitz.
An edge leaving the agreement set of \(U_{s,i},V_{s,i}\) contributes to at least one of their commutation defects.
Each increment has mean commutation defect at most twice that of its family by the product and inverse inequalities on \(D\).
Using independent \(i,i+h\) to control the mean absolute deviation of \(z_i\), and expansion on the agreement set for each \(i\), gives
\[
 \min(q_D(s),1-q_D(s))
 \le 2b_D(F)+2b_D(G)+2\kappa^{-1}\big(c_D(F)+c_D(G)\big).
\]
The right side tends to zero uniformly in the retained \(D\) and all \(s\).
Thus the shifts below \(1/2\) again form a subgroup.
If it contains \(2\), (8) gives \(d_D(P_1,Q_1)=o(1)\).
Otherwise \(1-d_D(P_2,Q_2)=o(1)\).
Either bounds the local probability in (5), and weighting proves (5) including singleton components.
Neither comparison accumulates an error proportional to the period.

### Approximation, repair and transport

If there are no patterns then \(b_0\cdot a=a+j\) forces \(j=0\) in additive notation.
If \(\Delta\) is finite then each \(a_\alpha\) has odd order since doubling preserves its order.
Commutativity gives odd order for \(a\), its conjugate \(a+j\) and their difference \(j\).
In either case \(j\in\langle j^2\rangle\le\Theta\), contrary to (1).

The finitely generated subgroup containing all the data admits the approximation of [JZ19, §1.3, p. 469](../../literature/pdf/JZ19.pdf#page=6).
The left action of a free word \(w\) sends \(v\) to \(v\cdot w^{-1}\) in that convention.
Testing the quotient of two fixed words gives the required equality or separation estimate.
Choosing fixed words for generators of either subgroup therefore gives a sofic approximation on the same sets.
I checked the directed boundary convention and the edits on the original vertex sets in [AT26, Definitions 2.1–2.2 and Theorem 2.5](../../literature/pdf/AT26.pdf#page=3).
The two applications may use different positive expansion constants.
A fixed word changes on at most the sum of the edit errors along it, since each intermediate permutation preserves counting measure.

For a normalizer, crossing the colors \(C(\tau v)\) forces a failure of a fixed conjugation test.
The two majority choices bound the two sides of the symmetric differences separately.
Mutual matching is injective, so these losses sum to \(o(|V_n|)\), and discarding a target family of vanishing weight loses only vanishing source weight.
Vertex-weighted averaging controls the relative losses and all finitely many central identities and conjugations by a common \(\delta_n\rightarrow0\) before choosing the repair scale.
In particular the number of tested words here is independent of every later cyclic period.

[BJ26, Lemma 2.1](../../literature/pdf/BJ26.pdf#page=4) allows an arbitrary fixed repair factor, with \(\delta_n=o(\varepsilon_n)\) on one subsequence.
The defect counts undefined entries as failures and bounds both missing fractions on a single component.
I checked the scale choice also against [AT26, Proposition 3.3, Lemma 3.4 and Lemma 4.2](../../literature/pdf/AT26.pdf#page=7).
For prescribed decreasing tolerances \(a_r\rightarrow0\) one can choose successive indices with \(\delta_n\le a_r^2\) and the required local ball tests at scale \(a_r\) on components of weight tending to one.
The fixed factor times \(a_r\) is eventually below the repair threshold.
Agreement and repair bounds then hold for every allowed pair on each retained component.
The central word defects are \(O(\delta_n)\), and each fixed product or commutation test survives repair by agreement on more than four fifths of that component.

For [BJ26, Lemma 2.2](../../literature/pdf/BJ26.pdf#page=5), the pullback is from \(C'\) to \(C\).
Commuting past the letters of the conjugate words costs at most \(\varepsilon_n|C'|\sum_t |w_t|\) failures.
Overlap losses and conjugation tests add \(O(\delta_n|C|)\) since at each occurrence a partial injection has at most one preimage per exceptional point.
The size ratio tends uniformly to one, so one factor strictly above all the length sums and \(2\) suffices.
Restriction and repair change agreement fractions by \(o(1)\), preserving the distinction between equal and distinct classes.
A composition incurs only the additional loss from intermediate points outside the overlap before repair.
This verifies the injective homomorphism on each retained pair, with \((h\cdot z)_{C'}\) sent to \(z_C\).
It yields the direction of (11) for the full finite list, independently of any order restriction on \(j\).

### Even orders and the commutator

For finite \(\Theta\), \(j^2\) has finite order and the order \(u\) of \(j\) must be even by (1).
All powers through \(u\) have defect \(O(u\delta_n)\), so the group multiplication rule identifies their classes with the powers of \(j_C\).
The identity test at \(u\) and the movement tests below \(u\) give order exactly \(u\) on the retained components.

For infinite \(\Theta\), the common odd multiple exists at each index because the list of components is finite, and one may use \(3\) for the empty list.
On \(O\), each class \(j_C^i\) has an allowed representative, with the identity and \(J\) available at \(0,1\).
An arbitrary permutation extension preserves every successful commutation test.
The repaired product and the chosen output agree except on at most an \(\eta_n\) fraction, and the repair itself costs at most another \(\eta_n\).
Agreement of the partial composition with the output requires both factors to be defined there, so their extensions preserve it.
Thus \(2\eta_n\) bounds every product error at once, as in the completion estimate of [AT26, Proposition 4.5(a)–(b)](../../literature/pdf/AT26.pdf#page=14).

Each \(t\in T\) is close to a fixed edited \(\Delta\)-word, giving vanishing commutation error with \(P_i\) uniformly in \(i\).
Conjugation by \(X\) preserves the product estimates and adds at most \(2d(Xt,tX)\) to each commutation bound.
The word \(B\) for \(j^2\) in the edited \(\Theta\)-generators preserves every \(D\) and is close to both \(J^2\) and \(X^{-1}BX\).
The product estimate at \(i=h=1\) compares \(P_2\) to \(P_1^2\), which equals \(J^2\) on the \(J\)-invariant set \(O\).
Thus \(P_2,Q_2\) agree with \(B\) up to vanishing global error on \(O\) and \(X^{-1}O\), respectively, and equal the identity off their respective sets.
This verifies (4) without nesting the two decompositions.
On the intersection, (5) forces agreement of \(J\) and \(X^{-1}JX\) up to \(o(|V_n|)\) points.
Sofic separation by (1) bounds their entire agreement set by \(o(|V_n|)\).
Since \(|X^{-1}O|=|O|\), inclusion-exclusion and the vanishing discarded mass prove (12).

### Varying thresholds and the restricted coloring

In (11), take \(h=d_\alpha^{-1}\) and \(z=2a_\alpha\).
The resulting exponent at the image is \(\max(p_\alpha-1,0)\), while \(q\) and every \(p_\beta\) with \(\beta\ne\alpha\) are preserved up to vanishing exceptional probability.
The threshold \(M\) is therefore unchanged on the same event.
Since it is a positive integer, strict inequality after transport is equivalent to weak inequality before transport.
The entire transported array has the original law, giving \(\Pr[p_\alpha=M]=o(1)\) without a bound on \(M\) or an independence assumption.
Outside a set of vanishing probability this excludes positive ties and equality with positive \(q\), including the comparison with \(q\) for a single pattern.

The classes of the summands commute.
At a unique positive maximum \(p\), multiplying by all odd parts and \(2^{p-1}\) leaves exactly the top term nonzero, while another factor of two kills the sum.
Hence \(k_C(a)=q>0\) has vanishing probability, and (11) for \(b_0\) transfers the same estimate to \(a+j\) since \(b_0\) fixes \(j\).
If all \(p_\alpha<q\) on \(Y\), then \(j_C\) alone is largest in \(a+j\).
Consequently the unique maximum exceeds \(q\) on all but a vanishing fraction of \(Y\).
Every subset containing its pattern keeps that maximum, while every other subset has strictly smaller exponent, including the empty subset.

Summing (2) over the colors at \(w=1\) gives \(g_s\cdot a=a\) since \(l\ge1\).
Thus the comparisons of subset sums at \(v,\tau_s v\) use the same total exponent, and transport of \(j\) preserves membership in \(Y\) up to vanishing error.
This gives (14) with the rightmost letter acting first.
The completion on \(Y\) omits equally many domain and range points, so the inverse also agrees on all but \(o(|Y|)\) points by (12).
For an inverse letter use (14) at \(w s^{-1}\) and \(\sigma(s)^{-1}v\).
Taking preimages of exceptional sets along the completed permutations bounds the error for each relator and each prefix induction by a finite sum of vanishing errors.
There are finitely many words and relators, and \(Y\) is eventually nonempty.
Thus the joint error is strictly smaller than any prescribed positive tolerance sufficiently far along the subsequence.
The construction imposes no separation test on this last model.

### Source completeness and limits

I found no missing substantive source input.
I accept the labeled decomposition in Alekseev and Thom, arXiv:2608.05362v1, and the repair and transport statements in Burton and Juschenko, arXiv:2612.02968v1, at the applications checked above.
I checked the scale and finite group construction and the proof of transport, without independently re-proving the underlying expander decomposition or the repair theorem.
The [C492 decision](../../claims/Yin_C_A0492_v1.md#decision-reviewed-local-coloring) identifies the earlier model convention, component argument and selection method.
I checked the adaptations directly.
The involution and the presentation construction of C492 supply no hypothesis or existence theorem here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0553_v1.md#decision-initial) | Open version of 2026-12-14T03:23 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0553_v1.md#statement) | All local data, subgroup and normalizer hypotheses, (1)–(2) and conclusion (3) for every positive tolerance. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0553_v1.md#argument) | Entire proof including (4)–(10) for varying odd periods, both decompositions, simultaneous repair and transport, even mass, pattern selection and restriction. |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=4) | ArXiv v1, Definitions 2.1–2.2 and Theorem 2.5, pp. 3–4, for both restricted approximations. |
| [Finding](#finding) | [AT26 component estimates](../../literature/pdf/AT26.pdf#page=7) | ArXiv v1, pp. 7–14, scale and finite group construction underlying BJ26, matching and completion estimates. |
| [Finding](#finding) | [BJ26](../../literature/pdf/BJ26.pdf#page=4) | ArXiv v1, Lemmas 2.1–2.2, pp. 4–6, simultaneous repair, agreement, multiplication and injective pullback for each normalizer. |
| [Finding](#finding) | [Sofic convention](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Journal §1.3, p. 469, finitely generated restriction and inversion of the right action. |
| [Finding](#finding) | [C492](../../claims/Yin_C_A0492_v1.md#decision-reviewed-local-coloring) | Model definition, conjugation relations (4), component transport and pattern choice (8)–(10) as adapted in C553. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the scope of the lower-bound questions only. |
