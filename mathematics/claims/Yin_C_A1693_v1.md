---
author: Yin
---

# A fixed group ring change of basis free from the whole matrix algebra

One change of basis in a free extension makes the original matrix algebra free from the constant matrix units.
The same basis makes the successive scalar Schur pivots of each positive matrix freely independent whenever their leading inverses exist.
In dyadic sizes the coefficients are rational and all the new words have logarithmic length.

I developed this construction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
Compare the [two frames of C242](Yin_C_A0242_v1.md#two-nested-column-compressions) and the [single column of C1684](Yin_C_A1684_v1.md#statement).

## Statement

For every \(m\ge1\) there is a unitary \(W\in M_m(\mathbb R\mathbb F_2)\) with the following properties for **every** discrete group \(G\).
Use the canonical normalized matrix trace for freeness in \(M_m(L(G*\mathbb F_2))\).
Then
\[
           W^* M_m(LG) W\qquad\text{and}\qquad M_m(\mathbb C)
                       \quad\text{are free}.                        \tag{1}
\]
For \(A\in M_m(LG)\) positive, put \(H=W^* A W\).
Suppose the first \(j-1\) coordinates of \(H\) give a boundedly invertible compression.
Its scalar Schur pivot \(s_j\) is the complement of this compression in the leading matrix of size \(j\), with \(s_1=H_{11}\).
All pivots through \(j\) are freely independent as elements of \(L(G*\mathbb F_2)\) under its group trace.
More generally, all such pivots with the same final index form a family, and the families indexed by distinct final indices are free, even allowing \(A\) to vary.

For \(m\) a power of two one can take \(m W\) with each entry a sum of \(m\) distinct signed words of length \(O(1+\log m)\) with an absolute constant.
The words are computable from \(m\).

## Argument

### Making every entry of a centered matrix have zero trace

Use two disjoint lists of new free generators, temporarily without restricting their number.
For a matrix \(X\) over \(LG\) take the fixed product \(O\) from [the trace averaging construction of C1684](Yin_C_A1684_v1.md#making-all-diagonal-traces-equal) in the first list.
Every diagonal entry of \(O^* X O\) has trace \(\tau_m(X)\), the normalized matrix trace.
The averaging there is linear on the entries and works for all \(X\).
Take \(D\) diagonal with \(m\) more distinct free letters from this list.
Then \(U_1=OD\) satisfies
\[
               \tau\big((U_1^* X U_1)_{ij}\big)
                                =\delta_{ij}\tau_m(X) .             \tag{2}
\]
Indeed off-diagonal entries now have trace zero by free reduction or trace square norm approximation.
In the second list start with a diagonal \(D_0=\operatorname{diag}(u_i)\) of \(m\) distinct new letters.
Apply (2) to the matrices \(D_0^* M_m(\mathbb C) D_0\) over their subgroup, using fresh letters of the second list, so \(U_2=D_0 O_2 D_2\) satisfies (2) on constant matrices.
For \(m=1\) use the identity for \(O\).

Set \(W=U_1 U_2^*\).
After conjugation by \(U_2^*\), the two algebras in (1) become \(U_1^*M_m(LG)U_1\) and \(U_2^*M_m(\mathbb C)U_2\).
Every entry of each centered element has zero group trace by (2).
Alternating products of these entries have trace zero since the two subgroup algebras are free.
For this last fact use free reduction on centered finite sums and extend one entry at a time by trace square norm approximation with the other factors bounded.
Expanding matrix products proves (1).

### The pivots

Write \(W=W_0 D_0^*\).
The letters \(u_i\) do not occur in \(W_0\).
The leading compressions of \(W_0^* A W_0\) and \(H\) are related by conjugation by the corresponding diagonal of letters.
Every smaller leading compression of a positive boundedly invertible compression is boundedly invertible.
Consequently
\[
                            s_i=u_i t_i u_i^*
\]
for each defined pivot, where \(t_i\) belongs to the subgroup von Neumann algebra on \(G\) and the other letters.
This follows by block multiplication in the Schur formula and closure of that subgroup algebra under inversion of its positive boundedly invertible matrices.
The conjugated subgroup algebras for distinct \(i\) are free since a reduced word in their nonidentity group elements has noncancelling pairs \(u_i^{-1}u_j\) across different successive indices.
This proves the assertion simultaneously for all the pivots.

### Dyadic sizes and short words

For \(m=2^h\) let \(J\) be the \(h\)-fold tensor power of \(2^{-1/2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\), including \(J=1\) if \(h=0\).
Use \(U_i=D_{i,1}J D_{i,2}\) with four disjoint diagonal lists, taking \(D_0=D_{2,1}\).
The first conjugation kills off-diagonal traces, \(J\) equalizes diagonal traces since every squared entry is \(1/m\), and the last diagonal gives (2).
This retains the required first factor \(D_0\) for the pivot argument.
Each entry of \(m U_1 U_2^*\) has \(m\) terms with signs, distinct by their two middle letters.

For any finite total \(s\) of fresh letters, take distinct positive words \(v\) of length \(\lceil\log_2 s\rceil\) in two generators, and use \(v c v^{-1}\) with a third generator \(c\).
These freely generate by normal form, since after combining adjacent powers with equal index every intervening \(v^{-1}v'\) is nontrivial.
Embed these three generators in \(\mathbb F_2\) by [three fixed conjugates as in C1685](Yin_C_A1685_v1.md#successive-columns).
These embeddings extend over \(G\) and preserve trace and the regular operator calculus by the right coset decomposition there.
In the dyadic construction \(s=4m\), giving the claimed word length.

## Current assessment

[Selected decision](#decision-reviewed-free-basis)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:56 |
| status | open |
| reason | The two simultaneous freeness assertions and the dyadic arithmetic and word lengths await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Freeness from the entire matrix algebra, simultaneous freeness of Schur pivot families and an integral word description after scaling in dyadic sizes. |
| argument | [Argument](#argument) | Center every entry in two separate subgroups, reserve one diagonal of letters for the Schur pivots, and use flat sign matrices for rational coefficients. |
| dependency | [C1684](Yin_C_A1684_v1.md#decision-reviewed-free-column) | Real unitary equalizing the diagonal traces of any matrix. |
| dependency | [C1685](Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Free embedding and preservation of regular representations. |

### Decision reviewed-free-basis

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:59 |
| status | proved |
| reason | I accept the proof after verifying the two separately centered matrix algebras and the independent final conjugates for the pivot families. The dyadic word formula preserves both assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Freeness from the entire matrix algebra, simultaneous freeness of Schur pivot families and an integral word description after scaling in dyadic sizes. |
| argument | [Argument](#argument) | Center every entry in two separate subgroups, reserve one diagonal of letters for the Schur pivots, and use flat sign matrices for rational coefficients. |
| dependency | [C1684](Yin_C_A1684_v1.md#decision-reviewed-free-column) | Real unitary equalizing the diagonal traces of any matrix. |
| dependency | [C1685](Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Free embedding and preservation of regular representations. |
| review | [R1653](../audits/reviews/Yin_R_A1653_v1.md#finding) | Full inspection including varying inputs, small sizes, rational coefficients and logarithmic word length. |
