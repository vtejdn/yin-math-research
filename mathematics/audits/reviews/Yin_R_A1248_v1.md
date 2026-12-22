---
author: Yin
---

# Required prefixes and cyclic polynomial gates in C1297 v1

## Finding

At 2026-12-22T18:49 UTC I found the full [statement](../../claims/Yin_C_A1297_v1.md#statement) proved by the [argument](../../claims/Yin_C_A1297_v1.md#argument) of the [open candidate](../../claims/Yin_C_A1297_v1.md#decision-initial) dated 2026-12-22T18:47 UTC.
I reviewed it for Yin as a separate agent outside proof development and repair.
I received the fixed candidate and scope without proposer discussion, defenses or prior findings on C1297.
I read its statement and proof, the relevant portions of the named inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), then checked the cited dependency reviews at the uses below and the original normal form.

### The two reserved letters and the lift

In [C607 (8)](../../claims/Yin_C_A0607_v1.md#interpolation-and-the-common-binomial), the factors before inserting \(\Gamma\) and the entries of \(\Delta\) lie over \(G\).
The only occurrences of \(\gamma_i\) in the two factors come from row block \(i\) of \(-\Gamma A\) and column block \(i\) of \(B\Gamma^{-1}\Delta^{-1}\).
Restriction of scalars replaces each outer coordinate by two and leaves this localization intact.
Deleting the last two corresponding blocks in both factors takes a principal submatrix of the product and keeps all \(b=8p^6\) intermediate coordinates.
The remaining size \(2(N-2)(R-1)\) exceeds \(2b\) eventually since C607 gives the original size at least \(p^7/32000000\) and the loss is \(4(R-1)\).
I reused [R557](Yin_R_A0557_v1.md#finding) for C607's construction, including the free subgroups and twists.
The associated groups of the last two loops lie in the initial direct product and each twist maps its subgroup onto itself.
Killing that direct product leaves all stable letters free, so \(g=\gamma_1\) belongs to neither of the last two associated groups.
Killing \(H_0\) instead leaves exactly the free pair \(u,v\).

The formula for \(P_B\) follows from \(BB^*=2I_b\).
For a row supported on one left coset \(zA\), the two translates \(zAg^{\pm1}\) are each disjoint from \(zA\).
Thus the off-diagonal terms contribute zero to the inner product with the original row, giving the squared norm bound used for (4).
After rescaling, \(V_0/(pL)\) tends to \(B\), so the inverse and projection formulas apply for large \(L\) inside the algebra of \(H_0\).
The perturbation \(1/4\) is smaller than the norm lower bound \(1/\sqrt2\) on these rows.
The series for \(D^{-1}\) has absolute sum one, so the series for \(Q\) converges in \(\ell^1\) and telescopes on both sides against \(1-pD\).
Consequently \(VV^*\ge\|Q\|^{-2}V_0V_0^*\), and polar decomposition gives exactly \(t-b\) for the kernel trace.

Both changes of the right lift preserve the product modulo \(p\).
In [C642 (g)](../../claims/Yin_C_A0642_v1.md#raising-the-precision) the telescoping uses only \(UV=cI_t-pE\) with \(c=1-s\) central and \(E\) integral.
For \(1\le i<a\) the binomial valuation is at least \(l-v_p(i)\ge a\), and for \(a=1\) there are no such indices.
This proves attainability with the new sizes and the same \(V\) for every \(a\).
For arbitrary \(T\) satisfying (1), the stack on \(\ker V\) has norm at most \(2p^{-a}\) and is injective there by the infinite cyclic shift.
This excludes any stack kernel and yields the mass on the stated half-open interval by [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold), since the strict upper spectral subspace meets \(\ker V\) trivially.
The trace is summed over the input coordinates and the original projection persists on passing to an overgroup by right coset decomposition.

### Finiteness and integrality in (5)

The identity \(VQ=V_0\) implies \(XQP_0=0\) whenever \(XP=0\).
Each product row is square summable, and its restrictions to the left \(H_0\)-cosets still annihilate \(P_0\) on the right.
I checked the [C377 v4 normal form](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) on the single vertex \(H_0\) with two loops.
Britton reduction of \(w^{-1}x^{-1}x'w'\in H_0\) must remove every stable letter because a reduced representative has the edge sequence of the represented element.
Each pinch pairs adjacent surviving letters, so the pairs cannot cross.
Within either outer word, no letter has its inverse, including when some \(h_i=0\).
If the first letter paired in the middle, its interior would require all remaining left letters to pair in the middle too, exceeding the bound \(B_*\) outside the exceptional cosets.
Once it pairs on the right, no right letters can remain beyond its partner.
There are no exterior vertex factors, so the final pinch puts the entire difference in the associated subgroup of that first letter.
Fixing \(xw\) thereby puts every contributing label in that coset, across all row coordinates, in \(xwA_u\) or all in \(xwA_v\).
Equation (4) kills that restriction.

Only finitely many short outer words occur, and within any one exceptional coset the free projection fixes \(w\) for each of the finitely many \(x\).
Thus \(N=XQ\) has finite support.
Writing subscripts for height components, the equality \(N_k=X_k+pN_{k-1}D\) proves integrality from below this support.
This argument needs no finite support assumption on \(Q\).

### Labels, counting and gates

Coefficient restriction to \(H\) preserves (1) because \(P\) is supported there.
Applying (5) before reducing modulo \(p^a\) justifies the finite geometric inversion for \(N_a\).
At height \(n=a-1\) the words of \(D^n\) have distinct free images.
A translate by \(s^{p^l}\) could coincide only with the word of the same image, impossible since \(s\) has infinite order.
The coefficient \(p^n2^{n-\sum\epsilon_i}\) survives modulo \(p^a\) for every binary word since \(p\) is odd.
The negative heights in \(Y_aQ\) force a contributing label of the same diagonal of \(T_H\) for each word.
The suffix \(w^{-1}\) appended to \(w_\epsilon\) visits positions at least \(n\), so each individual label has the indicated blank past and prefix regardless of cancellation in the image ring.
The further HNN relation is respected by sending its letter to the identity because \(\varphi(s)=1\).

For each covering set the \(r+1\) intervening labels and at most two sequences per power give \(d=3r+1\) slots.
Both one-sided series telescope to \((I-S^j)b=f\) for the corresponding sign of \(j\), and the difference for signed powers follows by the group law, including exponent zero.
For \(j=0\) a single scalar multiple suffices.
All spans after fixed relative shifts remain supported on a half-line bounded below.
Distinct leading indices give independent vectors, so a tie of two earliest negative contributions fixes a relative translation in at most \(d^4\) choices of blocks and indices.
Merging preserves the represented sum and cannot increase the sum of dimensions, even if the two contributions cancel completely.
There are at most \(d-1\) mergers, hence at most \((2d^4)^d\) lists including early stops.
For each final block, zero restriction or a choice of leading indices before and after translation gives at most \(1+dn\) options.
The restricted span then has at most \(d\) independent coordinates that determine its members, hence at most \(2^d\) binary vectors.
The product of these bounds and \(m\) gives (3), including \(r=0\).

Unfolding reuse from one output gives at most \(2^h\) paths of length at most \(h\), including a possible direct input.
Keeping the chosen input isolates the diagonal, and each gate on a path contributes at most one cyclic factor regardless of polynomial length, signs or labels in the allowed \(J\).
Taking \(d=3h+1\) gives \(a-1=O((1+h)\log(2+a))\) for \(h\le a\), which implies the claimed asymptotic lower bound also allowing \(h>a\).

### Source coverage and limits

I found no unresolved source issue for these uses.
I checked [Diekert and Weiß, arXiv:1307.8297v3, pp. 20–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=20), especially Corollary 3.9, Example 3.12, the two Britton rules and Remark 3.13(ii).
I accept the vertex inclusion and reduced edge sequence at statement and applicability level without a new foundational proof audit.
I used [R304 v4](Yin_R_A0304_v4.md#finite-graph-finding) only for the graph conventions and [R593](Yin_R_A0593_v1.md#finding) for the unchanged precision, HNN and spectral inputs, including the attribution of the dimension comparison.
The bound concerns this fixed lift and overgroups extending its marking.
It leaves optimization over lifts and the determinant questions in A0006 outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1297_v1.md#statement) | All fixed data, attainable equations, kernel trace, positive singular mass, allowed overgroups, support inequality and gate bound for each diagonal. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1297_v1.md#argument) | Whole argument from the deletion and lift through (4), (5), the required labels, (6), prefix count and circuit expansion. |
| [Finding](#finding) | [C607](../../claims/Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) | HNN presentation, (8), block positions, field restriction and dimensions after deletion. |
| [Finding](#finding) | [C642](../../claims/Yin_C_A0642_v1.md#raising-the-precision) | Telescoping and binomial division for the altered matrices and the further HNN relation. |
| [Finding](#finding) | [C642 (i)](../../claims/Yin_C_A0642_v1.md#the-residual-and-its-positive-singular-values) | Projection, stack and trace conventions under the weaker equation (1). |
| [Finding](#finding) | [C448 (4)](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Spectral comparison at the included threshold. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Britton reduction and the reduced loop test on the two loops over one vertex. |
| [Finding](#finding) | [DW13 v3](../../literature/pdf/DW13--arxiv-v3.pdf#page=24) | Graph of groups conventions, vertex inclusion and reduction by inverse edge pairs, pp. 20–25. |
