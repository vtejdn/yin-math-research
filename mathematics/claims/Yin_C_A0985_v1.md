---
author: Yin
---

# Sharp Doob inequalities for conditioning by intersection dimensions

For a chain of smaller algebras the conditional operators of [C984](Yin_C_A0984_v1.md#statement) need not obey a tower identity.
There is nevertheless a maximal operator obtained by joining their upper spectral subspaces.
It obeys the sharp classical power inequalities, including the term involving the initial moment.
The entropy bound also gives the exact maximum possible ratio of the first moments.

## Statement

### A chain and its upper spectral projections

Fix the setting and size of [C984](Yin_C_A0984_v1.md#conditional-spectral-projections) and a positive integrable affiliated matrix \(Y\).
Use any chain \(\mathcal B\) of rank-closed unital star-regular complex subalgebras in \(L^0(M)\) with least and greatest members \(B_0,B_1\).
Use a single rank-preserving algebra homomorphism on \(B_1\) into \(L^0(N)\) and its restrictions.
Write \(D_B=D_B(Y)\), \(D_j=D_{B_j}\) for \(j=0,1\), \(\mu={\rm t}(Y)\) and
\[
           J_t=\bigvee_{B\in\mathcal B}W_t^B,\qquad
                   W_t^B=1_{[t,\infty)}(D_B)\quad(t>0).
\]
There is a positive affiliated matrix \(X\) whose upper spectral cut agrees with \(J_t\) except possibly at countably many levels.
It is the least upper bound in spectral order, defined by comparison of all open upper spectral projections.
For every \(t>0\),
\[
 \begin{split}
 t\dim J_t&\le m_Y(J_t)\le {\rm t}(D_1 J_t)\le\mu,\\
 t(\dim J_t-\dim W_t^{B_0})
          &\le {\rm t}(D_1 J_t)-{\rm t}(D_0 W_t^{B_0}).             \tag{1}
 \end{split}
\]

### Optimal power and entropy bounds

For \(1<p<\infty\), if \({\rm t}(D_1^p)<\infty\), then with \(\|Z\|_p={\rm t}(|Z|^p)^{1/p}\),
\[
       (p-1)\|X\|_p^p+\|D_0\|_p^p
                        \le p\|D_1\|_p\|X\|_p^{p-1}.                \tag{2}
\]
In particular \(\|X\|_p\le p\|D_1\|_p/(p-1)\).
For \(\mu>0\) put \(H(D)={\rm t}(D\log D)\), with \(0\log0=0\).
If \(H(D_1)<\infty\), then \(X\) is integrable, and
\[
       r=\frac{{\rm t}(X)}{\mu}\ge1,\qquad
       r-1-\log r\le\frac{H(D_1)-H(D_0)}{\mu}.                      \tag{3}
\]
Consequently
\[
       {\rm t}(X)\le \frac{e}{e-1}\big(\mu+H(D_1)-H(D_0)\big).        \tag{4}
\]
The bounds (2) and (3) are attainable for every prescribed positive pair of initial and final \(p\)-norms in increasing order and every prescribed nonnegative normalized entropy difference, respectively.
The two constant factors \(p/(p-1)\) and \(e/(e-1)\) are sharp.
Scalar examples on countable chains suffice.

For ordinary nonnegative conditional expectations the power estimates and (4) are the [classical Doob inequalities and their refinement](../audits/literature/ABP%2B13/readme.md#unaudited-discovery-overview).
The proof below works entirely with the original \(Y\) and its intersection dimensions.
It does not assert such a spectral maximum bound for ordinary noncommutative conditional expectations.

## Argument

### Joins of maximizing subspaces

Set \(F_t(U)=m_Y(U)-t\dim U\).
Use [supermodularity and rank continuity](Yin_C_A0984_v1.md#construction-and-comparison-on-a-trial-subspace).
If \(U\) is over a smaller algebra and \(V\) maximizes in a larger one, the meet and join are over the larger algebra.
Hence
\[
    F_t(U\vee V)\ge F_t(U)+F_t(V)-F_t(U\wedge V)\ge F_t(U).
\]
The same argument interchanging meet and join gives \(F_t(U\wedge V)\ge F_t(U)\).
Starting with \(W_t^{B_0}\) and taking joins in ascending order proves that every finite join including this first projection has value at least \(F_t(W_t^{B_0})\).
The net of these joins increases to \(J_t\) over \(B_1\).
Using [C984, (3)](Yin_C_A0984_v1.md#conditional-spectral-projections) on \(J_t\) and equality there on the starting level proves both bounds in (1), since \(F_t(W_t^{B_0})\ge0\).

In particular \(J_t\downarrow0\) as \(t\to\infty\).
The right limits
\[
                \bigvee_{s>t}J_s
                    =\bigvee_{B\in\mathcal B}1_{(t,\infty)}(D_B)
\]
define the open upper spectral projections of \(X\), with the rest of the space at zero.
This also gives the least upper bound assertion.
The limits can differ from \(J_t\) only where the decreasing dimensions jump, by faithfulness.

### Integration of the level bound

When pairing two positive operators by a trace, we use the scalar joint measure of left and right multiplication on the trace Hilbert space at the identity matrix.
The two actions of their spectral projections commute, with joint mass \({\rm t}(P Q)\) on a rectangle of spectral sets with projections \(P,Q\).
The two marginal masses are the spectral distributions for the summed trace.
This justifies integration against bounded functions paired with an integrable positive element by truncation, and lets us use the scalar inequalities below.
In particular \({\rm t}(D_1 J_t)\) can be integrated using \(X\) since the exceptional levels are countable.

For \(R>0\) write \(Z_R=\min(Z,R I)\) by scalar functional calculus.
Multiply the second inequality of (1) by \(p t^{p-2}\) and integrate on \((0,R)\).
The result is
\[
 {\rm t}(X_R^p)-{\rm t}((D_0)_R^p)
   \le \frac{p}{p-1}
        \left({\rm t}(D_1 X_R^{p-1})
                  -{\rm t}(D_0 (D_0)_R^{p-1})\right).
\]
Use \(D_0\ge (D_0)_R\) and the scalar Hölder inequality on the joint measure to obtain
\[
      (p-1)\|X_R\|_p^p+\|(D_0)_R\|_p^p
                          \le p\|D_1\|_p\|X_R\|_p^{p-1}.
\]
This bounds the truncated norms uniformly.
Let \(R\to\infty\) to prove (2).

The finite entropy assumption also implies finite \(H(D_0)\).
Indeed the positive part of \(x\log x\) equals
\((x-1)_++\int_1^\infty (x-t)_+\,dt/t\),
and [C984, (4)](Yin_C_A0984_v1.md#refinement) compares all these tests.
The negative part is bounded.
For \(0<\delta<1<R\) write \(Z_{\delta,R}=\max(\delta I,Z_R)\).
Integrate the second inequality of (1) with weight \(1/t\) from \(\delta\) to \(R\), obtaining
\[
 {\rm t}(X_{\delta,R})-{\rm t}((D_0)_{\delta,R})
       \le {\rm t}(D_1\log X_{\delta,R})
                     -{\rm t}(D_0\log (D_0)_{\delta,R}).
\]
The terms in \(\log\delta\) cancel since the two traces equal \(\mu\), and the terms in \(\delta I\) on the left cancel by the same matrix size.
For any \(c>0\), the scalar inequality
\[
             y\log x\le y\log y-y(1+\log c)+c x,\qquad x>0,\ y\ge0
\]
follows by maximizing in \(x\), including the case \(y=0\) directly.
Applying it to the joint measure of \(D_1,X\) yields
\[
 (1-c){\rm t}(X_{\delta,R})
     \le {\rm t}((D_0)_{\delta,R})+H(D_1)-\mu(1+\log c)
                             -{\rm t}(D_0\log (D_0)_{\delta,R}).
\]
The last trace tends to \(H(D_0)\) by domination by the absolute entropy integrand.
Taking \(\delta\downarrow0\) and \(R\uparrow\infty\) with \(c=1/e\) proves integrability and (4).
We can now take the same limits for any positive \(c\), getting
\[
               (1-c)r\le (H(D_1)-H(D_0))/\mu-\log c .
\]
The spectral upper bound gives \(r\ge1\).
Choose \(c=1/r\) to obtain (3).

### Sharpness within ordinary probability spaces

Take the unit interval with Lebesgue probability and \(Y(x)=(1-a)x^{-a}\), \(0\le a<1\).
For \(u\in\mathbb Q\cap[0,1]\) use the sigma field observing points of \((u,1]\) and retaining \((0,u]\) as a single event, modulo null sets.
Use the ring of all its measurable functions.
It is star-regular by scalar relative inversion and rank closed since convergence in rank implies convergence in measure.
The fields are nested, from the trivial one at \(u=1\) to full information at \(u=0\).
Thus \(D_0=1,\ D_1=Y\), and the conditional expectation on \((0,u]\) for \(u>0\) equals \(u^{-a}\).
The supremum of these conditional values is \(X(x)=x^{-a}\) almost everywhere by density from above.

For \(0\le a<1/p\),
\[
         \|X\|_p^p=(1-pa)^{-1},\qquad \|D_1\|_p=(1-a)\|X\|_p.
\]
Substitution gives equality in (2).
The ratio \(\|D_1\|_p/\|D_0\|_p\) ranges continuously from one to infinity, and multiplying \(Y\) by a positive constant fixes the initial norm as desired.
Letting \(a\uparrow1/p\) proves sharpness of the power constant.
For \(0\le a<1\), scalar integration gives
\[
          r=(1-a)^{-1},\qquad H(D_1)-H(D_0)=\log(1-a)+a/(1-a)
                                                  =r-1-\log r .
\]
These values cover every nonnegative difference at \(\mu=1\).
Taking \(r=e\) gives equality in (4).

## Current assessment

[Selected decision](#decision-reviewed-doob)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:32 |
| status | open |
| reason | Test Doob maximal inequalities for the conditional operators on a chain despite failure of the classical tower identity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral supremum, weak level estimates, sharp initial and terminal power bounds, optimal normalized entropy bound and the sharp logarithmic estimate. |
| argument | [Argument](#argument) | Ascending joins, integration against powers and the logarithmic measure, the scalar inequality on joint spectral measures and the countable chain of interval examples. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Supermodularity, rank continuity, level spectra, trial bound with equality and comparison of positive-part traces, with the scalar conditioning formula. |
| support | [ABP+13](../audits/literature/ABP%2B13/readme.md#unaudited-discovery-overview) | Theorems 1.1 and 3.1 for the classical bounds compared in (2) and (4). A direct projection proof is given here. |

### Decision reviewed-doob

| Field | Value |
| --- | --- |
| date | 2026-12-20T16:35 |
| status | proved |
| reason | Taking joins in ascending order bounds each level by its terminal trace pairing, with the initial contribution retained. Integrating gives both sharp inequalities and the logarithmic optimization. The scalar chains attain the claimed constants and prescribed norm or entropy data. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral supremum, weak level estimates, sharp initial and terminal power bounds, optimal normalized entropy bound and the sharp logarithmic estimate. |
| argument | [Argument](#argument) | Ascending joins, integration against powers and the logarithmic measure, the scalar inequality on joint spectral measures and the countable chain of interval examples. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Supermodularity, rank continuity, level spectra, trial bound with equality and comparison of positive-part traces, with the scalar conditioning formula. |
| support | [ABP+13](../audits/literature/ABP%2B13/readme.md#unaudited-discovery-overview) | Theorems 1.1 and 3.1 for the classical bounds compared in (2) and (4). A direct projection proof is given here. |
| review | [R943](../audits/reviews/Yin_R_A0943_v1.md#finding) | All level, power and entropy bounds, truncation and integration, spectral order, sharpness and the limits of the classical comparison. |
