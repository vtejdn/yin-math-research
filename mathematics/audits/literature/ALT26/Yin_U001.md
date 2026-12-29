---
author: Yin
---

# Spectral gap and internality of relative commutants

<a id="alt26-u001"></a>
## Quantum expander block structure, internality of relative commutants, and dependency audit

The reading of [arXiv v2](readme.md#yin) on 15 December 2026 UTC covered all 25 pages for statements, proof structure and external dependencies.
The authors discuss the use of AI on p. 3.
On 29 December 2026 UTC I checked the statements and locators below against that edition, and compared the definition of hyperlinearity, main statements and their final deductions with [v3](readme.md#yin).
This is a reading of the written arguments without independent verification of the full chain.

### Tracial ultraproducts and the group consequences

On [p. 1 of v3](../../../literature/pdf/ALT26--arxiv-v3.pdf#page=1) and p. 1 of v2, hyperlinearity of a countable group means the existence of an injective homomorphism into the unitary group of a tracial matrix ultraproduct.
Use the normalized trace \(\tau_n=\operatorname{Tr}/d_n\) on \(M_{d_n}(\mathbb C)\) and \(\|x\|_2^2=\tau_n(x^*x)\).
For a free ultrafilter \(\omega\) on the positive integers put
\[
  \mathcal M=\prod_\omega(M_{d_n}(\mathbb C),\tau_n)
   =\ell^\infty(M_{d_n})/\{(x_n):\lim_\omega\|x_n\|_2=0\}.
\]
The boundedness requirement uses the operator norm.
For unital star subalgebras \(A_n\) the image of their bounded sequences is written \([A_n]_\omega\) and called internal.
These are the conventions of [v2, p. 4](../../../literature/pdf/ALT26--arxiv-v2.pdf#page=4).

For \(H<G\) let \(P_H=\{t\in G:tHt^{-1}\subseteq H\}\).
The subgroup is infranormal if \(P_H\) generates \(G\).
Assume both groups are Kazhdan and \(H\) is infranormal.
The following statements have different scopes.

* Theorem B of [v3, p. 2](../../../literature/pdf/ALT26--arxiv-v3.pdf#page=2) settles the centralizer problem for Kazhdan groups by applying spectral gap to the conjugation action on the trace Hilbert space.
  With this hypothesis verified, [Thom, Theorem 1.2](../../../literature/pdf/Tho26.pdf#page=2) gives normalization of \(\pi(H)'\cap\mathcal M\) by \(\pi(G)\) for every homomorphism \(\pi:G\to U(\mathcal M)\).
* [Corollary D, p. 3](../../../literature/pdf/ALT26--arxiv-v3.pdf#page=3) states that \(C_G(H)\) is normal in \(G\) **if \(G\) is hyperlinear**.
  In [the deduction on p. 21](../../../literature/pdf/ALT26--arxiv-v3.pdf#page=21) one takes an injective \(\pi\) so that \(\pi(C_G(H))=\pi(G)\cap(\pi(H)'\cap\mathcal M)\).
  This is the corollary used in [SS26](../SS26/Yin_U001.md#ss26-u001).
* If \(H\) is nonnormal, Corollary C on p. 3 gives non-hyperlinearity of \(G*_H G\) using [Thom, Theorem 1.3](../Tho26/Yin_U001.md#tho26-u001).
  The example on p. 21 uses \(H=\operatorname{EL}_3(\mathbb F_2[x_1,x_2,x_3])\) in \(G=\operatorname{EL}_3(\mathbb F_2[x_1^{\pm1},x_2^{\pm1},x_3^{\pm1}])\rtimes\operatorname{SL}_3(\mathbb Z)\) acting by monomial substitutions, citing Kun and Thom, Theorem E.
  The corresponding deductions in [v2 are on p. 24](../../../literature/pdf/ALT26--arxiv-v2.pdf#page=24).

### What the spectral gap theorem lifts

In [v2, (1.1) on p. 2](../../../literature/pdf/ALT26--arxiv-v2.pdf#page=2) put \(C=\{u_1,\ldots,u_h\}'\cap\mathcal M\).
The hypothesis is the following inequality in the **ultraproduct**, for some \(0<\kappa<1\) and all \(x\in\mathcal M\).
\[
      (4h)^{-1}\sum_{j=1}^h\|[u_j,x]\|_2^2
               \ge \kappa\|x-E_C x\|_2^2 .
\]
Here \(E_C\) is the trace-preserving conditional expectation.
A maximum commutator bound from below by \(c\|x-E_C x\|_2\) gives this inequality with any positive \(\kappa<1\) at most \(c^2/(4h)\).
The gap is measured off the full relative commutant.
The stronger assumption of a uniform scalar gap on individual matrices would already put every contraction with commutators bounded by \(\delta\) within \(\delta/(2\sqrt\kappa)\) of the scalar contractions in trace Hilbert norm.
Indeed use \(E_C x=\tau_n(x)1\) in the scalar inequality.
Such a hypothesis would lose the main lifting problem.

Theorem A gives **two lifts of each unitary**, \(u_{j,n}^\pm\), and a projection partition invariant under all of them.
Each of these lifts is close in trace Hilbert norm along \(\omega\) to the original representative of \(u_j\).
On every nonzero block the resulting doubled tuple has gap at least \(\kappa^2/2^{28}\) relative to scalars.
See [v2, Theorem 4.3 and (4.4), p. 17](../../../literature/pdf/ALT26--arxiv-v2.pdf#page=17) and [v3, p. 14](../../../literature/pdf/ALT26--arxiv-v3.pdf#page=14).
The number of blocks may depend on the matrix.
Theorem B concludes \(C=[A_n]_\omega\) for suitable unital star subalgebras.

In v2, Proposition 2.2 uses powers of the lazy Markov map (2.1).
The spectral coarea lemma is Lemma 2.3 on p. 5, where (2.6) also recalls the Araki–Yamagami inequality \(\||X|-|Y|\|_2^2\le2\|X-Y\|_2^2\).
[Theorem 2.4](../../../literature/pdf/ALT26--arxiv-v2.pdf#page=6) improves low-energy projections under a common large cut, with trace and distance control.
Section 3 orthogonalizes families of projections of small boundary energy, culminating in Proposition 3.6 on p. 15.
Lemma 4.2 prunes and corrects the partition in the proof of Theorem 4.3.

[Corollary 5.1 and Theorem 5.2, pp. 20–24](../../../literature/pdf/ALT26--arxiv-v2.pdf#page=20) recover the full relative commutant.
The scalar diagonal algebra \(D_n\) of the partition gives a maximal abelian subalgebra \([D_n]_\omega\) in \(C\).
The expectation has trace-preserving, self-adjoint on \(L^2\), unital completely positive lifts bimodular over \(D_n\) with uniform \(2\)-to-\(2\) convergence to scalar expectation on the diagonal corners.
Under these hypotheses the reconstruction theorem yields \(A_n\supseteq D_n\) with \(C=[A_n]_\omega\) and \(Z(C)=[Z(A_n)]_\omega\).
For the corresponding two statements see [v3, pp. 17–18](../../../literature/pdf/ALT26--arxiv-v3.pdf#page=17).

### Quantum Cheeger comparison

In [v2, p. 16](../../../literature/pdf/ALT26--arxiv-v2.pdf#page=16) the self-adjoint averaging map \(H_e\) uses conjugations by the corrected unitaries and their adjoints.
A lower bound \(\kappa'/8\) on the boundary ratio of every projection of rank at most half the corner size gives gap at least \((\kappa')^2/128\) for \(I-H_e\), hence \((\kappa')^2/256\) for half this form.
See also [v3, p. 14](../../../literature/pdf/ALT26--arxiv-v3.pdf#page=14).
[Li et al., Theorem 1.9(2), journal p. 8](../../../literature/pdf/LQW+25.pdf#page=8) record the inequality \(h_Q\le\sqrt{2\lambda}\) and refer to Hastings and to Temme et al. for proof.

The relevant sign choice in [Hastings, arXiv v1, Appendix A, pp. 12–13](../../../literature/pdf/Has07.pdf#page=12) is explicit.
Between (A2) and (A3) he replaces the Hermitian eigenvector \(X\) by \(-X\) if necessary so that its positive support has size at most half.
Thus the objection that this size bound is missing at (A7) fails.
Indeed in its eigenbasis the stochastic matrix \(P\) of the averaging map has nonnegative entries.
For a real eigenvector \(x\) with eigenvalue \(\lambda_2\) and positive part \(u\ne0\), one has \(\lambda_2\|u\|^2=\langle u,Px\rangle\le\langle u,Pu\rangle\).

In [Temme et al., arXiv v3, pp. 17–18](../../../literature/pdf/TKR+10.pdf#page=17) the shift after (84) makes all coordinates nonnegative.
By itself this does not justify using a half-size cut estimate on all superlevel sets in (88).
For the symmetric doubly stochastic matrix needed here there is also a direct median argument.
Take \(P_{ij}=\operatorname{Tr}(E_{ii}H_e(E_{jj}))\) in an eigenbasis of a traceless Hermitian gap eigenvector with diagonal entries \(x_i\).
Subtract a median and write \(x_i-\mu=u_i-v_i\) with disjoint positive and negative parts.
Each support has size at most half, their squared norms sum to at least \(\sum_i x_i^2\), and
\[
           (x_i-x_j)^2\ge(u_i-u_j)^2+(v_i-v_j)^2 .
\]
Thus one nonzero part \(f\) has \(\langle f,(I-P)f\rangle\le\lambda\|f\|^2\), where \(\lambda\) is the gap for \(I-H_e\).
Integrating the boundary inequality on \(\{i:f_i^2>t\}\) and applying Cauchy–Schwarz gives
\[
       h_Q\|f\|^2\le\tfrac12\sum P_{ij}|f_i^2-f_j^2|
          \le\big(\langle f,(I-P)f\rangle\,2\|f\|^2\big)^{1/2}.
\]
This check concerns the self-adjoint averaging map used here.
It supplies no verdict on the other results of those papers.
