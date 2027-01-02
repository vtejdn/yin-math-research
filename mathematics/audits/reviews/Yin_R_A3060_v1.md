---
author: Yin
---

# Negative logarithmic moments and changes of rank on a torus

## Finding

At 2027-01-02T10:03 UTC an isolated agent for Yin independently checked the entire statement and argument of [C3065 v1](../../claims/Yin_C_A3065_v1.md#statement).
The reviewer had no part in developing the proof and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the specified upstream inputs and the original source without prior review findings or development discussions.
The proof establishes the assertions as stated, including simultaneous realization for all \(q>0\) and the separate criterion for a prescribed closed set.
The review treats the upstream results at their cited scope and finds no gap in the new reasoning or its use of those results.
The conclusions concern pointwise ranks and omitted-zero moments with Haar probability and full singular multiplicities.
They leave both group-ring lower-bound questions in the contract open.

### Rank and distance

Log-convexity with \(M_0=1\) gives \(M_iM_j\le M_{i+j}\), so Leibniz's formula gives common Roumieu constants \(C,R\) for the finitely many maximal minors.
The [local interpolation argument of C1994 v1](../../claims/Yin_C_A1994_v1.md#the-endpoint-with-finite-logarithms) needs only one real component with a directional derivative of order \(h\) bounded away from zero in a box.
Such a direction exists at any nonflat zero by the first nonzero homogeneous Taylor term.
Interpolation at \(h+1\) separated points of a sublevel set of length \(L\) gives \(L^h\lesssim x\) at level \(x\), uniformly on parallel slices.
A countable subcover shows that the lower rank locus outside \(E\) is null.
When \(E\) is empty, compactness gives a finite cover including boxes with a minor bounded away from zero.
At maximum rank \(r>0\), any positive singular value at most \(x\) bounds the exterior power norm by \(x\|A\|_\infty^{r-1}\), which gives the power estimate after counting at most \(r\) values.
Rank zero contributes nothing.

On a segment in a unit direction for the maximum norm, the multinomial bound is \(C(dR)^jM_j\), allowing division by \(C\) and dilation of the distance by \(dR\).
The [level comparison in C3064 v1](../../claims/Yin_C_A3064_v1.md#argument), equation (7), uses only monotone ratios and Taylor bounds, also valid for complex values.
Reaching \(e^{-N}\) from a zero jet costs at least \(\sum_{j>N}a_j/e\) in the rescaled length, excluding any nonzero restriction in the divergent case.
In the summable case [C3064 v1 (1)–(2)](../../claims/Yin_C_A3064_v1.md#distances) apply from a nearest point of \(E\).
For \(H\) minors take \(B\) with \(\sqrt H C e^{-B}\le1\) and then \(dR c<1/(2(1+3e))\).
The fixed shift gives \(W_M(rt+B)>W_M(rt)/2\) eventually.
Thus each minor on the indicated neighborhood is bounded by \(C e^{-rt-B}\), so the exterior power norm, the product of the \(r\) positive singular values at rank \(r\), is at most \(e^{-rt}\).
The smallest is at most \(e^{-t}\), proving (3) after excluding \(E\) and the null exception.

### Volumes and moments

Moving the separated centers to distance \(w/2\) puts the smaller balls wholly outside \(E\).
Packing the original centers within radius \((K+1)w\) bounds the multiplicity independently of the shape or measure of \(E\).
The volume comparison thus permits fixed changes of radius in either direction.
For \(0<m(E)<1\), translation averaging and the telescoping gains give \(V_E(w)\ge m(E)(1-m(E))/(2\lceil\pi/w\rceil)\).
If the rank is not almost everywhere constant, then \(0<m(E)<1\) since the maximum rank locus is nonempty and open and the lower rank locus differs from \(E\) by a null set.

Tonelli's theorem applies to all the nonnegative level integrals, even when infinite.
The condition \(v<s(t)\) amounts to \(0<t<\Phi(v)\), and \(-\Phi'(v)=n(v)/v\) almost everywhere with local absolute continuity away from zero.
These give both factors in (6), including for repeated ratios.
For \(p=q+1\), the stated Jensen density integrates to one and the change \(u\mapsto uv\) cancels the factor \(v\) from the \(p\)-th power.
The reverse bound uses \(\Phi(u/2)\ge(\log 2)n(u)\), and \(\{n\ge j\}=(0,a_j)\) gives the telescoping sum with increments comparable to \(j^q\).
The moment formula ignores zero singular values and level endpoints have zero weight in the \(t\)-integral.
Changing variables to \(rt\) costs only \(r^{-q}\), so necessity for prescribed \(E\) requires no comparison of \(W_M(rt)\) with \(W_M(t)\).

### Source use and construction

I checked Rai22, arXiv:2107.01061v2, [Sections 2.1–2.2](../../literature/pdf/Rai22--arxiv-v2.pdf#page=5), [Lemma 3.3](../../literature/pdf/Rai22--arxiv-v2.pdf#page=12) and the maximum norm construction of [Proposition 3.11](../../literature/pdf/Rai22--arxiv-v2.pdf#page=14), pp. 5–6, 12 and 14–15 respectively.
The weight and Roumieu conventions agree.
The divergent case also agrees with [Rai22, Theorem 3.6, p. 13](../../literature/pdf/Rai22--arxiv-v2.pdf#page=13), with the needed implication proved here by the level comparison.
I accept the density estimate after checking its finite difference proof and passage to the limit.
Each differentiation uses one length and a difference of two translates, giving the \(L^1\) factor \(2/l_{k,j}\) even for equal lengths.
Centering preserves the bounds and gives evenness by finite convolution and convergence.
The proposition supplies the method, with periodic convolution and the particular layers justified locally.
[C925 v1](../../claims/Yin_C_A0925_v1.md#flat-zero-sets) supplies motivation only.
I found no missing source for the substantive inputs used here.

The truncated lengths sum to \(w_k/8\), giving support radius \(w_k/16\) in the maximum norm.
In a product derivative, restarting the decreasing list in each coordinate cannot decrease the denominator in the integral bound.
The resulting \(16^nM_n\) is multiplied by at most \(e^{t_k}\) by the defining logarithmic sum.
On the periodic lift the kernel has Lebesgue mass one, so the distance inequalities give the claimed supports and regions of value one without a torus volume factor.
The inverse widths exist by strict monotonicity and continuity, and \(t_k\le T_k<\infty\).
For each fixed \(n\), eventually \(e^{-T_k}s_k^{-n}\le s_k/(a_1\cdots a_{n+1})\to0\).
Bounded overlap turns these bounds into uniform convergence of each derivative, preserving zero jets.
The Roumieu constants can be fixed independently of \(U\) by (7), \(e^{t_k-T_k}\le1\) and the fixed far term.
The cover, factor \(1/8\), and choice of \(w_0\) give positivity precisely off \(E\), the common constant region and the required upper bound, with evenness for symmetric \(E\) in dimension one.

Even at jumps or on plateaus, \(w_k\le U(t)\) implies \(T_k\ge t\), while \(w_k>U(t)\) implies \(T_k\le t\).
These implications give (4) with \(c_0=1/8\) and \(C_0=2\), with only the threshold allowed to depend on \(U\).
The shift by \(-\log(2/c_0)\) strictly excludes the upper counting endpoint outside the enlarged neighborhood, proving (5) with the radius comparison.
This proves sufficiency even for null \(E\).
For a proper nondegenerate closed arc times the remaining circles the two exterior strips have total measure \(w/\pi\) for small \(w\).
The same scalar thus realizes the criterion for every \(q>0\), and \(\sum j^{q-s}\) gives the strict Gevrey threshold \(s>q+1\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3065 v1 statement](../../claims/Yin_C_A3065_v1.md#statement) | All rank, moment, prescribed-set and uniformity assertions for the stated weights and dimensions. |
| [Finding](#finding) | [C3065 v1 argument](../../claims/Yin_C_A3065_v1.md#argument) | Entire proof, including the distance and volume comparisons, integral equivalence, simultaneous construction, and applicability of the cited inputs. |
