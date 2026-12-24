---
author: Yin
---

# Two dense inverse domains are equivalent to square integrability of the full inverse

An inverse on a free product can have dense domain on just one of the two factors without being square integrable.
Density on both factors suffices.
We give an exact finite-dimensional formula for the constant columns having square summable solutions.
For a scalar sum with two nonconstant summands, even density on either one of the factors suffices.

I obtained the formula for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0003](../tasks/Yin_T_A0003_v3.md#contract).
It uses [C1703](Yin_C_A1703_v1.md#statement) twice on the same operator.

## Statement

Let \(\Gamma=G*H,\ T=A+B\) with \(A\in M_n(LG),\ B\in M_n(LH)\), and let \(T\) be injective.
Write \(r,s\) for the dimensions of the closures of the domains of \(T^{-1}\) on \(G,H\) respectively, with the respective group traces summed on matrix diagonals.
Use C1703 on the two sides.
Denote by \(V\) and \(U\) the \(n\)-by-\(r\) and \(n\)-by-\(s\) matrices of square integrable columns at the identity of the two isometries there.
They have orthonormal columns as Hilbert space vectors in \(\ell^2(\Gamma)^n\) and
\[
  TV=M=AX+Y,\qquad TU=N=BZ+W,\qquad
                   V(e)=X,\quad U(e)=Z,                            \tag{1}
\]
where \(X,Y,Z,W\) are constant matrices and \(e\) is the identity.
Use Fourier coefficients for evaluation at \(e\).
The nonconstant coefficients of \(V\) occur only at words ending in \(H\), those of \(U\) only at words ending in \(G\).

There are centered matrices \(a\in M_{r,s}(L^2(LG)),\ b\in M_{s,r}(L^2(LH))\) such that
\[
 \begin{split}
      V&=X+U b,& U&=Z+V a,\\
      Y&=B X+N b,& W&=A Z+M a.                                     \tag{2}
 \end{split}
\]
The following constant matrix has independent columns.
\[
                     P=\begin{pmatrix}X&Z\\Y&-W\end{pmatrix}.       \tag{3}
\]
The space of \(c\in\mathbb C^n\) for which \(T^{-1}\delta_e c\) exists as a Hilbert space vector is parametrized bijectively by
\[
 \begin{split}
      &u\in\mathbb C^r,\quad v\in\mathbb C^s,\qquad Xu=Zv,\\
      &c=Yu+Wv,\qquad
            T^{-1}\delta_e c=V u+U v-\delta_e X u .                 \tag{4}
 \end{split}
\]
Its dimension is \(r+s-\operatorname{rank}[X\ \ Z]\).
For a pair in (4) the squared norm of the solution is
\(\|u\|^2+\|v\|^2-\|Xu\|^2\).

In particular the entries of \(T^{-1}\) are square integrable if and only if \(r=s=n\).
In the scalar case with \(A,B\) both nonconstant, either \(r=s=0\) or \(r=s=1\).
Thus if the inverse fails to be square integrable in that case, no nonzero vector supported on either factor is in its domain.

## Argument

### Reading off a last syllable

Use the [decomposition in C1703](Yin_C_A1703_v1.md#argument) first with \(H\) as the subgroup.
Representatives for rightmost \(H\) coordinates are the identity and the words ending in \(G\).
For a fixed \(h\in H\setminus\{e\}\) form the column slices \(V(w h)\), indexed by those representatives \(w\).
Since \(TV=M\) is supported on \(G\), its slice at \(h\) vanishes.
The equation in the rows off the subgroup in C1703 (3) acts on each slice separately.
Thus every column of \(V(w h)\), viewed as a vector over \(w\), belongs to the multiplicity space with orthonormal basis the columns of \(U\).
Write it as the corresponding column of \(U(w)b(h)\).
The sum over \(h\ne e\) of the squared Hilbert–Schmidt norms of \(b(h)\) is finite by orthonormality and square summability of \(V\).
Set \(b(e)=0\).

The slice at \(e\) of \(V\) has only the coefficient \(X\) at the identity, by its support description.
This proves \(V=X+Ub\).
The product here is ordinary concatenation with a final nonidentity \(H\)-syllable.
For finite Fourier truncations of \(b\) this follows by translation.
The products converge in Hilbert norm by the disjoint slices and orthonormal columns and in trace norm by the \(L^2\) product inequality, so this is also the affiliated product.
Interchanging the factors gives \(U=Z+Va\) with \(a\) as stated.
Multiplying on the left by the bounded \(T\) and using (1) gives the second line of (2).

### Solutions with data at the identity

For a pair with \(Xu=Zv\), (1) directly gives
\[
       T(Vu+Uv-\delta_e Xu)=\delta_e(Yu+Wv).
\]
Here constant matrices in products of Fourier vectors are understood at the identity.
The two vectors \(Vu\) and \(Uv\) overlap in support only at the identity, where they agree.
This proves the squared norm formula and injectivity of the parametrization by injectivity of \(T\).
Indeed the norm is at least each of \(\|u\|,\|v\|\) because \(X,Z\) are contractions.
If \(P(u,-v)^{\mathsf T}=0\), in block column notation, this argument yields \(u=v=0\), proving (3).

Conversely, let \(T\xi=\delta_e c\).
In the decomposition for \(G\), the slice of \(\xi\) at the identity in \(G\) belongs to the multiplicity space spanned by the columns of \(V\), since the rows off \(G\) vanish.
This gives \(Vu\) on the identity and all words ending in \(H\).
The other decomposition gives \(Uv\) on the identity and all words ending in \(G\).
Thus the identity coordinates agree, and these two slices cover the whole group with just that overlap.
This proves (4) and the dimension formula by rank-nullity.

If \(r=s=n\), the dimension is at least \(n\), and every constant right side is therefore allowed.
The column test in [C1703](Yin_C_A1703_v1.md#solving-the-equation-off-the-subgroup) gives square integrability and the converse.
In the scalar case \(r=1,\ s=0\) would give \(V=X\) of modulus one by (2), and then \(B X=Y\), forcing \(B\) constant.
The reversed case is excluded in the same way.
For an example with only one full domain take \(T=1-g\) with \(g\in G\) of infinite order.
The range on \(G\) is dense by injectivity and finite trace.
The other domain is zero by C1703, so the inverse is not square integrable.

## Current assessment

[Selected decision](#decision-reviewed-two-domains)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:20 |
| status | open |
| reason | The two slice equations, the constant block rank, solution norms and square integrability assertions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Square integrability from the two domains, the exact subspace of allowed constant right sides, recursion by alternating factors and the scalar dichotomy. |
| argument | [Argument](#argument) | Use the opposite factor decomposition on each final syllable of the lifted columns and match the two identity slices of a solution. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Both multiplicity spaces, domains, column isometries, decomposition (3), the square integrability criterion and the bilateral shift example. |

### Decision reviewed-two-domains

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:23 |
| status | proved |
| reason | I accept the proof after verifying the slice recursions, the exact parametrization at the identity, the full rank of the constant matrix and the scalar alternatives. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Square integrability from the two domains, the exact subspace of allowed constant right sides, recursion by alternating factors and the scalar dichotomy. |
| argument | [Argument](#argument) | Use the opposite factor decomposition on each final syllable of the lifted columns and match the two identity slices of a solution. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | Both multiplicity spaces, domains, column isometries, decomposition (3), the square integrability criterion and the bilateral shift example. |
| review | [R1666](../audits/reviews/Yin_R_A1666_v1.md#finding) | Complete proof including the support and convergence of both products, the matching equation, square integrability and the one-sided example. |
