---
author: Yin
---

# Moving a finite list out of a subgroup and comparing the nonzero spectral tails

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I considered on 1 January 2027 UTC how to discard some of the positions before counting stabilizer cosets in [C2980 v2](Yin_C_A2980_v2.md#two-tests-on-the-ratios).
A single suitable inverse word suffices.
The comparison accounts for the kernel, even when the input has no finite Gram presentation.

## Statement

### Two cuts and the kernel

Let \(\Gamma=\langle a,b\rangle\) act by automorphisms of a discrete group \(G\).
Take a positive contraction \(P\in M_k(\mathcal N(G))\), \(k\ge1\), satisfying
\[
  \langle P\xi,\xi\rangle
     \le e^d\sqrt{\langle(aP)\xi,\xi\rangle
                         \langle(bP)\xi,\xi\rangle},\qquad d\ge0      \tag{1}
\]
on \(\ell^2(G)^k\).
Let \(D\le G\) be \(\Gamma\)-invariant and \(H\le G\) contain \(D\) and the Fourier support of \(P\), the union of the supports of the entries.
Write \(E_L\) for restriction to the subgroup \(L\) and put \(Y=E_D P\).
Suppose there is a word \(w\) of length \(l\) in \(a^{-1},b^{-1}\) with
\[
                          E_H(wP)=wY.                               \tag{2}
\]
Allow the empty word.

Then \(Y\) is a positive contraction satisfying (1) and the kernel projections of \(P,Y\) agree.
For \(\tau=\mathrm t/k\) the normalized regular matrix trace, put
\[
       p_X(t)=\tau\mathbf1_{(0,e^{-t}]}(X),\qquad t\in\mathbb R
\]
for a positive contraction \(X\).
We have
\[
    p_P(t)\le p_Y(2^{-l}t-2d),\qquad
    p_Y(t)\le 2p_P(t-\log2).                                       \tag{3}
\]
In particular the nonzero negative logarithms have the same finite positive moment orders.
For \(L(X)=\int_0^\infty p_X(t)\,dt\),
\[
                L(P)\le 2^l\big(L(Y)+2d\,p_Y(0)\big),\qquad
                L(Y)\le p_Y(0)\log2+2L(P).                         \tag{4}
\]
These are normalized losses.
For a positive contraction over the integral group ring the loss in the Task convention is \(k L(P)=-\mathcal P_G(P)\).
The subgroup and ambient traces agree on the smaller algebra by right translation of the regular space.

### How to choose the word

It suffices that
\[
       \{g\in\Gamma:g(\operatorname{supp}P\setminus D)\cap H
                                     \ne\varnothing\}
             \ \subseteq\ \bigcup_{i=1}^N v_i J_i,\qquad
                 \theta=\sum_{i=1}^N[\Gamma:J_i]^{-1}<1,             \tag{5}
\]
where \(J_i\le\Gamma\) and the reciprocal of an infinite index is zero.
In that case take
\[
             l\le 2\left\lceil18N^2/(1-\theta)^2\right\rceil.        \tag{6}
\]
This includes \(N=0\).

For example let \(\sigma\) assign to each element of \(G\) a subset of a \(\Gamma\)-set \(\Omega\), with
\[
 \sigma(e)=\varnothing,\quad \sigma(x^{-1})=\sigma(x),\quad
 \sigma(xy)\subseteq\sigma(x)\cup\sigma(y),\quad
 \sigma(gx)=g\sigma(x)\quad(g\in\Gamma,\ x,y\in G).                   \tag{7}
\]
In the last formula \(gx\) means the action.
Write \(G_C=\{x:\sigma(x)\subseteq C\}\) for \(C\subseteq\Omega\).
Take a \(\Gamma\)-invariant subset \(C\), put \(D=G_C\), and assume
\[
                F=\bigcup_{x\in\operatorname{supp}P}
                             \big(\sigma(x)\setminus C\big)
\]
is finite of size \(n\).
With \(H=G_{C\cup F}\), condition (2) holds for a word of length at most \(36 n^4\) if every point of \(F\) has infinite orbit.
It also holds with length at most \(144 n^4\) if each orbit in question has size greater than \(2n^2\).
A choice for \(C\) in the first case is the set of all points of finite orbit, provided the displayed finiteness holds.

## Argument

### Passing the spectral cuts

Restriction to a subgroup amounts to retaining the diagonal blocks on its right cosets in the regular representation.
Since \(D\) is invariant, the same restriction sends \(aP,bP\) to \(aY,bY\).
Sum the inequalities on the coset components of a vector and apply Cauchy–Schwarz to obtain (1) for \(Y\).
The projections \(\mathbf1_{\{0\}}(Y)\) and \(\mathbf1_{\{0\}}(P)\) will be denoted by \(R_Y,R_P\).
We have
\[
                \tau(R_Y P)=\tau(R_Y Y)=0
\]
by the restriction formula for the trace, so \(R_Y\le R_P\).

As in the [inverse word estimate of C2980 v2](Yin_C_A2980_v2.md#the-induction-and-its-first-step), for a unit vector \(\xi\) in the full regular space and \(s=a,b\), translating (1) gives
\[
        \langle(s^{-1}P)\xi,\xi\rangle
                       \le e^d\langle P\xi,\xi\rangle^{1/2}.
\]
Applying the inequality after any prefix gives
\[
        \langle(wP)\xi,\xi\rangle
                 \le e^{2d}\langle P\xi,\xi\rangle^{2^{-l}}
\]
since the sum of the powers of \(1/2\) is at most two.
Put \(Q_t=\mathbf1_{[0,e^{-t}]}(P)\) and take a unit vector \(\xi\) in its range.
Each \(H\)-coset component is also in this range, since \(P\) is over \(H\).
Apply the last bound to each normalized nonzero component and sum with the squared norms of the components as weights.
By (2) this gives
\[
                 \langle(wY)\xi,\xi\rangle
                                     \le \exp(2d-2^{-l}t).
\]
Thus \(\tau Q_t\le\tau\mathbf1_{[0,\exp(2d-2^{-l}t)]}(Y)\).
Indeed the corresponding lower spectral projection of \(wY\) is injective on the range of \(Q_t\), by the strict inequality on its orthogonal complement.
Take support traces of the product of the projections and use trace preservation by \(w\).
Let \(t\to\infty\).
This gives \(\tau R_P\le\tau R_Y\), hence equality of the projections by faithfulness.
Subtract this common kernel trace to obtain the first bound of (3).

For the second bound put \(Q=\mathbf1_{(0,e^{-t}]}(Y)\).
Then \(QR_P=0\) and
\[
            \tau(QP)=\tau(QY)\le e^{-t}\tau Q,\qquad
            \tau(QP)\ge 2e^{-t}\tau(Q\mathbf1_{(2e^{-t},1]}(P)).
\]
Here the projection for an empty interval is zero.
Consequently at least half the trace of \(Q\) lies on the nonzero portion up to \(2e^{-t}\) in the sense that
\(\tau(Q\mathbf1_{(0,2e^{-t}]}(P))\ge\tau Q/2\).
This is at most \(p_P(t-\log2)\), proving (3).
Integration yields (4), using \(p_X(t)=p_X(0)\) at negative arguments, and integration with \(q t^{q-1}\) for \(q>0\) gives the moment assertion.
Indeed on a bounded initial interval the integrals are finite, and after doubling the positive shift in each rescaled argument, the changed variable is comparable to \(t\).

### An inverse word avoiding finitely many cosets

For comparison, [Neumann's covering lemma as recorded by Lettl and Sun, Theorem 1.1](../literature/pdf/LS08.pdf#page=1) excludes a finite cover by cosets of infinite-index subgroups.
We need an element of the inverse monoid, a length bound and the allowance in (5) for finite indices.
Adapt the [path estimate of C909](Yin_C_A0909_v1.md#decay-on-an-infinite-conjugacy-class) using variance for the two possibly nonsymmetric walks.

On any transitive \(\Gamma\)-set \(V\) of size \(b_0\), possibly infinite, let \(A,B\) be the permutation matrices of \(a^{-1},b^{-1}\), acting on columns.
For \(T=(I+A+B)/3\) and a basis vector at a point \(v\), put \(f=T^j\delta_v,\ c_j=\|f\|_2^2\), with counting measure.
Then \(f\) is nonnegative, has finite support and sums to one.
Let \(u_j=c_j-b_0^{-1}\ge0\), with the same convention at infinity.
Variance gives
\[
 c_j-c_{j+1}=\big(\|f-Af\|_2^2+\|f-Bf\|_2^2+\|Af-Bf\|_2^2\big)/9 .
\]
Follow a simple path using either direction of the permutation edges from a point where \(f\) is maximal to one where \(f\le b_0^{-1}\).
Such a path exists by transitivity as a group and the mass and support properties.
Telescope \(f^2\) along the path.
The sum of squared differences is at most \(9(c_j-c_{j+1})\) and the sum of squared neighboring sums is at most \(4c_j\), because a vertex is counted at most twice.
Since \(\max f\ge c_j\), Cauchy–Schwarz gives
\[
       c_j^2 u_j^2\le (c_j^2-b_0^{-2})^2
                                    \le36 c_j(c_j-c_{j+1}).
\]
Thus \(u_j-u_{j+1}\ge u_j^3/36\).
Taking reciprocal squares at positive terms gives \(u_{j+1}^{-2}\ge u_j^{-2}+1/18\), and zero persists.
The same reasoning applies to \(T^*\).
For \(v,z\in V\) split an even number of steps in half to obtain
\[
       \langle T^{2j}\delta_v,\delta_z\rangle
                       \le b_0^{-1}+(1+j/18)^{-1/2}.                 \tag{8}
\]
Indeed use the inner product of \(T^j\delta_v\) and \((T^*)^j\delta_z\), subtracting the constant probability vector from both when the set is finite, and use \(u_0\le1\).

For each \(i\) apply (8) on \(\Gamma/J_i\) starting at \(J_i\) and ending at \(v_i J_i\).
This is the probability of membership of the random product in that coset, using a common sequence of independent uniform choices from \(e,a^{-1},b^{-1}\).
For \(N>0\) take \(j=\lceil18N^2/(1-\theta)^2\rceil\).
The sum of the probabilities is at most \(\theta+N(1+j/18)^{-1/2}<1\).
Some product avoids the union.
Delete its identity steps to get (6).
When \(N=0\) take the identity.
Now (5) gives (2) since \(wD=D\subseteq H\), proving the claim.

For (7), \(G_C,G_{C\cup F}\) are subgroups by the three conditions for group operations.
The former is invariant.
If \(gF\cap F=\varnothing\), each label outside \(D\) in the support has a point outside \(C\) carried to a point outside \(C\cup F\).
Thus the exceptional set in (5) is covered by the sets \(\{g:gu=v\}\) for \(u,v\in F\).
Each nonempty one is a left coset of the stabilizer of \(u\), with index equal to the size of its orbit.
Now \(N\le n^2\), with \(\theta=0\) in the infinite case and \(\theta\le1/2\) in the second case.
This gives the two asserted lengths.

For the comparison in (8) I also checked [Morris and Peres, arXiv v2, pp. 1 and 3, Theorem 2](../literature/pdf/MP05--arxiv-v2.pdf#page=3) and the [local source note](../audits/literature/MP05/readme.md#yin).
When the directed walk on the infinite orbit is irreducible, counting measure is stationary, the holding probability is at least \(1/3\), and a finite nonempty set has at least one outgoing move.
Thus the conductance profile at volume \(s\) is at least \(1/(3s)\), giving the same order of decay from their integral.
Group transitivity alone need not give directed irreducibility.
The variance argument proves (8) in both cases without appealing to the external theorem or assuming reversibility.

## Current assessment

[Selected decision](#decision-reviewed-inverse-word)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality of kernel projections, comparison of both nonzero spectral tails, an explicit inverse word outside a union of cosets, and the application to a support map. |
| argument | [Argument](#argument) | Compression on all right cosets, path variance on finite and infinite permutation sets for the walk and its adjoint, and one shared choice of inverse word. |
| support | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Inverse propagation of the scalar quadratic form estimate. |
| support | [C909](Yin_C_A0909_v1.md#decision-reviewed-regular-sequence) | Path proof for an infinite conjugacy class, adapted here to finite sets and two nonsymmetric walks. |
| support | [LS08, Theorem 1.1](../literature/pdf/LS08.pdf#page=1) | Comparison with Neumann's qualitative statement for a group covered by cosets. |
| support | [MP05, Theorem 2](../literature/pdf/MP05--arxiv-v2.pdf#page=3) | Attribution of the decay rate in the irreducible infinite case. The bound here is proved directly. |

### Decision reviewed-inverse-word

| Field | Value |
| --- | --- |
| date | 2027-01-01T23:48 |
| status | proved |
| reason | One displacement works for all spectral cuts. Compression in both directions gives equality of the kernel projections before they are subtracted. The two walks and their centered norms give the length bound without requiring directed irreducibility. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality of kernel projections, comparison of both nonzero spectral tails, an explicit inverse word outside a union of cosets, and the application to a support map. |
| argument | [Argument](#argument) | Compression on all right cosets, path variance on finite and infinite permutation sets for the walk and its adjoint, and one shared choice of inverse word. |
| support | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Inverse propagation of the scalar quadratic form estimate. |
| support | [C909](Yin_C_A0909_v1.md#decision-reviewed-regular-sequence) | Path proof for an infinite conjugacy class, adapted here to finite sets and two nonsymmetric walks. |
| support | [LS08, Theorem 1.1](../literature/pdf/LS08.pdf#page=1) | Comparison with Neumann's qualitative statement for a group covered by cosets. |
| support | [MP05, Theorem 2](../literature/pdf/MP05--arxiv-v2.pdf#page=3) | Attribution of the decay rate in the irreducible infinite case. The bound here is proved directly. |
| review | [R2976](../audits/reviews/Yin_R_A2976_v1.md#finding) | Independent check of both comparisons, all word and orbit estimates, the application to a support map and the scope of both external comparisons. |
