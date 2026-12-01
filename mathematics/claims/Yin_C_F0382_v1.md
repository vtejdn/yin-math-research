---
author: Yin
---

# Spectral optimization for two dichotomic settings at each site

## Statement

At each of \(d\ge1\) sites choose two selfadjoint unitaries \(A_{j,0},A_{j,1}\).
Operators at different sites commute.
For \(m\ge1\), let \(P\) be an \(M_m(\mathbb C)\)-valued noncommutative \(*\)-polynomial in these operators, acting on \(\mathbb C^m\) tensored with the measurement space.
It may contain marginal terms and repeated settings within a site.
Put
\[
 F_0(z)=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 F_1(z)=\begin{pmatrix}0&z\\\bar z&0\end{pmatrix}
 \qquad(z\in\mathbb T).
\]
Write \(P(z_1,\ldots,z_d)\) for evaluation on \((\mathbb C^2)^{\otimes d}\) with the pair \(F_0(z_j),F_1(z_j)\) in the \(j\)-th factor.

The supremum of \(\|P(A)\|\) over commuting-site models equals
\[
 \max_{z\in\mathbb T^d}\|P(z)\|.
\]
The same supremum over spatial tensor-product models has the same value and is attained with one qubit per site.
If \(P=P^*\), the largest possible upper spectral edge is \(\max_z\lambda_{\max}(P(z))\), and the smallest possible lower edge is \(\min_z\lambda_{\min}(P(z))\).
The maximizing and minimizing quantum states can be chosen to be vector states of the corresponding finite-dimensional fibers, including the coefficient space when \(m>1\).

One fixed spatial model computes all these optima as its operator norms and spectral edges.
It consists at each site of a pair of freely independent symmetric Bernoulli observables in the faithful tracial representation, with the tensor product across sites.
The optimizing state is allowed to vary with the polynomial.
The tracial expectation specifies the Bernoulli law.
In the fixed infinite-dimensional representation a spectral edge can be approximated by vector expectations even when the edge is not an eigenvalue.

## Argument

Set \(R_j=A_{j,0}\) and \(T_j=A_{j,1}A_{j,0}\).
Then \(T_j\) is unitary, \(R_j^2=1\), \(R_jT_jR_j=T_j^{-1}\), and \(A_{j,1}=T_j R_j\).
The \(T_j\)'s commute, as do the \(R_j\)'s, and \(R_j\) commutes with \(T_i\) for \(i\ne j\).

For a model on a Hilbert space \(\mathcal H\), take the direct sum of \(2^d\) copies of \(\mathcal H\) indexed by \(\epsilon\in\{0,1\}^d\).
On the enlarged space let \(\widetilde R_j\) flip the \(j\)-th bit and let \(\widetilde T_j\) act on component \(\epsilon\) by \(T_j^{(-1)^{\epsilon_j}}\).
The isometry
\[
 (J\xi)_\epsilon=2^{-d/2}\prod_{i=1}^d R_i^{\epsilon_i}\xi
\]
intertwines \(R_j\) with \(\widetilde R_j\) by the bit flip and \(T_j\) with \(\widetilde T_j\) by the inversion relation.
Its range reduces the enlarged observables since \(J\) also intertwines the adjoints.
Tensoring \(J\) with \(I_m\) preserves this property.

Use the joint spectral theorem for \(T_1,\ldots,T_d\).
In the enlarged model the flip on bit \(j\) becomes \(F_0(z_j)\) and the product \(\widetilde T_j\widetilde R_j\) becomes \(F_1(z_j)\), with the spectral multiplicity space as a spectator.
The norm on the reducing range is therefore bounded by the displayed fiber maximum.
For selfadjoint polynomials the same compression gives the two spectral order bounds.
The continuous matrix function \(z\mapsto P(z)\) attains its largest norm and, in the selfadjoint case, both extreme eigenvalues on the compact torus.
Each fiber is itself a spatial qubit model, proving all the equalities.

Now take \(F_0,F_1\) as multiplication operators on \(L^2(\mathbb T;\mathbb C^2)\) with normalized Haar measure and integrate normalized matrix trace.
This trace is faithful on the generated algebra.
Both unitaries have trace zero.
A reduced alternating word of odd length has zero diagonal, and one of even positive length has diagonal entries \(z^h,z^{-h}\) for some nonzero integer \(h\).
Every such word has trace zero, which gives free independence because the centered part of each two-dimensional observable algebra is spanned by its generator.
Thus the model has the required symmetric Bernoulli joint law.
Standard cyclic trace completion gives the same norms for any realization of that law with faithful trace, since the moments of \(Q^*Q\) determine its spectral radius.
In the spatial tensor product the joint torus measure has full support, and the essential extremal values of the continuous fiber functions are their extrema.
This identifies the fixed model's norm and spectral edges with those already calculated.

## Bell correlations and a marginal term

