---
author: Yin
---

<a id="ckmyz26-u001"></a>
# CKMYZ26: the second eigenvalue moment controls the potential deficit

<a id="second-moment-criterion"></a>
## Criterion and inspected scope

The inspected edition is [arXiv:2611.12785v1](https://arxiv.org/pdf/2611.12785v1), dated 9 November 2026.
The selected reading covers Lemma 2.8, Proposition 2.12, Theorem 3.1, Remark 3.2, Theorem 3.3 and its proof, and the concluding use of Proposition 3.7 in the proof of Theorem 1.1.
For comparison with the repository arguments, it also covers the word-chain construction in Lemma 2.13, the statements and application interfaces of Theorem 3.4, Proposition 3.5 and Lemma 3.6, and the coefficient geometry, projected-column covariance estimate and triangular reduction displayed in Sections 4.1–4.4.
The comparison identifies proof mechanisms and quantifiers, with the complete auxiliary-ensemble singular-value estimates taken as source inputs.

For random \(B_n\in M_{d_n}(\mathbb C)\), the source uses
\[
 b(B_n):=\frac1{d_n}\sum_{j=1}^{d_n}|\lambda_j(B_n)|^2,\qquad
 b(B):=\int_{\mathbb C}|z|^2\,d\mu_B(z).
\]
Under convergence in probability of all tracial star moments, \(\mathbb P(\|B_n\|>R_0)\to0\) for some fixed \(R_0\), and \(\sup_n\mathbb E\|B_n\|^p<\infty\) for some \(p>2\), Theorem 3.1 equates convergence \(\mathbb E b(B_n)\to b(B)\), expected local \(L^1\) convergence of logarithmic potentials, and weak Brown-measure convergence in probability.
The quantities are eigenvalue moments.

<a id="potential-deficit"></a>
## Exact error formula

Put \(U_n(z):=d_n^{-1}\log|\det(B_n-zI)|\) and \(U(z):=\log\Delta(B-z)\).
For \(R>\max(R_0,\|B\|)\), the disk identity gives equations (3.4)–(3.5) on PDF p. 15,
\[
 \mathbb E\int_{D_R}|U_n-U|\,d^2z
 =2\mathbb E\int_{D_R}(U_n-U)_+\,d^2z
 +\frac\pi2\bigl(b(B)-\mathbb E b(B_n)+t_{n,R}\bigr).
\]
Here \(0\le t_{n,R}\le\mathbb E[\|B_n\|^2{\bf1}_{\{\|B_n\|>R\}}]\to0\), while regularization controls the positive part.
Remark 3.2 consequently gives
\[
 \limsup_n\mathbb E\int_K|U_n-U|\,d^2z
 \le\frac\pi2\bigl(b(B)-\liminf_n\mathbb E b(B_n)\bigr)
\]
for every compact \(K\).

Theorem 3.3 transfers second-moment convergence from positive imaginary Gaussian rotations to the original GUE inputs.
The proof of Theorem 1.1 invokes Theorem 3.1 at this endpoint on PDF p. 21.
The complete auxiliary estimates and the remaining support and regularity proofs were outside this reading.

<a id="repository-disk-comparison"></a>
## Comparison with the repository disk criterion

The repository's [D9 disk calculation](../../../drafts/Yin_D_F0009.md#disk-moment) concerns the general fixed-law finite-second-moment Wigner model and uses
\[
 m_{n,R}:=\int\min(|\lambda|^2,R^2)\,d\mu_{B_n}(\lambda),
 \qquad
 q_{n,R}:=\int\log^+(|\lambda|/R)\,d\mu_{B_n}(\lambda).
\]
The source's Lemma 2.8 defines
\[
 T_R(\mu_{B_n})
 :=\int_{|\lambda|>R}
 \bigl(|\lambda|^2-R^2-2R^2\log(|\lambda|/R)\bigr)\,d\mu_{B_n}(\lambda).
\]
Expanding these definitions gives the exact correspondence
\[
 b(B_n)-T_R(\mu_{B_n})=m_{n,R}+2R^2q_{n,R}.
\]
Whenever the source expectation hypotheses hold, substitution in (3.5) gives precisely the expectation of D9's finite-\(n\) identity
\[
 \int_{D_R}|U_n-U|\,d^2z
 =2\int_{D_R}(U_n-U)_+\,d^2z
   +\frac{\pi}{2}(b(B)-m_{n,R})-\pi R^2q_{n,R}.
\]
The common mechanism is the disk integral of the logarithmic kernel and positive-part control from regularization.
The source controls the ordinary second moment in expectation through its norm-tail hypotheses.
D9 uses a bounded cutoff and a pathwise control event suited to its broader model.
Its [remaining lower bound](../../../drafts/Yin_D_F0009.md#wigner-lower-bound) is still an unproved summability estimate for arbitrary Wigner polynomials.

<a id="repository-gue-comparison"></a>
## Comparison with the adopted GUE argument

The repository's completed GUE proof is [C186v1](../../../claims/Yin_C_F0186_v1.md#argument), strengthened in [C186v3](../../../claims/Yin_C_F0186_v3.md#argument).
Both that proof and CKMYZ26 use a fixed word-chain Schur linearization, Hermitization, a polynomial least-singular-value floor and control of the number of small singular values.
The signs in the root row and column of their word-chain constructions differ by a scalar block conjugation, giving the same Schur complement and auxiliary block structure.

The repository [compresses an approximate kernel](../../../claims/Yin_C_F0186_v1.md#compression), repairs a fixed-dimensional quadratic system using a real polynomial distance inequality, lifts the repair within Hermitian inputs, and [bounds the Gaussian tube around the determinant zero set](../../../claims/Yin_C_F0186_v3.md#tube-without-floor).
These estimates act on the original GUE tuple.
Its intermediate singular-value count uses CGP22 resolvent comparison and SS15 Puiseux regularity.
The [affine concentration and moving-cutoff estimates](../../../claims/Yin_C_F0186_v3.md#summable-small-mass) produce summable marginal errors, and the [planar passage](../../../claims/Yin_C_F0186_v3.md#brown-as) gives almost-sure weak convergence under every cross-size coupling.

CKMYZ26 instead treats the fixed positive-\(y\) rotation
\[
 Z_n(iy)=\cosh(y)G_n+i\sinh(y)H_n
 \ \stackrel{\rm law}{=}\
 G'_n+\sqrt2\sinh(y)C_n.
\]
Conditioning on \(G'_n\) gives tensorized Ginibre pencils with structured means.
Sections 4.1–4.4 use irreducible coefficient geometry, nets in coefficient subspaces, the covariance of a projected independent block column, and a composition series for the general coefficient tuple.
Theorem 3.4 has the form
\[
 \mathbb P\{s_{\min}(I+\textstyle\sum_jR_j\otimes(C_j+D_j))\le t\}
 \le C\bigl(n^a t^{2/m}+e^{-cn}\bigr)
\]
for bounded means \(D_j\).
Lemma 3.6 uses Banna–Mai estimates for the small-singular-value count.
Proposition 3.7 gives convergence in the positive-\(y\) ensemble, and Theorem 3.3 transfers only its expected Brown second moment to \(y=0\), where Theorem 3.1 gives the weak convergence in probability stated in Theorem 1.1.

Thus the general disk criterion in D9 and the source criterion have the same potential-deficit identity, while the adopted complete GUE proof uses different small-value estimates and a different final convergence argument.
The Gaussian rotation transfer supplies a step specific to the source's GUE setting.
The repository comparison is ordinary source reading and mathematical inspection of the cited current arguments, with their existing review relationships retained at their responsible homes.

The [fourth-moment Wigner transfer investigation](../../../ledger/Yin_L_F0068_v1.md) retains the local convexity and integrability tests, the fixed-noise conditional application of Theorem 3.4, and the unresolved zero-noise boundary estimate.
These are repository deductions and applicability limits, rather than additional results asserted by CKMYZ26.

<a id="v2-main-results"></a>
## ArXiv v2 main results and edition differences (25 November 2026)

The retained v2 edition is [arXiv:2611.12785v2](https://arxiv.org/abs/2611.12785v2), revised 25 November 2026, 85 pages, saved locally as [CKMYZ26--arxiv-v2.pdf](../../../literature/pdf/CKMYZ26--arxiv-v2.pdf) with [searchable contents](../../../literature/contents/CKMYZ26--arxiv-v2.md); printed and one-based PDF page numbers agree throughout.
This targeted reading inspected Section 1 (pp. 3–8), Section 2.1 (p. 9), Theorem 5.2 (p. 43), Lemma 5.8 (p. 48), Example 6.8 (p. 67), and the references (p. 85) at statement and structure depth; the proofs of Sections 3.4, 5–7, and Appendix A were not independently audited.

All main theorems in Section 1.1 concern a fixed scalar noncommutative polynomial \(P\) with complex coefficients evaluated on independent normalized GUE matrices \(G^{(n)}=(G_1^{(n)},\ldots,G_k^{(n)})\) and on a free standard semicircular family \(s=(s_1,\ldots,s_k)\), setting \(A_n:=P(G^{(n)})\) and \(A:=P(s)\) (and equivalently \(*\)-polynomials in independent complex Ginibre matrices and free standard circular variables, Section 2.1):

- Theorem 1.1 (p. 4) strengthens v1's weak convergence in probability to almost-sure weak convergence \(\mu_{A_n}\to\mu_A\) and almost-sure local \(L^1(\mathbb C)\) convergence \(U_{A_n}\to U_A\), together with \(\mathbb E\int_K |U_{A_n}-U_A|\,d^2z\to 0\), almost-sure second-moment convergence \(b(A_n)\to b(A)\), and deviation bounds \(\mathbb P\{\|U_{A_n}-U_A\|_{L^1(K)}>t\}+\mathbb P\{|b(A_n)-b(A)|>t\}=O_{P,K,t,q}(n^{-q})\) for all \(t,q>0\) and arbitrary cross-size couplings (proved in Section 3.4 via a Cartan-type estimate on the holomorphic rotation; the second-moment criterion of Section 3.1 remains as an independent short route to convergence in probability and in mean).
- Theorem 1.2 (p. 5) proves almost-sure Hausdorff convergence \(d_H(\operatorname{spec} A_n,\operatorname{spec} A)\to 0\) and spectral-radius convergence \(r(A_n)\to r(A)\), with \(O_{P,\epsilon,q}(n^{-q})\) Hausdorff deviation bounds and exponential spectral-outlier bounds (Section 6.3).
- Theorem 1.3 (p. 5) proves the purely operator-theoretic identity \(\operatorname{supp}\mu_{P(s)}=\operatorname{spec} P(s)\) for every scalar noncommutative polynomial \(P\) in free standard semicircular variables (proved via Theorem 5.2, p. 43, showing that harmonicity of the logarithmic potential of an irreducible holomorphic linear pencil \(I+\sum_j A_j(z)\otimes s_j\) forces invertibility under the no-intertwiner condition, combined with elliptic reduction in Section 6; Example 6.8, p. 67, shows this equality fails for general elements of \(C^*(s_1,s_2)\)).
- Theorem 1.5 (pp. 5–6) and Section 7 (pp. 69–73) construct an algorithm computing the regularized logarithmic potential \(U_\eta(z):=\tfrac12(\operatorname{Tr}\otimes\tau)\log(L_z^*L_z+\eta^2 I)\) and regularized density \(\rho_\eta(z):=(2\pi)^{-1}\nabla_z^2 U_\eta(z)\) of \(P(s)\) through an affine linearization pencil \(L_z\), using a convergent matrix iteration for the hermitized Dyson equation, the explicit regularized determinant identity in Lemma 5.8 (p. 48, eqs. (5.15)–(5.17); Section 1.2, p. 7, notes that this identity also appears in Kar26 Theorem 3.1 and Yin26 v1 eq. (2.8)), and two linear systems for \(\rho_\eta(z)\).

For manuscript-citation scope, Theorems 1.1–1.3 are stated for scalar noncommutative polynomials \(P\) rather than arbitrary matrix-valued affine pencils \(T=a_0+\sum_j a_j\otimes s_j\), whereas Theorem 5.2, Lemma 5.8, and Theorem 1.5 operate on affine pencils arising from linearization (and Theorem 1.5 permits any admissible pencil satisfying (7.1)–(7.2)).

<a id="v2-support-spectrum-interfaces"></a>
## ArXiv v2 support-equals-spectrum interfaces (Sections 2.2, 5, and 6)

A further targeted reading of [arXiv:2611.12785v2](https://arxiv.org/abs/2611.12785v2) inspected the exact statements and proofs of Proposition 2.8 (p. 13), Lemma 2.10, Proposition 2.11, and Lemma 2.12 (p. 14), Lemma 5.3, Lemma 5.4, Remark 5.5, and Lemma 5.6 (pp. 43–46), Lemma 5.24 (p. 63), Lemma 6.1, Corollary 6.2, Lemma 6.3, Lemma 6.4, Theorem 6.5, Lemma 6.6, Proposition 6.7, and the proof of Theorem 1.3 (pp. 63–67), together with the statements of Theorem 5.2 (p. 43) and Lemma 5.9 (p. 49).
The proofs of Lemma 5.9 (pp. 49–50) and the internal Sections 5.2–5.6 machinery establishing Theorem 5.2 (Propositions 5.10, 5.13, 5.19, 5.20, 5.23 and Lemmas 5.21–5.22, pp. 46–63) were not independently audited.

The inspected Section 2.2, 5.1, 5.6, and 6 statements operate in an arbitrary finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state and normalized matrix trace \(\tau_m=m^{-1}(\operatorname{Tr}\otimes\tau)\) on \(M_m(\mathcal M)\):

- Proposition 2.8 (p. 13) states multiplicativity, similarity invariance, and the upper block-triangular formula \(\log\Delta_m(T)=\sum_\ell (m_\ell/m)\log\Delta_{m_\ell}(T_\ell)\) for the Fuglede–Kadison determinant, together with the rational push-forward identity \(\mu_{f(B)}=f_*\mu_B\) and \(\operatorname{supp}\mu_{f(B)}=f(\operatorname{supp}\mu_B)\) for any rational function \(f\) with no poles on \(\operatorname{spec}B\).
- Lemma 2.10, Proposition 2.11, and Lemma 2.12 (p. 14) establish subharmonicity of \(w\mapsto\log\Delta_\tau(D(w))\) and \(w\mapsto b(B(w))\) for norm-holomorphic operator families, real-orthogonal invariance of the joint \(*\)-distribution of a jointly free standard semicircular pair \((s,t)\), and convexity in \(\operatorname{Im}w\) of finite subharmonic functions on a horizontal strip that depend only on \(\operatorname{Im}w\).
- Theorem 5.2 (p. 43) concerns any holomorphic coefficient tuple \(A_1,\dots,A_k:\Omega\to M_m(\mathbb C)\) on a connected domain \(\Omega\subset\mathbb C\) that is nonzero and irreducible at every \(z\in\Omega\), with normalized semicircular pencil \(T(z)=I_m+\sum_{j=1}^k A_j(z)\otimes s_j\) and potential \(V(z)=\log\Delta_m(T(z))\): if \(D\subset\Omega\) is a connected open set on which \(V\) is harmonic and the no-intertwiner condition \(\{H\in M_m(\mathbb C):A_j(z)H=HA_j(z)^*\text{ for all }j\}=\{0\}\) holds, and if \(T(z_*)\) is invertible for some \(z_*\in\Omega\), then \(T(z)\) is invertible throughout \(D\).
- Lemma 5.4 (pp. 43–45) applies to any rational coefficient tuple \(A_j(z)\in M_m(\mathbb C(z))\) and fixed bounded inputs \(a_j\in\mathcal M\), producing a finite exceptional set \(\Lambda\subset\mathbb C\) such that on every simply connected domain \(\Omega\subset\mathbb C\setminus\Lambda\) a holomorphic \(S:\Omega\to\operatorname{GL}_m(\mathbb C)\) puts all \(A_j(z)\) into upper block-triangular form with holomorphic irreducible diagonal blocks \(A^{(\ell)}(z)\) (each either nonzero everywhere on \(\Omega\) or identically zero with \(m_\ell=1\)), yielding \(V=\sum_\ell (m_\ell/m)\log\Delta_{m_\ell}(T_\ell)\) and invertibility of \(T\) iff every \(T_\ell\) is invertible; note that the first line of the source proof writes \(F=\mathbb C(z)\) where the algebraic closure \(\overline{\mathbb C(z)}\) is needed to invoke Burnside's theorem (Lemma 5.3) before passing to the finite extension \(K=\mathbb C(z)(\theta)\).
- Lemma 5.6 (pp. 45–46) uses Procesi's invariant theorem to show that an irreducible holomorphic tuple on a connected domain \(\Omega\) with locally constant word traces is pointwise simultaneously similar throughout \(\Omega\), so invertibility of \(I_m+\sum_j A_j(z)\otimes a_j\) is constant on \(\Omega\); Lemma 5.24 (p. 63) deduces that the intertwiner locus \(\{z\in\Omega:\exists H\neq0,\;A_j(z)H=HA_j(z)^*\text{ for all }j\}\) is closed in \(\Omega\) and has empty interior unless the tuple is pointwise simultaneously similar to a single fixed tuple throughout \(\Omega\).
- Lemma 5.9 (p. 49) states the uniform lower bound \(V=\log\Delta_m(I_m+\sum_{j=1}^k A_j\otimes s_j)\ge -\log(1+\sqrt m)-\tfrac12>-\infty\) for every coefficient tuple \(A_1,\dots,A_k\in M_m(\mathbb C)\), without irreducibility or flatness assumptions.
- Section 6 (pp. 63–67) defines the free elliptic family \(e_j(\rho)=a_\rho s_j+ib_\rho t_j\) (\(a_\rho=\sqrt{(1+\rho)/2}\), \(b_\rho=\sqrt{(1-\rho)/2}\), \(0\le\rho\le1\)) and uses Lemma 6.1 (doubling into a semicircular pencil satisfying the no-intertwiner condition whenever \(0\le\rho<1\) and the block is nonzero irreducible), Lemma 6.3 (every isolated spectral point in a faithful finite tracial von Neumann algebra lies in \(\operatorname{supp}\mu_B\)), and Lemma 6.6 (subharmonicity of \(M_\ell(w)=(\int |z|^{2\ell}\,d\mu_{B(w)}(z))^{1/(2\ell)}\uparrow r_B(B(w))\)) to prove \(\operatorname{spec}P(e)=\operatorname{supp}\mu_{P(e)}\) for \(0\le\rho<1\) (Theorem 6.5), \(\partial\operatorname{spec}P(s)\subseteq\operatorname{supp}\mu_{P(s)}\) (Proposition 6.7), and \(\operatorname{spec}P(s)=\operatorname{supp}\mu_{P(s)}\) (Theorem 1.3).

None of Proposition 2.8, Lemmas 2.10–2.12, Theorem 5.2, Lemmas 5.4, 5.6, 5.9, 5.24, or Lemmas 6.1, 6.3, 6.6 relies on the scalar-polynomial restriction of Theorem 1.3; their conditional deduction of \(\operatorname{supp}\mu_T=\operatorname{spec}T\) for arbitrary matrix-valued affine elliptic and semicircular pencils is fixed separately as a project Claim.

