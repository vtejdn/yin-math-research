---
author: Yin
---

# The domain of an inverse on one free factor has integer dimension after closure

For a sum \(T\) of two matrix operators from free factors, ask which square summable right sides on the first factor admit a square summable solution.
If \(T\) is injective, this domain is the actual range of a rectangular matrix over the first factor with independent columns.
Its closure therefore has integer dimension, even without any rank condition on the groups.
We also obtain the solution operator on that domain.

I obtained the description for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0003](../tasks/Yin_T_A0003_v3.md#contract).
For comparison, [C158 v2](Yin_C_A0158_v2.md#one-cut-between-free-subalgebras) treats supports of expectations of kernel projections and [BBL21 (3.7)](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) gives conditional resolvents at interior parameters.
The argument below uses the Hilbert space equation at zero.

## Statement

Let \(\Gamma=G*H\) for discrete groups and work in the left regular representation, with \(\mathrm t\) denoting the group trace summed on matrix diagonals.
Use \(\mathcal K=\ell^2(G)\) and let \(J:\mathcal K^n\to\ell^2(\Gamma)^n\) be the inclusion.
Take
\[
           A\in M_n(LG),\qquad B\in M_n(LH),\qquad
                  T=A+B,\quad \ker T=0,\quad n\ge1 .
\]
Thus \(T^{-1}\) is the affiliated inverse with domain \(\operatorname{ran}T\).
Consider the unclosed space
\[
       \mathcal D_G=\{f\in\mathcal K^n:Jf\in\operatorname{ran}T\}.
\]
There are an integer \(0\le r\le n\), constant matrices \(X,Y\in M_{n,r}(\mathbb C)\) and an isometry \(V:\mathcal K^r\to\ell^2(\Gamma)^n\) intertwining right translations by \(G\), with
\[
 \begin{split}
        M&=AX+Y,\qquad \ker M=0,\qquad
                  \mathcal D_G=\operatorname{ran} M,\\
        TV&=JM,\qquad J^*V=X,\qquad
                   T^{-1}JM z=Vz\quad(z\in\mathcal K^r).            \tag{1}
 \end{split}
\]
In particular \(\mathrm t(\pi_{\overline{\mathcal D_G}})=r\).
The graph on this domain may have no nonzero vector, as happens for \(T=1-h\) with \(h\in H\) of infinite order.
If \(T\) is boundedly invertible, \(r=n\) and \(M\) is boundedly invertible.
If all entries of \(T^{-1}\) are in \(L^2(L\Gamma)\), then \(r=n\) and every entry of \(M^{-1}\) is in \(L^2(LG)\).

For every \(\epsilon>0\) there is a matrix \(V_0\in M_{n,r}(\mathbb C\Gamma)\) such that
\[
   \|V-V_0 J_r\|_{\mathcal K^r\to\ell^2(\Gamma)^n}<\epsilon ,         \tag{2}
\]
where \(J_r\) is the corresponding inclusion.
This only concerns the restriction to the subgroup.

## Argument

### Splitting off the last letter from the first factor

Let \(\mathcal W\) consist of the identity and all reduced words ending in a nonidentity syllable of \(H\).
Each element of \(\Gamma\) is uniquely \(wg\) with \(w\in\mathcal W,\ g\in G\).
Hence
\[
  \ell^2(\Gamma)^n =
       (\mathbb C^n\oplus\mathcal L)\otimes\mathcal K,\qquad
  \mathcal L=\ell^2(\mathcal W\setminus\{1\})^n ,
\]
where the first summand represents \(J\).
Right translations by \(G\) act on the last tensor component.
A nontrivial left multiplication from \(G\) preserves the two summands separately, acts regularly on the first and acts on the \(\mathcal L\) variable alone on the second.
Indeed modifying the initial syllable of a word ending in \(H\) leaves a nonempty word ending in \(H\).
A left translation from \(H\) acts on \(\mathcal W\) alone, including transitions to or from the identity.
These block descriptions extend to the von Neumann algebras by weak operator closure.
Consequently
\[
        T=
       \begin{pmatrix}
          A+b\otimes I& u\otimes I\\
          c\otimes I  & d\otimes I
       \end{pmatrix}                                               \tag{3}
\]
for a constant matrix \(b\) and bounded \(u:\mathcal L\to\mathbb C^n,\ c:\mathbb C^n\to\mathcal L,\ d:\mathcal L\to\mathcal L\).
In particular \(d\) need not be invertible.

### Solving the equation off the subgroup

Set \(W=\ker[c\ \ d]\subseteq\mathbb C^n\oplus\mathcal L\).
The inverse image of \(J\mathcal K^n\) under \(T\) is exactly \(W\otimes\mathcal K\), by expansion in the group basis of \(\mathcal K\).
For any finite orthonormal family \(w_i=(x_i,\xi_i)\in W,\ 1\le i\le r\), take
\[
    X_i=x_i,\qquad Y_i=b x_i+u\xi_i,\qquad
                         Vz=\sum_i w_i\otimes z_i ,
\]
using subscripts for columns.
Then \(TV=J(AX+Y)\) by (3), so \(M=AX+Y\) is injective.
Polar decomposition in the group von Neumann algebra of \(G\) gives \(r\le n\), and the closure of the range has trace \(r\).
Thus \(W\) has finite dimension at most \(n\).
Taking a basis gives (1), including the exact range before closure.
For (2) approximate each basis vector by finitely supported vectors on \(\mathcal W\) with the sum of squared errors less than \(\epsilon^2\).
Use these as columns of \(V_0\).
Their restrictions act by the same tensor formula, and Cauchy–Schwarz bounds the operator norm error.
All assertions with no columns have their empty-space meanings.

If \(T\) is boundedly invertible, (1) gives surjectivity of \(M\), hence \(r=n\) and a bounded inverse by the bounded inverse theorem.
For the \(L^2\) assertion each coordinate unit at the identity lies in the domain of \(T^{-1}\), since the squared norms of the corresponding column entries are finite.
Here the norm of the inverse on this vector is computed by the spectral measure of \((TT^*)^{-1}\), by polar decomposition.
Right translations show \(\mathcal D_G\) is dense, hence \(r=n\).
The same column test now gives \(M^{-1}\in M_n(L^2(LG))\) by (1).

Finally \(1-h\) is injective by the bilateral shift on each \(\langle h\rangle\)-orbit.
For \(n=1\) every orbit \(\langle h\rangle g,\ g\in G\), meets \(G\) only in \(g\).
The equation with data on \(G\) forces the solution on this orbit to be constant on each of the two infinite half-lines on the two sides of the possible jump.
Square summability makes both constants zero, so the data vanish.
This gives \(r=0\).

## Current assessment

[Selected decision](#decision-reviewed-factor-domain)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:14 |
| status | open |
| reason | The actual domain, integer dimension, approximation of the isometry and endpoint examples await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact domain of a square inverse on a free factor as the range of an injective rectangular matrix, integer dimension of the closure and isometric lifting of solutions. |
| argument | [Argument](#argument) | Decompose by the last syllable, solve the subgroup complement equation on a multiplicity space and apply polar decomposition to the remaining finite columns. |
| support | [C158 v2](Yin_C_A0158_v2.md#one-cut-between-free-subalgebras) | Comparison with kernel support calculations only. |
| support | [BBL21](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior subordination for comparison only. |

### Decision reviewed-factor-domain

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:16 |
| status | proved |
| reason | I accept the proof after verifying the exact preimage before closure, the dimension bound via the rectangular polar isometry, uniform approximation on subgroup vectors and the column test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact domain of a square inverse on a free factor as the range of an injective rectangular matrix, integer dimension of the closure and isometric lifting of solutions. |
| argument | [Argument](#argument) | Decompose by the last syllable, solve the subgroup complement equation on a multiplicity space and apply polar decomposition to the remaining finite columns. |
| support | [C158 v2](Yin_C_A0158_v2.md#one-cut-between-free-subalgebras) | Comparison with kernel support calculations only. |
| support | [BBL21](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior subordination for comparison only. |
| review | [R1663](../audits/reviews/Yin_R_A1663_v1.md#finding) | All statements including the boundary cases and comparison with kernel supports and interior conditional resolvents. |
