---
author: Yin
---

# Complementary logarithmic losses for two operators commuting up to a scalar

For an equation \(XY=e^{-d}YX\) with \(d>0\), the loss in [C1327](Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) has a stronger restriction coming from large rectangles of products.
The two cumulative losses must have product at least linear in logarithmic depth.
This is sharp with an arbitrary division of growth between the two factors, subject to the monotonicity of a truncated integral and its average.
The construction uses two shifts and nonnegative functions obtained by sending the mass of successively larger rectangles to one corner.
It works even for bounded injective contractions.
An equation of this kind would obstruct the [scalar product exclusion of C1326](Yin_C_A1326_v1.md#statement) for \(d=\log 2\).
The construction here takes place in a finite tracial algebra.

I developed these estimates and examples on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).

## Statement

Let \(\mathcal M\) be a von Neumann algebra with a faithful normal tracial state \(\tau\).
Use normalized matrix traces.
For units of \(L^0(\mathcal M)\), with no integrability assumption, put
\[
           I_T(A)=\tau\min\{T,|\log|A||\},\qquad 0<T<\infty .
\]
Then
\[
             I_T(A^{-1})=I_T(A),\qquad
             I_T(AB)\le I_T(A)+I_T(B).                              \tag{1}
\]
If two such units satisfy
\[
                             XY=e^{-d}YX,\qquad d>0,                 \tag{2}
\]
then
\[
              \liminf_{T\to\infty}\frac{I_T(X) I_T(Y)}{T}
                             \ge d/16 .                             \tag{3}
\]
For contractions the lower bound is \(d/4\).
In particular both absolute logarithmic integrals are infinite.
For any finite list of units and any word of length \(l>0\) in them and their inverses equal to a scalar \(z\), the largest \(I_T\) on the list is at least \(\min(T,|\log|z||)/l\).
If \(X,Y\) in (2) are matrices over the rational regular closure of a group, there is a fixed integral square matrix \(B\) on that group with
\[
       \int_{(0,1)}\min(T,-\log t)\,d\operatorname{Tr}_G
                            \mathbf1_{[0,t]}(|B|)\ \ge\ c\sqrt T     \tag{4}
\]
for all large \(T\), with summed trace.
There is no rank hypothesis.

Conversely, let \(\phi:[1,\infty)\to(0,\infty)\) satisfy
\[
      \phi(T)\ \text{and}\ T/\phi(T)\ \text{are nondecreasing
                                  and tend to infinity}.
\]
For each \(d>0\) there are injective contractions \(X,Y\) satisfying (2) in one finite tracial algebra with
\[
                    I_T(X)\asymp\phi(T),\qquad
                    I_T(Y)\asymp T/\phi(T) .                        \tag{5}
\]
The two-sided bounds are for large \(T\), with constants allowed to depend on \(d,\phi\).
No assertion of optimal numerical constants in (3) is intended.
In particular one can arrange growth of orders \(\log T\) and \(T/\log T\) by using \(\phi(T)=1+\log T\).
Neither this example nor (5) asserts (2) over a rational regular closure for the group trace.

## Argument

### Truncation on both sides

Inversion reflects the logarithmic law by polar decomposition.
Also \(I_T(A)=o(T)\) for every fixed unit, by bounded convergence after division by \(T\).
For a left multiplier \(A\) with bounded logarithmic modulus the [quantile comparison C1192 (3)](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) implies
\[
           I_T(AB)-I_T(B)\le \tau|\log|A||,
\]
since \(x\mapsto\min(T,|x|)\) is 1-Lipschitz.
If \(A\) is arbitrary, write its modulus as the product of three functions of \(\log|A|\).
Keep the exponential on \([-T,T]\), on \((T,\infty)\) and on \((-\infty,-T)\), respectively, extending it by the scalar one off the stated set in each case.
Multiply \(B\) first by the middle-range factor and then by the other two, ignoring the final left unitary.

For the factor on \((T,\infty)\) all logarithmic singular quantiles move up.
Thus the contribution to \(I_T\) from negative logarithms can only decrease.
The increase from positive logarithms is at most \(T\) times the trace of the defining spectral projection.
Indeed at any threshold the upper mass changes by at most the rank of the difference, which is at most this trace.
Use [C1192 (4)–(5) and the ordering there](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) for the affiliated case.
The last factor moves all quantiles down, and the same rank bound controls the increase from negative logarithms.
The three bounds sum to \(I_T(A)\), proving (1).

### Rectangles of products

The word bound follows by iteration.
In (2) put \(a=I_T(X)\), \(b=I_T(Y)\).
Neither can vanish, since otherwise one factor is unitary and conjugation would preserve the singular law of the other under a nontrivial scaling.
The logarithmic law of a unit is a probability on the real line, so cannot be periodic.
For positive integers \(n,m\) we have
\[
                       X^n Y^m=e^{-dnm}Y^m X^n .
\]
When \(dnm\ge T\), the commutator and (1) give \(T\le 2na+2mb\).
For contractions the product on the left has norm at most \(e^{-T}\), giving \(T\le na+mb\) by (1).
Choose
\[
             n=\left\lceil\sqrt{Tb/(da)}\right\rceil,\qquad
             m=\left\lceil\sqrt{Ta/(db)}\right\rceil.
\]
Then \(na+mb\le2\sqrt{Tab/d}+a+b\).
Since \(a+b=o(T)\), this proves (3) and its improvement.
The same little-oh estimate for either one implies that the other tends to infinity.

