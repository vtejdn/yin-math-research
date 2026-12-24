---
author: Yin
---

# Sharp rank guarantees and power bounds under free substitution

For a fixed matrix of coefficients, minimize rank over substitutions in the finite-dimensional base.
An arbitrary free substitution, even an unbounded one, retains this many singular values with quantitative control.
The cost of unboundedness enters through a single upper singular tail of the substitution.
For a projection in a free algebra the corresponding estimate holds simultaneously at all real input dimensions.

I derived the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) and [S3](../strategies/Yin_S_A0003.md#route).
They use [C1615](Yin_C_A1615_v1.md#statement) and the [weighted estimates of C1750](Yin_C_A1750_v1.md#arbitrary-tests-and-compact-sets).

## Statement

Take a family of bounded tuples satisfying the effective [input estimates of C1751](Yin_C_A1751_v1.md#input-estimates) in a first algebra.
Include matrix units for a fixed unital finite-dimensional base \(\mathcal B\) with algebraic trace weights, unnecessary for a scalar base.
Use a second von Neumann algebra free from the first over this base, with the same trace and conditional expectation as in [C1615](Yin_C_A1615_v1.md#statement).
Use the summed trace \(\mathrm t\).
For a matrix \(L\) write \(r_t(L)=\mathrm t\mathbf1_{(t,\infty)}(|L|)\), \(r=r_0\).
Allow arbitrary real parameters \(u\) and fixed polynomial matrices in the first tuple and adjoints with polynomial coefficients in \(u\) over the algebraic numbers.

All guarantees below hold on a finite refinement of the parts in the input estimates.
The guaranteed ranks and all constants and tests can be computed given the input data.
Use \(h(u)\) of the form in [C1750](Yin_C_A1750_v1.md#statement) with integral real polynomials.
Positive integer constants \(C\), positive rational exponents \(\alpha\) and a common weight can be chosen for the fixed lists.

### An arbitrary free matrix

Let \(A=[X_0,X_1]\) be such a polynomial matrix with \(n,k\ge1\) columns in its two blocks.
Write \(T(Y)=X_0+X_1Y\) for any \(k\)-by-\(n\) matrix \(Y\) affiliated to the second algebra.
Then the finite-valued semialgebraic function
\[
           \rho(u)=\min_{b\in M_{k,n}(\mathcal B)}r(T(b))
\]
gives the exact minimum possible rank over all such \(Y\).
For \(0<t\le1,\ M\ge1\),
\[
        \rho(u)-r_t(T(Y))
               \le r_M(Y)+ C h(u)^{-1}(1+M^2)t^\alpha .                \tag{1}
\]
If one prescribes the ball \(\|Y\|\le M\) with \(M\ge0\), the exact minimum is the corresponding minimum \(\rho_M(u)\) over the base ball.
For these \(Y\) we also have
\[
             \rho_M(u)-r_t(T(Y))
                          \le C h_1(u,M)^{-1}t^\alpha,                  \tag{2}
\]
where \(h_1\) uses the enlarged parameter list.

Thus a positive power bound at infinity on \(Y\) gives a positive power bound at zero on the top mass \(\rho(u)\) of the singular law of \(T(Y)\).
For every \(p>0\) the negative logarithmic moment of order \(p\) on this mass is bounded by
\[
       (4/\alpha)^p\,\mathrm t\big((\log^+|Y|)^p\big)
                       + C_p(1+|\log h(u)|^p),                         \tag{3}
\]
where the positive logarithm is zero at zero.
This bounds the entire positive spectrum whenever the rank is minimal.
In general neither a uniform estimate on the whole positive spectrum in a ball nor a power bound on the guaranteed mass independent of the upper tail outside a ball is possible.

### Free projections

Take \(\mathcal B=\mathbb C1\) and a polynomial matrix \(A\) of width \(N\ge1\).
Let \(P\) be any projection in the second matrix algebra \(M_N(\mathcal A_2)\) with \(\mathrm t(P)=s\in[0,N]\).
For \(0\le j\le N\) integral put
\[
  \rho_j^0(u)=\min_{\substack{Q\text{ ordinary projection}\\
                               \mathrm{Tr}(Q)=j}} r(A Q),
   \qquad
  \gamma_s(u)=s-\max_{0\le j\le N}\{\min(s,j)-\rho_j^0(u)\}.
\]
Then simultaneously for all \(s,P\) and \(0<t\le1\),
\[
                  \gamma_s(u)-r_t(A P)\le C h(u)^{-1}t^\alpha .         \tag{4}
\]
The guaranteed rank \(\gamma_s(u)\) is optimal when the second algebra has projections of all traces between zero and one, or for integral \(s\) with no such assumption.

## Argument

### Taking a minimum at zero

Use the following part of the proof of [C1750](Yin_C_A1750_v1.md#arbitrary-tests-and-compact-sets).
If a nonnegative semialgebraic \(R(v,t)\) on real parameters and \(t\ge0\) is lower semicontinuous and \(R(v,0)=f(v)\) has finite range, then
\[
              (f(v)-R(v,t))_+\le C h(v)^{-1} t^\alpha
                          \quad(0<t\le1).
\]
Indeed use integral sign tests deciding \(f\) and maximize the deficit times \(h\).
It tends uniformly to zero on each compact set \(h\ge a>0\) of fixed \(f\) by lower semicontinuity.
Outside the cutoff the weighted deficit is at most \(a\max f\).
The resulting semialgebraic supremum has effective power decay by the same one-variable argument.
The argument also works on a closed semialgebraic parameter domain such as \(M\ge0\).
All uses of finite-valued rank graphs, suprema and integral sign tests employ [real elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) as in C1750.

Apply the input estimates to \(T(b)\) with the real and imaginary coordinates of the base matrix \(b\) as extra variables.
This is a fixed list since all base matrix units can be included.
Let \(S(u,b,t)\) be the lower estimate for \(r_t(T(b))\), exact at zero.
Choose a continuous semialgebraic upper bound \(H(u)\ge1\) on the norms of \(A,X_1\) by summing bounds for their individual terms.
In [C1615 (3)](Yin_C_A1615_v1.md#substitution-on-a-bounded-graph) use the constants there with \(H(u)\) in place of these norms, writing them as \(C_0(u,M),B_0(u,M)\).
Increasing the scale on the right is permitted before applying \(S\).
Write \(d\) for the stated spectral value bound on the amplified base.
For \(q=t^{1/(2d+2)}\) and \(0\le q<1/4\) put
\[
 R(u,M,t)=
   \max\left(0,\ \min_{\|b_0\|\le1}
               S(u,M b_0,C_0(u,M)q)-B_0(u,M)q\right).
\]
Use zero when \(q\ge1/4\).
The minimum over the fixed compact ball preserves lower semicontinuity by subsequence extraction.
The value zero at the cutoff preserves it there.
The ball is semialgebraic by the fixed finite-dimensional matrix representation.
Thus \(R\) is nonnegative, semialgebraic, lower semicontinuous and a lower bound for all the upper counts on the ball, by C1615 for positive small scales.
At zero it gives the base minimum \(\rho_M(u)\), which C1615 proves is exact.
It has finite range by the original estimate.
Applying the preceding argument gives (2).

### Removing the bound on the ball

The minimum \(\rho\) over all base substitutions exists by the finite rank list and is semialgebraic.
Use signs deciding just \(\rho(u)\) in \(h(u)\).
The bounded semialgebraic function
\[
           \sup_{u,\ M\ge1}
              \frac{h(u)}{1+M^2}\big(\rho(u)-R(u,M,t)\big)_+
\]
tends to zero as \(t\downarrow0\).
Indeed discard \(h<a\) and \(M>a^{-1}\) at cost at most \(na\) for \(0<a<1\).
On each remaining compact piece of fixed \(\rho\) we have \(R(u,M,0)\ge\rho(u)\).
The previous subsequence proof applies even when this inequality is strict.
Using power decay of this supremum proves (1) on the ball.

For general \(Y\) put \(Y_M=Y\mathbf1_{[0,M]}(|Y|)\).
The two substitutions agree on a subspace of codimension \(r_M(Y)\) and on it the affiliated expression acts by the bounded substitution.
Intersect this subspace with the strict upper space for \(T(Y_M)\).
It loses at most \(r_M(Y)\) in dimension and is disjoint from the spectral space through \(t\) of \(|T(Y)|\), by the norm inequality there.
This proves (1).
First send \(t\) to zero and then \(M\) to infinity to get \(r(T(Y))\ge\rho(u)\).
A minimizing base matrix attains equality.

At \(t=e^{-v}\) take \(M=e^{\alpha v/4}\).
The mass through \(t\) in the top \(\rho(u)\) units of singular values, splitting a boundary atom if needed, is \((\rho(u)-r_t(T(Y)))_+\).
It is at most
\[
       r_{\exp(\alpha v/4)}(Y)+\min(n,2C h(u)^{-1}e^{-\alpha v/2}).
\]
A power estimate at infinity now gives the claimed power at zero.
Integrate against \(p v^{p-1}\,dv\) for \(v>0\) to obtain (3).
For the second summand split at \(v_0=(4/\alpha)\log(2C/h(u))\), beyond which it is bounded by \(e^{-\alpha v/4}\).
Strict and closed endpoints give identical integrals.

For the first limitation take \(T(Y)=Y\) on one scalar coordinate and positive constants tending to zero inside the unit ball.
For the second take scalar base and
\[
           X_0=I_2,\qquad X_1=\binom{x}{0}
\]
where \(x\) is the group generator on \(\mathbb Z\).
This coefficient tuple satisfies the input estimates by [C1752](Yin_C_A1752_v1.md#statement) starting with the scalar family.
Every ordinary row \(b\) gives rank two since \(1+x b_1\) vanishes on at most one point of the circle.
But the row \(Y=(0,M)\) gives a shear with singular product one and largest singular value at least \(M\) at each phase.
Its count through \(1/M\) is at least one.
Scalar matrices in the second algebra suffice for both examples.

### All projection dimensions

For each \(j\) use the input estimates for \(A Q\) with the entries of \(Q\) as extra parameters, then minimize the lower estimate over ordinary rank \(j\) projections.
This gives a lower semicontinuous semialgebraic bound \(S_j(u,t)\) exact at zero for the minimum count, by compactness as before.
Thus \(\rho_j^0-S_j\le C h(u)^{-1}t^\alpha\) for each \(j\), with a common choice for the finite list.
Apply [C1615 (1)](Yin_C_A1615_v1.md#a-free-subspace-of-any-dimension).
For \(0<q<1\) and \(t=q^{2N+2}\) it gives
\[
          s-r_t(A P)\le
             \max_j\{\min(s,j)-S_j(u,q)\}+B_1(u)q ,
\]
where \(B_1\) is the stated error constant with a polynomial norm majorant as above.
The maximum can use all \(j\), since the neighboring integers are included.
To absorb \(B_1\), use the trivial upper bound \(N\) on the deficit \(\gamma_s-r_t(AP)\).
Take a rational \(0<\epsilon\le1\) so small that \(B_1(u)^\epsilon\le C'(1+\|u\|^2)\).
Then \(\min(N,B_1(u)q)\le N^{1-\epsilon} B_1(u)^\epsilon q^\epsilon\), giving (4) after decreasing the exponent.
The endpoint \(t=1\) follows by increasing \(C\).
At zero the exact comparison of [C1615 (2)](Yin_C_A1615_v1.md#a-free-subspace-of-any-dimension) proves optimality under the stated assumptions.
Indeed its neighboring integers give the same maximum, as extending \(Q\) can raise the rank by at most the added dimension and restriction cannot raise it.

## Current assessment

[Selected decision](#decision-reviewed-free-guarantees)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:47 |
| status | open |
| reason | The minimum rank assertions and the bounds through changes of rank await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal guaranteed ranks, bounds (1)–(4) for free matrices and subspaces and limitations. |
| argument | [Argument](#argument) | Weighted compact minima, varying norm cutoff, truncation of affiliated matrices, moment estimate, examples and projection comparisons. |
| dependency | [C1615](Yin_C_A1615_v1.md#decision-reviewed-free-subspaces) | Free substitution in balls and on projections of any trace. |
| dependency | [C1750](Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Weighted compactness, power estimate and effective integral sign tests. |
| dependency | [C1752](Yin_C_A1752_v1.md#decision-reviewed-central-transfer) | Effective input estimates for a circle unitary in the shear example. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective minimization and parameter tests. |
| support | [C1751](Yin_C_A1751_v1.md#input-estimates) | Definition of the input estimates. |

### Decision reviewed-free-guarantees

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:51 |
| status | proved |
| reason | I accept the proof after R1718 checked the two compactness arguments, the unbounded cutoff and the projection comparison with effective real algebraic input data. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal guaranteed ranks, bounds (1)–(4) for free matrices and subspaces and limitations. |
| argument | [Argument](#argument) | Weighted compact minima, varying norm cutoff, truncation of affiliated matrices, moment estimate, examples and projection comparisons. |
| dependency | [C1615](Yin_C_A1615_v1.md#decision-reviewed-free-subspaces) | Free substitution in balls and on projections of any trace. |
| dependency | [C1750](Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Weighted compactness, power estimate and effective integral sign tests. |
| dependency | [C1752](Yin_C_A1752_v1.md#decision-reviewed-central-transfer) | Effective input estimates for a circle unitary in the shear example. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective minimization and parameter tests. |
| support | [C1751](Yin_C_A1751_v1.md#input-estimates) | Definition of the input estimates. |
| review | [R1718](../audits/reviews/Yin_R_A1718_v1.md#finding) | Independent inspection of both minimum ranks, all four estimates and examples for real algebraic input data. |
