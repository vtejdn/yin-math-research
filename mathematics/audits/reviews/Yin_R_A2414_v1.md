---
author: Yin
---

# Testing multiplicativity by one square in a matrix stabilization

## Finding

At 2026-12-29T20:27 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2444_v1.md#statement) and [argument](../../claims/Yin_C_A2444_v1.md#argument) of C2444 v1 for Yin.
I worked in an isolated agent context outside proof development, with the fixed Claim, the contract and the mathematical inputs below.
I received no earlier verdict on C2444, development discussion or author defense.
I formed my findings before comparing the relevant reviews of the earlier Claims.
The working copies of C2444 and C2442 had Git blob identifiers `2c6c011332e2a320baa668e2e558c803c52a5ff3` and `53ba27acc69ac171f960c44810fd867672cc5c61`, respectively.
The contract and C2357, C2428 and C2441 agree with commit `918950d7aa235c02ddb0e68764a43f6791668ebe`.

**The proof establishes both square tests and all the stated consequences.**
The dense pairs give determination and pointwise norm convergence for unital complex linear maps with fixed domain and target and a common bound on their completely bounded norms.
The unitary version tests multiplicativity on unital complete contractions.
This finding covers the separable source comparison in the analytic module of [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract).
It leaves the general reconstruction and the full-chain completion review outside its scope.

### The two generators

In (5) the strictly upper triangular part of \(D(a,b)\) has square \(\lambda^2 abE_{13}\) and cube zero.
Both orders of multiplication of \(R(X)\) and \(R(-X)\) give the identity by \(X^2=1\) and \(\mu^2+\lambda^2=1\).
In \(R_*(y)\) the two diagonal checks instead use \(yy^*=y^*y=1\).
Thus the six units give the required paired blocks, with \(B^2=B-1\) or \(B_*^2=-1,\ B_*^*=-B_*\).

I checked the permutation argument in C2428 with these replacements.
Each four-step transport cancels the two opposite weights in order, and the eleven splits insert only identity transports.
The product therefore fixes one label with weight \(W^{-1}\) and has a cycle of length 35 with total transport conjugate to \(W\).
Both markers have \(W^{35}=1\).
The polynomial \(\Phi_{35}\) for the companion matrix and the five-term average for the rational orthogonal marker annihilate their markers and take value one at one.
Applied to \((ST)^{35}\) they isolate the fixed label, and the same transports give (1).
Rotations and new crossings connect all labels with weight one.
Their paths extract the outer units and \(V_1,V_2\).
The polynomials \(V_2^2-V_2+1\) and \((V_2^2+1)/2\) select the identity coordinate in the respective cases.
The shifts and the elementary matrix or sign change then give all scalar matrix units of size \(36\cdot13\cdot24\).
The chosen entries of the remaining blocks give the inputs by division by \(\lambda\).

In the difference of two flips the same permutation places each weight difference between orthogonal input and output summands.
Its norm is the maximum of their norms.
For each paired block this takes the larger of the changes of the unit and its inverse.
For each of the last three units both changes have norm \(\lambda\|\Delta x\|\) when that input changes by \(\Delta x\), including the adjoint entry in the unitary case.
This maximum also handles the repeated auxiliary flip in (6).
Comparison with terminal identities gives \(M_{\rm current}\le C+\lambda M_{\rm next}\) with \(C\) uniform since all first inputs are contractions.
Thus \(1+C/(1-\lambda)\) bounds the truncations, and twice this bound times \(\lambda^m\) controls differences after \(m\) common steps.
The limits satisfy the recursion and the order identities by norm continuity.

As in C2441, replicating a corner along the diagonal makes the next extraction available at every prefix.
The first extraction already gives \(S_1^0,T_1\), sufficient to build \(S^0\) using (6).
Each datum takes finitely many substitutions.
In the unitary case adjoints in these formulas reduce to words since \(S^*=S,\ T^*=T^2\) and the coefficients are rational.
Consequently the algebra contains all prefix units and a generating set for \(1\otimes A\), including the needed adjoints.
The trivial marking yields exactly the scalar completion.
Commuting with its prefix units forces a constant diagonal in the string representation of C2442, whose entries lie in \(A\) by norm closure.

