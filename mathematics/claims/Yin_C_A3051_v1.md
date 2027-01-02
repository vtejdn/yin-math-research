---
author: Yin
---

# A sharp logarithmic moment estimate from lower cuts of successive averages

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I considered on 2 January 2027 UTC how to use the even powers in C3048 without an integrable left inverse of a finite matrix.
One can estimate all the changes of square root along a single interval by adjoining one row at a time.
Using the same interval for many spectral cutoffs saves a factor that would be lost by a pointwise tail bound.

## Statement

### A lower spectral bound in measure

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
Let \(\rho\) be a trace-preserving automorphism and \(A\in M\) an injective positive contraction.
Write
\[
           S_n=\frac1n\sum_{j=0}^{n-1}\rho^j A,\qquad
           D=(\rho A)^{1/2} A^{-1/2}.
\]
The product defining \(D\) is taken in the affiliated algebra.
For some constants \(\delta,C,c,\epsilon>0\) assume
\[
               \tau\mathbf1_{[0,\delta]}(S_n)
                               \le C\exp(-c n^\epsilon)
                                         \quad(n\ge1).                \tag{1}
\]
For \(Z\ge0\) affiliated and \(\alpha\ge0\) set
\[
       I_\alpha(Z)=\int_0^\infty
                      \frac{\tau\mathbf1_{(t,\infty)}(Z)}
                           {(\log(e+t))^\alpha}\,dt .
\]
Then
\[
     I_{\alpha+1/\epsilon}(-\log A)
         \le C_1\big(1+ I_\alpha((\log|D|)_+)\big) ,                  \tag{2}
\]
where \(C_1\) depends only on \(\alpha,\delta,C,c,\epsilon\).
Only the positive part of the logarithm of the relative operator enters the bound.

In particular, when \(\epsilon=1\) and \(\tau(\log|D|)_+<\infty\),
\[
     \int_1^\infty \frac{\tau\mathbf1_{[0,e^{-t}]}(A)}
                                {\log(e+t)}\,dt<\infty,\qquad
     \liminf_{t\to\infty}t\,\tau\mathbf1_{[0,e^{-t}]}(A)=0.            \tag{3}
\]
Finiteness on the right in (2) always gives all moments of \(-\log A\) of positive order below one.

### Sharpness

For every \(\alpha\ge0,\ \epsilon>0\), a single commutative example satisfies (1) with this \(\epsilon\), has finite right hand side in (2) and has
\[
              I_\beta(-\log A)=\infty
                   \qquad(0\le\beta<\alpha+1/\epsilon).
\]
Thus (3) alone cannot give a finite ordinary logarithmic integral, even in the presence of (1) and integrability of both signs of the relative logarithm for \(\alpha=0,\ \epsilon=1\).
The example uses a general positive contraction, with no integral group ring or scaled identity requirement.

## Argument

### Adjoining the translates

Use the sum of copies of \(\tau\) on auxiliary matrices, denoted by \(\mathrm t\).
Let \(B_n\) have a single block column, with rows
\[
               B_{n,j}=(\rho^j A)^{1/2} A^{-1/2},
                              \qquad 0\le j<n.
\]
It starts with the identity.
Each new row is obtained by multiplying the previous one on the left by \(\rho^j D\) when the previous row has index \(j\).
Consequently
\[
         (B_n A^{1/2})^* (B_n A^{1/2})=n S_n .
\]
For \(t\) large enough that \(e^{-t/2}<\delta\), this gives
\[
    \tau\mathbf1_{[0,e^{-t}]}(A)
       \le C\exp(-c n^\epsilon)
                  +\tau\mathbf1_{(t/4,\infty)}(\log |B_n|).            \tag{4}
\]
Indeed on the low space of \(A\) require that \(A^{1/2}\) take its values in the space \(|B_n|\le e^{t/4}\).
This costs at most the last trace in (4), by the rank of the composition with the complementary projection.
The squared norm of \(B_n A^{1/2}\) on the remaining space is at most \(e^{-t/2}\).
Its dimension is at most the low trace in (1), by intersection with the higher spectral space.
These are the projection arguments of C1311, also valid for rectangular matrices over \(M\).

### An integrated estimate for a fixed number of rows

