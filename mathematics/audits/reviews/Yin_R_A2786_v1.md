---
author: Yin
---

# Cost of placing the original prime columns with short residuals

## Finding

At 2026-12-31T19:23 UTC an isolated agent for Yin independently checked the full statement and argument of C2799 v1 and found no gap.
The reviewer had no role in proof development and received the fixed mathematics and the scoped inputs below without prior findings, development discussions or defenses.
The review takes the statement of C2798 and the specified direct construction in C1108 and C1114 as inputs and checks their application here.
It does not reprove those inputs or audit their underlying sources.
Injectivity is on the regular Hilbert spaces, as in C2798.

Since \(N/P\to0\), every prime through \(N\) is coprime to \(Q\) eventually.
All assigned rows are integral at those primes and each private identity pair retains a coefficient one.
This gives exactly the minimum valuations required in C2798 with common factor \(D_0/Q\), allowing the original signs in \(Z_i\).
In the third alternative, right multiplication of \(W_i g_i\) by a nonzero combination supported on \(S'\), followed by multiplication by \(g_i^{-1}\), acts on \(W_i\) by the conjugated combination.
When its support lies in \(H\), distinct terms survive on the private pair and other pairs stay disjoint from it.
Thus the stated example verifies nonannihilation.
The three alternatives give the asserted bound with \(\log N\le\log P\), and the single difference with \(d_i=1\) gives \(t_J\le k\).
The full family contains all \(s\) values of \(b\).

For \(s\ge2\) one has \(4s<N\), and each main array includes the points \(2s\le t<3s,\ y=b'\in[s]^{20}\) on every sheet.
The extra positions for removed lines leave this array intact.
At \(p_g\) the transpose of the stack sends the unique contributing block and sheet \((u,l)\) to \(l-p_gu\bmod S\).
The point label is a group element, all twenty transverse factors are one, and \(s+1\le t-b\le3s-1\).
The binomial upper arguments \(t-b-1,t-b+s-1\) lie between \(s-1\) and \(4s-2\), and \(t\le N-1<p_g\).
All three binomial coefficients are units modulo \(p_g\).
This tests the integral numerator before division by \(Q_g\), so the corresponding rational entry is nonzero.

There are \(|J|sT_*\) incidences.
A row fixes the copy, table, \(t,b'\) and shifted sheet, leaving one possible \(l\) per \(u\) and at most \(t_J\) choices of \(b\).
Dividing by \(R t_J\) and then by \(\rho\) counts the necessary pairs before cancellation.
The digit lengths are integral on the permitted exponents, and each table has at most \(P^{0.009+2(0.4455)}=P^{0.9}\) cells.
The prime count therefore gives \(T_*\gtrsim P^{0.1}/\log P\), yielding both position estimates without any output assumption.

Let \(E\) project onto the \(M\) assigned copies of \(\ell^2(H)\) and \(F\) onto the range of \(W\).
Projecting the output of \(W\) onto the private pairs gives an isometry, hence \(W^*W\ge I\) and the right \(H\)-equivariant polar isometry gives \(\operatorname{Tr}_H F=|J|\).
The coefficient norm bounds each column operator in (1), and Cauchy–Schwarz costs \(\sqrt{|J|}\).
Since \(\log Q\ge P\log 2-\log P\), the polynomial bounds on the total column count and \(D_0\), together with \(N+\log B=o(P)\), allow \(\alpha=(\log 2)/2\).
For \(x=Wv\) one has \(\|Yx\|\le e^{-\alpha P}\|x\|\), so injectivity and the spectral cutoff in (3) give \(F\pi F\ge(1-e^{-\alpha P})F\).
Since \(\operatorname{Tr}_H E=M\), cyclicity in the finite corner and \(F\le E\) give \(\operatorname{Tr}_H(F\pi F)\le\operatorname{Tr}_H(E\pi E)\) even if \(\pi\) does not preserve the range of \(E\).
Each pair contributes \(\langle\delta_w,\pi_{dd}\delta_w\rangle=\tau_G(\pi_{dd})\le\mathrm t(\pi)\) by right translation and positivity.
This proves (3) with the summed trace.

For fixed \(l_*,m_*,\eta\) in the stated range, the scaled right side is \(O(P^{\eta-0.1+10^{-6}+\delta}(1+\log P)^{2l_*-1})=o(1)\).
This limits the specified lower estimate alone and leaves the actual spectral mass and the lower-bound questions in A0006 v2 open here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2799 v1 statement](../../claims/Yin_C_A2799_v1.md#statement) | All placements, output hypotheses, bounds and limiting assertion. |
| [Finding](#finding) | [C2799 v1 argument](../../claims/Yin_C_A2799_v1.md#argument) | Entire proof including the modular calculation, incidence count, column map and both trace compressions. |
| [Finding](#finding) | [C2798 v1 statement](../../claims/Yin_C_A2798_v1.md#statement) | Valuations, single difference and all three alternatives as stated. |
| [Finding](#finding) | [C1108 v1 parameters](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) | Dimensions, prime count and table capacity. |
| [Finding](#finding) | [C1108 v1 interpolation](../../claims/Yin_C_A1108_v1.md#triangles-and-interpolation) | Point labels and evaluation of (8). |
| [Finding](#finding) | [C1108 v1 matrix](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) | Main and extra positions, transposed stack reduction and column denominators in (13). |
| [Finding](#finding) | [C1108 v1 cost](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) | Direct repetitions and common multiplier. |
| [Finding](#finding) | [C1114 v1 small spaces](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) | Direct trial columns and polynomial bound on their count. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the implication for the Task. |
