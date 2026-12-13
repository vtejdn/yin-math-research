---
author: Yin
---
# Does Lück's determinant bound characterize sofic groups?

## Contract

### Original question

For a discrete group \(G\), use left convolution, its canonical group trace \(\tau_G\), and the matrix trace \(\operatorname{Tr}_n\) with \(\operatorname{Tr}_n(I_n)=n\).
Put \(f(0)=0\) and \(f(t)=\log t\) for \(t>0\).
Let \(D(G)\) denote the assertion
\[
   \mathcal P_G(A)=(\operatorname{Tr}_n\otimes\tau_G)
                  \bigl(f(|\lambda_G(A)|)\bigr)\ge 0
   \qquad(n\ge 1,\ A\in M_n(\mathbb ZG)).
\]
Does \(D(G)\) imply that \(G\) is [sofic](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) for every discrete \(G\)?
The [Elek–Szabó theorem](../audits/literature/ES05/Yin_U001.md#es05-u001) gives the other implication.

### Scope and exclusions

Groups with torsion are allowed.
It suffices to treat finitely generated groups.
Indeed, restriction to any subgroup preserves the trace on its group ring and the spectral measures of its matrices by decomposition into right cosets.
Each matrix has support in a finitely generated subgroup, and every finite set of tests for soficity lies in such a subgroup.

The threshold for the determinant is \(1\), including for matrices with kernel under the stated convention.
[A0006](Yin_T_A0006_v2.md#contract) concerns finiteness of the logarithm and quantitative lower bounds.
The size of the gap above \(1\) is a separate question.

### Starting evidence and unresolved step

Write \(G=F_d/N\) with \(F_d\) a finitely generated free group and \(N\) normal.
By the [trace criterion of Balci and Skandalis](../audits/literature/BS15/Yin_U001.md#bs15-u001), the question is whether every trace \(\mathbf 1_N\) satisfying all the determinant inequalities is a pointwise limit of normalized permutation characters of \(F_d\).
[Manzoor's theorem](../audits/literature/Man25/Yin_U001.md#man25-u001) separates the two conditions for traces arising from invariant random subgroups.
An example for this question must satisfy the additional restriction that the trace takes values in \(\{0,1\}\) on words.
The [example with negative logarithmic determinant](../claims/Yin_C_A0462_v1.md#statement) gives a group for which both properties fail.

One can test the converse using [polynomial upper bounds for the logarithm](../audits/literature/Man25/Yin_U001.md#finite-word-tests).
If a trace \(\mathbf 1_N\) cannot be approximated by permutation traces on some finite list of words to some positive tolerance, must it violate one of these polynomial inequalities, possibly on a longer list of words?

The preliminary search on 13 December 2026 covered the determinant conjecture for nonsofic groups, its converse, sofic traces and invariant random subgroups.
It found the forward theorem and the separation for random subgroups, with no resolution located for regular group traces.
The distinction between the two kinds of trace is the reason to keep the converse open here.

### Completion criteria

Give a proof that \(D(G)\) implies soficity for every discrete group, or prove the existence of a nonsofic discrete group satisfying \(D(G)\) in every matrix size.
Completion requires independent review of the entire argument, including the group trace, the treatment of the kernel and both properties of any counterexample.

## Current decision

[Selected decision](#decision-determinant-converse-fails)

## Lifecycle and completion

### Decision determinant-converse-fails

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:28 |
| status | completed |
| authority | Yin approved this question for formal research and entrusted its advancement to the main research agent. |
| reason | A single finitely generated nonsofic group satisfies the integral determinant bound in every matrix size, even on each finite direct power. Two independent full-chain reviews verified the counterexample criterion with the regular trace and the value zero for the logarithm at zero. |

The counterexample follows by a computability and compactness argument.
It has an element of order two.
The conclusion leaves the torsion-free converse and the individual determinant-class question of A0006 separate.
The proof uses the weak nonhalting bound of one half from the tailored game reduction and the sum of absolute coefficient magnitudes for the spectral bound.

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Determinants and soficity](#contract) | The converse for all discrete groups, with the original trace, matrix size and kernel conventions. |
| support | [C495 statement](../claims/Yin_C_A0495_v1.md#statement) | Existence of the nonsofic group satisfying the bound, including its finite direct powers. |
| argument | [C495 proof](../claims/Yin_C_A0495_v1.md#argument) | Whole construction and selection of the same regular trace for all tests. |
| review | [Independent full-chain review R437](../audits/reviews/Yin_R_A0437_v1.md#finding) | The exact contract, the statement and argument of C495 and all supporting steps used for this conclusion. |
| review | [Independent full-chain review R440](../audits/reviews/Yin_R_A0440_v1.md#finding) | Second end-to-end verification, including the game threshold, the model and group constructions, and the kernel convention. |

### Decision approved

| Field | Value |
| --- | --- |
| date | 2026-12-13T13:55 |
| status | active |
| authority | Yin explicitly approved A0007 as a formal research task. |
| reason | The proposed converse for regular group traces is now an approved research objective under its original hypotheses and completion criteria. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Determinants and soficity](#contract) | Whether the bound of one for all integral matrices with the zero singular values omitted forces a discrete group to be sofic. |

### Decision proposed

| Field | Value |
| --- | --- |
| date | 2026-12-13T13:32 |
| status | proposed |
| authority | Yin asked whether the integral determinant conjecture for a group is equivalent to soficity. This proposal awaits authorization for sustained research. |
| reason | The converse for regular group traces remains unresolved by the preliminary lookup and has a different conclusion from the lower bounds in A0006. |

| Relation | Target | Scope |
| --- | --- | --- |
| contract | [Determinants and soficity](#contract) | Whether the bound of one for all integral matrices with the zero singular values omitted forces a discrete group to be sofic. |
