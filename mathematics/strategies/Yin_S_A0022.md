---
author: Yin
---
# Central-extension cocycle permanence over sofic quotients and the hyperlinear or linear-sofic boundary

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Determine whether Lück's determinant bound \(D(G)\) is preserved under central extensions with finite or locally finite center over residually finite or sofic quotients—testing in particular Burton--Juschenko's hyperlinear non-sofic dyadic de Cornulier--Thom group `BJ26`—and locate \(D(G)\) along the hyperlinear, linearly sofic, and weakly sofic hierarchy. |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test Haar-Galois cocycle determinant averaging on central extensions over residually finite quotients, targeting the hyperlinear non-sofic dyadic de Cornulier--Thom group BJ26 as a decisive two-way test. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| predecessor | [Yin_S_A0018](Yin_S_A0018.md#route) | Separated on 2026-12-13 UTC from S_A0018 so that central-extension Haar-Galois cocycle permanence over residually finite or sofic quotients (including the hyperlinear non-sofic group BJ26 and Deligne central extensions) and intermediate linear or weak soficity interpolation are managed independently of positive-characteristic modular-defect base groups and non-co-hyperlinear IRS derandomization. |

## Current question and mechanism

Sofic groups satisfy an asymmetric extension permanence law: an extension \(1\to K\to G\to Q\to 1\) is guaranteed to be sofic when \(K\) is sofic and \(Q\) is *amenable* (Elek--Szabó), whereas **central extensions \(1\to Z\to G\to Q\to 1\) with abelian torsion center \(Z\) and residually finite (hence sofic) non-amenable quotient \(Q\) need NOT be sofic**!
Most sharply, Burton and Juschenko (`BJ26`, `arXiv:2612.02968`) proved that the **dyadic de Cornulier--Thom group \(G_{\mathrm{BJ26}}\)**—a central quotient of the dyadic Jacobi group \(\operatorname{Sp}_{2n}(\mathbb Z[1/2])\ltimes\operatorname{Heis}_{2n+1}(\mathbb Z[1/2])\) with Prüfer-\(2\) center \(Z\cong\mathbb Z[1/2]/\mathbb Z=\bigcup_{k\ge 1}C_{2^k}\) and residually finite linear quotient \(Q=\operatorname{Sp}_{2n}(\mathbb Z[1/2])\ltimes(\mathbb Z[1/2])^{2n}\) (along with central quotients of rational Jacobi groups in symplectic rank \(\ge 5\))—is **hyperlinear yet non-sofic** (\(\tau_{G_{\mathrm{BJ26}}}\in\mathcal T_{\mathrm{hyp}}(F_d)\setminus\mathcal T_{\mathrm{sof}}(F_d)\)).

1. **Symmetry-breaking central-extension permanence via Haar-Galois cocycle averaging.**
   For any central extension \(1\to Z\to G\to Q\to 1\) with countable abelian center \(Z\le Z(G)\) and compact Pontryagin dual \(\widehat Z\) (normalized Haar measure \(d\chi\)), central disintegration of the group von Neumann algebra yields
   \[
      \mathcal N(G)\cong\int_{\widehat Z}^{\oplus}\mathcal N(Q,c_\chi)\,d\chi,
      \qquad
      \mathcal P_G(A)=\int_{\widehat Z}\mathcal P_{Q,c_\chi}(A_\chi)\,d\chi
      \qquad\bigl(A\in M_m(\mathbb Z[G])\bigr),
   \]
   where \(\mathcal N(Q,c_\chi)\) is the \(2\)-cocycle-twisted group von Neumann algebra of the quotient \(Q\) and \(A_\chi\in M_m(\mathbb Z[\chi(Z)][Q,c_\chi])\).
   When \(Z=\mathbb Z[1/2]/\mathbb Z\) (or \(Z=C_N\)), \(\widehat Z\cong\mathbb Z_2\) (or \(\mathbb Z/N\mathbb Z\)), and the unit group \(\mathbb Z_2^\times\cong\operatorname{Gal}(\mathbb Q(\zeta_{2^\infty})/\mathbb Q)\) (or \((\mathbb Z/N\mathbb Z)^\times\cong\operatorname{Gal}(\mathbb Q(\zeta_N)/\mathbb Q)\)) acts **Haar-measure-preservingly on \(\widehat Z\)**, grouping fibers into full Galois-conjugate cocycle packets!
   - **If central extensions with locally finite center over residually finite (or sofic) quotients \(Q\) preserve \(D(G)\):** Then \(D(G_{\mathrm{BJ26}})\) holds in every matrix size, **immediately refuting `A0007`** with an explicit finitely presented hyperlinear non-sofic group!
   - **If \(D(G_{\mathrm{BJ26}})\) fails:** Then **even hyperlinearity of an actual finitely presented group fails to imply Lück's determinant bound** (\((\mathcal T_{\mathrm{hyp}}(F_d)\setminus\mathcal T_{\mathrm{det}}(F_d))\cap\{0,1\}^{F_d}\ne\varnothing\)), settling the hyperlinear determinant problem for discrete groups in the negative!

2. **Intermediate metric-approximation interpolation (linearly sofic and weakly sofic groups).**
   Locate \(D(G)\) relative to Arzhantseva--Păunescu's \(\mathbb F\)-linearly sofic groups (`AP17`, approximation in \(GL_k(\mathbb F)\) under normalized rank distance \(d_{\mathrm{rk}}(X,Y)=k^{-1}\operatorname{rk}(X-Y)\), which implies matrix stable finiteness over \(\mathbb F\) without requiring permutation matrices) and Glebsky--Rivera's weakly sofic groups (bi-invariant metrics on arbitrary finite groups):
   - Test whether \(\mathbb Q\)-linear or \(\mathbb F_p\)-linear soficity suffices (or fails) to preserve \(\mathcal P_G(A)\ge 0\), comparing against the modular direct-finiteness obstructions of [Yin_S_A0017](Yin_S_A0017.md#route) and the Kronecker CM unitary denominator obstructions of [Yin_S_A0020](Yin_S_A0020.md#route).

## Verified inputs and current obstructions

- [ES05/Yin_U001](../audits/literature/ES05/Yin_U001.md#es05-u001) proves \(D(Q)\) for every residually finite or sofic quotient \(Q\) (corresponding to the trivial character fiber \(\chi=1\)), while [Yin_L_A0098_v1](../ledger/Yin_L_A0098_v1.md#cyclic-extensions) develops determinant permanence tools for extensions with cyclic/\(\Gamma_p\) quotients.
- `BJ26` (`arXiv:2612.02968`) is registered in `mathematics/literature/references.bib` (`@misc{BJ26}`); before adopting any non-soficity assertion of `BJ26` in a proved Claim completing `A0007`, a full primary-source proof audit `BJ26/Yin_U001.md` and independent review will be required under the Task completion criteria.
- **Core obstruction in Step 1:** Although \(Q=\operatorname{Sp}_{2n}(\mathbb Z[1/2])\ltimes(\mathbb Z[1/2])^{2n}\) is residually finite, a nontrivial central cocycle \(c_\chi\) (\(\chi\in\mathbb Z_2\setminus\{0\}\)) **does not pull back from a \(C_{2^k}\)-central extension of any finite quotient of \(Q\)** (otherwise \(G_{\mathrm{BJ26}}\) would be residually finite / LEF and hence sofic!).
  Instead, Thom's finite-dimensional unitary approximations of \((Q,c_\chi)\) pass through \(p^n\)-dimensional Weil/metaplectic representations of \(\operatorname{Sp}_{2n}(\mathbb Z/p\mathbb Z)\ltimes\operatorname{Heis}_{2n+1}(\mathbb Z/p\mathbb Z)\) at large odd primes \(p\) where matrix entries carry \(p^{-n/2}\) Gauss-sum denominators!
  Thus one cannot simply lift \(A_\chi\) to an integral matrix over a finite quotient of \(Q\) with the same \(2\)-power cocycle; one must either control the \(p^{-n/2}\) Weil-denominator determinant limit across odd primes \(p\to\infty\) or bound \(\int_{\widehat Z}\mathcal P_{Q,c_\chi}(A_\chi)\,d\chi\) intrinsically.

## Next discriminating steps and decision conditions

1. Test low-dimensional matrices \(A\in M_m(\mathbb Z[G_{\mathrm{BJ26}}])\) (\(m=1,2\)) along Thom's odd-prime Weil unitary approximations \(\rho_{p,r}:G_{\mathrm{BJ26}}\dashrightarrow U(p^n)\): compute how the normalized determinants \(\lvert\det(\rho_{p,r}(A))\rvert^{1/p^n}\) behave relative to the Gauss-sum powers \(p^{-n/2}\) in \(\rho_{p,r}(\operatorname{Sp}_{2n}(\mathbb Z/p\mathbb Z))\)—checking first whether standard symplectic generators plus Heisenberg translations can produce \(\lim_{p\to\infty}\lvert\det(\rho_{p,r}(A))\rvert^{1/p^n}<1\) (giving a candidate refutation of \(D(G_{\mathrm{BJ26}})\)), or whether determinant cancellation of \(\rho_{p,r}(g)\in U(p^n)\) (\(\lvert\det\rho_{p,r}(g)\rvert=1\) on individual group elements, vs. linear combinations in \(\mathbb Z[G_{\mathrm{BJ26}}]\)) and Galois averaging across \(r\in(\mathbb Z/p\mathbb Z)^\times\) keep all finite-prime determinants \(\ge 1\)!
2. In parallel, test whether a finite central cyclic extension \(1\to C_m\to\widetilde\Gamma\to\Gamma\to 1\) of a residually finite group \(\Gamma\) can ever satisfy \(\frac{1}{m}\sum_{\chi\in\widehat{C_m}}\mathcal P_{\Gamma,c_\chi}(A_\chi)<0\) when \(c_\chi\) does not vanish on finite quotients, or whether passing to the direct sum of Galois-conjugate projective representations forces an integer determinant \(\ge 1\) in every finite-dimensional Weil model!
3. **Continuation and redirection conditions:** By Kronecker's CM unitary integrality theorem ([Yin_S_A0020](Yin_S_A0020.md#current-question-and-mechanism)), any unitary representation over \(\mathbb Z[\zeta_{4p}]\) without \(p\)-denominators would factor through a generalized permutation group \(\mu_{4p}\wr S_N\), so the \(p^{-n/2}\) Gauss-sum denominators in \(\rho_{p,r}(\operatorname{Sp}_{2n}(\mathbb Z/p\mathbb Z))\) cannot disappear globally.
   Determining the exact \(p\)-adic valuation of the Galois norm \(\prod_{\sigma\in\operatorname{Gal}(\mathbb Q(\zeta_{4p})/\mathbb Q)}\det(\sigma(\rho_{p,r}(A)))\) is therefore the first decisive test: if this \(p\)-adic denominator growth forces \(\mathcal P_{G_{\mathrm{BJ26}}}(A)<0\) for a concrete matrix \(A\), record the negative resolution of the hyperlinear determinant problem and shift primary weight toward [Yin_S_A0017](Yin_S_A0017.md#route); if Haar averaging across dyadic characters cancels the loss and yields \(D(G_{\mathrm{BJ26}})\), proceed immediately to primary-source verification of `BJ26` and full-chain review to complete `A0007` negatively.
