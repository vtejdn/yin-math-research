---
author: Yin
---

# Reference coordinates in the presence of silent layers

## Finding

On 2026-12-27T14:43 UTC an isolated agent for Yin independently checked the complete [candidate](../../claims/Yin_C_F0767_v1.md#decision-partial-reference-candidate) of 2026-12-27T14:39 UTC.
The reviewer had no part in development and received the fixed statement and argument, the specified inputs and the review questions, without development dialogue, defenses or prior findings.
**The deterministic conclusions hold under the stated terminal hypotheses.**
I found no remaining proof gap or condition for repair.
This finding covers neither the production of a nonlocal terminal satisfying those hypotheses nor a probabilistic estimate or completion of Axis B.

### The partial identity

On a simple noisy layer the normalized noise ideal is nonzero and hence full.
The last-noise identity writes the identity there as a sum of terminal maps times ordinary noises, proving joint injectivity.
Simultaneous density gives the prescribed terminal maps by multiplying input actions by the inverse substitution on the right at auxiliary order.
The kernel intersections and the right inverses used for the prescription transport under the same two-sided equivalences.
Replacing normalized drifts by the identity and normalized noises takes place at zero shift, before substituting the perturbed terminal blocks.

On a diagonal layer let \(K=\bigcap_{k<j}\ker N_k\) and \(r=\operatorname{rank}(N_j|_K)\).
Given \(\operatorname{im}Q_{j-1}=K\) there, the compressed operator has rank at most \(r\) even after perturbation.
The \(r\) eigenvalues near one exhaust its possible nonzero spectrum with algebraic multiplicity.
The polynomial selector kills \(K\cap\ker N_j\) and is supported in \(Q_{j-1}\), so the remaining range is exactly this intersection by dimension.
Individual terminal membership ensures triangularity throughout.
The induction is uniform by the fixed rank exclusions, compactness and uniform smallness, including steps with \(r=0\).
Removing the known power of the variable from the characteristic polynomial and solving the coprime congruences uses bounded rational operations.

The successive kernel test proves diagonal invertibility of \(M\) on noisy layers at zero shift, and \(Q_g\) gives the identity on silent layers.
Uniform inversion follows by continuity.
Since the \(P'_j\) annihilate one another and \(Q_g\) in both orders,
\[
 E_j=M^{-1}P'_jM,\qquad e=M^{-1}(I-Q_g)M,\qquad eT_j=T_j .
\]
Polynomial inversion of \(M\) uses only bounded words in the terminal blocks with their noises attached.
The last block in \(T_j\) acquires its noise in \(T_jN_{j,op}\), precisely where the paired path hypothesis applies.

### The two domains of the bordered inverse

The triangular identification for \(e\) intertwines the numerical noisy projection with \(e\), and the corresponding identification for \(f\) does the same on output.
With the reversed flag on the minus orientation, transpose with exchange preserves the noisy and silent labels.
For a row supported on sign \(\sigma\), the minus component of \(\sum_j P_{bj}\bar h_j(k)N_{j,ki}\) cancels \(\Gamma_{b,ki}\), leaving the flip of \(\Gamma_{b,ik}\) after multiplication by \(\sigma\).
The flipped local substitution uses the signed transposed auxiliary coefficients and hence admits the same bounded change of substitution.
After interlacing, a noisy diagonal block has the two invertible diagonal entries of (3), with inverse phase ratios on the complementary idempotents.
A silent block has only the unshifted drift, invertible by the substitution hypothesis.
Thus inversion is uniform and \(L_pR_p=e\) after the extension on the right.
When every layer is silent the border is empty and the right inverse on the zero corner is zero.

Write \(U_o\) for the local substitution and suppress identity amplifications.
For \(K_o=fU_oe\) between noisy corners, \((eF_of)K_o-e\) is strictly triangular on the input corner.
A finite geometric sum thus corrects \(eF_of\) to a left inverse, which is two-sided by equality of dimensions.
The output identification
\[
 D_p(u,v)=(F_pv,K_ou)
\]
maps the amplified codomain of (3) bijectively to its amplified domain.
The characteristic polynomial on that domain expresses \((D_p\mathcal H_p)^{-1}\) in bounded paths, since the dimension is fixed and both norms are bounded.
Multiplying on the right by \(D_p\) gives the inverse of (3), with the desired block.
For the degree bound one instead uses triangular inversion with the explicit diagonal inverses.
All level denominators there come from the fixed channel coefficients, silent drift inverses and reference data, with powers bounded in terms of the fixed flag length.
Local \(F_p\)'s used in the path argument need no simultaneous clearing.

### The active coordinates

The first selector uses the characteristic polynomials on the two prescribed groups of layers.
After sandwiching by \(e\), the diagonal entries are exactly zero or one in blocks, so a fixed polynomial modulo powers of \(x\) and \(x-1\) gives \(a\le e\).
Both operations preserve bounded degree and path membership.
The identity \(L_pR_p=e\) gives \(a_p^2=a_p\) and \(L_p(I-a_p)=(I-a)L_p\).
Together with \(aS^a=S^a\Pi\) these yield (5) by right multiplication by \(S_p\), also for \(p=o\).
The active diagonal inverses use unit phases and the constant blocks of the changes are identities.
This proves the determinant assertion and preserves the common clearing under inversion.
Individual algebra membership of \(\Pi\) suffices for the changes.

In physical coordinates (5) gives
\[
 \mathcal R_p=J^{\mathsf T}(S^{a,+})^{-1}e^+,\qquad
 \mathcal C_p^{\mathsf T}=J^{\mathsf T}(S^{a,-})^{-1}
                  \sum_j h_j(o)\bar h_j(p) E_j^- ,
\]
where \(S^{a,\pm}\) are the components of \(S^a\).
This uses ordinary transpose in the flip and gives bounded common coefficients for the stated deterministic multipliers.

### Lists and separated products

The first polynomial module reduction bounds local run length independently of the size of the site set.
After clearing each run by a fixed power of the local substitution determinant, an intermediate occurrence has a fixed scalar monomial list including the two adjacent crossing factors.
Each crossing exists for all pairs, including coincident indices, so separate occurrences of the same site can be varied independently.
A maximal volume row basis gives coefficients of modulus at most one by row replacement.
The ratios of local determinant powers are uniformly bounded by compactness and small shifts.
The second module reduction therefore uses only a bounded number of sites chosen independently of level, plus the reference, with a common bounded degree clearing.
Endpoint projections and the final corner selectors impose no restriction on intervening silent layers.

In (6) the middle path takes the selectors \(\Phi(a),a\) because \(aS^a\Pi=S^a\Pi\).
The outside factors identify the resulting list with numerical active coordinates.
Explicit triangular inversion gives a bounded number of separated profiles for the selected middle expressions.
Expansion in a maximal volume basis of these profiles gives coefficient matrices of bounded rank with entries bounded by one.
A second row selection on each such matrix gives bounded factors even when the profile basis is ill conditioned.
Only a single index is needed for the local drift.
The clearing concerns the matrices and finite lists, with only boundedness required of general expansion coefficients.

### Source check

I checked the [strict irreducibility test](../../claims/Yin_C_F0424_v1.md#flag) and the [finite interpolation argument](../../claims/Yin_C_F0490_v1.md#density).
The image on each simple module acts faithfully with scalar commutant over the algebraic closure, matching [Hungerford, IX.1.12, p. 420](../../literature/pdf/Hun74.pdf#page=446).
The [polynomial module argument](../../claims/Yin_C_F0688_v1.md#words) uses [Stacks Project, Lemma 10.31.3](../../literature/pdf/The26b/00FM--20261101.html#00FO) for a polynomial ring in finitely many variables over \(\mathbb C\).
I verified these source statements and their applicability and found no missing substantive source at the reviewed interfaces.
The source check was confined to the indicated results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [F0767 v1 statement](../../claims/Yin_C_F0767_v1.md#statement) | All three conclusions for the stated terminal, site and regularity hypotheses. |
| [Finding](#finding) | [F0767 v1 partial identity](../../claims/Yin_C_F0767_v1.md#argument) | Perturbed intersections, silent complement, idempotents and bounded paths. |
| [Finding](#finding) | [F0767 v1 inverse](../../claims/Yin_C_F0767_v1.md#reverse) | Both domains, diagonal inversion, path realization and common clearing. |
| [Finding](#finding) | [F0767 v1 changes](../../claims/Yin_C_F0767_v1.md#active) | Selectors, determinants, degrees and both physical profiles. |
| [Finding](#finding) | [F0767 v1 lists](../../claims/Yin_C_F0767_v1.md#lists) | Both reductions, separated expansions and degree bounds. |
| [Finding](#finding) | [F0012 v4 Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [F0628 v1](../../claims/Yin_C_F0628_v1.md#actions) | Strict flags, simultaneous prescriptions and equivalence. |
| [Finding](#finding) | [F0653 v1 signed tuple](../../claims/Yin_C_F0653_v1.md#signed) | Orientations and reversed flags. |
| [Finding](#finding) | [F0694 v1 fixed spaces](../../claims/Yin_C_F0694_v1.md#fixed) | Individual membership of the active projections. |
| [Finding](#finding) | [F0653 v1 flip](../../claims/Yin_C_F0653_v1.md#flip) | Substitution changes and transpose. |
| [Finding](#finding) | [F0758 v1](../../claims/Yin_C_F0758_v1.md#paths) | Two-site generators and their flip only. |
| [Finding](#finding) | [F0759 v1](../../claims/Yin_C_F0759_v1.md#frames) | Intersection construction and bounded rank separation only. |
| [Finding](#finding) | [F0688 v1](../../claims/Yin_C_F0688_v1.md#algebra) | Last noise identity and drift replacement. |
| [Finding](#finding) | [F0694 v1 selectors](../../claims/Yin_C_F0694_v1.md#selectors) | Polynomial projections and shifted reference selector. |
| [Finding](#finding) | [F0757 v1](../../claims/Yin_C_F0757_v1.md#statement) | Individual changes and deterministic profiles only. |
| [Finding](#finding) | [F0695 v1](../../claims/Yin_C_F0695_v1.md#lists) | Polynomial module generation at fixed order. |