For a full-correlation Bell operator
\[
 B=\sum_{\epsilon\in\{0,1\}^d}b_\epsilon\prod_{j=1}^d A_{j,\epsilon_j},
 \qquad b_\epsilon\in\mathbb R,
\]
multiplication on the right by \(\prod_j A_{j,0}\) gives the commuting unitary polynomial \(\sum_\epsilon b_\epsilon\prod_j T_j^{\epsilon_j}\).
The fiber norm maximum is consequently
\[
 \max_{z\in\mathbb T^d}\left|\sum_\epsilon b_\epsilon\prod_j z_j^{\epsilon_j}\right|.
\]
Indeed the fiber coordinate indexed by the all-zero bit string realizes the phase vector \(z\); other coordinates replace selected phases by their conjugates.
Negating both settings at one site negates \(B\), so its largest possible expectation equals its maximal norm.
This recovers the [Werner--Wolf formula, equation (23)](https://arxiv.org/pdf/quant-ph/0102024#page=7).
[Masanes](https://arxiv.org/abs/quant-ph/0512100) proves qubit attainment for extreme two-setting dichotomic correlations.
The present argument also covers repeated local words and matrix coefficients, which are operator-polynomial tests.

At two sites let \(S=A_0(B_0+B_1)+A_1(B_0-B_1)\) with products across the sites understood.
The phase polynomial is \(1+w+z(1-w)\), whose maximum modulus is \(\max_{|w|=1}(|1+w|+|1-w|)=2\sqrt2\).
The free-observable CHSH norm is the result of [Yin, Harrow, Horodecki, Marciniak and Rutkowski, Theorem 2](https://arxiv.org/pdf/1512.00223v3#page=4).
For the tilted expression \(S+\alpha A_0\), \(0\le\alpha<2\), the fixed Bernoulli model therefore has upper spectral edge \(\sqrt{8+2\alpha^2}\), by the known optimal quantum value in [Bamps and Pironio, Section II.A](https://arxiv.org/pdf/1504.06960#page=2).
Its local classical bound is \(2+\alpha\).
The marginal term here is included in the matrix-valued fiber optimization theorem.

## More settings and amenable word support

Allow \(m_j\) dichotomic settings at site \(j\), and let \(G=\prod_{j=1}^d(\mathbb Z_2^{*m_j})\).
A matrix-valued observable polynomial becomes \(b=\sum_g B_g g\in M_m(\mathbb C G)\) after imposing the involution and intersite commutation relations.
Suppose its group support \(\{g:B_g\ne0\}\) lies in an amenable subgroup \(H\le G\).
The tensor product of the left regular representations of the local groups then gives the maximal norm of \(b\) over spatial and commuting-site models.
For selfadjoint \(b\), it gives both optimal spectral edges.

Indeed, every commuting-site model defines a unitary representation \(\pi\) of \(G\).
Restrict it to \(H\), and use the discrete Følner condition to choose unit vectors \(\eta\in\ell^2(H)\) almost invariant under left translation by each element of the finite support of \(b\).
The compression of \((\lambda_H\otimes\pi)(b)\) to vectors of the form \(\eta\otimes\xi\), with the matrix coefficient factor understood, replaces \(\pi(g)\) by \(\langle\lambda_H(g)\eta,\eta\rangle\pi(g)\).
These compressions converge in norm to \(\pi(b)\) along increasingly invariant choices of \(\eta\).
On the \(h\)-th coordinate, conjugating by \(\pi(h)^{-1}\) identifies \(\lambda_H\otimes\pi\) with a multiple of \(\lambda_H\).
Thus the regular norm bounds every model, as do the two regular spectral edges in the selfadjoint case.
Finally \(\lambda_G\) restricted to \(H\) is a direct sum of regular \(H\)-representations by the right-coset decomposition.
Since \(\lambda_G\) is itself a spatial model whose local generators are freely independent symmetric Bernoulli observables, these bounds give the claimed equalities.

## Assessment history

### Decision two-setting-optimization

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:24 |
| status | proved |
| reason | The independent review verified the reduction of commuting models, the faithful free representation, the examples and the amenable subgroup extension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Commuting and tensor-product optima, qubit attainment and the fixed free model. |
| argument | [Argument](#argument) | Intertwining, fiber bounds, attainment and faithful free law. |
| argument | [Bell correlations and a marginal term](#bell-correlations-and-a-marginal-term) | Phase optimization, CHSH and the tilted corollary at its external input. |
| argument | [More settings and amenable word support](#more-settings-and-amenable-word-support) | Følner compressions, absorption and regular-model norm and edges. |
| review | [Independent review](../audits/reviews/Yin_R_F0388_v1.md#two-settings-and-matrix-coefficients) | Operator norms and both spectral edges for two local settings and the stated amenable subgroup extension. |

## Current assessment

[Selected decision](#decision-two-setting-optimization)
