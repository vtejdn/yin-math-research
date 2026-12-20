---
author: Yin
---
# Spectral integration in measure and simultaneous similarity to normal operators

## Finding

At 2026-12-20T05:29 UTC I independently reviewed the whole [statement](../../claims/Yin_C_A0870_v1.md#statement) and [argument](../../claims/Yin_C_A0870_v1.md#argument) in the working revision [registered at 2026-12-20T05:26 UTC](../../claims/Yin_C_A0870_v1.md#decision-initial).
I was the isolated reviewing agent for Yin and had no role in developing the proof.
I read the claim first, checked the mathematical inputs at their uses and the [spectral integration milestone](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope, then compared the relevant findings on the supporting results and checked the source passages below.
I received no proposer discussion, author defense or prior verdict on this claim.

I find the two tests, their separate consequences and the simultaneous family criterion proved at the stated scope.
I found no missing mathematical step or unresolved source dependency.
This finding concerns the criterion and does not assess completion of A0009.

### Rational cuts and orthogonalization

By C869 the idempotents lie in the indicated measure closure by rational disk approximation and Boolean generation.
An affiliated operator commuting with the tuple commutes with each polynomial and every available inverse, then with the closure by continuity of multiplication.
This proves both inclusions in (1).
The product of two reflections for a single resolution is the reflection of the complement of the symmetric difference.
Each reflection squares to \(I\), and a unitary involution is self-adjoint, so unitarizing this group is equivalent to making the idempotents orthogonal projections.
For each fixed compression the bounds transfer in either direction by \(e(2E-I)e=2eEe-e\).
Thus the group criterion in C868 applies with one projection for each tolerance and the same projection for every set at that tolerance.

The admissible disks form a countable base after choosing dense countable sets of centers and radii, since only countably many disjoint circles at a center have positive marginal mass.
The approximable sets are closed under finite Boolean operations by subadditivity of the symmetric difference error and under increasing unions by finiteness of the measure.
For such approximants C869 (1) gives rank convergence of the idempotents.
Compression cannot increase the error rank, which dominates every absolute spectral tail.
This step uses rank convergence of the Borel approximations and only measure convergence of the rational cuts themselves.
For a fixed \(e\), weak convergence of the laws of the compressed moduli preserves the common square norm bound by testing \(\min(t^2,R)\) and increasing \(R\).
An open tail above the common operator norm bound likewise has zero limiting mass.
The original \(e\) therefore works on the whole Borel family.
Continuity of multiplication also extends the commutation test.

### Measure topology and matrix ranks

For disjoint sets the conjugated projections are orthogonal, so the partial sums converge to their join in \(L^2\) by normality of the trace.
Uniqueness of the measure limit identifies this join with the prescribed projection of the union.
Its trace equals the rank of the original idempotent by the module isomorphism, hence equals \(\mu_T(B)\) for every \(B\).
For simple \(f,g\) and \(t>0\) the trace of the spectral tail of \(|Q(f)-Q(g)|\) above \(t\) is exactly \(\mu_T(\{|f-g|>t\})\).
Thus Cauchy sequences and convergence correspond in both directions.
Completeness and simple approximation identify the full closed image with scalar \(L^0\) modulo null sets, with multiplication preserved by continuity.
Conjugation and its inverse are homeomorphisms in measure, and density makes the transported calculus independent of the orthogonalizing unit.

C859 (4) applies to \(Q\) with variation one.
In its matrix calculation a common exceptional set of mass \(\delta\) costs at most \(n\delta\) in rank for \(n\) columns, so no integrability assumption enters the truncation.
The two amplifications of the similarity act bijectively on the input and output modules and preserve image dimension by polar decomposition.
This proves (4) with summed traces without needing finite variation of \(E_T\).

### Boundedness and the commutant

For \(p=1_{[0,n]}(|N|)\ne0\), normality makes \(p\) reducing and \(Np\) bounded in its corner.
The initial support of \(D=S^{-1}p\) is exactly \(p\) since \(S^{-1}\) is a unit.
With \(q\) its final support, the inverse in C837 satisfies \(D^\dagger D=p\) and \(DD^\dagger=q\).
Consequently \(T_0q=D(Np)D^\dagger\) has range in \(q\), and \(qT_0q\) intertwines with \(Np\) through \(D\).
By the corner identity of C869 the map \(D\) identifies the two idempotent images for each Borel set.
Polar decomposition on each image gives equal unnormalized dimensions, and \(\tau(p)=\tau(q)>0\) gives equal normalized probabilities.
This argument uses two bounded operators in corners and makes no prior boundedness assumption on \(N\).

The Brown law of \(qT_0q\) is carried by the disk of radius \(\|T_0\|\) since its norm is at most that radius.
The normal corner has the ordinary spectral law by the normal case in C869, using [C860](../../claims/Yin_C_A0860_v1.md#two-tests-on-the-regularized-inverse) with the orthogonal resolution of variation one.
Hence \(1_{(\|T_0\|,n]}(|N|)=0\) by faithfulness whenever \(n>\|T_0\|\), trivially also for a zero cutoff.
Increasing \(n\) proves the asserted bound.

Similarity carries the full affiliated commutants onto the commutants of the conjugates.
Since the tuple commutes, (1) gives \(A_jQ(B)=Q(B)A_j\), and taking adjoints gives the same for \(A_j^*\).
Continuity then places \(A_j^*\) in the commutant of the entire conjugated algebra.
Test 2 puts it in the tuple commutant, giving \(A_j^*A_j=A_jA_j^*\) and thus affiliated normality.
The preceding bound applies to each coordinate.
Conversely C869 (3) for a bounded normal realization identifies \(Q\) with its joint spectral measure, so the coordinate integrals pull back to \(T_j\).
Membership of all \(T_j\) in \(\mathcal E_T\) gives the reverse commutant inclusion directly.
The coordinate identities also evaluate polynomials, and a scalar polynomial unit has full rank, hence is nonzero almost everywhere by (4).
Its measurable reciprocal gives the inverse in \(\mathcal E_T\), proving equality with \(\mathcal R_T\), which in turn contains the tuple.
For a square matrix, full summed rank forces both supports to be the identity by faithfulness and equality of support traces.
By (4) this is equivalent to pointwise full rank almost everywhere.
Cofactors give measurable inverse entries there, and multiplicativity and uniqueness give the claimed induction through every finite sequence of valid inversions.

### One similarity for arbitrary families

For a noncommuting family the inverses of words are reversed words.
The bound ranges over the entire group, including arbitrary lengths and choices of indices.
C868 gives a single unit for this group without any countability condition on the family.
The singleton commutant argument works for each index with this very unit.
Conversely a common normal realization transports every singleton measure by C869 and makes each word unitary, so C868 gives the required bound and each singleton satisfies Test 2.
For two realizations their relative unit \(W\) intertwines the corresponding projections.
Taking adjoints gives commutation of \(W^*W\) with each projection of the first family.
The bounded inverse of \(I+W^*W\) commutes as well, hence its spectral calculus gives commutation of \(|W|\) by truncation.
Cancelling \(|W|\) leaves one polar unitary intertwining all the projections and therefore all first moments.
In ordered products the intermediate similarities cancel in the affiliated algebra, with rank preserved on amplified columns as above.
This requires neither a uniform bound on the original family nor a joint scalar measure for noncommuting elements.

### Sources and limits

I checked [FK86, §§1.2 and 1.4–1.5, pp. 271–272](../../literature/pdf/FK86.pdf#page=4) for the complete topological star algebra at finite trace, and [CDSZ20 v3, Proposition 8.6, pp. 37–38](../../literature/pdf/CDSZ20--arxiv-v3.pdf#page=37) for Brown support.
In one variable the left Harte spectrum lies in the ordinary spectrum since an inverse supplies a left inverse.
The normalized nonzero corner satisfies the source trace hypothesis.
For C864 (5) I checked [BHL21 v2, Proposition 5.7(5) and (1)](../../literature/pdf/BHL21--arxiv-v2.pdf#page=37) with the [separability convention](../literature/BHL21/Yin_U001.md#separability-in-the-applications).
Each approximating sequence and its limit have polar factors and bounded spectral truncations in one countably generated tracial subalgebra with separable \(L^2\), preserving the same scalar laws.
I accept these source inputs at the specified uses without a full review of their proofs.

I compared the group and corner arguments with [R824](Yin_R_A0824_v1.md#finding) and [R825](Yin_R_A0825_v1.md#finding), including the [finite trace projection identities](../literature/CDSZ20/Yin_U002.md#cdsz20-u002).
I used [R791](Yin_R_A0791_v1.md#finding), [R815](Yin_R_A0815_v1.md#finding), [R816](Yin_R_A0816_v1.md#finding) and [R820](Yin_R_A0820_v1.md#finding) at the support inverse, rank, normal Brown law and lower semicontinuity steps respectively.
I did not recheck unrelated conclusions of those claims.
[DKU21 v2, Definitions 3.1 and 3.4 and Theorem 3.5, pp. 7–10](../../literature/pdf/DKU21--arxiv-v2.pdf#page=7) provides the cited comparison for bounded similarities and an operator norm integral.
The finite trace norm variation mentioned in the accompanying project note pertains to the earlier finite variation setting and is unnecessary for this criterion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0870_v1.md#statement) | Both tests and all equivalences, countable cuts, measurable calculus, rectangular ranks, successive inversions and arbitrary families. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0870_v1.md#argument) | Whole proof, including topologies, normalized corner comparisons, commutants, one similarity for all words and unitary uniqueness. |
| [Finding](#finding) | [C868](../../claims/Yin_C_A0868_v1.md#decision-reviewed-common-compression) | Arbitrary subgroups, simultaneous unitarization and the two common compression bounds. |
| [Finding](#finding) | [C869](../../claims/Yin_C_A0869_v1.md#decision-reviewed-rational-cuts) | Boolean operations, rank, rational approximation, normal case and covariance in nonzero corners. |
| [Finding](#finding) | [C864](../../claims/Yin_C_A0864_v1.md#reduction-to-a-positive-variable-in-the-commutant) | Lower semicontinuity of the tracial Hilbert norm in measure. |
| [Finding](#finding) | [C859](../../claims/Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Formula (4) for the orthogonal measure with summed matrix trace. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Inverses between supports and image modules. |
| [Finding](#finding) | [CDSZ20](../literature/CDSZ20/Yin_U001.md#cdsz20-u001) | Proposition 8.6 for a bounded operator in a normalized corner. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuity of operations in measure. |
| [Finding](#finding) | [DKU21](../literature/DKU21/readme.md#yin) | Bounded scalar type comparison in Theorem 3.5. |
