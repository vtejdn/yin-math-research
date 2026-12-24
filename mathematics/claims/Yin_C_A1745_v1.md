---
author: Yin
---

# Uniform powers and polynomial tests for varying rational expressions over free groups

As scalar parameters change, an inverse can cease to exist or an output can lose rank.
On compact sets avoiding these changes the two logarithmic tails satisfy uniform power estimates.
Without a compactness assumption we give a finite list of polynomial tests controlling the constants even on the zero sets of some tests.

I derived this result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It uses [C1744](Yin_C_A1744_v1.md#statement).
Compare the [semicircular argument in C851](Yin_C_A0851_v1.md#uniform-control-on-rank-strata) for bounded polynomials and the [coefficient tests of C1271](Yin_C_A1271_v1.md#statement) for logarithms on locally indicable groups.

## Statement

Take a fixed matrix expression \(P(u)\) as in [C1744](Yin_C_A1744_v1.md#statement) with all real and imaginary scalar inputs in the finite real tuple \(u\).
Use \(U\) for its domain, \(n\) for the input size and \(r(u)\) for its regular rank with summed trace.
For \(u\in U\) let
\[
  D(u)=\Delta_+(P(u)),\qquad
  B(u,t)=\mu_{|P(u)|}((0,t])+\mu_{|P(u)|}([1/t,\infty))
                        \qquad(0<t\le1).
\]
There are computable positive integers \(C,N\), a computable rational \(\alpha>0\) and a computable finite list \(\mathcal F\) of nonzero integral polynomials such that, setting
\[
  h(u)=\min\left(\{(1+\|u\|^2)^{-1}\}
              \cup\{|f(u)|:f\in\mathcal F,\ f(u)\ne0\}\right),
\]
one has
\[
 \begin{split}
       B(u,t)&\le C h(u)^{-1}t^\alpha,\\
       D(u)+D(u)^{-1}&\le C h(u)^{-N},                                 \tag{1}\\
       |D(u)-D(v)|+|\log D(u)-\log D(v)|
           &\le C\min(h(u),h(v))^{-N}\|u-v\|^\alpha
                                    \quad(r(u)=r(v)).
 \end{split}
\]
Here \(u,v\) in the estimates are in \(U\).
The zero values of individual tests are omitted even if many vanish at once.

On any compact \(K\subset U\) of constant rank all the estimates hold with \(h\) replaced by one and \(C\) replaced by a constant depending on \(K\), with the same exponent.
Such \(K\) need not be semialgebraic.
The list \(\mathcal F\) can be taken to consist only of polynomials used to decide membership in \(U\) and the exact rank there.

## Argument

### Continuity on the domain

Use [convergence in measure and the singular law as in C1504](Yin_C_A1504_v1.md#truncating-the-positive-logarithm).
Arithmetic and adjoints are continuous in measure for a finite trace.
Inversion on the affiliated units is continuous as well.
Indeed if \(A_j\to A\) in measure with these matrices invertible, weak convergence of their singular laws and zero kernel for \(A\) show that the large singular tails of \(A_j^{-1}\) go to zero uniformly as the threshold goes to infinity.
Here one uses the reciprocal singular law and first bounds the limsup on a closed interval \([0,\epsilon]\), then takes care of the finitely many remaining indices.
Thus
\[
                  A_j^{-1}-A^{-1}=A_j^{-1}(A-A_j)A^{-1}\to0
\]
in measure by truncating the first factor at any sufficiently large fixed norm, with arbitrarily small discarded rank.
For the retained term, multiplication on the left by uniformly bounded factors preserves convergence to zero in measure by splitting into a small norm and a small rank part.

Hence \(P\) is continuous in measure on \(U\).
The rank of a continuous such family is lower semicontinuous by weak convergence of the singular laws applied to \((0,\infty)\).
It is integer valued by [C1744](Yin_C_A1744_v1.md#statement).
An inversion therefore imposes an open condition on the preceding domain, by testing for full square rank.
Inductively \(U\) is open and for \(0\le r\le n\)
\[
                     U_r=\{u\in U:r(u)\ge r\}
\]
is open.
The set of rank exactly \(r\) is closed relative to \(U_r\).

On any compact \(K\subset U\) of constant rank \(r\) use the functions
\[
 \begin{split}
        Z(u,s)&=\mathrm t\big(s(P(u)^*P(u)+s I)^{-1}\big),\\
        E(u,t)&= Z(u,t^2)-(n-r)+n-Z(u,t^{-2}).
 \end{split}
\]
They are continuous for strictly positive scales by weak convergence and boundedness of the integrands, locally uniform in the scale.
As \(t\downarrow0\), \(E(u,t)\) decreases to zero, uniformly on \(K\) by compactness and monotonicity.
The two terms after subtraction each bound half the respective mass in \(B(u,t)\).

### Two choices of weight

By [C1744](Yin_C_A1744_v1.md#statement) take the integral polynomials in quantifier-free tests for \(U\) and its exact rank sets, clearing rational denominators by positive integers and discarding identically zero polynomials.
With the resulting \(h\) the set
\[
                        \{u\in U:r(u)=r,\ h(u)\ge a\}
\]
is compact for each \(a>0\).
Indeed the norm is bounded and there are only finitely many allowed sign lists.
For each sign the test is either equality to zero, at least \(a\), or at most \(-a\), all closed conditions.
For another choice of weight put at rank \(r\)
\[
      h_*(u)=\min\big((1+\|u\|^2)^{-1},
                             \operatorname{dist}(u,\mathbb R^{\dim u}\setminus U_r)\big),
\]
with distance to the empty set infinite.
It is positive and has the same compactness property since the rank \(r\) set is closed in \(U_r\).
It has positive infimum on each compact subset of constant rank.

For either weight \(w=h,h_*\), the function
\[
                     b(t)=\sup_{u\in U} w(u) E(u,t),
\]
using \(r=r(u)\) in \(E\) and giving the empty supremum value zero, is effectively semialgebraic over the rationals by [C1744 (1)](Yin_C_A1744_v1.md#statement) and [quantifier elimination](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients).
Distance, suprema and the weight tests all admit first-order definitions.
Moreover \(b(t)\to0\) as \(t\downarrow0\).
This follows from the uniform convergence on the finitely many compact sets with \(w\ge a\) at each fixed \(a>0\), and the bound \(2na\) on the rest.

We use the following elementary estimates for semialgebraic functions of one real variable.
A bounded nonnegative such function tending to zero at zero is \(O(t^\gamma)\) there for some rational \(\gamma>0\).
A finite nonnegative such function is \(O(t^{-j})\) near zero for some nonnegative integer \(j\).
Indeed the graph lies in the zero set of a nonzero polynomial by taking the product of the nontrivial polynomials in a quantifier-free description.
At any point outside that zero set the sign tests are locally constant and cannot specify a graph.
Divide out the common power of \(t\) from this polynomial \(p(t,Y)\).
In the first case \(p(0,Y)\) has a zero at zero of some order \(l\ge1\).
Thus for graph values \(Y\) near zero we have \(cY^l\le |p(0,Y)|\le C_0 t\) with \(c>0\).
In the second case the leading coefficient in \(Y\) is bounded below in modulus by a positive constant times a power of \(t\) for all sufficiently small \(t>0\).
Comparing the leading term with the lower terms at \(Y\ge1\) gives the result.
Applied to \(b(t)\le2n\), this proves the first bound of (1) with either weight, on the whole scale interval by boundedness.

### Logarithms and their differences

Using \(h_*\) on any compact set \(K\) of constant rank, the first estimate gives uniform integrability of both tails of the logarithm on the positive spectrum by integration in \(dt/t\).
For instance the error on clipping below \(t\) and above \(1/t\), omitting zero, is at most \(\int_0^t B(u,s)\,ds/s\).
The clipped integral is continuous since the kernel has constant mass, which one subtracts after extending the clipping continuously to zero.
Thus \(D\) is positive and continuous on \(K\).

With either weight \(w\), the maximum of \(D+D^{-1}\) on \(w\ge a\) in \(U\) is now finite, taking zero on the empty set.
It is effectively semialgebraic in \(a\), nonincreasing and hence bounded by \(C_1 a^{-j}\) for \(0<a\le1\) by the second one-variable estimate.
This proves the second bound of (1).
Next take the supremum of
\[
                 \min(w(u),w(v))\,\frac{|D(u)-D(v)|}{D(u)+D(v)}
\]
over pairs of equal rank in \(U\) with \(\|u-v\|\le t\).
It is again effectively semialgebraic, bounded by one and tends to zero by uniform continuity and positivity on each of the compact sets with \(w\ge a\) of fixed rank.
The first one-variable estimate therefore gives a bound \(C_2 t^{\gamma'}\) for some rational \(\gamma'>0\), also for \(t\ge1\) by increasing the constant.
Multiply by \(D(u)+D(v)\) and use the second bound of (1).
For the logarithm multiply this last estimate further by the larger reciprocal, by the mean value theorem.
This proves the third bound, decreasing to a common exponent for distances at most one and using the second bound directly for larger distances.

All estimates before the conversion to logarithms can be tested for proposed rational powers and integral constants by real quantifier elimination, including the first estimate with \(2E\) in place of \(B\).
Search over these tuples in order of increasing total description length.
The existence proofs ensure termination and the conversion to logarithms only needs the second bound.
This proves computability and completes both versions.

## Current assessment

[Selected decision](#decision-reviewed-weighted-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:03 |
| status | open |
| reason | The two ways of controlling degeneration and the computability assertion await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted power bounds and determinant estimates, including the unweighted bounds on arbitrary compact sets of fixed rank. |
| argument | [Argument](#argument) | Continuity in measure, compact sets for the two weights, semialgebraic envelopes at zero and the conversion to logarithms. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Domain, rank, determinants and resolvent trace with variable parameters. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Convergence in measure and weak convergence of singular laws in the argument. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective real elimination with rational coefficients. |

### Decision reviewed-weighted-powers

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:06 |
| status | proved |
| reason | I accept the proof after R1705 confirmed the two compactness arguments, the one-variable estimates and effectivity with only domain and rank tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weighted power bounds and determinant estimates, including the unweighted bounds on arbitrary compact sets of fixed rank. |
| argument | [Argument](#argument) | Continuity in measure, compact sets for the two weights, semialgebraic envelopes at zero and the conversion to logarithms. |
| dependency | [C1744](Yin_C_A1744_v1.md#decision-reviewed-exact-determinants) | Domain, rank, determinants and resolvent trace with variable parameters. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Convergence in measure and weak convergence of singular laws in the argument. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective real elimination with rational coefficients. |
| review | [R1705](../audits/reviews/Yin_R_A1705_v1.md#finding) | Independent check of both weights, both tails and all determinant and continuity assertions. |
