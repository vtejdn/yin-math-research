---
author: Yin
---

# Small spectral values of repeated independent rows with a common column space

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I considered on 2 January 2027 UTC a simultaneous test by many rows in place of one choice in [C2991](Yin_C_A2991_v1.md#two-arrays-in-one-action).
For copies in different tensor factors the matrix indices are still shared, and the Gram matrices need not commute.
Using separate copies to estimate different entries gives a comparison with scalar laws that keeps the exact exponential rate, even for the common kernel.

## Statement

### Repeated copies

Let \((\mathcal A,\tau)\) be a finite von Neumann algebra with a faithful normal tracial state.
For \(m\ge1\) take any positive contraction \(B\in M_m(\mathcal A)\).
Use the spatial tensor power with its product trace \(\tau_n\), and normalize the trace also on the single matrix factor, writing \(\sigma_n=\operatorname{tr}_m\otimes\tau_n\).
Superscript \((i)\) places every entry in tensor factor \(i\), keeping the same matrix indices.
Put
\[
  B[n]=\frac1n\sum_{i=1}^n B^{(i)},\qquad
                   F_n(t)=\sigma_n\mathbf1_{[0,t]}(B[n]).
\]
For a unit vector \(v\in\mathbb C^m\) put \(B_v=v^* Bv\in\mathcal A\), let \(\mu_v\) be its spectral law, and denote by \(F_{v,n}(t)\) the probability that the arithmetic mean of \(n\) independent samples from \(\mu_v\) is at most \(t\).

For \(t\ge0,\ \delta>0\), put \(d=m^2\) and choose an integer \(l\ge(12d/\delta)^2\).
Whenever \(n\ge(d+1)l\), set \(N=n-dl\).
Then
\[
       \frac1m\sup_v F_{v,n}(t)\ \le\ F_n(t)\
           \le\ \frac{2(t+\delta)}{\delta}\sup_v F_{v,N}(t+\delta).
                                                                         \tag{1}
\]
The lower bound holds for every \(n\).
The constants are independent of the algebra and of the entries of \(B\).

### The rate and the kernel

For every \(t\ge0\), and even if \(t_n\ge t\) tends to \(t\),
\[
 \lim_{n\to\infty} F_n(t_n)^{1/n}
         =\max_{\|v\|=1}\inf_{\lambda\ge0}
                              e^{\lambda t}\tau(e^{-\lambda B_v}).    \tag{2}
\]
In particular for **any** sequence \(t_n\ge0\) tending to zero the right hand side is
\[
                      \rho(B)=\max_{\|v\|=1}\tau\mathbf1_{\{0\}}(B_v).
                                                                         \tag{3}
\]
This covers \(t_n=0\) itself.
If \(B=X^*X\) for a rectangular contraction \(X\) with \(m\) columns, the kernel of \(B[n]\) is the intersection of the kernels of the \(X^{(i)}\).
Thus its rate is found by testing just scalar combinations of the columns of \(X\).

For a nonempty family \(\mathscr B\) of such \(B\) of a single size \(m\), with possibly different tracial algebras, put
\[
         \rho_*=\lim_{u\downarrow0}\sup_{B\in\mathscr B,\,v}\mu_v([0,u]).
\]
For \(t_n>0\) tending to zero,
\[
              \lim_{n\to\infty}
                \left(\sup_{B\in\mathscr B} F_n(t_n)\right)^{1/n}
                                      =\rho_* .                     \tag{4}
\]
For nonnegative \(t_n\to0\) the upper bound by \(\rho_*\) still holds.
Equality holds also then if the set of laws \(\mu_v\) over the family is weakly compact.
For a family without that compactness the conclusion at zero may fail.

## Argument

### Testing a scalar direction

Compression of \(B[n]\) by the isometry \(\xi\mapsto v\otimes\xi\) gives the average of \(n\) commuting copies of \(B_v\), with ordinary independent laws by the product trace.
The map taking the lower spectral subspace of the compression at \(t\) into the full space by that isometry and then projecting onto the lower spectral subspace of \(B[n]\) at \(t\) is injective.
A nonzero vector in its kernel would have Rayleigh quotient both at most \(t\) and strictly greater than \(t\).
Taking support traces of this column map, using the summed trace on the output before dividing by \(m\), proves the lower bound in (1).

### Estimating all entries in a symmetric state

Write
\[
                   B=\sum_{j=1}^d M_j\otimes T_j
\]
with self-adjoint contractions \(M_j\in M_m(\mathbb C)\), \(T_j\in\mathcal A\).
Take the diagonal entries and then the real and imaginary parts of the entries above the diagonal, with their corresponding matrix units or Hermitian pairs of matrix units.
There are \(m^2\) terms.
Each entry has norm at most one by compression to an input and an output coordinate.

Fix \(Q=\mathbf1_{[0,t]}(B[n])\) and \(p=\sigma_n Q\), and assume \(p>0\).
Use the state \(\varphi(Y)=\sigma_n(QY)/p\).
It is invariant under every permutation of the \(n\) tensor factors since the average, its spectral projection and the trace are invariant.
In this state the sites need not be independent.

Give each \(j\) a disjoint sample of \(l\) sites, reserving the last \(N\ge l\) sites as a common remainder.
Let \(A_j\) be the average of \(T_j\) on its sample and \(D_j\) its average on the remainder.
Suppress the identity on the matrix factor when evaluating scalar operators in \(\varphi\).
By exchangeability,
\[
 \varphi((A_j-D_j)^2)
       = (1/l+1/N)
            \big(\varphi((T_j^{(1)})^2)-
                         \varphi(T_j^{(1)}T_j^{(2)})\big)\le4/l .     \tag{5}
\]
Indeed the diagonal terms all agree, the terms with two distinct indices all agree, and the coefficients of the distinct-site terms after subtraction sum to \(-1/l-1/N\).
This is where using disjoint sites matters.
Also
\[
               \varphi\Big(\sum_j M_j\otimes D_j\Big)
                           =\varphi(B[n])\le t
\]
by the same symmetry.

### Choosing a direction from the samples

Round each \(A_j\) by spectral calculus to a self-adjoint \(\widetilde A_j\) with finitely many values in \([-1,1]\) and norm error at most \(1/\sqrt l\).
The rounded operators commute because their samples are disjoint.
By (5),
\[
             \varphi((\widetilde A_j-D_j)^2)^{1/2}\le3/\sqrt l .
\]
Write \(E_y\) for the joint spectral projections on the sampled sites, with \(y=(y_1,\ldots,y_d)\) their assigned values.
For each \(y\) choose a scalar unit vector \(v_y\) minimizing the form of \(\sum_j y_j M_j\) and denote the least eigenvalue by \(\lambda_y\).
Put \(\Lambda=\sum_y\lambda_y E_y\).
We have
\[
  I_m\otimes\Lambda\le\sum_j M_j\otimes\widetilde A_j,\qquad
                   \varphi(\Lambda)\le t+3d/\sqrt l ,
\]
where the second assertion uses Cauchy–Schwarz against each contraction \(M_j\) and the preceding error bound.
No positivity of the rounded matrix is required.

Now put \(R_j=\sum_y(v_y^* M_j v_y)E_y\), a self-adjoint contraction.
With the sampled factors placed before the remaining factors, put
\[
    Z=\sum_j R_j D_j
      =\sum_y E_y\otimes
              \left(\frac1N\sum_{i=1}^{N} B_{v_y}^{(i)}\right).
\]
Here the copies on the right are numbered within the remainder, and the product \(R_jD_j\) uses the disjoint sets of sites.
This is a positive contraction.
Since \(\sum_j R_j\widetilde A_j=\Lambda\), Cauchy–Schwarz again yields
\[
                    \varphi(Z)\le t+6d/\sqrt l\le t+\delta/2 .
\]
This choice of direction uses only sampled sites, leaving the full product trace available on the remaining ones.

Let \(E=\mathbf1_{[0,t+\delta]}(Z)\).
By positivity,
\[
           \frac{\delta}{2(t+\delta)}
               \le\varphi(E)=\frac{\sigma_n(Q(I_m\otimes E))}{p}
               \le\frac{\tau_n(E)}p .
\]
The last step follows by taking the trace after compression to \(I_m\otimes E\).
The spectral projection of the displayed direct sum for \(Z\) gives
\[
              \tau_n(E)=\sum_y \tau_{dl}(E_y) F_{v_y,N}(t+\delta).
\]
The weights add to one.
This proves the upper bound in (1).

### Taking the limit at a fixed threshold

For a probability law \(\mu\) on \([0,1]\) define
\[
             R_\mu(t)=\inf_{\lambda\ge0}
                       e^{\lambda t}\int e^{-\lambda x}\,d\mu(x) .
\]
If \(P_n^\mu(t)\) is the corresponding scalar probability for the mean, then
\[
         P_n^\mu(t)\le R_\mu(t)^n,\qquad
               \lim_{n\to\infty} P_n^\mu(t)^{1/n}=R_\mu(t).         \tag{6}
\]
The first inequality follows by taking the expectation of the exponential of \(\lambda\) times the sum of the differences \(t-X_i\).
The second is the one-sided [Cramér theorem in Norris, Theorem 6.1.1, p. 33](../literature/pdf/Nor26.pdf#page=33) for the bounded independent real variables \(-X_i\), of common law the reflection of \(\mu\), at threshold \(-t\).
This use is for \(t\le\int x\,d\mu(x)\).
For larger \(t\) the weak law gives probability tending to one and convexity gives \(R_\mu(t)=1\).
At the lower endpoint \(t\) of the support the event requires every variable to equal \(t\), and the infimum is \(\mu(\{t\})\) by bounded convergence.
Below the endpoint both sides vanish.
These cases also cover a point mass at zero.

The function \(R_\mu(t)\) is jointly upper semicontinuous in weak convergence of laws and the threshold because it is an infimum of continuous functions.
For fixed \(B\), the map \(v\mapsto\mu_v\) is weakly continuous by norm continuity of the compression and continuous functional calculus on \([0,1]\).
The maximum of \(R_{\mu_v}(t)\) on the unit sphere is therefore attained.
It is nondecreasing and right continuous in \(t\).
Indeed for thresholds decreasing to \(t\) take a converging subsequence of maximizing vectors and apply upper semicontinuity.

For \(t_n\ge t\) use the lower bound in (1) at \(t\) and (6) at each fixed \(v\).
For the upper bound fix \(\delta>0\), use \(t_n\le t+\delta\) eventually and apply (1) with this same \(\delta\) and fixed \(l\).
By (6) the upper limit of the \(n\)-th roots is at most \(\max_v R_{\mu_v}(t+2\delta)\), since \(N/n\to1\).
Let \(\delta\downarrow0\).
This proves (2).
At zero, letting \(\lambda\to\infty\) gives exactly the atom, proving (3).
The kernel statement follows by summing the nonnegative squared norms of the copies of \(X\).

### Families at zero

For the uniform upper bound take the same \(l,N\) at fixed \(\delta>0\).
For every \(u>0,\lambda>0\) the scalar bound gives
\[
          R_{\mu_v}(2\delta)\le e^{2\lambda\delta}
                           \big(\mu_v([0,u])+e^{-\lambda u}\big).
\]
Thus (1) for \(t_n\le\delta\) eventually gives the same upper bound for the upper limit of the \(n\)-th roots, with the supremum of the masses over the family on the right.
Let \(\delta\downarrow0\), then \(\lambda\to\infty\), then \(u\downarrow0\).
For \(t_n>0\) the lower bound in (1) gives at least \(m^{-1}\mu_v([0,t_n])^n\) for every \(B,v\), proving (4) after taking the supremum.
If the collection of laws is weakly compact, it contains a law with an atom at zero of mass \(\rho_*\).
Indeed choose laws approaching the successive suprema at thresholds \(1/j\) and take a convergent subsequence.
For every \(u>0\) the limiting law puts mass at least \(\rho_*\) on the closed interval \([0,u]\), by upper semicontinuity of the mass of closed sets.
Now use continuity from above.
The same lower proof then works even at zero.
For \(m=1\) and the scalars \(1/j,\ j\ge1\), the family has \(\rho_*=1\) while every kernel is zero.

I checked the [bounded case of the scalar comparison](../audits/literature/Nor26/readme.md#yin), including the use of an atom at a support endpoint.
The search for a simultaneous matrix estimate covered the local rank tests on different tensor factors, the local literature notes on approximately commuting operators, public project discovery, and external searches on quantum averages, large deviations and common zero spaces.
I found no direct comparison of the form (1) for this use of a shared matrix factor.
The proof of (1) needs only disjoint samples, permutation invariance and trace estimates.

## Current assessment

[Selected decision](#decision-reviewed-independent-rows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T00:44 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A finite comparison with scalar independent means, the exact exponential rate at each lower threshold, and the kernel and moving-threshold limits for fixed inputs and families. |
| argument | [Argument](#argument) | Sampling on disjoint factors in the state of the low projection, choosing a direction on the rounded samples, testing on the remaining copies and using the one-sided scalar limit. |
| dependency | [Nor26, Theorem 6.1.1](../literature/pdf/Nor26.pdf#page=33) | The one-sided rate in (6) applied to a bounded reflected scalar variable, at and above its mean. |
| support | [C2991](Yin_C_A2991_v1.md#decision-reviewed-two-selections) | Motivation for testing many rows simultaneously. |

### Decision reviewed-independent-rows

| Field | Value |
| --- | --- |
| date | 2027-01-02T00:49 |
| status | proved |
| reason | Sampling on separate tensor factors bounds the trace of the low spectral space by a scalar probability with a fixed number of copies removed. This preserves the exponential rate even at zero. Compactness is needed for the stated extension to families at exactly zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A finite comparison with scalar independent means, the exact exponential rate at each lower threshold, and the kernel and moving-threshold limits for fixed inputs and families. |
| argument | [Argument](#argument) | Sampling on disjoint factors in the state of the low projection, choosing a direction on the rounded samples, testing on the remaining copies and using the one-sided scalar limit. |
| dependency | [Nor26, Theorem 6.1.1](../literature/pdf/Nor26.pdf#page=33) | The one-sided rate in (6) applied to a bounded reflected scalar variable, at and above its mean. |
| support | [C2991](Yin_C_A2991_v1.md#decision-reviewed-two-selections) | Motivation for testing many rows simultaneously. |
| support | [C1971](Yin_C_A1971_v1.md#decision-reviewed-row-directions) | Related exact-kernel rate under the conditions on sublists in its row test. |
| review | [R2985](../audits/reviews/Yin_R_A2985_v1.md#finding) | Independent review of every assertion and the full proof, the exchangeable state and normalization, and the bounded one-sided scalar limit in Norris. |

For comparison, [C1971 (2)](Yin_C_A1971_v1.md#the-system-without-the-row-coefficients) already gives a kernel rate and finer finite-size bounds for its list on a module of dimension one with the proper sublist assumption.
In the scalar group case one can take the row with the indicated signs, divide by its norm, and use its Gram here.
The common-kernel trace in the present convention then divides that earlier dimension by the number of columns, which leaves the rate unchanged.
Our comparison needs no sublist assumption and also treats positive thresholds and general positive contractions.
It does not recover the finer decomposition by exceptional directions of C1971.
