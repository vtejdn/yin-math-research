---
author: Yin
---

# Independent review of permanental logarithmic potentials and Wigner limits

## Finding

A separate Codex agent for Yin completed this review at 2026-12-21T11:12 UTC.
The reviewer received the two fixed mathematical bodies, the governing review rules, and the cited source and project inputs.
The reviewer worked outside proof development and formed the finding from those inputs before any prior verdict or development discussion was supplied.
The following Git blob identifiers refer to the reviewed text before the assessment sections were appended.

| Claim | Reviewed Git blob |
| --- | --- |
| [C533 v1](../../claims/Yin_C_F0533_v1.md#statement) | `3960e9bd2b3c41915cfb935c0cd3e42b46031c8d` |
| [C534 v1](../../claims/Yin_C_F0534_v1.md#statement) | `b6941cea7e53289fc017eb80afa52d3c4395eac4` |

### Weighted extremality and local potentials

The circular logarithmic mean gives the continuous interval potential \(G(y)=\log|v|\) for \(v+v^{-1}=y\), \(|v|\geq1\).
Integrability against the arcsine probability also covers roots at the endpoints.
The interval average bounds \(\int G\,d\nu_N\) above by \(N^{-1}\log S_N+1/2\) and below by zero.
It gives both the exact weighted limit for Theorem 4.3(b) and the vanishing \(G\)-integral.
Weak convergence can therefore be used on the bounded continuous difference \(\log^+|y|-G(y)\).
The centered logarithmic kernel in C393 v1 then gives every finite local \(L^q\) limit after restoring the convergent logarithmic moment.

The reviewer checked the Gaussian inputs directly in the [arXiv PDF stamped v1](https://arxiv.org/pdf/2608.26038).
Theorem 3.2 and Lemma 4.2 have the normalizations used in C533, and Theorem 4.3(b) applies to monic complex polynomials satisfying the exact weighted limit.
The \(N^4\) threshold for the squared norm ratio makes the exceptional probabilities at most \(9N^{-2}\).
First Borel–Cantelli and rotation give the almost-sure answer to Eq. (1.2) with the simultaneous local norm conclusion.
The source inspection was at statement, normalization and applicability depth for these inputs.

### Finite-variance Wigner case

A configuration is determined by its raw-variable support.
Conditioning on a variable in the symmetric difference proves orthogonality because the variable used by just one configuration has conditional mean zero in its coefficient.
Each undirected long cycle uses its raw edges once, which ensures a finite second moment even at finite variance.
The unoriented cycle count \((k-1)!/2\), the Hermite norm cancellation and the coefficient bound give the asserted second moment, including the exact GOE and GUE ratios.

The transpositions marked by the large centered terms form a matching.
For each fixed matching the raw variables of its transpositions are independent of the remaining principal submatrix, including when that submatrix is empty.
This supports the first-moment estimate with the factor \(e^{N\epsilon_N}\).
Dominated convergence gives \(b_N=o(N)\) and hence \(\log K_N=o(N)\).
The ensuing \(N^{-2}\) exception bound applies to each size marginal and gives the weighted bound through all sizes under each coupling.

The one-color specialization \(P(X)=iX\) of C186 v47 and the local norm result of C393 v1 apply to the given fixed laws.
The intersection of the determinant and permanent events gives all the stated limits for the same matrices.
The review found the two local proofs complete at the stated scope.
Its mathematical inputs were the FY26 source statements above and the cited parts of C186 v47 and C393 v1.
The review covers the local arguments and their use of these inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C533 v1 statement](../../claims/Yin_C_F0533_v1.md#statement) | Exact degree, weighted hypothesis, weak and local norm conclusions, and both Gaussian ensembles for arbitrary size couplings. |
| [Finding](#finding) | [C533 v1 argument](../../claims/Yin_C_F0533_v1.md#argument) | Arcsine identity, positive logarithmic moment, Gaussian norm bound, the centered kernel and rotation. |
| [Finding](#finding) | [C534 v1 statement](../../claims/Yin_C_F0534_v1.md#statement) | Fixed finite-variance laws, all sizes, the common probability-one event and the determinant comparison. |
| [Finding](#finding) | [C534 v1 argument](../../claims/Yin_C_F0534_v1.md#argument) | Orthogonality, cycle count, Hermite factors, matching expansion, first-moment bound and all downstream limits. |
| [Finding](#finding) | [FY26 source scope](../literature/FY26/readme.md#checked-inputs) | Theorem 3.2, Lemma 4.2 and Theorem 4.3(b) matched to the statement, version and normalization in the arXiv v1 PDF. |
| [Finding](#finding) | [C393 v1 centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Passage to local \(L^q\) using weak convergence and the positive logarithmic moment. |
| [Finding](#finding) | [C393 v1 stated potential norms](../../claims/Yin_C_F0393_v1.md#statement) | Degree-one determinant application in the fixed-law model. |
| [Finding](#finding) | [C186 v47 statement](../../claims/Yin_C_F0186_v47.md#statement) | One-color fixed-law weak convergence for \(P(X)=iX\) on the same matrices. |
