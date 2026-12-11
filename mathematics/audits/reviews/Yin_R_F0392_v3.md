---
author: Yin
---

# Independent proof review of the six simplified affine determinant Claim proofs (Yin_C_F0121_v2, Yin_C_F0182_v2, Yin_C_F0125_v2, Yin_C_F0127_v4, Yin_C_F0171_v2, Yin_C_F0170_v2) and updated proof-simplification ledger Yin_L_F0079_v3

- Date and human attribution: 2026-12-11T18:03 UTC; responsible human record author: Yin.
- Review arrangement: isolated independent mathematical proof review performed by a separately invoked reviewing agent outside substantive proof development, with no inherited proof-development dialogue, author explanations outside the fixed materials, or prior verdicts about any of the seven newly authored materials.
- Inputs and sequence: the reviewer first read all seven newly authored fixed target materials ([Yin_C_F0121_v2](../../claims/Yin_C_F0121_v2.md), [Yin_C_F0182_v2](../../claims/Yin_C_F0182_v2.md), [Yin_C_F0125_v2](../../claims/Yin_C_F0125_v2.md), [Yin_C_F0127_v4](../../claims/Yin_C_F0127_v4.md), [Yin_C_F0171_v2](../../claims/Yin_C_F0171_v2.md), [Yin_C_F0170_v2](../../claims/Yin_C_F0170_v2.md) and [Yin_L_F0079_v3](../../ledger/Yin_L_F0079_v3.md)) directly from scratch, enumerated all mathematical obligations, and verified every derivation, sign, adjoint, operator order, convergence step and counterexample.
  Next, the reviewer inspected all preserved predecessor materials ([Yin_C_F0121_v1](../../claims/Yin_C_F0121_v1.md), [Yin_C_F0182_v1](../../claims/Yin_C_F0182_v1.md), [Yin_C_F0125_v1](../../claims/Yin_C_F0125_v1.md), [Yin_C_F0127_v1](../../claims/Yin_C_F0127_v1.md), [Yin_C_F0127_v2](../../claims/Yin_C_F0127_v2.md), [Yin_C_F0127_v3](../../claims/Yin_C_F0127_v3.md), [Yin_C_F0171_v1](../../claims/Yin_C_F0171_v1.md), [Yin_C_F0170_v1](../../claims/Yin_C_F0170_v1.md), [Yin_L_F0079_v1](../../ledger/Yin_L_F0079_v1.md) and [Yin_L_F0079_v2](../../ledger/Yin_L_F0079_v2.md)) and all direct dependency materials ([Yin_C_F0119_v1](../../claims/Yin_C_F0119_v1.md), [Yin_C_F0120_v1](../../claims/Yin_C_F0120_v1.md), [Yin_C_F0123_v1](../../claims/Yin_C_F0123_v1.md), [Yin_C_F0124_v2](../../claims/Yin_C_F0124_v2.md), [Yin_C_F0126_v2](../../claims/Yin_C_F0126_v2.md), [Yin_C_F0164_v1](../../claims/Yin_C_F0164_v1.md), [Yin_C_F0172_v1](../../claims/Yin_C_F0172_v1.md), [Yin_C_F0095_v1](../../claims/Yin_C_F0095_v1.md), [Yin_L_F0036_v1](../../ledger/Yin_L_F0036_v1.md), [Yin_L_F0054_v1](../../ledger/Yin_L_F0054_v1.md), [NS06-U004](../literature/NS06/Yin_U004.md#ns06-u004), [MS24-U001](../literature/MS24/Yin_U001.md#ms24-u001) and [AK20-U001](../literature/AK20/Yin_U001.md#ak20-u001)), checking statement equivalence, transitions and dependency acyclicity across the entire batch.
  Only after finalizing all seven independent mathematical verdicts did the reviewer read [Yin_R_F0392_v2](Yin_R_F0392_v2.md) solely to align with R-family formatting and binding conventions.
- Verification and limits: every derivation, sign, adjoint, inner-product convention, operator order, matrix identity, norm and trace inequality, limit interchange, contour and circle-mean integral, counterexample calculation, edge case (\(n=0\), \(m=1\), all \(a_j=0\), \(q=0\), \(r(\eta)=0\), singular and nonnormal matrices, degenerate \(\eta\), \([P,w]=0\) versus \([P,w]\ne 0\), and boundary cases), statement equivalence against predecessors, and acyclicity of the dependency graph was verified analytically from scratch, supplemented by read-only pure-Python finite-dimensional sanity checks on the variational trial identity of `Yin_C_F0182_v2`, the resolvent and Hessian identities of `Yin_C_F0125_v2`, and the derivative thresholds of Obstruction 1 in `Yin_L_F0079_v3`.
  No formal machine-checked verification was performed; accepted external source units ([NS06-U004](../literature/NS06/Yin_U004.md#ns06-u004), [MS24-U001](../literature/MS24/Yin_U001.md#ms24-u001) and [AK20-U001](../literature/AK20/Yin_U001.md#ak20-u001)) were checked at their recorded statements, normalizations and applicability boundaries without re-auditing original published proofs, and previously reviewed project dependencies were checked at their exact cited interfaces rather than re-auditing their internal proofs.
- Targets and scope: complete whole-proof independent review of the six revised Claims (`Yin_C_F0121_v2`, `Yin_C_F0182_v2`, `Yin_C_F0125_v2`, `Yin_C_F0127_v4`, `Yin_C_F0171_v2`, `Yin_C_F0170_v2`) and complete audit of the proof-version transition summary and structural-obstruction accounts in `Yin_L_F0079_v3`.
  The preserved earlier reviews [Yin_R_F0392_v1](Yin_R_F0392_v1.md) and [Yin_R_F0392_v2](Yin_R_F0392_v2.md) remain untouched at their original scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Yin_C_F0121_v2 finding](#c-f0121-v2-finding) | independently reviewed |
| [Yin_C_F0182_v2 finding](#c-f0182-v2-finding) | independently reviewed |
| [Yin_C_F0125_v2 finding](#c-f0125-v2-finding) | independently reviewed |
| [Yin_C_F0127_v4 finding](#c-f0127-v4-finding) | independently reviewed |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | independently reviewed |
| [Yin_C_F0170_v2 finding](#c-f0170-v2-finding) | independently reviewed |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Yin_C_F0121_v2 finding](#c-f0121-v2-finding) | [Yin_C_F0121_v2 statement](../../claims/Yin_C_F0121_v2.md#statement) | Exact strictly positive selfadjoint matrix-inequality minimum, strict-positivity equivalence, unique minimizer, strict-domain nonattainment and positive determinant packaging, including n=0. |
| [Yin_C_F0121_v2 finding](#c-f0121-v2-finding) | [Yin_C_F0121_v2 argument](../../claims/Yin_C_F0121_v2.md#argument) | Complete revised proof: Schur complement, Fock square completion, strict-positivity equivalence, four-line Fock Cauchy--Schwarz proof of q<=R, strict concavity of the segment derivative h(t) for global minimality and uniqueness, value identification, strict-domain nonattainment and determinant packaging. |
| [Yin_C_F0121_v2 finding](#c-f0121-v2-finding) | [Yin_C_F0119 affine Dyson primitive](../../claims/Yin_C_F0119_v1.md#yin_c_f0119) | Direct dependency interface checked for the selfadjoint operator-valued Dyson equation and logarithmic-determinant primitive continued across the real spectral gap. |
| [Yin_C_F0121_v2 finding](#c-f0121-v2-finding) | [NS06-U004 semicircular moments](../literature/NS06/Yin_U004.md#ns06-u004) | Accepted external source unit checked for the color-preserving noncrossing-pairing joint moment formula used in the Fock GNS isomorphism. |
| [Yin_C_F0121_v2 finding](#c-f0121-v2-finding) | [Yin_C_F0121_v1 final theorem](../../claims/Yin_C_F0121_v1.md#minimum-over-all-matrix-supersolutions) | Preserved v1 comparison checking exact mathematical equivalence of the final matrix-supersolution statement, hypotheses and exclusions. |
| [Yin_C_F0182_v2 finding](#c-f0182-v2-finding) | [Yin_C_F0182_v2 statement](../../claims/Yin_C_F0182_v2.md#statement) | Exact common positive coordinates, pointwise quadratic-energy and objective inequalities, exact commutation equality characterization [P,w]=0, strict example and coincidence cases. |
| [Yin_C_F0182_v2 finding](#c-f0182-v2-finding) | [Yin_C_F0182_v2 argument](../../claims/Yin_C_F0182_v2.md#argument) | Complete revised proof via explicit eigenbasis trial matrix X_{jk}=(2p_k/(p_j+p_k))w_{jk} in the inner quadratic maximization, necessary-and-sufficient equality proof, strict counterexample and coincidence checks. |
| [Yin_C_F0182_v2 finding](#c-f0182-v2-finding) | [Yin_C_F0164 bijection and norm bound](../../claims/Yin_C_F0164_v1.md#argument) | Direct dependency interface checked for the strict domain B_eta, bijection R to b_R, and Hilbert--Schmidt norm bound on Psi. |
| [Yin_C_F0182_v2 finding](#c-f0182-v2-finding) | [Yin_C_F0126_v2 inner quadratic form](../../claims/Yin_C_F0126_v2.md#regularized-objective-and-strict-concavity-of-the-inner-quadratic-form) | Direct dependency interface checked at epsilon=1 and selfadjoint coefficients for strict positivity, symmetry and maximization characterization of q_gen(R). |
| [Yin_C_F0182_v2 finding](#c-f0182-v2-finding) | [Yin_C_F0126_v2 statement](../../claims/Yin_C_F0126_v2.md#statement) | Direct comparison interface checked for the zero-mean determinant consequence in the coincidence examples. |
| [Yin_C_F0182_v2 finding](#c-f0182-v2-finding) | [Yin_C_F0124_v2 statement](../../claims/Yin_C_F0124_v2.md#statement) | Direct comparison interface checked for the centered strict Hilbert--Schmidt determinant recovery in the zero-mean example. |
| [Yin_C_F0182_v2 finding](#c-f0182-v2-finding) | [Yin_L_F0054 implication limit](../../ledger/Yin_L_F0054_v1.md#limit-of-the-implication) | Direct comparison interface checked for the retained boundary concerning the reverse infimum inequality. |
| [Yin_C_F0182_v2 finding](#c-f0182-v2-finding) | [Yin_C_F0182_v1 statement](../../claims/Yin_C_F0182_v1.md#statement) | Preserved v1 comparison checking unchanged inequalities and examples plus explicitly disclosed sharpening of [P,w]=0 from sufficient to necessary and sufficient. |
| [Yin_C_F0125_v2 finding](#c-f0125-v2-finding) | [Yin_C_F0125_v2 statement](../../claims/Yin_C_F0125_v2.md#statement) | Exact ordered matrix minimax formula for strictly Hilbert--Schmidt-positive covariance and arbitrary selfadjoint drift, centered duality reduction and negative-direction obstruction. |
| [Yin_C_F0125_v2 finding](#c-f0125-v2-finding) | [Yin_C_F0125_v2 argument](../../claims/Yin_C_F0125_v2.md#argument) | Complete revised proof: positive regularization and interior maximizers, direct M_m(C) row-column contraction for uniqueness of V_epsilon(U), positive-map power decay for r(eta S_R)<1, matrix reduced Hessian and strict convexity, Dyson identification, zero-regularization limit, centered recovery and exact obstruction. |
| [Yin_C_F0125_v2 finding](#c-f0125-v2-finding) | [Yin_C_F0119 affine Dyson primitive](../../claims/Yin_C_F0119_v1.md#yin_c_f0119) | Direct dependency interface checked for half-plane resolvent uniqueness and logarithmic primitive after D^{-1/2} congruence. |
| [Yin_C_F0125_v2 finding](#c-f0125-v2-finding) | [MS24-U001 determinant conventions](../literature/MS24/Yin_U001.md#ms24-u001) | Accepted external source unit checked for bounded determinant multiplicativity and the standard semicircular log-determinant value -1/2. |
| [Yin_C_F0125_v2 finding](#c-f0125-v2-finding) | [Yin_L_F0036 analytic dependency review](../../ledger/Yin_L_F0036_v1.md) | Direct dependency interface checked for bounded Fuglede--Kadison determinant multiplicativity including singular factors. |
| [Yin_C_F0125_v2 finding](#c-f0125-v2-finding) | [Yin_C_F0120 centered capacity](../../claims/Yin_C_F0120_v1.md#yin_c_f0120) | Direct dependency interface checked for the centered capacity identity matching the a=0 reduction. |
| [Yin_C_F0125_v2 finding](#c-f0125-v2-finding) | [Yin_C_F0126_v2 statement](../../claims/Yin_C_F0126_v2.md#statement) | Alternative centered capacity interface checked for the a=0 reduction. |
| [Yin_C_F0125_v2 finding](#c-f0125-v2-finding) | [Yin_C_F0125_v1 adopted continuation](../../claims/Yin_C_F0125_v1.md#matrix-positive-hs-minimax) | Preserved v1 comparison checking exact mathematical equivalence of equations (22)-(29). |
| [Yin_C_F0125_v2 finding](#c-f0125-v2-finding) | [Yin_C_F0125_v1 obstruction](../../claims/Yin_C_F0125_v1.md#negative-hs-minimax-obstruction) | Preserved v1 comparison checking exact mathematical equivalence of the negative-direction obstruction and coercivity-loss example. |
| [Yin_C_F0127_v4 finding](#c-f0127-v4-finding) | [Yin_C_F0127_v4 statement](../../claims/Yin_C_F0127_v4.md#statement) | Exact attainment, critical-point and bounded-inverse equivalence, uniqueness formulas and reused affiliated-L2 restatement, verified to match Yin_C_F0127_v1, Yin_C_F0127_v2 and Yin_C_F0127_v3. |
| [Yin_C_F0127_v4 finding](#c-f0127-v4-finding) | [Yin_C_F0127_v4 argument](../../claims/Yin_C_F0127_v4.md#argument) | Complete revised proof: one-step signed-projection trace proof of K=W=P=0 via e_+-e_-, direct geometric power decay and telescoping for Psi, Fock GNS isomorphism, exact factorization, direct Fock power identities and norm-convergent inversions, spectral permanence, orthogonal Fock-level vacuum expectations, spectrum tests and positive-pencil relation. |
| [Yin_C_F0127_v4 finding](#c-f0127-v4-finding) | [Yin_C_F0126_v2 argument](../../claims/Yin_C_F0126_v2.md#argument) | Direct dependency interface checked for smoothness and strict concavity of the inner quadratic maximum at epsilon=1 and for bounded-inverse attainment. |
| [Yin_C_F0127_v4 finding](#c-f0127-v4-finding) | [NS06-U004 semicircular moments](../literature/NS06/Yin_U004.md#ns06-u004) | Accepted external source unit checked for the color-preserving noncrossing-pairing joint moment formula used in the Fock GNS isomorphism. |
| [Yin_C_F0127_v4 finding](#c-f0127-v4-finding) | [Yin_C_F0095 matrix rational L2 criterion](../../claims/Yin_C_F0095_v1.md#yin_c_f0095) | Direct dependency interface checked for the reused affiliated-L2 invertibility equivalence and canonical-sequence divergence test. |
| [Yin_C_F0127_v4 finding](#c-f0127-v4-finding) | [Yin_C_F0121_v2 statement](../../claims/Yin_C_F0121_v2.md#statement) | Direct comparison interface checked for the concluding positive-pencil relation between q=E(S^{-1}) and R_*=E(S^{-2}), verified acyclic because Yin_C_F0121_v2 does not depend on Yin_C_F0127. |
| [Yin_C_F0127_v4 finding](#c-f0127-v4-finding) | [Yin_C_F0127_v1 statement](../../claims/Yin_C_F0127_v1.md#statement) | Preserved v1 comparison checking unchanged statement, hypotheses and scope. |
| [Yin_C_F0127_v4 finding](#c-f0127-v4-finding) | [Yin_C_F0127_v2 statement](../../claims/Yin_C_F0127_v2.md#statement) | Preserved v2 comparison checking verbatim identical statement and scope. |
| [Yin_C_F0127_v4 finding](#c-f0127-v4-finding) | [Yin_C_F0127_v3 statement](../../claims/Yin_C_F0127_v3.md#statement) | Preserved v3 comparison checking verbatim identical statement and verified resolution of the two minor notational clarifications. |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | [Yin_C_F0171_v2 statement](../../claims/Yin_C_F0171_v2.md#statement) | Exact six-part statement covering stable resolvent certificates, rho=0 spectral region and exterior potential, contour Brown masses, circle means and atom limits, regularized kernel-mass limits and deterministic-eigenvalue atom localization. |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | [Yin_C_F0171_v2 argument](../../claims/Yin_C_F0171_v2.md#argument) | Complete revised proof across Sections 1-6, including elementary positive-map power decay for r(Psi_g)<1 in Section 1 and direct bounded determinant multiplicativity in Section 6 Step 3. |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | [Yin_C_F0126_v2 statement](../../claims/Yin_C_F0126_v2.md#statement) | Direct dependency interface checked for the unrestricted variational objective, real-linear positive definite inner solve and regularized minimizer. |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | [Yin_C_F0127_v4 argument](../../claims/Yin_C_F0127_v4.md#argument) | Direct dependency interface checked for critical-point equations, stationary identities and bounded-invertibility equivalence with uniqueness. |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | [Yin_C_F0127_v4 statement](../../claims/Yin_C_F0127_v4.md#statement) | Direct dependency interface checked for uniqueness of the minimizer and expected inverse in Section 1. |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | [Yin_C_F0123 Brown measure boundary](../../claims/Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) | Direct dependency interface checked for compactly supported Brown logarithmic potential representation, normalization and inclusion of Brown support in the operator spectrum. |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | [MS24-U001 determinant conventions](../literature/MS24/Yin_U001.md#ms24-u001) | Accepted external source unit checked for bounded Fuglede--Kadison determinant multiplicativity and matrix-factor normalization. |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | [Yin_L_F0036 analytic dependency review](../../ledger/Yin_L_F0036_v1.md) | Direct dependency interface checked for bounded multiplicativity with invertible matrix factors on bounded operators. |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | [Yin_C_F0171_v1 statement](../../claims/Yin_C_F0171_v1.md#statement) | Preserved v1 comparison checking unchanged scope, hypotheses and distinctions. |
| [Yin_C_F0171_v2 finding](#c-f0171-v2-finding) | [Yin_C_F0171_v1 argument](../../claims/Yin_C_F0171_v1.md#argument) | Preserved v1 comparison checking equivalence of all six theorem components and Section 1 and Section 6 Step 3 replacements. |
| [Yin_C_F0170_v2 finding](#c-f0170-v2-finding) | [Yin_C_F0170_v2 statement](../../claims/Yin_C_F0170_v2.md#statement) | Exact four-part statement for centered zero-pseudo-covariance pencils: concave radial envelope, radial distribution function and density bounds, regularized-minimizer slope reconstruction and exact spectral disk. |
| [Yin_C_F0170_v2 finding](#c-f0170-v2-finding) | [Yin_C_F0170_v2 argument](../../claims/Yin_C_F0170_v2.md#argument) | Complete revised proof across Sections 1-5, including specialization of Yin_C_F0171_v2 Section 2 at a_0=0 in Section 4 and direct P_epsilon>0 normalization check from Yin_C_F0126_v2 in Section 3. |
| [Yin_C_F0170_v2 finding](#c-f0170-v2-finding) | [Yin_C_F0126_v2 argument](../../claims/Yin_C_F0126_v2.md#argument) | Direct dependency interface checked for unregularized and regularized variational formulas, inner solve and strict positivity of P_epsilon. |
| [Yin_C_F0170_v2 finding](#c-f0170-v2-finding) | [Yin_C_F0123 Brown measure boundary](../../claims/Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) | Direct dependency interface checked for compactly supported Brown logarithmic potential representation and normalization. |
| [Yin_C_F0170_v2 finding](#c-f0170-v2-finding) | [Yin_C_F0172 positive-capacity atomlessness](../../claims/Yin_C_F0172_v1.md#2-positive-covariance-capacity-excludes-every-brown-atom-for-every-mean) | Direct dependency interface checked for removal of the origin atom when cap(eta)>0. |
| [Yin_C_F0170_v2 finding](#c-f0170-v2-finding) | [Yin_C_F0171_v2 rho=0 spectral region](../../claims/Yin_C_F0171_v2.md#2-explicit-spectral-regions-and-exterior-potential-when-rho0) | Direct dependency interface checked for specialization to a_0=0 yielding the spectral disk and exterior potential, verified acyclic because Yin_C_F0171_v2 does not depend on Yin_C_F0170. |
| [Yin_C_F0170_v2 finding](#c-f0170-v2-finding) | [AK20-U001 related-work source reading](../literature/AK20/Yin_U001.md#ak20-u001) | Non-dependency related-work comparison checked for flatness hypotheses and passage locators. |
| [Yin_C_F0170_v2 finding](#c-f0170-v2-finding) | [Yin_C_F0170_v1 statement](../../claims/Yin_C_F0170_v1.md#statement) | Preserved v1 comparison checking unchanged scope, hypotheses and non-assertions. |
| [Yin_C_F0170_v2 finding](#c-f0170-v2-finding) | [Yin_C_F0170_v1 argument](../../claims/Yin_C_F0170_v1.md#argument) | Preserved v1 comparison checking equivalence of all four parts and removal of the duplicate Section 4 spectral-disk derivation. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_L_F0079_v3 proof-simplification ledger](../../ledger/Yin_L_F0079_v3.md) | Complete audit of all eight proof-version transition rows, current assessment status descriptions, all three structural obstructions and the refined Obstruction 1 consequence wording. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_L_F0079_v1 proof-simplification ledger](../../ledger/Yin_L_F0079_v1.md) | Preserved v1 ledger comparison checking preservation of earlier content and lineage across v1, v2 and v3. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_L_F0079_v2 proof-simplification ledger](../../ledger/Yin_L_F0079_v2.md) | Preserved v2 ledger comparison checking accurate expansion to six newly revised Claims and exact wording refinement in Obstruction 1. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_C_F0126_v2 argument](../../claims/Yin_C_F0126_v2.md#argument) | Cross-checked against the transition table and Obstructions 1 and 2. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_C_F0124_v2 argument](../../claims/Yin_C_F0124_v2.md#argument) | Cross-checked against the transition table and Obstruction 2. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_C_F0127_v4 argument](../../claims/Yin_C_F0127_v4.md#argument) | Cross-checked against the transition table and Obstruction 3 comparison. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_C_F0121_v2 argument](../../claims/Yin_C_F0121_v2.md#argument) | Cross-checked against the transition table entry for strictly positive selfadjoint pencils. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_C_F0182_v2 argument](../../claims/Yin_C_F0182_v2.md#argument) | Cross-checked against the transition table entry for pointwise order of quadratic energies. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_C_F0125_v2 argument](../../claims/Yin_C_F0125_v2.md#argument) | Cross-checked against the transition table entry for matrix positive-HS ordered minimax. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_C_F0171_v2 argument](../../claims/Yin_C_F0171_v2.md#argument) | Cross-checked against the transition table entry for stable resolvent certificates and Brown formulas. |
| [Yin_L_F0079_v3 finding](#l-f0079-v3-finding) | [Yin_C_F0170_v2 argument](../../claims/Yin_C_F0170_v2.md#argument) | Cross-checked against the transition table entry for centered zero-pseudo-covariance radial Brown measure and spectral disk. |

<a id="c-f0121-v2-finding"></a>
## Finding for Yin_C_F0121_v2: strictly positive selfadjoint affine pencils via direct Fock Cauchy--Schwarz and strict concavity of the segment derivative

Verdict: **PASS (complete revised proof verified with no mathematical defects, gaps, sign errors, or unstated assumptions; two minor non-blocking notational observations noted below)**.

### Statement equivalence and dependency interfaces for Yin_C_F0121_v2

The statement in [Yin_C_F0121_v2](../../claims/Yin_C_F0121_v2.md#statement) is mathematically identical to the final matrix-supersolution theorem in [Yin_C_F0121_v1](../../claims/Yin_C_F0121_v1.md#minimum-over-all-matrix-supersolutions) (explicitly designated in [Yin_C_F0121_v1](../../claims/Yin_C_F0121_v1.md#statement) as the Claim's final statement).
It preserves the exact setting of selfadjoint matrices \(a_0,\ldots,a_n\in M_m(\mathbb C)\) with \(n\ge 0\), unnormalized finite matrix traces, \(\varphi_m=\operatorname{tr}_m\otimes\tau\), equivalence of strict positivity \(S\ge\gamma I\) (\(\gamma>0\)) with \(\mathcal B_{\mathrm{str}}\ne\varnothing\), the variational identities (2) and (4) for \(J(R)\) and \(P(R)\), unique attainment over \(\mathcal B\) at \(q=E(S^{-1})\) satisfying \(F(q)=0\) and \(q\le R\) for every \(R\in\mathcal B\), nonattainment over \(\mathcal B_{\mathrm{str}}\), the strictly negative sign flip, and exclusion of indefinite and zero-spectrum positive pencils.

Both direct dependency interfaces match without circularity:

- [Yin_C_F0119](../../claims/Yin_C_F0119_v1.md#yin_c_f0119) (specifically the selfadjoint \(m\times m\) specialization in Basic Checks item 3 and the upper half-plane Dyson equation and logarithmic primitive) supplies \((zI_m-a_0-\eta(G(z)))G(z)=I_m\) on \(\mathbb C_+\) (including \(n=0\)), which continues analytically across the real spectral gap \((-\infty,\gamma)\) of \(S\ge\gamma I\) where \(G(t)=-q(t)<0\) is invertible, and supplies the \(\varepsilon\downarrow 0\) primitive at \(G(i\varepsilon)\to -q\).
- [NS06-U004](../literature/NS06/Yin_U004.md#ns06-u004) supplies the color-preserving noncrossing-pairing formula for joint moments of freely independent standard semicircular elements, matching \(s_j^{\mathcal F}=\ell_j+\ell_j^*\) on \(\mathcal F(\mathbb C^n)\).
- `Yin_C_F0121_v2` has no dependency on `Yin_C_F0127`, confirming that the concluding comparison remark in `Yin_C_F0127_v4` introduces no cycle.

### Step-by-step mathematical verification of Yin_C_F0121_v2

1. **Schur complement, \(n=0\) edge case and Fock square completion (equation (6)).**
   Congruence of \(L(R)\) by \(\left(\begin{smallmatrix}I_m&-R^{-1}\\0&I_m\end{smallmatrix}\right)\) yields \(\operatorname{diag}(F(R),R)\) for every \(R>0\), establishing equivalence of \(L(R)\ge 0\) with \(F(R)\ge 0\) and of \(L(R)>0\) with \(F(R)>0\), as well as convexity of \(\mathcal B\) and \(\mathcal B_{\mathrm{str}}\).
   When \(n=0\), \(\eta=0\), \(S=a_0\otimes 1\) and \(F(R)=a_0-R^{-1}\), so strict feasibility implies \(a_0\ge R^{-1}+\delta I_m>\delta I_m\); conversely \(S\ge\gamma I\) gives \(a_0\ge\gamma I_m\), \(q(t)=(a_0-tI_m)^{-1}\in\mathcal B_{\mathrm{str}}\) for \(0<t<\gamma\), \(q=a_0^{-1}\in\mathcal B\) with \(F(q)=0\), and \(a_0\ge R^{-1}\Rightarrow q=a_0^{-1}\le R\) by operator antitonicity of inversion.
   When \(n\ge 1\), the GNS unitary \(V:L^2(\mathcal N,\tau)\to\mathcal F(\mathbb C^n)\) and faithful normal \(*\)-isomorphism \(\pi(x)=V\lambda(x)V^*\) satisfy \(\pi(s_j)=\ell_j+\ell_j^*\) and \(\langle u,E(X)v\rangle=\langle u\otimes\Omega,\pi_m(X)(v\otimes\Omega)\rangle\) with inner products conjugate-linear in the first slot and linear in the second slot.
   For any \(R>0\), \(c_j=R^{1/2}a_jR^{1/2}=c_j^*\) and \(T=\sum_{j=1}^n c_j\otimes\ell_j\) satisfy \(T^*T=(R^{1/2}\eta(R)R^{1/2})\otimes 1_{\mathcal F}\) and \(T+T^*=\sum_{j=1}^n c_j\otimes s_j^{\mathcal F}\), and substituting \(R^{1/2}a_0R^{1/2}=I_m+R^{1/2}\eta(R)R^{1/2}+R^{1/2}F(R)R^{1/2}\) verifies the exact square completion (6) (including the degenerate case where all \(a_j=0\) and \(T=0\)).

2. **Strict-positivity equivalence (equation (7)).**
   If \(R\in\mathcal B_{\mathrm{str}}\), then \(F(R)\ge\delta I_m\) for some \(\delta>0\); dropping \((I+T)^*(I+T)\ge 0\) in (6), conjugating by \(R^{-1/2}\otimes 1_{\mathcal F}\) and using faithfulness of the \(*\)-isomorphism \(\pi_m\) gives \(S\ge\delta I>0\) in \(M_m(\mathcal N)\subseteq M_m(M)\).
   Conversely, if \(S\ge\gamma I\) (\(\gamma>0\)), then for \(0\le t<\gamma\) the operator \(S-tI\ge(\gamma-t)I>0\) is boundedly invertible and \(q(t)=E((S-tI)^{-1})\ge\|S-tI\|^{-1}I_m>0\).
   Because \((zI_m-a_0-\eta(G(z)))G(z)=I_m\) is holomorphic on the connected open domain \(\mathbb C\setminus[\gamma,\|S\|]\) and holds on \(\mathbb C_+\) by `Yin_C_F0119`, evaluating at \(z=t\in[0,\gamma)\) where \(G(t)=-q(t)\) is invertible gives \(q(t)^{-1}=a_0-tI_m-\eta(q(t))\), i.e. \(F(q(t))=tI_m\) in (7), so \(q(t)\in\mathcal B_{\mathrm{str}}\) for \(t\in(0,\gamma)\) and \(q=q(0)\in\mathcal B\) with \(F(q)=0\).

3. **Four-line Fock Cauchy--Schwarz proof of \(q\le R\) (equations (8)--(9)).**
   For \(S\ge\gamma I\), \(n\ge 1\) and any \(R\in\mathcal B\), \(F(R)\ge 0\) gives \((I+T)^*(I+T)\le\pi_m((R^{1/2}\otimes 1)S(R^{1/2}\otimes 1))\) in (8).
   Since \(T^*=\sum_{j=1}^n c_j\otimes\ell_j^*\) kills \(\mathbb C^m\otimes\Omega\), \((I+T)^*(w\otimes\Omega)=w\otimes\Omega\) holds for every \(w\in\mathbb C^m\), without requiring any invertibility or contraction bound on \(I+T\).
   Setting \(w=R^{1/2}v\) and \(\zeta=\pi_m((R^{1/2}\otimes 1)S(R^{1/2}\otimes 1))^{-1}(w\otimes\Omega)=(R^{-1/2}\otimes 1_{\mathcal F})\pi_m(S)^{-1}(v\otimes\Omega)\) gives \(\langle w\otimes\Omega,\zeta\rangle=\langle v,E(S^{-1})v\rangle=\langle v,qv\rangle\ge 0\) (hence also \(\langle\zeta,w\otimes\Omega\rangle=\langle v,qv\rangle\)).
   Chain (9) is completely verified: \(\langle v,qv\rangle^2=|\langle(I+T)^*(w\otimes\Omega),\zeta\rangle|^2=|\langle w\otimes\Omega,(I+T)\zeta\rangle|^2\le\|w\otimes\Omega\|^2\langle\zeta,(I+T)^*(I+T)\zeta\rangle\le\|w\|^2\langle\zeta,\pi_m((R^{1/2}\otimes 1)S(R^{1/2}\otimes 1))\zeta\rangle=\langle v,Rv\rangle\langle v,qv\rangle\).
   For every nonzero \(v\in\mathbb C^m\), \(\langle v,qv\rangle>0\) permits division, yielding \(\langle v,qv\rangle\le\langle v,Rv\rangle\) and hence \(q\le R\) for every \(R\in\mathcal B\).

4. **Simultaneous global minimality and strict uniqueness (equations (10)--(11)).**
   Trace symmetry \(\operatorname{Tr}(\eta(X)Y)=\operatorname{Tr}(X\eta(Y))\) gives \(DJ(R)[Y]=\operatorname{Tr}(F(R)Y)\) for Hermitian \(Y\).
   For any \(R\in\mathcal B\) with \(R\ne q\), \(Y=R-q\) satisfies \(Y\ge 0\) and \(Y\ne 0\), and \(R_t=q+tY>0\) on a neighborhood of \([0,1]\).
   Differentiating \(h(t)=\frac{d}{dt}J(R_t)=\operatorname{Tr}(F(R_t)Y)\) twice yields \(\frac{d^2}{dt^2}F(R_t)=-2R_t^{-1}YR_t^{-1}YR_t^{-1}\) and by trace cyclicity \(h''(t)=-2\operatorname{Tr}((R_t^{-1/2}YR_t^{-1/2})^3)\).
   Because \(R_t^{-1/2}YR_t^{-1/2}\) is positive semidefinite and nonzero, its cube has strictly positive trace, so \(h''(t)<0\) on \([0,1]\).
   At the endpoints, \(h(0)=\operatorname{Tr}(F(q)Y)=0\) and \(h(1)=\operatorname{Tr}(Y^{1/2}F(R)Y^{1/2})\ge 0\), so strict concavity forces \(h(t)>(1-t)h(0)+th(1)\ge 0\) on \((0,1)\) and \(J(R)-J(q)=\int_0^1 h(t)\,dt>0\), proving both global minimality and strict uniqueness on \(\mathcal B\) simultaneously (including \(n=0\) and \(m=1\)).

5. **Value identification, strict-domain nonattainment and determinant packaging.**
   Taking \(\varepsilon\downarrow 0\) in the selfadjoint primitive of `Yin_C_F0119` with \(G(i\varepsilon)\to -q\) (invertible) gives \(m\log\Delta_{\varphi_m}(S)=-\log\det q+\frac12\operatorname{Tr}(q\eta(q))\), and tracing \((a_0-\eta(q))q=I_m\) yields \(\operatorname{Tr}(a_0q)=m+\operatorname{Tr}(\eta(q)q)\), identifying this value with \(J(q)\).
   Norm continuity of inversion gives \(q(t)\in\mathcal B_{\mathrm{str}}\to q\) as \(t\downarrow 0\), proving \(\inf_{\mathcal B_{\mathrm{str}}}J=J(q)\) while \(F(q)=0\) excludes \(q\) from \(\mathcal B_{\mathrm{str}}\), so the strict-domain infimum is unattained.
   For every \(R>0\), \(P(R)>0\) has \(\log\det P(R)=J(R)\) by \(\det\exp(X)=e^{\operatorname{Tr}X}\) and trace cyclicity, giving (4); negating \(S\) covers strictly negative pencils, and \(S=2+s\) with \(R=1\in\mathcal B\) confirms necessity of strict feasibility.

### Source completeness and minor non-blocking observations for Yin_C_F0121_v2

- **Source completeness:** both direct inputs (`Yin_C_F0119_v1` and `NS06-U004`) are explicitly cited with accurate anchors and scopes; no unverified external theorem or manuscript reference appears.
- **Minor non-blocking notational observations:** line 70 of the statement refers to the scalar boundary example \(2+s\) with \(b=1\in\mathcal B\), whereas line 214 uses the theorem's standing variable \(R=1\in\mathcal B\); line 173 writes \(F'(R_t)\) and \(F''(R_t)\) as shorthand for \(\frac{d}{dt}F(R_t)\) and \(\frac{d^2}{dt^2}F(R_t)\) immediately after specifying differentiation with respect to \(t\).
  Neither notation creates any ambiguity.

<a id="c-f0182-v2-finding"></a>
## Finding for Yin_C_F0182_v2: pointwise quadratic energy order and exact commutation equality via explicit eigenbasis trial matrix

Verdict: **PASS (complete revised proof verified with no mathematical defects, gaps, sign errors, or unstated assumptions; the disclosed sharpening of the equality condition to an exact equivalence is fully proved)**.

### Statement equivalence and dependency interfaces for Yin_C_F0182_v2

The statement in [Yin_C_F0182_v2](../../claims/Yin_C_F0182_v2.md#statement) preserves the exact positive coordinates, bijection, determinant-factor equality, quadratic energy inequalities \(0\le q_{\mathrm{HS}}(R)\le q_{\mathrm{gen}}(R)\), objective inequality \(\Phi_{\mathrm{HS}}(b_R)\le\Phi_{\mathrm{gen}}(R)\), strict example and coincidence cases of [Yin_C_F0182_v1](../../claims/Yin_C_F0182_v1.md#statement), and explicitly discloses its sharpening of \([P,w]=0\) from a sufficient equality condition to an exact necessary-and-sufficient characterization.
Leaving `Current assessment` unselected matches `Yin_C_F0182_v1`.

All direct interfaces match without circularity:

- [Yin_C_F0164](../../claims/Yin_C_F0164_v1.md#argument) supplies (for selfadjoint \(a_j\), including \(n=0\)) the strict domain \(\mathcal B_\eta\), the bijection \(R\mapsto b_R\) satisfying \(b_RRb_R-\eta(R)=I_m\) with inverse \(R_b=(\mathcal C_b-\eta)^{-1}(I_m)>0\), and the Hilbert--Schmidt bound \(\|\Psi\|_{2\to 2}<1\) for \(\Psi=\mathcal C_{b_R^{-1/2}}\eta\mathcal C_{b_R^{-1/2}}\).
- [Yin_C_F0126_v2](../../claims/Yin_C_F0126_v2.md#regularized-objective-and-strict-concavity-of-the-inner-quadratic-form) (at \(\varepsilon=1\), \(Q=R\), with selfadjoint \(a,a_j\) so \(a^*=a\) and \(\rho=\eta\)) supplies strict positivity and symmetry of \(B_{1,R}(Z)\) on \((M_m(\mathbb C),\langle\cdot,\cdot\rangle_{\mathbb R})\) and the unique-maximizer identity \(q_{\mathrm{gen}}(R)=\max_Z\{2\operatorname{Re}\operatorname{Tr}(aZ)-B_{1,R}(Z)\}\).
- [Yin_C_F0126_v2](../../claims/Yin_C_F0126_v2.md#statement), [Yin_C_F0124_v2](../../claims/Yin_C_F0124_v2.md#statement) and [Yin_L_F0054](../../ledger/Yin_L_F0054_v1.md#limit-of-the-implication) are used only in the zero-mean coincidence remark and the retained reverse-implication boundary, never inside the finite-dimensional proof of (6).

### Step-by-step mathematical verification of Yin_C_F0182_v2

1. **Congruence and variational transformation (equations (7)--(8)).**
   With \(b=b_R>0\), \(P=b^{1/2}Rb^{1/2}>0\), \(c=b^{-1/2}ab^{-1/2}=c^*\) and \(\Psi=\mathcal C_{b^{-1/2}}\eta\mathcal C_{b^{-1/2}}\), selfadjointness of \(b^{-1/2}a_jb^{-1/2}\) makes \(\Psi\) complex-linear, completely positive, adjoint-preserving and Hilbert--Schmidt selfadjoint; \(\|\Psi\|_{2\to 2}<1\) implies \(I+\Psi>0\) on Hilbert--Schmidt space.
   Setting \(w=b^{1/2}h_Rb^{1/2}\) transforms \((\mathcal C_b+\eta)h_R=a\) into \((I+\Psi)w=c\), forcing \(w=w^*\) and \(q_{\mathrm{HS}}(R)=\operatorname{Tr}(ah_R)=\langle c,w\rangle_{\mathbb R}=\langle w,(I+\Psi)w\rangle_{\mathbb R}\ge 0\) in (7).
   From \(bRb=H_R\), conjugating by \(b^{-1/2}\) gives \(b^{-1/2}H_Rb^{-1/2}=P\) and \(b^{-1/2}R^{-1}b^{-1/2}=P^{-1}\), so the bijection \(X=b^{1/2}Zb^{1/2}\) transforms the `Yin_C_F0126_v2` inner maximization cleanly into (8): \(q_{\mathrm{gen}}(R)=\max_{X\in M_m(\mathbb C)}\{2\langle c,X\rangle_{\mathbb R}-\langle X,K(X)+\Psi(X^*)\rangle_{\mathbb R}\}\) with \(K(X)=PXP^{-1}\), attained uniquely at \(X_{\mathrm{opt}}=b^{1/2}Z_Rb^{1/2}\) solving \(K(X_{\mathrm{opt}})+\Psi(X_{\mathrm{opt}}^*)=c\).

2. **Explicit eigenbasis trial matrix and exact quadratic evaluation (equations (9)--(11)).**
   In an orthonormal eigenbasis where \(P=\operatorname{diag}(p_1,\ldots,p_m)\) with \(p_j>0\), \(p_j+p_k>0\) everywhere, so \(X_{jk}:=\frac{2p_k}{p_j+p_k}w_{jk}\) is well-defined.
   Because \(w=w^*\), \((X^*)_{jk}=\overline{X_{kj}}=\frac{2p_j}{p_j+p_k}w_{jk}\), verifying \(X+X^*=2w\) and \((K(X))_{jk}=p_jX_{jk}p_k^{-1}=(X^*)_{jk}\), i.e. \(K(X)=X^*\) in (10).
   Defining \(y:=\frac{1}{2i}(X-X^*)=y^*\) gives \(X=w+iy\), \(X^*=w-iy\) and the exact entry formula \(y_{jk}=\frac{2(p_k-p_j)}{2i(p_j+p_k)}w_{jk}=\frac{i(p_j-p_k)}{p_j+p_k}w_{jk}\) (verified Hermitian and verified to satisfy \(w+iy=X\)).
   Because \(c,w,y,\Psi(w),\Psi(y)\) are all Hermitian, the traces \(\operatorname{Tr}(cy)\), \(\operatorname{Tr}(wy)\), \(\operatorname{Tr}(w\Psi(y))\) and \(\operatorname{Tr}(y\Psi(w))\) are real, so all \(i\)-cross terms vanish upon taking real parts: \(\langle c,X\rangle_{\mathbb R}=\langle c,w\rangle_{\mathbb R}\), \(\langle X,K(X)\rangle_{\mathbb R}=\operatorname{Re}\operatorname{Tr}((w-iy)^2)=\operatorname{Tr}(w^2)-\operatorname{Tr}(y^2)\), and \(\langle X,\Psi(X^*)\rangle_{\mathbb R}=\operatorname{Re}\operatorname{Tr}((w-iy)(\Psi(w)-i\Psi(y)))=\operatorname{Tr}(w\Psi(w))-\operatorname{Tr}(y\Psi(y))\).
   Substituting into (8) and using (7) yields \(q_{\mathrm{gen}}(R)\ge 2\langle c,w\rangle_{\mathbb R}-\langle w,(I+\Psi)w\rangle_{\mathbb R}+\langle y,(I+\Psi)y\rangle_{\mathbb R}=q_{\mathrm{HS}}(R)+\langle y,(I+\Psi)y\rangle_{\mathbb R}\ge q_{\mathrm{HS}}(R)\ge 0\) in (11), proving (6) together with (4)--(5) (including \(n=0\), \(m=1\) and \(a=0\)).

3. **Necessary-and-sufficient equality characterization, strict example and coincidence cases.**
   In the eigenbasis of \(P\), \(([P,w])_{jk}=(p_j-p_k)w_{jk}\) while \(y_{jk}=\frac{i(p_j-p_k)}{p_j+p_k}w_{jk}\), so \(y=0\iff[P,w]=0\).
   When \([P,w]\ne 0\), \(y\ne 0\) and \(I+\Psi>0\) force strict inequality \(q_{\mathrm{gen}}(R)>q_{\mathrm{HS}}(R)\) in (11); conversely, when \([P,w]=0\), \(K(w)=w\) and \(w^*=w\) give \(K(w)+\Psi(w^*)=(I+\Psi)w=c\), forcing \(X_{\mathrm{opt}}=w\) by uniqueness and hence \(q_{\mathrm{gen}}(R)=q_{\mathrm{HS}}(R)\).
   At \(\eta=0\), \(m=2\), \(a=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\) and \(R=\operatorname{diag}(1,4)\), direct calculation confirms \(b_R=\operatorname{diag}(1,1/2)\), \(Z_R=\left(\begin{smallmatrix}0&4\\1&0\end{smallmatrix}\right)\), \(h_R=\left(\begin{smallmatrix}0&2\\2&0\end{smallmatrix}\right)\), \(q_{\mathrm{gen}}(R)=5\), \(q_{\mathrm{HS}}(R)=4\) and \(\Phi_{\mathrm{gen}}(R)-\Phi_{\mathrm{HS}}(b_R)=\frac14\); the \(a=0\) and scalar selfadjoint coincidence calculations are also exact.

### Source completeness for Yin_C_F0182_v2

All relied-upon project inputs (`Yin_C_F0164_v1`, `Yin_C_F0126_v2`, `Yin_C_F0124_v2`, `Yin_L_F0054_v1`) are cited accurately with exact anchors and scopes; no unverified external result or manuscript reference appears, and no non-blocking defects were found.

<a id="c-f0125-v2-finding"></a>
## Finding for Yin_C_F0125_v2: matrix positive-HS ordered minimax via direct \(M_m(\mathbb C)\) row-column contraction

Verdict: **PASS (complete revised proof verified with no mathematical defects, gaps, sign errors, or unstated assumptions; one minor non-blocking prose clarification noted below)**.

### Statement equivalence and dependency interfaces for Yin_C_F0125_v2

The statement in [Yin_C_F0125_v2](../../claims/Yin_C_F0125_v2.md#statement) is mathematically identical to the adopted continuation in [Yin_C_F0125_v1](../../claims/Yin_C_F0125_v1.md#matrix-positive-hs-minimax) (equations (22)--(29)) together with [Exact Obstruction to Deleting Hilbert--Schmidt Positivity](../../claims/Yin_C_F0125_v1.md#negative-hs-minimax-obstruction), while preserving the unregistered historical coupled-diagonal draft untouched in `Yin_C_F0125_v1`.
Hypothesis (1) (strict Hilbert--Schmidt positivity of \(\eta\) on \(M_m(\mathbb C)\)), the functional \(\mathcal H_a(U,V)\), the ordered minimax (3) with attainment, finiteness, convexity and coercivity of the reduced objective, the absence of zero-regularization outer uniqueness or saddle-point interchange claims, the centered duality (4) and the \(2\times 2\) obstruction all match `v1` verbatim in mathematical content.

All direct dependency interfaces match without circularity:

- [Yin_C_F0119](../../claims/Yin_C_F0119_v1.md#yin_c_f0119) (selfadjoint \(m\times m\) uniqueness and logarithmic primitive) applies directly to \(-\widetilde S=-D^{-1/2}SD^{-1/2}\) at scalar parameter \(i\varepsilon\) (since negating \(\widetilde b_j\) leaves \(\widetilde\eta\) unchanged), giving \(\widetilde R=E[(i\varepsilon I_m-(-\widetilde S))^{-1}]=E[(\widetilde S+i\varepsilon I_m)^{-1}]\) as the unique solution of \(\widetilde R^{-1}=\widetilde a+i\varepsilon I_m-\widetilde\eta(\widetilde R)\) with \(\operatorname{Im}\widetilde R<0\), and supplying the exact regularized determinant primitive.
- [MS24-U001](../literature/MS24/Yin_U001.md#ms24-u001) and [Yin_L_F0036](../../ledger/Yin_L_F0036_v1.md) supply bounded Fuglede--Kadison determinant multiplicativity for invertible matrix congruence factors \(D^{1/2}\) (including singular \(\widetilde S\) in the \(\varepsilon\downarrow 0\) limit) and the semicircular log-determinant \(\log\Delta_\tau(s)=-\frac12\) used in the obstruction.
- [Yin_C_F0120](../../claims/Yin_C_F0120_v1.md#yin_c_f0120) (and equivalently the centered case of [Yin_C_F0126_v2](../../claims/Yin_C_F0126_v2.md#statement)) supplies the capacity identity \(\frac12\log\operatorname{cap}(\eta)-\frac m2\) matching (4).

### Step-by-step mathematical verification of Yin_C_F0125_v2

1. **Positive regularization, existence and interior stationary equation (equations (5)--(7)).**
   Strict Hilbert--Schmidt positivity (1) forces \(n\ge 1\) and \(D=\eta(I_m)=\sum_{j=1}^n b_j^2>0\) (a nonzero \(v\in\ker D\) satisfies \(b_jv=0\) for all \(j\), giving \(\eta(vv^*)=0\)).
   With \(K=\eta^{-1}>0\) on Hilbert--Schmidt space and \(K(D)=I_m\), direct expansion confirms \(\mathcal H_{a,\varepsilon}(U,V)-\mathcal H_a(U,V)=\varepsilon\operatorname{Tr}V-\frac12\varepsilon^2\operatorname{Tr}D\).
   Testing \(V=I_m\) (where \(|\det(U+iI_m)|\ge 1\)), upper semicontinuity of \(\log|\det(U+iV)|\) and quadratic dominance \(-\frac12\lambda_{\min}(K)\|V-\varepsilon D\|_2^2\) over \(m\log(\|U\|_2+\|V\|_2)\) prove existence of a maximizer over \(V\ge 0\) and uniform boundedness of maximizers for \(U\) in any compact set and \(\varepsilon\in[0,1]\).
   At a maximizer \(V\ge 0\) (\(\varepsilon>0\)), \(\det(U+iV)\ne 0\) and \(R=(U+iV)^{-1}=P-iQ\) satisfies both \(2iQ=R^*-R=R^*(R^{-1}-(R^*)^{-1})R=2iR^*VR\) and \(2iQ=R(R^{-1}-(R^*)^{-1})R^*=2iRVR^*\), proving \(Q=RVR^*=R^*VR\ge 0\) in (6) without assuming normality of \(R\).
   Differentiating in Hermitian directions \(\delta V\) gives gradient \(-K(V)+\varepsilon I_m+Q\); testing \(V+tA\) (\(A\ge 0\), \(t>0\)) and \((1+t)V\) gives \(C=K(V)-\varepsilon I_m-Q\ge 0\) and \(\operatorname{Tr}(CV)=0\).
   Applying the completely positive map \(\eta=K^{-1}\) yields \(V=\eta(Q)+\varepsilon D+\eta(C)\ge\varepsilon D>0\), forcing \(C=0\) and hence (7): \(V=\eta(Q)+\varepsilon D\).

2. **Direct \(M_m(\mathbb C)\) row-column contraction for uniqueness of \(V_\varepsilon(U)\) (equations (8)--(9)).**
   If \(V_1,V_2>0\) solve (7) with \(R_s=(U+iV_s)^{-1}=P_s-iQ_s\), then \(Q_1,Q_2>0\) by (6).
   From \(R_1^{-1}-R_2^{-1}=i\eta(Q_1-Q_2)\) and \((R_1^*)^{-1}-(R_2^*)^{-1}=-i\eta(Q_1-Q_2)\), the resolvent difference identity applied directly to \(R_1-R_2\) and to \(R_1^*-R_2^*\) keeps subscript \(1\) on the left and subscript \(2\) on the right in both identities: \(R_1-R_2=-iR_1\eta(Q_1-Q_2)R_2\) and \(R_1^*-R_2^*=iR_1^*\eta(Q_1-Q_2)R_2^*\).
   Subtracting the first from the second and dividing by \(2i\) yields (8): \(Q_1-Q_2=\frac12(R_1\eta(Q_1-Q_2)R_2+R_1^*\eta(Q_1-Q_2)R_2^*)\).
   Setting \(W=Q_1^{-1/2}(Q_1-Q_2)Q_2^{-1/2}\) and defining \(X_j,\widetilde X_j,Y_j,\widetilde Y_j\) as displayed produces (9): \(W=\frac12\sum_j X_jWY_j+\frac12\sum_j\widetilde X_jW\widetilde Y_j\).
   Direct expansion using \(b_j=b_j^*\), \(\eta(Q_s)=V_s-\varepsilon D\), \(R_sV_sR_s^*=R_s^*V_sR_s=Q_s\), \(\varepsilon D>0\) and invertibility of \(R_1,R_2\) verifies all four strict operator-norm bounds \(\sum_j X_jX_j^*<I_m\), \(\sum_j\widetilde X_j\widetilde X_j^*<I_m\), \(\sum_j Y_j^*Y_j<I_m\) and \(\sum_j\widetilde Y_j^*\widetilde Y_j<I_m\).
   The block row-column factorization gives \(\|\sum_j X_jWY_j\|\le\|\sum_j X_jX_j^*\|^{1/2}\|\sum_j Y_j^*Y_j\|^{1/2}\|W\|\) (and likewise for the tilded sum), forcing \(\|W\|<\|W\|\) unless \(W=0\), hence \(Q_1=Q_2\) and \(V_1=V_2\).

3. **Reduced Hessian, strict convexity and outer existence (equations (10)--(11)).**
   On Hermitian matrices, \(\mathcal S_R\), \(\mathcal T_R\) and \(\mathcal C_R\) preserve Hermiticity and are selfadjoint for the real trace pairing by cyclicity.
   From \(\eta\mathcal S_R(V)=\eta(Q)=V-\varepsilon D<V\) and positivity of \(\eta\mathcal S_R\), setting \(\theta=\|V^{-1/2}\eta\mathcal S_R(V)V^{-1/2}\|\in[0,1)\) gives \((\eta\mathcal S_R)^k(V)\le\theta^k V\) by induction, hence \(\|(\eta\mathcal S_R)^k\|=O(\theta^k)\) by dominating any Hermitian matrix by \(\alpha V\) and splitting general matrices into Hermitian parts, proving \(r(\eta\mathcal S_R)\le\theta<1\).
   Similarity \(\eta^{1/2}(\eta^{1/2}\mathcal S_R\eta^{1/2})\eta^{-1/2}=\eta\mathcal S_R\) on complex Hilbert--Schmidt space puts the spectrum of the selfadjoint operator \(\eta^{1/2}\mathcal S_R\eta^{1/2}\) in \((-1,1)\), giving \(K-\mathcal S_R>0\).
   Direct expansion with \(R=P-iQ\) gives \((\mathcal S_R-\mathcal T_R)(X)=2QXQ\ge 0\) for the trace pairing, so \(B=K-\mathcal T_R>0\).
   Differentiating (5) twice (verified both analytically and numerically) confirms \(\mathcal H_{UU}=B\), \(\mathcal H_{VV}=-B\) and \(\mathcal H_{UV}=+\mathcal C_R\); invertibility of \(-B\) plus global uniqueness of the positive solution of (7) makes \(U\mapsto V_\varepsilon(U)\) smooth via the implicit-function theorem and yields \(D^2F_{a,\varepsilon}(U)=B+\mathcal C_RB^{-1}\mathcal C_R>0\) in (10).
   Testing \(V=I_m\) yields the uniform lower bound (11), proving coercivity and unique outer attainment for \(\varepsilon>0\).

4. **Identification, zero-regularization limit, centered recovery and obstruction (equations (12), (4)).**
   Stationarity in \(U\) gives \(U=a-\eta(P)\), combining with (7) to \(R^{-1}=a+i\varepsilon D-\eta(R)\) with \(\operatorname{Im}R=-Q<0\).
   Congruence by \(D^{-1/2}\) matches `Yin_C_F0119` for \(-\widetilde S\) at \(i\varepsilon\), identifying \(R=E((S+i\varepsilon D)^{-1})\) and \(m\log\Delta_\varphi(S+i\varepsilon D)=-\log|\det R|+\frac12\operatorname{Re}\operatorname{Tr}(R\eta(R))\), which equals \(\mathcal H_{a,\varepsilon}(U,V)\) because \(\frac12\operatorname{Re}\operatorname{Tr}(R\eta(R))=\frac12\operatorname{Tr}(P\eta(P))-\frac12\operatorname{Tr}(Q\eta(Q))\), establishing (12).
   Local uniform convergence \(F_{a,\varepsilon}\to F_{a,0}\) on compact sets, uniform coercivity (11) with upper bound at \(U=0\), and monotone spectral convergence after \(D^{-1/2}\) congruence (using bounded multiplicativity for possibly singular \(\widetilde S\) from `MS24-U001` and `Yin_L_F0036`) yield (3) with attainment, finiteness and convexity.
   At \(a=0\), \(|\det(-U+iV)|=|\det((U+iV)^*)|=|\det(U+iV)|\) makes \(F_{0,0}\) even and convex, so \(U=0\) minimizes it; strict convexity/concavity under (1) gives unique positive optimizers \(V=Q^{-1}\) with \(\eta(Q)=Q^{-1}\) and common value \(-\log\det Q-\frac m2\), proving (4).
   In the \(2\times 2\) obstruction with \(Z=\operatorname{diag}(1,-1)\), \(X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), \(\eta(B)=ZBZ\) and \(a=tX\) (\(t>0\)), direct computation verifies \(K=\eta\), \(K(X)=-X\), \(\operatorname{Tr}(VZVZ)=(\alpha-\delta)^2+2\det V\), \(\max_{V\ge 0}\mathcal H_a(0,V)=-t^2-1\) at \(V=I_2\), \(S^2=(t^2+s^2)I_2\), \(\log\Delta_\varphi(S)=\frac12\tau\log(t^2+s^2)>-\frac12>-(1+t^2)/2\), and for \(U=uX\) (\(u\ne 0\)) with \(V\) diagonal in the \(X\)-eigenbasis having eigenvalues \(r,c/r\), \(\frac12\operatorname{Tr}(VZVZ)=c\) while \(|\det(U+iV)|=\sqrt{(u^2+r^2)(u^2+c^2/r^2)}\to+\infty\).

### Source completeness and minor non-blocking clarification for Yin_C_F0125_v2

- **Source completeness:** all direct project and external inputs (`Yin_C_F0119_v1`, `MS24-U001`, `Yin_L_F0036_v1`, `Yin_C_F0120_v1`, `Yin_C_F0126_v2`) are cited accurately with valid anchors and matching scopes; no manuscript reference appears.
- **Minor non-blocking prose clarification:** line 179 refers to \(\operatorname{Im}(A):=\frac{1}{2i}(A-A^*)\) as the "skew-Hermitian part" rather than the Hermitian imaginary part; the displayed formula \(\frac{1}{2i}(A-A^*)\) is Hermitian and is used consistently and correctly throughout the proof.

<a id="c-f0127-v4-finding"></a>
## Finding for Yin_C_F0127_v4: attainment, uniqueness and full-spectrum criterion via one-step signed-projection trace proof and direct Fock power decay

Verdict: **PASS (complete revised proof verified with no mathematical defects, gaps, sign errors, or unstated assumptions; the two minor notational clarifications noted in `Yin_R_F0392_v2` are also resolved)**.

### Statement equivalence and dependency interfaces for Yin_C_F0127_v4

The statement in [Yin_C_F0127_v4](../../claims/Yin_C_F0127_v4.md#statement) is verbatim identical to [Yin_C_F0127_v3](../../claims/Yin_C_F0127_v3.md#statement) and [Yin_C_F0127_v2](../../claims/Yin_C_F0127_v2.md#statement), and mathematically identical to [Yin_C_F0127_v1](../../claims/Yin_C_F0127_v1.md#statement).
All direct dependency interfaces (`Yin_C_F0126_v2`, `NS06-U004`, `Yin_C_F0095_v1`) match without circularity, and the concluding positive-pencil comparison with [Yin_C_F0121_v2](../../claims/Yin_C_F0121_v2.md#statement) is verified acyclic because `Yin_C_F0121_v2` uses only `Yin_C_F0119_v1` and `NS06-U004`.

### Step-by-step mathematical verification of Yin_C_F0127_v4

1. **One-step signed-projection trace proof of \(K=W=P=0\) (equations (3)--(6)).**
   From `Yin_C_F0126_v2` at \(\varepsilon=1\), \(Y_R\) is uniquely defined and smooth on \(\{R>0\}\), and holding \(Y=Y_R\) fixed in the envelope derivative at a critical point \(R>0\) yields \(R^{-1}=\eta^*(P)+R^{-1}Y^*H_RYR^{-1}\) in (3), where \(\eta^*(X)=\sum_{j=1}^n a_j^*Xa_j\) is now explicitly displayed on line 73.
   With \(U=H_R^{1/2}YR^{-1/2}\), \(K=I_m-U^*U\), \(W=I_m-UU^*\) and \(\Phi(X)=H_R^{-1/2}\eta(R^{1/2}XR^{1/2})H_R^{-1/2}\), we have \(P=H_R^{-1/2}WH_R^{-1/2}\), \(\Phi^*(Z)=R^{1/2}\eta^*(H_R^{-1/2}ZH_R^{-1/2})R^{1/2}\), \(\Phi(I_m)=I_m-H_R^{-1}\le(1-\delta)I_m\) with \(\delta=\|H_R\|^{-1}\in(0,1]\) in (4), and \(K=\Phi^*(W)\) in (5).
   For the new one-step merge, let \(e_+=\mathbf{1}_{(0,\infty)}(K)\) and \(e_-=\mathbf{1}_{(0,\infty)}(-K)\).
   These orthogonal spectral projections satisfy \((e_+-e_-)K=|K|\) (including when \(0\in\sigma(K)\)) and \(-I_m\le e_+-e_-\le I_m\).
   By positivity of \(\Phi\) and (4), \(B:=\Phi(e_+-e_-)\) is Hermitian and satisfies \(-(1-\delta)I_m\le-\Phi(I_m)\le B\le\Phi(I_m)\le(1-\delta)I_m\) (including \(n=0\) or \(\eta(R)=0\), where \(\delta=1\) and \(B=0\)).
   Writing \(W=W_+-W_-\) with \(W_\pm\ge 0\) and \(|W|=W_++W_-\) gives \(\operatorname{Tr}(BW)=\operatorname{Tr}(BW_+)+\operatorname{Tr}((-B)W_-)\le(1-\delta)\operatorname{Tr}(W_+)+(1-\delta)\operatorname{Tr}(W_-)=(1-\delta)\operatorname{Tr}|W|\).
   Testing (5) against the Hermitian matrix \(e_+-e_-\) gives \(\operatorname{Tr}|K|=\operatorname{Tr}((e_+-e_-)\Phi^*(W))=\operatorname{Tr}(\Phi(e_+-e_-)W)\le(1-\delta)\operatorname{Tr}|W|\).
   Because \(U\) is square, \(U^*U\) and \(UU^*\) have the same eigenvalues with multiplicities, so \(K\) and \(W\) are isospectral with multiplicities and \(\operatorname{Tr}|W|=\operatorname{Tr}|K|\).
   Since \(\delta>0\), \(\operatorname{Tr}|K|\le(1-\delta)\operatorname{Tr}|K|\) forces \(\operatorname{Tr}|K|=0\), hence \(|K|=0\) and \(K=0\); finiteness of \(m\) makes \(U\) unitary, giving \(W=0\), \(P=0\), invertibility of \(Y=H_R^{-1/2}UR^{1/2}\), and (6): \(R=Y^*(I_m+\eta(R))Y\) and \(a=Y^{-*}+\rho(Y^*)\).
   (In particular, when \(a=0\), \(Y_R=0\) gives \(K=W=I_m\) and \(\operatorname{Tr}|K|=m\le(1-\delta)m<m\), confirming that no critical point exists for any centered semicircular pencil.)

2. **Direct geometric power decay, Fock realization, norm-convergent inversions and vacuum identification (equations (7)--(16)).**
   With \(x_j=a_jY^*\) and \(\Psi(X)=\sum_{j=1}^n x_jXx_j^*\), right multiplication in (6) gives \(aY^*=I_m+\sum_{j=1}^n x_j^2\) and \(\Psi(H_R)=\eta(R)=H_R-I_m\le qH_R\) with \(q=1-\|H_R\|^{-1}\in[0,1)\).
   Induction (with \(0^0:=1\) at \(q=0\), where \(H_R=I_m\) and \(\Psi=0\)) gives \(0\le\Psi^k(I_m)\le\Psi^k(H_R)\le q^kH_R\) and norm-convergent telescoping \(\sum_{k=0}^\infty\Psi^k(I_m)=H_R\).
   The \(n=0\) case is verified directly, and for \(n\ge 1\) the Fock GNS isomorphism \(\pi_m\), exact factorization \(F_1F_2=\pi_m(S)(Y^*\otimes 1_{\mathcal F})\), direct power identities \(A_{\mathrm{ann}}^k(A_{\mathrm{ann}}^*)^k=\Psi^k(I_m)\otimes 1_{\mathcal F}\) and \((A_{\mathrm{cr}}^*)^kA_{\mathrm{cr}}^k=(\Psi^*)^k(I_m)\otimes 1_{\mathcal F}\) (now cleanly using \(X\in M_m(\mathbb C)\) rather than \(M\) as the dummy variable), geometric norm decay \(\|A_{\mathrm{ann}}^k\|\le q^{k/2}\|H_R\|^{1/2}\) and \(\|A_{\mathrm{cr}}^k\|\le q^{k/2}(\operatorname{Tr}H_R)^{1/2}\), absolutely norm-convergent inverses \(F_1^{-1}\) and \(F_2^{-1}\), spectral permanence in \(M_m(\mathcal N_{\mathcal F})\), orthogonal Fock-level vacuum expectations identifying \(Y=E((S^*)^{-1})\) and \(R=E((S^*S)^{-1})\), smoothness for \((1)\Rightarrow(2)\), `Yin_C_F0126_v2` for \((3)\Rightarrow(1)\), the `Yin_C_F0095` \(L^2\) equivalence, spectrum tests (15)--(16) and the positive-pencil identity \(R_*=q^2+q\eta(R_*)q\) are all verified completely.

### Source completeness for Yin_C_F0127_v4

All direct dependencies (`Yin_C_F0126_v2`, `NS06-U004`, `Yin_C_F0095_v1`) and comparison targets (`Yin_C_F0121_v2`, `Yin_C_F0127_v1/v2/v3`) are cited accurately with valid anchors; no manuscript reference appears, and no mathematical or notational defects remain.

<a id="c-f0171-v2-finding"></a>
## Finding for Yin_C_F0171_v2: finite stable resolvent certificates and Brown contour and atom formulas

Verdict: **PASS (complete revised proof verified across all six parts with no mathematical defects, gaps, sign errors, or unstated assumptions)**.

### Statement equivalence and dependency interfaces for Yin_C_F0171_v2

The six-part statement in [Yin_C_F0171_v2](../../claims/Yin_C_F0171_v2.md#statement) faithfully codifies the exact hypotheses, conclusions and non-assertions of [Yin_C_F0171_v1](../../claims/Yin_C_F0171_v1.md#statement) and Sections 1--6 of [Yin_C_F0171_v1](../../claims/Yin_C_F0171_v1.md#argument), including \(n=0\), arbitrary complex coefficients, the \(\rho=0\) spectral region and exterior potential in every resolvent component, contour Brown mass, circle-mean disk and atom recovery, regularized kernel-mass limits with the nilpotent counterexample, and localization of all possible Brown atoms in \(\sigma(a_0)\).

All four direct dependency interfaces match without circularity:

- [Yin_C_F0126_v2](../../claims/Yin_C_F0126_v2.md#statement) supplies the unrestricted variational formula, positive real-linear inner operator \(\mathcal T_b\) and unique regularized minimizer \(b_\varepsilon\).
- [Yin_C_F0127_v4](../../claims/Yin_C_F0127_v4.md#argument) supplies the critical-point equation (3), stationary identities (6), bounded-invertibility equivalence and unique optimizer formulas.
- [Yin_C_F0123](../../claims/Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) supplies the compactly supported Brown logarithmic potential \(u(z)=\int\log|z-w|\,d\mu_T(w)\), its normalization and \(\operatorname{supp}\mu_T\subseteq\sigma(T)\).
- [MS24-U001](../literature/MS24/Yin_U001.md#ms24-u001) and [Yin_L_F0036](../../ledger/Yin_L_F0036_v1.md) supply bounded Fuglede--Kadison determinant multiplicativity \(\Delta_\varphi((A\otimes 1)(I_m+C))=|\det A|^{1/m}\Delta_\varphi(I_m+C)\) for invertible \(A\in M_m(\mathbb C)\) and bounded \(I_m+C\in M_m(M)\).
- Crucially, `Yin_C_F0171_v2` has no dependency on `Yin_C_F0170`, ensuring zero circularity when `Yin_C_F0170_v2` specializes Section 2 of `Yin_C_F0171_v2` to \(a_0=0\).

### Step-by-step mathematical verification of Yin_C_F0171_v2

1. **Section 1: stable-branch certificate via elementary positive-map power decay (equations (1)--(2)).**
   If \(\Psi:M_m(\mathbb C)\to M_m(\mathbb C)\) is positive linear and \(Q-\Psi(Q)>0\) with \(Q>0\), then \(\theta:=\|Q^{-1/2}\Psi(Q)Q^{-1/2}\|\in[0,1)\) satisfies \(\Psi(Q)\le\theta Q\), so induction gives \(0\le\Psi^k(Q)\le\theta^kQ\), bounding every Hermitian \(X\) via \(-\alpha Q\le X\le\alpha Q\) (\(\alpha=\|Q^{-1/2}XQ^{-1/2}\|\)) and splitting arbitrary matrices into Hermitian parts gives \(\|\Psi^k\|=O(\theta^k)\), proving \(r(\Psi)\le\theta<1\) and norm convergence of the positive inverse \((\operatorname{id}-\Psi)^{-1}=\sum_{k=0}^\infty\Psi^k\).
   Conversely, \(r(\Psi)<1\) gives \(Q=\sum_{k=0}^\infty\Psi^k(I_m)\ge I_m>0\) with \(Q-\Psi(Q)=I_m>0\).
   For \(z\notin\sigma(T)\), `Yin_C_F0127_v4` yields invertible \(Y=E((S_z^*)^{-1})\) and \(b_z=E((S_z^*S_z)^{-1})>0\) satisfying \(a_z=Y^{-*}+\rho(Y^*)\) and \(b_z=Y^*(I_m+\eta(b_z))Y\); putting \(g=Y^*=E(S_z^{-1})\) gives \(a_z=g^{-1}+\rho(g)\) and \(b_z-\Psi_g(b_z)=gg^*>0\), hence \(r(\Psi_g)<1\) and (2).
   Conversely, given invertible \(g\) satisfying (1), defining \(b_z=\sum_{k=0}^\infty\Psi_g^k(gg^*)\ge gg^*>0\), \(H=I_m+\eta(b_z)\) and \(Y=g^*\) satisfies \(b_z=gHg^*\), hence \(HYb_z^{-1}=g^{-1}\), \(HYb_z^{-1}+\rho(Y^*)=a_z\) (identifying \(Y\) as the unique `Yin_C_F0126_v2` inner optimizer), \(H^{-1}-Yb_z^{-1}Y^*=0\) and \(b_z^{-1}Y^*HYb_z^{-1}=b_z^{-1}\), making \(D\mathcal V_{a_z}(b_z)=0\) via equation (3) of `Yin_C_F0127_v4`; `Yin_C_F0127_v4` then gives \(z\notin\sigma(T)\), \(g=E(S_z^{-1})\) and uniqueness of \(g\) and \(b_z\).

2. **Section 2: explicit spectral region and exterior potential when \(\rho=0\) (equations (3), (4), (4a)).**
   When \(\rho=0\), (1) forces \(a_z=g^{-1}\), which fails when \(z\in\sigma(a_0)\) and uniquely gives \(g=a_z^{-1}\) when \(z\notin\sigma(a_0)\), immediately proving (3); specializing to \(a_0=0\) gives \(\sigma(T)=\{z:|z|^2\le r(\eta)\}\) in (4) (including \(r(\eta)=0\) and \(n=0\)).
   For any \(z\notin\sigma(T)\) with \(\rho=0\), \(I_m+\eta(b_z)=a_zb_za_z^*\) gives \(\det(I_m+\eta(b_z))/\det b_z=|\det a_z|^2\) and \(\operatorname{Re}\operatorname{Tr}(a_z^*a_z^{-*})=m\), cancelling \(-m\) in `Yin_C_F0126_v2` and proving \(u(z)=\frac1m\log|\det(a_0-zI_m)|\) in every resolvent component.

3. **Section 3: contour Brown masses (equations (5)--(5a)).**
   Off \(\sigma(T)\), \(S_z=T-zI_m\) is boundedly invertible and \(\partial_z(S_z^*S_z)=-S_z^*\) (using \(\partial_z=\frac12(\partial_x-i\partial_y)\)), so differentiating the resolvent integral for \(\log(S_z^*S_z)\) under the trace gives \(\partial_z u(z)=\frac12\varphi((S_z^*S_z)^{-1}(-S_z^*))=-\frac12\varphi(S_z^{-1})=-\frac12\operatorname{tr}_m(g_z)\).
   Differentiating \(u(z)=\int\log|z-w|\,d\mu_T(w)\) off \(\operatorname{supp}\mu_T\subseteq\sigma(T)\) gives \(2\partial_z u(z)=\int(z-w)^{-1}\,d\mu_T(w)\), so \(-\operatorname{tr}_m(g_z)=\int(z-w)^{-1}\,d\mu_T(w)\) on \(\Gamma\).
   Positive distance between \(\Gamma\) and \(\operatorname{supp}\mu_T\), Fubini's theorem and the Cauchy integral formula prove \(\mu_T(\Omega)=-\frac{1}{2\pi i}\int_\Gamma\operatorname{tr}_m(g_z)\,dz\) in (5); when \(\rho=0\), \(-g_z=(zI_m-a_0)^{-1}\) gives the normalized algebraic eigenvalue count (5a) (with \(\sigma(a_0)\subseteq\sigma(T)\) ensuring no pole lies on \(\Gamma\)).

4. **Sections 4 and 5: circle means and regularized kernel limits (equations (6)--(10)).**
   For fixed \(z_0\in\mathbb C\) and \(r>0\), compactness of \(\operatorname{supp}\mu_T\) bounds \(\log^+|z_0+re^{i\theta}-w|\) uniformly while the angular mean identity \((2\pi)^{-1}\int_0^{2\pi}\log|z_0+re^{i\theta}-w|\,d\theta=\log\max\{r,|w-z_0|\}\ge\log r\) uniformly bounds the integrated negative part, justifying Fubini's theorem and finiteness in (7).
   Bounded convergence on difference quotients of \(N(t)=\int\max\{t,\log|w-z_0|\}\,d\mu_T(w)\) proves (8), and uniform boundedness of \(\max\{t,s\}/t\) for sufficiently negative \(t\) and of \(\max\{t,s\}-\max\{t-1,s\}\in[0,1]\) proves both limits in (9).
   In Section 5, spectral calculus and bounded convergence on \([0,\|S\|^2]\) establish both kernel-mass limits in (10), and the deterministic nilpotent matrix \(T=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)\) has kernel mass \(\frac12\) versus Brown atom mass \(1\) at \(z_0=0\).

5. **Section 6: atom localization via direct bounded determinant multiplicativity (equation (11)).**
   Step 1 uses real-linearity and positivity of \(\mathcal T_b^{-1}\) from `Yin_C_F0126_v2` to obtain \(u_0(re^{i\theta})=\frac{1}{2m}\inf_{b>0}\{\log\det(I_m+\eta(b))-\log\det b-m+r^2q_\theta(b)\}\), nondecreasing in \(r\ge 0\).
   Step 2 uses \(|re^{i\theta}-w|\ge|r-\operatorname{Re}(e^{-i\theta}w)|\) and \(\int_I\log^-|re^{i\theta}-w|\,dr\le\int_{-1}^1-\log|t|\,dt=2\) with Tonelli's theorem and compactness of \(\operatorname{supp}\mu_{T_0}\) to prove \(u_0(\cdot e^{i\theta})\in L^1(I)\), ruling out \(u_0(r_0e^{i\theta})=-\infty\) for \(r_0>0\) via Step 1 on \([r_0/2,r_0]\).
   In the simplified Step 3, for invertible \(A=a_0-zI_m\), factoring \(T-zI_m=A(I_m+C)\) with centered \(C=\sum_{j=1}^n A^{-1}a_j\otimes s_j\) gives \(\Delta_\varphi(I_m+C)>0\) by Step 2 at shift \(-1\), and bounded determinant multiplicativity from `MS24-U001` and `Yin_L_F0036` directly gives \(\Delta_\varphi(T-zI_m)=|\det A|^{1/m}\Delta_\varphi(I_m+C)>0\), proving (11) (including \(n=0\)).
   Because any atom at \(z\) forces \(u(z)=-\infty\) while \(\log^+|z-w|\) is bounded on compact support, every possible atom belongs to \(\sigma(a_0)\).

### Source completeness for Yin_C_F0171_v2

All four direct dependencies (`Yin_C_F0126_v2`, `Yin_C_F0127_v4`, `Yin_C_F0123_v1`, `MS24-U001` with `Yin_L_F0036_v1`) are cited accurately with valid anchors and matching scopes; no manuscript reference appears, and no defects were found.

<a id="c-f0170-v2-finding"></a>
## Finding for Yin_C_F0170_v2: radial Brown mass and degenerate spectral disks for zero pseudo-covariance pencils

Verdict: **PASS (complete revised proof verified across all four parts with no mathematical defects, gaps, sign errors, or unstated assumptions; one minor non-blocking bibliographic locator note on the non-dependency `AK20` remark is recorded below)**.

### Statement equivalence and dependency interfaces for Yin_C_F0170_v2

The four-part statement in [Yin_C_F0170_v2](../../claims/Yin_C_F0170_v2.md#statement) is mathematically identical to [Yin_C_F0170_v1](../../claims/Yin_C_F0170_v1.md#statement) and Sections 1--4 of [Yin_C_F0170_v1](../../claims/Yin_C_F0170_v1.md#argument) (note that local Lipschitz continuity of \(F(s)=2sf'(s)\) on \((0,\infty)\) is equivalent to \(f\in C^{1,1}_{\mathrm{loc}}((0,\infty))\) mentioned in `v1`).
All four direct dependency interfaces (`Yin_C_F0126_v2`, `Yin_C_F0123_v1`, `Yin_C_F0172_v1`, `Yin_C_F0171_v2`) match cleanly, and the dependency graph is strictly acyclic: `Yin_C_F0171_v2` does not depend on `Yin_C_F0170`, and `Yin_C_F0172_v1` depends only on `Yin_C_F0126` and `Yin_C_F0123` (mentioning `Yin_C_F0170` only as a non-dependency comparison).

### Step-by-step mathematical verification of Yin_C_F0170_v2

1. **Section 1: concave radial envelope and potential representation (equations (1) and (5)).**
   With \(\rho=0\) and \(a=-zI_m\), the inner equation \(H_RZR^{-1}=-zI_m\) of `Yin_C_F0126_v2` solves explicitly to \(Z_R=-zH_R^{-1}R\), giving \(\operatorname{Re}\operatorname{Tr}((-zI_m)^*Z_R)=|z|^2\operatorname{Tr}(H_R^{-1}R)=|z|^2B(R)\) with \(B(R)>0\), hence \(u(z)=f(|z|^2)\) with \(f\) nondecreasing and concave on \((0,\infty)\).
   From `Yin_C_F0123`, radiality of \(u\) makes \(\mu_T=\frac{1}{2\pi}\Delta_z u\) rotation invariant; averaging \(u(re^{i\theta})\) over \(\theta\) with \(\nu=(w\mapsto|w|^2)_\#\mu_T\) and justifying Fubini's theorem via compactness and the angular mean identity yields finiteness for all \(s>0\) and \(f(s)=\frac12\int_{[0,\infty)}\log\max\{s,t\}\,d\nu(t)\) in (5).

2. **Section 2: radial mass, absence of circle singularities, density bounds and atomlessness (equation (2)).**
   Differentiating (5) from left and right by bounded convergence (with difference quotients dominated by \(1/s\) on the right and \(2/s\) on the left for \(0<h<s/2\)) yields \(f'_-(s)=\frac{\nu([0,s))}{2s}\) and \(f'_+(s)=\frac{\nu([0,s])}{2s}\).
   Combining concavity \(f'_-(s)\ge f'_+(s)\) with monotonicity \(\nu([0,s))\le\nu([0,s])\) forces \(\nu(\{s\})=0\) for every \(s>0\), \(f\in C^1((0,\infty))\) (automatic for a concave everywhere-differentiable function), \(F(s)=2sf'(s)\) and \(F(s)/s=2f'(s)\) nonincreasing.
   For \(0<s_1<s_2\), \(0\le F(s_2)-F(s_1)=s_2\frac{F(s_2)}{s_2}-s_1\frac{F(s_1)}{s_1}\le(s_2-s_1)\frac{F(s_1)}{s_1}\le\frac{s_2-s_1}{s_1}\) proves local Lipschitz continuity and local absolute continuity of \(F\) on \((0,\infty)\) with \(0\le F'(s)\le F(s)/s\le 1/s\) a.e.; converting to planar polar coordinates \(d^2z=\frac12\,ds\,d\theta\) yields (2).
   If \(F(s_0)=0\) for some \(s_0>0\), monotonicity of \(F(s)/s\) forces \(F(s)=0\) for all \(s\ge s_0\), contradicting \(\lim_{s\to\infty}F(s)=1\), so \(0\in\operatorname{supp}\mu_T\).
   When \(\operatorname{cap}(\eta)>0\), [Yin_C_F0172](../../claims/Yin_C_F0172_v1.md#2-positive-covariance-capacity-excludes-every-brown-atom-for-every-mean) gives \(u(0)>-\infty\) and \(\alpha=0\), hence \(\mu_T\ll d^2z\) on \(\mathbb C\).
   The abstract piecewise-linear radial distribution \(F\) (with \(F(s)/s\) nonincreasing and \(F'\) jumping from \(0.1\) to \(0.2\) at \(s=2\)) checks out completely.

3. **Section 3: regularized minimizer slope reconstruction and \(P_\varepsilon>0\) check (equation (3)).**
   By `Yin_C_F0126_v2` with \(\rho=0\) and \(a=-zI_m\), \(f_\varepsilon(s)=\log\Delta_\varepsilon(T-zI_m)\) is given by minimizing the displayed objective with unique minimizer \(Q_\varepsilon(s)=\varepsilon^2 R_\varepsilon(s)\), depending only on \(s=|z|^2\) by uniqueness.
   Both the envelope theorem (via uniform coercivity on compact \(s\)-intervals and uniqueness) and direct chain-rule differentiation of the smooth minimizer along \(z=\sqrt s\) yield \(f'_\varepsilon(s)=\frac{1}{2m}\operatorname{Tr}(C_{Q_\varepsilon}^{-1}Q_\varepsilon)=\frac{1}{2m}\operatorname{Tr}((I_m+\eta(R_\varepsilon(s)))^{-1}R_\varepsilon(s))\).
   In the newly simplified normalization check, strict positivity \(P_\varepsilon=C_{Q_\varepsilon}^{-1}-Y_\varepsilon Q_\varepsilon^{-1}Y_\varepsilon^*>0\) from `Yin_C_F0126_v2` at \(Y_\varepsilon=-zC_{Q_\varepsilon}^{-1}Q_\varepsilon\) reads \(C_{Q_\varepsilon}^{-1}-sC_{Q_\varepsilon}^{-1}Q_\varepsilon C_{Q_\varepsilon}^{-1}>0\); conjugating by \(C_{Q_\varepsilon}^{1/2}\) gives \(I_m-sC_{Q_\varepsilon}^{-1/2}Q_\varepsilon C_{Q_\varepsilon}^{-1/2}>0\), and taking the normalized trace confirms \(0<\frac{s}{m}\operatorname{Tr}(C_{Q_\varepsilon}^{-1}Q_\varepsilon)<1\) for all \(s>0\).
   Because each \(f_\varepsilon\) is concave, \(f_\varepsilon\downarrow f\) pointwise and \(f\) is differentiable at every \(s>0\), pinching \(f'_\varepsilon(s)\) between left and right secant slopes and taking \(\varepsilon\downarrow 0\) then \(h\downarrow 0\) gives \(f'_\varepsilon(s)\to f'(s)\) and proves (3).

4. **Sections 4 and 5: specialization of `Yin_C_F0171_v2` and elementary controls (equation (4)).**
   Applying Section 2 of [Yin_C_F0171_v2](../../claims/Yin_C_F0171_v2.md#2-explicit-spectral-regions-and-exterior-potential-when-rho0) at \(a_0=0\) and \(\rho=0\) (where \(\sigma(a_0)=\{0\}\) and \(a_z^{-1}\eta(X)a_z^{-*}=|z|^{-2}\eta(X)\) for \(z\ne 0\)) directly yields \(\sigma(T)=\{z:|z|^2\le r(\eta)\}\) (including \(r(\eta)=0\) and \(n=0\), where \(\sigma(T)=\{0\}\) and \(\mu_T=\delta_0\)), and equation (4a) of `Yin_C_F0171_v2` yields \(f(s)=\frac12\log s\) and \(F(s)=1\) for all \(s>r(\eta)\).
   The scalar circular check (\(t=v+R^{-1}>v\) giving \(F(s)=\min\{s/v,1\}\)), the \(\eta=0\) case and the \(T=\operatorname{diag}(c,0)\) half-atom example are all exact.

### Source completeness and minor non-blocking bibliographic note for Yin_C_F0170_v2

- **Source completeness:** all four direct project dependencies (`Yin_C_F0126_v2`, `Yin_C_F0123_v1`, `Yin_C_F0172_v1`, `Yin_C_F0171_v2`) are cited accurately with valid anchors and acyclic interfaces; `AK20-U001` is clearly marked as a non-dependency related-work comparison, and no manuscript reference appears.
- **Minor non-blocking bibliographic locator note:** line 152 writes "Proposition 2.9 and Theorem 2.5 (p. 8)"; in [AK20-U001](../literature/AK20/Yin_U001.md#ak20-u001), Theorem 2.5 is on printed/PDF p. 6 while Proposition 2.9 is on printed/PDF p. 8.
  Because `AK20` is solely a non-dependency related-work comparison and the cited `AK20-U001` unit carries the exact page numbers, this does not affect the proof.

<a id="l-f0079-v3-finding"></a>
## Finding for Yin_L_F0079_v3: expanded proof-version transitions and refined structural-obstruction ledger

Verdict: **PASS (all eight proof-version transition summaries, current-assessment status descriptions, all three structural-obstruction proofs and calculations, and the refined Obstruction 1 consequence wording verified completely with no defects)**.

### Verification of Yin_L_F0079_v3

1. **Proof-version transitions table and adoption status.**
   All eight rows of the transition table (`Yin_C_F0126_v2`, `Yin_C_F0127_v4`, `Yin_C_F0124_v2`, `Yin_C_F0121_v2`, `Yin_C_F0182_v2`, `Yin_C_F0125_v2`, `Yin_C_F0171_v2` and `Yin_C_F0170_v2`) accurately summarize the preserved predecessor versions, the mathematical replacements and the removed machinery verified directly in each fixed Claim file.
   The status prose faithfully reports that `Yin_C_F0126_v2`, `Yin_C_F0124_v2` and `Yin_C_F0127_v3` are adopted in their Claim decisions, while all six newly authored candidate revisions retain their prior selected decisions in `Current assessment` (with `Yin_C_F0182_v2` unselected, matching `Yin_C_F0182_v1`) until isolated independent review is recorded; `Yin_T_F0008` is not reopened, and `Yin_L_F0079_v1` and `Yin_L_F0079_v2` remain preserved untouched.

2. **Obstruction 1 (failure of Euclidean and geodesic convexity of \(\mathcal V\) and \(F_\varepsilon\)) and refined closing wording.**
   For \(m=n=1\), \(a\in\mathbb R\), \(a_1=1\), direct differentiation confirms \(Z_R=aR/(1+2R)\), \(\mathcal V'(R)=(1+R)^{-1}-R^{-1}+a^2(1+2R)^{-2}\), \(\mathcal V''(R)=-(1+R)^{-2}+R^{-2}-4a^2(1+2R)^{-3}\), \(\mathcal V''(1)=\frac34-\frac{4a^2}{27}<0\) for \(|a|>\frac94\), \(F_\varepsilon''(\varepsilon^2)=\varepsilon^{-4}\mathcal V''(1)<0\), and along \(R(t)=e^t\), \(g'(t)=-(1+e^t)^{-1}+a^2e^t(1+2e^t)^{-2}\), \(g''(t)=e^t(1+e^t)^{-2}+a^2e^t(1-2e^t)(1+2e^t)^{-3}\), \(g''(0)=\frac14-\frac{a^2}{27}<0\) for \(|a|>\frac{3\sqrt3}{2}\), and \(\left.\frac{d^2}{dt^2}\right|_{t=0}F_\varepsilon(\varepsilon^2e^t)=\frac14+\varepsilon^2-\frac{a^2}{27}<0\) for \(|a|>\sqrt{27(\frac14+\varepsilon^2)}\).
   The closing consequence wording (line 80) properly refines `Yin_L_F0079_v2` by stating that establishing uniqueness and global optimality in this variable relies on the Dyson critical-point identification or another argument not based on Euclidean or affine-invariant Riemannian geodesic convexity of \(F_\varepsilon\) or \(\mathcal V\), eliminating the earlier overbroad phrasing.

3. **Obstruction 2 (infeasibility of matching block-diagonal slices in \(\mathcal B_\Theta\)).**
   Requiring \(b_1Yb_2=H_RYR^{-1}\) for all \(Y\in M_m(\mathbb C)\) forces \(b_1=\lambda H_R\) and \(b_2=\lambda^{-1}R^{-1}\) (\(\lambda>0\)), matching \(\log\det b(\lambda)=\log\det H_R-\log\det R\) and off-diagonal strict positivity of \(\mathcal C_{b(\lambda)}-\Theta\).
   For \(m=n=2\), \(a_1=E_{12}\), \(a_2=E_{22}\) and \(R=3I_2\), direct computation verifies \(\eta(Y)=y_{22}I_2\), \(\eta^*(I_2)=2E_{22}\), \(H_R=4I_2\), \(b(\lambda)=\operatorname{diag}(4\lambda I_2,\frac13\lambda^{-1}I_2)\) and, at \(X=\operatorname{diag}(\lambda^{-1}I_2,18\lambda E_{22})\), \(\mathcal C_{b(\lambda)}(X)=\operatorname{diag}(16\lambda I_2,2\lambda^{-1}E_{22})\), \(\Theta(X)=\operatorname{diag}(18\lambda I_2,2\lambda^{-1}E_{22})\) and \(\langle X,(\mathcal C_{b(\lambda)}-\Theta)(X)\rangle_{\mathrm{HS}}=68-72=-4<0\) for every \(\lambda>0\).

4. **Obstruction 3 (failure of single-weight simultaneous one-step Fock contraction and direct power-decay comparison).**
   The equivalence of simultaneous one-step contraction under \((Q^{-1/2}\otimes 1)(\cdot)(Q^{1/2}\otimes 1)\) with \(\Psi(Q)<Q\) and \(\Psi^*(Q^{-1})<Q^{-1}\), the \(m=3\), \(n=4\) critical-point verification at \(\alpha=\sqrt{3/5}\) and \(R_*=\operatorname{diag}(40/7,40/7,55/7)\) with \(H_{R_*}=R_*\), \(Y_*=I_3\) and \(P=0\), the contradiction \(4\alpha^4<1\) for arbitrary (possibly non-diagonal) \(Q>0\) via strict Loewner reversal of inversion and Cauchy--Schwarz, the exact power-decay formulas \(\Psi^{2j}(I_3)=(\Psi^*)^{2j}(I_3)=(18/25)^jI_3\) and \(\Psi^{2j+1}(I_3)=(\Psi^*)^{2j+1}(I_3)=(18/25)^j\frac35\operatorname{diag}(1,1,2)\) with norms \((3\sqrt2/5)^j\) and \(\sqrt{6/5}\,(3\sqrt2/5)^j\), and the updated reference to both `Yin_C_F0127_v3` and `Yin_C_F0127_v4` are all exact.

### Source completeness for Yin_L_F0079_v3

Every cross-referenced Claim, Task and ledger path resolves accurately, no unverified external assertions are introduced, and no manuscript-internal references appear.

## Outcome and remaining limits

All seven newly authored fixed materials ([Yin_C_F0121_v2](../../claims/Yin_C_F0121_v2.md), [Yin_C_F0182_v2](../../claims/Yin_C_F0182_v2.md), [Yin_C_F0125_v2](../../claims/Yin_C_F0125_v2.md), [Yin_C_F0127_v4](../../claims/Yin_C_F0127_v4.md), [Yin_C_F0171_v2](../../claims/Yin_C_F0171_v2.md), [Yin_C_F0170_v2](../../claims/Yin_C_F0170_v2.md) and [Yin_L_F0079_v3](../../ledger/Yin_L_F0079_v3.md)) pass isolated independent mathematical review with zero blocking defects, zero circular dependencies and verified statement equivalence (plus the explicitly disclosed sharpening of the equality condition in `Yin_C_F0182_v2`).
This review file records independent proof evidence only; adopting new Claim assessments or updating navigation indexes belongs to responsible follow-up decisions outside this review.
Formal machine-checked verification and fresh re-audits of original published monographs were not performed, and [Yin_R_F0392_v1](Yin_R_F0392_v1.md) and [Yin_R_F0392_v2](Yin_R_F0392_v2.md) remain preserved untouched at their original scopes.
