---
author: Yin
---

# Uniform independence of projected translates at a smallest fractional matrix

Two restrictions on the same projection work together.
Its regular Fourier coefficients are square summable, and its kernel contains no column supported on two sites.
This gives a strict uniform bound for all pairs and a lower bound for sufficiently high diagonal tensor powers over the entire group.
The scalar case admits bounds independent of the group and the particular projection.

## Statement

### A single family of translates

Suppose \(G\) is a discrete torsion-free group and \(B\) is a matrix of noninteger canonical rank over \(\mathbb C G\) of smallest sum of sizes.
Use its square size \(n\), either kernel projection \(P\) of \(B\) or \(B^*\), and \(0<a=(\operatorname{Tr}_n\otimes\tau_G)(P)<1\) from [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions).
For \(g\in G\) let \(J_g x=x\otimes\delta_g\) for \(x\in\mathbb C^n\).
Put
\[
 P_g=J_g^*P J_e,\qquad A=P_e,\qquad
 C_g=A^{-1/2}P_g A^{-1/2},\qquad V_g=P J_g A^{-1/2}.
\]
Then \(A>0\), \(V_g^*V_h=C_{g h^{-1}}\), and \(C_e=I_n\).

For each \(r\ge1\) there is a number \(c_r>0\) depending on \(P\) such that
\[
                [C_{g h^{-1}}]_{g,h\in E}\ge c_r I                 \tag{1}
\]
for every finite nonempty \(E\) of at most \(r\) distinct sites in a right coset of an abelian subgroup.
For \(n\ge2\) it also holds whenever \(|E|\le r\) and
\[
       |E^{-1}F|<2|F|\quad\text{for some nonempty finite }F\subset G. \tag{2}
\]
In particular
\[
    \rho=\sup_{g\ne e}\|C_g\|<1,\qquad
    D=\sum_{g\ne e}\|C_g\|^2<\infty .                              \tag{3}
\]
If \(z=\sum J_g z_g\) has finite support and \(Pz=0\), put \(w_g=A^{1/2}z_g\).
For every such \(E\) and every \(h\) we have
\[
   \sqrt{c_r}\Big(\sum_{g\in E}\|w_g\|^2\Big)^{1/2}
        \le \sum_{g\notin E}\|w_g\|,\qquad
   \|w_h\|\le\rho\sum_{g\ne h}\|w_g\|.                              \tag{4}
\]
These estimates apply to the adjoint columns of every group-ring row annihilating the same \(P\).

### All sites at once

For every integer \(k\ge2\) and finitely supported family \(x_g\in(\mathbb C^n)^{\otimes k}\),
\[
  \left|\left\|\sum_g V_g^{\otimes k}x_g\right\|^2
                      -\sum_g\|x_g\|^2\right|
     \le D\rho^{k-2}\sum_g\|x_g\|^2 .                               \tag{5}
\]
At \(k=2\) the factor after \(D\) is one.
In particular for all sufficiently large \(k\) the synthesis map on the left extends to a bounded map bounded below on the full square summable space.
The translates use the same site in every copy.
No bound below for arbitrary independent sites in \(G^k\) follows.

### Scalar bounds

For \(n=1\) the conclusions hold for **any** projection of trace \(0<a<1\) in \(\mathcal N(G)\).
One can use
\[
 \rho\le\frac{\sin(\pi a)}{\pi a},\qquad D=a^{-1}-1,\qquad
 c_r=\frac{d_r(a)}a,\quad
 d_1(t)=t,\quad
 d_r(t)=\frac{t^4}{4r}d_{r-1}(t^2/2)\quad(0<t\le1,\ r\ge2).          \tag{6}
\]
Thus every nonzero scalar \(b=\sum b_g g\in\mathbb C G\) with \(bP=0\) satisfies
\[
   \max_g |b_g|
      \le \frac{\sin(\pi a)}{\pi a+\sin(\pi a)}\sum_g|b_g|.
\]
For \(b\) supported mainly on an abelian coset, (4) and (6) also limit its mass there in terms of the number of terms used on that coset.

## Argument

### Finite relations for matrices

