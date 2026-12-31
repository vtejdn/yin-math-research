---
author: Yin
---

# A spectral gap controls logarithmic deviations of arbitrary affiliated operators

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md), small singular values require estimates over the entire range of scales.
The projection estimate of [C2777](Yin_C_A2777_v1.md#one-directed-change) has an error proportional to the trace of the identity.
Here we compare resolvents instead and remove that error.
The matrix normalization is the conditional one from [C1926](Yin_C_A1926_v1.md#conditional-normalization).
The rank comparison in [C797](Yin_C_A0797_v1.md#a-bound-from-a-spectral-gap) suggests testing all automorphisms fixing the invariant algebra pointwise.

## Statement

Let \(M\) be a von Neumann algebra with a faithful normal finite nonzero trace \(\mathrm t\).
Use the same notation for its sums on matrix diagonals, \(\|X\|_2^2=\mathrm t(X^*X)\) and closed operations in the affiliated algebra \(U_M\).
For a finite family \(F\) of trace-preserving automorphisms let \(N\) be the common fixed algebra and \(E\) the trace-preserving conditional expectation onto \(N\).
Suppose for some \(\lambda>0\)
\[
       \sum_{a\in F}\|aX-X\|_2^2\ge\lambda\|X-E X\|_2^2
                         \qquad(X\in M).                                \tag{1}
\]
The same hypothesis holds with the same constant on all matrix amplifications by summing on entries.
Extend automorphisms to affiliated operators by polar decomposition and spectral calculus.

For an affiliated unit \(X\) and positive affiliated units \(P,R\), put
\[
  H(X)=\mathrm t\log\cosh(\log|X|),\qquad h(P,R)=H(R^{1/2}P^{-1/2}).
\]
Here a unit means invertible in the affiliated algebra.
For any affiliated \(Z\) and any \(v>0\) put \(L_v(Z)=\mathrm t\log(I+v^2|Z|^2)\).
All three functions use nonnegative integrands, allowing infinity and requiring no a priori integrability.

### Positive inputs

Take the unique positive affiliated unit \(D\) in \(U_N\) for which
\[
    Q=D^{-1/2}P D^{-1/2},\qquad E f(Q)=I/2,\qquad f(x)=x/(1+x).
\]
Then for every trace-preserving automorphism \(c\) of \(M\) fixing \(N\) pointwise,
\[
 \boxed{\quad h(P,cP)\le 8h(P,D),\qquad
       h(P,D)\le \frac{2\pi}{\lambda}\sum_{a\in F}h(P,aP).\quad}           \tag{2}
\]
Thus all the displacements on the left are controlled by the original finite list.
A finite right side controls both tails of \(\log Q\), since \(h(P,D)=\mathrm t\log\cosh((\log Q)/2)\).

### Additive inputs

For every \(Z\in U_M\) and \(v>0\) there is a \(Z_v\in U_N\) such that
\[
 \boxed{\quad
       \max\{L_{2v}(Z-Z_v),L_v(cZ-Z)\}
          \le\frac{16\pi}{\lambda}\sum_{a\in F} L_v(aZ-Z)
          \quad}                                                       \tag{3}
\]
simultaneously for all the same \(c\).
The \(Z_v\) can depend on \(v\).
All constants work in every amplification.
In particular for \(0<p<2\),
\[
        \mathrm t|cZ-Z|^p\le\frac{16\pi}{\lambda}
                             \sum_{a\in F}\mathrm t|aZ-Z|^p.            \tag{4}
\]
For conjugation by a family of unitaries satisfying (1), this gives the logarithmic and power comparisons for commutators with **every unitary in the relative bicommutant**, with the original family on the right.

## Argument

### Comparing two resolvents

The cost \(H\) is invariant under left and right unitaries and under inversion, by the polar decomposition and evenness of \(\log\cosh\).
In particular \(h\) is symmetric.
It is invariant under simultaneous congruence by an affiliated unit \(V\), replacing \(P,R\) by \(V^*PV,V^*RV\).
Indeed \(P^{1/2}V=U_P(V^*PV)^{1/2}\) with \(U_P\) unitary, and likewise for \(R\).
The new relative factor is \(U_R^*R^{1/2}P^{-1/2}U_P\).

Put \(T=P+R\) and \(B=T^{-1/2}(P-R)T^{-1/2}\).
Here \(T\) is a unit since the kernel of a sum of positive forms lies in both kernels, as seen by compression by the kernel projection in the affiliated algebra.
The two inputs after congruence by \(T^{-1/2}\) are \((I\pm B)/2\), so \(B\) is a self-adjoint contraction and scalar calculus gives
\[
                  h(P,R)=-\tfrac12\mathrm t\log(I-B^2).                \tag{5}
\]
Adding the same positive operator to both inputs replaces \(B\) by \(C^*BC\) with \(C=T^{1/2}(T+2A)^{-1/2}\) a contraction for addition of \(A\).
This decreases (5) weakly.
Indeed a left contraction decreases each singular tail by comparing squared norms on the right spectral spaces, using intersection of subspaces.
Taking adjoints gives the same for a right contraction.
Integrate the increasing function \(-\log(1-t^2)\) of the singular value on \([0,1]\).

We claim
\[
       \int_{\mathbb R}
           \|f(e^{-s}P)-f(e^{-s}R)\|_2^2\,ds\ \le\ 4 h(P,R).            \tag{6}
\]
First take bounded inputs, without a lower bound.
For \(x>0\) set \(T_x=T+2xI\), \(B_x=T_x^{-1/2}(P-R)T_x^{-1/2}\),
\(A_x=(P+xI)^{-1}\), \(C_x=(R+xI)^{-1}\).
We have \(\|B_x\|<1\) since \(I\pm B_x\ge 2xT_x^{-1}\).
Then
\[
 \begin{split}
   -\frac{d}{dx}h(P+xI,R+xI)
      &=2\mathrm t\big(T_x^{-1}B_x^2(I-B_x^2)^{-1}\big)\\
      &=\mathrm t\big((A_x+C_x)/2-2T_x^{-1}\big)\\
      &=\tfrac12\mathrm t\big((A_x-C_x)(A_x+C_x)^{-1}(A_x-C_x)\big)\\
      &\ge\frac{x}{4}\|A_x-C_x\|_2^2 .
 \end{split}
\]
For the derivative use (5), the locally norm-convergent logarithm series with its derivative, cyclicity and \(B'_x=-T_x^{-1}B_x-B_xT_x^{-1}\).
For the second equality use \(A_x=2T_x^{-1/2}(I+B_x)^{-1}T_x^{-1/2}\) and \(I-B_x\) in place of \(I+B_x\) for \(C_x\).
For the third expand the product using \(A_x(A_x+C_x)^{-1}C_x=(A_x^{-1}+C_x^{-1})^{-1}=T_x^{-1}\), also with \(A_x,C_x\) exchanged.
Finally \(A_x+C_x\le 2I/x\).
Integrate over finite positive intervals, using nonnegativity and the common-addition comparison at the lower end.
Substituting \(x=e^s\), the difference in (6) is \(-x(A_x-C_x)\).
Exhausting the line proves (6).

In general take \(e_n=\mathbf1_{[1/n,n]}(T)\).
Replace \(P\) by \(P_n=e_n P e_n+I-e_n\) and similarly for \(R\).
These are bounded by \(\max(n,1)I\) and are injective by compression of the positive inputs.
Their difference variable in (5) is \(e_n B e_n\), since \(e_n\) commutes with \(T\).
The rank of \(P-P_n\) is at most \(2\mathrm t(I-e_n)\) by splitting off the rows and columns on \(I-e_n\).
The same bound holds for the resolvent difference between \(P\) and \(P_n\) at any fixed positive shift, by the resolvent identity.
Indeed composition cannot increase rank and a sum has rank at most the sum of ranks, by polar decomposition and the join of the ranges.
The corresponding \(f\)'s therefore converge in trace square norm by boundedness and \(\mathrm t(I-e_n)\to0\).
Use the same facts for \(R\), contraction in (5) and Fatou's lemma to get (6).

### Conditional normalization and integration on a half-line

Apply [C1926 (1)](Yin_C_A1926_v1.md#conditional-normalization) with state \(\mathrm t/\mathrm t(I)\) to obtain \(D\).
For \(s\ge0\) put \(u_s=f(e^{-s}Q)\), \(g_s=E u_s\), \(b_s=f(e^{-s})\).
Then
\[
           b_s I\le g_s\le I/2 .
\]
The upper bound follows from \(u_s\le u_0\).
For the lower bound \(u_s\) is the function
\(y\mapsto e^{-s}y/(1-(1-e^{-s})y)\) of \(u_0\).
This scalar function is convex on \([0,1]\).
Apply its affine lower tangent at \(1/2\) by spectral calculus and then take expectation.

Write \(w_s=\mathrm t(g_s-b_s I)\).
Since \(u'_s=-u_s+u_s^2\) in norm by the bounded scalar derivatives through order two, and \(b'_s=-b_s+b_s^2\), we have
\[
 \begin{split}
     w'_s&=-w_s+\mathrm t\big((g_s-b_s I)(g_s+b_s I)\big)
                   +\|u_s-g_s\|_2^2\\
           &\le-\tfrac12\tanh(s/2)w_s+\|u_s-g_s\|_2^2 .
 \end{split}
\]
Here \(E\) is the orthogonal projection in trace square norm and \(1/2-b_s=\tfrac12\tanh(s/2)\).
Use \(w_0=0\) and integrating factor \(\cosh(s/2)\).
The integral from \(t\) to infinity of \(\cosh(t/2)/\cosh(s/2)\) in \(s\) is at most \(\int_0^\infty du/\cosh(u/2)=\pi\), by the addition formula and the substitution \(y=e^{u/2}\).
Tonelli's theorem yields
\[
       \mathrm t\log(I+Q)-\mathrm t(I)\log 2
             =\int_0^\infty w_s\,ds
             \le\pi\int_0^\infty\|u_s-g_s\|_2^2\,ds .
\]
For the equality integrate the two nonnegative terms individually by spectral calculus, with the subtracted integral finite.

Repeat for \(Q^{-1}\), since \(f(Q^{-1})=I-f(Q)\).
The new input at \(s\) is \(I-u_{-s}\), extending the same formula for \(u\) to the whole line.
Adding the inequalities gives
\[
 \begin{split}
    2 h(P,D)
        &=\mathrm t\log(I+Q)+\mathrm t\log(I+Q^{-1})-2\mathrm t(I)\log2\\
        &\le\pi\int_{\mathbb R}\|u_s-Eu_s\|_2^2\,ds\\
        &\le\frac{4\pi}{\lambda}\sum_{a\in F}h(P,aP).
 \end{split}
\]
The first equality uses congruence and the scalar identity for the hyperbolic cosine.
The last line uses (1) at \(u_s\), (6) at \(Q,aQ\), and invariance under the common congruence since \(aD=D\).
This proves the second estimate of (2).

### Products and changes of coordinates

For any two affiliated units,
\[
                    H(XY)\le 4H(X)+4H(Y).                             \tag{7}
\]
Indeed, at threshold \(e^t\) the upper singular tail of \(XY\) is bounded by the sum of those of \(X,Y\) at \(e^{t/2}\).
Restrict to the low subspace of \(Y\), then impose that its image belongs to the low subspace of \(X\).
The second restriction costs at most the high trace of \(X\), by polar decomposition.
The product has norm at most \(e^t\) on this subspace.
Intersect with any bounded spectral band strictly above \(e^t\) and let the upper endpoint tend to infinity.
Apply the same argument to the inverse for the lower logarithmic tails.
Integrating the two inequalities against \(\tanh t\,dt\) on \(t>0\) bounds the left side by the sum of the traces of \(\log\cosh(2\log|X|)\) and its counterpart for \(Y\).
Use \(\cosh(2u)=2\cosh^2u-1\le\cosh^4u\) to obtain (7).
For \(c\) as in (2), \(cD=D\).
Apply (7) to \((cP)^{1/2}D^{-1/2}\) and \(D^{1/2}P^{-1/2}\), whose costs are both \(h(P,D)\).
This proves (2).

### Upper triangular matrices

Work in the two by two amplification.
For an affiliated \(W\) put
\[
             S(W)=\begin{pmatrix} I&2W\\0&I\end{pmatrix},
             \qquad H(S(W))=\mathrm t\log(I+|W|^2).                    \tag{8}
\]
To see this, use the polar isometry of \(W\) between its initial and final projections.
It identifies the part on the first coordinate in the final projection and the second in the initial projection with the matrix for \(|W|\) on two copies of the initial projection.
The other summands are identities.
At singular value \(z\ge0\) the two scalar singular values are \(\sqrt{1+z^2}\pm z\), with product one and equal hyperbolic cosine of their logarithms.

Take \(X=S(vZ)\) and \(P=X^*X\) for the application of (2) in this amplification.
For any automorphism acting entrywise,
\[
               h(P,aP)=H((aX)X^{-1})=L_v(aZ-Z)
\]
by polar decomposition and (8).
This proves the bound for \(cZ-Z\) since the fixed algebra for \(F\) is the matrix algebra over \(N\).
For the approximation, take the resulting \(D=(D_{ij})\) and set
\[
      Z_v=(2v)^{-1} D_{11}^{-1}D_{12},\qquad
      R_0=\begin{pmatrix} I&4v Z_v\\0&-I\end{pmatrix}.
\]
The compression \(D_{11}\) is injective by positivity and injectivity of \(D\).
All entries belong to \(U_N\).
Direct multiplication gives \(R_0^2=I\) and \(DR_0=R_0^*D\), so \(D^{1/2}R_0 D^{-1/2}\) is a unitary.
By (7) with this unitary between the factors \(X D^{-1/2}\) and \(D^{1/2}X^{-1}\),
\[
         H(XR_0 X^{-1})\le 8h(P,D).
\]
Right multiplication by \(\operatorname{diag}(I,-I)\) turns this conjugate into \(S(2v(Z-Z_v))\).
Now (8) and (2) prove the remaining estimate of (3).

Integrate the estimate for \(cZ-Z\) against \(v^{-p-1}\,dv\) on \((0,\infty)\).
At scalar singular value \(z\) the integral is \(z^p\int_0^\infty\log(1+y^2)y^{-p-1}\,dy\) by substitution for \(z>0\), with zero at \(z=0\).
The constant is finite and positive for \(0<p<2\), proving (4) by nonnegative integration.
In the conjugation case \(N\) is the relative commutant of the family, and conjugation by a unitary in \(N'\cap M\) fixes \(N\) pointwise.
Right multiplication by that unitary turns the displacement into the commutator without changing its singular law.

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-gap)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:19 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The positive and additive bounds (2) and (3), including approximation in the fixed algebra, the power consequence (4) and simultaneous control in amplifications. |
| argument | [Argument](#argument) | Comparison through the relative difference (5), integration of the conditional variance, product tails and the triangular conjugations in (8). |
| dependency | [C1926](Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Existence and uniqueness in (1), used for the normalized finite trace and its amplifications. |
| support | [C2777](Yin_C_A2777_v1.md#decision-reviewed-directed-cost) | Earlier projection estimate (6) with an additive trace error. |
| support | [C797](Yin_C_A0797_v1.md#decision-reviewed-rank-gap) | Comparison with the rank result under a gap for conjugations. |

### Decision reviewed-logarithmic-gap

| Field | Value |
| --- | --- |
| date | 2026-12-31T17:23 |
| status | proved |
| reason | The resolvent comparison and conditional variance estimate have no term proportional to the trace of the identity. R2765 verifies both parts at arbitrary matrix sizes, including the compression argument for affiliated units and the triangular calculation. I use the result under the stated gap, without inferring any bound on the generator costs themselves. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The positive and additive bounds (2) and (3), including approximation in the fixed algebra, the power consequence (4) and simultaneous control in amplifications. |
| argument | [Argument](#argument) | Comparison through the relative difference (5), integration of the conditional variance, product tails and the triangular conjugations in (8). |
| dependency | [C1926](Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Existence and uniqueness in (1), used for the normalized finite trace and its amplifications. |
| support | [C2777](Yin_C_A2777_v1.md#decision-reviewed-directed-cost) | Earlier projection estimate (6) with an additive trace error. |
| support | [C797](Yin_C_A0797_v1.md#decision-reviewed-rank-gap) | Comparison with the rank result under a gap for conjugations. |
| review | [R2765](../audits/reviews/Yin_R_A2765_v1.md#finding) | Independent review of (1) through (8), the amplifications and all conclusions, with C1926 (1) as an input. |
