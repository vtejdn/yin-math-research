---
author: Yin
---
# Independent review of the common spectral cut for repeated labels

## Finding

On 2026-12-24T04:18 UTC an isolated agent for Yin checked the entire statement and argument of [C1574 v1 through its initial decision](../../claims/Yin_C_A1574_v1.md#decision-initial).
The reviewer had no part in developing the proof and received the proposal, mathematical prerequisites and applicable rules without proposer dialogue, defenses or prior findings on the submission.
The argument passes at the stated scope, subject to the cited inputs.
The checked initial decisions of C1572 and C1573 are open.
Their mathematical interfaces match, and their acceptance remains separate from this finding.

### Cosets and the coefficient matrix

Projection to \(F_0*\langle x\rangle\) detects every reduced word in the \(c_v\), since distinct successive addresses leave a nonidentity element of \(F_0\) between powers of \(x\).
This works for either list of labels, including the \(g'_v\), and gives a direct product with \(H\).
Equality of two cosets at \(w,w'\) forces \(w^{-1}w'\) into the conjugation domain by the HNN normal form used in C1371.
The retraction to \(F_0\) kills that domain, so \(w=w'\).
Splitting by left cosets inside the base then groups all collisions at the same \((w,l)\), without assuming normality of \(L_0\) or injectivity of the pair map in C1371.
The coefficient of \(A\) is the conditional expectation of \(l^{-1}A\) onto the smaller algebra.
Right multiplication by the spectral cutoffs of \(|Z|\) preserves the coset decomposition and makes all products bounded.
Normality applied first to truncations of \(X^*X\) gives \(\|Xe_j\|_2^2\uparrow\|X\|_2^2\) for these cutoffs \(e_j\uparrow1\), justifying (7) even for a countable target expansion.

Each coefficient of \(S\) has bounded entries in \(\mathcal R\), and subgroup inclusion preserves trace and spectral measures.
With \(m\le n\) selected columns and \(r=r(S)\le n\), the C1573 bound \((dr+1)(dm+1)-1\) gives the asserted letter count.
Each pair \((u,v)\) contributes to at most one block row, giving \(\|S\|\le M_*\).
Thus
\[
 \mathcal P(S_0)\le\mathcal P(S)
 \le (r-b_S(t))\log M_*-b_S(t)\log(1/t).
\]
This yields the logarithmic bound also for zero rank or a logarithmic integral of \(-\infty\).

### One cut for all replacements

After inclusion into the base, \(\ker S\) lies in every off-identity kernel by \(T_w=\sum_l lS_{w,l}\).
Thus \(K'\le K\le E\), and the definition of inactivity in C1572 gives \(P_uQ_vK'=0\) for every \(u\) at each discarded \(v\).
Neither optional count is used to infer this vanishing.
For \(e=\mathbf1_{(0,t]}(|S|)\), the right support of \(eZ\) lies in the input algebra and has trace at most \(\mathrm t(e)\) by polar decomposition.
Its complement \(q\) kills \(eZ\) on the right, so (7) gives
\[
 \|(1-K')Zq\|_2=\|\mathbf1_{(t,\infty)}(|S|)Zq\|_2
 \le t^{-1}\|SZq\|_2\le\epsilon/t.
\]
The stack outside \(\Lambda\) kills \(K'\) and has norm at most \(M_*\), giving the second line of (1) by the triangle inequality.

In either extension each discarded term on \(q\) costs at most \(\|P_uQ_v\|\epsilon/t\) in \(L^2\).
For the retained sum minus \(Aq\), grouping by \(w\) leaves the same base coefficients in both extensions.
The cutoff argument for (7) applied to \(Zq\) gives equality of the two norms even when individual retained summands need not be square integrable.
Removing and restoring the discarded terms therefore costs at most \(2M_*\epsilon/t\), uniformly in the new labels.
When \(L_0=L\) the first coset decomposition still works and \(q\) may belong to the full base.

### Spread and integral coefficients

The trace lost from \(p\) is \(\mathrm t((1-q)p(1-q))\le\mathrm t(1-q)\), while \(\pi_l p q p\pi_l\le\pi_l\).
Summing the squared norms of \(\pi_l p q\) proves (3) without commutation assumptions.
At \(t=e^{-\lambda P/2}\) the squared error in (3) is at most \(4M_*^2 e^{-\lambda P}\).
Using (4) and bounded \(n\) gives \(\mathcal P(S_0)\le(-c\lambda/2+o(1))P^\eta\), sufficient for (5).
Scaling adds exactly \(r\log D=o(P^\eta)\) to the logarithm, so either suggested integral lower bound contradicts (5).
In (6) row and column unitaries remove the outer factors since free letters commute with \(H\).
Projection to the free factor detects every reduced word in the remaining \(h'_v u_v\).
The completed translations on finite balls agree with each tested word along its path from the center, including inverse steps.
Hence every fixed nonidentity word eventually acts without fixed points in the regular action of the finite image, as needed for C451.

### Sources and limits

The HNN input has the required orientation in the [normal-form source of C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) cited by C1371.
C451 supplies the integral estimate with the zero singular values omitted and the matrix trace summed.
I found no missing source for the steps used here.
This review covers the applications of these inputs and the finite cases used from C1572 and C1573, without a new audit of the original literature or of the complete prerequisite proofs.
It gives no estimate for nested lists and no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1574 statement](../../claims/Yin_C_A1574_v1.md#statement) | Entire finite setup, selection, common cut, arbitrary simultaneous replacements, full base specialization, spread and both integral exclusions. |
| [Finding](#finding) | [C1574 argument](../../claims/Yin_C_A1574_v1.md#argument) | Whole proof including (7), affiliated products, constants, scaling and the finite quotient models. |
| [Finding](#finding) | [C1371](../../claims/Yin_C_A1371_v1.md#decision-reviewed-output-error) | HNN normal form, first coset separation and passage to affiliated coefficients. |
| [Finding](#finding) | [C1572](../../claims/Yin_C_A1572_v1.md#decision-initial) | Finite coefficient setup, active set, individual annihilation and hypotheses for the optional counts. |
| [Finding](#finding) | [C1573](../../claims/Yin_C_A1573_v1.md#decision-initial) | Finite free pencil, row, column and letter bounds, preservation of rank and direction of logarithmic comparison. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral logarithmic bound on the free subgroup via the sofic argument. |
