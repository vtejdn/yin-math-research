---
author: Yin
---

# Independent review of integral column presentations by one signed convolution

## Finding

At 2026-12-29T16:37 UTC an isolated Codex reviewer for Yin checked the entire statement and argument of [C2384 v1 as proposed](../../claims/Yin_C_A2384_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal, the relevant rules and the necessary mathematical inputs without prior findings or proposer discussion.
The proof establishes the equivalence and both quantitative bounds at the stated scope.

The [signed construction in C2336](../../claims/Yin_C_A2336_v1.md#one-shift-with-all-the-required-periods) applies under failure of the complex group algebra assertion in [A0002](../../tasks/Yin_T_A0002_v2.md#contract).
For \(0<|i|<q\), the site of period \(2^{1+\nu_2(i)}\) gives the vanishing for either sign of \(i\).
The unshifted sites are disjoint, both identity coefficients equal one, and the acting group distinguishes all powers used even on finite site orbits.
Thus each summand of \(X\) has signed coefficients on a separate support in the torsion-free amenable direct product.
The label \(bs^jw\) determines \(b,j,w\) in order, and its column projects to \(u_w a_jb\), zero for every auxiliary label.
Expanding \(Xbs^jv\) shows that the image under \(E\) of each imposed relation vanishes in the large quotient and that the retained classes are exactly the images of their specified columns.
Since \(\pi E=1\), the free summand splits over the integers.
Tensoring preserves the splitting and presents the quotient by right exactness, even over rings with torsion.
Imposing the outputs replaces the summand by \(\operatorname{coker} A\) and leaves its complement intact.
Every finitely generated abelian group has such a finite presentation.

The sum of the maximal digit lengths in the rows and the total number of nonzero bits are each bounded by the digit budget.
Each new symbol is eliminated with coefficient one, including the initial zero of an empty output sum.
Separate positions allow a doubling to use the same symbol twice.
The construction also permits unused inputs and empty lists.
In [C482](../../claims/Yin_C_A0482_v1.md#permutations-and-the-number-of-steps), alternating colors on the even cycles give a permutation in each half, so induction gives the required bit order with room to insert the idle step.
For both directions the identity \(d^\epsilon t^j=t^j d^{\epsilon 2^j}\) gives the prescribed left multipliers.
The dilation and \(z\)-coordinates separate every internal layer from every other layer and the endpoints.
The permutation at each step separates paths within a layer.
Only the original arrows are imposed, so the resulting components on used sites correspond exactly to symbols.
Different block starts, unique outgoing steps and separate type indices prevent label reuse.
With \(O(L)\) arrows, \(2h+2\) steps per arrow and \(h=O(\log(2L))\), the fixed menu and auxiliary factors preserve the cost bound.
Binary expansion costs bounded word length per bit and each step adds bounded length, giving the radius bound.
Conversely the difference of the two retained labels for \([1\mid 1]\) survives as a nonzero coefficient vector after subtracting any combination of imposed labels, giving a right annihilator over \(\mathbb C\).

For the lower bound the five permutations give at most \(5s\) nonzero entries of at most three bits each, and the two fixed permutations ensure connectivity.
For a fixed support each row allows at most \(5^3\) choices for the three variable images.
Projection onto any other component of the selected columns would force a dependence of its inputs if it contributed a nonzero coefficient to an output.
Thus all retained labels lie in one component, whose support pattern is unchanged by discarding the others, right translation or independent nonzero rescaling.
A spanning tree walk from the identity records its vertex set in at most \(2N\) letters from a fixed finite set.
After marking the retained subset and ordering it, the logarithm of the number of patterns is at most \(O(N)+2s\log s+O(s)\), against \(3s\log s-O(s)\) required.
Taking \(s=\lfloor(L-1)/17\rfloor\) gives the claimed cost bound, including the infinite case.
The \(2s\) distinct retained labels also force logarithmic radius by the exponential upper bound on ball size.

For source coverage, C482 records the attribution to Leiserson, Lecture 17, §3, Theorem 4, pp. 17-3 to 17-4, and proves the routing property locally.
The review used that recorded source check and inspected the local argument.
[C1478](../../claims/Yin_C_A1478_v1.md#routing-and-equations) supplies the earlier dyadic routing idea only.
No unresolved source or applicability issue was found at these interfaces.
The review did not re-audit the underlying zero-product reduction, the original lecture or any Task completion chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2384_v1.md#statement) | Equivalence, integral presentations, extension of coefficients, abelian summands, cost and radius including rational rescaling. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2384_v1.md#argument) | Whole proof including the split quotient, routing, converse and connected support count. |
| [Finding](#finding) | [A0002](../../tasks/Yin_T_A0002_v2.md#contract) | Group class and complex zero-product assertion for both directions. |
| [Finding](#finding) | [C2336](../../claims/Yin_C_A2336_v1.md#decision-reviewed-spectral-encoding) | Signed factors, sites, identity coefficients, shift and mixed products used in the transfer. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Permutation layers, bit order and recorded attribution. |
| [Finding](#finding) | [C1478](../../claims/Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Dyadic routing precedent only. |
