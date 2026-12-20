---
author: Yin
---

# Maximal complex ranks over the rational rank of an ICC group

## Finding

At 2026-12-20T21:19 UTC I found the full statement of [C1033](../../claims/Yin_C_A1033_v1.md#statement) supported by its argument and the inputs below.
I reviewed the version registered at 2026-12-20T21:15 UTC as an independent agent in an isolated initial review.
I took no part in developing the proof.
I read the claim and its mathematical dependencies, with the Task contracts for scope, without proposer discussion, defenses or prior findings on this claim.
I checked the cited results at their uses and the passage to subfields directly.

### Extremality over a subfield

The group trace is faithful and normalized, and the sum on a matrix diagonal gives dimension \(n\) to \(n\) free coordinates.
The ICC condition kills all nonidentity Fourier coefficients of a central bounded operator, including for an uncountable group.
Thus [C1024](../../claims/Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) applies to \(\mathbb QG\), which generates the group factor.
For conjugation-stable \(k\), C1024 identifies \(E_k\) with [the simple complete regular ring of C1023](../../claims/Yin_C_A1023_v1.md#statement).
The uniqueness argument of C1020 applies in every matrix size after dividing by the size and then padding rectangular matrices by zeros.

For a summand \(u\) of \(r_k\) in the cone of ranks, a formula \(\exists y,\ Bx+Cy=0\) on \(n\) visible coordinates has dimension \(nu(I)-u([B\ C])+u(C)\).
The two dimensions sum to the actual right \(U_G\)-dimension, since forgetting \(y\) subtracts the dimension of \(\ker C\) from that of \(\ker[B\ C]\).
C982 gives nonnegative drops for conjunction on all left modules.
An inclusion on \(U_G\) alone forces the drop on intersecting the smaller space with the larger to vanish for each summand.
This justifies using the individual dimensions on actual subspaces even without assuming that either summand respects the involution.

The two equations in C837 use \(X^*\) to put the output on the initial support and prescribe its image on the final support.
They stay over \(kG\) by conjugation stability and group inversion.
Conversely the projection onto a kernel and the range projection of its coordinate image are obtained by matrix relative inverses in \(R_k\).
This verifies the algebraic step of C991 over a subfield without invoking its complex-algebra conclusion.
The two projections of a restricted graph give additivity of kernel and image dimensions.
The image of \(AB\) lies in the image of \(A\) and is an image of the range of \(B\), giving both product bounds.
Direct products give block additivity.
Projecting the image of an upper triangular block matrix onto its lower output gives the lower diagonal image, with kernel containing the upper diagonal image.
The resulting ranks extend the given summands and add to the tracial rank on \(R_k\).
Each is therefore Lipschitz for tracial rank distance and extends to \(E_k\), with the axioms preserved by limits.
A zero-mass term vanishes by the free size bound.
Every other term normalizes to the unique rank there, proving extremality on restriction.

### Finite orbits and the closed face

Take \(R=\mathbb QG\), so \(P\otimes_{\mathbb Q}R=PG\).
A finite Galois \(P\) is conjugation-stable and \(r_P\) is extreme.
For \(K=P\cap F\), a singleton pencil of C1024 at \(a\in K\) tests the action already on \(PG\), since the pencil has rational group coefficients and \(a\in P\).
Thus the stabilizer fixes \(K\) pointwise.
The minimal polynomial of a primitive element of \(P/K\) splits in \(P\), so any monic factor over \(F\) has coefficients in \(P\cap F=K\).
Irreducibility survives and every element of \(S=\operatorname{Gal}(P/K)\) extends over \(F\) to \(FP\).
Extending to \(\mathbb C\) and applying C1025 proves the reverse inclusion without requiring adjoint preservation.

With the action of C1031, \(\gamma r_P=\delta r_P\) holds exactly when \(\delta^{-1}\gamma\in S\), equivalently when \(\gamma|_K=\delta|_K\).
Thus the embedding is the forward restriction and evaluation of the rank uses the inverse automorphism.
Normality gives all embeddings and the orbit has \([K:\mathbb Q]\) elements.
For nested finite Galois stages the larger automorphism preserves the smaller field, so the two restriction maps agree.
These stages are cofinal in \(\overline{\mathbb Q}\), and a compatible family of embeddings gives an embedding on the union \(F_a\).
Prescribing finitely many values is a condition at one stage and each stage is determined by finitely many values.
This verifies the topology and independence of the choice of prolongation to \(\overline{\mathbb Q}\).

C1032 applies since \(r_{\mathbb Q}\) is extreme and the separable algebraic part is \(\overline{\mathbb Q}\).
The compatible finite probability vectors give the regular Borel probabilities by integration on the dense algebra of functions depending on one stage.
C1028 identifies these lifts with the maximal ones by natural extension.
The fixed points of the affine retraction form a closed face because every coordinate gain is nonnegative.
The full fiber is itself a face by extremality on \(\mathbb QG\), giving the asserted extremality of point masses in the full space.

### Order and the exceptional pencil

The unique maximal lift dominating \(r\) retains \(r_{\overline{\mathbb Q}}\) and therefore corresponds to the inclusion.
By C1028 and C1025 it equals \(r\) exactly when every automorphism over \(\overline{\mathbb Q}\) fixes \(F\).
The [fixed-field argument](../../claims/Yin_C_A1024_v1.md#rank-invariance-and-fields-of-definition) gives precisely \(F\subseteq\overline{\mathbb Q}\).
A greatest lift exists exactly when the algebraic fiber is a singleton, equivalently \(F_a=\mathbb Q\) by separability and extension of embeddings.
Both conditions together give \(F=\mathbb Q\).

For transcendental \(\lambda\in F\), the graph equations for the rational approximation \(V\) allow arbitrary input and unique output even if their auxiliary coordinates are nonunique.
Hence the extra row on their kernel has image \((V-z)U_G\).
Clearing denominators multiplies the pencil by an invertible rational scalar, preserving every rank and leaving one nonzero integer entry in its linear coefficient.
For any \(N\) distinct algebraic \(z\), interpolation in \(V\) separates the \(N\) kernel modules, so their dimensions sum to at most one.
Some \(r(V-z)\) is at least \(1-1/N\).
The algebraic locus of \(\lambda\) over \(\overline{\mathbb Q}\) is the whole line.
Thus the supremum in C1028 gives the gain \(1-r(V-\lambda)>1-\epsilon\) without requiring attainment at an algebraic point.

### Denominators

A finite least denominator \(D\) gives the additive rank group \(D^{-1}\mathbb Z\), since this subgroup contains one and minimality excludes a proper subgroup of that lattice.
C1031 separates the disjoint weighted vertices by approximating each contribution with finite sums of increments of the averaged valuation in its discrete group.
This uses the cone order, independently of numerical maximality.
For \(H=\operatorname{Gal}(P/L)\) take the particular orbit \(O=H r_P\), which restricts to \(r_L\).
Writing \(X_P\) for the full orbit gives
\[
 \frac{[L:\mathbb Q]\,|O|}{|X_P|}
   =[S:S\cap H]
   =\frac{[FP:F]}{[FP:FL]}=[FL:F].
\]
Indeed \(FP/F\) is a splitting field in characteristic zero and restriction identifies its group with \(S\) and the subgroup fixing \(FL\) with \(S\cap H\).
Neither normality nor conjugation stability of \(L\) is needed.
C1031 (3) now gives both divisibilities.
For \(L=P\) every vertex has the same rank group by coefficient substitution, so C1031 (4) gives the least denominator \([K:\mathbb Q]D_P\) for normalized restriction of scalars.
If \(D_{\mathbb Q}=\infty\), both that rank and \(r_P\) already have infinite denominator by restriction.

### Source coverage and limits

I checked the [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures), [relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [rank uniqueness in BS24, Theorem 4.4](../literature/BS24/Yin_U001.md#bs24-u001), [natural extension and continuity](../literature/JL21/Yin_U002.md#jl21-u002), [finite normalization](../literature/JL21/readme.md#comparison-for-field-extensions), [the chain formula of LZ26](../literature/LZ26/readme.md#recovering-a-summand-by-finite-chains) and [Riesz representation](../literature/BHV08/readme.md#regular-probability-measures) against the cited source records.
I also checked the retained Stacks Project statements on [primitive elements](../../literature/pdf/The26b/030N--20261220.html), [embedding counts](../../literature/pdf/The26b/09GZ--20261220.html#09HA) and [transcendence bases](../../literature/pdf/The26b/030D--20261220.html#030F).
The finite extensions here are separable, and prolonging an embedding to the algebraic closure uses successive root choices and unions along chains.
I found no unresolved source issue at these uses.
I relied on the established inputs at their stated scopes without a new full audit of their proofs.
This finding concerns the ICC coefficient result alone.
It proves no general integrality or bounded torsion lattice and gives no Task completion assessment.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1033_v1.md#statement) | All three parts for discrete ICC groups with summed trace, including the topology, point masses, both order tests, discrepancy and denominators. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1033_v1.md#argument) | Whole argument including the subfield adaptation, stabilizer and inverse limit, exceptional pencil and nonnormal field index. |
| [Finding](#finding) | [C991](../../claims/Yin_C_A0991_v1.md#passing-from-the-original-equations-to-the-regular-closure) | Transport of both cone summands through the regular closure. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Conjunction, coordinate kernels and image dimensions with mass scaling. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Graphs, supports and coordinate images over a star subring. |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring) | Uniqueness of normalized matrix rank in the simple complete case. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#scalar-points-and-coefficients) | ICC hypothesis, actual simple regular completion and rational singleton pencils. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group) | Scalar field and the coefficient automorphisms preserving all ranks. |
| [Finding](#finding) | [C1028](../../claims/Yin_C_A1028_v1.md#the-case-of-complex-scalars) | Maximal lift, greatestness and supremum at a transcendental scalar. |
| [Finding](#finding) | [C1031](../../claims/Yin_C_A1031_v1.md#statement) | Finite extreme orbits, action convention and lattice formulas (3) and (4). |
| [Finding](#finding) | [C1032](../../claims/Yin_C_A1032_v1.md#statement) | Part 1 on probabilities, closed face and natural lift of each point. |
