---
author: Yin
---

# Equivariant descent of weights and increasing spectral cuts

To obtain an equivariant factorization we need weights fixed by an action, even though the vectors under test move.
The starting weights can lie in a larger algebra, with no action given there.
We retain one estimate summed over all spectral scales.

## Statement

### Weights

Let \(\mathcal M\subseteq\mathcal B\) be a unital normal inclusion of von Neumann algebras with the same faithful normal tracial state \(\tau\) on the smaller algebra by restriction.
Let a group \(G\) act on \(\mathcal M\) by trace-preserving star automorphisms \(\alpha_g\), extended by continuity in measure to \(L^0(\mathcal M)\).
Let \(\mathcal F\) be a nonempty invariant subset of \(L^0(\mathcal M)\), with no linearity requirement.
Fix \(0<q<\infty\), a finite or countable list of positive coefficients \(\beta_j\), and injective positive contractions \(v_j\in\mathcal B\).
Assume
\[
           \sup_{a\in\mathcal F}\sum_j\beta_j\|v_j a v_j\|_q^q\le K<\infty .
\]
Then there exist injective positive contractions \(w_j\) in the fixed algebra \(\mathcal M^G\) satisfying, for \(\gamma=1/(2\cdot4^{q+1})\),
\[
 \begin{split}
      \sup_{a\in\mathcal F}\sum_j\beta_j\|w_j a w_j\|_q^q
                                         &\le2\cdot4^q K,\\
      \tau(1_{[0,\sqrt{\gamma/2}\,s]}(w_j))
                           &\le (2/\gamma)\,\tau(1_{[0,s)}(v_j))
                                                \qquad(s>0).        \tag{1}
 \end{split}
\]
Neither an action on \(\mathcal B\) nor an invariant mean on \(G\) is assumed.

### Increasing cuts

For \(0<p<2\) let \(e_j\in\mathcal B\), \(j\in\mathbb Z\), be increasing projections with
\[
       \sum_j 2^{jp}\tau(I-e_j)\le A<\infty,\qquad
       \sup_{a\in\mathcal F}\sum_j 2^{(p-2)j}\|e_j a e_j\|_2^2
                                                        \le B<\infty. \tag{2}
\]
Then increasing projections \(p_j\in\mathcal M^G\) satisfy (2) in place of \(e_j\), with bounds \(C_p A,C_p B\) for a finite constant depending only on \(p\).

## Argument

### Conditional resolvents and moving tests

