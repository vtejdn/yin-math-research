---
author: Yin
---

# Restricting the one-sided test to an intersection of subgroups

I obtained this result on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In [C2215](Yin_C_A2215_v1.md#two-signs-and-coset-restrictions) the two endpoint projections of the second operator give two divergent systems.
A different division of the same spectral space can take the divergence down to the intersection of two support groups.
The price for using less than half the space is a possible change in the power of the logarithm.

## Statement

Take selfadjoint contractions \(U,T\) with the same symmetric law in a finite von Neumann algebra with a faithful normal tracial state \(\tau\).
Assume \(1-U\) injective and write
\[
 A=1-T^2,\qquad p(t)=\mathbf1_{[1-e^{-t},1]}(U),\qquad F(t)=\tau p(t).
\]
As in [C2215 (1)](Yin_C_A2215_v1.md#two-signs-and-coset-restrictions) suppose that for large \(t\), with \(c,C>0\) and \(d\ge0\),
\[
                F(t)\ge c/t,\qquad
                \tau(Ap(t))\le C(1+t)^d e^{-2t}.                      \tag{1}
\]
In particular either of the [two tests of C2173](Yin_C_A2173_v1.md#two-tests-at-the-upper-endpoint) suffices under the hypotheses there.

### A cut on the second operator

Let \(q(s)=\mathbf1_{[1-e^{-s},1]}(|T|)\).
In any finite tracial extension, let \(B\) be a projection commuting with these \(q(s)\) for large \(s\) and satisfying
\[
                 \tau(Bq(s))\ge\gamma\tau(q(s)),\qquad 0<\gamma\le1 .
\]
Use the original trace scale on the corner \(B\) and put
\[
               D_B=B(1-U)B,\qquad G(v)=\tau\mathbf1^B_{[0,e^{-v}]}(D_B).
\]
The superscript restricts the spectral projection to the corner.
Then \(D_B\) is injective there, and at least one of the following holds.

1. \(\limsup_{v\to\infty}vG(v)>0\), hence \(\tau\log D_B=-\infty\) in the corner.
2. \(\gamma<1/2\) and for some \(a>0\) and all large \(t\),
   \[
             F(t)\ge a t^{-\beta},\qquad \beta=\log_2(2-2\gamma)<1.     \tag{2}
   \]

If \(\gamma>1/2\) the limsup can be replaced by a liminf.
For \(\gamma=1/2\) the first conclusion holds with no upper bound hypothesis on \(F\).

### Subgroup restriction

Now take \(U,T\in M_k(\mathbb C G)\) for a countable discrete group \(G\), with normalized regular matrix trace.
Write \(H=\langle\operatorname{supp}U\rangle\), take any \(K\) containing \(\operatorname{supp}T^2\), and set \(J=H\cap K\).
Use \(E_K\) for coefficient restriction.
Join \(Kg\) to \(Ksg\) on the set of right cosets whenever \(g\in G\) and \(s\in\operatorname{supp}U\setminus K\).
Suppose there is a random independent set in this graph with law invariant under all right translations and inclusion probability \(\gamma>0\) at each vertex.
For example,

* if a sign character on \(\langle K,H\rangle\) is trivial on \(K\) and negative on the indicated \(s\), use \(\gamma=1/2\),
* if the degree \(b=|\{Ksh:s\in\operatorname{supp}U\setminus K,\ h\in K\}|\) is finite, one can always use \(\gamma=1/(1+b)\).

Then the same alternatives and liminf assertion hold with \(G(v)\) replaced by the spectral mass through \(e^{-v}\) of
\[
                            D=1-E_K U=1-E_J U                           \tag{3}
\]
over \(J\).
They also hold with the spectral mass of \(|Z|\), where \(Z\) is the single block column over \(J\) consisting of
\[
                g^{-1}X_{gJ},\qquad X\in\{1-U,A\} .                  \tag{4}
\]
Here \(X_{gJ}\) is the part on a left coset, taking one representative per nonempty part and the identity on \(J\).
Both \(D\) and \(Z\) are injective.
Thus when the first conclusion holds for (3), rational entries of \(U,T\) give positive injective integral examples of divergent logarithm of width \(k\) on **\(J\)**, by clearing denominators in \(D\) and \(Z^*Z\).
In particular, at \(\gamma\ge1/2\) a scalar pair cannot have even one singleton part in (4), since its translate is a nonzero multiple of the identity.
At smaller \(\gamma\) such a part forces (2).

## Argument

### Cost of the discarded subspace

Positivity and injectivity of \(1-U\) give injectivity on every compression, since a kernel vector would be killed by \((1-U)^{1/2}\).
Symmetry gives \(\tau q(s)=2F(s)\) for \(s>0\).
For \(s\) large with \(s<2t\), set \(w=2t-s\), \(h=2(1-\gamma)\) and
\[
                  r=p(t)\wedge(1-(1-B)q(s)).
\]
The dimension formula and \(A\ge e^{-s}(1-q(s))\) give
\[
 \tau r\ge F(t)-h F(s),\qquad
 \|(1-B)r\|_2^2\le\|(1-q(s))p(t)\|_2^2
                         \le C(1+t)^d e^{-w}.                         \tag{5}
\]
Indeed \((1-B)q(s)r=0\).
When \(t<s<2t\), we have
\[
 \|(1-U)^{1/2}Br\|_2^2
 \le 2\|(1-U)^{1/2}r\|_2^2+4\|(1-B)r\|_2^2
 \le 2e^{-t}+4C(1+t)^d e^{-w}.
\]
Test \(r\) on \(1-B\) and on the part of \(B\) where \(D_B>e^{-w/2}\).
The second trace is bounded by the last display times \(e^{w/2}\).
Thus uniformly for these \(s\),
\[
               F(t)\le hF(s)+G(w/2)+O((1+t)^d e^{-w/2}).             \tag{6}
\]

For \(h<1\) set \(s=3t/2\) and use monotonicity of \(F\) and (1) to obtain the liminf claim.
Suppose \(1\le h<2\) and \(G(v)=o(1/v)\).
Fix \(h<\sigma<2\).
Using \(s=\sigma t\) gives
\[
                     F(t)\le hF(\sigma t)+o(1/t).
\]
Start at a sufficiently large \(t_0\) and iterate.
The sum of the errors through any number of steps is at most \(\epsilon t_0^{-1}\sum_{j\ge0}(h/\sigma)^j\).
Choose \(\epsilon\) to make this less than \(c/(2t_0)\).
It follows that \(F(\sigma^j t_0)\ge c h^{-j}/(2t_0)\) for every \(j\).
This is impossible for \(h=1\) since \(F\) tends to zero.
Otherwise monotonicity gives \(F(t)\ge c_1 t^{-\alpha}\) for all large \(t\), where \(\alpha=\log_\sigma h<1\).

Pick \(\alpha<\theta<1\).
Repeat (6) on \(t_{j+1}=2t_j-t_j^\theta\), starting with a new large \(t_0\).
We have \(2^{j-1}t_0\le t_j\le2^jt_0\) for all \(j\).
Indeed \(t_{j+1}\ge3t_j/2\), so the losses \(t_j^{\theta-1}/2\) in the product for \(t_j/(2^jt_0)\) sum to less than \(1/2\) for large \(t_0\).
Now the total weighted error is
\[
            O\left(\sum_{j\ge0} h^j t_j^{-\theta}\right)
              =O(t_0^{-\theta})< c_1 t_0^{-\alpha}/2
\]
since \(2^\theta>h\).
This gives \(F(t_j)\ge c_1 t_0^{-\alpha} h^{-j}/2\).
Monotonicity between consecutive points proves (2).
Finally a decreasing tail with positive limsup after multiplication by its argument has infinite integral, by taking disjoint intervals \([v/2,v]\) along a suitable sequence.
This proves the logarithmic assertion.

### Realizing the cut and retaining all the rows

The coset graph has no loops, is undirected by selfadjointness and has a transitive right action.
With the indicated sign character it is bipartite, as is seen on each right coset of \(\langle K,H\rangle\) by choosing a representative.
Choose independently a fair side in each connected component, using a fair inclusion choice for isolated vertices.
Right translation permutes components, possibly exchanging sides, so preserves the law.
For finite degree put independent uniform \([0,1]\) labels on the vertices and keep the strict minima among each vertex and its neighbors.
This gives the stated probability.

In general let \(y\) be the random indicator on the cosets and use the action
\((hy)(Kg)=y(Kgh)\).
In the tracial fields of [C2094](Yin_C_A2094_v1.md#dimensions-on-a-measurable-set), dividing the matrix trace by \(k\), take for \(B\) multiplication at coordinate \(g\) by \(y(Kg)\).
It commutes with left translation by \(K\), hence with \(q(s)\).
For every constant convolution projection \(P\), \(\tau(BP)=\gamma\tau(P)\) by evaluation on the identity coordinate.
The independent set condition gives \(BsB=0\) for each discarded label \(s\).
Thus \(D_B=BD\) with \(B\) commuting with \(D\), so \(G(v)\) is exactly \(\gamma\) times the mass in (3).
The law of a convolution over \(J\) is the same on \(J\) and on \(G\), by restriction of the trace.
This proves the assertion for \(D\), including injectivity.

Let \(r_v=\mathbf1_{[0,e^{-v}]}(D)\).
Since \(r_v\) is over \(J\),
\[
 \tau((1-U)r_v)=\tau(Dr_v)\le e^{-v},\quad
 \|(1-U)r_v\|_2^2\le2e^{-v},\quad
 \|(1-p(v/2))r_v\|_2^2\le e^{-v/2}.
\]
It follows from (1) and \(0\le A\le1\) that
\[
  \|A r_v\|_2^2\le 2\|A p(v/2)\|_2^2+2 e^{-v/2}=O(e^{-v/2}).
\]
For each \(X\) the terms \(X_{gJ}r_v\) are orthogonal in \(L^2\) by their disjoint Fourier supports.
Consequently \(\|Zr_v\|_2^2=O(e^{-v/2})\), summing the squared norms of the rows of blocks.
The mass for \(|Z|\) through \(e^{-v/8}\) is at least \(\tau r_v-O(e^{-v/4})\) by testing \(r_v\) on the complementary projection.
The kernel of \(Z\) is zero since \(1-U\) can be reconstructed by summing left translates of its rows.
The conclusions for the column and the two cleared matrices now follow, since squaring singular values and multiplying by positive constants preserve divergence of the logarithm here.

## Current assessment

[Selected decision](#decision-reviewed-intersection-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:46 |
| status | open |
| reason | Independent verification of the quantitative alternatives and the intersection assertion is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compression at any density and restriction of two lists of coset parts to a common subgroup. |
| argument | [Argument](#argument) | Loss of dimension, two successive choices of scales, invariant cuts and estimates on the translated parts. |
| dependency | [C2215](Yin_C_A2215_v1.md#decision-reviewed-signed-cycles) | Sufficiency of either C2173 hypothesis for (1) and the original division by signs. |
| dependency | [C2094](Yin_C_A2094_v1.md#decision-reviewed-measurable-cuts) | Covariant tracial fields and dimensions on a probability space for a countable group. |

### Decision reviewed-intersection-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:49 |
| status | proved |
| reason | The corner estimate and its two scale iterations give the stated alternatives, with the full intersection system verified independently. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Compression at any density and restriction of two lists of coset parts to a common subgroup. |
| argument | [Argument](#argument) | Loss of dimension, two successive choices of scales, invariant cuts and estimates on the translated parts. |
| dependency | [C2215](Yin_C_A2215_v1.md#decision-reviewed-signed-cycles) | Sufficiency of either C2173 hypothesis for (1) and the original division by signs. |
| dependency | [C2094](Yin_C_A2094_v1.md#decision-reviewed-measurable-cuts) | Covariant tracial fields and dimensions on a probability space for a countable group. |
| review | [R2276](../audits/reviews/Yin_R_A2276_v1.md#finding) | Independent whole review of the density thresholds, tracial fields, support restriction and all block rows. |
