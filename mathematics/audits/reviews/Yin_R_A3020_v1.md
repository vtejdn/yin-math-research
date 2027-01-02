---
author: Yin
---

# Independent review of inverse words in a single coset

## Finding

At 2027-01-02T05:14 UTC, an isolated agent who had no role in developing the proof checked the full statement and argument of C3026 v1 for Yin.
The initial inputs were the fixed claim, the A0006 v2 contract and the mathematical inputs listed below, with no development discussion, defenses or prior findings supplied for this claim.
I found no gap in the new argument, including its finite threshold, uniformity and examples.
I checked the cited upstream results for applicability and took their underlying estimates as given.

For a listed point \(y=zv\), any atom of its current image law lies in \(M_0v\), so the hypothesis applies again after every multiplication.
Normality of \(L\) in \(\Gamma_0\) keeps the entire product law in one left coset even when the coset selected at each step changes.
For the offending marginal the mean of the new masses at the \(r\) distinct images is at most \(1/r<\delta/2\).
The variance identity thus decreases the sum of squared marginal norms by more than \(\delta^2/4\), and the sum starts at the length of the list.
This proves finite termination without requiring independence between the images of different points.
Conversely a singleton with atom bound \(\delta\) requires at least \(1/\delta\) images in its supporting coset.
The empty list and \(\delta\ge1\) require only the identity.

For \(D=F_W\) the stabilizer kernel makes \(L\) normal in \(\Gamma_0\), and the tuple of images of the sites in \(F\) with finite \(L\)-orbit distinguishes the left cosets of \(L'\) in \(L\).
For a ratio within one subblock, the union of the supports of all its \(L\)-translates is finite and \(L\)-invariant.
Thus each site in the support has finite \(L\)-orbit and \(L'\) fixes the ratio.
The coefficients remain fixed by the original kernel after the initial restriction.
Writing \(s=[L:L']\), the chosen \(\delta\) gives \(2/\delta=4(m+1)(|F|+1)^2s\), exactly the threshold in C3026 (2).
The most probable left coset of \(L'\) has mass at least \(1/s\).
After conditioning, at step \(j\) the forbidden probability is at most \((j-1)|E||F|s\delta<1\).
Translating the selected words by \(w_1^{-1}\) on the left preserves all the disjointness relations and puts every row in \(L'\).
Finite index preserves the infinite orbits used to separate subblocks.
When \(E\) is empty each block has just one subblock.

The last row of disagreement in two determinant terms has a distinguishing site untouched by earlier rows, while all later factors agree.
This gives precisely the distinct terms required for C2995 (5) over the torsion-free abelian group of central labels.
The cut estimate requires an expression in inverse letters only for the \(w_j\).
Before pulling back, \(w_j\in\Gamma_0\) keeps every cross-block ratio outside \(K_W\), so the trace against the cut of \(Y_W\) discards all such terms.
After pulling back, \(h_j=w_1^{-1}w_j\) fixes \(D_C,u_C\) in C2995, and the same projection \(Q'=w_1^{-1}Q_0\) works in every block.
Consequently the squared column norms sum to \(\tau(Q'Y_L)\) with the original divisor \(k\), irrespective of whether \(Q'\) lies over \(K_W\).
This verifies the use of C3025 after its equation (2) and gives C2995 (3), which implies C2994 (2) for each required \(T\).

At bounded tuple orbit size the two generators have finitely many possible permutation images up to labelling.
For fixed marked action and \(F\), this leaves finitely many choices of the subgroup data and of \(E\), allowing one finite word list per choice.
The other finite indices and orbit sizes in C2994 are controlled by the support and equality partitions in C2995.
Its normalization retains the original tuple kernel as a subgroup fixing the new coefficients, so the same choices suffice for the original forms under their respective hypotheses.
Finite relative loss permits both omitted logarithms to be \(-\infty\).
This review establishes no general lower bound or completion of A0006 v2.

In the example, evaluation at zero maps \(H\) onto \(\mathbb Z\) with kernel \(aHa^{-1}\).
The noncentral position has normal stabilizer and just \(n+1\) images through length \(n\), failing both growth alternatives in C2997.
For \(u c_{-1}H=wH\), equal heights force a common length \(n\), and the discrepancy at \(-n-1\) lies outside the support allowed by \(a^{-n}Ha^n\).
The words \(a^{-q(n-i)}b^{-qi}\) for \(0\le i\le n\) lie in one coset for either possible \(L\).
Their coordinate sums \(-qi\) remain distinct after adding the sum for any fixed \(z\), and the sum vanishes on \(H\).
The optional action of \(J\) uses the equivariant sum of finitely supported central coordinates and has inverse given by subtraction.
For \(H_+\), negative coordinates give an infinite \(N\)-orbit, while all differences between inverse words at a fixed height \(-n\) have base support in \([-n,-1]\) and disappear modulo \(a^{-n}H_+a^n\).
These comparisons concern only actions and positions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3026 v1 statement](../../claims/Yin_C_A3026_v1.md#statement) | All hypotheses, quantifiers, conclusions and examples. |
| [Finding](#finding) | [C3026 v1 argument](../../claims/Yin_C_A3026_v1.md#argument) | Entire proof, finite threshold, transfers, uniformity and both examples. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the partial result. |
| [Finding](#finding) | [C2995 v1 statement](../../claims/Yin_C_A2995_v1.md#statement) | Retained matrix assumptions and all conclusions under their respective hypotheses. |
| [Finding](#finding) | [C2995 v1 argument](../../claims/Yin_C_A2995_v1.md#argument) | Applicability of the restrictions, central determinant and cut estimates, uniformity and original-form transfer. |
| [Finding](#finding) | [C3025 v1 statement](../../claims/Yin_C_A3025_v1.md#a-condition-on-the-orbit-of-a-tuple) | Tuple test compared with the first example. |
| [Finding](#finding) | [C3025 v1 translated rows](../../claims/Yin_C_A3025_v1.md#the-same-translation-for-all-selected-rows) | Common translation from equation (2) onward. |
| [Finding](#finding) | [C3025 v1 example](../../claims/Yin_C_A3025_v1.md#an-action-with-a-slow-orbit-and-a-strict-inclusion) | Lamp positions and commuting action used in the example. |
| [Finding](#finding) | [C2994 v1 induction](../../claims/Yin_C_A2994_v1.md#a-finite-family-of-subgroups) | Subgroup family, comparison implication and uniformity requirements. |
| [Finding](#finding) | [C2997 v1 growth test](../../claims/Yin_C_A2997_v1.md#a-condition-on-the-original-positions) | Tested site and both growth alternatives. |
