---
author: Yin
---

# A three-setting correlation Bell functional with a strict gap for free Bernoulli observables

## Statement

For \(i,j=1,2,3\), let \(A_i\) and \(B_j\) be selfadjoint unitary observables on the two parties' Hilbert spaces.
For \(\varepsilon=1/32\) put
\[
 S_\varepsilon=\sum_{i=1}^3 A_i\otimes B_i-
 \varepsilon\sum_{i\ne j}A_i\otimes B_j.
\]
Let \(\beta_{\rm cl}\) be the maximum of its absolute scalar value over deterministic signs, and let \(\beta_{\rm q}\) be the supremum of its operator norm over spatial tensor-product models.
In the free model each local triple consists of freely independent symmetric Bernoulli observables for a faithful tracial state.
Its operator norm satisfies
\[
 \|S_\varepsilon^{\rm free}\|\le 2\sqrt 2+6\varepsilon
   < \beta_{\rm cl}=3+2\varepsilon
   < \beta_{\rm q}=3+3\varepsilon .
\]
The quantum value is attained on two qubits using observables with equally sized positive and negative eigenspaces.

## Classical and quantum values

Write the coefficient matrix as \(C=(1+\varepsilon)I_3-\varepsilon J_3\), where \(J_3\) is the all-ones matrix.
A simultaneous sign change on one side negates the functional, so it suffices to maximize its signed value.
For a sign vector \(a\), the \(j\)-th entry of \(C a\) has sign \(a_j\) since \(2\varepsilon<1\).
The best response is \(b=a\).
The resulting value is \(3(1+\varepsilon)-\varepsilon(\sum_i a_i)^2\), whose maximum is \(3+2\varepsilon\).

The eigenvalues of \(C\) are \(1+\varepsilon\) on the coordinate-sum-zero plane and \(1-2\varepsilon\) on the constants.
For a unit vector \(\psi\) in any tensor-product model let \(u_i=(A_i\otimes I)\psi\) and \(v_j=(I\otimes B_j)\psi\).
The expectation of \(S_\varepsilon\) is the pairing of \(u=(u_i)\) with \((C\otimes I)v\).
Both direct-sum vectors have norm \(\sqrt 3\), giving an absolute upper bound of \(3(1+\varepsilon)\) for the expectation and hence for the operator norm.

For equality take three planar unit vectors \(t_i=(\cos(2\pi i/3),\sin(2\pi i/3))\).
With the real symmetric Pauli matrices \(\sigma_z,\sigma_x\), set \(A_i=B_i=t_{i,1}\sigma_z+t_{i,2}\sigma_x\).
Their squares are the identity and each has trace zero.
On \(\psi=(|00\rangle+|11\rangle)/\sqrt 2\), the correlation is \(\frac12\operatorname{Tr}(A_i^{\mathsf T}B_j)=t_i\cdot t_j\).
The diagonal correlations are one and the six off-diagonal correlations are \(-1/2\), giving \(3+3\varepsilon\).

## The free norm

Let \(G=\mathbb Z_2*\mathbb Z_2*\mathbb Z_2\), with canonical generators \(g_i\).
Freeness and symmetric marginals give trace zero to every nonempty reduced word and trace one to the identity.
Thus the tracial GNS representation of each local generated algebra is the regular representation of \(G\), since the reduced words form its canonical orthonormal basis.
Faithfulness of the trace makes this representation isometric.
In the spatial tensor product the diagonal part of \(S_\varepsilon\) is the sum of the translations by \((g_i,g_i)\) on \(\ell^2(G\times G)\).
The diagonal copy of \(G\) acts regularly on each of its orbits, so the norm of this sum equals the adjacency norm of the three-regular tree.

To compute the latter norm, fix an end of the tree, giving each vertex one parent and two children.
Define \(Tf(v)=\sum_{w\text{ child of }v} f(w)\).
Then \(TT^*=2I\) and the adjacency operator is \(T+T^*\), of norm at most \(2\sqrt2\).
For the reverse bound, fix a vertex \(o\) and give \(f_R(v)\) the value \(2^{-d(o,v)/2}\) inside the radius-\(R\) ball and zero elsewhere.
Its squared norm is \(1+3R/2\).
The edges joining consecutive levels give \(\langle (T+T^*)f_R,f_R\rangle=3\sqrt2\,R\), so the Rayleigh quotient tends to \(2\sqrt2\).

Each off-diagonal summand has norm one, hence the perturbation changes the norm by at most \(6\varepsilon\).
At \(\varepsilon=1/32\), \(2\sqrt2+6\varepsilon<3+2\varepsilon\) follows from \(2\sqrt2<23/8\).

## Source and scope

Yin, Harrow, Horodecki, Marciniak and Rutkowski use the diagonal sum \(\sum_i A_i\otimes A_i\) in the conclusions of their [CHSH paper, Section VI, p. 7](https://arxiv.org/pdf/1512.00223v3#page=7).
They give classical and quantum value equal to the number of terms and the free upper bound \(2\sqrt n\) for \(n\) terms.
The tree calculation above gives the exact diagonal norm for three terms.
The general regular-tree norm, in Markov normalization, is stated in the introduction to [Abért, Glasner and Virág](https://doi.org/10.1214/14-AOP937).
The perturbation keeps a strict gap for freely independent local triples while introducing a quantum value strictly above the classical value.

## Assessment history

### Decision three-setting-gap

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:24 |
| status | proved |
| reason | The independent review verified the two optimal values and the strict upper bound for the specified free model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Free upper bound and two strict inequalities. |
| argument | [Classical and quantum values](#classical-and-quantum-values) | Sign optimization, exact quantum bound and attaining balanced qubits. |
| argument | [The free norm](#the-free-norm) | Regular realization, diagonal subgroup, both tree estimates and perturbation. |
| argument | [Source and scope](#source-and-scope) | Unperturbed comparison and tree normalization. |
| review | [Independent review](../audits/reviews/Yin_R_F0388_v1.md#three-settings-on-each-side) | Classical, quantum and free values for the perturbed three-setting functional. |

## Current assessment

[Selected decision](#decision-three-setting-gap)
