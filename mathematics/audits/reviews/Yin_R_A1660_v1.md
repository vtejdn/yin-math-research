---
author: Yin
---

# Independent review of integral row normalization with a fixed kernel

## Finding

At 2026-12-24T15:32 UTC an isolated agent for Yin independently checked the full statement and argument of [C1700 at its initial decision](../../claims/Yin_C_A1700_v1.md#decision-initial).
The reviewer had no role in the development and read the proposal followed by its mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on the submission.
The argument establishes the stated construction and all three equivalences.

### Precision and support

For any system satisfying (1), each coefficient is a matrix element of an operator of norm at most \(q\).
Also \(\|L\|_{\ell^1}\ge\|L\|\ge q/\sqrt2\) since \(m\ge1\) and \(\sigma(h)\ge1\).
These bounds and the count in (1) give both asserted size estimates.

In the term of index \(j\) in (3), choosing \(i\le j\) factors of \(ZZ^*\) gives a power of two with exponent \(h-d-2j-2di\ge0\), times an integer multiplying \((KK^*)^iK\).
The initial and final matrix indices and group product are determined by a compatible tuple of \(2i+1\) occupied triples, each with at most \(r\) choices by integrality.
Collecting equal powers before counting gives at most \(r\sum_{i=0}^N r^{2i}\le r(1+r^2)^N\), including \(r=1\).
The choice of \(d\) bounds both \(r\) and \(1+r^2\) by \(2^{\delta d}\), and \(d(N+1)\le h\).
All words stay in the original group.

The two input bounds put the spectrum of \(B\) in \([0,1-a]\), so \(P_N(B)\ge I\) and the left factor preserves the entire kernel.
Shifting each omitted coefficient back by \(N+1\) only increases it, giving \(1-t^{N+1}\le\sqrt{1-t}P_N(t)\le1\) on this interval.
Squaring and applying functional calculus gives the claimed relative error.
The exponent \((N+1)(-\log_2(1-a))\) eventually exceeds \(1+\sigma(h)\) along the specified progression, even for nonmonotone \(\sigma\).
For rational \(\delta\) the choice of \(d\) can be tested by clearing the denominator in the exponent.
The remaining rational comparison then gives the asserted uniform terminating search for computable \(\sigma\) with the supplied gap.

### One coordinate

I checked [C1699 (1)](../../claims/Yin_C_A1699_v1.md#reading-the-normalized-square-block) directly for \(p=1\), including \(m=1\).
For \(R=(LL^*)^{-1/2}T\) and \(S=(LL^*)^{-1/2}E\), polar decomposition shows that the summed trace law of \(I-SS^*=RR^*\) equals that of \(I-S^*S=D\) plus \(m-1\) units of mass at one.
Thus \(N_{D^{1/2}}(s)=N_R(s)\) for \(0\le s<1\).
Writing \(a_0=(1-2^{-\sigma(h)})q^2>0\), the inequalities \(q^{-2}T^*T\le R^*R\le a_0^{-1}T^*T\) give both spectral comparisons by the projection dimension argument there.
At zero this gives equal nullities, so integer nullity of \(T\) forces \(\nu(D)\in\{0,1\}\), with one forcing \(D=0\) by faithfulness.

For injective \(D\), the spectral measures of \(D\) and \(|T|\) have no atom at zero.
Integrating \(N_{D^{1/2}}(s)\le N_T(qs)\) against \(ds/s\) on \((0,1)\) permits exchanging the two nonnegative integrals on each side, even if infinite.
For \(0<y\le1\) in the spectral integral for \(D\), the inner integral runs from \(\sqrt y\) to one and gives \(-\tfrac12\log y\).
For \(0<x\le q\) in the spectral integral for \(|T|\), it runs from \(x/q\) to one and gives \(\log(q/x)\).
This accounts for the factor \(m\) and the endpoint at one under the [A0006 convention](../../tasks/Yin_T_A0006_v2.md#contract).

Conversely the leading block condition in [C1697 (1)](../../claims/Yin_C_A1697_v1.md#statement) gives a positive output gap even in size one, where the additional column alone suffices.
Each test admits its own rational gap and integer coefficient bound.
The construction preserves its last coordinate exactly, including injectivity and the trace logarithm, and leaves tests on \(U\) inside \(U\).
Hence the two rank tests and the individual determinant test transfer back at their stated scopes.

### Sources and limits

The cited inputs cover the uses made of them.
I used the accepted equivalences of C1697 and the universal group of C413 at their stated scopes without reauditing their underlying sources.
The checked part of C1699 requires only the normalized block calculation, independently of its free column estimates.
I found no missing substantive source or mathematical step.
This review covers neither a uniform determinant bound nor completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1700_v1.md#statement) | All quantifiers, scale and size bounds, exact kernel, effective choice and individual equivalences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1700_v1.md#argument) | Full polynomial construction, estimates, single coordinate and both directions of all tests. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality of the fixed finitely presented torsion-free group for the finitely presented class. |
| [Finding](#finding) | [C1697](../../claims/Yin_C_A1697_v1.md#decision-reviewed-surjective-coordinate) | Surjectivity, rank tests on the two classes and individual logarithmic test with injective coordinate. |
| [Finding](#finding) | [C1699](../../claims/Yin_C_A1699_v1.md#decision-initial) | Direct verification of the nullity identity and distribution comparison (1) for one additional column. |
