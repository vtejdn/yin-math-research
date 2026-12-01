---
author: Yin
---

# Finite unitary realizations of pencil ranks for free variables with rational atomic laws

## Statement

Let \(X_1,\ldots,X_m\) be a \(*\)-free family of bounded normal operators in a tracial von Neumann algebra with faithful normal probability trace \(\tau\).
Suppose their marginal spectral measures are purely atomic and every atom has mass in \(n^{-1}\mathbb Z\) for a common positive integer \(n\).
For each \(i\), let \(D_i\in M_n(\mathbb C)\) be diagonal, listing each atom with multiplicity \(n\) times its mass.
Let \(L(x)=A_0+\sum_{i=1}^m A_i x_i\) have complex \(a\times b\) coefficients, with \(\operatorname{rank}A_i\le r\) for \(i\ge1\) and \(r\) a positive integer.
Write \(\operatorname{rk}_{\tau}\) for the trace of the range projection, using the unnormalized trace on the \(a\times a\) matrix factor.

For every integer \(k\ge r\), put \(N=nk\) and \(Y_i(V_i)=V_i(D_i\otimes I_k)V_i^*\) for \(V_i\in U(N)\).
Then
\[
 \operatorname{rk}_{\tau} L(X)
 =\frac{1}{N}\max_{V_1,\ldots,V_m\in U(N)}
   \operatorname{rank}_{\mathbb C}
   \left(A_0\otimes I_N+\sum_{i=1}^m A_i\otimes Y_i(V_i)\right).
\]
Each \(Y_i(V_i)\) has exactly the marginal spectral measure of \(X_i\) under normalized matrix trace.
The maximum is for the specified pencil.

## Argument