### Norms and arrows

Zero padding into sizes \(q^n\) gives \(\|F\|=\|f\|_{\rm cb}\) on every tail.
For \(P:=F(D)\), \(Q:=F(D^{-1})\), the general paired block after mapping has rows \((0,P),(-Q,1)\).
Its product in either order with its complement is \(\operatorname{diag}(PQ,QP)\).
In the triangular slot each of \(PQ,QP\) has just the excess \(\lambda^2(f(ab)-f(a)f(b))E_{13}\) over the identity.
In the rotation slot both products have diagonal \(\mu^2+\lambda^2F(S_{i+1})^2\).
The remaining blocks contribute zero error.
Hence after \(m\) steps the only term besides the first \(m\) weighted defects in (2) is \(\lambda^{2m}E_m\), which tends to zero by the uniform bounds.
Vanishing gives multiplicativity by density of pairs and scaling.
For two such maps \(f,g\), the entries carrying \(a_i,b_i\) and the successive flips also give
\[
 \lambda^i\max\{\|(f-g)(a_i)\|,\|(f-g)(b_i)\|\}
 \le \|(I_U\otimes(f-g))(S)\|.
\]
This proves determination and gives convergence on a dense set.
Uniform bounds extend it to \(A\) and justify the converse by approximation of \(S\) by finite matrices.

In (3) positivity at each matrix size follows from unital contractivity at that size.
The mapped unitary paired block has rows \((0,P),(-P^*,0)\), so its negative square has diagonal \(PP^*,P^*P\).
For the rotation, the off-diagonal terms cancel and these tests give both defects of \(F(y)\) multiplied by \(\lambda^2\).
The next flip is selfadjoint, so its two defects coincide with \(E_{i+1}\), and \(F\) fixes the two scalar inputs.
Iteration gives (3).
In the Stinespring representation a unitary compression preserves the whole vector norm on the subspace for both the unitary and its adjoint.
Both therefore preserve that subspace, and reduction extends to the generated \(C^*\)-algebra.
Faithfulness of the target representation gives the asserted star homomorphism, and the converse follows from unitarity.
Taking real and imaginary parts of a countable dense set in the unit ball and using \(h+\mathrm i(1-h^2)^{1/2}\) for selfadjoint contractions supplies such a marking.

The two Banach marks are those of C2442, with \(q\ge3\).
Their real and imaginary parts have vanishing square defects under a marked contraction on \(U\), since the two nonnegative defects for each unitary sum to zero.
The Jordan identity from polarization then fixes the generated Jordan star algebra, which contains all prefix units by the separated digits and the third-index calculation there.
The two-sign norm test removes the complementary rows and columns for each prefix corner.
Consequently a marked complex linear contraction acts entrywise by a unital complete contraction, and the converse follows on the finite stages.
The square condition thus tests exactly the multiplicative arrows among these maps.

### Ideals, the envelope and traces

Averaging over sign conjugations kills the off-diagonal entries in the later sites and averaging over permutations gives the normalized diagonal sum.
These averages preserve every closed two-sided ideal, are contractive at each matrix size and stabilize on each fixed finite input.
Density gives the projections in the Claim and their convergence to the identity.
Multiplication by prefix units extracts every entry of an ideal element at a finite stage and replicates it on the diagonal.
This proves extension from the intersection with \(A\), with the projection at depth zero giving the converse contraction.
For a boundary ideal \(U\otimes I\) in the generated cover \(U\otimes C\), the same projection at all sizes bounds the distance to \(I\) by the distance to \(U\otimes I\) on constant matrices.
The inclusion of the constant matrices gives the reverse bound.
Thus the map from \(A\) to \(C/I\) is completely isometric, forcing \(I=0\) by the quotient property of C2357.

