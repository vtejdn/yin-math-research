---
author: Yin
---
# Matrix holomorphic spectral mapping and scalar rank tests

## Finding

At 2026-12-20T03:58 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0857_v1.md#statement) and [argument](../../claims/Yin_C_A0857_v1.md#argument) in the revision registered at 2026-12-20T03:54.
I was an isolated reviewing agent for Yin with no part in proof development.
I received the fixed claim, its necessary inputs, the applicable rules and the [benchmark scope](../../tasks/Yin_T_A0009_v1.md#flexible-milestones).
I checked the argument and sources before consulting [R786](Yin_R_A0786_v1.md#finding), [R791](Yin_R_A0791_v1.md#finding) and [R807](Yin_R_A0807_v1.md#finding) on the three supporting claims at the uses below.
I received no proposer discussion or earlier verdict on this claim.

The argument establishes (1)–(3), the equivalence of (4) with equality at all sizes, the finite sufficient test and the conditional integrality criterion.
The algebra of germs involves the original commuting coordinates.
There is no implication for arbitrary matrices in the generated star algebra or for completion of the Task.

### The logarithm

The bounded product formula in the FK52 source unit survives normalization by the matrix size even when one factor has determinant zero.
In the triangular factorization the middle path \(I+tN\) has inverse \(I-tN\), so the trace derivative from [C832](../../claims/Yin_C_A0832_v1.md#relative-logarithms) is \(\Re\mathrm t(N)=0\).
The diagonal factors require no inverses.
The scalar pivot identity holds in the polynomial ring by injection into its localization, including exponent zero at \(k=2\).
Consequently both sides of the induction step contain exactly \((k-1)\ell_1(a)\) as the common term.

The pivot pencil, matrix pencil and determinant polynomial are norm holomorphic and invertible outside sufficiently large disks.
Thus [C852](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) applies with minimum nullity zero and gives locally integrable full logarithms.
Cancellation occurs only at finite pivot logarithm and is valid even if the remaining term is \(-\infty\).
Disk averages recover the point values by the submean inequality and upper semicontinuity, including at \(-\infty\).
This yields (5) without a simultaneous generic parameter for different matrices.

### Sources and the Brown law

I accept the identified external inputs at their stated uses.
I checked the finite tracial adaptation in the FK52 unit and the indicated primary passages of CDSZ20 and HS07.
I did not re-audit the complete original proofs.

One detail in the proof of [CDSZ20, Lemma 11.1](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=48) warrants care.
The substitution of zero for the last coordinate in the proof of (64) can leave a general open domain.
I checked the precise scalar conclusion used from Theorem 11.2 independently of that substitution.
Theorem 6.6 and Proposition 8.6 apply to the commuting tuple \((T,g(T))\) in the same finite tracial algebra.
Its first \(d\) coordinates have joint law \(\mu\) by [Definition 4.1](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=14) and Definition 6.5, since an unrestricted last coordinate contributes the identity to each rectangular meet.
Its last marginal is the Brown probability of \(g(T)\).
The support lies in the character spectrum of this enlarged tuple in the unchanged generated Banach algebra, since every unit ideal identity there is a left ideal identity in \(\mathcal M\).
By the Arens homomorphism rule for characters on p. 48 this spectrum is the graph of \(g\) on \(K\).
Hence the last marginal is \(g_*\mu\).
This verifies the needed source implication for the given germs and leaves the more general Taylor calculus outside the finding.

The determinant germ uses a common neighborhood for finitely many entries.
HS07 applies at zero to this scalar evaluation and at every shift to the matrix with trace divided by \(k\).
The positive logarithmic parts are finite by boundedness.
The root counts on disjoint circles persist by uniform perturbation on the circles, giving a continuous multiset even at collisions.
Compactness bounds the roots, so the potential interchange permits infinite negative part and the integrated measure divided by \(k\) satisfies both uniqueness conditions of Theorem 2.7.
The closed characteristic equation gives a compact union over the support, and persistence of a root in each neighborhood gives the reverse support inclusion.
The two constant examples have respective single positive singular values \(2\) and \(\sqrt{1+|b|^2}\), verifying both failures for omitted logarithms.

### Rank and the finite tests

For rank \(j\), the displayed witness makes \(SC\) similar to \(\operatorname{diag}(I_j,0)\), so the coefficient tested is \((-1)^{k-j}\) there.
Rank bounds the number of nonzero roots with multiplicity.
The exceptional pairs form a Borel set on each rank stratum, and Tonelli gives the asserted full measure set of invertible multipliers for each fixed padded matrix.
No common multiplier for all matrices is required.
Padding and invertible left multiplication preserve rank, so subtraction from \(k\) gives the sign in (3).
For \(zI-B\), C852 (3) at order one gives \(\rho_B(\{0\})\ge b_1(0)=\nu_\tau(B)\) with the summed trace.

On [affiliated columns](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the relative inverse realizes the image and kernel by \(XX^\dagger\) and \(I-X^\dagger X\).
Faithfulness therefore turns equal dimensions of nested summands into equality.
In particular the singleton and square tests give stabilization of both image and kernel.
Their complementary splitting is invariant under every commuting entry, and twice applying this invariance gives pairwise commuting module idempotents.
The restriction of each active minor is a unit on its image and its inverse preserves the other splittings.
The pattern dimensions in (6) thus follow from the product tests and finite inclusion-exclusion.
Additivity applies even to oblique splittings because addition from the external direct sum is a module isomorphism onto the internal sum, preserving dimension by polar decomposition.

On each nonzero summand the inverse of the chosen unit minor commutes with all restricted entries.
The adjugate and bordered determinants therefore justify the elimination, with every remaining entry killed by a unit.
This gives the stated contribution also for maximal rectangular pivots, and zero when no minor survives.
Repeated indexed minors cause no change, and empty rectangular systems have rank zero.
Summation against the pattern probabilities gives the integral of the scalar rank.
Under (4), zero-or-one masses make this rank constant almost everywhere for each matrix, since the list of minors is finite.
The converse and necessity of the zero-or-one condition under (4) both follow in size one.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0857_v1.md#statement) | All matrix sizes, shifts, measures, support, rank defect, finite tests and integrality with the indicated quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0857_v1.md#argument) | Whole argument including (5)–(6), source applicability, both examples and degenerate cases. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Finite tracial product formula for bounded factors, including zero determinant. |
| [Finding](#finding) | [CDSZ20](../literature/CDSZ20/Yin_U001.md#cdsz20-u001) | arXiv v3, pp. 1, 14, 23–24, 34, 37–38 and 47–50, joint marginals, support, Arens calculus and the scalar assertion of Theorem 11.2. |
| [Finding](#finding) | [HS07](../../literature/pdf/HS07--author.pdf#page=8) | Author edition pp. 1, 3 and 7–8, Definition 2.1, (2.15), Theorem 2.7 and (2.17), normalization and uniqueness. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Invertible path differentiation. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated images, kernels, projection dimensions and finite systems. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#decision-reviewed-analytic-count) | Full logarithms at minimum nullity zero, local integrability and the order-one Brown atom bound. |
