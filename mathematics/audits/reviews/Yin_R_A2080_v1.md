---
author: Yin
---

# Subgroups chosen after sampling in the matching law

## Finding

At 2026-12-27T18:09 UTC I independently reviewed for Yin the entire statement and argument of [Yin_C_A2111_v1 at its initial decision](../../claims/Yin_C_A2111_v1.md#decision-initial), dated 2026-12-27T18:06 UTC.
I was a separate agent outside proof development.
I formed my mathematical judgment from the fixed text, the Task contracts and the necessary mathematical inputs, without drafts, development discussion, author defenses or previous findings on this proof.
I then checked the selected decisions and review coverage of the direct dependencies.

**Mathematical conclusion.**
The proof establishes the simultaneous lower bound (2) and all the stated consequences.
Only the initial language \(\mathcal V\) is fixed in advance among the word choices in the statement.
The determinant argument has a separate attribution issue described below.

### Uniformity and metric control

I checked the use of C2106 against its proof and [R2075](Yin_R_A2075_v1.md#finding), including the matching law, the stage counts and the free outer disk.
For \(d'\) padded offsets the subdivision there gives \(s\ge L/N^{d'+1/2}\) with \(N\le L^{1/(2d'+2)}\).
Thus the loss \(B\log L+O(1)\) in the exposed bin is \(o(s)\) even after the system bounds have been fixed arbitrarily large.
Indeed the bin count is at most \(e^{d_i+1}L^B\rho^{s+O(1)}\).
The individual and unrestricted bin bounds use the unchanged squared sum for \(p\).
This allows a common \(\delta>0\) independent of the system bounds.
For the example of 64 ordinary inverse pairs the ratio is \(127/129\) and there are only finitely many sets.

In a loopless component of the language case of C2106 (10), a block of maximum multiplicity \(z>S/2\) either has an exposure paying for its own \(z d_i\) term or leaves at least \(2z-S\) unmatched and unexposed occurrences there.
The other components retain their original bounds.
Restrictions of full string assignments suffice at each stage, even when the best root is absent.
The family and stage union bound is \(e^{\kappa L+o(L)}e^{-2\kappa L}\).
A realized pattern has every stage count at least one, and the vertex powers of \(n\) have nonpositive total exponent by C2106 (6).
The product costs at most \(4(C+K)\kappa L\) in additional logarithm.
Since \(H_0'\ge L\), the stated choice of \(\kappa\) leaves \(A_0r\ge\delta H_0'/4\), also for no exposures.

The two outer marks increase the interval count by at most two pairs, within \(24H_0/L\).
Counting both incidences bounds the number of components discarded for excess intervals by \(48H_0/(IL)\).
Discarding whole components creates no unpaid partner in another retained component.
Each inner attachment to the complementary segment costs one of its \(b\) letters at most once.
Consequently summation gives
\[
 \alpha(1-\xi)H_0\le A_0\big((2D_0/U+\eta U)H_0+b\big).
\]
One can choose \(U,\eta,K,I\) before the family exponent, giving (4) for every such reduced picture on the same event.
No union over pictures is needed.

Cyclic reduction of a nonempty reduced trivial word leaves a nonempty contiguous word, so \(b=0\) rules it out in the language.
After trimming matching ends of \(w,v\), equality in the quotient persists and \(v'\) is still shortest for its image.
If both remainders are nonempty their first letters differ and their last letters differ.
An outer arc internal to the linear \(w'\) segment cuts off a trivial intervening word, nonempty by reduction, contradicting the preceding exclusion in either orientation.
Thus \(|w'|\le H_0+|v'|\le(1+2A_0/\alpha)|v'|\).
The empty remainder case follows from exclusion and minimality, and restoring equal lengths preserves the estimate.

### Descriptions and folded graphs

The squared sum bounds the weight of each fixed run by a decaying exponential.
Submultiplicativity and (1) then give the claimed \(C_0^{2s+1}\theta_0^h\) bound with \(sM\le h\).
At most two segments are split by a substring, so recording the short ends costs at most \(|T|^{2M}\) choices besides endpoints and orientation.
Only individual short substrings need witnesses in the list.
A reduced product has at most one surviving join.
For a power with \(|u|\ge L\) no short substring can cross two repetition joins or cross a repetition join and an outside join.
For \(0<|u|<L\) the truncated repetition has length at most \(L+2|u|\), and a short substring starting at any offset needs at most \(\lceil L/|u|\rceil+1\) copies.
When truncation occurs the two outside portions cannot both be met.
Inversion preserves witnesses and empty outputs impose no condition.
The code chooses a repeated pattern only once, while independent fillings give an upper bound on the mass.
Thus the initial literal cuts and polynomially many choices per operation give (5) with no exponent or expanded length cost.

I checked the folding and continuation estimate in C2108 and [R2077](Yin_R_A2077_v1.md#finding).
Folds preserve the subgroup by the indicated lifts across identified vertices.
Reduced generator loops cover every folded edge and cannot turn at an internal leaf.
This leaves at most a single stem, whose label is a generator prefix.
Marking its attachment or the original basepoint prevents any core chain from being interrupted by the end of a generating loop, including on a circle.
The degree excess \(2r-2\le120\) bounds both the number of branch vertices and the maximum degree.
Thus recording short labels costs only a polynomial.

The two ratios in C2108 (6) are bounded by \(127\cdot129/16513\) and \((2+127\cdot129/16513)/3\), both below one.
After tilting by \(\sigma\), each complete long chain followed by a short stretch costs at most \(1/2\) summed over choices from a fixed vertex, since \(D_1\) can make \(L^B(\rho/\sigma)^{s_0}\) tend to zero.
This gives \(2C_3\) including the initial stretch.
Only the expanded short chains contribute extra starting vertices.
Partial long chains and the two stem pieces are counted by distinct strings, including paths wholly inside a single chain.
Their bounded number contributes only polynomial factors.
The enlarged language therefore satisfies (3) uniformly over all lists of generators from the same language.
Any fixed number of enlargements preserves this form, with adjusted constants.
Choosing \(\epsilon\) last puts the deterministic family inside the probability bound, permitting all subsequent selections on the sampled graph.

### Matrices and scope

The immersed graph embeds its fundamental group in \(F\), and (2) preserves it in \(G\).
The free basis input in C833 and [R787](Yin_R_A0787_v1.md#finding) gives the actual free division ring, including inverse letters by inversion of units.
The trivial group uses ordinary scalar elimination.
Eliminating over this ring gives invertible changes of coordinates also over affiliated operators, hence integral rank and kernel columns \(V\) with a left inverse.
By C1985 and [R1952](Yin_R_A1952_v1.md#finding), \(V^*V\) is an affiliated unit with rational inverse and \(V(V^*V)^{-1}V^*\) is the orthogonal kernel projection, zero for no kernel columns.
Right cosets give copies of the subgroup operator, preserving supports and inverses, and the identity coset gives the trace.
Thus the entries lie in \(D_G\) without any division ring assumption on \(D_G\).

C131 v1 has a [self-review](Yin_R_A0165_v1.md#group-algebra-criterion).
I checked its use here for every marking of the subgroup.
The [regular closure and dominion identities](../literature/JZ19/Yin_U001.md#epic-rank-linearization) identify the equalizer over the group algebra with the regular closure.
Balancing on generators suffices by telescoping and inversion.
Clearing both outer factors sends \(u\otimes1-1\otimes u\) to \(a\otimes t-s\otimes b\), so the negative finite-rank tensor map gives exactly the commutator sign of A0003.
Conversely the finite-rank tensors lie in \(L^2\otimes_{\mathbb C}L^2\) inside the affiliated tensor product over \(\mathbb C\), and balancing followed by outer cancellation recovers the equality.
The subgroup division ring is closed under relative inverses, including zero.
This proves deletion there for all affiliated elements.

Permutations on the ball of radius \(2R\) separate elements of the radius \(R\) ball by testing their quotients at the center.
For each fixed integral matrix \(A\) the group traces of every fixed Gram moment eventually agree, with common norm bound from the coefficient sum.
On a finite quotient \(Q\) the singular logarithm equals \((2|Q|)^{-1}\log\prod_{\lambda>0}\lambda\) for the Gram eigenvalues with multiplicity, with summed matrix trace.
Writing the characteristic polynomial as \(x^j q(x)\) with \(q(0)\ne0\) gives the product \(|q(0)|\ge1\), also for the zero matrix.
The linear majorant decreases as \(a\downarrow0\) since \((\log a)/a\) increases on \((0,1)\).
Subtracting from a common upper bound permits monotone convergence after weak convergence, with value zero at zero and no assumption on convergence of kernel masses.
Group translations of the rows and columns are unitary, preserving singular measures and transporting kernel projections by column conjugation.
Disjoint blocks add the traces and logarithms.
These deterministic arguments need no probabilistic union over matrices.

The [rank question](../../tasks/Yin_T_A0001_v1.md#contract) follows on the stated supports by subtracting rank from column count.
The [deletion question](../../tasks/Yin_T_A0003_v3.md#contract) is answered only on the indicated subgroups, and the [logarithmic bounds](../../tasks/Yin_T_A0006_v2.md#contract) have lower bound zero for these integral matrices.
None of the universal Task contracts is settled.

### Source scope

The Tsai comparison concerns bounded graph size in the density model and uses no rank equality for smaller graphs.
C467 supplies the partial permutation idea, extended here from a path to a ball.
The initial text omits attribution for the known determinant inequality itself.
The [Sch01 source inspection](../literature/Sch01/Yin_U001.md#sch01-u001) identifies Theorem 1.21, Proposition 2.4 and Lemma 6.8 for the free group with summed trace and kernel removed, applied to \(A^*A\).
This citation should accompany the local proof as attribution only.
The proof above leaves no unresolved mathematical premise.
I reused the recorded source inspections at their stated scopes and did not re-audit the underlying papers in full.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2111_v1.md#statement) | All choices, budgets, simultaneous length estimate, subgroup deletion and matrix conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2111_v1.md#argument) | Whole proof through (1)–(5), fixed iterations and matrix applications. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original law, weights, mesh, multiplicity and stage estimates, reduced pictures, closure and planar cutting. |
| [Finding](#finding) | [C2108](../../claims/Yin_C_A2108_v1.md#decision-reviewed-strong-convergence) | Folding, basepoint and strict continuation contraction at degree 122 in (6). |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Actual free division closure and integral ranks on a finite free basis. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Affiliated column kernels, rational matrix inversion and Gram projection. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted finite-rank equation for the regular closure on each subgroup. |
| [Finding](#finding) | [Tsa23](../literature/Tsa23/Yin_U001.md#tsa23-u001) | Comparison only with the bounded graph assertion of Theorem 5.1 in arXiv v2. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#two-central-quotients) | Partial permutations for free groups, proved locally for balls. |
| [Finding](#finding) | [Sch01](../literature/Sch01/Yin_U001.md#sch01-u001) | Attribution for the known kernel-removed determinant sign, with a complete local argument in C2111. |
