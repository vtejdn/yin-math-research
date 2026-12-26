---
author: Yin
---

# Comparison on permutation extensions of restricted direct sums

## Finding

At 2026-12-26T17:44 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A1982_v1.md#statement) and [argument](../../claims/Yin_C_A1982_v1.md#argument) of [C1982 v1 as registered at 2026-12-26T17:42 UTC](../../claims/Yin_C_A1982_v1.md#decision-initial).
I was a separate agent with no role in developing the proof.
I formed my mathematical judgment from the fixed text before checking the cited support and its assessment and review scope.
I received no development discussion, author defense or prior verdict on C1982.

**The proof is correct in the stated generality.**
The two disjointness tests in (1) suffice separately, and the argument works for every faithful permutation action, without an amenability or countability restriction.

### Translation and compression

In the infinite reduced word the gaps between consecutive occurrences of the second choice grow without bound, so no nonzero shift preserves its tail.
If left multiplication by \(g\) fixes this word with zero shift, choose a prefix \(p\) extending beyond all cancellations and the possible join.
Then \(gp\) reduces to the same prefix \(p\), forcing \(g=1\).
For the finite set of other multipliers, a common prefix longer than the respective first discrepancies plus the syllable lengths and one determines the discrepancies even on finite extensions.
There are arbitrarily many equal-length extensions by branching in the larger factor.
In \(u_a^+c_0(u_a^-)^{-1}x\), loss of the whole inverse suffix requires \(x\) to begin with \(u_a^-\).
A nontrivial join leaves a syllable in the factor opposite \(c_0\) if it is the last surviving syllable of that suffix.
This proves the inclusion, and disjoint cylinders inside the common prefix give both disjointness tests.

For a label \(c u_q\) with \(q\ne1\), the chosen \(s,qs\in F\) give different indices \((s,d)\) and \((qs,a)\) even when \(a=d\).
The image coordinate belongs to \(c_{qs}D^\pm_{s,d}\), so (1) excludes \(D^\pm_{qs,a}\) even if \(c_{qs}=1\).
For \(q=1\) a nontrivial \(c\) has a nonidentity coordinate in \(F\).
For the identity label, \(F\ne\varnothing\) suffices to separate distinct indices.
This verifies (4) for each sign without requiring \(F\) to be invariant.

For \(\varnothing\ne T\subsetneq F\) write \(M_T\) for the corresponding normalized matrix.
At a site outside \(T\), the final spaces in each row lie in pairwise orthogonal ranges of \(P^+_{s,a}\).
At a site in \(T\), the initial spaces in each column lie in pairwise orthogonal ranges of \(P^-_{s,a}\).
Consequently
\[
 N\|M_T\xi\|^2
 =\sum_{l,i,j}\|R_{T,(l,i,j)}\xi_i\|^2
 \le\sum_i\|\xi_i\|^2 .
\]
There are \(2^h-2\) such terms, including none for \(h=1\).

For \(C^*WC\) use (4) on the final spaces, and for \(DZD^*\) use it on the initial spaces.
In both cases a surviving term has identical row, column and summand indices on the two sides.
In (5), fixing \(i,s\) gives \(\sum_{l,j}P^-_{s,(l,i,j)}\le I\), so the total weighted loss after division by \(N\) is at most \(h/N\).
In (6) each remaining conjugated projection is bounded by the identity, and summing over \(j\) cancels \(1/N\).
Using identity coefficients gives \(\|C\|\le\sqrt b\) and \(\|D\|\le\sqrt k\).

Approximating each square root by a finite group-ring matrix \(Y\) gives a positive contraction \(Y^*Y/\max(1,\|Y\|^2)\) converging to the desired input.
For approximants within \(\delta\), the change of the compressed operator and that of the summed trace cost at most \(b\delta\) each for \(W\) and \(k\delta\) each for \(Z\).
Since \(E\) is a projection, \(\|DE\|^2=\|DED^*\|\).
The inequality \(E\le Z\) then bounds this by \(\|DZD^*\|\), independently of any order relation to the approximant.
Thus the loss in the lower bound is at most
\[
 \sqrt{2b\delta+h/N}+\sqrt{2k\delta}+(2^h-2)/\sqrt N ,
\]
using \(\sqrt{(x-y)_+}\ge\sqrt{x}-\sqrt y\) for \(x,y\ge0\).
For a finite list choose \(\delta\) first, then fix all finite supports and \(F\), and finally take any sufficiently large \(N\).
One rectangle of the maximum height and width provides distinct indices for every requested restriction.
Each restriction uses its own dimensions in these estimates, uniformly in \(E\).

