---
author: Yin
---

# Scalar spectral blocks with a remainder of bounded size

After adjoining two free generators and taking copies, a positive boundedly invertible matrix admits a multiplicative approximation by scalar diagonal entries and a single matrix of bounded size.
The number of exceptional coordinates is controlled by the length of the logarithmic spectral interval and the tolerance, independently of the size of the input and the number of copies.
One scalar value occurs often enough to combine its coordinates with the exceptional matrix.

I developed this construction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For context I consulted the abstracts on [strict comparison for group algebras](https://arxiv.org/abs/2412.06031), [selflessness of free products](https://arxiv.org/abs/2505.13265) and [free and graph products](https://arxiv.org/abs/2510.24675).
The selection below uses only the explicit real construction of [C1684](Yin_C_A1684_v1.md#statement).

## Statement

Let \(G\) be a discrete group, \(G'=G*\mathbb F_2\) and \(H\in M_k(C_r^*(G))\) satisfy \(e^{-2T}I\le H\le I\) for \(T>0\).
Let \(\eta>0\) and
\[
             p=\lceil 2T/\eta\rceil+1,\qquad
             N=nk,\qquad n\ge1\text{ integral}.
\]
There are a unitary \(W\in M_N(C_r^*(G'))\) and a matrix
\[
          M=\operatorname{diag}(c_1,\ldots,c_{N-r})\oplus K,
                \qquad 1\le r\le 2p+1,                             \tag{1}
\]
where the \(c_i\) are scalars with at most \(p\) distinct values and \(K\) has size \(r\) over \(C_r^*(G')\), such that
\[
  e^{-2T} I\le M\le I,\qquad
  e^{-2\eta}M\le W^*H^{(n)}W\le e^{2\eta}M,
                     \qquad H^{(n)}=I_n\otimes H .                 \tag{2}
\]
If \(m\ge2\) is an integer and \(N\ge(2p+1)(1+p(m-1))\), at least \((m-1)r\) of the scalar entries can be taken equal.
The construction gives \(W,K\) in the real form for real \(H\).

## Argument

### Disjoint spaces

Partition \([0,2T]\) into \(p\) intervals of length at most \(\eta\) whose internal division points are not atoms for the law of \(-\log H\).
The equal widths \(2T/p<\eta\) allow small perturbations away from the countable atom set.
Use half-open intervals at internal endpoints, assigning each point once.
Let \(E_i\) be the corresponding spectral projections of \(-\log H^{(n)}\), where the notation means the negative logarithm of the amplification.
Work with the summed matrix trace \(\operatorname{Tr}\).

For each interval choose a closed inner interval so that the summed trace lost over all intervals is less than one.
To do this shrink only at the internal endpoints, using normality of the trace and the absence of atoms there.
Take continuous functions \(h_i\) valued in \([0,1]\), supported within the respective intervals and equal to one on the inner intervals, by linear interpolation at the edges.
Use the same notation for their values at \(-\log H^{(n)}\).
Let \(F_i\le E_i\) be the projections of the inner intervals.
We have
\[
         \sum_i\operatorname{Tr}F_i>N-1,\qquad
         h_i F_i=F_i,\qquad \operatorname{supp}h_i\le E_i.
\]

For each \(i\) select \(s_i=\max(0,\lfloor\operatorname{Tr}F_i\rfloor-1)\) columns of a single unitary with range in \(E_i\).
Here and below the assertion about the range refers to each selected column.
Start with the identity and retain earlier columns at each step.
If \(j-1\) columns have already been selected in this interval, \(1\le j\le s_i\), and \(Q\) is the projection onto all previously selected columns, then
\[
                \operatorname{Tr}(F_i\wedge(I-Q))
                       \ge\operatorname{Tr}F_i-(j-1)\ge2.
\]
Indeed the projection onto \(Q\) maps the range of \(F_i\) into the \(j-1\) earlier columns in this interval by orthogonality of intervals, so the trace loss is at most \(j-1\) by polar decomposition.

Transport the compression of \(h_i\) to \(I-Q\) back to the remaining coordinate corner by the current unitary.
It has eigenvalue one on the transported intersection and thus on a projection of summed trace at least two.
Use [C1684](Yin_C_A1684_v1.md#statement) there with \(\beta=\sigma=1\) and new free letters.
Extend its unitary by the identity on the earlier coordinates, then multiply the current unitary on the right by this extension.
The next column lands in \(E_i\) since \(Q\) commutes with \(E_i\) and \(h_i\) is supported there.
Embed the finitely many free letters over \(G\) into \(G'\) by the [distinct conjugates in C1685](Yin_C_A1685_v1.md#successive-columns).
Write \(W\) for the resulting unitary.
All steps use the real form when the input is real.

### Relative approximation

With \(r=N-\sum_i s_i\), the choice of the integers gives
\[
             1\le r\le 2p+1,
\]
because each interval loses at most two trace units beyond the initial shrinking and every nonempty selection leaves at least one.
For each interval choose a point \(t_i\) there and set
\(D=\sum_i e^{-t_i}E_i\) in the von Neumann algebra.
Then \(e^{-\eta} D\le H^{(n)}\le e^\eta D\).
The selected columns diagonalize \(D\) on their span, so \(W^*DW\) splits as a scalar diagonal and its compression to the remaining \(r\) coordinates.
Take the same scalar diagonal for \(M\), and use for \(K\) the last corner of \(W^*H^{(n)}W\).
This gives a matrix over the reduced algebra with the original global spectral bounds.
The comparison with \(D\) compressed to the last corner shows
\(e^{-\eta} M\le W^*DW\le e^\eta M\).
Together these bounds give (2).

Finally at least \((N-r)/p\) coordinates have one common scalar value when \(N>r\).
Under the size assumption this number is at least \((m-1)r\).

## Current assessment

[Selected decision](#decision-reviewed-bounded-remainder)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:36 |
| status | open |
| reason | The bound on the remainder, the induction across disjoint intervals and the two-sided multiplicative comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Multiplicative approximation after a free extension with a single exceptional matrix of bounded size and repeated scalar entries. |
| argument | [Argument](#argument) | Select coordinates separately inside disjoint intervals with a trace margin, compare with a step function and retain the actual last corner in the reduced algebra. |
| dependency | [C1684](Yin_C_A1684_v1.md#decision-reviewed-free-column) | Column construction in a corner including the real form. |
| dependency | [C1685](Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Embedding finitely many fresh letters over the base using two extra generators. |

### Decision reviewed-bounded-remainder

| Field | Value |
| --- | --- |
| date | 2026-12-24T14:39 |
| status | proved |
| reason | I accept the proof after verifying the spare trace at each step, the loss from the disjoint spectral bands and the use of the actual reduced algebra corner for the remainder. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Multiplicative approximation after a free extension with a single exceptional matrix of bounded size and repeated scalar entries. |
| argument | [Argument](#argument) | Select coordinates separately inside disjoint intervals with a trace margin, compare with a step function and retain the actual last corner in the reduced algebra. |
| dependency | [C1684](Yin_C_A1684_v1.md#decision-reviewed-free-column) | Column construction in a corner including the real form. |
| dependency | [C1685](Yin_C_A1685_v1.md#decision-reviewed-ordered-spectra) | Embedding finitely many fresh letters over the base using two extra generators. |
| review | [R1649](../audits/reviews/Yin_R_A1649_v1.md#finding) | All conclusions including the multiplicity threshold, small sizes and the two selection inputs. |
