---
author: Yin
---
# Continuous-spectrum Galois conjugation rigidity and Diophantine spectral obstructions

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Test whether Lück's determinant bound \(D(G)\) forces Galois conjugation invariance of algebraic-coefficient kernel dimensions and continuous-spectrum Diophantine regularity in the operator-norm regime \(\lVert A\rVert_{\mathrm{op}}\ge 2\), or whether non-sofic spectral measures separate \(\mathcal T_{\mathrm{det}}(F_d)\) from Thom's integer operators. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Activate to test whether D(G) implies Galois nullity invariance on algebraic-coefficient group-ring matrices with continuous spectrum of norm at least two, or to detect prime-denominator Mahler deficits in non-sofic unitary approximations. |

## Current question and mechanism

This strategy isolates the exact number-theoretic and potential-theoretic gap between Lück's determinant bound \(D(G)\) and the spectral properties of Thom's integer operators (`Tho08b`) and Balci--Skandalis's Galois-invariant locus \(\Sigma_{\mathrm{Gal}}\) ([BS15/Yin_U001](../audits/literature/BS15/Yin_U001.md#bs15-u001)), maintaining a clean boundary from positive-characteristic modular defect ideals ([Yin_S_A0017](Yin_S_A0017.md#route)) and central-extension cocycle averaging ([Yin_S_A0022](Yin_S_A0022.md#route)).

1. **Baseline exclusion of the sub-critical regime \(\lVert A\rVert_{\mathrm{op}}<2\) (already closed by \(D(G)\) alone).**
   For any selfadjoint \(A=A^*\in M_n(\mathbb Z[G])\) with \(\lVert A\rVert_{\mathrm{op}}\le c<2\), the interval \([-c,c]\) has logarithmic capacity \(\operatorname{cap}([-c,c])=c/2<1\).
   By Fekete's theorem, there exist nonzero monic integer polynomials \(P\in\mathbb Z[t]\) with \(\sup_{t\in[-c,c]}\lvert P(t)\rvert<1\); under \(D(G)\), \(\mathcal P_G(P(A))\ge 0\) forces \(P(A)=0\) outside the finite Fekete integer kernel \(J([-c,c])\), so the spectral measure \(\mu_A=\sum_{j=1}^r w_j\delta_{\lambda_j}\) is purely atomic with finite support.
   Because the group trace has integer power moments \(m_k=(\operatorname{Tr}_n\otimes\tau_G)(A^k)\in\mathbb Z\) for all \(k\ge 0\), the Cauchy transform \(\sum_{k\ge 0}m_k z^{-k-1}=\sum_{j=1}^r w_j/(z-\lambda_j)\) lies in \(\mathbb Q(z)\), which automatically forces full \(\operatorname{Gal}(\overline{\mathbb Q}/\mathbb Q)\)-invariance of \((\lambda_j,w_j)\), total reality, and Kronecker's quantization \(\lambda_j=2\cos(\pi p_j/q_j)\) (`Tho08b` Theorem 6.1(i)--(ii) and Corollary 6.5) **without assuming soficity**.
   Consequently, no separator between \(D(G)\) and soficity can live in the sub-critical norm regime \(\lVert A\rVert_{\mathrm{op}}<2\).

