---
author: Yin
---

# Independent review of the rank and logarithmic finiteness equivalences in C2824

## Finding

At 2026-12-31T21:56 UTC an isolated agent for Yin reviewed the entire statement and argument of [C2824 v1](../../claims/Yin_C_A2824_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematics, the specified inputs below and the Task contract without prior findings or development discussions.
I find the three equivalences, the conditional divergence and the necessary estimate (6) valid with the stated inputs.
The equivalences concern assertions over **all** templates, separately in each group class.
The matrix witnessing divergence can differ from the matrix witnessing rank failure.
No actual failure of the rank condition or resolution of the full Task follows.

I checked the cited mathematical interfaces, taking the listed inputs as given.
In particular I use the parameter-free integral word matrices in the finite data of C1587 and C1588, including the possible whole-group pairs of C1588.
This coefficient convention matters both for applying the rank assertion and for constructing an integral graph matrix.
The integrality remark for the approximate grid in C1588 (4) alone would not suffice for the pairs.
I did not separately audit the upstream definitions, proofs or external sources.

### Quantifiers and the rank difference

Take \(\delta=1,e=0\) in C1588.
Integer ranks give its alternatives on used pairs because adjoining rows cannot lower rank.
For \(\xi=1/2\), take the enlarged kernel list and impose the rank assertions on both matrices of every possible whole-group pair, padding with zeros.
Only a finite maximum of radii or a finite union of test lists is required.
Then \(0\le q<1/2\) and \(q\) is integral.
On the short kernel subgroup and its finite powers, C1436 with trivial kernel gives integer ranks.
C1271 with index one bounds \(L_-\) uniformly since the positive logarithmic integral is at most the column count times \(\log\max(1,\|T\|_{\ell^1})\) for each fixed test.
The same comparison for arbitrary kernels needs only the indicated ordinary logarithmic tests on the right, whose passage allows monotone convergence.

Conversely, failure gives one \(X\) at arbitrarily large radii or after every finite initial segment of the countable tests on powers.
Thus each fixed list eventually passes whenever used.
The integer \(f\) and nonintegral \(r(X)\) force \(q_i>0\), while every fixed accuracy in C1588 (3) eventually applies to the same selection rule.
Finitely many pairs suffice to extract a constant pair with \(q_i<i^{-2}\) after reindexing.
On \(\ker D_*\) the appended row has kernel \(\ker B_*\), and the projected row vanishes on \((\ker D_*)^\perp\).
Its scalar range projection therefore has trace exactly \(q_i\) by polar decomposition with the summed trace.

### Reading the conjugate and controlling the kernel

The generator \(V\) has infinite order even though its action permutes just \(b\) sites.
Its commuting translates of \(p_0\) are independent in the product trace.
The two rows of \(H\) impose the intersection in C735 (4), selecting precisely one marked position at zero by (5).
For \(b=i\), the ratio \(\theta_i/q_i=(1-q_i)^{b-1}\) tends to one by \(1-(b-1)q_i\le(1-q_i)^{b-1}\le1\).
On the sum of the translates of \(E\), the powers of \((1-E)Va\) applied to \(E\) are \(V^j a^j E\) for \(0\le j<b\) and vanish thereafter.
The final shift \(V^{1-b}\) leaves only \(j=b-1\) after compression.
Since the other direct factor commutes with \(E\), the list relations now give \(E g_j\) and hence the tensor product \(E B\).
Its positive singular counts are multiplied by \(\theta_i\).
The torsion-free input of C1114 is available precisely as needed from a nonintegral rank over the integral group ring.
C516 uses fixed graph equations, also for block relative inverses by the same range and normal equations.
The equal auxiliary kernel dimensions are subtracted before comparison at \(v/\sqrt{1+v^2}\le v\).
Thus one integral template gives (5) at all sites, and any positive \(\theta_i\) suffices for divergence.

In the list kernel with trivial amalgam, a closed walk of length at most \(b\) has every prefix at distance at most \(b/2\).
The correction to a shortest coset representative has length at most \(b\), below the length of every nontrivial power of \(c_b\).
This puts both signs of each conjugated stable letter in the same free factor.
The free product and the extension preserve torsion-freeness when required.
Collecting \(V,Z\) only permutes old letters among coordinates, so a short kernel word has all coordinates in the prescribed old short subgroup.
For tests on powers, across all displayed words the number of occupied coordinates is bounded by the total occurrences of old letters.
Even with padding and varying coordinates, only finitely many old tuples of bounded words occur.
The marked quotient embeds into \(\mathbb F(S_b)^m\), so C1584 places it in the compact family required by C1587.
Apply C1587 at zero error with kernel the retained power of \(N_i\).
For each used test the free coordinates disappear and substitution yields a valid old test.
This proves eventual passage, including finiteness, without assuming passage uniformly over all tests at one site.

For chains, taking the core at each induction step embeds the intermediate quotient into a product of conjugate locally indicable quotients.
This uses only adjacent normality and also allows height zero.
The new first quotient is \(\mathbb Z\times F\), followed by the coordinate chains with the list kernel retained.
At new radius \(b\) each old terminal coordinate costs at most \(b(D_i/b)=D_i\).
The new marks cost at most one, as required with \(D=l=b\).
The extra quotient increases the height by one with no bound needed on the original heights.
For both radius conclusions, C1588 applied to \(Y\) has uniformly bounded used logarithmic terms and a positive increment tending to zero.
The term \(u\widetilde q_i\) vanishes at fixed depth before the supremum, whereas (5) gives infinite supremum at every site.

### The estimate at a single row

If a positive \(q\le1/2\) occurs, one such instance suffices to obtain the fixed divergent input for the whole argument.
Choose \(Y\), then its hypothetical finite lists, then one \(b\) larger than their word lengths.
For every eligible instance, \(\theta\ge 2^{1-b}q\), including at \(q=1/2\).
Integration yields \(2^{1-b}cq(u^\eta-t_0^\eta)/\eta\) as a lower bound for \(u\ge t_0\).
C1587 transfers the required ranks and bounds the logarithmic terms at the same depth using only integral ranks for its designated pairs.
Taking all possible substitutions makes both lists independent of the instance and depth.
Absorbing the bounded term and the range \(u<t_0\) gives (6), with \(q=0\) automatic.
The same argument permits fixed finite powers in the hypothetical comparison.
For a fixed instance, a subsequence with the indicated sum \(o(u^\eta)\) thus forces \(q=0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2824 statement](../../claims/Yin_C_A2824_v1.md#statement) | All three versions, both group classes and the conditional conclusions. |
| [Finding](#finding) | [C2824 argument](../../claims/Yin_C_A2824_v1.md#argument) | Whole proof, including both limit orders and (6). |
| [Finding](#finding) | [C1588](../../claims/Yin_C_A1588_v1.md#statement) | Fixed selection, two lists and finite enlargements in (1)–(3). |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#statement) | Denominator one for locally indicable groups. |
| [Finding](#finding) | [C1271](../../claims/Yin_C_A1271_v1.md#statement) | Uniform bound from (3) at index one. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#statement) | Lower tail (1) in both group classes and the torsion-free premise. |
| [Finding](#finding) | [C2792](../../claims/Yin_C_A2792_v1.md#the-kernel-of-a-list) | Free factor and correction formula (4). |
| [Finding](#finding) | [C735 return](../../claims/Yin_C_A0735_v1.md#one-position-per-period) | Periodic commuting projections in (4)–(5). |
| [Finding](#finding) | [C735 product](../../claims/Yin_C_A0735_v1.md#ordered-products-and-varying-lists) | Formula (7) for a constant letter and a full period. |
| [Finding](#finding) | [C516 statement](../../claims/Yin_C_A0516_v1.md#statement) | Integral graph comparison in (1). |
| [Finding](#finding) | [C516 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Uniform syntax, positive counts and kernel subtraction. |
| [Finding](#finding) | [C1584](../../claims/Yin_C_A1584_v1.md#statement) | Compact family at (0,1) covering marked subgroups of products of free groups. |
| [Finding](#finding) | [C1587](../../claims/Yin_C_A1587_v1.md#statement) | Used tests and (1)–(2) at zero error and unit gap. |
| [Finding](#finding) | [C2794](../../claims/Yin_C_A2794_v1.md#statement) | Chain and length conventions of (1) only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and comparison of scope only. |