### Comparison and iteration

Normality of the summed group trace gives \(\mathrm t(g(b_0))\uparrow\operatorname{rk} b_0\) as \(L\) increases.
For fixed \(u>0\), \(E=\mathbf1_{[u,\infty)}(a)\) includes any atom at \(u\), and \(E\le f(a)\le\mathbf1_{(0,\infty)}(a)\).
Choose \(L\) and then \(\epsilon\) so that the coefficient in (2) is \(\eta>0\).
Since \(g(b_0)\le L b_0\) and \(ES=S\), the claimed inequality \(T\ge cS^2\) holds with \(c=\eta^2/L\).
Writing \(X=(T+sI)^{-1/2}S\) gives
\[
 XX^*\le c^{-1}(T+sI)^{-1/2}T(T+sI)^{-1/2}\le c^{-1}I,
 \qquad S^2-v^*b_0v=sX^*X .
\]
This proves the error bound \(u+s/c\) without commutation of \(S,T\) or any uniform lower bound on \(c\) as \(u\downarrow0\).
Replacing \(v\) by \(v+e\) costs at most \(\|b_0\|\|e\|(2\|v\|+\|e\|)\), so entrywise group-ring approximation can be chosen separately at each step.
For real inputs the continuous functions defining \(S\) and the regularized inverse square root admit real polynomial approximation, and the resulting real coefficients can be approximated by rationals.
The spectral projection \(E\) never has to belong to the reduced algebra.

For the iteration, a base element has finite support in each of finitely many occupied fibers, equivalently finite total support in \(I'\times I\).
The action of \((r,q')\in Q^{(I')}\rtimes Q'\) sends \((t,s)\) to \((q't,r_{q't}s)\).
Trivial action forces \(q'=1\) and then each \(r_t=1\), so the new action is faithful.
This includes finite direct powers and restricted wreath products as stated.
Projection of a torsion element to a torsion-free quotient and then inspection of its base coordinates proves the torsion-free assertion at every step.

### Sources and limits

The initial decision has four support entries and no theorem dependency.
I found no missing mathematical premise.
The cited decompositions in C1896 and C1341 identify earlier methods, and C1982 proves all the required estimates locally.
Equation (3) supplies exactly the finite matrix implication in C1981 (1) for countable groups in this class, since \(\mathbb CG\subset C_r^*(G)\).
No consequence of that implication enters the proof.
The AGKP25 source unit suffices for the convention and the scope of the comparison with earlier results.
I used no external comparison theorem and did not re-audit the article.
The result concerns the group trace on finite matrices with strict rank inequality.
This review gives no conclusion at equality or on completion of [A0003](../../tasks/Yin_T_A0003_v3.md#contract) or [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1982 v1 statement](../../claims/Yin_C_A1982_v1.md#statement) | All hypotheses and conclusions, including (1)–(3), simultaneous leading rectangles, real coefficients, iterations and torsion. |
| [Finding](#finding) | [C1982 v1 argument](../../claims/Yin_C_A1982_v1.md#argument) | Whole proof, including free product prefixes, moved sites, (4)–(6), both approximation steps and the combined action. |
| [Finding](#finding) | [C1896 v1](../../claims/Yin_C_A1896_v1.md#compression-with-many-sites-at-once) | Origin of the decomposition over subsets of sites. The present estimates were checked directly. |
| [Finding](#finding) | [C1341 v1](../../claims/Yin_C_A1341_v1.md#testing-a-strict-bound-by-a-positive-matrix) | Earlier splitting of free letters into two terms. No free independence assumption is imported. |
| [Finding](#finding) | [C1981 v1](../../claims/Yin_C_A1981_v1.md#statement) | Match to the comparison hypothesis (1) under its countability convention. |
| [Finding](#finding) | [AGKP25 U001](../literature/AGKP25/Yin_U001.md#agkp25-u001) | Cuntz subequivalence, trace normalization and scope of the comparison with Theorems A and B. |
