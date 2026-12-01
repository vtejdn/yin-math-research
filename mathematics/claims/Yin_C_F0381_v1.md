---
author: Yin
---

# The CHSH spectral edge for biased free Bernoulli observables

## Statement

At each of two sites \(j=A,B\), let \(P_j,Q_j\) be freely independent projections in a tracial von Neumann algebra with faithful normal probability trace \(\tau_j\).
Write \(p_j=\tau_j(P_j)\), \(q_j=\tau_j(Q_j)\), and assume \(0<p_j,q_j<1\).
Set \(A_0=2P_A-I,\ A_1=2Q_A-I\), and define \(B_0,B_1\) at site \(B\) in the same way.
In the spatial tensor product let
\[
 S=A_0\otimes(B_0+B_1)+A_1\otimes(B_0-B_1).
\]
For \(p,q\in(0,1)\) define
\[
 t_\pm(p,q)=\left(\sqrt{p(1-q)}\ \pm\sqrt{q(1-p)}\right)^2,\qquad
 h(p,q)=\max_{t_-\le t\le t_+}2\sqrt{t(1-t)} .
\]
Then
\[
 \sup\sigma(S)=\|S\|=2\sqrt{1+h(p_A,q_A)h(p_B,q_B)} .
\]
In particular the value is \(2\sqrt2\) if and only if
\[
 (2p_j-1)^2+(2q_j-1)^2\le 1 \qquad(j=A,B).
\]
The parameters refer to the local tracial laws defining these free pairs.
The spectral maximum uses an optimization over states on the resulting operator algebra.
If a local parameter is zero or one, faithfulness makes its projection scalar and the CHSH norm equals two.

## Argument

For two projections \(P,Q\), on their generic part the usual two-projection decomposition gives
\[
 P=\begin{pmatrix}I&0\\0&0\end{pmatrix},\qquad
 Q=\begin{pmatrix}T&\sqrt{T(I-T)}\\ \sqrt{T(I-T)}&I-T\end{pmatrix}.
\]
Here \(T\) is the restriction of \(PQP\) to the first coordinate of the generic part.
This form follows by writing \(Q\) in \(P\)-blocks and using the polar decomposition of its off-diagonal entry: from \(Q^2=Q\) the absolute square on the first component is \(T(I-T)\), and the two components are identified after removing the four intersection spaces.
On those four commuting summands the commutator vanishes.
For free projections of traces \(p,q\in(0,1)\) the support of the continuous part of the tracial law of \(PQP\) is \([t_-,t_+]\), with positive density on its interior.
The formula before Proposition 3.2 in [Collins, Section 3.2, p. 7](https://arxiv.org/pdf/math/0406560#page=7) gives this density in the ordered range where both traces are at most one half.
Exchanging \(P,Q\) preserves the generic angle spectrum by the polar decomposition of \(QP\).
Complementing one projection sends \(t\) to \(1-t\) on the generic part, and the displayed endpoints transform to \(1-t_+,1-t_-\).
These operations reduce all interior parameters to the range of the source.
Faithfulness identifies spectral support with measure support, and intersections contribute only the endpoint eigenvalues zero and one to \(PQP\).

Write \(J=i[2P-I,2Q-I]\).
On each angle fiber \(J^2=16t(1-t)I\), and conjugation by \(2P-I\) negates \(J\).
Thus \(\sigma(J)\) contains both endpoints \(\pm2h(p,q)\), and \(\|J\|=2h(p,q)\).
Direct expansion as in the [rank calculation for dichotomic observables](../ledger/Yin_L_F0073_v1.md#bell-observables) yields
\[
 S^2=4I+J_A\otimes J_B .
\]
Products of the positive endpoints lie in the spectrum of the tensor product, as is also seen by tensoring approximate eigenvectors.
It follows that \(\|S\|=2\sqrt{1+h(p_A,q_A)h(p_B,q_B)}\).
The maximum absolute value occurs on the product of the two generic parts since \(h>0\), while all other summands have norm at most two.
On each generic part the constant Pauli matrix \(\left(\begin{smallmatrix}0&-i\\i&0\end{smallmatrix}\right)\) anticommutes with both local symmetries in the displayed coordinates.
Conjugating at the first site negates \(S\) on the product of generic parts, proving the same formula for the upper spectral edge.

The maximum of \(2\sqrt{t(1-t)}\) on \([0,1]\) equals one exactly at \(t=1/2\).
For \(u=2p-1,\ v=2q-1\), the midpoint and half-length of the generic spectral interval are \((1-uv)/2\) and \(\sqrt{(1-u^2)(1-v^2)}/2\).
Hence \(1/2\) lies in the closed interval precisely when \(u^2v^2\le(1-u^2)(1-v^2)\), equivalently \(u^2+v^2\le1\).
Equality in the disk condition allows a spectral endpoint that is approached by vectors.

## Fixed marginals and free realizations

If all four plus probabilities are \(1/4\), both disk inequalities hold and the free model still reaches \(2\sqrt2\) in norm.
If all four probabilities are \(1/10\), then both disk tests fail and the free model has strictly smaller norm.
At these same probabilities there is a nonfree finite-dimensional example attaining \(2\sqrt2\).
At each site use one two-dimensional block with standard optimal CHSH qubit observables (Alice uses \(Z,X\), and Bob uses \((Z+X)/\sqrt2,(Z-X)/\sqrt2\)), and use \(-I_8\) for both observables on the remaining eight coordinates.
Every symmetry has a one-dimensional positive eigenspace, while the two-qubit maximally entangled state supported on the indicated blocks has CHSH expectation \(2\sqrt2\).
This distinguishes the constrained free-pair calculation from optimization over all realizations of the same tracial marginals.
The symmetric free case appears in [Yin et al., Theorem 2](https://arxiv.org/pdf/1512.00223v3#page=4).
The two-projection algebra used in the angle calculation is described in [Raeburn and Sinclair, Theorem 1.3](https://doi.org/10.7146/math.scand.a-12283).
The biased formula uses Collins's spectral law as an external input at the stated interface and the preceding operator calculation.

## Assessment history

### Decision biased-chsh-edge

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:24 |
| status | proved |
| reason | The independent review verified the angle interval, the signed upper edge, and the two disk conditions, including the local trace interpretation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All interior traces, disk equivalence and scalar boundary norm. |
| argument | [Argument](#argument) | Generic angle support, commutators, signed edge and disk calculation. |
| argument | [Fixed marginals and free realizations](#fixed-marginals-and-free-realizations) | Two bias examples and the padded nonfree realization. |
| dependency | [CHSH square expansion](../ledger/Yin_L_F0073_v1.md#bell-observables) | Algebraic commutator identity used in the biased calculation. |
| review | [Independent review](../audits/reviews/Yin_R_F0388_v1.md#biased-free-pairs) | The biased free-pair CHSH upper edge and its saturation criterion. |

## Current assessment

[Selected decision](#decision-biased-chsh-edge)