Put
\[
             H=\tfrac12\log(I+|D|^2),\qquad
             F(v)=\tau\mathbf1_{(v,\infty)}(H).
\]
For \(0<r<b\) we claim
\[
    \int_r^b \tau\mathbf1_{(t/4,\infty)}(\log|B_n|)\,dt
                 \le 6 n\int_{r/(8n)}^b F(v)\,dv .                  \tag{5}
\]
First replace \(D\) by a bounded operator \(D_b\) with the same polar unitary and
\[
            |D_b|=\min\{|D|,\sqrt{e^{2b}-1}\}.
\]
Use its translates at every step to obtain \(\widehat B_j\), \(1\le j\le n\).
At step \(j\), going from \(j\) to \(j+1\) rows, one left factor acts by retaining the first \(j\) coordinates and appending \((\rho^{j-1}D)\) applied to the last coordinate.
Its change on replacing \(D\) has rank at most \(F(b)\).
Telescoping the product changes \(B_n\) by rank at most \(n F(b)\), since a matrix product has rank at most either factor's rank by its range and kernel.
For any singular threshold the corresponding upper traces then differ by at most \(nF(b)\), by intersecting with the kernel of the difference.
Thus the integrated cost of the replacement is at most \(n b F(b)\).

Write \(L_j=\log|\widehat B_j|\).
In the polar decomposition \(\widehat B_j=V_j|\widehat B_j|\), the column \(V_j\) is an isometry and \(|\widehat B_j|\ge I\) since the first row is the identity.
Let \(T_j\) denote the bounded factor adjoining the next row.
Then \(T_j^* T_j\) is the identity except for its last diagonal block
\(I+\rho^{j-1}(|D_b|^2)\).
Put \(X_j=|T_j V_j|\ge I\).
By compression the upper traces of \(\log X_j\) at nonnegative thresholds are bounded by those of \(\min(H,b)\).
In detail the image under \(V_j\) of a subspace above the threshold for \(X_j^2\) must meet the space at or below it for \(T_j^* T_j\) trivially.
The other diagonal blocks contribute zero above thresholds at least one.
Here using \(\mathrm t\) on the larger matrix avoids a factor of \(j\).

We have
\[
            L_{j+1}=\log\left|X_j\left(\widehat B_j^*\widehat B_j\right)^{1/2}\right| ,
\]
where the product inside the absolute value is \(X_j\) times \(|\widehat B_j|\).
By C1681 (1), for \(u\ge0\),
\[
        \tau(L_{j+1}-L_j-uI)_+
                 \le \tau(\log X_j-uI)_+
                 \le\int_u^b F(v)\,dv\qquad(u\le b).
\]
For sums of selfadjoint operators the trace of the positive part is subadditive, by taking the trace against the positive spectral projection of the sum.
Since \(L_1=0\), sum with \(u=r/(8n)\) to obtain
\[
                \tau(L_n-rI/8)_+\le n\int_{r/(8n)}^b F(v)\,dv .
\]
The integral for the clipped column in (5) is at most four times this last bound, by integration starting at \(r/4\) in the spectral variable.
Finally \(b F(b)\le 2\int_{b/2}^b F(v)\,dv\).
This gives (5) including the rank cost.

### Choosing one column on each interval of cuts

For \(j\) sufficiently large take
\[
        r_j=\exp(2^j),\qquad b_j=r_{j+1},\qquad
        n_j=\left\lceil(3\log b_j/c)^{1/\epsilon}\right\rceil .
\]
Choose the initial \(j\) depending only on the stated constants so that (4) applies and \(r_j/(8n_j)\ge r_{j-1}\).
The integral from \(r_j\) to \(b_j\) of the first term of (4) is at most \(C b_j^{-2}\).
On this whole interval the denominator in (2) is at least \(2^{j(\alpha+1/\epsilon)}\), while \(n_j\le C_2\,2^{j/\epsilon}\).
By (5) the second term, integrated with the weight in (2), therefore costs at most
\[
         C_3 2^{-j\alpha}\int_{r_{j-1}}^{r_{j+1}} F(v)\,dv
              \le C_4\int_{r_{j-1}}^{r_{j+1}}
                                  \frac{F(v)}{(\log(e+v))^\alpha}\,dv .
\]
The enlarged intervals have bounded overlap.
The initial integral is bounded by the initial length, and \(H\le(\log|D|)_++(\log2)I/2\) by scalar calculus.
Translation by this constant costs at most the constant in \(I_\alpha\) since the weight is decreasing.
This proves (2), with no effect from the countably many possible threshold atoms.

