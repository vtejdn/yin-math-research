---
author: Yin
---

# Approximating an inverse column on several subgroups at finite logarithmic height

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), [C1311](Yin_C_A1311_v1.md#rows-and-columns-of-the-inverse) measures the part of an inverse column remaining after certain subgroup corrections.
Here we allow any bounded number of translated terms on each of two subgroups having locally indicable subgroups of bounded index.
We also treat longer lists satisfying an intersection condition.
There are two different choices of what can vary in the approximation.

## Statement

### Trials and conventions

Take a discrete group \(G\), any overgroup \(\Gamma\), and \(A\in M_{m,n}(\mathbb ZG)\) with \(m,n\ge1\).
Use the left regular trace summed on matrix diagonals \(\mathrm t\), preserved by the overgroup inclusion.
Use the relative inverse \(A^\dagger\) between supports and zero on \(\ker A^*\), and \(q_A=A^\dagger A\).
With zero omitted and scalar minima by spectral calculus, put
\[
  \begin{split}
       J_T(x)&=\mathrm t\min\{\log^+|x|,T\},\qquad 0\le T\le\infty,\\
       b_A(u)&=\mathrm t\mathbf1_{(0,u]}(|A|),\qquad
       L_-(A)=J_\infty(A^\dagger).
  \end{split}
\]

Take \(H_1,\ldots,H_l,H_{l+1}=K\) in \(\Gamma\) as in [C2782 (1)](Yin_C_A2782_v1.md#ordered-subgroups).
Thus for \(i\le l\) the group \(H_i\) has a locally indicable subgroup of index at most \(j\), and for some \(p(i)>i\),
\[
                  [H_i\cap H_r:H_i\cap H_r\cap H_{p(i)}]\le d
                                             \qquad(r>i).
\]
Local indicability means that every nontrivial finitely generated subgroup maps onto the infinite cyclic group.
The last subgroup \(K\) is arbitrary unless specified further.

Use a block row \(M=[M_1\ \cdots\ M_{l+1}]\) of integral matrices over \(\Gamma\) with \(n\) rows.
For \(q\ge1\) write \(\mathcal S_q\) for the closure in measure of
\[
             \{M Z: Z=\operatorname{col}_i Z_i,\quad
                               Z_i\in M_{n_i,q}(U_{H_i})\},
\]
where \(n_i\) is the corresponding block width and \(U_H\) denotes the affiliated algebra over the group von Neumann algebra of \(H\).
Include zero trials.
Bound the matrix sizes of \(A,M\), their numbers of occupied position and group label pairs, and \(l,j,d\).
Use \(B=2+\|A\|_{\ell^1}+\|M\|_{\ell^1}\) with total absolute coefficient sums.
Constants \(C\ge1\) can increase and depend only on the indicated bounds, independently of \(q\).

### The same cutoff for the column and the error

There is an integral matrix \(A_0\) over \(K\) of bounded sizes and term count and coefficient sum at most \(B^C\), chosen before \(q,T,x\), such that for any affiliated \(n\) by \(q\) matrix \(x=q_A x\) over \(\Gamma\),
\[
     J_T(x)\le C\left(\log B+J_T(Ax)+J_T(A_0^\dagger)
                           +\inf_{Y\in\mathcal S_q}J_T(x-Y)\right).   \tag{1}
\]
If \(K\) has a locally indicable subgroup of index at most \(j\), absorb \(J_T(A_0^\dagger)\) into \(\log B\).
Then for any column \(x\) of \(A^\dagger\), or for \(x=A^\dagger\), one has
\[
  \boxed{\quad
     \log(2+\|A\|_{\ell^1})+J_T(x)
        \ \asymp\ \inf\{\log B+J_T(x-Y)\}.\quad}                    \tag{2}
\]
In this infimum allow all the data \(\Gamma,H_i,M\) under the fixed bounds and the additional index hypothesis on \(K\), and \(Y\in\mathcal S_q\), with the width of \(x\).
Allow the zero multiplier and trivial subgroups.
The choices can change with \(T\), and the coefficients of \(M\) can grow with the displayed logarithmic charge.
In particular two such subgroups need no condition on their intersection, taking \(l=1,d=1\).
For a longer list one can add a last subgroup containing all pairwise intersections, provided this last subgroup also has the required index property.

At either minimal failure of [C1311](Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure), the left side in (2) can be replaced by \(1+J_T(A^\dagger)\) even for a single chosen column on the right, with constants also depending on that minimality setup.
Use the tree normalization and the fixed coefficient pattern in the uniform case.
All column assertions have row versions by adjoints, using right multipliers.

### A different trial at each interval

For the given \(M\) and subgroup data use the interval of [C2517 v2](Yin_C_A2517_v2.md#statement), now with the above spaces.
For \(u\ge2\) take
\[
  \Delta(u)=\inf_{q,Y,E}
      \left(\operatorname{rk} A-
                   \mathrm t\mathbf1_{(1,u]}(|A(Y+E)|)\right),
       \qquad Y\in\mathcal S_q,\quad \|E\|\le u,                       \tag{3}
\]
where \(E\) is a bounded matrix of the same size over \(\Gamma\).
With the same \(A_0\), for all \(0\le T\le\infty\),
\[
  \boxed{\quad
     \int_2^{2e^T}\Delta(u)\,\frac{du}{u}
         \le J_T(A^\dagger)
         \le C\left(\log B+J_T(A_0^\dagger)+
                          \int_2^{2e^T}\Delta(u)\,\frac{du}{u}\right).
       \quad}                                                         \tag{4}
\]
Again the last subgroup term can be absorbed under its additional index hypothesis.
Now the whole curve of infima can be used, with width, affiliated coefficients and bounded error changing at each \(u\).
The subgroup and multiplier data in (4) are kept fixed along that curve.

## Argument

### Correcting an affiliated column

Apply [C2782 (2) and (3)](Yin_C_A2782_v1.md#transfer-to-the-last-subgroup) to \(A M\) with trial \(Z\), taking \(A_0,\mathcal W\) from there.
The product sizes and term counts are bounded and \(2+\|AM\|_{\ell^1}\le B^2\).
A system with no variables can instead use zero tests.
Since \(M\) takes \(\ker(AM)\) into \(\ker A\),
\[
                q_A M=q_A M q_{AM},\qquad
                x=q_A(x-MZ)+q_A M q_{AM}Z .
\]
For a bounded left factor of norm at most \(B\), the cost \(J_T\) increases by at most the output row count times \(\log B\).
Indeed the upper tail at \(e^v\) is bounded by the original tail at \(e^v/B\) by intersection of the low spaces, and on \(0\le v\le\log B\) use the row count.
For a sum, the tail at \(e^v\) is bounded by the sum of the two tails at \(e^v/2\) by the same intersection argument.
This bounds the cost by the sum of the costs plus a constant depending on the row count.
Together with \(AMZ=Ax-A(x-MZ)\) these facts give (1) at \(Y=MZ\).

For fixed finite \(T\), the integral \(J_T\) is continuous in measure for fixed sizes.
In fact upper singular tails at thresholds differing by \(\epsilon>0\) compare up to the tail of the difference at \(\epsilon\), in both directions.
At continuity points this gives convergence, hence convergence of the integral on the finite interval by bounded convergence.
This proves (1) for every \(Y\in\mathcal S_q\).
For the infinite cutoff pass to the limit at each fixed \(Y\) before taking the infimum.
The last subgroup assertion follows directly from C2782.
For an inverse or one column \(q_A x=x\) and \(Ax\) is a contraction, so \(J_T(Ax)=0\).
Take the infimum after absorbing the root term, and use the zero trial for the reverse bound.
For the minimal failures, [C1311 (6)](Yin_C_A1311_v1.md#deleting-a-row) gives \(J_T(A^\dagger)\le C(1+J_T(x))\), while the column cost is at most the total cost by contraction.
This proves (2).

### An interval with no bound on width

The deficit in (3) is nonnegative by the range projection of \(A\), and \(\Delta\) is nonincreasing by the nested trials and intervals.
Use \(q=m,\ Y=0\) and \(E\) twice the relative inverse cut to the part corresponding to \(|A|\ge2/u\).
Then \(\|E\|\le u\) and \(AE\) is twice the matching range projection.
Thus
\[
                               \Delta(u)\le b_A(2/u).                 \tag{5}
\]
This gives the first inequality of (4) by the substitution \(u=2e^v\), since the choice of endpoint makes no difference to the integrated count.

Write \(N_V(r)=\mathrm t\mathbf1_{(r,\infty)}(|V|)\) for any compatible matrix.
For a trial with deficit \(a\), \(N_{A(Y+E)}(u)\le a\).
Truncate this output to norm \(u\) and subtract \(AE\).
The result has norm at most \(Bu\) and differs from \(AY\) in rank at most \(a\).
In the notation of C2782, \(D_s(V)=\mathrm t\min(1,|V|^2/s^2)\).
For \(0<t\le1\) this gives
\[
                          D_{Bu/t}(AY)\le a+mt^2
\]
by intersecting with the kernel of the difference and integrating the upper counts.
By C2782 (2) at \(s=Bu/t\) for \(AM\) and the kernel identity above,
\[
           D_{B^C u/t^{2l+2}}(q_A Y)\le
              C\left(a+mt^2+b_{A_0}(t)+\sum_{W\in\mathcal W} b_W(t)\right).
\]
For \(Y=MZ\) this uses \(\|q_A M\|\le B\).
For \(Y\) in the closure, first express the bound with \(D_{Bu/t}(AY)\) on the right and pass to the limit at fixed \(q,u,t\), since \(D_s\) is continuous in measure by the same tail argument.
Then apply the bound using \(a\).
As \(N_V(s)\le D_s(V)\), increasing \(C\) in the threshold permits adding \(q_A E\) as well in this upper tail estimate.

For \(w=B^C u/t^{2l+2}\) with this increase we get
\[
  \operatorname{rk} A-a
      \le N_{A(Y+E)}(1)
      \le N_A(1/w)+N_{q_A(Y+E)}(w).
\]
For the last inequality intersect the low space of the right factor with the condition that its image is in the low space of \(A\).
The extra codimension is at most \(N_A(1/w)\) by polar decomposition.
Thus, taking the infimum in the trials,
\[
       b_A\big(t^{2l+2}/(B^C u)\big)
            \le C\left(\Delta(u)+mt^2+b_{A_0}(t)
                                      +\sum_{W\in\mathcal W} b_W(t)\right).
\]
Use \(u=2e^v,\ t=e^{-v}\) and integrate in \(v\) from zero to \(T\), first for finite \(T\).
The logarithmic height on the left starts at \(C\log B+\log 2\) and then increases with slope \(2l+3\).
The omitted part costs at most \(n(C\log B+\log2)\) in the original height.
The \(mt^2\) term has bounded integral, the root count integrates to \(J_T(A_0^\dagger)\) and the remaining integrals sum to at most \(C\log B\) by C2782.
This proves the second inequality in (4), also at infinity by monotone convergence.

## Current assessment

[Selected decision](#decision-reviewed-inverse-column-approximation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:54 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Same-height column and row estimates (1) and (2) for approximations with variable data, and the interval comparison (4) at fixed subgroup and multiplier data. |
| argument | [Argument](#argument) | Kernel inclusion for a multiplier block, continuity in measure, integration of the interval comparison with the width-independent estimate and the minimal-column specialization. |
| dependency | [C2782](Yin_C_A2782_v1.md#decision-reviewed-subgroup-elimination) | Elimination estimates (2) and (3), with the same transferred matrix throughout, arbitrary finite widths and the additional bound at a locally indicable root of bounded index. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Choice of minimal failure and single-column estimate (6). |
| support | [C2517 v2](Yin_C_A2517_v2.md#decision-reviewed-unrestricted-stabilizers) | Interval test and its comparison with an inverse in a different class of trials. |

### Decision reviewed-inverse-column-approximation

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:58 |
| status | proved |
| reason | I accept the variable-data approximation at each height and the separate interval comparison at fixed subgroup and multiplier data. R2771 checks the arbitrary widths, continuity through the measure closure and kernel projection before returning to a minimal failure. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Same-height column and row estimates (1) and (2) for approximations with variable data, and the interval comparison (4) at fixed subgroup and multiplier data. |
| argument | [Argument](#argument) | Kernel inclusion for a multiplier block, continuity in measure, integration of the interval comparison with the width-independent estimate and the minimal-column specialization. |
| dependency | [C2782](Yin_C_A2782_v1.md#decision-reviewed-subgroup-elimination) | Elimination estimates (2) and (3), with the same transferred matrix throughout, arbitrary finite widths and the additional bound at a locally indicable root of bounded index. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Choice of minimal failure and single-column estimate (6). |
| support | [C2517 v2](Yin_C_A2517_v2.md#decision-reviewed-unrestricted-stabilizers) | Interval test and its comparison with an inverse in a different class of trials. |
| review | [R2771](../audits/reviews/Yin_R_A2771_v1.md#finding) | Independent review of the full statement and argument using the specified estimates of C2782 and C1311. |
