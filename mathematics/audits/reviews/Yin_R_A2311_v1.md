---
author: Yin
---

# Independent review of the entropy bound for a scaled Gram identity

## Finding

At 2026-12-29T14:08 UTC I independently checked the whole [initial proposal](../../claims/Yin_C_A2344_v1.md#decision-initial) for Yin at Git blob `57a321f75806e8eb18d8cb56d6d2b49a2925c767`.
As an isolated agent outside proof development, I read the proposed statement and proof, then the named inputs at the scopes below and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), without development dialogue, author defenses or prior review findings.
The argument establishes (2)–(5) and the stated exclusions under (1).

**Inverse compression.**
Finiteness and faithfulness turn the full left supports of \(U,V\) into full right supports.
Thus \(U^{-1}Q\) is a unitary times \((\varphi X)^{-1/2}Q\), with the analogous formula for \(V\).
The order in the cross term is forced by \((V^*)^{-1}U^{-1}=e^dX^{-1}\).
One can check the compressed identity on vectors in \(Q\wedge\mathbf1_{[1/n,1]}(X)\) first, where \(X^{-1}\) is defined.
These projections increase to \(Q\) by the trace intersection bound and injectivity, and the compressed forms are bounded.
This justifies the identity even when \(Q\) does not map into the domain of \(X^{-1}\).
For \(Q\ne0\) the normalized cross term is a contraction because it is the adjoint of one isometry times the other.
It is a product of three bounded invertible corner elements since the three Grams dominate \(Q\).
Its log determinant with trace \(\tau/\tau(Q)\), multiplied back by \(\tau(Q)\), gives exactly the sign and \(d\,\tau(Q)\) in (6).
The zero corner gives equality.

**Stopping and truncation.**
Each choice of a state representative supplies (6) at the same \(Q\), even if incoming words represent different automorphisms.
A uniform positive chance of absorption in a bounded block gives a geometric tail, so bounded state values and convergence of the stopped mean justify (7).
In the corner the spectral space of \(Y\) below \(e^{-s}\) intersected with \(Q\) misses the compressed space at or below \(e^s\).
Conversely the compressed space above \(e^s\) misses the space of \(Y\) at or above \(e^{-s}\).
Inside the terminal cutoff the available trace for \(s<s_i\) is therefore at most the mass of \([e^{-s_i},e^{-s})\), including any atom at its left end.
Integration gives the claimed bounds for \(b_Q\).
The coefficient of \(1-\tau(Q)\) is \(D+(T-D)=T\), so \(p_i s_i=T\) cancels the cost of each distinct terminal cutoff once.
The remaining error is at most \(TkF(R)\) for fixed rule and \(T\), which tends to zero.
This includes \(T=D\), and immediate termination gives equality in (2).

**Entropy and exits.**
For \(D>0\) a single end point contradicts \(L_T-L_{T-D}\to0\).
Integration in the logarithmic variable leaves a final interval of length \(h_i\) for each term and a nonpositive initial contribution.
The fixed shift \(h_*\) preserves the resulting lower limit after division by \(R\).
Integrating an eventual upper bound \(C/t\) gives the other half of (3).
At deterministic depths the entropy of the automorphism dominates that of its value on \(X\) and is subadditive by independent concatenation, including the case of zero limiting rate.
Incomparable words can both be leaves, while cancelling a common left prefix in the comparable case produces a return to \(X\).
The restart rule then has mean two and final position entropy \(\mathbb E[j]\log 2+\log(1-2^{-k})<2\log 2\), including a one-letter return.

Concavity gives (8) even with unequal probabilities.
Writing \(rs=t^c r'\) for each representative \(r\) and step \(s\) bounds all changes in the exponent independently of the current exponent.
Thus interval exits need linearly many steps and have uniformly bounded terminal count, while infinitude of the positive semigroup ensures an exit path from each state.
Finite semigroups already fail at fixed depths tending to infinity.
For commuting steps the centered binomial fourth moment is \((3n^2-2n)/16\).
Since \(\sum_j w_j^{-1/2}=O(\sqrt n)\), Hölder gives \(\sum_j p_j^{1/3}=O(n^{1/3})\).
Under the contrary assumption \(L_t/t^{2/3}\to0\) uniformly over \(t=nd/p_j\ge nd\).
This yields (4).

**Periods two and three.**
Right multiplication gives left multiplication by the inverse step in \(G_n^{-1}g\).
In (9) the ratios of the sum to \(w(g)\) are \(1/u+v^2\) for initial \(a\) and \(u+1/v\) for either other syllable, both equal to two.
The positive defect at the identity bounds expected visits, and stopping at the first hit gives the pointwise probability bound.
Finite balls are eventually left forever.
After the first hit on a one-syllable word, its initial syllable survives exactly when the fresh limiting first syllable belongs to the opposite factor.
The inequalities squeeze \(z_a\) between \(1/(1+v+v^2)\) and \(u/(1+u)\), which agree.
Reversal fixes syllables within cyclic factors, giving the required last-syllable law.
The weight sum is bounded at each length since \(u(v+v^2)=1\), so the entropy differs from the expected negative log weight by \(O(\log(n+1))\).
Appending \(a\) after \(a\) or \(b\) after \(b^2\) subtracts respectively two or three ordinary increments from the baseline, yielding \(h_0\) by averaging.
The stated bounds imply \(z<0.42\), so both coefficients are positive.
Substituting the given rational estimates gives \(0<h_0<0.05649<0.69/12\).
Passing to a quotient can only lower the entropy.

**Inputs and limits.**
The retained FK52 proof supplies bounded invertible multiplicativity in a finite tracial corner.
I checked that adaptation without reopening the original article.
The other references supply conventions and comparisons.
In C2339 take \(A_0=B_0=X^{1/2}\), \(A_1=U\), \(B_1=V\), whose respective singular laws agree by polar decomposition and trace preservation.
This identifies the earlier constant for \(X\).
In the ordinary product proposal the specialization \(B=A^*\) gives (1) after common rescaling of the factors and absorption of the phase.
The normalized matrix trace divides the Task trace by the matrix size.
I found no missing proof input at these scopes.
This review covers neither the other results of the cited Claims nor a general two-factor entropy bound, a group-ring construction or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2344_v1.md#statement) | Full hypotheses, stopping rules, entropy and tail estimates, orbit exclusions and periodic cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2344_v1.md#argument) | Whole proof from the inverse corner forms through the quotient entropy bound. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial adaptation for products of bounded invertibles with normalized corner trace. |
| [Finding](#finding) | [C2319](../../claims/Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Full support and affiliated inverse convention. |
| [Finding](#finding) | [C2341](../../claims/Yin_C_A2341_v1.md#decision-reviewed-strict-gram-test) | Scaled Gram normalization and the role of middle interchange in the finite support obstruction. |
| [Finding](#finding) | [C2339](../../claims/Yin_C_A2339_v1.md#decision-reviewed-critical-angles) | Matching layer laws and the earlier one-step constant for the product tail. |
| [Finding](#finding) | [C2015](../../claims/Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Ordinary product proposal, adjoint specialization and trace convention. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Distinct initial factors in the bounded commutative example with the prescribed periods. |
