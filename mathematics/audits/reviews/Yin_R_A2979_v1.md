---
author: Yin
---
# Relative logarithms under conditional expectation

## Finding

At 2027-01-02T00:04 UTC, a separate agent for Yin independently reviewed the full [statement](../../claims/Yin_C_A2986_v1.md#statement) and [argument](../../claims/Yin_C_A2986_v1.md#argument) of C2986 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, the Task contract, the indicated upstream inputs and the source passages in isolation from development discussions, assessments and earlier reviews.
I find the argument valid throughout its stated scope, including the extended limits.

### Relative operator and the two kernels

Faithfulness applied to \(QXQ\) gives \(X^{1/2}Q=0\).
The map \(Y^{1/2}\xi\mapsto X^{1/2}\xi\) is therefore well defined, and \(X\le mY\) gives an extension to \((I-Q)\mathcal H\) with norm at most \(\sqrt m\).
Its Gram operator there and the identity on \(Q\mathcal H\) give the asserted bound since \(m\ge1\).
Self-adjointness fixes both off-diagonal blocks at zero.
Density gives uniqueness, hence commutant invariance, and the same reasoning applies to \(ET\) by bimodularity.
This includes \(X=Y=0\), when \(T=I\).

Differentiation is locally dominated for \(v>0\).
In the second resolvent expansion, \(E(X-Y)=0\) kills the trace of the linear term and the remaining product is exactly the square of the stated \(L^2\) norm after tracing.
The endpoint at infinity vanishes.
Multiplying back costs at most \((\|X\|+v)^{3/2}\), so integration of \((\|X\|+v)^{-3}\) gives the factor \(1/2\) in (1) and strict positivity for \(X\ne Y\).
For \(A=X,Y\) the ratios \(\log(x+s)/\log(1/s)\) are uniformly bounded on \([0,\|A\|]\) for \(0<s\le1/2\) and converge to minus the indicator of zero.
Thus unequal kernels force divergence, with coefficient \(1/2\) in the rank-one example.

### Convergence and truncation

At positive \(s\) the [C1192 v1 congruence calculation](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) applies to \(H=X_s\) and \(cY_s^{-1/2}\ge I\) for \(c=\sqrt{\|Y_s\|}\).
The scalar terms cancel, giving \(-\tau\log T_s=D_s\).
The strong limit in (5) is \((I-Q)T(I-Q)+Q=T\).
The uniform bound \(m\) gives convergence of the trace laws against continuous functions, including \(\log^+\).

For (6), if a nonzero vector in the lower subspace maps to zero, its \(H_s\)-image either lies strictly above the cutoff or vanishes.
In the latter case the Rayleigh quotient is \(1>u\), so both cases contradict the lower subspace condition.
The polar part therefore compares the two projection traces without requiring closed range.
In the space \([0,m]\) the boundary of \([0,e^{-t}]\) at \(t>0\) consists only of \(e^{-t}\).
Even an atom at zero leaves almost-everywhere convergence in \(t\) intact.
Integrating these tails gives the negative logarithmic moment, including infinite cost at zero.
Domination by (6) in the finite case and Fatou's inequality in the infinite case justify the full limit.

For equal kernels the common \(\tau(Q)\log s\) cancels at each positive \(s\).
Off that kernel the two integrals decrease to their omitted-zero values.
If the right integral for \(Y\) tends to \(-\infty\), the left one for \(X\) is bounded above by it at every stage.
Otherwise subtraction of \(D\) from a finite number is defined even for infinite cost.
This proves (2) also when the ordinary determinants both vanish.

### Second normalization and moments

The product \(Y_0^{1/2}R\) is injective with dense range since \(R\) is positive injective and \(Y_0^{1/2}\) boundedly invertible.
Its modulus is \(\widehat Y^{1/2}\) by bimodularity.
Thus the polar factor is unitary and cancellation by density in the two expressions for \(\widehat X\) needs no bounded inverse of \(R\).
For [C1327 v1 (3)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) take the three contractions \(Y_0^{-1/2}/c,P,Y_0^{-1/2}/c\) with \(c=\|Y_0^{-1/2}\|\).
The equal split and the full cutoffs tend monotonically to the same sum of costs, including any infinite term from \(P\).
Removing \(2\log c\) gives the first line of (3) since \(\epsilon I\le Y_0\le I\).
The upstream cutoff argument uses multiplicativity only on bounded invertibles before passing to continuous truncations.

Expansion by \(Y_0^{-1/2}\) and the strict upper spectral inequality prove injectivity of the comparison map for every \(u\ge0\), including zero.
In (4) equality of kernels excludes the missing zero direction in both comparisons.
Simultaneous vanishing of the two column entries would force a Rayleigh quotient strictly above \(e^{-t-v}\).
Taking the sum of the two target traces gives the first bound, and \(X\le mY\) gives the reverse threshold \(me^{-t}\).
Integrating at \(v=t\ge0\) costs a factor \(2^q\) after rescaling.
For the reverse bound the shifted weight is comparable at infinity, and the original weight \(qt^{q-1}\) is integrable near zero for all \(q>0\).
The assumed moment of \(P\) excludes a kernel there.

### Sources and limits

I verified the cited statements and their applicability against [Dou66, Theorem 1, pp. 413–414](../../literature/pdf/Dou66--institutional.pdf#page=1) and [Nay18b, arXiv v2, Theorem 4.1, pp. 11–12](../../literature/pdf/Nay18b--arxiv-v2.pdf#page=11) and [Theorem 4.4 (4.5), p. 13](../../literature/pdf/Nay18b--arxiv-v2.pdf#page=13).
Douglas's bounded factorization uses \(A=X^{1/2},B=Y^{1/2}\) and \(\lambda=\sqrt m\).
Nayak's regular input \(X_s\) has expectation \(Y_s\), giving the stated equality criterion and the inverse inequality under the specified trace hypotheses.
At zero only the ordinary determinant order is invoked.
These are accurate comparisons with locally established steps.
I did not audit the original papers' full proofs or reassess unrelated upstream results.

The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) uses a summed matrix trace, so \(\ell_0\) for \(|\lambda_G(B)|\) under the normalized trace must be multiplied by \(k\).
This review establishes no general lower bound or divergence example for the Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2986 v1 statement](../../claims/Yin_C_A2986_v1.md#statement) | All hypotheses and conclusions, including (1a), omitted zeros and every positive moment order. |
| [Finding](#finding) | [C2986 v1 argument](../../claims/Yin_C_A2986_v1.md#argument) | Entire proof, both kernel cases, source comparisons and all limit and normalization steps. |
| [Finding](#finding) | [C1192 v1 congruence](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Bounded invertible trace logarithm calculation and scalar rescaling. |
| [Finding](#finding) | [C1327 v1 cutoff bounds](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) | Formula (3) for three contractions and passage to infinite cost. |
| [Finding](#finding) | [C1327 v1 argument](../../claims/Yin_C_A1327_v1.md#argument) | Bounded invertible inputs and continuous truncation underlying (3). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and scope comparison only. |
