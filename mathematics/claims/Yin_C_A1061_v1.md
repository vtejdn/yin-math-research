---
author: Yin
---
# Stable finiteness and two limits for singular systems

A finite system \(Sz=0,\ y=Cz\) gives two closed output spaces.
One can solve the equation and close the outputs, or close the relation of all pairs \((Sz,Cz)\) and then set its first component to zero.
For [A0009](../tasks/Yin_T_A0009_v2.md#contract) the difference can be measured by changing the order of two limits in a single least squares problem.
Requiring the limits to agree at every matrix level of the generated von Neumann algebra detects stable finiteness.
Even a single prescribed sequence of scales suffices for this test.

## Statement

### Definition of the two limits

Let \(\mathcal A\) be a unital complex \(*\)-algebra with a unital representation by bounded operators preserving adjoints on a Hilbert space \(H\).
Assume \(\Omega\in H\) is a cyclic unit vector.
Suppress the representation map and denote the weak operator closure of the represented algebra by \(\mathcal M\).
In particular, one may take the cyclic realization of [C1060](Yin_C_A1060_v1.md#representation).
Take \(S\in M_{p,n}(\mathcal M)\), \(C\in M_{\ell,n}(\mathcal M)\) with finite sizes and a mark \(b\in\mathcal A^\ell\).

**Definition.**
Use norm closures in the following spaces and write \(\pi_L\) for the orthogonal projection onto a closed subspace \(L\).
Put
\[
  D:=\binom{S}{C},\qquad K:=\overline{D H^n},\qquad
  E:=\overline{C\ker S},\qquad
  F:=\{y\in H^\ell:(0,y)\in K\}.
\]
Thus \(E\subseteq F\).
For \(u,v>0\) and \(\eta\in H^\ell\) put
\[
  d_{u,v}(\eta):=\inf_{z\in H^n}
     \big\{\|\eta-Cz\|^2+u\|Sz\|^2+v\|z\|^2\big\}.                 \tag{1}
\]
We let the penalty \(u\) on the equation tend to infinity and the penalty \(v\) on the variable tend to zero.
For \(\eta=b\Omega\) this uses just one [affine observation](Yin_C_A1060_v1.md#definition-of-the-comparison) at each pair of scales,
\[
  d_{u,v}(b\Omega)=
    Q\left(\binom{\sqrt{u/v}\,S}{C/\sqrt v},\binom{0}{b}\right).    \tag{2}
\]
For systems over \(\mathcal M\) we use the extension given by the same representation and its vector state.
All the tests below use marks from the original algebra.

### The two spaces of outputs

For every \(\eta\in H^\ell\),
\[
 \begin{aligned}
   \lim_{v\downarrow0}\lim_{u\rightarrow\infty}d_{u,v}(\eta)
       &=\operatorname{dist}(\eta,E)^2,\\
   \lim_{u\rightarrow\infty}\lim_{v\downarrow0}d_{u,v}(\eta)
       &=\operatorname{dist}(\eta,F)^2 .
 \end{aligned}                                                    \tag{3}
\]
The first and second values are respectively the largest and smallest subsequential limits as \(u\rightarrow\infty\), \(v\downarrow0\) without restriction on their relative rates.
Every intermediate value occurs.
The difference is \(\|(\pi_F-\pi_E)\eta\|^2\).
Consequently the joint limit exists for every mark \(b\Omega\) precisely when \(E=F\).
The two families of iterated limits on these marks determine both projections.

For boundedly invertible changes \(U,T,L\) in the matrix algebras over \(\mathcal M\) of sizes \(p,n,\ell\), respectively, replace \(S,C\) by \(UST^{-1},LCT^{-1}\).
The two output spaces become \(LE,LF\).
The corresponding squared distances of \(L\eta\) are the squared distances of \(\eta\) to \(E,F\) in the metric \(L^*L\).

### The test at all matrix levels

**Definition.**
We use stable finiteness of \(\mathcal M\) in the sense that \(V^*V=I_m\) implies \(VV^*=I_m\) for every \(m\ge1\) and \(V\in M_m(\mathcal M)\).
This is [finiteness of the unit](../literature/pdf/AP18.pdf#page=89) at each matrix level.

The following conditions are equivalent.

1. \(\mathcal M\) is stably finite.
2. \(E=F\) for every system over \(\mathcal M\).
3. There exists a sequence \(u_j,v_j>0\), \(u_j\rightarrow\infty,\ v_j\rightarrow0\), such that \(d_{u_j,v_j}(b\Omega)\) converges for every finite system over \(\mathcal M\) and every \(b\in\mathcal A^\ell\).

Under condition 1 every sequence works.
If it fails, then for **each** prescribed sequence there are square systems \(S,C\) of a common size and a mark for which two subsequences attain distinct values in (3).
One can take \(E=0\) and \(F\ne0\).
The converse tests systems in the generated von Neumann algebra, with no assertion that the required coefficients belong to an arbitrary dense \(*\)-subalgebra.

In particular, the joint limit exists throughout any \(\mathcal M\) admitting a faithful tracial state, independently of the chosen vector state.
If the vector state \(\varphi\) itself is tracial on \(\mathcal A\), let
\(r(X):=(\operatorname{Tr}\otimes\varphi)(\pi_{\overline{\operatorname{ran}X}})\)
use its extension to \(\mathcal M\) and summed matrix trace.
For the standard columns \(e_i\) of size \(\ell\),
\[
   \sum_{i=1}^{\ell}\left(1-
        \lim_{\substack{u\rightarrow\infty\\v\downarrow0}}d_{u,v}(e_i\Omega)\right)
     =r(D)-r(S).                                                  \tag{4}
\]

## Argument

### Imposing the equation before or after closure

In the Hilbert space infimum of [C1060, (2)](Yin_C_A1060_v1.md#representation) for the system on the right of (2), substitute the variable \(\sqrt v\,z\).
The result is (1).
The substitution is valid on the full Hilbert space since \(\mathcal A\Omega\) is dense and all coefficients are bounded.
The same reasoning applies to \(\mathcal M\), for which \(\Omega\) remains cyclic.

Here is an elementary estimate for imposing a linear constraint.
On a Hilbert space let \(A,B\) be bounded operators into possibly different Hilbert spaces, and suppose \(\|Az\|^2+\|Bz\|^2\ge\delta\|z\|^2\) for some \(\delta>0\).
For a target \(\xi\) in the codomain of \(B\), put \(f_u(z):=\|\xi-Bz\|^2+u\|Az\|^2\) and \(m_u:=\inf_z f_u(z)\).
Then
\[
       \lim_{u\rightarrow\infty}m_u=\inf_{Az=0}\|\xi-Bz\|^2.       \tag{5}
\]
Indeed \(m_u\) increases to a limit bounded by the right side.
For integers \(j\ge1\) choose \(z_j\) with \(f_j(z_j)\le m_j+1/j\).
If \(k\ge j\), the midpoint identity gives
\[
 \frac{\delta}{4}\|z_j-z_k\|^2
 \le \frac{f_j(z_j)+f_j(z_k)}2-f_j((z_j+z_k)/2)
 \le \frac{m_k-m_j+1/j+1/k}{2}.
\]
Hence \(z_j\) converges in norm to some \(z\).
Since \(j\|Az_j\|^2\le\|\xi\|^2+1/j\), we have \(Az=0\).
Passing to the limit in \(\|\xi-Bz_j\|^2\le m_j+1/j\) proves (5).

For fixed \(v>0\), apply (5) with \(A:=S\), \(Bz:=(Cz,\sqrt v\,z)\), \(\xi:=(\eta,0)\), and \(\delta:=v\).
Removing the last penalty by \(v\downarrow0\) leaves the infimum of \(\|\eta-Cz\|^2\) on \(\ker S\).
Indeed the penalized infimum dominates the unpenalized one, while each fixed \(z\in\ker S\) gives the reverse limiting bound.
This proves the first equality of (3).

For the other order, first drop the last penalty by the same fixed-vector argument with \(u\) fixed.
Continuity allows us to take the resulting infimum of \(\|\eta-y\|^2+u\|s\|^2\) over all \((s,y)\in K\).
Apply (5) on \(K\) with the two coordinate maps, \(\xi:=\eta\) and \(\delta:=1\).
This gives the second equality.

The function in (1) is nondecreasing in both parameters.
For every fixed \(U,V>0\) and \(u\ge U,\ v\le V\) we therefore have
\[
 \lim_{w\downarrow0} d_{U,w}(\eta)
     \le d_{u,v}(\eta)
     \le \lim_{t\rightarrow\infty} d_{t,V}(\eta).
\]
Sending \(U\rightarrow\infty,\ V\downarrow0\) bounds all subsequential limits by (3).
In each order choose the outer parameter first and then the inner one so that the value is within \(1/j\) of the iterated limit, with \(u\ge j,\ v\le1/j\).
This attains the endpoints.
The function is continuous at positive scales since multiplying both parameters by factors in \([1-\epsilon,1+\epsilon]\), \(0<\epsilon<1\), bounds the new objective between these multiples of the old one.
Joining the two choices in each rectangle by a line segment gives every value strictly between the endpoints along a sequence.

Since \(E\subseteq F\), the difference of the distances squared is the squared norm of the component in \(F\ominus E\).
The marks \(b\Omega\) are dense and form a complex linear space.
By continuity and polarization the values of both squared distances there determine \(I-\pi_E\) and \(I-\pi_F\).
The joint limit criterion follows.
For the change of variables, substitute \(Tz\) in the transformed system.
It carries \(K\) to \((U\oplus L)K\) since all changes are homeomorphisms.
Taking the solutions before and after closure gives \(LE\) and \(LF\), and \(\|L(\eta-y)\|^2=\langle\eta-y,L^*L(\eta-y)\rangle\) gives the metric rule.

### What stable finiteness forces

All subspace comparisons here are implemented by partial isometries over \(\mathcal M\).
Write \(X\simeq Y\) when the initial and final spaces of such a partial isometry are \(X,Y\).
For rectangular matrices the polar decomposition in a larger square matrix algebra, using zero padding, identifies the orthogonal complement of the kernel with the closure of the range.
In particular the projections onto these spaces lie in the appropriate matrix algebras.

Let \(R:=\overline{SH^n}\).
The polar decompositions of \(D\), \(S\) and \(C\pi_{\ker S}\) give
\[
 K\simeq(\ker D)^\perp
       =(\ker S)^\perp\oplus(\ker S\ominus\ker D)
       \simeq R\oplus E .
\]
Indeed \(\ker D=\ker S\cap\ker C\).
The first coordinate map composed with \(\pi_K\) has range dense in \(R\), since \(D H^n\) is dense in \(K\).
Its kernel inside \(K\) is \(0\oplus F\).
Consequently
\[
   K\ominus(0\oplus F)\simeq R,\qquad
   K\simeq\big(K\ominus(0\oplus F)\big)\oplus(0\oplus E)\subseteq K.
\]
The second equivalence uses the inverse of the first on the \(R\) summand.
If the last inclusion were proper, the implementing partial isometry plus \(I-\pi_K\) would be a proper isometry in \(M_{p+\ell}(\mathcal M)\).
This proves \(1\Rightarrow2\), and (3) gives \(2\Rightarrow3\).

### Forcing oscillation on any prescribed sequence

Suppose \(V\in M_m(\mathcal M)\) satisfies \(V^*V=I_m\) and \(P:=I_m-VV^*\ne0\).
Write \(W_n:=V^{n-1}P\) and \(P_n:=W_nW_n^*\) for \(n\ge1\).
Then \(W_n^*W_k\) is \(P\) if \(n=k\) and zero otherwise, since \(PV=0\).
In particular the \(P_n\) are orthogonal.

Take positive \(c_n,s_n\) with \(\sum_n c_n^2<\infty\) and \(s_n\le c_n/n\).
Form
\[
     S:=\sum_{n\ge1}s_n P_n,\qquad C:=\sum_{n\ge1}c_n W_n^* .
\]
The first series converges in norm since \(s_n\rightarrow0\).
For the second, a finite tail multiplied by its adjoint is the corresponding sum of \(c_n^2\) times \(P\).
Thus \(S,C\in M_m(\mathcal M)\).
The kernel of \(S\) is killed by all \(W_n^*\), hence \(E=0\).
For \(\xi\in PH^m\) take \(z_n:=c_n^{-1}W_n\xi\).
Then \(Cz_n=\xi\) and \(\|Sz_n\|\le\|\xi\|/n\), proving \(F=PH^m\) since all outputs lie there.

For \(G:=uS^*S+vI_m\) substitute \(w:=G^{1/2}z\) into (1).
The objective becomes \(\|\eta-CG^{-1/2}w\|^2+\|w\|^2\), so the inverse formula for least squares gives
\[
 \begin{aligned}
    d_{u,v}(\eta)&=\langle\eta,(I_m+CG^{-1}C^*)^{-1}\eta\rangle\\
      &=\|(I_m-P)\eta\|^2+\frac{\|P\eta\|^2}{1+a(u,v)},\qquad
      a(u,v):=\sum_{n\ge1}\frac{c_n^2}{u s_n^2+v}.
 \end{aligned}                                                       \tag{6}
\]
Indeed \(G\ge vI_m\), \(G W_n=(u s_n^2+v)W_n\), and \(CG^{-1}C^*=a(u,v)P\).
The series is bounded by \(v^{-1}\sum_n c_n^2\).

Fix any positive sequences \(u_j\rightarrow\infty\) and \(v_j\rightarrow0\).
We select indices \(j_1<k_1<j_2<k_2<\cdots\) and coefficients recursively.
At step \(n\) choose
\[
    0<c_n^2\le 2^{-n}\min\big(\{1\}\cup\{v_{k_i}:i<n\}\big).
\]
Choose \(j_n\) after all previous indices so that \(v_{j_n}\le c_n^2/(2n)\), then choose \(0<s_n\le c_n/n\) with \(u_{j_n}s_n^2\le c_n^2/(2n)\).
Finally choose \(k_n>j_n\) with \(u_{k_n}\ge n\sum_{i\le n}c_i^2/s_i^2\).
These choices are possible by the two prescribed limits.
At \(j_n\) the \(n\)-th term gives \(a(u_{j_n},v_{j_n})\ge n\).
At \(k_n\) the first \(n\) terms sum to at most \(1/n\), and every later term is at most \(2^{-i}\) at index \(i>n\).
Thus \(a(u_{k_n},v_{k_n})\le1/n+2^{-n}\).
Choose a mark \(\eta=b\Omega\) with \(P\eta\ne0\), possible by density.
By (6) the two subsequences converge to the distinct values in (3), so condition 3 fails.

### The tracial overlap

If \(\mathcal M\) admits a faithful tracial state, its summed matrix traces are faithful since on \(X^*X\) they sum the squared lengths of all entries.
For an isometry \(V\) the projection \(I-VV^*\) has trace zero, so \(VV^*=I\).
If the original vector state is tracial on \(\mathcal A\), it is tracial on \(\mathcal M\) by separate weak operator continuity of the two product pairings against \(\Omega\).
It is then faithful there.
Indeed, for \(X\Omega=0\) and \(Y\in\mathcal M\),
\[
  \|XY\Omega\|^2=\varphi(XYY^*X^*)\le\|Y\|^2\varphi(XX^*)=0,
\]
and \(\Omega\) is cyclic.
Summed traces agree on the initial and final projections of each rectangular partial isometry by cycling the entries.
Hence \(K\simeq R\oplus E\) yields \(r(D)=r(S)+(\operatorname{Tr}_\ell\otimes\varphi)(\pi_E)\).
The last summand is \(\sum_i\|\pi_E e_i\Omega\|^2\), giving (4).

## Sources and scope

On 21 December 2026 UTC a delegated researcher for Yin investigated the [two scales of C837](Yin_C_A0837_v1.md#dimension-and-a-quantitative-two-scale-limit) for general cyclic representations.
With scales \(a,b_0\) there, (1) uses \(u=b_0^{-2}\) and \(v=(a/b_0)^2\).
Completing the square in (1) gives the quadratic form of \(I-C(uS^*S+C^*C+vI)^{-1}C^*\), the complement of the regularized output contraction in that calculation.
This project deduction identifies the two different limiting spaces and gives the converse by prescribing both subsequences.
The [tracial rank convention](Yin_C_A0844_v1.md#ranks-and-rational-charts) enters (4).

In the [AP18 author draft](../audits/literature/AP18/readme.md#yin-edition) I checked [§2.2, pp. 31–34, Propositions 2.2.1 and 2.2.4](../literature/pdf/AP18.pdf#page=37) for bounded functional calculus and polar decomposition inside a von Neumann algebra.
I accept these results for positive invertible matrices and the support projections and partial isometries above.
I read the commutant arguments there without independently auditing the foundations of the spectral theorem.
[Definitions 6.1.1–6.1.2 and the proof of Proposition 6.1.4, pp. 83–84](../literature/pdf/AP18.pdf#page=89) give the finiteness convention and the orthogonal translates of the defect projection.
We use just the initial construction with powers of an isometry, verified above for any \(\mathcal M\), without the factor conclusion of that proposition.

A search on the same date for finite von Neumann algebras, projection lattices and closability of quotients of affiliated operators led to a related formulation.
For square \(S,C\) with \(\ker S\subseteq\ker C\), the map \(Sz\mapsto Cz\) is the quotient on \(\operatorname{ran}S\) of [Ghosh and Nayak, arXiv:2311.16170v2, §4, pp. 15–16](https://arxiv.org/pdf/2311.16170v2#page=15).
Here \(E=0\) and \(K\) is the closure of its graph.
Thus \(F=0\) is exactly closability, since a linear subspace is the graph of an operator on its first projection precisely when it contains no nonzero vertical vector.
The example constructed above already has \(\ker S\subseteq\ker C\).
I checked the quotient convention and the statement of [Theorem 5.4(i), p. 26](https://arxiv.org/pdf/2311.16170v2#page=26), which starts with a closed operator.
This comparison uses no result from its proof and leaves priority open.

## Current assessment

[Selected decision](#decision-reviewed-singular-limits)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:13 |
| status | open |
| reason | The two limit orders and the construction of oscillation for a prescribed sequence await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Output spaces, marked limits, stable finiteness at all matrix levels, prescribed sequences and tracial rank. |
| argument | [Argument](#argument) | Coercive penalty estimate, polar comparisons and two subsequences from the defect of a proper isometry. |
| dependency | [C1060](Yin_C_A1060_v1.md#representation) | The cyclic representation for abstract observations and the Hilbert space least squares identity used in (2) and (6). |
| dependency | [AP18](#sources-and-scope) | Bounded functional calculus and polar decomposition in matrix von Neumann algebras. |
| support | [C837](Yin_C_A0837_v1.md#dimension-and-a-quantitative-two-scale-limit) | The regularized tracial output operator compared with the quadratic form in (1). |

### Decision reviewed-singular-limits

| Field | Value |
| --- | --- |
| date | 2026-12-21T10:24 |
| status | proved |
| reason | The two limits give the distances to the image of the kernel and to the vertical part of the closed relation. A proper isometry produces an oscillating system for every prescribed sequence of scales. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Output spaces, marked limits, stable finiteness at all matrix levels, prescribed sequences and tracial rank. |
| argument | [Argument](#argument) | Coercive penalty estimate, polar comparisons and two subsequences from the defect of a proper isometry. |
| dependency | [C1060](Yin_C_A1060_v1.md#representation) | The cyclic representation for abstract observations and the Hilbert space least squares identity used in (2) and (6). |
| dependency | [AP18](#sources-and-scope) | Bounded functional calculus and polar decomposition in matrix von Neumann algebras. |
| support | [C837](Yin_C_A0837_v1.md#dimension-and-a-quantitative-two-scale-limit) | The regularized tracial output operator compared with the quadratic form in (1). |
| review | [R1019](../audits/reviews/Yin_R_A1019_v1.md#finding) | The two limits, intermediate values, changes of coordinates, stable finiteness for systems over the von Neumann algebra, tracial recovery and all cited inputs. |
