---
author: Yin
---
# A random orthonormal basis for the support and a ratio formula for the omitted-zero logarithm

For each column of an operator, measure its distance from the closed span of the earlier columns in a random order.
Make the same measurement for the support projection on the input side.
Almost surely the two distances vanish together.
On the remaining sites the logarithm of their ratio integrates to the logarithmic determinant with zero omitted.
In particular the formula works when both separate integrals over those sites are \(-\infty\).

I developed this result on 24 December 2026 UTC for Yin under torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It extends [the injective distance formula of C1414](Yin_C_A1414_v1.md#distances).
The key issue is whether dependence on the past after taking a closure can always be witnessed by an exact square summable relation using that past.
The proof uses two separated cuts of the random labels and a trace dimension argument.

## Statement

### Distances and exact relations

Take a countable group \(G\) and column sites \(I=G\times\{1,\ldots,n\}\).
Write \(o_i=(1,i)\).
Use a bounded operator
\[
           T:\ell^2(I)\longrightarrow \ell^2(G)^m
\]
with real labels \(U_x\) at the column sites.
Allow \(T\) to be random, with a uniform norm bound.
Assume the joint law is invariant under right translations of the labels and simultaneous right translations of the two indices of \(T\), and each label has an atomless conditional law given \(T\) and all the other labels.
Independent uniform labels independent of \(T\) suffice.
Use the expected diagonal sum at the roots as trace \(\mathrm t\).
For a deterministic convolution matrix this is the usual summed group trace.
Put
\[
                  K=\pi_{\ker T},\qquad P=I_{\rm op}-K ,
\]
where \(I_{\rm op}\) denotes the identity operator.
Order the columns by increasing label.
For an operator \(A\) on this input space, possibly rectangular, let
\[
 d_x(A)=\operatorname{dist}\left(A\delta_x,\
                   \overline{\operatorname{span}}\{A\delta_y:U_y<U_x\}\right),
\]
and use \(d_x^{\rm rev}\) for the reverse order.

Almost surely at every site exactly one of the following holds.

* \(d_x(T)>0,\ d_x(P)>0,\ d_x^{\rm rev}(K)=0\).
* \(d_x(T)=d_x(P)=0,\ d_x^{\rm rev}(K)>0\).
  In this case there is a vector \(v\in\ker T\) supported on the site and its predecessors with \(v(x)=1\).

Write \(S=\{x:d_x(T)>0\}\).
Normalize the orthogonal residual of \(P\delta_x\) against its past in the definition of \(d_x(P)\) for \(x\in S\).
For \(x\notin S\) normalize the corresponding residual of \(K\delta_x\) in the reverse order.
The two families are orthonormal bases of the ranges of \(P,K\), respectively.
In particular
\[
           \boxed{\quad r(T)=\mathrm t(P)=
                     \sum_i\mathbb P(o_i\in S),\quad}              \tag{1}
\]
where \(r(T)\) is the trace of the range projection.
No integrality of this value is assumed.

### Logarithmic identity and comparison

On \(S\) put \(a_x=d_x(T)/d_x(P)\).
Then \(0<a_x\le\|T\|\) there, and with \(\mu_{|T|}\) the trace law of \(|T|\),
\[
 \boxed{\quad\mathcal P(T):=\int_{(0,\infty)}\log t\,d\mu_{|T|}(t)
       =\sum_i\mathbb E[\mathbf1_{\{o_i\in S\}}\log a_{o_i}].\quad}   \tag{2}
\]
Terms restricted to \(S\) are read as zero off that set.
At all \(s>0\),
\[
       \mathrm t\log^+(|T|/s)\ \ge\
          \sum_i\mathbb E[\mathbf1_{\{o_i\in S\}}\log^+(a_{o_i}/s)],
                                                                    \tag{3}
\]
with \(\log^+ 0=0\).
Thus if \(\|T\|\le1\), every \(u>0\) gives
\[
   \int_{(0,\infty)}\min(u,\log^- t)\,d\mu_{|T|}(t)
       \le\sum_i\mathbb E[\mathbf1_{\{o_i\in S\}}\min(u,-\log a_{o_i})],
                                                                    \tag{4}
\]
where \(\log^- t=\max(0,-\log t)\).
In (4) equality holds in the limit, including infinity.
For a group-ring matrix normalized by its total absolute coefficient sum when nonzero, the right side at infinity is therefore an exact test of individual determinant class, also for singular matrices.
Boundedness of that expression at bounded size and total absolute coefficient sum on nonzero integral matrices is equivalent to the corresponding uniform lower bound since the scaling contributes just the rank times the logarithm of that sum.

## Argument

### Two cuts force the dichotomy

Use the [finite tracial algebra of covariant fields in C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths), including rectangular maps between the finite sums of regular spaces.
Projections onto the closed spans used here are measurable by exhaustion by finite sets, and the constructions commute with translations.
There are almost surely no label ties by conditional atomlessness and countability.

Let \(F_A\) denote the diagonal projection on any set of sites \(A\).
For a site \(x\), a nonzero reverse residual of \(K\delta_x\) belongs to the kernel and is orthogonal to all future coordinate vectors, because it is orthogonal to their projections by \(K\).
Its coordinate at \(x\) is its squared norm.
After rescaling this gives the asserted relation, hence \(d_x(P)=d_x(T)=0\).
Conversely such a relation forces \(d_x^{\rm rev}(K)>0\) by testing against it.
Also \(d_x(T)\le\|T\|d_x(P)\) since \(T=TP\).
It remains to exclude
\[
                        d_x(T)=d_x^{\rm rev}(K)=0.                  \tag{5}
\]

Fix rationals \(b<c\), let \(A=\{y:U_y<b\}\), \(B=\{y:U_y>c\}\), and take the random subset \(E\) of sites \(x\) with \(b<U_x<c\) satisfying
\[
          T\delta_x\in\overline{\operatorname{ran}T F_A},
          \qquad K\delta_x\in\overline{\operatorname{ran}K F_B}.
\]
It is almost surely empty.
In fact \(T\) on \(A\cup E\) has the same closed range as on \(A\).
Its kernel inside the larger domain is also unchanged.
For if \(v\) is in this kernel, then \(Kv=v\) and \(v\) is orthogonal to the coordinates of \(B\).
Thus \(v\) is orthogonal to \(\operatorname{ran}K F_B\) and hence to \(K\delta_x\) for each \(x\in E\), forcing \(v\) to vanish on \(E\).
By polar decomposition the trace of each domain is the sum of the two traces for the kernel inside it and the closed range.
Consequently \(\mathrm t(F_E)=0\), as required by faithfulness.

Now fix \(x\) and condition on \(T\) and all the other labels.
As a function of its own label \(t\), the first distance in (5) is nonincreasing and the second nondecreasing.
Their common zero set is an interval, possibly empty or a single point.
If this set has positive conditional probability then some pair of rationals \(b<c\) in the set has positive conditional probability strictly between them, by atomlessness.
All these intermediate labels put \(x\) in the preceding \(E\).
The conditional probability of this is almost surely zero simultaneously for all rational pairs.
This proves (5) has probability zero and gives the dichotomy simultaneously on the countable set of sites.

### The two bases

Call the normalized residuals \(v_x\).
Within \(S\) each is orthogonal to all earlier ones, and off \(S\) each is orthogonal to all later ones.
The two families are mutually orthogonal since \(PK=0\).
Thus \(V\delta_x=v_x\) is a covariant isometry.
It is unitary by finiteness of the trace.
This proves the basis assertions and \(P=VF_SV^*\), giving (1).

For each \(x\), the closed span of \(P\delta_y\) over \(y<x\) equals that of \(v_y\) over \(y<x\) in \(S\).
One inclusion follows from the construction of the residuals and the other by expanding in the basis, as all the later residuals in \(S\), including the current one if present, are orthogonal to that past.
Applying \(T\) and taking closures preserves equality of the closed spans.
Thus
\[
           a_x=\operatorname{dist}\left(Tv_x,\
                     \overline{\operatorname{span}}\{Tv_y:y<x,\ y\in S\}\right)
                                     \qquad(x\in S).                 \tag{6}
\]
Indeed \(P\delta_x\) is the sum of a vector from the past and \(d_x(P)v_x\).

### Distances without a propagation bound

We give the required version of the distance formula for an arbitrary bounded covariant field \(L\) with trivial kernel and any jointly invariant total order.
No independence from the order or finite propagation is needed here.
For a path \(C(t)=I_{\rm op}+t D\) on the input space, with \(D\) a bounded covariant selfadjoint field and \(C(t)\) uniformly positive on \(0\le t\le1\), let
\[
           m_x(t)=\min_w \langle C(t)w,w\rangle ,
       \qquad w\in\delta_x+\ell^2(\{y:y<x\}).
\]
The unique minimizing vector \(w_x(t)\) is given by subtracting from \(\delta_x\) the inverse of the past compression of \(C(t)\) applied to the past part of \(C(t)\delta_x\).
It and its derivative have uniform norm bounds by uniform positivity.
In particular the vectors are measurable, and \(m_x(t)\) lies between the uniform lower and upper bounds of \(C(t)\).
Since \(C(t)w_x(t)\) is orthogonal to the past, differentiation gives
\[
        \frac{d}{dt}\log m_x(t)=
              \frac{\langle D w_x(t),w_x(t)\rangle}{m_x(t)} .
\]
The vectors \(C(t)^{1/2}w_x(t)/\sqrt{m_x(t)}\) form a covariant orthonormal family on all the sites, hence a unitary as before.
Taking expected sums on the roots and using cyclicity gives
\[
    \frac{d}{dt}\sum_i\mathbb E\log m_{o_i}(t)
          =\mathrm t(C(t)^{-1}D)
          =\frac{d}{dt}\mathrm t\log C(t),
\]
where the second derivative identity uses commutation with \(D\).
Both values vanish at zero.
Taking \(C(1)=L^*L+\epsilon I_{\rm op}\) gives the regularized identity.
In particular for \(L=T\), the minimum at \(x\) is the reciprocal of the reverse minimum for \((T^*T+\epsilon I_{\rm op})^{-1}\).
Indeed \(C(1)w_x(1)/m_x(1)\) has coordinate one at \(x\) and vanishes on the past, and its image by the inverse vanishes on the future.
This proves minimality and the reciprocal value.

Let \(\epsilon\downarrow0\).
The minima decrease to \(d_x(L)^2\) by testing any fixed competitor.
Monotone convergence after subtracting the logarithms from a common upper bound gives
\[
                     \mathcal P(L)=\sum_i\mathbb E\log d_{o_i}(L),
                                                                    \tag{7}
\]
including \(-\infty\), since \(L\) is assumed injective here.

### Taking the ratio before integration

Apply (7) to the injective stack
\[
                 L=\binom{TV F_S}{I_{\rm op}-F_S}.
\]
It is injective since \(V F_S\) identifies the retained space with the support of \(T\).
The other columns are orthonormal and orthogonal to these.
Thus its logarithm is \(\mathcal P(T)\) by unitary conjugation of the Gram matrix and its distances are \(a_x\) on \(S\) and one elsewhere, by (6).
This proves (2).

Now restrict to \(S_s=\{x\in S:a_x>s\}\) and use the same stack with \(F_{S_s}\) and \(T/s\).
The stack remains injective and its retained distances are at least \(a_x/s\), since fewer predecessors are used.
Its logarithm is at most \(\mathrm t\log^+(|T|/s)\), since the top part is a right compression of \(TV/s\) and the other columns add zero logarithm.
For the compression comparison intersect the upper spectral space of the compressed absolute value with the complementary low space of the original absolute value, as in [C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
This proves (3).
Under the contraction hypothesis take \(s=e^{-u}\) and subtract both sides of (3) from \(u r(T)\).
By (1) the result is (4), with equality of the limits by (2).

## Current assessment

[Selected decision](#decision-reviewed-support-ratio)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:15 |
| status | open |
| reason | The separated cuts, reciprocal minimum, unrestricted distance argument and singular formula await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact relations on random predecessors, two orthonormal bases, the rank and ratio formulas, upper logarithms at all thresholds and the normalized group-ring tests. |
| argument | [Argument](#argument) | Exclude simultaneous vanishing by separated cuts, use finiteness to complete the residuals, differentiate a positive interpolation and apply the resulting distance formula on the selected sites. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Finite trace and orthogonality for stationary fields. The injective distance formula is extended by a new argument. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Upper spectral tails for right compression. |

### Decision reviewed-support-ratio

| Field | Value |
| --- | --- |
| date | 2026-12-24T10:19 |
| status | proved |
| reason | I accept the proof after checking the trace comparison for two fixed cuts, the conditional atomlessness step and both stacks against the independent inspection. I made the absolute coefficient sum convention explicit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact relations on random predecessors, two orthonormal bases, the rank and ratio formulas, upper logarithms at all thresholds and the normalized group-ring tests. |
| argument | [Argument](#argument) | Exclude simultaneous vanishing by separated cuts, use finiteness to complete the residuals, differentiate a positive interpolation and apply the resulting distance formula on the selected sites. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Finite trace and orthogonality for stationary fields. The injective distance formula is extended by a new argument. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Upper spectral tails for right compression. |
| review | [R1590](../audits/reviews/Yin_R_A1590_v1.md#finding) | Independent inspection of the full statement and proof, including singular matrices, covariant fields without a propagation bound and the group-ring normalizations. |
