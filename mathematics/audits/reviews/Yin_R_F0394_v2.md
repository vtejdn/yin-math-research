---
author: Yin
---
# Independent gap-repair recheck of Yin_C_F0391_v2 (support-equals-spectrum for matrix-valued affine elliptic and semicircular pencils under (H1)–(H2))

## Finding

Review timestamp: 2026-12-14T12:15 UTC.
Human record author: Yin.
Review arrangement: independently reviewed as a targeted gap-repair recheck under `framework/rules/proof-audits.md#review-arrangements` by the same independent reviewer who authored [Yin_R_F0394_v1.md](Yin_R_F0394_v1.md#finding) and took part in neither the original proof development nor the authoring/editing of [Yin_C_F0391_v2.md](../../claims/Yin_C_F0391_v2.md).
Input and verification sequence: the reviewer first consulted the exact prior independent defects and unchanged verified scope recorded in [Yin_R_F0394_v1.md](Yin_R_F0394_v1.md#finding), then read the complete fixed Claim [Yin_C_F0391_v2.md](../../claims/Yin_C_F0391_v2.md), ran a full diff between [Yin_C_F0391_v1.md](../../claims/Yin_C_F0391_v1.md) and [Yin_C_F0391_v2.md](../../claims/Yin_C_F0391_v2.md) to confirm byte-for-byte which passages changed and which remained unchanged, and independently verified every repaired formula, added clarification, and affected logical interface.

**Overall mathematical verdict: PASS (conditional on (H1) and (H2)).**
Both Step 1 defects that blocked acceptance of `v1` are completely and accurately repaired, the two clarifying precisions in Steps 2 and 3 are mathematically sound, and all remaining obligations across the Statement and Steps 1–5 are confirmed unchanged from `v1` and covered by the independent verification in [Yin_R_F0394_v1.md](Yin_R_F0394_v1.md#finding).
Combined with the unchanged independent coverage from [Yin_R_F0394_v1.md](Yin_R_F0394_v1.md#finding), the complete logical chain of [Yin_C_F0391_v2.md](../../claims/Yin_C_F0391_v2.md) is independently verified at its stated conditional scope.

### Exact diff verification (`v1` vs. `v2`)

Direct file comparison between [Yin_C_F0391_v1.md](../../claims/Yin_C_F0391_v1.md) and [Yin_C_F0391_v2.md](../../claims/Yin_C_F0391_v2.md) confirms that changes occur in exactly five localized places:

1. Step 1, item 1, line 66 (repair of the sign in upper block-triangular elimination).
2. Step 1, item 4, line 93 (repair of the missing factor \(1/2\) in the uniform upper bound on the regularized integrand, plus tightening the parenthetical reference to mean-value integration over \(|z|<R\)).
3. Step 2, lines 122 and 132 (explicit choice of \(p(z,t)\) primitive in \(\mathbb C[z][t]\) and invocation of Gauss's lemma for divisibility in \(\mathbb C[z,t]\)).
4. Step 3, lines 166–167 (explicit choice of \(z_*\in\mathbb C\setminus(\Lambda\cup\operatorname{spec}(T_\rho)\cup\overline D)\) and a simple polygonal arc \(\gamma\subset\mathbb C\setminus\Lambda\) meeting \(\overline D\) at a single boundary point).
5. `## Dependencies and scope`, line 285 (one provenance sentence documenting the `v2` repairs and precisions).

The entire [Statement](../../claims/Yin_C_F0391_v2.md#statement) (lines 9–46), the degenerate case and remaining items of Step 1, the remainder of Steps 2 and 3, all of Step 4 (lines 184–242), all of Step 5 (lines 243–281), and the remaining scope/dependency paragraphs (lines 286–290) are byte-for-byte identical to [Yin_C_F0391_v1.md](../../claims/Yin_C_F0391_v1.md).
The unchanged independent verification of those portions in [Yin_R_F0394_v1.md](Yin_R_F0394_v1.md#finding) therefore applies directly at its recorded scope.

### Independent verification of all repaired passages and interfaces

1. **Repaired Step 1, item 1 block elimination ([Proof](../../claims/Yin_C_F0391_v2.md#proof), line 66).**
   Verified.
   Direct block multiplication confirms \(\begin{pmatrix}I&CD_2^{-1}\\0&I\end{pmatrix}\begin{pmatrix}D_1&0\\0&D_2\end{pmatrix}=\begin{pmatrix}D_1&CD_2^{-1}D_2\\0&D_2\end{pmatrix}=\begin{pmatrix}D_1&C\\0&D_2\end{pmatrix}=U\).
   The stated inverse elimination factor satisfies \(\begin{pmatrix}I&-CD_2^{-1}\\0&I\end{pmatrix}\begin{pmatrix}I&CD_2^{-1}\\0&I\end{pmatrix}=I\) and \(\begin{pmatrix}I&CD_2^{-1}\\0&I\end{pmatrix}\begin{pmatrix}I&-CD_2^{-1}\\0&I\end{pmatrix}=I\).
   Hence once \(D_2\) is two-sided invertible in the finite von Neumann algebra \(M_{d_2}(\mathcal N)\), invertibility of \(U\) is equivalent to invertibility of \(\operatorname{diag}(D_1,D_2)\) and therefore to invertibility of \(D_1\) (and conversely, invertibility of \(D_1\) and \(D_2\) yields invertibility of \(U\)), with induction extending this equivalence to any number \(q\) of upper block-triangular diagonal blocks.
   All downstream uses in Steps 2, 3, and 5 match this interface without change.

2. **Repaired Step 1, item 4 uniform upper bound ([Proof](../../claims/Yin_C_F0391_v2.md#proof), line 93).**
   Verified.
   On \(W_0\) with \(\sup_{w\in W_0}\|B(w)\|<R\), every \(w\in W_0\), \(|z|<R\), and \(0<\epsilon\le R^2\) satisfy \(\|B(w)-z1\|<2R\), so \(0<\epsilon 1\le (B(w)-z1)^*(B(w)-z1)+\epsilon 1\le ((2R)^2+R^2)1=5R^2\cdot 1\).
   Monotonicity of \(\log\) on \((0,\infty)\) and positivity of the state \(\sigma\) give \(\frac12\sigma(\log((B(w)-z1)^*(B(w)-z1)+\epsilon 1))\le\frac12\log(5R^2)\) uniformly for all \(R>0\) (including \(0<R<1/\sqrt{5}\)).
   Because \(\frac12\log(5R^2)\) is a finite constant, it is integrable on the disk \(\{|z|<R\}\) of area \(\pi R^2\), so monotone convergence applies cleanly to \(\frac12\log(5R^2)-\frac12\sigma(\log((B(w)-z1)^*(B(w)-z1)+\epsilon 1))\ge 0\) as \(\epsilon\downarrow 0\), yielding \(b_\epsilon(w)\downarrow b(B(w))\).
   Because the regularized integrand is jointly continuous on \(W_0\times\{|z|\le R\}\) and subharmonic in \(w\) for each \(z\) by item 3, Fubini's theorem on the sub-mean-value inequality confirms that \(b_\epsilon\) is continuous and subharmonic on \(W_0\), so its decreasing finite limit \(b(B(w))\) is subharmonic on \(W_0\) and hence on \(W\).
   The downstream deduction of subharmonicity of \(M_\ell\) and its application to \(R(w)\) in Step 4 are completely intact.

3. **Step 2 primitive-polynomial and Gauss's lemma clarification ([Proof](../../claims/Yin_C_F0391_v2.md#proof), lines 122 and 132).**
   Verified.
   Because \(\mathbb C[z]\) is a unique factorization domain with fraction field \(\mathbb C(z)\), clearing \(z\)-denominators from the minimal polynomial of \(\theta\) over \(\mathbb C(z)\) and dividing by the content in \(\mathbb C[z]\) produces a primitive polynomial \(p(z,t)\in\mathbb C[z][t]\) with \(\deg_t p\ge 1\) that is irreducible in \(\mathbb C[z,t]\) by Gauss's lemma.
   If any \(R(z,t)\in\mathbb C[z,t]\) satisfies \(R(z,\theta)=0\) in \(K\), then \(R(z,t)=p(z,t)q(z,t)\) for some \(q(z,t)\in\mathbb C(z)[t]\); writing \(q(z,t)=(a(z)/b(z))\tilde q(z,t)\) with coprime \(a,b\in\mathbb C[z]\setminus\{0\}\) and \(\tilde q\in\mathbb C[z][t]\) primitive gives \(b(z)R(z,t)=a(z)p(z,t)\tilde q(z,t)\), where \(p\tilde q\) is primitive by Gauss's lemma, forcing \(b(z)\mid a(z)\) and hence \(b(z)\in\mathbb C^\times\), so \(q(z,t)\in\mathbb C[z,t]\).
   Consequently \(R(z,\theta(z))=p(z,\theta(z))q(z,\theta(z))=0\) holds directly at every point \(z\in\Omega\) without introducing any denominator in \(z\).
   The leading \(t\)-coefficient and \(t\)-discriminant of \(p(z,t)\) remain nonzero polynomials in \(\mathbb C[z]\), so the construction of \(\Lambda\) and all subsequent steps of Step 2 hold identically.

4. **Step 3 exterior choice of \(z_*\) and polygonal arc clarification ([Proof](../../claims/Yin_C_F0391_v2.md#proof), lines 166–167).**
   Verified.
   Because \(\Lambda\) is finite and \(\overline D\) is a compact disk, \(\Lambda\cup\overline D\) is nonempty and compact, so \(\max\{|w|:w\in\Lambda\cup\overline D\}<\infty\) and picking \(|z_*|>\max(\|T_\rho\|,\max\{|w|:w\in\Lambda\cup\overline D\})\) guarantees \(z_*\in\mathbb C\setminus(\Lambda\cup\operatorname{spec}(T_\rho)\cup\overline D)\).
   Because \(\mathbb C\setminus(\Lambda\cup\overline D)\) is open and connected, a short outward radial segment from \(\partial D\) avoiding \(\Lambda\) joined to a polygonal path in \(\mathbb C\setminus(\Lambda\cup\overline D)\) to \(z_*\) (pruned of any self-intersections) produces a simple polygonal arc \(\gamma\subset\mathbb C\setminus\Lambda\) meeting \(\overline D\) at a single boundary point.
   A sufficiently small tubular neighborhood of the contractible set \(\overline D\cup\gamma\) is therefore a simply connected domain \(\Omega\subset\mathbb C\setminus\Lambda\) containing \(D\) and \(z_*\).
   In Step 5 (line 248), \(\overline D\subset U\subseteq\operatorname{spec}(T)\), so any \(z_*\in\mathbb C\setminus(\Lambda\cup\operatorname{spec}(T))\) automatically satisfies \(z_*\notin\overline D\), making Step 5's invocation of Step 3's domain construction completely consistent.

### Source completeness and remaining limits

Source completeness is reported separately from mathematical validity and remains as recorded in [Yin_R_F0394_v1.md](Yin_R_F0394_v1.md#finding):

- *CKMYZ26 v2 correspondence:* **(H1)** and **(H2)** and all CKMYZ26 v2 attributions match [Yin_U001.md](../literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) accurately without overclaiming an audit of Lemma 5.9 or Sections 5.2–5.6.
- *Standard external citations:* `[HS07]` is registered in `mathematics/literature/references.bib`, while `Procesi 1976, Theorem 1.3` is cited in prose without a bibliography entry in `mathematics/literature/references.bib`; the mathematical theorems invoked from both sources are standard and verified, while exact internal numbering in the `[HS07]` and Procesi (1976) PDFs was not separately inspected.
- *Limits:* This passed review certifies only the conditional implication from **(H1)** and **(H2)** to Parts 1 and 2 of [Yin_C_F0391_v2.md](../../claims/Yin_C_F0391_v2.md#statement).
  It does not independently audit CKMYZ26 v2 Lemma 5.9 or Sections 5.2–5.6 (which remain conditional hypotheses), nor does it audit the unproved Schur-linearization remark on line 290 outside the proved Statement.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0391_v2.md#statement) | Verified unchanged byte-for-byte from `Yin_C_F0391_v1.md#statement`, reusing unchanged independent coverage from `Yin_R_F0394_v1.md#finding`; statement passes. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0391_v2.md#proof) | Targeted independent gap-repair recheck of all changed passages in Steps 1–3 (lines 66, 93, 122, 132, 166–167) and their interfaces, combined with verified byte-for-byte unchanged independent coverage of all remaining obligations from `Yin_R_F0394_v1.md#finding`; whole conditional proof passes. |
