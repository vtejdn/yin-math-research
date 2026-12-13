---
author: Yin
---
# Two F0008 parent-functional extractions — independent whole-proof review

- Date and human attribution: 2026-12-06T11:39 UTC; Yin.
- Review arrangement: Fresh independent inspection outside both proofs' substantive development, followed by the same qualified reviewer's targeted precision recheck at 2026-12-06T11:42 UTC.
- Inputs and sequence: The reviewer read both actual fixed Claim artifacts completely, the Task contract and applicable review rules, then the directly relevant original Kar26 passages.
  The reviewer received no inherited proof-development discussion, author proof summary or prior verdict, and did not consult the rolling draft, strategy notes, other agents' messages or existing audit conclusions.
- Verification and limits: Both complete statements and supplied proofs were inspected analytically, including hypotheses, complex-HS versus real-Hermitian interfaces, constants, optimization order, attainment and the stated limitations.
  No numerical evidence, proof assistant or known global determinant optimization value substituted for proof.
- Target and records: [Yin_T_F0018_v1, contract](../../tasks/Yin_T_F0018_v1.md#contract), for scope only; the two fixed inputs bound below are the actual review targets.
- Artifact and scope: [Yin_C_F0389_v1](../../claims/Yin_C_F0389_v1.md), Statement and both Proof subsections, and [Yin_C_F0390_v1](../../claims/Yin_C_F0390_v1.md), Statement and all three Proof subsections; whole-proof findings, not a Task-completion or whole-support-chain audit.
  The identical mathematical statements and proofs were originally inspected at their former A-series addresses [Yin_C_A0391_v1](../../claims/Yin_C_A0391_v1.md) and [Yin_C_A0392_v1](../../claims/Yin_C_A0392_v1.md) in [Yin_R_A0332_v1](Yin_R_A0332_v1.md) prior to line transfer into F.
- Starting assessment: The two new fixed Claims had no selected proved assessment before this review.
  The strong common-parent Task remained unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Pauli-fiber finding](#pauli-fiber-finding) | independently reviewed |
| [Metric-fiber finding](#metric-fiber-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Pauli-fiber finding](#pauli-fiber-finding) | [Exact statement](../../claims/Yin_C_F0389_v1.md#statement) | All hypotheses, retraction, ordered fiber identity, inner uniqueness, outer attainment and explicit limitations. |
| [Pauli-fiber finding](#pauli-fiber-finding) | [Exact argument](../../claims/Yin_C_F0389_v1.md#proof) | Complete proof, including stable-domain geometry and the envelope/retraction argument. |
| [Metric-fiber finding](#metric-fiber-finding) | [Exact statement](../../claims/Yin_C_F0390_v1.md#statement) | Full positive complex-Hermitian metric range, exact 16/45 gap, nonattainment and candidate-specific fiber identification. |
| [Metric-fiber finding](#metric-fiber-finding) | [Exact argument](../../claims/Yin_C_F0390_v1.md#proof) | Complete proof, including coefficient realization, real-HS positivity, Bloch calculation, global bound and sharpness. |

## Pauli-fiber finding

The stated retraction and exact ordered optimization identity are supported by the complete supplied proof, with no substantive mathematical error or unresolved proof obligation found.

| Obligation | Decisive checked evidence | Finding |
| --- | --- | --- |
| Strict complex-HS domain with possible negative spectrum | Adjoint preservation permits a Hermitian eigenmatrix; its positive and negative parts prove that a positivity-preserving HS-selfadjoint map has norm equal to its largest eigenvalue, without requiring all eigenvalues to be nonnegative. | The normalized strict constraint gives norm less than one and positivity of both operator signs. |
| Global geodesic domain | The normalization factorization and three-lines argument use two-sided unitary boundary factors, not an invalid conjugation assertion; the zero map is covered. | Both geometric midpoint operations stay in the strict domain. |
| Envelope geodesic convexity | Direct inverse differentiation gives the displayed Hessian factorization, whose middle eigenvalues are (1-lambda)/(1+lambda)>0 for -1<lambda<1; log determinant is geodesically affine. | The claimed envelope convexity follows without a determinant variational formula. |
| Inner maximum | The positive, adjoint-preserving quadratic operator has a Hermitian inverse image for the Hermitian source. | Square completion on the real Hermitian space gives the unique finite maximum. |
| Actual elimination | The Pauli conjugation automorphisms commute although the unitaries anticommute; source-sign cancellation gives envelope invariance, and two midpoint operations give diag(A#B,A#B). | The retraction decreases the envelope instead of merely imposing symmetry. |
| Exact fiber value and attainment | The representative has the plus/minus eta sectors, log determinant 2logdet(c), and Tr(sigma_x^2)=2. | Its envelope is exactly W(c); every fiber point has at least this value and the representative belongs to the fiber. |

The outer minimum in each fixed fiber is attained even if the fiber is noncompact.
The proof covers m=1, an empty coefficient family, zero source and singular source.
It asserts neither boundary-domain extension nor uniqueness of an outer minimizer.

The reviewer directly inspected the [local original Kar26 source](../../literature/pdf/Kar26/source.html), identifying arXiv:2610.15180v1, at Lemma 5.1, Lemmas 5.4--5.5, Lemma 5.6, Corollary 5.7 and the relevant strict-interior calculation of Proposition 5.8.
Those passages support the attributed geometry, while the Claim supplies the actual finite-dimensional specialization and negative-HS-spectrum interface.
The two-midpoint retraction and exact fiber optimization are project deductions, not source conclusions.
The reviewer did not audit the whole source paper or rely on its boundary extension or global determinant formula.

This finding proves only the stated unregularized stable HS-side elimination.
It does not replace the full positive cone in the separate entropy maximum, recover V(b), or assert regularized Pauli symmetry.

## Metric-fiber finding

The exact 16/45 gap, its nonattainment and the stated positive-reference obstruction are supported by the complete supplied proof, with no substantive mathematical error or unresolved proof obligation found.

| Obligation | Decisive checked evidence | Finding |
| --- | --- | --- |
| Selfadjoint coefficient realization and HS baseline | Pauli twirling, including the complex Hermitian sigma_y coefficient, gives eta=kappa times the rank-one operator formed from F; kappa Tr(F^2)=15/16 and eta(a)=0. | The strict domain includes I and W(I)=0 exactly. |
| Real-HS operator positivity | The weighted Cauchy--Schwarz estimate holds for every complex Z; both terms of L_b are real-HS-selfadjoint, and the lower bound is Tr[Z*(b-eta(b))Zb^{-1}]>0 for nonzero Z. | L_b is positive and invertible on its full claimed real-HS space. |
| Full metric range and inverse signs | The Bloch coordinate y is retained; slack positivity gives x>1/7; the test Z=i p^{-1}Fp proves d(1-kappa d)>0 before division. | The response formula and positive imaginary contribution have the required signs on every admissible metric. |
| Global exact lower bound | The regrouping and polynomial identity are correct with A=31/16 and A-kappa=25/16>0; every multiplied denominator is positive. | q(p)>=2+4x^2/(1/4-x^2)>2+16/45 over the whole admissible fiber, without assuming y=z=0. |
| Sharpness and nonattainment | For p_x=I/2+x sigma_x, the slack eigenvalues are (7x-1)/16 and (5-19x)/16, and 1/7<x<5/19 approaches q=106/45. | Subtracting two gives infimum 16/45, strictly below every attained fiber value. |
| Candidate identification | At c=I, cbc=H is exactly H=b, hence L=b-eta(b)>0; the logarithms cancel and the response is exactly L_b. | This is the full tested positive-reference fiber, not a smaller real-symmetric sample. |

For the general positive-reference response with L>0, the same quadratic estimate has lower bound Tr(Z*LZb^{-1})>0, so the reconstruction uses a well-defined response.
The result obstructs the specified elimination pointwise at c=I; it does not refute every parent functional or equality of the original global infima.

## Current recheck and limits

At 2026-12-06T11:42 UTC, the same qualified independent reviewer inspected the actual final files at both changed locations and their immediate interfaces.
The Kar26 attribution now explicitly includes Lemma 5.1, resolving the citation-precision observation without changing the proof or source-versus-project distinction.
Equation (7) in the second Claim now unambiguously takes kappa times the real part of the square of Tr(FZ*), not the square of its real part.
This resolves the notation caveat and agrees with the later imaginary test matrix.
The reviewer confirmed that both changes preserve the original independent whole-proof findings and create no substantive repair or new proof obligation.
This targeted recheck supplements rather than repeats the complete inspection; the otherwise unchanged statement/proof bindings remain applicable.

The reviewer did not inspect the additional rolling-draft calculations or reassess Task completion.
Neither finding supplies the missing common-parent reduction, so neither supports completing the Task.
