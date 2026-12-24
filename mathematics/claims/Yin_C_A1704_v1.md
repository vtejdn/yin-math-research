---
author: Yin
---

# Comparing small singular values with the matrix on one free factor

When the inverse has dense domain on a free factor, all positive moments of the negative logarithm are finite exactly when the corresponding moments are finite for one matrix over that factor.
This matrix has the original size.
It also gives the exact threshold for negative moments through order two.
No comparison of word lengths or rank assumption is needed.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Compare the [vertex tests of C1275](Yin_C_A1275_v1.md#comparison-on-graphs), which do not require the dense domain.
Here the matrix has the particular form \(AX+Y\), with complex coefficients which need not be integral.

## Statement

Take \(T=A+B,\ J,V,X,Y,M,r\) as in [C1703](Yin_C_A1703_v1.md#statement) for \(\Gamma=G*H\) and an injective \(n\)-square sum.
In particular \(M=AX+Y\) has size \(n\) by \(r\), and is over \(\mathbb CG\) if \(A\) is.
Use \(\mathrm t\) for the group trace summed on matrix diagonals at either group.
Put \(N_F(s)=\mathrm t\mathbf1_{[0,s]}(|F|)\) on the input side, \(S=MM^*\), and let
\[
           S_u=\big[J^*(TT^*+uI)^{-1}J\big]^{-1},\qquad u>0 .
\]
Then
\[
            S_u\ge S+uI,\qquad S_u\downarrow S
                    \ \text{strongly as }u\downarrow0.              \tag{1}
\]
There is a finite \(C\ge1\) such that, for every \(s>0\),
\[
 \begin{split}
        C^{-1}N_M(s/2)&\le N_T(s)
              \le 2\,\mathrm t\big[s^2(S+s^2 I)^{-1}\big],\\
        \mathrm t(TT^*+uI)^{-1}&\le \mathrm t(S+uI)^{-1}
                      \qquad(u>0).
 \end{split}                                                       \tag{2}
\]
Here and below the trace of an inverse means that the inverse is taken first.
The lower bound uses the \(r\) input coordinates of \(M\), even if \(r<n\).
The inverse-square moments \(\mathrm t(TT^*)^{-1}\) and \(\mathrm t S^{-1}\) are equal, with mass at zero counted as infinite for the second.

Suppose now that \(r=n\), equivalently that the domain on \(G\) is dense.
For \(0<s\le1\) and \(0<d\le 2\) one has
\[
 \begin{split}
       N_T(s)&\le 2N_M(\sqrt s)+2ns,\\
       \mathrm t|T|^{-d}&\le\mathrm t|M|^{-d}
                              \le 2^d C\,\mathrm t|T|^{-d},\\
            \mathrm t\log |T|&\ge\mathrm t\log |M|.
 \end{split}                                                       \tag{3}
\]
Each positive moment of \(\log^-|T|\) is finite if and only if the corresponding moment of \(\log^-|M|\) is finite.
In particular their logarithmic determinants are simultaneously finite or simultaneously \(-\infty\).

## Argument

### Compression of the inverse

Let \(P=VV^*\), the orthogonal projection onto the inverse image of the subgroup space under \(T\), by the construction of C1703.
By (1) there, \(TP T^*=JSJ^*\).
For \(f\in\ell^2(G)^n\) block minimization on \(J\ell^2(G)^n\) and its orthogonal complement gives
\[
  \langle S_u f,f\rangle
     =\inf_{\eta\perp J\ell^2(G)^n}
          \big(\|T^*(Jf+\eta)\|^2+u\|Jf+\eta\|^2\big).
\]
Indeed the minimizing vector \(Jf+\eta\) is
\((TT^*+uI)^{-1}JS_u f\), since it has the required projection and its image under the positive operator is in the subgroup space.
At \(u=0\) the infimum is the squared distance of \(T^*Jf\) to the closure of \(T^*[(J\ell^2(G)^n)^\perp]\).
The orthogonal complement of this closure is precisely the range of \(P\).
The squared distance is therefore \(\|P T^*Jf\|^2=\langle Sf,f\rangle\).

The infimum decreases to this last value by testing any fixed competitor and letting \(u\) decrease to zero.
Also \(\|Jf+\eta\|\ge\|f\|\).
These facts give (1), with strong convergence since a bounded positive difference has square bounded by its norm times itself.

Restriction by \(J^*\) and \(J\) preserves the trace of group operators as it preserves the identity vectors.
Inversion reverses the positive order in (1), giving the trace inequality of (2).
For the equality of inverse-square moments use C1703 directly.
If \(r<n\), at least one coordinate unit at the identity fails to be in the domain on \(G\), since otherwise their right \(G\)-translates span a dense subspace there.
Thus the first moment in question is infinite, while \(S\) has a kernel of dimension \(n-r\).
For \(r=n\), a unit \(f\) at the identity belongs to the domain exactly when \(M^{-1}f\) exists as a square summable vector.
There \(\|T^{-1}Jf\|=\|M^{-1}f\|\) by (1) of C1703.
Sum the squares over the \(n\) coordinate units, assigning \(+\infty\) for any missing vector.

Scalar spectral comparison with \(2s^2/(x^2+s^2)\) for \(0\le x\le s\), polar decomposition and the trace inequality give the upper count in (2).
At \(r=n\), splitting at \(x=\sqrt s\) in the law of \(|M|\) proves the first inequality of (3).

### Finite approximations of the lifted columns

It remains to prevent a small singular space of \(M\) from being lost in the larger group.
For \(r=0\) the lower count is trivial, so take \(r>0\).
Choose \(V_0\) as in C1703 (2) with error at most \(1/4\).
Let \(p=\mathbf1_{[0,s/2]}(|M|)\) and \(Q=\mathbf1_{[0,s]}(|T|)\).
For \(\xi\in\operatorname{ran}p\) one has
\[
             s\|(I-Q)V\xi\|\le\|TV\xi\|
                     =\|M\xi\|\le(s/2)\|\xi\|.
\]
As \(V\) is isometric, \(\|QV\xi\|\ge(\sqrt3/2)\|\xi\|\).
Hence \(\|QV_0J_r\xi\|\ge\|\xi\|/2\).
Use the vectors \(p\delta_{e,i}\) from the \(r\) coordinate units at the identity, square and sum.
The action of the included group operator \(p\) on the same vectors before projection is \(J_r p\delta_{e,i}\).
Consequently
\[
           \tfrac14\mathrm t p\le\mathrm t(pV_0^* Q V_0 p)
                                 \le\|V_0\|^2\mathrm t Q
\]
by traciality in the larger group.
This proves (2) with \(C=\max(1,4\|V_0\|^2)\).
No uniform bound on the convolution norm of increasingly accurate approximants is required.

### Integrating

Use \(r=n\).
For \(0<d<2\), integrate the trace inequality of (2) against \(u^{-d/2}\,du\) on the positive half-line.
At each positive singular value \(x\) the resulting integral is a common finite positive constant times \(x^{-d}\) by substituting \(u=x^2 v\).
The case \(d=2\) was proved directly.
Conversely integrate \(N_M(s/2)\le C N_T(s)\) against \(d\,s^{-1-d}\,ds\) on that half-line.
This proves the two moment bounds by nonnegative integration.

For \(0<\epsilon<R\), integration against \(du\) on \((\epsilon,R)\) gives the comparison of the traces of \(\log(TT^*+RI)-\log(TT^*+\epsilon I)\) and the corresponding difference for \(S\).
The upper endpoint traces differ by a quantity tending to zero since both equal \(n\log R+O(1/R)\).
Sending \(R\) to infinity, then \(\epsilon\) to zero by monotone convergence after subtracting a common upper bound, gives the last line of (3).

Finally for \(a>0\) the trace of \((\log^- |T|)^a\) is the integral of \(N_T(e^{-t})\) against \(a t^{a-1}\,dt\) on \((0,\infty)\), and similarly for \(M\).
The first line of (3) compares this integral to \(2^{a+1}\) times the one for \(M\) plus a finite exponential integral.
For the converse use \(N_M(e^{-t})\le C N_T(e^{-t+\log2})\) for \(t\ge2\log2\), where \(t\) and \(t-\log2\) are within a factor two.
The remaining integral is finite by total mass.

## Current assessment

[Selected decision](#decision-reviewed-factor-spectrum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:15 |
| status | open |
| reason | The sharp inverse-square equality, the lower count by restricted approximations and the scope of the moment transfers await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided singular estimates and the exact inverse-square moment for a free sum, with equivalences for every positive logarithmic moment and negative powers through two under the dense domain hypothesis. |
| argument | [Argument](#argument) | Minimize the regularized output form over the complement, approximate the lifted columns in norm on the factor and integrate the counting and resolvent inequalities. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-initial) | Domain, lifting isometry, multiplicity space, column test and finite approximations on the subgroup. |
| support | [C1275](Yin_C_A1275_v1.md#comparison-on-graphs) | Comparison with general finite vertex tests only. |

### Decision reviewed-factor-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:18 |
| status | proved |
| reason | I accept the proof after verifying the zero-parameter variational limit, the lower spectral comparison via one finite approximation, the inverse-square identity and the integrated estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided singular estimates and the exact inverse-square moment for a free sum, with equivalences for every positive logarithmic moment and negative powers through two under the dense domain hypothesis. |
| argument | [Argument](#argument) | Minimize the regularized output form over the complement, approximate the lifted columns in norm on the factor and integrate the counting and resolvent inequalities. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Domain, lifting isometry, multiplicity space, column test and finite approximations on the subgroup. |
| support | [C1275](Yin_C_A1275_v1.md#comparison-on-graphs) | Comparison with general finite vertex tests only. |
| review | [R1664](../audits/reviews/Yin_R_A1664_v1.md#finding) | Complete statement and proof, including the restricted operator approximation and the exact domain and isometry from C1703. |
