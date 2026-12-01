---
author: Yin
---

# Full expected graph support from an isolated cyclic-double coefficient

## Statement

Use the torsion-free double and notation of [C121](../claims/Yin_C_A0121_v1.md#statement):
\[
 V=\ker(\operatorname{SL}_3(\mathbb Z)\longrightarrow
                   \operatorname{SL}_3(\mathbb F_3)),\qquad
 b=I+3E_{12},\quad a=I+9E_{13},\quad H=\langle b\rangle,
 \qquad G=V_1*_H V_2.
\]
Let \(S\subset V\setminus\{e\}\) be any finite generating set and choose an integer \(N\ge2\) such that
\[
 N\equiv2\pmod5,\qquad S\cap Ha^N=S\cap Ha^{N+1}=\varnothing.
                                                        \tag{1}
\]
Put
\[
 U_1=\sum_{s\in S_1}s,\qquad
 U_2=\sum_{s\in S_2}s+a_2^N,
 \qquad Y_1=(a_1+b,U_1),\quad Y_2=(U_2,a_2-b).
                                                        \tag{2}
\]
Let \(P\in M_3(\mathcal N(G))\) be the orthogonal projection onto
\[
 \mathcal G=\{(x,Y_1x):x\in\ker(Y_1+Y_2)\}
          =\ker\begin{pmatrix}Y_1&-I\\Y_2&I\end{pmatrix}.
                                                        \tag{3}
\]
The coordinates in (3) are the two original input coordinates followed by the single output coordinate.
For the canonical edge expectation,
\[
                   s(E_H(P))=I_3.                         \tag{4}
\]
In particular the ordinary defect space in the [Hardy criterion](../claims/Yin_C_A0120_v1.md#statement) is zero.
Both vertex graph rows have rank one, the graph has trace one, and their full expected support recovers \(\nu(Y_1+Y_2)=3-1-1=1\) in [C7 v13](../claims/Yin_C_A0007_v13.md#statement).
No bounded inverse for \(E_H(P)\), rationality of its entries, or corresponding support assertion for arbitrary \(U_2\) is claimed.

## Argument

### A fully specified finite generating input

The set and exponent in (1) can be selected without a further existence assumption.
Order the symmetric elementary generators \(I+\epsilon E_{ij}\), \(i\ne j\), \(\epsilon\in\{-1,1\}\), by the lexicographic order of \((i,j,\epsilon)\).
For each \(q\in\operatorname{SL}_3(\mathbb F_3)\), let \(r_q\) be the integer matrix represented by the shortest word, lexicographically first among words of that length, whose reduction is \(q\).
These representatives exist because elementary matrices generate the quotient.
Take the set of distinct nonidentity Schreier generators
\[
 S=\{r_q e\,r_{q\bar e}^{-1}:
       q\in\operatorname{SL}_3(\mathbb F_3),\quad
       e=I+\epsilon E_{ij},\ i\ne j,\ \epsilon=\pm1\}
       \setminus\{I\}.                                  \tag{5}
\]
The elementary generation and finite-index Schreier argument are the same inputs used in [C121](../claims/Yin_C_A0121_v1.md#the-regular-rank-computation).
Thus (5) is a definite finite generating set of \(V\).
Let
\[
 M=\max\bigl(1,\max_{s\in S}|s_{13}|\bigr),\qquad N=5M+2.
                                                        \tag{6}
\]
Here \(s_{13}\) is the integer matrix entry, not a representation block.
For every pair of integers \(j,k\),
\[
                 b^j a^k=I+3jE_{12}+9kE_{13}.             \tag{7}
\]
Consequently the right cosets \(Ha^k\) are pairwise distinct, and every element of \(Ha^N\) or \(Ha^{N+1}\) has its \((1,3)\) entry larger than \(M\).
This proves (1) for the completely specified choice (5)--(6).
The embeddings of the vertices and their intersection \(H\) in the amalgam do not identify any of these distinct cosets.
Both finite sums in (2) contain generating supports for their respective vertices.

### The finite quotient and bounded edge coefficients

Use exactly the representation \(\pi\) on \(E_1\oplus E_2\) of [C121](../claims/Yin_C_A0121_v1.md#the-finite-quotient-detecting-the-commutator), with \(\dim E_1=\dim E_2=d\).
Identify the two spaces by the paired bases from that construction.
In those bases
\[
 \pi(b)=\begin{pmatrix}B_0&0\\0&B_0\end{pmatrix},\qquad
 \pi(a)=\begin{pmatrix}r&c\\c&r\end{pmatrix},              \tag{8}
\]
where all three indicated matrices are diagonal and commute.
On each paired coordinate, for two fifth roots \(x,y\) with \(y=\omega x\),
\[
       r=(x+y)/2,\qquad c=(x-y)/2,
       \qquad \omega=e^{2\pi i/5}.
\]
In particular \(c\) is invertible.
Write \(r_N=(\pi(a^N))_{11}\) and \(c_N=(\pi(a^N))_{21}\).
The congruence in (1) gives, on the same coordinates,
\[
 r_N-r c^{-1}c_N=-xy,\qquad c^{-1}c_N=x+y.                \tag{9}
\]
Both matrices in (9) are invertible: fifth roots cannot have ratio \(-1\).

For each unit phase \(t\), keep \(\pi\) on the first vertex and conjugate it by \(\operatorname{diag}(tI_d,I_d)\) on the second.
The two representations agree on \(H\), hence define a unitary representation \(\pi_t\) of the actual double.
The regular twist is the normal homomorphism
\[
       \Phi_t:\mathcal N(G)\longrightarrow M_{2d}(\mathcal N(G)),
       \qquad \Phi_t(g)=\lambda_G(g)\otimes\pi_t(g).
\]
The fiberwise intertwiner in [C118](../claims/Yin_C_A0118_v1.md#regular-trace-identity-and-the-specialization), also used for bounded and affiliated coefficients in [C123](../claims/Yin_C_A0123_v1.md#a-polynomial-with-affiliated-coefficients), gives
\[
              \operatorname{rk}\Phi_t(T)=2d\operatorname{rk}_G T
                                                        \tag{10}
\]
for every bounded rectangular matrix over \(\mathcal N(G)\).
The normal extension follows by conjugation with that unitary on the regular Hilbert space, and the same identity for spectral projections proves (10).
Thus it applies to the bounded edge functions used below, not only to group-ring coefficients.

For each \(\eta\in\mathcal N(H)\), (8) and normal functional calculus give
\[
                  \Phi_t(\eta)=\operatorname{diag}(\alpha,\alpha),
                  \qquad \alpha\in M_d(\mathcal N(H)),     \tag{11}
\]
independently of \(t\).
The matrix \(\alpha\) is diagonal in the paired basis, and its entries have their Fourier support in \(H\).
It commutes with the diagonal constant matrices \(r,c,B_0,r_N,c_N\), and with \(\lambda_G(a_j)\), since \(a_jb=ba_j\).
The map \(\eta\mapsto\alpha\) is injective by (10), or by faithfulness of the normal twist.

### From a graph relation to an exact vertex equation

Write \(L=Y_1\), \(R=Y_2\), and let \(L_{ij},R_{ij}\) be their unbent twisted auxiliary blocks, each a row with \(d\) outputs and \(2d\) inputs.
The first entry of \(L_{12}\) is \(\lambda_G(a_1)\otimes c\), and the second entry of \(R_{21}\) is \(\lambda_G(a_2)\otimes c\).
Both are boundedly invertible.
The corner inequality in C123 therefore gives \(\operatorname{rk}_G(L+R)=1\), the already known rank of this row.

Suppose that a bounded edge row \(\eta=(\eta_1,\eta_2,\eta_3)\in M_{1,3}(\mathcal N(H))\) annihilates \(P\).
Put \(\eta_x=(\eta_1,\eta_2)\), and form the bounded two-by-two matrix
\[
                   T_\eta=\begin{pmatrix}L+R\\\eta_x+\eta_3L\end{pmatrix}.
                                                        \tag{12}
\]
On the original kernel the lower row is exactly the action of \(\eta\) on its graph.
Thus \(\ker T_\eta=\ker(L+R)\), and \(\operatorname{rk}_G T_\eta=1\).
This is the only implication used from the alleged graph relation.

Apply the twist to (12), order auxiliary columns as \(E_1,E_2\), multiply the \(E_2\) output rows by \(t\), and put those rows first.
The result is a degree-at-most-one polynomial \(F(t)\) in \(t\) with bounded coefficients in a matrix algebra over \(\mathcal N(G)\).
Indeed its first original row is the usual two-vertex pencil, whereas the lower original row lies in the first vertex algebra, including its edge coefficients.
For every unit phase its rank is \(2d\) by (10) and the invertible row operations.
The [finite-evaluation rank bound](../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) at zero, applied to arbitrarily many distinct unit phases, yields
\[
                          \operatorname{rk}F(0)\le2d.     \tag{13}
\]
No nonunitary representation or continuity of rank at zero is assumed.

Let \(\alpha_i\) be the common diagonal block in (11) for \(\eta_i\), and put \(\alpha_x=(\alpha_1,\alpha_2)\).
In four output blocks of size \(d\), the actual specialization is
\[
 F(0)=
 \begin{pmatrix}
 R_{21}&0\\
 0&0\\
 L_{11}+R_{11}&L_{12}\\
 \alpha_x+\alpha_3L_{11}&\alpha_3L_{12}
 \end{pmatrix}.                                        \tag{14}
\]
Subtracting \(\alpha_3\) times its third row block from its fourth gives the row \((\alpha_x-\alpha_3R_{11},0)\).
Because \(L_{12}\) has a bounded right inverse through its invertible first entry, a bounded invertible column operation removes \(L_{11}+R_{11}\) from the third row block without changing the others.
Therefore
\[
 \operatorname{rk}F(0)
    =d+\operatorname{rk}
            \begin{pmatrix}R_{21}\\\alpha_x-\alpha_3R_{11}\end{pmatrix}.
                                                        \tag{15}
\]
The first row of the stack has full rank \(d\) through its invertible second entry.
Equations (13)--(15) make the stack's rank exactly \(d\).
Its kernel, contained in the kernel of \(R_{21}\), has the same trace; hence these kernels agree by faithfulness.
If \(J\) is the bounded right inverse of \(R_{21}\) through that second entry, this kernel inclusion gives
\[
        \alpha_x-\alpha_3R_{11}=X R_{21},\qquad
        X=(\alpha_2-\alpha_3R_{11}^{(2)})
                          (\lambda_G(a_2)\otimes c)^{-1}.
                                                        \tag{16}
\]
Here the superscript \((2)\) denotes the second original input block.
To see the equality directly, \(I-JR_{21}\) takes values in \(\ker R_{21}\), so the lower row kills it.
All terms in (16) are bounded; no unbounded row-space division is needed.

### Two isolated cosets kill every bounded edge relation

Within this section write \(a\) for \(a_2\), and let \(U_{ij}\) denote the auxiliary blocks of the unbent twist of \(U_2\).
The two entries of \(R_{11}\) and \(R_{21}\) are
\[
 R_{11}=(U_{11},\lambda_G(a)\otimes r-\lambda_G(b)\otimes B_0),
 \qquad R_{21}=(U_{21},\lambda_G(a)\otimes c).
\]
Expanding the first entry of (16), with the exact multiplication order, gives
\[
 \alpha_1
 =\alpha_3(U_{11}-r c^{-1}U_{21})
   +(\alpha_2+\alpha_3(\lambda_G(b)\otimes B_0))
                         c^{-1}\lambda_G(a)^{-1}U_{21}.   \tag{17}
\]
In this formula constant auxiliary matrices are amplified by the identity on the regular Hilbert space.
The commuting relations established after (11) justify the displayed order.

Each block \(U_{ij}\) is a finite sum of terms \(\lambda_G(s)\otimes\pi(s)_{ij}\), for \(s\in S_2\cup\{a^N\}\).
Every entry of an \(\alpha_i\) has an \(L^2\) Fourier expansion supported in \(H\), since the trace is finite and \(\alpha_i\) is bounded.
Multiplying such a coefficient on the right by \(s\) puts its Fourier support in the right coset \(Hs\).
Distinct right cosets give orthogonal subspaces of \(\ell^2(G)\), so equality (17) can be restricted to any one of them entrywise.
This argument includes all bounded measurable edge functions, with no finite Fourier support assumption.

Restrict (17) to \(Ha^N\).
The left side has zero component there because \(N\ne0\).
In the first term on the right, (1) leaves only the summand with \(s=a^N\).
In the second term, a summand could contribute only if \(Ha^{-1}s=Ha^N\), equivalently \(s\in Ha^{N+1}\), since \(a\) commutes with \(H\).
There is no such summand by (1), and the marked term itself lies instead in \(Ha^{N-1}\).
After right multiplication by \(\lambda_G(a)^{-N}\), the resulting equality is
\[
                     0=\alpha_3(r_N-r c^{-1}c_N).
\]
Its second factor is invertible by (9), so \(\alpha_3=0\).

Equation (17) now reads \(\alpha_1=\alpha_2c^{-1}\lambda_G(a)^{-1}U_{21}\).
Restrict it to \(Ha^{N-1}\), which differs from \(H\) because \(N\ge2\).
Only the term \(s=a^N\) contributes, by the first condition in (1).
Removing its group monomial gives
\[
                            0=\alpha_2c^{-1}c_N.
\]
The other invertible matrix in (9) gives \(\alpha_2=0\), and then (17) gives \(\alpha_1=0\).
Injectivity in (11) proves \(\eta_1=\eta_2=\eta_3=0\).

### Full support and the precise scope

Set \(Q=s(E_H(P))\).
The faithful expectation gives \(P\le Q\), as in [C7 v13](../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel): the positive operator \((I-Q)P(I-Q)\) has expectation zero and therefore vanishes.
Every row of \(I-Q\) is a bounded row over \(\mathcal N(H)\) annihilating \(P\).
The preceding argument forces every such row to be zero, proving (4).
Thus the proof covers the complete edge orthogonal complement, including nonpolynomial coefficients.

For the coordinate inclusion \(J:\ell^2(H)^3\to\ell^2(G)^3\), one has \(\ker(PJ)=\ker E_H(P)=0\).
Consequently \(PJ D(\ker PJ)=0\) for the Hardy projection \(D\), and the defect in C120 is zero.
The graph has trace one because \(x\mapsto(x,Y_1x)\) is a bounded-below right-equivariant isomorphism from the original kernel onto the graph.
The two graph rows \((Y_1,-I)\), \((Y_2,I)\) each have full row rank one through their last coordinate.
These are independent vertex-rank certificates for this input, so C7 v13 applies without assuming integrality for other vertex matrices.

The argument uses the actual finite quotient of the actual amalgam, a rank equality for a hypothetical edge graph relation, and two explicitly isolated right cosets.
The marker is part of the specified input; adding it does not preserve the graph of an earlier unmarked matrix.
Nothing here transfers (4) to an arbitrary generating sum or an arbitrary matrix over the double.
In particular the absence of an amenable action free on the edge remains the obstruction recorded in C121, and is bypassed only for this family.
The next possible extension is to identify finite coefficient configurations that replace the two isolating equations in (17); the present proof establishes no such general criterion.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:48 |
| status | open |
| reason | The fixed full-support construction and its bounded edge-coefficient argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full expected graph support and zero Hardy defect for the explicitly marked cyclic-double input, with its precise limitations. |
| argument | [Argument](#argument) | Complete construction, normal twists, full specialized block calculation and two isolated coset arguments. |

### Decision reviewed-full-graph-support

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:57 |
| status | proved |
| reason | Independent whole-argument review verifies full expected graph support for the specified actual marked input, including every bounded edge coefficient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full support, zero Hardy defect and the actual graph and vertex ranks for the specified family only. |
| argument | [Argument](#argument) | Complete finite input, normal twists, full specialization, bounded elimination and both isolated cosets. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0259_v1.md#full-support-for-the-specified-marked-input) | Entire statement and proof, with a separate independent check of the key block and coset steps and the exact older interfaces. |

## Current assessment

[Selected decision](#decision-reviewed-full-graph-support)