For (3) use \(\int^\infty dt/(t\log(e+t))=\infty\).
For \(0<q<1\), the weight \(q t^{q-1}\) at large \(t\) is bounded by a constant times any fixed negative power of \(\log(e+t)\), giving the assertion by integration of tails.

### A union of finite cycles

Take one cycle of length \(2m\) for each integer \(m\ge3\), with total probability \(p_m\) proportional to \(\exp(-m^\epsilon)\), equally divided on that cycle.
Use the probability algebra with \(\rho\) given by one step of the cyclic permutations.
Put
\[
              h_m=\frac{\exp(m^\epsilon)m^{\alpha\epsilon}}
                               {(\log m)^2}.
\]
On \(m\) consecutive points put \(A=e^{-h_m}\) and on the rest put \(A=1\).
If \(n\ge4m\), the complete cycles within any \(n\) successive steps contribute at least \(n/4\) entries equal to one, since discarding a last incomplete cycle costs less than \(2m\) entries.
Thus with \(\delta=1/8\) the low trace of \(S_n\) is bounded by \(\sum_{m>n/4}p_m\).
This is at most \(C\exp(-c n^\epsilon)\) by reserving half the exponent to sum over \(m\).
On each cycle the positive part of the logarithm of \(|D|\) equals \(h_m/2\) at one point and zero elsewhere.
The negative part of the logarithm has the same law.

For fixed \(\beta\ge0\), the integral of \((\log(e+t))^{-\beta}\) from zero to \(x\) is comparable to \(x(\log(e+x))^{-\beta}\) for large \(x\).
Use the last half for a lower bound and split at \(\sqrt x\) for an upper bound.
Both \(\log(e+h_m)\) and \(\log(e+h_m/2)\) are comparable to \(m^\epsilon\) for large \(m\).
Hence the contribution to \(I_\alpha((\log|D|)_+)\) is comparable to \(1/(m(\log m)^2)\).
That to \(I_\beta(-\log A)\) is comparable to \(m^{(\alpha-\beta)\epsilon}/(\log m)^2\).
Summation proves sharpness.

The local search covered relative logarithms, product cutoffs, cocycle bounds and averages of translates, including the literature entries on operator cocycles.
Following the public ACME directory check, I also looked for moment bounds on transfer functions from logarithmic changes and spectral estimates on averages.
I found no direct estimate of the form (2).
The proof uses the existing relative logarithm inequality on the square compression at each step.

## Current assessment

[Selected decision](#decision-reviewed-successive-averages)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:16 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted integral for a positive contraction from a stretched exponential estimate on its successive averages and a one-sided relative moment. The weight exponent is optimal for every pair of parameters. |
| argument | [Argument](#argument) | Adjoining a row, controlling the logarithmic increment by compression, integrating over a common interval before increasing the number of rows, and a commutative example on finite cycles. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | One-sided inequality (1) for the positive trace above a threshold after left multiplication. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Rank intersections, compression and the elementary product comparison for affiliated operators. |
| support | [C3048](Yin_C_A3048_v1.md#decision-reviewed-successor-swap) | The relative change at an even power that motivates the estimate. |

### Decision reviewed-successive-averages

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:20 |
| status | proved |
| reason | The trace of each new positive logarithmic increment costs at most the corresponding integral for one row above the threshold. On each interval of cuts the rank and trace costs sum with the stated weight. R3046 verifies the common choice of rows and the finite cycles giving sharpness. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted integral for a positive contraction from a stretched exponential estimate on its successive averages and a one-sided relative moment. The weight exponent is optimal for every pair of parameters. |
| argument | [Argument](#argument) | Adjoining a row, controlling the logarithmic increment by compression, integrating over a common interval before increasing the number of rows, and a commutative example on finite cycles. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | One-sided inequality (1) for the positive trace above a threshold after left multiplication. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Rank intersections, compression and the elementary product comparison for affiliated operators. |
| support | [C3048](Yin_C_A3048_v1.md#decision-reviewed-successor-swap) | The relative change at an even power that motivates the estimate. |
| review | [R3046](../audits/reviews/Yin_R_A3046_v1.md#finding) | Independent review of the column construction, both cutoff errors, the summation over intervals, sharpness and the limits of the application. |
