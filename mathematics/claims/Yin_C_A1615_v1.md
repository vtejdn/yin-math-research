---
author: Yin
---
# Worst small singular spectra over free subspaces and free graphs in a norm ball

Two extremal problems for free coefficients can be tested over the base.
For all subspaces of a fixed real dimension, the tests use just the two neighboring integer dimensions.
For graphs of a given operator norm bound, the same bound can be imposed in the ordinary tests.
The maximal nullities are exact, and the small singular distributions are comparable after a fixed power change of scale and an additive error of power order.

I developed this argument on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It applies the [positive threshold comparison in C1613](Yin_C_A1613_v1.md#statement).
For graph substitutions without a common norm bound see [C1609](Yin_C_A1609_v1.md#replacing-a-graph).

## Statement

Use unital von Neumann subalgebras \(\mathcal A_1,\mathcal A_2\) of a finite von Neumann algebra with faithful normal tracial state, free over a common unital von Neumann subalgebra \(\mathcal B\) for the trace preserving expectation.
Write \(\mathrm t\) for the trace summed on matrix diagonals, \(p_X(t)=\mathrm t\mathbf1_{[0,t]}(|X|)\) and \(r_t(X)=\mathrm t\mathbf1_{(t,\infty)}(|X|)\).
All matrices are bounded.

### A free subspace of any dimension

Take \(\mathcal B=\mathbb C1\), \(A\in M_{l,N}(\mathcal A_1)\), \(P\in M_N(\mathcal A_2)\) a projection of trace \(r\in[0,N]\).
Use \(p_{A|P}\) for the count on the input corner \(P\), so the mass at zero excludes the complementary input.
Put
\[
   F_j(t)=\max_{\substack{Q\in M_N(\mathbb C)\text{ projection}\\
                           \mathrm t Q=j}}
                       (j-r_t(A Q)),\qquad
   F(t)=\max_{j=\lfloor r\rfloor,\lceil r\rceil}
                       (F_j(t)-(j-r)_+).
\]
If \(r\) is integral there is just one term.
For \(0<t<1\),
\[
       p_{A|P}(t^{2N+2})\le F(t)+B t,\qquad
       B=2N(1+2(1+\max(1,\|A\|))).                                \tag{1}
\]
If \(\mathcal A_2\) has projections of all traces in \([0,1]\), then
\[
        F(t)\le\sup_{\mathrm t P=r} p_{A|P}(t)\quad(t\ge0),\qquad
        F(0)=\max_{\mathrm t P=r} p_{A|P}(0).                        \tag{2}
\]
When \(r\) is an integer this already holds with no assumption on projections of \(\mathcal A_2\).

### Substitution on a bounded graph

Now take \(A=[X_0,X_1]\in M_{l,n+k}(\mathcal A_1)\) with column counts \(n,k\ge1\).
Assume \(\mathcal B\) is finite-dimensional and \(M_{n+k}(\mathcal B)\) has at most \(d\) spectral values for each selfadjoint element.
Fix \(M\ge0\).
Put
\[
 \begin{split}
    T(Y)&=X_0+X_1Y,\qquad
    G(t)=\max_{\substack{b\in M_{k,n}(\mathcal B)\\\|b\|\le M}}p_{T(b)}(t),\\
    C&=2(1+M)(1+\|X_1\|),\qquad
    B'=2(n+k)\big(1+2(1+\max(\|A\|,1+M))\big).
 \end{split}
\]
For \(Y\in M_{k,n}(\mathcal A_2)\) with \(\|Y\|\le M\) and \(0<t<1/4\) one has
\[
 \boxed{\quad
                p_{T(Y)}(t^{2d+2})\le G(C t)+ B' t,\qquad
                \max_{\|Y\|\le M}p_{T(Y)}(0)=G(0).\quad}             \tag{3}
\]
Thus when all base tests are injective and \(G(t)\le Kt^a\) for \(0<t<1\), with \(a>0\), the whole ball of free substitutions has a uniform positive power bound at zero.
Every positive logarithmic moment at zero is then uniformly finite.
In the scalar base case the analogous conclusion holds in (1) for \(F\) in place of \(G\).


## Argument

For every \(a\ge0\), the dimension of a subspace on which a matrix has norm at most \(a\) is at most \(p_X(a)\), by intersection with the strict upper spectral space.
The reversed comparison holds for a strict lower bound, giving a lower bound on \(r_a(X)\).
All spaces used below are ranges of projections over the finite algebra, with dimension given by the summed trace.
Matrix amplification preserves freeness over the amplified base, by expanding products of centered matrices entrywise.

For norm continuous matrices \(X\) depending on compact parameters, \(p_X(t)\) attains its maximum, and the maximum converges to the one at zero as \(t\downarrow0\).
Indeed for \(X_j\to X\) and \(t_j\to t\) the upper singular space of \(X\) above \(t+\epsilon\) gives a strict lower bound above \(t_j\) for \(X_j\) eventually.
Sending \(\epsilon\) to zero proves joint upper semicontinuity of \(p_X(t)\).
Compactness then gives both assertions.
This justifies all base maxima with their limits, using \(p_{A Q}(t)-N+j\) for the restricted count at rank \(j\).

### Two neighboring ranks

Stack \(A\) and \(I-P\) into \(Z\).
An input in \(P\) sees only \(A\), so \(p_{A|P}(q)\le p_Z(q)\).
For an ordinary projection \(Q\) of rank \(j\) and \(0<t<1\),
\[
            r_t((I-P)Q)\ge (j-r)_+
\]
by restriction to the intersection of \(Q\) and \(I-P\).
The trial deficit of [C1613](Yin_C_A1613_v1.md#a-base-of-finite-dimension) is thus at most
\[
                        \min(j,r)-r_t(AQ).
\]
For \(j<\lfloor r\rfloor\) extend \(Q\) to dimension \(\lfloor r\rfloor\).
The upper count can increase by at most the dimension added, by intersecting the new upper singular space with \(Q\).
For \(j>\lceil r\rceil\) restrict to dimension \(\lceil r\rceil\).
This cannot increase the upper count.
In either case the displayed bound can only increase, leaving at most \(F(t)\).
Applying C1613 (2) proves (1).

For the term at \(\lfloor r\rfloor\), choose an optimizing \(Q\) and extend it to \(P\) of trace \(r\) by adding a projection of trace \(r-\lfloor r\rfloor\) in one unused coordinate in an adapted orthonormal basis, if necessary.
For the term at \(\lceil r\rceil\) take \(P\le Q\), removing trace \(\lceil r\rceil-r\) in one coordinate.
In the first case one keeps the whole low singular space of the restriction to \(Q\), in the second one loses at most \(\lceil r\rceil-r\) by intersection.
This proves the lower comparison in (2) with a particular \(P\) for each maximizing test.
The upper comparison at zero follows from (1) by passage to the limit.

### Projection of a graph

Use
\[
       D=[-Y,I],\qquad Z=\binom A D,\qquad \pi=[I,0].
\]
Mapping an input \(x\) to \((x,Yx)\) preserves dimension, increases norm weakly and gives output \((T(Y)x,0)\) under \(Z\).
Thus \(p_{T(Y)}(q)\le p_Z(q)\).

For a projection \(W\in M_{n+k}(\mathcal B)\) put
\[
        M'=M+2t(1+M),\qquad \alpha=(1+(M')^2)^{-1/2}.
\]
Split \(W=W_1+W_2\) by the singular values of \(\pi\) on \(W\), using \([\alpha,1]\) and \([0,\alpha)\), respectively.
On \(W_2\) the lower bound for \(D\) is at least
\[
      \sqrt{1-\alpha^2}-M\alpha
        =\frac{M'-M}{\sqrt{1+(M')^2}}
        \ \ge\ \frac{2t}{1+2t}>t .