The normalized matrix trace formula is compatible with every repetition and determines the trace on the dense union.
Extension and restriction are weak star continuous by uniform norm bounds.
Factoring the trace inner product on elementary tensors gives the spatial tensor representation, also after quotienting null vectors for a nonfaithful trace on \(A\).
In the scalar trace representation the right action is cyclic, so the trace vector separates the weak closure.
The projections of a central vector onto the finite stages are fixed by all conjugations there and are scalar.
Their convergence proves factoriality, and the increasing full matrix stages prove hyperfiniteness and infinite dimension.

The two full group quotients follow from unitary generation and (1).
Vanishing of the trace on \(x^*x\) for kernel elements \(x\) gives descent by Cauchy–Schwarz and positivity by lifting square roots.
Each vanishing condition defines a closed face, and their intersection can be empty.
The kernel is separable since the groups are countable.
For a dense sequence \((x_j)\) in its unit ball, \(-\sum_{j\ge1}2^{-j}x_j^*x_j\) converges in norm and exposes the intersection by evaluation whenever it is nonempty and proper.
The quotient preserves the trace representation, whose unital matrix subalgebras of unbounded dimension exclude finite-dimensional representation traces.

### Sources

The cited inputs suffice for the stated uses.
I checked the recorded Conway results and the relevant passages in the retained Paulsen and Anantharaman–Popa editions at the locators below.
Paulsen's multiplicative domain criterion agrees with the direct compression argument.
The tensor product statement applies to the tracial von Neumann algebras in their trace representations, and the repeated matrix embeddings have constant multiplicity \(q\).
No classification of hyperfinite factors is required.
I did not re-audit the books' proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2444 statement](../../claims/Yin_C_A2444_v1.md#statement) | All hypotheses and conclusions in both versions, including the precise map classes, topology and tracial assertions. |
| [Finding](#finding) | [C2444 argument](../../claims/Yin_C_A2444_v1.md#argument) | Entire proof, equations (1)–(6), finite extraction, norm limits, defects, ideals, boundary quotients and trace representations. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Criterion 3 at the separable operator algebra and tracial comparison only. |
| [Finding](#finding) | [C2357](../../claims/Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Positivity, Stinespring compression and the maximal boundary ideal of a generated cover. |
| [Finding](#finding) | [C2428](../../claims/Yin_C_A2428_v1.md#decision-reviewed-universal-triangle) | Paired blocks, markers, product transports, polynomial extraction, unitary generation and trace faces. |
| [Finding](#finding) | [C2441](../../claims/Yin_C_A2441_v1.md#decision-reviewed-countable-centralizer) | Iterated corner extraction and recovery of the auxiliary flip. |
| [Finding](#finding) | [C2442](../../claims/Yin_C_A2442_v1.md#decision-reviewed-banach-presentation) | Spatial matrix stages, prefix commutant and marked contractions. |
| [Finding](#finding) | [R2326](Yin_R_A2326_v1.md#finding) | Earlier coverage compared for dilation and the quotient property. |
| [Finding](#finding) | [R2398](Yin_R_A2398_v1.md#finding) | Earlier coverage compared for the finite construction and trace faces. |
| [Finding](#finding) | [R2412](Yin_R_A2412_v1.md#finding) | Earlier coverage compared for prefix extraction only. |
| [Finding](#finding) | [R2413](Yin_R_A2413_v1.md#finding) | Earlier coverage compared for the unitary marks and arrows. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#yin-edition) | Definition 1.3.14, §1.6 including Remark 1.6.1 and §5.1.1 including Proposition 5.1.3, pp. 12, 23–24 and 65–67, for matrix factors and tracial tensor products. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Chapters I–II and VIII §§1–5, including VIII.4.8, VIII.5.14 and VIII.5.17, for operator norms, functional calculus, closed range and representations. |
| [Finding](#finding) | [Pau02](../literature/Pau02/readme.md#yin) | Proposition 2.11, Theorems 3.18(iii), 4.1 and 15.16, pp. 16, 38, 43 and 219–220, for positivity, multiplicative domains, dilation and the envelope quotient. |