If \(A\) has a nonzero null vector \(x\), then \(P J_e x=0\).
The right translations commute with \(P\), so its image lies in \(x^\perp\otimes\ell^2(G)\), contradicting the nonzero projection and [C892 (1)](Yin_C_A0892_v1.md#minimality-and-supported-compressions).
Right translation also gives \(J_g^*P J_h=P_{g h^{-1}}\), so the \(V_g\) are isometries with the stated Gram blocks.

Suppose \(n\ge2\).
A nonzero relation \(\sum_{g\in E} V_g x_g=0\) gives a nonzero group-ring column \(z\) with entries \(z_g=A^{-1/2}x_g\) at the indicated sites and \(Pz=0\) as vectors.
As operators \(Pz=0\) on every point mass by right translations.
The adjoint row \(z^*\) annihilates \(P\) with support in \(E^{-1}\), impossible under (2) by [C910 (3)](Yin_C_A0910_v1.md#one-row).

If \(E\subset H t\) with \(H\) abelian, the finitely many \(g t^{-1}\) generate a free abelian subgroup of finite rank by torsion-freeness.
Use integer boxes in a basis of this subgroup for \(F\).
Then \(t E^{-1}F\) is contained in the same box enlarged by a fixed number of steps in each direction.
The quotient of cardinalities of the enlarged and original boxes tends to one.
In rank zero take the singleton.
This proves (2) for the cosets.

### A bound on an abelian coset for a scalar projection

Translate the sites on the right so that they lie in a finitely generated free abelian subgroup \(H\).
Compress \(P\) to \(\ell^2(H)\).
It commutes with the right translations of \(H\), so Fourier transformation gives multiplication by a function \(0\le w\le1\) of integral \(a\) on the dual torus with Haar probability \(m\).
Indeed the characters form an orthonormal basis, and commuting with their multiplications determines the image of each polynomial from the image of the constant function.
The norm bound gives a bounded multiplier by density.
Thus the unnormalized Gram form on coefficients of a polynomial \(p\) on those sites is \(\int w|p|^2\,dm\).

For \(0\le w\le1\) with \(\int w\,dm\ge t>0\) and \(p\) with at most \(r\) frequencies, we claim
\[
                  \int w|p|^2\,dm\ge d_r(t)\|p\|_2^2 .              \tag{7}
\]
For one term the result follows from constant modulus and \(d_r(t)\le t\).
Otherwise normalize \(\|p\|_2=1\), choose a frequency \(\chi\) with coefficient of modulus at least \(1/\sqrt r\), and another frequency \(\gamma\).
The mean over \(y\) of \(\int w(x)w(yx)\,dm(x)\) is at least \(t^2\).
The set where \(|\chi(y)-\gamma(y)|<t^2\) has measure at most \(t^2/2\), since the ratio is Haar on the circle and the fraction of that arc is \(2\arcsin(t^2/2)/\pi\).
Hence there is a \(y\) outside that set with overlap integral at least \(t^2/2\).
Use \(w(x)w(yx)\) as the new weight and \(p(yx)-\gamma(y)p(x)\) as the new polynomial.
It has at most \(r-1\) frequencies and squared norm at least \(t^4/r\).
Its weighted integral of the squared modulus is at most four times the original by translation and the upper bound one on the weights.
Induction gives (7), hence (1) with (6).

For a single \(g\ne e\) compress to the infinite cyclic subgroup generated by \(g\).
The modulus of the first coefficient is at most \(\sin(\pi a)/\pi\).
Rotate the character to make the integral real and replace \(w\) by the indicator of the arc of measure \(a\) centered at that maximum of the real part.
Subtracting the common boundary value of the cosine shows the integral can only increase, since the two weights have the same mass.
Integration on the arc gives this bound, proving the estimate for \(\rho\).

### Uniformity in the sites

For scalar and matrix projections the entries of \(P_g\) are square summable in \(g\), by the columns \(P J_e\).
Thus the same holds for the norms of \(C_g\) in fixed dimension.
For a scalar projection the original squared sum equals \(a\) by \(P^2=P\), giving the formula for \(D\).

For matrices we already have positivity with no kernel on each indicated finite set.
If there were no uniform bound below for some \(r\), take a sequence of Gram matrices of the same size at most \(r\) with least eigenvalue tending to zero.
Order the sites in each tuple and pass to a subsequence where for each pair of indices the quotient \(g h^{-1}\) is constant or leaves every finite set.
This uses only finitely many successive extractions, since a sequence with no infinitely repeated value leaves every finite set.
The constant pairs form equivalence classes by multiplying quotients.
All other blocks tend to zero by square summability.
Each diagonal class in the limit is a principal block of an actual Gram matrix in the subsequence, hence strictly positive.
The limit is therefore invertible, a contradiction.
Every pair of sites is in a cyclic coset.
The least eigenvalue of its normalized Gram matrix is \(1-\|C_{g h^{-1}}\|\) by singular value decomposition, giving (3).

### The relations and tensor powers

Writing \(0=Pz=\sum_g V_g w_g\), apply (1) on \(E\) and the triangle inequality outside \(E\).
Applying \(V_h^*\) to the same relation gives the second bound of (4).
For a scalar row the adjoint inverts the sites, taking an abelian coset to a coset of a conjugate abelian subgroup, and conjugates the coefficients, so moving its largest coefficient to the left of the second bound gives the stated maximum estimate.

The tensor Gram blocks are \(C_{g h^{-1}}^{\otimes k}\) of norm \(\|C_{g h^{-1}}\|^k\).
For each nonidentity quotient \(s\) the sum of products \(\sum_h\|x_{s h}\|\|x_h\|\) is at most \(\sum_h\|x_h\|^2\) by Cauchy–Schwarz.
Summing over \(s\ne e\) proves (5) by (3), and completion gives the assertion on square summable families.
If all sites were independent, the corresponding synthesis would be the tensor power of \(P\) composed with an invertible coordinate change and a unitary identification.
It has kernel since \(P\ne I\).
In particular (5) does not rule out the original group-ring relations.

## Current assessment

[Selected decision](#decision-reviewed-translate-bounds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:06 |
| status | open |
| reason | Check how torsion-freeness and the square summability of a single regular projection constrain all translates, including the scalar case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimal fractional matrices over a torsion-free group, either kernel, all indicated supports of bounded size, diagonal powers and the explicit bounds for every nontrivial scalar projection. |
| argument | [Argument](#argument) | Excluded row relations, weighted Fourier differences on a torus, compactness of fixed-size Gram matrices, the arc bound and summation over the common quotient. |
| dependency | [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) | Minimal size, nonzero kernel and the scalar subspace test. |
| dependency | [C910](Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | Expansion for all rows annihilating the same kernel when the size is at least two. |
| support | [C455](Yin_C_A0455_v1.md#projections-on-direct-powers) | Commutative comparison with the behavior of subgroup projections on direct powers. |

### Decision reviewed-translate-bounds

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:11 |
| status | proved |
| reason | The pair bound uses both the absence of a two-site relation and the decay of one common family of regular coefficients. The abelian difference argument gives scalar constants. The two background references identified in review are bound below. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Minimal fractional matrices over a torsion-free group, either kernel, all indicated supports of bounded size, diagonal powers and the explicit bounds for every nontrivial scalar projection. |
| argument | [Argument](#argument) | Excluded row relations, weighted Fourier differences on a torus, compactness of fixed-size Gram matrices, the arc bound and summation over the common quotient. |
| dependency | [C892](Yin_C_A0892_v1.md#minimality-and-supported-compressions) | Minimal size, nonzero kernel and the scalar subspace test. |
| dependency | [C910](Yin_C_A0910_v1.md#decision-reviewed-finite-rows) | Expansion for all rows annihilating the same kernel when the size is at least two. |
| support | [C455](Yin_C_A0455_v1.md#projections-on-direct-powers) | Commutative comparison with the behavior of subgroup projections on direct powers. |
| dependency | [Hungerford, Theorem II.2.1, p. 76](../literature/pdf/Hun74.pdf#page=102) | Finitely generated torsion-free abelian groups are free abelian of finite rank. |
| dependency | [Den09, pp. 4–5](../audits/literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Fourier representation on the dual group with Haar probability, sending the point masses to the characters for left translation. |
| review | [R869](../audits/reviews/Yin_R_A0869_v1.md#finding) | Independent verification of the full statement, both kernel choices, all constants and the restriction to common sites in the tensor estimate. |