\]
Consequently \(r_t(D W)\ge\mathrm t(W_2)\).

On \(W_1\) the map \(\pi\) has a bounded inverse on its image.
Thus \(W_1\) is the graph of a matrix \(b'\) over the base with \(\|b'\|\le M'\), defined on that image and extended by zero.
Indeed the inverse belongs to the base by polar decomposition and functional calculus, and the norm bound follows from \(\|\pi\eta\|\ge\alpha\|\eta\|\) there.
Take \(b=b'\) when its norm is at most \(M\), and \(b=M b'/\|b'\|\) otherwise.
Then \(\|b-b'\|\le 2t(1+M)\).

Intersect \(W_1\) with the low singular space of \(A W\) at \(t\).
The resulting dimension is at least
\[
             \mathrm t(W_1)-r_t(A W)
               \ge d_t(W):=\mathrm t(W)-r_t(A W)-r_t(D W).
\]
Projection by \(\pi\) preserves that dimension, and on the image
\[
        \|T(b)x\|\le
          \big(t/\alpha+2t(1+M)\|X_1\|\big)\|x\|\le C t\|x\|.
\]
Here \(1/\alpha\le1+M'\le 2(1+M)\).
Hence \(d_t(W)\le p_{T(b)}(Ct)\le G(Ct)\).
Applying C1613 (2) to \(Z\) proves the bound in (3), since \(\|D\|\le1+M\).
Its limit and the inclusion of the base trials give the asserted maximum at zero.

A power bound passes through (3) with exponent \(\min(a,1)/(2d+2)\), and through (1) with \(N\) in place of \(d\).
The constants on the remaining compact range of thresholds follow from the total input trace.
Integration against the corresponding logarithmic layers proves the moment assertion.

## Current assessment

[Selected decision](#decision-reviewed-free-subspaces)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:45 |
| status | open |
| reason | The two neighboring dimensions, the retained norm constraint and the comparison at zero await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extremal positive-threshold and zero counts for arbitrary free input dimension and free graphs with a norm bound, with uniform power and moment consequences. |
| argument | [Argument](#argument) | Stack a graph or projection constraint under the measurement, compare trial deficits to ordinary subspaces or bounded base graphs, and take compact limits at zero. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Positive-threshold estimate (2) for a finite-dimensional base applied to two measurements. |
| support | [C1609](Yin_C_A1609_v1.md#decision-reviewed-free-graphs) | Comparison with the logarithmic infimum without a bound on the graph. |

### Decision reviewed-free-subspaces

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:48 |
| status | proved |
| reason | I accept both reductions after checking the dimension losses and the graph slope bound. The two neighboring dimensions account for the fractional trace, and contraction of the trial graph preserves the original norm bound in the test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Extremal positive-threshold and zero counts for arbitrary free input dimension and free graphs with a norm bound, with uniform power and moment consequences. |
| argument | [Argument](#argument) | Stack a graph or projection constraint under the measurement, compare trial deficits to ordinary subspaces or bounded base graphs, and take compact limits at zero. |
| dependency | [C1613](Yin_C_A1613_v1.md#decision-reviewed-free-thresholds) | Positive-threshold estimate (2) for a finite-dimensional base applied to two measurements. |
| support | [C1609](Yin_C_A1609_v1.md#decision-reviewed-free-graphs) | Comparison with the logarithmic infimum without a bound on the graph. |
| review | [R1575](../audits/reviews/Yin_R_A1575_v1.md#finding) | Independent inspection of both reductions, all boundary cases, upper semicontinuity and the power and moment conclusions. |
