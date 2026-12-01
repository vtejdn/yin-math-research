---
author: Yin
---

# Exact free Bernoulli saturation criterion for two-by-many correlation Bell functionals

## Statement

Let \(m\ge1\) and \(C=(c_{ij})\in M_{2,m}(\mathbb R)\).
For a spatial tensor-product system with two selfadjoint unitary observables \(A_1,A_2\) for Alice and \(m\) selfadjoint unitary observables \(B_1,\ldots,B_m\) for Bob, form the correlation Bell operator
\[
 S_C=\sum_{j=1}^m(c_{1j}A_1+c_{2j}A_2)\otimes B_j .
\]
Write \(\beta_{\rm q}(C)\) for the supremum of its norm over all such systems.
Write \(\beta_{\rm free}(C)\) for its norm when each local family consists of freely independent symmetric Bernoulli observables in a faithful tracial representation, and the two local systems are combined by the spatial tensor product.
For \(\theta\in[0,\pi]\) put \(w_j(\theta)=|c_{1j}+e^{i\theta}c_{2j}|\).
Let \(g_1,\ldots,g_m\) be the canonical involutions of \(G_m=*_{j=1}^m \mathbb Z_2\), and let \(\lambda\) be its left regular representation.

The two norms satisfy
\[
 \beta_{\rm q}(C)=\max_{\theta\in[0,\pi]}\sum_j w_j(\theta),
 \qquad
 \beta_{\rm free}(C)=\max_{\theta\in[0,\pi]}
 \left\|\sum_j w_j(\theta)\lambda(g_j)\right\|.
\]
In particular, \(\beta_{\rm free}(C)=\beta_{\rm q}(C)\) if and only if the first maximum has an optimizer at which at most two \(w_j(\theta)\) are nonzero.
If the quantum value is strictly greater than the classical value, this is equivalent to \(C\) having at most two nonzero columns.

## Unrestricted quantum value

In any spatial strategy and any unit vector state \(\psi\), put \(u_i=(A_i\otimes I)\psi\) and \(v_j=(I\otimes B_j)\psi\).
Take \(\cos\theta=\operatorname{Re}\langle u_1,u_2\rangle\).
The expectation is bounded in absolute value by \(\sum_j\|c_{1j}u_1+c_{2j}u_2\|=\sum_j w_j(\theta)\) by Cauchy-Schwarz.
On two qubits, choose planar unit vectors \(t_1=(1,0)\) and \(t_2=(\cos\theta,\sin\theta)\).
For \(w_j>0\), choose \(s_j=(c_{1j}t_1+c_{2j}t_2)/w_j\), and for a zero weight take any planar unit vector.
Map \(t=(t_z,t_x)\) to the real Pauli observable \(R(t)=t_z\sigma_z+t_x\sigma_x\).
With \(A_i=R(t_i)\), \(B_j=R(s_j)\) and the state \((|00\rangle+|11\rangle)/\sqrt2\), every correlation is \(\frac12\operatorname{Tr}(R(t_i)^{\mathsf T}R(s_j))=t_i\cdot s_j\).
This attains the stated sum for each angle.

## Free model

The tracial GNS representation of each generated local algebra is isometric and identifies the local free symmetries with the canonical regular generators of \(G_2\) and \(G_m\), respectively.
Indeed, centered reduced words have trace zero, so distinct group words give orthogonal unit GNS vectors.
Write \(a,b\) for Alice's generators and \(r=ab\).
Every element of \(G_2\) has the form \(r^n\) or \(ar^n\), with \(n\in\mathbb Z\).
Fourier transform in \(n\) identifies Alice's regular pair with a pair of matrix functions on the circle,
\[
 a(z)=\begin{pmatrix}0&1\\1&0\end{pmatrix},
 \qquad b(z)=\begin{pmatrix}0&\bar z\\ z&0\end{pmatrix}.
\]
Indeed \(a\) interchanges the two types of words with the same index, whereas \(b r^n=ar^{n+1}\) and \(b a r^n=r^{n-1}\).
For \(z=e^{i\theta}\) set \(D_j(z)=c_{1j}a(z)+c_{2j}b(z)\).
Then \(D_j(z)^2=w_j(\theta)^2 I_2\).
At each \(z\), the matrices \(D_j(z)/w_j(\theta)\) for the nonzero weights extend to a unitary representation \(\pi_z\) of \(G_m\), by assigning any selfadjoint unitary, for example \(I_2\), to the generators of zero weight.
On the fiber, the unitary \(W_z\) defined by \(W_z(\xi\otimes\delta_h)=\pi_z(h)\xi\otimes\delta_h\) satisfies
\[
 W_z (I_2\otimes \lambda(g_j)) W_z^*
       =\pi_z(g_j)\otimes\lambda(g_j).
\]
Thus the fiber norm equals \(\|\sum_j w_j(\theta)\lambda(g_j)\|\).
The original matrix-valued operator function is norm continuous in \(z\), so its essential supremum for circle Haar measure equals its maximum.
The resulting scalar weights depend only on \(\cos\theta\), reducing the maximum to \([0,\pi]\).

