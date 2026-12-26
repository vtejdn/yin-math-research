---
author: Yin
---

# Independent review of the trace criterion for two equivalent copies

## Finding

At 2026-12-26T18:32 UTC an isolated Codex reviewer for Yin checked the whole statement and argument of [Yin_C_F0646_v1](../../claims/Yin_C_F0646_v1.md#statement), including both sufficient tests and the application to arrays.
The reviewer had no part in developing the proof and received the fixed candidate, the designated inputs below and the review instructions, without development discussions, proposed defenses or earlier findings.
The checks cover the mathematical interfaces used from the fixed inputs.
Their full proofs were outside this review.

**Verdict.** The proof establishes the stated implications.
I found no remaining gap in this scope.
For the Moore–Penrose application one still needs (3) and (5) with the stated uniformity, or both versions of (11) in place of (3) together with (5).
This review establishes no such estimates from the array laws and makes no Task completion finding.

### Width and probability

Partial trace is invariant under the copy similarity even for nonunitary changes.
The partial trace of an approximation of rank at most \(l-1\) has rank at most \(m(l-1)\), and the error norm increases by at most a factor \(m\).
Thus the bound at \(L+1\) requires no minimizing similarity.
With \(a_i=\max(1,s_i)\), one has \(\log a_{L+1}=O((\log n)^2)\).
When width zero fails, take the last \(j\) with \(a_j>e^{g_n/2}\).
If every ratio from \(j\) through \(L\) were below \(n^{100}\), then \(\log a_j\le\log a_{L+1}+100L\log n=o(g_n)\), a contradiction.
Every ratio there has denominator at most \(e^{g_n/2}\), and padding gives only unit ratios beyond \(d\).

Conditional on \(B\), fix this width and the singular frames before using the independent lists.
In each square Gaussian test the distance threshold \(\sqrt{k}\,n^{-10}\) gives a union bound \(k^2 n^{-19}\).
The Frobenius norm bound fails only if some entry exceeds \(n/\sqrt{dk}\) in modulus, with probability at most \(dk\exp(-n^3/(dk))\) per matrix for \(k>0\).
For \(a=a_{k+1}\) the inverse perturbation costs at most \(2n^{22}a/s_k\le 2n^{-78}\).
Consequently \(\|W_k\|\le 2n^{20}/s_k\) and both \(\|\Sigma E W_k\|\) and \(\|W_k C\Sigma\|\) are at most \(2n^{10}\).
The terms \(RF_kW_k\) and \(W_kG_kR\) in \(U_k,V_k\) cost at most \(2n^{-79}\) each.
In the expansion of \((I-U_kG_k)X\Sigma\) the costs are at most \(4n^{22}a\) and \(2n^{11}a\), with another \((1+3n^{11})a\) for the residual.
These fit \(e^{g_n}\) without a factor \(s_1\).
Width zero needs no inversion.

### Derivatives and the common determinant

Hold the width and lists fixed when differentiating.
The inverse derivative in \(U_k W_k^{-1}V_k\) gives the negative term in (9).
After compression the two outside factors cost at most \(nH\) each.
The four contributions therefore total at most \(H e^{g_n}(1+nH)^2\le e^{2g_n}H^3\) for all \(H\ge1\) eventually.
The crossing of \(w,w'\) in the contraction of the two copy indices permits arbitrary pairs of test matrices in (6).
This calculation is deterministic on the width event, including for projections chosen after observing both lists.

For (11), if every \(B(I_m\otimes e_j)\) had a nontrivial kernel, the separate basis directions \(e_j\) would yield \(d\) independent kernel vectors of \(B\).
Thus some such map has full column rank, giving \(M>0\).
At \(x=u\) the perturbation right-multiplies the tested square matrix by \(I+t(I_m\otimes w^*)B(I_m\otimes u)\).
This gives the derivative even when that square matrix is singular.
Taking \(\delta=(1+2\cdot3^m)^{-1}\) in the coefficient estimate leaves at least \(M/2\).
The two trace estimates at the perturbed and maximizing vectors cost \(2H\) and \(H\), respectively.
Subtraction gives the claimed \(3H/\delta\) bound.
The separate transpose hypothesis controls \(\bar\Pi T^{\mathsf T}=(T\Pi)^{\mathsf T}\), and transposition preserves (1).

For \(m=2\), removing the scalar parts changes a pair trace by at most \(H^2/2\), giving the bound \(2J\) with \(J=e^{2g_n}H^3\).
On the traceless basis \(E_{11}-E_{22},E_{12},E_{21}\) the complex bilinear Gram determinant is \(-2\), and the triple trace is one.
Alternation gives \(\operatorname{Tr}(XYZ)^2=-\det(\operatorname{Tr}(X_iX_j))_{i,j=1}^3/2\) for \((X_1,X_2,X_3)=(X,Y,Z)\), including dependent triples.
Successive exchanges in \(ZYX\) give the three pair terms of (10) minus \(XYZ\).
The adjugate identity supplies the remaining scalar term even for singular factors.
In the induction the pair and triple coefficients cost \(O(J)\) and \(O(J^{3/2})\) while reducing the word length by two and three.
The scalar parts cost at most \(\sqrt J\) each.
Writing the same \(D\) on both copies gives at most \(r^j\) cyclic contractions in the \(j\)-th trace.
Newton's identities preserve the bound \(O_r(J^{j/2})\) in each degree through \(2r\), and higher minors vanish by rank.
This proves (7) for fixed \(r\).

### Transfer to arrays

For the one nonconstant type, let \(S\) embed the initial retained single-copy space on \(O_1\) into \(\mathscr F\).
Write the single-copy oblique projections as \(S A_X,S A_Y\), so \(A_X S=A_Y S=I\).
With \(Z_0\) the corresponding orthogonal compression of the changed completed inverse, the tested matrix is
\[
 B=(I_2\otimes A_X)^* Z_0 (I_2\otimes A_Y).
\]
The two factors have polynomial norms and intertwine all multiplicity changes, so \(b_l(B)\le n^{O(1)} b_l(Z_0)\) eventually.
At \(l=\lceil C'\log n\rceil\) with \(C'\) sufficiently large the joint cutoff gives \(\log^+ b_l(Z_0)=O((\log n)^2)\).
The complementary forward square gives nullity \(o(n)\) for \(Z_0\), and the two copies lose only \(2(d-\dim\operatorname{ran} S)=o(n)\) more dimensions since \(A_Y\) is onto and \(A_X^*\) injective.
Here \(d\) has order \(n\).

On (1) the width failure bound precedes any test using the lists.
Integrating over a disk and the finitely many sheets gives probability \(O_D(n^{-10})\) that the area of such failures exceeds \(n^{-2}\).
Summability and a countable exhaustion suffice under arbitrary coupling across sizes.
Intersecting the retained space with the initial and fixed-rank complements preserves sublinear codimension and restricts only the allowed rows in (5).
Both oblique projections act as the identity on the retained test vectors.
The common compression preserves the similarity bound at \(d_0\), so the logarithmic-to-fixed rank comparison still costs \(O((\log n)(1+g_n))=o(n)\) at \(r=2(d_0-1)\).

For that rank (7) gives \(n^{-1}\log K_r\to0\) locally in area.
Level independence keeps the perturbed determinant, viewed on the compact set of allowed common perturbations, a vector of algebraic expressions of degree \(O(n)\).
Its log norm minus the unperturbed log determinant in modulus gives \(\log K_r\).
The centered exponential bounds and convergence in measure thus give local \(L^1\) convergence to zero, including after subtracting the unit disk mean.
The common comparison yields almost sure weak Brown convergence with the output trace normalized by the full output dimension.
The convergence event depends solely on the original samples and therefore descends from the extension.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_F0646_v1.md#statement) | All hypotheses and conclusions, including the adaptive choices and fixed-rank restriction. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0646_v1.md#argument) | Whole proof from the width selection through the conditional array application. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_F0646_v1.md#derivative) | Four differentiated blocks, projections and trace contraction. |
| [Finding](#finding) | [Two copies](../../claims/Yin_C_F0646_v1.md#two) | Traceless identities, word bounds and determinant coefficients. |
| [Finding](#finding) | [First trace](../../claims/Yin_C_F0646_v1.md#first) | Both determinant derivative hypotheses and their distinct orientations. |
| [Finding](#finding) | [Array application](../../claims/Yin_C_F0646_v1.md#arrays) | Initial bounds, probability, further compression and conditional convergence. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Pseudoinverse evaluation and weak Brown convergence target only. |
| [Finding](#finding) | [Column distances](../../claims/Yin_C_F0624_v1.md#pencil) | Square circular Gaussian inverse estimate with variance \(1/n\). |
| [Finding](#finding) | [Common perturbations](../../claims/Yin_C_F0628_v1.md#statement) | Array hypotheses, same perturbation in both copies and centered criterion. |
| [Finding](#finding) | [Joint maximum](../../claims/Yin_C_F0628_v1.md#joint) | Algebraic norm representation for level-independent spaces. |
| [Finding](#finding) | [Logarithmic cutoff](../../claims/Yin_C_F0632_v1.md#statement) | Initial estimate (2) and further common compressions. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_F0632_v1.md#rank) | Cost of passing to \(2(d_0-1)\) under the fixed-index bound. |
| [Finding](#finding) | [Oblique maps](../../claims/Yin_C_F0639_v1.md#probes) | Active coordinates, repeated projections and formula (3). |
| [Finding](#finding) | [Complementary square](../../claims/Yin_C_F0639_v1.md#left) | Nullity at the initial compression. |
| [Finding](#finding) | [Fixed rank](../../claims/Yin_C_F0639_v1.md#statement) | Fixed common rank and level-independent enlargement. |
| [Finding](#finding) | [Final comparison](../../claims/Yin_C_F0639_v1.md#return) | Persistence of the fixed-rank reduction on the intersection. |
| [Finding](#finding) | [Algebraic norms](../../claims/Yin_C_F0506_v1.md#statement) | Centered exponential integrability with degree \(O(n)\). |
| [Finding](#finding) | [Area criterion](../../claims/Yin_C_F0506_v1.md#limit) | Passage to local \(L^1\) for the normalized difference. |
