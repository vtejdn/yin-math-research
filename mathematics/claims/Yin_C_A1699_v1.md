---
author: Yin
---

# Free columns and the spectrum of a principal block of a kernel projection

Adjoin \(p\) free columns to a square contraction of size larger than \(p\).
The resulting system has a bounded right inverse exactly when the original nullity is less than \(p\).
With a common bound for these right inverses, the principal block on the new coordinates captures the entire small singular spectrum up to a common rescaling.
The same criterion for families requires a strict margin at a single positive spectral cutoff.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The choice of columns uses [C1693](Yin_C_A1693_v1.md#statement).
Compare [C1697](Yin_C_A1697_v1.md#statement) for a prescribed coordinate after Schur elimination.

## Statement

Write \(\mathrm t\) for the trace summed on matrix diagonals in a finite von Neumann algebra with a faithful normal tracial state.
For a square operator \(X\) put \(N_X(s)=\mathrm t\mathbf1_{[0,s]}(|X|)\) for \(s\ge0\), including the kernel.

Take \(1\le p\le m\), a square matrix \(A\) of size \(m\), and any \(m\)-by-\(p\) matrix \(E\).
Assume
\[
           K=[A\ \ E],\qquad 0<aI\le KK^*\le bI.
\]
Let \(D\) be the principal \(p\)-square block of \(\pi_{\ker K}\) on the last \(p\) coordinates.
The projection has summed trace \(p\).
For \(R=(KK^*)^{-1/2}A\), the law of \(RR^*\) in summed trace equals the law of \(D\) plus \((m-p)\delta_1\).
In particular \(0\le D\le I\), \(\nu(D)=\nu(A)\) for the summed nullity \(\nu\), and
\[
      N_A(\sqrt a\,s)\ \le\ N_{D^{1/2}}(s)\
                    \le\ N_A(\sqrt b\,s) \qquad(0\le s<1).         \tag{1}
\]
Neither \(D\) nor the kernel changes on multiplying \(K\) on the left by a boundedly invertible matrix.

Now let \(A\) be a contraction in \(M_m(LG)\) for any discrete group \(G\).
Take \(E\) to be the last \(p\) columns of the unitary in C1693 over two new free generators, in \(G*\mathbb F_2\).
Then \(KK^*\le2I\).
For \(0<s\le1\) and \(\eta>0\),
\[
 N_A(s)\le p-\eta
      \ \Longrightarrow\
       KK^*\ge s^2(\sqrt{1+\eta/m}-1)^2 I .                         \tag{2}
\]
For \(p<m\) and \(0<a\le1\),
\[
 KK^*\ge aI
       \ \Longrightarrow\
      N_A(s)\le p(1-a+s^2)\qquad(0\le s<\sqrt a).                  \tag{3}
\]
Hence when \(p<m\) surjectivity is equivalent to \(\nu(A)<p\), and for a family at fixed \(m,p\) a common positive lower bound on \(KK^*\) is equivalent to the hypothesis in (2) with common \(s,\eta>0\).
For \(p=m\) one always has \(KK^*\ge I\).

If \(m\) is a power of two then \(m E\) has integral group ring entries and coefficient sum at most \(p m^2\).
All gaps and distributions persist on embedding the group into an overgroup.

## Argument

### Reading the normalized square block

Write \(S=(KK^*)^{-1/2}E\).
Then \(RR^*+SS^*=I\), and \(\pi_{\ker K}=I-[R\ \ S]^*[R\ \ S]\) has trace \(m+p-m=p\).
Thus \(D=I-S^*S\).
By polar decomposition the positive laws of \(S^*S\) and \(SS^*\) agree away from zero, and the latter matrix has \(m-p\) extra units of mass at zero.
Subtracting from the identity gives the claimed full law.
The same polar decomposition argument for square \(R\) gives \(N_{D^{1/2}}(s)=N_R(s)\) for \(0\le s<1\).
Since
\[
             b^{-1} A^*A\le R^*R\le a^{-1}A^*A ,
\]
this gives (1).
Indeed the lower spectral projection of the larger operator at a cutoff has zero intersection with the strictly higher space of the smaller operator at that cutoff, giving the dimension comparison.
Left multiplication as stated preserves the kernel.

### The strict margin

Put \(P=EE^*\) and \(Q=\mathbf1_{(s^2,\infty)}(AA^*)\).
These are free projections for the normalized matrix trace by [C1693 (1)](Yin_C_A1693_v1.md#statement) after conjugation by its unitary.
Their traces sum to \(1+(p-N_A(s))/m\).
Under the hypothesis of (2) we have
\[
            2I\ge KK^*=AA^*+P\ge s^2(Q+P)
                   \ge s^2(\sqrt{1+\eta/m}-1)^2 I
\]
by [C1342 (6)](Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections).

For (3) set \(F=I-P,\ c=1-p/m>0,\ q=1-N_A(s)/m\).
As \(AA^*\le Q+s^2 I\), the compression \(B=FQF\) satisfies \(B\ge(a-s^2)F\).
In particular \(q\ge c\) by polar decomposition of \(QF\).
In normalized trace on the corner use [C1694 (1), (3)](Yin_C_A1694_v1.md#statement) with no eliminated block.
For \(0<v<1\) these give
\[
                S_B(-v)=S_Q(-cv)=\frac{1-cv}{q-cv}
                            \le\frac{1}{a-s^2}.
\]
Indeed \(d_Q(x)=q/(1+x)\), and a lower bound \(b_0>0\) on \(B\) implies \(d_B(x)\ge b_0/(b_0+x)\), hence \(x_B(v)\ge b_0(1-v)/v\).
Letting \(v\uparrow1\) gives \(q-c\ge(1-c)(a-s^2)\), exactly (3).

Surjectivity of a bounded Hilbert space operator is equivalent to strict positivity of its output Gram matrix.
For a single \(A\), \(N_A(s)\downarrow\nu(A)\) as \(s\downarrow0\).
Equations (2) and (3), taking \(s=\sqrt{a/2}\) in (3) after reducing \(a\) to at most one, prove the remaining gap assertions for \(p<m\).
For \(p=m\) one has \(P=I\).
The word count follows from the \(m\) signed words in each of the \(mp\) entries of \(mE\) in dyadic size by C1693.
In an overgroup the left regular representation on the subgroup repeats on right cosets with the original trace at the identity, proving the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-free-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:29 |
| status | open |
| reason | The distribution comparison and the uniform converse at the strict trace boundary await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral comparison for the last block of a kernel projection and a quantitative necessary and sufficient gap test after adjoining free columns. |
| argument | [Argument](#argument) | Normalize the rows, exchange the two Gram matrices of the new columns and use both the free projection lower bound and the exact compression formula. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Lower bound (6) for the sum of free projections. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Fixed free columns, dyadic coefficients and word count. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Real transform of a free compression, including the critical endpoint approached from inside. |

### Decision reviewed-free-columns

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:32 |
| status | proved |
| reason | I accept the proof after checking the exact normalized law, the rank comparison at atoms and the strict margin from the endpoint of the compressed transform. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Spectral comparison for the last block of a kernel projection and a quantitative necessary and sufficient gap test after adjoining free columns. |
| argument | [Argument](#argument) | Normalize the rows, exchange the two Gram matrices of the new columns and use both the free projection lower bound and the exact compression formula. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Lower bound (6) for the sum of free projections. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Fixed free columns, dyadic coefficients and word count. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Real transform of a free compression, including the critical endpoint approached from inside. |
| review | [R1659](../audits/reviews/Yin_R_A1659_v1.md#finding) | All distribution, gap, boundary, coefficient and embedding assertions, including the converse for families. |