For the rational regular closure apply [C516 (1)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) to each of \(X,Y\).
At \(s>0\) the two cutoffs for the integral tests controlling singular values below \(e^{-s}\) and above \(e^s\) are both \((1+e^{2s})^{-1/2}\le e^{-s}\).
Take a direct sum of the four tests and pad by zeros.
The summed positive mass up to \(e^{-s}\) bounds the sum of the two normalized absolute logarithmic tails.
Integration up to \(T\) gives the left side of (4), with endpoints immaterial, and \(a+b\ge 2\sqrt{ab}\) proves the stated lower bound.

### Two shifts with prescribed costs

Use two independent infinite sequences of fair binary digits as coordinates \(u,v\) of a probability space \(\Omega\), with least significant digit first.
Translation by \(\mathbb Z^2\) is addition on each pair of finite residues modulo \(2^l\) for every \(l\).
These rules are compatible and preserve the probability.
Write \(U,V\) for the two shift unitaries, with \(UfU^*=f(u-1,v)\), \(VfV^*=f(u,v-1)\) on multiplication operators.
They commute.
Explicitly on \(L^2(\Omega)\otimes\ell^2(\mathbb Z^2)\) use simultaneous translation of the probability coordinate and the discrete coordinate.
The vector given by the constant function at discrete coordinate zero is cyclic for the multiplication and shift algebra.
It gives trace equal to the integral of the coefficient at the identity on finite sums of shifts with bounded coefficients, by translation invariance.
This is a normal tracial state on the generated von Neumann algebra by separate weak operator continuity of the trace identity.
It is faithful since any operator killing the vector kills its dense orbit by traciality.

Choose powers of two \(h_k,l_k\) with
\[
           h_k l_k=2^k,\quad h_0=l_0=1,\quad
                       h_k\asymp\phi(2^k)
\]
so exactly one side doubles at each step.
Take
\(h_k=2^{\lfloor\log_2(\phi(2^k)/\phi(1))\rfloor}\)
and \(l_k=2^k/h_k\).
Both side lengths tend to infinity.
Use the nested sets
\[
              \Lambda_k=\{u=0\bmod l_k,\ v=0\bmod h_k\}.
\]
On each translated integer lattice, at stage \(k\) send \(2^k\) units from each point of \(\Lambda_k\setminus\Lambda_{k+1}\) to the next point of \(\Lambda_{k+1}\) as follows.
When \(h_k\) doubles move \(h_k\) steps north, in the positive \(v\) direction.
When \(l_k\) doubles move \(l_k\) steps west, in the negative \(u\) direction.
The receiving points are exactly \(\Lambda_{k+1}\), once each.
The outgoing amount minus the incoming amount at each point is
\[
             2^k\mathbf1_{\Lambda_k}-2^{k+1}\mathbf1_{\Lambda_{k+1}} .
\]
Each directed edge at this stage carries either zero or \(2^k\).

Sum over the stages.
Let \(a(u,v)\) denote the amount going north from \((u,v)\) and \(b(u,v)\) the amount coming from the east into \((u,v)\).
From stage \(k\) on, every north edge used lies on a column with \(u=0\bmod l_k\), and every west edge on a row with \(v=0\bmod h_k\).
Thus the amounts are finite almost everywhere, and the same holds at all integer translates simultaneously.
Almost every point eventually leaves the nested sets.
The telescoping identity gives
\[
        a(u,v)-a(u,v-1)+b(u-1,v)-b(u,v)=1 .
\]
Consequently \(X=e^{-da}U,\ Y=e^{-db}V\) are injective contractions satisfying (2).

The north steps at stage \(j\) when the height doubles have total expected amount across the outgoing north edge equal to \(2^j h_j/2^{j+1}=h_j/2\), by summing the contributions of each of the \(h_j\) translates of the source set.
The analogous expectation for west steps is \(l_j/2\).
Summing the first expectations for \(j<k\) gives \((h_k-1)/2\) and summing the second gives \((l_k-1)/2\).
For \(T=2^k\) the remaining north cost after truncation is at most \(2^k/l_k=h_k\), and the remaining west cost at most \(2^k/h_k=l_k\).
As singular laws are unchanged on removing the final unitary, this proves
\[
              I_{2^k}(X)\le (1+d/2)h_k,\qquad
              I_{2^k}(Y)\le (1+d/2)l_k .
\]
Equation (3) and \(h_kl_k=2^k\) give the reverse bounds up to constants.
Monotonicity and the at most twofold change of each target function on a dyadic interval give (5).

## Current assessment

[Selected decision](#decision-reviewed-complementary-losses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T23:35 |
| status | open |
| reason | The two-sided cost and the realization of all complementary growth orders await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5), arbitrary affiliated units, contractions, integral matrices and prescribed orders. |
| argument | [Argument](#argument) | Truncation, integer choices, integral test, rectangle construction and estimates on both axes. |
| dependency | [C1192 quantiles](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Absolute difference for a bounded change with bounded inverse. |
| dependency | [C1192 comparison](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Ordering and changes of mass for affiliated products. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Two integral tests per matrix in the rational regular closure. |

### Decision reviewed-complementary-losses

| Field | Value |
| --- | --- |
| date | 2026-12-22T23:39 |
| status | proved |
| reason | I accept the proof of the word and product bounds, the integral consequence and the construction. The general tracial realization leaves the group ring requirement open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(5), arbitrary affiliated units, contractions, integral matrices and prescribed orders. |
| argument | [Argument](#argument) | Truncation, integer choices, integral test, rectangle construction and estimates on both axes. |
| dependency | [C1192 quantiles](Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Absolute difference for a bounded change with bounded inverse. |
| dependency | [C1192 comparison](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Ordering and changes of mass for affiliated products. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Two integral tests per matrix in the rational regular closure. |
| review | [R1281](../audits/reviews/Yin_R_A1281_v1.md#finding) | Full independent verification including the two constants, the dyadic flow, both actions and all growth orders. |
