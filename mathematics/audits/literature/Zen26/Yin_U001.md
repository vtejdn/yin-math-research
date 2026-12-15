---
author: Yin
---
# Zeng: torsion-free non-hyperlinear split extension and twisted crossed-product QWEP permanence

<a id="zen26-u001"></a>
## Torsion-free Kazhdan infranormal pair, split permutational wreath extension, and QWEP permanence

The inspected edition is [arXiv:2610.03424v2](readme.md#yin) (2 November 2026, 20 pages), read across all 20 pages on 15 December 2026 UTC at full statement, proof-mechanism, and dependency depth (not yet an independent full-chain proof review).
Page 19 carries an explicit AI-assistance disclosure for OpenAI's GPT-5.4 Pro during literature discussion and writing.

### Section 3: Explicit finitely generated torsion-free non-hyperlinear groups (pp. 4--6)

`Zen26` Section 3 replaces the characteristic-\(p\) polynomial ring of `KT26` Theorem E by the integral Laurent polynomial ring \(R=\mathbb Z[x_1^{\pm 1},x_2^{\pm 1},x_3^{\pm 1}]\) and subring \(R_+=\mathbb Z[x_1,x_2,x_3]\), forming \(\Gamma=\operatorname{EL}_3(R)\rtimes\operatorname{SL}_3(\mathbb Z)\) (where \(A=(a_{ij})\in\operatorname{SL}_3(\mathbb Z)\) acts by monomial automorphisms \(x_j\mapsto\prod_{i=1}^3 x_i^{a_{ij}}\)) and \(H=\operatorname{EL}_3(R_+)<\Gamma\).
Evaluating at \((x_1,x_2,x_3)=(1,1,1)\) and reducing modulo \(3\) gives a surjective group homomorphism \(\Phi:\Gamma\rightarrow\operatorname{SL}_3(\mathbb F_3)\times\operatorname{SL}_3(\mathbb F_3)\), \((M(x),A)\mapsto(M(1)\bmod 3,\,A\bmod 3)\); put \(\Gamma_0=\ker\Phi\) and \(H_0=H\cap\Gamma_0\) (finite-index normal subgroups of \(\Gamma\) and \(H\), respectively).

1. **Torsion-free Kazhdan infranormal nonnormal pair (Propositions 3.1--3.3, pp. 4--5):**
   - By `EJZ10` Theorem 1.1 and finite-index/semidirect-product permanence of Kazhdan's Property (T) (`BHV08` Theorems 1.7.1 and 1.4.5 and `EJZ10` Corollary 1.2), both \(\Gamma_0\) and \(H_0\) are finitely generated Kazhdan groups (`Proposition 3.2`).
   - By Minskii's congruence torsion-freeness argument (`Proposition 3.1`: if \((I+3X)^p=I\) for a prime \(p\) over the UFD \(R\), \(3\)-adic valuation of binomial terms rules out both \(p\ne 3\) and \(p=3\)), both \(\ker(\operatorname{EL}_3(R)\rightarrow\operatorname{SL}_3(\mathbb F_3))\) and \(\ker(\operatorname{SL}_3(\mathbb Z)\rightarrow\operatorname{SL}_3(\mathbb F_3))\) are torsion-free, so \(\Gamma_0\) and \(H_0\) are **torsion-free**.
   - Using unimodular matrices \(A\in\ker(\operatorname{SL}_3(\mathbb Z)\rightarrow\operatorname{SL}_3(\mathbb F_3))\) with nonnegative entries (which map \(R_+\) into \(R_+\), hence satisfy \(A H_0 A^{-1}\le H_0\)) together with elementary conjugates shifting negative monomial exponents into \(R_+\) (`Proposition 3.3`, adapting `KT26` Theorem E modulo \(3\)), the compression semigroup \(P_{H_0}=\{t\in\Gamma_0 : tH_0 t^{-1}\le H_0\}\) generates \(\Gamma_0\), while \(E_{12}(3x_1^{-1})\in\Gamma_0\) fails to normalize \(H_0\) (and \(H_0\) has infinite index in \(\Gamma_0\)).
2. **Ten-line proof of non-hyperlinearity for the split permutational wreath extension (Proposition 3.4, p. 5):**
   Form the split extension
   \[
      E=\Biggl(\bigoplus_{\Gamma_0/H_0}\mathbb Z\Biggr)\rtimes\Gamma_0,
   \]
   where \(\Gamma_0\) permutes the coordinates indexed by left cosets \(\Gamma_0/H_0\) by left translation; let \(a\in\bigoplus_{\Gamma_0/H_0}\mathbb Z\) be the generator of the base coset \(eH_0\).
   Because \(H_0\) stabilizes \(eH_0\), \(a\) commutes with \(H_0\), and \(E\) is finitely generated (by finite generating sets of \(\Gamma_0\) together with \(a\)) and torsion-free (as an extension of torsion-free groups).
   Choose \(t\in\Gamma_0\) and \(r\in H_0\) with \(r\notin tH_0 t^{-1}\) (valid since \(t^{-1}H_0 t\not\ge H_0\) when \(t^{-1}\notin N_{\Gamma_0}(H_0)\), or choose \(g\in\Gamma_0\setminus P_{H_0}^{-1}\) so \(gH_0\ne eH_0\) is moved by some \(r\in H_0\): explicitly, pick \(t\in\Gamma_0\) and \(r\in H_0\) such that \(rtH_0\ne tH_0\), i.e. \(t^{-1}rt\notin H_0\)).
   Then in \(E\), \(tat^{-1}\) is the generator at coset \(tH_0\), while \(r(tat^{-1})r^{-1}=(rt)a(rt)^{-1}\) is the generator at the distinct coset \(rtH_0\ne tH_0\), so the commutator \(w:=[r,tat^{-1}]\in\bigoplus_{\Gamma_0/H_0}\mathbb Z\) is **nontrivial** in \(E\).
   Yet for **every** homomorphism \(\pi:E\rightarrow U(\mathcal M)\), since \(\pi(a)\in\pi(H_0)'\cap\mathcal M\) and [ALT26/Yin_U001](../ALT26/Yin_U001.md#alt26-u001) Corollary D (= Theorem B + [Tho26/Yin_U001](../Tho26/Yin_U001.md#tho26-u001) Theorem 1.2) forces \(\pi(\Gamma_0)\) to normalize \(\pi(H_0)'\cap\mathcal M\), the conjugate \(\pi(tat^{-1})=\pi(t)\pi(a)\pi(t)^{-1}\) STILL lies in \(\pi(H_0)'\cap\mathcal M\) and therefore commutes with \(\pi(r)\) for all \(r\in H_0\)!
   Hence \(\pi(w)=I\) in **every** tracial matrix-ultraproduct representation \(\pi:E\rightarrow U(\mathcal M)\), proving in ten lines (without Bass--Serre normal forms) that \(E\) is not hyperlinear!
   `Proposition 3.5` (pp. 5--6) likewise records that the torsion-free amalgamated double \(\Delta=\Gamma_0*_{H_0}\Gamma_0\) is finitely generated, torsion-free, and non-hyperlinear (and its group von Neumann algebra \(\mathcal N(\Delta)\) is non-QWEP).

### Sections 4--7: QWEP permanence for twisted crossed products (pp. 6--19)

- **Main QWEP permanence results (Theorems 1.2--1.3, pp. 2, 11--18):**
  Using Ozawa's characterization of QWEP von Neumann algebras ([Oza04](../../../literature/pdf/Oza04.pdf#page=23), Corollary 6.2), `Zen26` proves that if \(G\) acts on a QWEP von Neumann algebra \(M\) with 2-cocycle \(\omega\), then the twisted crossed product \(M\rtimes_{\alpha,\omega}G\) is QWEP whenever \(G\) is amenable (`Proposition 4.1`), whenever \((G,\omega)\) is cocycle-sofic—and in particular whenever \(G\) is sofic and \(\omega\equiv 1\) (`Theorem 1.2` / `Corollary 5.5`, covering regular wreath products \(A\wr G\) over **sofic** acting groups \(G\)), or under free products and amenable-amalgamated decompositions under mild projection/trace hypotheses (`Theorem 1.3`).
- **Relevance to [Yin_T_A0007_v3](../../../tasks/Yin_T_A0007_v3.md#contract) and [Yin_T_A0008_v2](../../../tasks/Yin_T_A0008_v2.md#contract):**
  1. For `Yin_T_A0008_v2`, Proposition 3.4 provides the shortest, cleanest target group \(E\) for a self-contained local proof audit of a finitely generated (and torsion-free) non-hyperlinear group, avoiding Bass--Serre amalgamated-product normal-form subtleties altogether.
  2. For `Yin_T_A0007_v3`, Theorem 1.2 highlights why the wreath product \(G_D=C_3\wr H_2\) of [C462](../../../claims/Yin_C_A0462_v1.md#statement) faces a genuine hyperlinearity barrier when \(H_2\) is non-sofic (regular wreath permanence requires a sofic acting group), motivating the wreath-free hyperbolic HNN reduction via [JZ26/Yin_U001](../JZ26/Yin_U001.md#jz26-u001) and [CF26/Yin_U001](../CF26/Yin_U001.md#cf26-u001).