## Equality criterion

For nonnegative weights \(w_j\) the triangle inequality gives \(\|\sum_j w_j\lambda(g_j)\|\le\sum_j w_j\).
If their support has size zero or one, equality is immediate.
Two distinct generators generate \(G_2\), and restriction of the regular representation to this subgroup is a direct sum of regular representations on its right cosets.
In the circle matrices above, the norm of \(w_1a(z)+w_2b(z)\) has maximum \(w_1+w_2\) at \(z=1\).
This proves equality for any two active weights.

If at least three weights are positive, choose three active generators and let \(\delta\) be the minimum of their three weights.
Their subgroup is \(G_3\); restriction to it again gives copies of the regular representation.
The sum of its three generators is adjacency on the three-regular tree.
As in [the three-setting tree calculation](Yin_C_F0384_v1.md#the-free-norm), orient that tree towards an end and put \(Tf(v)=\sum_{w\text{ child of }v} f(w)\).
There are two children per vertex, so \(TT^*=2I\) and \(\|T+T^*\|\le2\sqrt2\).
Splitting off \(\delta\) times the three generators gives
\[
 \left\|\sum_j w_j\lambda(g_j)\right\|
 \le \sum_j w_j-(3-2\sqrt2)\delta<\sum_j w_j .
\]
Both functions of \(\theta\) attain their maxima by continuity.
A free optimizer achieving \(\beta_{\rm q}\) must therefore optimize the weight sum and have at most two active weights.
Conversely any weight-sum optimizer with this support property yields equality.

For deterministic Alice signs the two choices of their relative sign give \(\sum_j |c_{1j}+c_{2j}|\) and \(\sum_j |c_{1j}-c_{2j}|\) after optimizing Bob's signs.
Their maximum is the classical value, so a strict quantum violation forces every optimal angle into \((0,\pi)\).
At such an angle the imaginary part of \(c_{1j}+e^{i\theta}c_{2j}\) vanishes only if \(c_{2j}=0\).
Thus \(w_j(\theta)=0\) holds precisely for a zero column, proving the stated column criterion.

## Three distinct settings on Bob's side

Take the three columns \((1,0)^{\mathsf T},(1,1)^{\mathsf T},(1,-1)^{\mathsf T}\).
For either relative sign of Alice's outputs, Bob's best responses give the classical value \(1+|a_1+a_2|+|a_1-a_2|=3\).
The weight sum is \(1+\sqrt{2+2\cos\theta}+\sqrt{2-2\cos\theta}\).
Cauchy-Schwarz bounds the sum of the radicals by \(2\sqrt2\), with equality only for \(\theta=\pi/2\).
The weights there are \(1,\sqrt2,\sqrt2\), so the quantum value is \(1+2\sqrt2\) and the local free model has strictly smaller norm.

The [CHSH saturation theorem of Yin, Harrow, Horodecki, Marciniak and Rutkowski](https://arxiv.org/pdf/1512.00223v3#page=4) concerns the usual two-by-two instance.
Their diagonal comparison in Section VI and [the three-by-three example](Yin_C_F0384_v1.md#statement) concern different functionals.
The criterion here uses the regular dihedral representation on the two-setting side and spatial tensor norm throughout.

## Assessment history

### Decision two-by-many-saturation

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:24 |
| status | proved |
| reason | The independent review verified both optimizations, their equality criterion, and the example with a strict quantum violation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both norm formulas, support criterion and strict-violation specialization. |
| argument | [Unrestricted quantum value](#unrestricted-quantum-value) | Angle bound, qubit realization and zero weights. |
| argument | [Free model](#free-model) | Regular representations, Fourier fibers and unitary absorption. |
| argument | [Equality criterion](#equality-criterion) | Small and large supports, simultaneous optimization and the column test. |
| argument | [Three distinct settings on Bob's side](#three-distinct-settings-on-bobs-side) | Classical value, unique quantum optimizer and strict free deficit. |
| dependency | [Three-generator bound](../claims/Yin_C_F0384_v1.md#the-free-norm) | The adjacency upper bound for three active weights. |
| review | [Independent review](../audits/reviews/Yin_R_F0388_v1.md#saturation-for-two-by-many-settings) | Quantum and free norms, their equality criterion, and its specialization to a strict quantum violation. |

## Current assessment

[Selected decision](#decision-two-by-many-saturation)
