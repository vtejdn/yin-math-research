---
author: Yin
---

# Large tensor intersections missed by all scalar subspaces and all small slice ranks

On 26 December 2026 UTC I tested the ordinary tensor comparison for Yin's [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The initial example in [L170](../ledger/Yin_L_A0170_v1.md#a-dimension-count) has a large intersection already forced by the dimension count on a scalar coordinate block.
I use its construction, proposed by a parallel researcher, and place a separate pair of linked coordinates on each side.
This removes every such scalar explanation while preserving the large slice ranks.
The argument below includes the dimension count.

## Statement

For finite-dimensional complex spaces \(H,A,B\), take
\[
           E\subset H\otimes A,\qquad F\subset H\otimes B.
\]
Use the common order \(H,A,B\) in
\[
       W(E,F)=(E\otimes B)\cap(A\otimes F),\qquad
       b(E,F)=\frac{\dim W(E,F)}{\dim A\dim B}.
\]
The two slice ranks of a tensor are the dimensions of its smallest supporting subspaces on \(A,B\), equivalently the ranks of the contraction maps from \(A^*,B^*\), respectively.
For a subspace \(L\subseteq H\) put
\[
          e(L)=\frac{\dim(E\cap(L\otimes A))}{\dim A},\qquad
          f(L)=\frac{\dim(F\cap(L\otimes B))}{\dim B}.
\]
Addition of dimensions inside \(L\otimes A\otimes B\) gives the lower bound \(b(E,F)\ge e(L)+f(L)-\dim L\).
The right side is the scalar subspace expression in [C541 (7)](Yin_C_A0541_v1.md#a-finite-dimensional-test-for-free-intersections), since the rank of the restriction of the complementary projection is the dimension lost on taking the intersection.
Here the two sides act in separate tensor factors.

For **each** positive multiple \(n\) of five take \(\dim H=12\) and \(\dim A=\dim B=2n\).
There are \(E,F\) with all three properties
\[
 \begin{aligned}
           b(E,F)&\ge 1/20,\\
           e(L),f(L)&\le \tfrac14\dim L\quad\text{for every }L\subseteq H,\\
           \min(r,s)&\ge 6n/5\quad\text{for the slice ranks of every }
                                  0\ne w\in W(E,F).
 \end{aligned}                                                    \tag{1}
\]
In dimension 24 for \(H\) one can take two pairs \(E_i,F_i\) with \(b(E_i,F_i)=0\), with the subspace bounds for each side, and with (1) on both off-diagonal pairs.
This gives no array of unbounded length at fixed parameters as considered in [C1918](Yin_C_A1918_v1.md#statement).

## Argument

### An intersection with large slice ranks

Use \(H_0=\mathbb C^3\) and \(A_0=B_0=\mathbb C^n\) as separate spaces.
Choose \(E_0\subset H_0\otimes A_0,\ F_0\subset H_0\otimes B_0\) each of dimension \(8n/5\).
Their intersection in the three factors has dimension at least \(2(8n/5)n-3n^2=n^2/5\).
We can choose the pair to exclude all nonzero tensors whose slice ranks \(r_0,s_0\) have sum less than \(8n/5\).

Indeed the two supports and a tensor in them cost at most
\[
                  r_0(n-r_0)+s_0(n-s_0)+3r_0s_0
\]
complex parameters.
The contraction image from \(B_0^*\) of dimension \(s_0\) must lie in \(E_0\), costing \(7ns_0/5\) parameters from the space of choices of \(E_0\).
This follows by choosing an \((8n/5-s_0)\)-plane in the quotient of dimension \(3n-s_0\).
The other side loses \(7nr_0/5\) parameters.
The resulting count minus the dimension of all pairs is at most
\[
           -2n(r_0+s_0)/5+(r_0+s_0)^2/4,
\]
since \(3r_0s_0-r_0^2-s_0^2\le(r_0+s_0)^2/4\).
This is strictly negative in the proposed exclusion range.

In detail, an \(a\)-plane in dimension \(b\) has charts with an identity minor and \(a(b-a)\) free entries.
For fixed ranks choose nonzero minors of the contractions to extract bases and coordinate complements by elimination.
These choices give rational charts for the resulting pairs by the quotient construction, with at most the indicated number of parameters.
Their images have measure zero in the charts of all pairs.
Indeed cover the open domains of the rational formulas by countably many closed cubes on which they are Lipschitz.
Subdividing such a cube in real dimension \(p\) into cubes of side at most \(\epsilon\) covers its image in dimension \(q>p\) by sets of total volume \(O(\epsilon^{q-p})\).
There are finitely many ranks and chart choices.
This proves the exclusion, and both ranks are at least \(3n/5\) since neither exceeds \(n\).

### Separating the coordinate restrictions

Write
\[
        H=U\otimes V\otimes H_0,\qquad A=U'\otimes A_0,\qquad B=V'\otimes B_0,
\]
where \(U,V,U',V'\) are copies of \(\mathbb C^2\) with their indicated bases.
Use \(\omega_U=\sum_{a=1}^2 u_a\otimes u'_a\) and similarly \(\omega_V\).
Up to the indicated permutations of tensor factors take
\[
            E=\mathbb C\omega_U\otimes V\otimes E_0,\qquad
            F=U\otimes\mathbb C\omega_V\otimes F_0 .
\]
Then exactly
\[
              W(E,F)=\mathbb C\omega_U\otimes\mathbb C\omega_V
                                     \otimes W(E_0,F_0).           \tag{2}
\]
Indeed expand in bases of \(U\otimes U'\) and \(V\otimes V'\) beginning with the displayed vectors.
The first membership kills all but the first basis position on the first pair and the second membership does this on the second pair.
The remaining coefficient must satisfy both original memberships, and they suffice.
Thus \(b\ge(n^2/5)/(4n^2)\).
Contraction on \(A\) in (2) gives two copies of the old contraction image, distinguished by \(u_1,u_2\), tensored with the fixed nonzero \(\omega_V\).
The same applies on \(B\), proving the rank bounds.

For any \(L\) put
\[
              K=\{z\in V\otimes H_0: U\otimes z\subseteq L\}.
\]
Here \(U\otimes z\) denotes the subspace of tensors \(u\otimes z\).
Then \(2\dim K\le\dim L\).
Write an element of \(E\) as \(\omega_U\otimes\sum_j z_j\otimes a_j\) with \(a_j\) a fixed basis of \(A_0\).
Membership in \(L\otimes A\) implies \(u_a\otimes z_j\in L\) for both \(a\) and every \(j\), by extracting the \(u'_a\otimes a_j\) coefficient.
All \(z_j\) therefore lie in \(K\).
The dimension is at most \(n\dim K\), giving \(e(L)\le\dim L/4\).
Exchanging the pairs gives the second bound.

Finally use two disjoint copies of \(H\) in direct sum, the first for \(E_1,F_2\) and the second for \(E_2,F_1\).
Each diagonal intersection is zero by coordinate support.
For either subspace test on the enlarged space replace \(L\) by its intersection with the relevant summand, which only decreases its dimension.
This proves the two-index assertion.

Consequently even a fixed positive excess over all scalar lower bounds cannot supply a nonzero vector of bounded slice rank.
The linked pairs themselves use fixed dimension two, so this does not exclude tests using auxiliary matrix coordinates or the possibility of a bound on the number of indices.

## Current assessment

[Selected decision](#decision-reviewed-large-slice-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:41 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three simultaneous bounds in (1), their normalization and the two-index version. |
| argument | [Argument](#argument) | Dimension count, exact tensor factorization, doubling of ranks, uniform scalar subspace bound and disjoint summands. |

### Decision reviewed-large-slice-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:44 |
| status | proved |
| reason | I accept (1) and the two-index construction. The dimension gap persists with no positive lower bound from any scalar subspace and both slice ranks growing linearly. This rules out the proposed implication but does not decide the array bound or complete deletion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The three simultaneous bounds in (1), their normalization and the two-index version. |
| argument | [Argument](#argument) | Dimension count, exact tensor factorization, doubling of ranks, uniform scalar subspace bound and disjoint summands. |
| review | [R1884](../audits/reviews/Yin_R_A1884_v1.md#finding) | Independent review of the dimension count, tensor restrictions, ranks, scalar subspaces, two indices and comparison scope. |
