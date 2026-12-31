---
author: Yin
---

# Independent review of the support comparison for equal residual weights

## Finding

At 2026-12-31T19:39 UTC an isolated agent for Yin, uninvolved in developing the proof, checked the full statement and argument of C2802 v1 against the fixed inputs below.
The agent received the mathematical texts and the original contract without prior findings, development discussions or author defenses.
I find the common cyclic subgroup assertion, both counting bounds, the stated consequence for the dimension estimate and the denominator bound valid under their respective hypotheses.

**Cyclic subgroups and signs.**
In C2797 (1) take \(\Lambda=\mathbb Q^n\) and use the next cyclic description of \(F\) on the \(V\) side.
Every nonempty intersection of left cosets containing \(x\) is \(x\) times the intersection of the subgroups.
A trivial final intersection would therefore give finite support.
For \(L_0=\langle z\rangle\) nontrivial, vanishing of \(\pi_{L_0}A\) would give \(A=B(1-z)\) with \(B\) finite by Laurent division on each coset, again impossible.
Centralization of \(L_0\) by \(K\) makes the right action on \(G/L_0\) well defined, and \(xuL_0=xL_0\) forces \(u\in L_0\).
Invariance of the nonzero finite support gives finite index.
The exponent sum over representatives is additive because left multiplication permutes them.
It is injective on \(L_0\), hence on \(K\) by taking powers and using torsion-freeness.
Writing \(D(b)=F(1-t^b)\), the identity \(D(b-c)=(D(b)-D(c))t^{-c}\) makes the exponents with finite rational differences a subgroup.
It contains the \(m_i\) generating \(\mathbb Z\), so \(C=D(1)\) is finite rational.
The geometric sum uses exponents \(0,\ldots,m_i-1\) for \(m_i>0\) and \(m_i,\ldots,-1\) with a minus sign for \(m_i<0\).
Both lists cover every residue once, and a finite \(F\) would give zero orbit sums by cancellation.

Injectivity gives the affiliated left inverse \((Y^*Y)^{-1}Y^*\).
Right translation by \(g_i^{-1}\) takes \(x\eta_i^j\) to \(xg_i^{-1}h_i^j\), with no normality requirement.
Before translation each orbit stays in a single assigned pair, preserving the private positive unit.
This forces a nonfinite \(F\) and at least \(|m_i|\) positive coefficients even for the negative sign.
Within a row and absolute exponent the projected columns become integral after scaling by \(Q\) and agree up to sign and permutation, so their total support sizes agree at each prime.
On each original pair a fixed input selects at most one label, including on a deleted line.
The nonnegative sheet and interpolation representatives make all original coefficients outside the identity rows nonpositive, giving \(L=1\) without extra rows.

**Prime counts.**
Differentiation leaves the last multiplier \(-(M_0+s)\binom{M_0+s-1}{s-1}=-s\binom{M_0+s}{s}\).
The successive difference magnitudes start above two and grow by a factor exceeding three through \(t=3s-1\), so each dominates one plus the sum of its predecessors.
Thus each needed \(c_t\) loses at most \(O(s/\log P)=o(h)\) primes by the bit bound.
The surviving primes may depend on \(t\).
Modulo \(p\) the transpose of the stack sends sheet \(l\) in block \(u\) to \(l-pu\), and only the table of \(p\) survives after scaling by \(Q\).
The kernel has roots \(\pm1,\ldots,\pm(s-1)\) modulo \(p\) and value one at zero.
Since \(N+s<p\) eventually, this gives the single initial site and the tail starting at \(s+b\), with at least \((p-2s)^{20}\) choices of \(y\) per surviving site.

Fix the copy and \(u,b',l\), then group the selected \(b\)'s by output row and absolute exponent into at most \(kL\) classes.
For two indices in the same class at distance \(d>0\), summing first over the surviving primes at each of the \(d\) differing sites gives
\[
 c d \le O(SP^9/P^{20})+2E.
\]
The two errors bound the contributions from the original correction positions for deleted lines and the actual projected support on extra pairs, respectively.
Disjointness from original pairs suffices even if extra terms cancel among themselves.
Since \(d\ge1\), the first error is absorbed uniformly, leaving at most \(1+O(E)\) integer choices per class and at most one without extra rows.
For each \(2s\le t<3s\), at least \(cP^{0.1}/\log P\) tables remain by the \(P^{0.9}\) capacity.
Choosing one surviving prime per such table and site fixes \(l\) from the shifted sheet and \(u\).
Counting these incidences at \(y=b'\) gives multiplicity at most \(C_1RkL(1+E)\) and yields (3).

**Scope of the consequences.**
The private pairs give a closed range of right \(H\)-dimension \(|J|\).
For \(a=D_0/Q\), the bound \(2D_0\sqrt{|J|}/Q\) is exponentially small, and compression to each pair costs at most the summed group trace of the spectral projection by right translation.
This part of C2799 needs only bounded equivariance and injectivity of \(Y\) once the norm estimate is available.
Under the stated strict exponent bound, depth times the guaranteed lower bound tends to zero.
This gives no upper bound on the actual small spectral mass.
For (4), the two output labels are distinct and the polynomial multiplier removes only \(O(1)\) primes from the denominator.
For integral \(Y\) the resulting tables must be covered by at most \(\|Y\|_{\ell^1}\) signed input coefficients counted with repetition.
Averaging proves (4) separately for each column, forcing an extra pair for bounded norm at large stages.

The cited project inputs supply the formulas and hypotheses used here.
I treated C2797 (1) and the existence of the C2801 construction as inputs, checking their applications without a new audit of their underlying sources.
This review covers neither external attribution beyond those inputs nor completion of either lower-bound question in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2802 statement](../../claims/Yin_C_A2802_v1.md#statement) | All hypotheses and conclusions, including the no-extra-row case and the separate integrality restriction. |
| [Finding](#finding) | [C2802 argument](../../claims/Yin_C_A2802_v1.md#argument) | Whole argument from cyclic intersections to the denominator estimate. |
| [Finding](#finding) | [C2797 intersections](../../claims/Yin_C_A2797_v1.md#coefficients-and-intersections) | Statement (1) for successive intersections with cyclic cosets and rational vector coefficients. |
| [Finding](#finding) | [C2801 statement](../../claims/Yin_C_A2801_v1.md#statement) | Equal weights, original inputs, output identity and polynomial size bounds. |
| [Finding](#finding) | [C2801 argument](../../claims/Yin_C_A2801_v1.md#argument) | Longer line, weights, bit bound, deleted positions and column construction. |
| [Finding](#finding) | [C2799 placements](../../claims/Yin_C_A2799_v1.md#original-columns-and-placements) | Copy and column indices and assignment conventions with the new line length. |
| [Finding](#finding) | [C2799 dimension comparison](../../claims/Yin_C_A2799_v1.md#dimension-on-the-assigned-cosets) | Right module compression and trace bound with the new output norm. |
| [Finding](#finding) | [C1108 parameters](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) | Table capacity and scale parameters. |
| [Finding](#finding) | [C1108 interpolation](../../claims/Yin_C_A1108_v1.md#triangles-and-interpolation) | Kernel and representatives in (8) with the C2801 weights. |
| [Finding](#finding) | [C1108 integral matrix](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) | Sheet transpose, right factors, correction positions and pivot denominators. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace and coefficient conventions and limits of the conclusion. |