Let \(\mathbb F\) be the complex free field on the entries of \(m\) generic \(n\times n\) matrices \(U_i\).
These matrices are invertible over \(\mathbb F\), as can also be seen by specializing to identity matrices.
For \(Z_i=U_iD_iU_i^{-1}\), [ACSY24, Theorem 4.1](https://arxiv.org/pdf/2107.11507v2#page=32) gives
\[
 n\,\operatorname{rk}_{\tau}L(X)=\operatorname{rank}_{\mathbb F}L(Z),
 \qquad L(Z)=A_0\otimes I_n+\sum_i A_i\otimes Z_i.
\]
Pure atomicity fills every diagonal position with a complex scalar.
The square polynomial matrix statement in that theorem applies to a rectangular pencil by padding with zero rows or columns, which preserves both range ranks.

Discard zero coefficients among \(A_1,\ldots,A_m\) and factor each remaining \(A_i=B_iC_i\) through \(\mathbb C^{s_i}\), where \(s_i=\operatorname{rank}A_i\).
If no coefficient remains, both ranks in the statement equal \(\operatorname{rank}A_0\) after the indicated normalization.
Put \(s=\sum_i s_i\).
Form the affine block matrix \(H\) with primary column variable \(v\) of length \(bn\), and auxiliary column variables \(z_i\) of lengths \(s_i n\).
Its output and constraint rows are
\[
 (A_0\otimes I_n)v+\sum_i (B_i\otimes U_iD_i)z_i,\qquad
 -(C_i\otimes I_n)v+(I_{s_i}\otimes U_i)z_i\quad(1\le i\le m).
\]
The lower right block is invertible, and eliminating it gives \(L(Z)\) as the Schur complement.
Consequently \(\operatorname{rank}_{\mathbb F}H=ns+\operatorname{rank}_{\mathbb F}L(Z)\).

The coefficient of the \((p,q)\) entry of \(U_i\) is supported on the \(s_i\) columns of \(z_i\) with internal index \(q\).
Indeed the corresponding coefficient in \(U_iD_i\) is \((D_i)_{qq}E_{pq}\), and the constraint uses \(E_{pq}\).
Thus every variable coefficient of \(H\) has rank at most \(r\).
All constant entries lie in the primary \(bn\) columns and all entries in those columns are constant.
To apply [Iwa26, Theorem 1.1](https://arxiv.org/pdf/2611.31963v1#page=2), homogenize by multiplying precisely those columns by a new free variable \(t\) on the right.
This is an invertible column operation after adjoining \(t\) to the free field, so the homogeneous pencil has noncommutative rank \(\operatorname{rank}_{\mathbb F}H\).
Adjoining an unused free variable preserves ranks because the original free field embeds in the larger free field.
In the commuting generic \(k\)-th blow-up the same operation multiplies on the right by a block diagonal matrix with first block \(I_{bn}\otimes T\) and remaining block the identity, where \(T\) is the generic invertible \(k\times k\) matrix for \(t\).
It preserves the generic rank there as well.
Iwamasa's arbitrary exceptional coefficient is precisely the coefficient of \(t\).
For each \(k\ge r\), the affine \(k\)-th blow-up of \(H\) therefore has generic rank \(k\operatorname{rank}_{\mathbb F}H\).

Replacing every entry of \(U_i\) by its own generic \(k\times k\) matrix assembles one ordinary generic \(N\times N\) matrix \(G_i\) for each \(i\).
Over the commuting rational function field, the lower diagonal blocks now have total rank \(Ns\).
Eliminating them leaves the Schur complement
\[
 A_0\otimes I_N+
 \sum_i A_i\otimes G_i(D_i\otimes I_k)G_i^{-1}.
\]
Its generic rank is \(k\operatorname{rank}_{\mathbb F}H-Ns=k\operatorname{rank}_{\mathbb F}L(Z)=N\operatorname{rk}_{\tau}L(X)\).

The entries of this Schur complement are regular functions on \(GL_N(\mathbb C)^m\).
All minors above the generic rank vanish identically, and a minor realizing the generic rank is nonzero on a nonempty Zariski open subset (use the empty minor for rank zero).
The product \(U(N)^m\) is Zariski dense there.
For example, a real basis of the skew-Hermitian matrices is a complex basis of all complex matrices.
Taking products of exponentials of these basis elements gives a holomorphic coordinate map locally at the identity, with real parameters mapping into \(U(N)\).
A regular function vanishing on the unitary product thus vanishes on a complex neighborhood by the identity theorem in each parameter, hence on the connected group \(GL_N(\mathbb C)^m\).
The open set meets the unitary product, where inversion agrees with the adjoint.
This gives the asserted maximum and the prescribed eigenvalue multiplicities.

## Source scope

The [ACSY24 source inspection](../audits/literature/ACSY24/Yin_U002.md#acsy24-u002) records the rank normalization, operator hypotheses and free-field realization of the published Theorem 4.1.
The [complex case of Iwamasa's Theorem 1.1](../audits/literature/Iwa26/Yin_U001.md#iwa26-u001) (arXiv:2611.31963v1, equation (1.2), p. 2) applies to the homogeneous block matrix above for every \(k\ge r\).
These two theorems are accepted here at their stated interfaces.
The coefficient-rank calculation, Schur complements and attainment on the unitary group are the local deduction.
The source proofs are used at the inspection depths recorded for the respective works.

## Assessment history

### Decision finite-unitary-realization

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:05 |
| status | proved |
| reason | The independent review checked the entire deduction and both theorem interfaces for each rectangular pencil and each admissible size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite unitary realization](#statement) | Prescribed rational atomic marginals and normalized rank for every integer \(k\ge r\). |
| argument | [Block pencil proof](#argument) | Free-field realization, coefficient ranks, both eliminations, and unitary attainment. |
| dependency | [ACSY24, Theorem 4.1](../audits/literature/ACSY24/Yin_U002.md#acsy24-u002) | Rank-preserving free-field model with marginal multiplicities and normalization by the common denominator. |
| dependency | [Iwa26, Theorem 1.1](../audits/literature/Iwa26/Yin_U001.md#iwa26-u001) | Exact generic rank of the homogeneous auxiliary pencil at each required blow-up size. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0387_v1.md#finite-unitary-rank) | The fixed statement, complete argument and applicability of the two primary-source inputs. |

## Current assessment

[Selected decision](#decision-finite-unitary-realization)