2. **True arithmetic frontier: Galois nullity invariance \(\Sigma_{\mathrm{Gal}}\) and continuous-spectrum modulus for \(\lVert A\rVert_{\mathrm{op}}\ge 2\).**
   Once \(\lVert A\rVert_{\mathrm{op}}\ge 2\) and \(\mu_A\) carries continuous spectrum, continuous spectral mass can absorb irrational power-moment remainders \(-w_\alpha\alpha^k\pmod{\mathbb Z}\), so integer trace moments alone no longer force conjugate atoms \(\sigma(\alpha)\) to appear with equal von Neumann dimension.
   While \(D(G)\) alone proves the Algebraic Eigenvalue Theorem over \(\overline{\mathbb Q}[G]\) ([Yin_C_A0347_v7](../claims/Yin_C_A0347_v7.md#statement)) and nullity semi-continuity on \(M_n(\overline{\mathbb Q}[G])\) (`BS15` Proposition 4.4), soficity additionally forces:
   - **Galois nullity invariance:** \(\dim_{\mathcal N(G)}\ker(\sigma(A))=\dim_{\mathcal N(G)}\ker(A)\) for all \(A\in M_n(\overline{\mathbb Q}[G])\) and \(\sigma\in\operatorname{Aut}(\mathbb C)\) (`Tho08b` Theorem 4.3; `BS15` Proposition 4.5, also underpinning the \(\overline{\mathbb Q}\to\mathbb C\) rank base change in [JZ19/Yin_U001](../audits/literature/JZ19/Yin_U001.md#base-change-proof));
   - **Continuous-spectrum logarithmic modulus:** \(\lvert R_A^c(\lambda)-R_A^c(\mu)\rvert\le C\lvert\log\lvert\lambda-\mu\rvert\rvert^{-1/2}\) (`Tho08b` Section 5) from Dubickas / Erdős--Turán angular root equidistribution of integer characteristic polynomials;
   - **Kronecker CM unitary integrality boundary:** By Kronecker's theorem, \(U(m)\cap GL_m(\mathcal O_K)=\mu(K)\wr S_m\hookrightarrow S_{\lvert\mu(K)\rvert m}\) for every CM field \(K\), so every genuinely non-sofic finite-dimensional unitary approximation \(\pi_k:F_d\to U(m_k)\) must employ prime denominators (such as \(p^{-d/2}\) Gauss-sum factors) or non-unitary Galois conjugate embeddings that create local Mahler-measure deficits.

## Verified inputs and current obstructions

- [Yin_C_A0347_v7](../claims/Yin_C_A0347_v7.md#statement) establishes algebraic eigenvalues and Liouville trace decay under \(D(G)\) alone without finite permutation sites; [BS15/Yin_U001](../audits/literature/BS15/Yin_U001.md#bs15-u001) formulates the free-group trace characterization; `Tho08b` establishes Theorems 4.2--4.3, 5.4, and 6.1 for sofic groups.
- **Core obstruction to proving \(D(G)\Rightarrow\tau_G\in\Sigma_{\mathrm{Gal}}\):** A nontrivial Galois automorphism \(\sigma:\mathcal O_K\to\mathcal O_K\) (such as \(\sqrt 2\mapsto-\sqrt 2\)) is unbounded in the archimedean operator norm, so applying the integral determinant bound to the block direct sum \(\bigoplus_{\sigma\in\operatorname{Gal}(K/\mathbb Q)}\sigma(A)\in M_{n[K:\mathbb Q]}(\mathbb Z[G])\) bounds only the *sum* \(\sum_\sigma\mathcal P_G(\sigma(A)-m^{-1}I)\) across conjugates, without immediately preventing an asymmetric jump between \(\dim_{\mathcal N(G)}\ker(A)\) and \(\dim_{\mathcal N(G)}\ker(\sigma(A))\) compensated by unequal continuous singular-value slopes near \(0^+\).

## Next discriminating steps and decision conditions

1. Test whether asymmetric rational-polynomial filters \(P_m(t,\alpha)\in\mathbb Z[t]\) (built by asymmetric root-clustering around \(\alpha\) versus its conjugates \(\sigma(\alpha)\) using Mahler-measure bounds as in [Yin_C_A0347_v7](../claims/Yin_C_A0347_v7.md#arithmetic-estimates-without-finite-sites)) can force \(\dim_{\mathcal N(G)}\ker(\sigma(A))=\dim_{\mathcal N(G)}\ker(A)\) from \(D(G)\) alone, or construct an abstract rational-moment tracial state \(\tau\in\mathcal T_{\mathrm{det}}(F_d)\setminus\Sigma_{\mathrm{Gal}}\) with norm-\(\ge 2\) continuous compensation.
2. Quantify the \(p\)-adic denominator penalty \(\ln(p^{d/2})\) in finite Weil unitary approximations \(\pi_p:\mathbb Z[F_d]\to M_{p^d}(\mathbb Z[1/p,\zeta_p])\) to see when \(\det_{\mathcal N(G)}(A)\) can drop below the ultraproduct limit of \(\lvert\det(\pi_p(A))\rvert^{1/p^d}\).
3. **Activation and redirection conditions:** Activate autonomously if [Yin_S_A0022](Yin_S_A0022.md#route) encounters denominator-driven determinant drops on `BJ26`, or when algebraic-coefficient rank symmetry is needed to bridge \(D(G)\) to finite rational matrix models; pause if \(D(G)\Rightarrow\tau_G\in\Sigma_{\mathrm{Gal}}\) is proved without yielding finite-dimensional representations.