Use [C875](Yin_C_A0875_v1.md#a-conditional-resolvent) with the smaller algebra there equal to \(\mathcal M^G\), and write \(E:\mathcal B\to\mathcal M^G\) for the trace-preserving conditional expectation.
For \(v=v_j\) take the constructed \(w=H^{1/2}\) and put
\[
      T=I-(I+w^{-1}v^2 w^{-1})^{-1}.
\]
Thus \(E(I-T)=\gamma I\) and \(L=T^{1/2}w v^{-1}\) is a contraction.
The second inequality of (1) follows as in the kernel estimate of C875.
Raise \(v^2\) to the lower cutoff \(s^2\), changing \(I-T\) by trace norm at most \(\tau(1_{[0,s)}(v))\).
The resulting resolvent is at most \(H/s^2\).
Testing against \(h=1_{[0,\sqrt{\gamma/2}\,s]}(w)\) gives
\[
              \gamma\tau(h)\le(\gamma/2)\tau(h)+\tau(1_{[0,s)}(v)).
\]

For \(a\in\mathcal F\) put \(z=w a w\) and write \(N_z(s)=\tau(1_{(s,\infty)}(|z|))\).
Apply the two support truncations in [C875](Yin_C_A0875_v1.md#transferring-a-moment-bound) to \(\alpha_g(z)\) for any \(g\in G\).
Since \(w\) is fixed, \(T^{1/2}\alpha_g(z)T^{1/2}=L(v\alpha_g(a)v)L^*\).
The right and left supports of the high part above \(s\) are \(\alpha_g(r_s)\), \(\alpha_g(l_s)\), where
\[
                   r_s=1_{(s,\infty)}(|z|),\qquad
                   l_s=1_{(s,\infty)}(|z^*|).
\]
Cutting the two compressions of \(T\) at \(1/2\) loses at most twice the trace of the corresponding compressions of \(I-T\).
Thus the estimate before using conditional expectation in that proof gives
\[
       N_z(4s)\le N_{v\alpha_g(a)v}(s)
               +2\tau((I-T)\alpha_g(r_s+l_s)).                      \tag{3}
\]
In detail, in the retained corners the two inverse square roots have product of norms at most two.
The part of \(\alpha_g(z)\) of norm at most \(s\) shifts the threshold \(2s\) down to \(s\).
Contraction by \(L,L^*\) cannot increase this tail.
The trace law on the left is unchanged by the action.

For \(R>0\) set \(b_R(x)=\min(|x|^q,R^q I)\), \(J_R(x)=\tau(b_R(x))\).
Integrating (3) against \(q s^{q-1}\) from zero to \(R\) gives
\[
   4^{-q} J_R(z)\le
      \|v\alpha_g(a)v\|_q^q+
      2\tau\big((I-T)\alpha_g(b_R(z)+b_R(z^*))\big).                \tag{4}
\]
Indeed the integrated left side is \(4^{-q}J_{4R}(z)\), and the last integral uses scalar spectral calculus and normal trace pairings.
A trace-preserving automorphism is normal by comparison on increasing projection suprema.

### One averaging operation for all summands

Fix \(a,R\) and a finite set of indices, writing \(z_j=w_j a w_j\).
For a finite list \(Z_j\in\mathcal M\), the tuple of trace-preserving expectations onto \(\mathcal M^G\) belongs to the \(L^2\)-closed convex hull of
\[
                           (\alpha_g(Z_j))_j,\qquad g\in G.
\]
Indeed the unique vector of least norm in this closed convex hull is fixed under the simultaneous unitary operators on the Hilbert direct sum.
Each component is bounded by the original operator norm, by weak-star compactness of the bounded ball and testing \(L^2\) convergence against bounded densities.
Thus it lies in \(\mathcal M^G\).
Its pairings with that algebra agree with those of the original component since the trace is preserved.
This gives the assertion by the characterization of the [trace-preserving expectation](../literature/pdf/AP18.pdf#page=146), as in [C873](Yin_C_A0873_v1.md#centering-without-an-invariant-mean).

Sum (4) with the given weights on this finite set.
The sum of its first terms on the right is bounded by \(K\) for each **same** \(g\).
Use the convex combinations just obtained for \(Z_j=b_R(z_j)+b_R(z_j^*)\).
The last trace pairings are continuous on \(L^2\), including in \(\mathcal B\).
The expectation onto \(\mathcal M^G\) on these inputs is the restriction of \(E\).
Consequently each last term converges under the convex combinations to
\[
        2\tau((I-T_j)E(Z_j))=2\gamma\tau(Z_j)=4\gamma J_R(z_j).
\]
The bounded truncated sum \(S=\sum_j\beta_j J_R(z_j)\) over the finite set satisfies
\(4^{-q} S\le K+4\gamma S\).
After absorption increase \(R\) and take all finite subsets.
This proves (1).

### Restoring nested projections

Assume (2).
It implies \(e_j\uparrow I\) at positive infinity.
Let \(c_l=(3/4)4^{-l}\) for \(l\ge0\), and take
\[
                     v_j=\sum_{l\ge0} c_l e_{j+l}.
\]
These are injective positive contractions equal to \(I\) on \(e_j\).
For each \(a\) one has
\[
          \|v_j a v_j\|_2^2\le
            \sum_{l,m\ge0} c_l c_m
                   \|e_{j+\max(l,m)} a e_{j+\max(l,m)}\|_2^2 .
\]
For finite partial sums this follows by convexity of the squared Hilbert norm, using zero for the missing mass, and nesting on both sides.
Pass to the limit by continuity of multiplication in measure and lower semicontinuity of the moment as in [C875](Yin_C_A0875_v1.md#truncation-and-weights).
After multiplication by \(2^{(p-2)j}\) and summation, the right side is at most
\[
                    B\sum_{l,m\ge0}c_l c_m 2^{(2-p)\max(l,m)} .
\]
This series converges for \(p>0\), by splitting into \(m\le l\) and \(m>l\).

Use (1) for \(q=2\), \(\beta_j=2^{(p-2)j}\).
Cut the resulting \(w_j\) to \(h_j=1_{[\sqrt{\gamma/2},1]}(w_j)\).
Then \(\tau(I-h_j)\le(2/\gamma)\tau(I-e_j)\) by (1) at \(s=1\), and
\(\|h_j a h_j\|_2\le(2/\gamma)\|w_j a w_j\|_2\) by the two truncated inverses.
Finally \(p_j=\bigwedge_{k\ge j}h_k\) are increasing and the compressed norms cannot increase.
The trace cost satisfies
\[
    \sum_j 2^{jp}\tau(I-p_j)
       \le\sum_k\tau(I-h_k)\sum_{j\le k}2^{jp}
       =(1-2^{-p})^{-1}\sum_k2^{kp}\tau(I-h_k).
\]
Both bounds follow.

## Current assessment

[Selected decision](#decision-reviewed-equivariant-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:13 |
| status | open |
| reason | Check conditional descent in the presence of moving test elements and a countable sum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary invariant families, all finite positive exponents, uniform transfer of a sum of moments and two bounds on nested projections. |
| argument | [Argument](#argument) | Conditional resolvent, two support truncations, convex averages of simultaneous translates, absorption and smoothing of increasing projections. |
| dependency | [C875](Yin_C_A0875_v1.md#decision-reviewed-weight-descent) | Conditional weight with prescribed relative resolvent, trace loss before expectation and moment estimates. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 for trace-preserving expectations in the inclusion chain. |
| support | [C873](Yin_C_A0873_v1.md#centering-without-an-invariant-mean) | Simultaneous averaging in a Hilbert direct sum. |

### Decision reviewed-equivariant-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:18 |
| status | proved |
| reason | Simultaneous translates preserve the sum bound before averaging. Truncation permits absorption after averaging. The smoothed projections then pass to increasing cuts in the fixed algebra without extending the action. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary invariant families, all finite positive exponents, uniform transfer of a sum of moments and two bounds on nested projections. |
| argument | [Argument](#argument) | Conditional resolvent, two support truncations, convex averages of simultaneous translates, absorption and smoothing of increasing projections. |
| dependency | [C875](Yin_C_A0875_v1.md#decision-reviewed-weight-descent) | Conditional weight with prescribed relative resolvent, trace loss before expectation and moment estimates. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 for trace-preserving expectations in the inclusion chain. |
| support | [C873](Yin_C_A0873_v1.md#centering-without-an-invariant-mean) | Simultaneous averaging in a Hilbert direct sum. |
| review | [R834](../audits/reviews/Yin_R_A0834_v1.md#finding) | Independent check of both parts including the trace endpoints, losses in two moving corners, summation, conditional expectations and the nested projections. |
