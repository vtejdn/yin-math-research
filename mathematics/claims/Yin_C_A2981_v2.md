---
author: Yin
---

# An inverse estimate for the singular mass of averages on one orbit

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I asked on 1 January 2027 UTC how much concentration is needed in [C2980 v2](Yin_C_A2980_v2.md#two-tests-on-the-ratios).
This version specifies the product factors through the revised statement and its polar decomposition.
The cost of normalizing a small diagonal block can be paid in trace.
This avoids requiring a stretched exponential estimate for the averages.

## Statement

### Bound in terms of the size of a set of images

Use the notation of [C2980](Yin_C_A2980_v2.md#two-tests-on-the-ratios), including \(\delta=1/(4m^2)\).
Retain its stabilizer test (1) but drop its orbit estimate (2).
For \(s>0\) let \(N(s)\) be the largest of 1 and all positive integers \(n\) for which
\[
  Z=n^{-1}\sum_{l=1}^n z_l y_l,\quad |z_l|=1,\quad
  y_l\text{ distinct in one }\Gamma x,\quad x\in S,\quad
                 \tau_G\mathbf1_{(\delta,\infty)}(|Z|)\ge s .
\]
This is finite since \(\tau_G(|Z|^2)=1/n\).

For subgroups \(H,W\) write \(H\prec W\) if their intersection has finite index in \(H\) and infinite index in \(W\).
Let \(r\) be the largest length, counted in strict steps, of a chain for \(\prec\) among conjugates of pointwise stabilizers of subsets of \(S\).
It is finite by (1).
The empty subset is allowed.
Put \(D=r(r+1)\).

Under the [contraction, quadratic inequality and average hypotheses of C2980 (3)–(4)](Yin_C_A2980_v2.md#the-spectral-estimate), for all nonzero projections \(Q\), with \(p=\tau Q\), and all \(g\in\Gamma\),
\[
         -\log\frac{\tau(Q(gP))}{p}
               \le C N(\kappa p)^D,\qquad
                   \kappa=\frac{k}{32m^4w\,2^r} .                   \tag{1}
\]
Here \(C\) may depend on the fixed data.
In particular \(P\) is injective.
For \(r=0\) it has a gap at zero.
For \(r>0\), if
\[
                 \tau_G\mathbf1_{(\delta,\infty)}(|Z|)
                                      \le C_A n^{-A}                 \tag{2}
\]
for some \(A>0\) uniformly over the averages, then
\[
         \tau\mathbf1_{[0,e^{-t}]}(P)=O(t^{-A/D}).
\]
Thus all positive moments of \(-\log P\) of order strictly below \(A/D\) are finite.
One can always take \(A=1\).

### A necessary condition at every size

In the [exact identity setting of C2980 v2 (7)](Yin_C_A2980_v2.md#an-exact-identity-and-the-widths-of-its-factors), take \(U,V\in M_{k,l}(\mathcal N(G))\) and assume \(\rho=d-\eta>0\), with \(\eta\) the loss of \(W_U W_V^*\) there.
This includes all square product factors and all pairs with the same initial projection.
The Gram presentation \(A\) may have arbitrary finite width.
Impose only the stabilizer test on the ratios.
Then \(r>0\) is necessary.
For some \(c_0>0\) and **every sufficiently large integer** \(n\), there must be an average of the indicated form on exactly \(n\) distinct images with
\[
                 \tau_G\mathbf1_{(\delta/2,\infty)}(|Z|)
                                            \ge c_0 n^{-D}.         \tag{3}
\]
The ratio may depend on \(n\).
In particular (2) for even one \(A>D\) excludes that identity.

## Argument

### Induction with a lower limit on the tested trace

Use [C2980's list and order](Yin_C_A2980_v2.md#subgroups-and-the-order-for-the-induction), intersecting the stabilizers with the kernel of the permutation action on the finite orbit of the coefficient tuple.
This does not change \(r\), since finite-index replacements in either argument preserve \(\prec\).
The rank \(j(H)\) used below is the maximal number of strict descents ending at a conjugate of a list member \(H\), starting with a finite-index member.
Conjugating a whole chain shows that the same maximum is attained ending at \(H\) itself.
The absence of strict comparisons with conjugates in C2980 bounds the length by the size of the finite list.
A strict descent from \(W\) to \(H\) gives \(j(W)<j(H)\) and commensurable members have equal rank.

Use [C2980's \(F_H\)](Yin_C_A2980_v2.md#averaging-over-a-subgroup) for the chosen projection.
Let
\[
               B_j(s)=N\big(k s/(32m^4 w\,2^j)\big)
                                      \qquad(0<s\le1).
\]
For \(j(H)=j\) we prove uniformly for all cosets and all projections with trace \(p\ge s\) that
\[
                     F_H\le C_j B_j(s)^{j(j+1)} .                   \tag{4}
\]
The finite-index case \(j=0\) is [C2980's first step](Yin_C_A2980_v2.md#the-induction-and-its-first-step).
For \(j>0\), choose
\[
                   L=C'_j B_j(s)^{(j-1)j}\ge1
\]
bounding all earlier ranks at trace at least \(s/2\).
This is possible since \(B_{j-1}(s/2)=B_j(s)\), and \(B_i(s/2)\le B_j(s)\) for \(i<j\).
Use \(M=L+\log8\).
For \(F_H(Hg)>M\), more than half of the representatives in [C2980 (9)](Yin_C_A2980_v2.md#averaging-over-a-subgroup) satisfy
\[
                  \tau(Q E_{K_H}(gP))<p e^{-L}/4 .                  \tag{5}
\]

### Normalizing the retained sum on a large projection

Follow the [cover of representatives in C2980](Yin_C_A2980_v2.md#covering-the-representatives).
On a nonterminal piece \(W_1g_1\) use the same fixed operators \(D_C\), with
\[
                  Y=\sum_C D_C D_C^*=E^{W_1}(gP),\qquad H\prec W_1.
\]
We have \(j(W_1)<j\).
Inside \(Q M_k(\mathcal N(G))Q\) take the spectral projection \(Q'\) of \(QYQ\) on \([e^{-L},1]\).
Then \(p'=\tau Q'\ge p/2\).
Indeed if \(\tau(Q-Q')\ge p/2\), the nonzero projection \(Q-Q'\) would have mean strictly below \(e^{-L}\) against \(Y\), violating the earlier bound at trace at least \(s/2\).

Let \(R\) be the inverse square root of \(QYQ\) on \(Q'\) and zero elsewhere.
It is fixed throughout the piece and \(R^2\le e^L Q\).
With \(V_C=D_C^*R\) we have
\[
                   \sum_C V_C^*V_C=Q',\qquad
                   \|V_C\|\le1,\qquad \sum_C\|V_C\|_2^2=p' .
\]
By positivity and (5),
\[
             \tau(R E_{K_H}(gP)R)
                   \le e^L\tau(Q E_{K_H}(gP))<p/4\le p'/2 .
\]
Thus for some distinct joined blocks the correlation in C2980 (13) has size at least \(p'/(2m^2)\).
Here the diagonal contribution is exactly \(p'\), and multiplying the expansion on both sides by \(R\) gives the cross terms \(V_C^*yV_{C'}\) for the same ratios as there.

For any finite set of distinct such images of a fixed pair, choose phases aligning the correlations.
Then \(\|ZV_{C'}\|_2\ge\sqrt{p'}/(2m^2)\).
Cutting at \(\delta\) as in C2980 gives
\[
      \tau_G\mathbf1_{(\delta,\infty)}(|Z|)
                    \ge k p'/(16m^4 w)\ge k s/(32m^4 w).
\]
This bounds the number of images at this step by \(B_j(s)\).
The threshold is independent of \(L\).

### Counting the strict steps

There are at most \(j\) selections of new images on each branch.
Indeed the group \(W_2=W_1\cap\operatorname{Stab}(y)\) after a selection has infinite index in \(W_1\), since the ratio chosen is outside the list of ratios with finite orbit at that step.
Thus the rank strictly increases.
Splitting into the preliminary finite-index pieces preserves it, and every group reached still almost contains \(H\), in the sense that the intersection has finite index in \(H\).
Hence its rank cannot exceed \(j\).
There are at most a fixed number of choices of preliminary pieces and ordered blocks at each step.
The cover therefore needs at most \(C''_j B_j(s)^j\) terminal cosets.

By [C2980's fractional count and energy estimate](Yin_C_A2980_v2.md#counting-cosets-and-estimating-the-maximum), the same bound up to a constant holds for the number of vertices where \(F_H>M\), and
\[
           F_H\le \max\{2M,\ C'''_j (d+M) B_j(s)^{2j}\}.
\]
This proves (4) since \((j-1)j+2j=j(j+1)\).
Apply it at \(s=p\) to \(H=gJ_Sg^{-1}\), which fixes \(gP\).
This gives (1).

A nonzero kernel projection now contradicts (1) at \(g=e\).
Applying (1) to the spectral cut at \(e^{-t}\) bounds \(t\) by the right hand side whenever the cut is nonzero.
For \(r=0\) this gives the gap.
For \(r>0\), (2) gives \(N(\kappa p)\le C' p^{-1/A}\), proving the tail and moment conclusions.
The second moment gives (2) for \(A=1\).

### Passing to exactly the requested number of images

In (7) of C2980 use the [same invariant normalization](Yin_C_A2980_v2.md#applying-the-estimate-to-7).
By (1) the normalized \(P\) is injective.
Hence the polar comparison in C2980 v2 preserves \(\eta\), since the normalizing operator is injective.
By [C2980 v2 (7a)](Yin_C_A2980_v2.md#loss-from-two-rectangular-factors),
\(p(t)=\tau\mathbf1_{[0,e^{-t}]}(P)\ge \rho/(2t)\) for all large \(t\).
This excludes \(r=0\) and also (2) for \(A>D\).
By (1),
\[
                     N(\kappa\rho/(2t))\ge (t/C)^{1/D}.
\]
Take \(t=C n^D\) with \(n\) large.
There exists an average \(Z_0\) on at least \(n\) images with \(E=\mathbf1_{(\delta,\infty)}(|Z_0|)\) of trace at least \(\kappa\rho/(2C n^D)\).
Over the uniform choice of \(n\) of these images without replacement, keep the phases and normalize by \(n\).
The resulting \(Z\) has mean \(Z_0\), so some choice gives
\[
           \|ZE\|_{2,G}^2\ge\|Z_0 E\|_{2,G}^2
                                    \ge\delta^2\tau_G E .
\]
Here the norm uses the scalar group trace.
Since \(\|Z\|\le1\), this squared norm is at most \((\delta/2)^2\tau_G E+\tau_G\mathbf1_{(\delta/2,\infty)}(|Z|)\).
This proves (3).

## Current assessment

[Selected decision](#decision-reviewed-inverse-mass)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:29 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inverse estimate for singular mass, logarithmic moments under one power bound and the necessity of a large average at every size when the loss from the polar factors is smaller than the scale. |
| argument | [Argument](#argument) | Normalization on at least half the trace, induction on strict stabilizer comparisons, energy, revised product bound and sampling without replacement. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#statement) | The subgroup list, averaging, construction of the cover, fractional count, finite support energy, invariant normalization and (7a) for rectangular factors. None requires the orbit estimate (2) at the point of use. |
| support | [C2981 v1](Yin_C_A2981_v1.md#decision-width-gap) | Previous inverse bound and the width issue in the application identified in R2972. |

### Decision reviewed-inverse-mass

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:35 |
| status | proved |
| reason | Normalizing on a projection of at least half the trace makes the threshold for the singular mass independent of the preceding logarithmic estimate. The revised application uses the actual remaining loss and applies at every sufficiently large cardinality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inverse estimate for singular mass, logarithmic moments under one power bound and the necessity of a large average at every size when the loss from the polar factors is smaller than the scale. |
| argument | [Argument](#argument) | Normalization on at least half the trace, induction on strict stabilizer comparisons, energy, revised product bound and sampling without replacement. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | The subgroup list, averaging, construction of the cover, fractional count, finite support energy, invariant normalization and (7a) for rectangular factors. None requires the orbit estimate (2) at the point of use. |
| support | [C2981 v1](Yin_C_A2981_v1.md#decision-width-gap) | Previous inverse bound and the width issue in the application identified in R2972. |
| review | [R2975](../audits/reviews/Yin_R_A2975_v1.md#finding) | Independent review of the whole revision including use of C2980 v2 without its second test, the exponent, rectangular factors and sampling at an exact size. |
