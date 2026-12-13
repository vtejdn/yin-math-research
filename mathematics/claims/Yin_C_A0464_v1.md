---
author: Yin
---
# Modular comparison of projections and a determinant obstruction in the incidence group

This project deduction for Yin on 13 December 2026 UTC concerns the unextended groups in [A0007](../tasks/Yin_T_A0007_v1.md#contract) and the distinction between individual and uniform bounds in [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The delegate investigating the original group identified the strict incidence inequality and a factorization after adjoining the complementary projection.
The main agent used two projection corners directly to reduce the size of the integral witness.
The eigenvalue test also uses an observation of the delegate investigating determinant class.

## Statement

Let \(G\) be a discrete group, \(p\) a prime and \(D\) a positive integer coprime to \(p\).
Use left convolution and the group trace summed on the matrix diagonal, denoted by \(\operatorname{tr}\) in each size.
Let
\[
   P\in M_n(\mathbb Z[1/D]G),\qquad Q\in M_m(\mathbb Z[1/D]G)
\]
be selfadjoint projections.
Suppose there are rectangular matrices over \(\mathbb F_pG\) with
\[
          \overline Q=u\,\overline P\,v,\qquad
          u\in M_{m,n}(\mathbb F_pG),\quad v\in M_{n,m}(\mathbb F_pG).
                                                               \tag{1}
\]
Bars here denote reduction modulo \(p\).
For every \(q=p^k>1\) congruent to one modulo a common denominator of \(P,Q\), there is
\[
   A_q\in M_{n+m}(\mathbb ZG),\quad A_q^{-1}\in M_{n+m}(\mathbb QG),
   \qquad \mathcal P_G(A_q)
       =(\operatorname{tr}P-\operatorname{tr}Q)\log q.           \tag{2}
\]
Consequently \(D(G)\), the determinant bound of one, implies \(\operatorname{tr}Q\le\operatorname{tr}P\).
The same comparison holds if (1) is given over a finite extension of \(\mathbb F_p\), with the sizes and logarithm in (2) then multiplied by the extension degree.

For \(Q=I_m\) and \(\operatorname{tr}P<m\), there is also a selfadjoint matrix over \(\mathbb ZG\) of size \(m\) with eigenvalue \(1/q\) of von Neumann dimension at least \(m-\operatorname{tr}P\) under (1).
Again multiply the size and dimension bound by the extension degree if scalar restriction is necessary.

In the explicit characteristic-two construction of [Ope26a, Sections 2–6](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001), already the finitely presented incidence group \(N\) from Section 3.1 violates \(D(N)\).
With the parameters below and \(d=[K:\mathbb F_2]\), it has size \(d(t+m)\) integral matrices with rational group-ring inverses satisfying
\[
  \mathcal P_N(A_q)=-d(m-t/\ell^2)\log q<0
      \qquad(q=2^k>1,\ q\equiv1\bmod\ell^2).                    \tag{3}
\]
This rules out \(N\) and its overgroups in that construction as examples of nonsofic groups satisfying the bound of one.
The assertion applies to the actual incidence parameters from the punctured simplex construction, without assuming strict inequality for every abstract input of Ope26a, Theorem 3.1.

## Argument

### Keeping both corners in the lifting

Use the nilpotent inversion idea of [Ope26b, Lemma 3.1](../audits/literature/Ope26b/Yin_U001.md#corner-lifting-and-block-shear-determinant).
Reduction to \(R=(\mathbb Z/q\mathbb Z)G\) is defined because \(p\nmid D\).
Denote the images of the projections by \(P_q,Q_q\).
Take any lifts \(u_0,v_0\) of \(u,v\) to \(R\).
Put
\[
    U_0=Q_q u_0P_q,\qquad V_0=P_q v_0Q_q,\qquad E=Q_q-U_0V_0.
\]
Then \(E\in Q_q M_m(R)Q_q\) vanishes modulo \(p\), so \(E^k=0\).
The inverse of \(U_0V_0\) in this corner is \(Q_q+E+\cdots+E^{k-1}\), meaning just \(Q_q\) when \(k=1\).
Multiplying \(U_0\) on the left by this inverse gives \(U_q\) with \(U_q V_0=Q_q\).

Choose a common denominator \(c\) with \(cP,cQ\) integral and \(q\equiv1\bmod c\).
Choose integral lifts \(U',V'\) of \(U_q,V_0\), and choose an integer \(a\) with \(ac^2\equiv1\bmod q\).
The integral matrices
\[
     U=a(cQ)U'(cP),\qquad V=a(cP)V'(cQ)
\]
have the same reductions as \(U',V'\), and satisfy
\[
       QU=U=UP,\qquad PV=V=VQ,\qquad UV\equiv Q\bmod q .
\]
The last congruence uses reduction in the localized group ring.

### Integral elimination

Take the block matrix
\[
 A_q=\begin{pmatrix}
        I_n+(q-1)P& V\\
        U & (UV-Q-q(I_m-Q))/q
     \end{pmatrix}.
\]
Both \(I_n+(q-1)P\) and \(Q+q(I_m-Q)\) are integral by the congruence on \(q\).
The numerator in the lower right block is integral and vanishes modulo \(q\), so this block too is integral.
The inverse of the upper left block is \(I_n-P+q^{-1}P\).
Since \(UP=U\) and \(PV=V\), the Schur complement is precisely \(-q^{-1}Q-(I_m-Q)\), with inverse \(-qQ-(I_m-Q)\).
The two elimination shears and their inverses are over \(\mathbb QG\).
This proves the inverse assertion.
Each shear has determinant one, since conjugation by a diagonal sign matrix takes it to its inverse.
[Bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and spectral calculus on the two orthogonal projections give (2).
The ordinary and kernel-removed logarithms agree here.
Powers \(q>1\) in this congruence class exist with arbitrarily large \(k\) because \(p\) is a unit modulo \(c\).

For \(Q=I_m\) put \(S=UV\) and
\[
                   T_q=(I_m-S^*S)/q .
\]
Then \(S\equiv I_m\bmod q\), so \(T_q\) is integral and selfadjoint.
The eigenspace at \(1/q\) is \(\ker S\).
Since the image of \(V\) is contained in the range of \(P\), polar decomposition gives \(\operatorname{tr}\pi_{\ker S}\ge m-\operatorname{tr}P\).

If (1) holds over \(K\) of degree \(d\) over \(\mathbb F_p\), represent each field coefficient by its matrix of left multiplication in a fixed \(\mathbb F_p\)-basis.
The representation is multiplicative, and the reductions of \(P,Q\) become the reductions of \(P\otimes I_d,Q\otimes I_d\) in the corresponding block order.
The latter are still orthogonal projections before reduction.
Their traces multiply by \(d\), as required.
No adjoint compatibility for the images of arbitrary field coefficients is needed.

### The incidence group before the character construction

Use the finite data from [Ope26a, Theorem 5.1 and Section 6](../audits/literature/Ope26a/Yin_U001.md#girth-twelve-line-geometry-and-linnik-input).
This is the 23 September 2026 version.
The argument uses the existing checked finite-data existence theorem, without computing the large incidence system.
Write \(M\) for the number of affine points before puncturing, \(m\) for the number removed, \(t=M-m\), and \(\kappa=\ell^2\).
By [Proposition 2.3, pp. 5–6](../audits/literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums), \(m\ge 2M/(\ell+1)^2\).
In particular
\[
       \frac tm\le\frac{(\ell+1)^2}{2}-1
           =\ell^2-\frac{(\ell-1)^2}{2}<\ell^2.                   \tag{4}
\]
This strict inequality is the source of the trace discrepancy.

By [Lemma 3.2 and Section 4.1, pp. 7–11](../audits/literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing), the local groups \(K_v\) embed in \(N\), each of order \(\kappa\).
Use \(P=\operatorname{diag}(P_v)\) over \(\mathbb Z[1/\kappa]N\) with \(P_v=\kappa^{-1}\sum_{h\in K_v}h\).
These are orthogonal projections and \(\operatorname{tr}P=t/\kappa\).
Let \(x_v\in K^m\) be the column vectors in that construction.
Over \(K[N]\) set \(u_{-,v}=-\kappa x_v\bar P_v\), \(v_{v,-}=\bar P_v x_v^{\mathsf T}\), using the vertex as the column or row label.
Equation (4.4) of Ope26a gives \(uv=I_m\).
Also \(u\bar P=u\) and \(\bar P v=v\) by idempotence.
Thus (1) holds with \(Q=I_m\), and (4) makes the difference of traces in (2) strictly negative.
Scalar restriction now gives (3).

The inclusions of \(N\) into the product with the central cyclic group, the subsequent HNN extension and the final direct product are injective by the same construction.
The group trace on an overgroup restricts to the subgroup trace, and the algebraic inverse remains an inverse.
Thus the witness persists without using the later character identities or introducing a wreath product.
Each \(A_q\) is invertible, and the pivot has norm \(q\) on the nonzero range of \(P\).
The family therefore proves neither a zero determinant for one integral matrix nor divergence at bounded coefficient norm.

## Current assessment

[Selected decision](#decision-reviewed-modular-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T16:56 |
| status | open |
| reason | The two-corner comparison and the application before the HNN extensions have a complete candidate argument awaiting independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Modular comparison, the rational eigenvalue and the witness on the incidence group. |
| argument | [Argument](#argument) | Lifting, elimination, restriction of scalars and the strict incidence inequality. |
| dependency | [Ope26a](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001) | Proposition 2.3, Lemma 3.2, Section 4.1 and the existence and finite prescription in Sections 5–6. |
| dependency | [Bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Invertible matrices with the unnormalized matrix trace. |
| support | [Ope26b](../audits/literature/Ope26b/Yin_U001.md#corner-lifting-and-block-shear-determinant) | Source of the corner inversion and integral elimination method. |

### Decision reviewed-modular-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:43 |
| status | proved |
| reason | The two-corner calculation gives the determinant and eigenvalue assertions, and the rank estimate for the incidence maps is strict before any HNN extension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Modular comparison, the rational eigenvalue and the witness on the incidence group. |
| argument | [Argument](#argument) | Lifting, elimination, restriction of scalars and the strict incidence inequality. |
| dependency | [Ope26a](../audits/literature/Ope26a/Yin_U001.md#ope26a-u001) | Proposition 2.3, Lemma 3.2, Section 4.1 and the existence and finite prescription in Sections 5–6. |
| dependency | [Bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Invertible matrices with the unnormalized matrix trace. |
| support | [Ope26b](../audits/literature/Ope26b/Yin_U001.md#corner-lifting-and-block-shear-determinant) | Source of the corner inversion and integral elimination method. |
| review | [Independent finding R406](../audits/reviews/Yin_R_A0406_v1.md#finding) | Corner identities, elimination, restriction of scalars and the incidence hypotheses, with the least-prime theorem used at statement level. |
