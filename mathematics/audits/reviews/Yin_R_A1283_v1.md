---
author: Yin
---

# Independent review of faithfulness and logarithmic costs for free group algebras

## Finding

At 2026-12-22T23:48 UTC I independently reviewed for Yin the [C1330 v1 candidate](../../claims/Yin_C_A1330_v1.md#decision-initial) registered at 2026-12-22T23:44 UTC, including the coefficient clarification made at 2026-12-22T23:47 UTC.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the claim, its mathematical inputs, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I formed my findings before consulting the reviews of the dependencies and received no development dialogue, author defense or prior review of C1330.
After identifying a possible ambiguity about coefficients I reread the clarified statement and checked substitution against the argument.

**The full argument proves the statement.**
The conclusion applies to faithful representations of the complex group algebra with the specified ranks.
The trace restriction in A0006 remains essential to the scope of that question.
I make no Task completion assessment.

### Ranks and rational expressions

With scalar base in GY19 the factor expectations to the base are the given faithful normal tracial states.
For a factor element \(a\), taking the expectation onto its factor before applying the product state gives the same value on \(ax\) and \(xa\) by bimodularity and the factor trace.
Normality and generation give traciality on the product, with no separability condition.

Splitting an entry product has Schur complement \(M\) at the unit pivot and removes one multiplication.
For an additive matrix of height \(k\) and width \(q\), the stack has width \(n=q+k\) and adds rank \(k\).
Entrywise expectation kills alternating centered products in the amplified factors.
The Gram matrices are positive and their sum has kernel equal to the joint kernel of the rows.
In C515 (2), \(\ker(L_i p)\) is the orthogonal sum of \(1-p\) and \(p\wedge\ker L_i\), giving precisely the claimed maximum with summed trace.
One maximizing projection is the support of the expectation of the joint kernel, including zero for trivial kernel.
Here \(p\) ranges over the same complex projections in all realizations, so each term is fixed by factor ranks and integral under the stated hypothesis.
Subtracting the added identity ranks preserves both conclusions.
The maximal nonzero Laurent minor of a single Haar input vanishes on a finite set, and the zero matrix has rank zero.
This justifies iteration for the two Haar families.

For an affiliated matrix \(W=v|W|\), the spectral inverse on the support followed on the right by \(v^*\) gives the relative inverse.
Thus kernel and image on affiliated columns are the modules of \(1-v^*v\) and \(vv^*\), with equal traces of the two supports \(v^*v,vv^*\).
Invertible left operations preserve the kernel and invertible right operations preserve the image.
In the product denominator the upper right inverse block is \(A_1^{-1}c_1 b_2 A_2^{-1}\).
The inverse construction has Schur complement \(bA^{-1}c\), whose rank is the difference of two integral ranks and lies in \([0,1]\).
A nonzero value has full support on both sides by faithfulness and finiteness.
Induction therefore detects every allowed inversion and equality by rank, using differences for equality.
This gives a well-defined bijection on marked division rings respecting scalars and adjoints.
Elimination over them gives the matrix ranks, including those of the new marking.
The block inverse formulas use only earlier denominators and their inverses, bounded polynomial entries and the prescribed inverse at each inversion step.

### All reduced words

The kernel of the degree map consists of vectors constant on each five-element block.
A nonzero such vector has \(\ell^1\)-norm at least five, whereas a difference from (3) has norm at most four.
The formal vectors in (3) are distinct, so phase invariance gives orthogonality even for repeated or scalar original unitaries.
Each element of (3) has trace square norm one because it is unitary.
The five factors telescope to \(u_j\).
The circle map and its inverse preserve the circle, and both denominators have modulus at least \(1/2\).
Consequently recovering \(v_i=s_i^*g_i\) and then each \(u_j\) adds only rational constants and uniformly bounded inversions.
Substitution retains the given coefficients and inverse bounds of the original expression.

In the algebraic free product the inner product of reduced products factors at matching letters, since the centered remainder at each junction has zero trace.
Different patterns or lengths give zero.
Faithfulness of the factor traces therefore gives injectivity on the algebraic tensor spaces.
In particular the Laurent algebras of the \(h_i\) have free product with basis the reduced \(h\)-words, since \(f\) is a circle homeomorphism.
For the larger continuous circle algebras this same injectivity permits the algebraic map to commuting torus functions.
Specializing all but one coordinate to one gives a pole at \(2\) for a positive exponent and at \(1/2\) for a negative exponent of the inverse circle map.
A Laurent polynomial cannot agree there as a rational function, and equality on the circle would force that agreement.

The only adjacent \(A\)-letters before centering arise in disjoint pairs \(g_i g_j^{-1}\) with \(i\ne j\).
Their labels and those of the individual letters recover the ordered \(g\)-letters by (3).
At an interior position a scalar relation among the \(l h_w r'\) would yield a combination of \(h_w\) proportional to \(l^{-1}(r')^{-1}\).
The torus test excludes a nonzero proportionality for nonzero exponent vector.
The two remaining cases have both outside factors absent or mutually inverse.
The empty \(h\)-word would then have caused grouping or cancellation, respectively.
Independence with the identity proves independence modulo scalars in both cases.
Endpoint multiplication by fixed units preserves ordinary independence.

A scalar interior choice merges two \(A\)-blocks, so only the centered interior choices contribute in maximal degree.
Distinct block sequences separate by independence in the \(A\) tensor positions.
For a fixed sequence the endpoint and centered interior lists are independent in their respective positions, with each tuple encoding at most one word.
This also covers a single block with no interior position.
Degree zero uses the \(h\)-words alone, proving injectivity on the entire complex group algebra.

### The two witnesses

I checked [C1329](../../claims/Yin_C_A1329_v1.md#statement) with [R1282](Yin_R_A1282_v1.md#finding) and the [C1328 shift construction](../../claims/Yin_C_A1328_v1.md#two-shifts-with-prescribed-costs) with [R1281](Yin_R_A1281_v1.md#finding).
The same five elements in the represented division ring give identical integral matrix ranks for every admissible \(\phi\).
The common similarity and rescaling preserve \(XY=YX/2\) and change each logarithmic weight by at most \(2\log 2\).
The four Cayley arguments have norm at most two, so each inverse of one plus the transform has norm at most \(3/2\).
The fifth element supplies \(i\), allowing recovery of both contractions over \(\mathbb Q\) using \(2\cdot 5\cdot 5=50\) generators.

For \(Z=bA^{-1}c\) equal to either contraction, left and right shears with off-diagonal blocks \(bA^{-1}\) and \(-A^{-1}c\) reduce the border to \(A\oplus Z\).
The shears and their inverses are uniformly bounded, and injectivity needs no bounded inverse of \(Z\).
The two fixed rational borders admit fixed integer multipliers clearing all coefficients.
For every such change of coordinates the right side of C1192 (3) is bounded by the fixed matrix sizes and the logarithms of the uniform norm and inverse norm bounds.
Applying the 1-Lipschitz function \(t\mapsto\min(T,(-t)_+)\) to the quantiles thus costs \(O(1)\) uniformly in \(T,\phi\), even without logarithmic integrability.
The denominator summand has uniformly bounded cost, and \(J_T(Z)=I_T(Z)\) for these injective contractions.
Both targets diverge, so the additive errors preserve the two orders for each \(\phi\).
Monotone convergence and bounded positive logarithmic parts give both integrals equal to \(-\infty\).
The constant term of the convergent power series for \(f\) gives \(\tau(h_i)=1/2\), excluding the regular trace.

### Source coverage

I found the sources adequate for these uses.
I checked GY19 arXiv v1, Definition A.1 on p. 30 and the conclusion after Proposition A.2 and Proposition A.3 on p. 32, with the [trace argument](../../claims/Yin_C_A1299_v1.md#free-amalgamation-and-subalgebras) and [R1250](Yin_R_A1250_v1.md#finding).
I checked the [JZ19 support conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [R340](Yin_R_A0340_v1.md#whole-finding) for C398.
For C515 I checked [R458](Yin_R_A0458_v1.md#finding), the [projection argument of C7 v13](../../claims/Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support), [R20 v13](Yin_R_A0020_v13.md#whole-finding) and the [BBL21 trace calculation](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
On adjoining the complementary projection to the two restricted kernels, the expected meet is invertible by finite dimensionality, as required for that calculation.
I checked the area and expansion arguments of C1192 with [R1143](Yin_R_A1143_v1.md#finding) at (3).
I accepted the underlying external results at these interfaces without re-auditing their original proofs.

SS15 arXiv v1, [Definition 2.1 on p. 4](../../literature/pdf/SS15--arxiv-v1.pdf#page=4) and Corollary 3.3 on p. 8, supplies the comparison for separable preduals at \(d=1\).
The printed rectangular kernel trace subscript on p. 4 should refer to the input width.
The stated square reduction via \(A^*A\) avoids this issue.
The proof here uses C515 for rank transfer.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1330 v1 statement](../../claims/Yin_C_A1330_v1.md#statement) | Both parts including the clarified coefficient convention, prescribed bounds, marked isomorphism and (1)–(2). |
| [Finding](#finding) | [C1330 v1 argument](../../claims/Yin_C_A1330_v1.md#argument) | Whole argument including (3)–(4), all reduced words and both integral borders. |
| [Finding](#finding) | [GY19](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Free product, normal inclusions, faithfulness and factor expectations. |
| [Finding](#finding) | [C398 v1](../../claims/Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Linearization, affiliated columns and rank invariance. |
| [Finding](#finding) | [C515 v1](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Equation (2) for the two positive Gram matrices. |
| [Finding](#finding) | [C1328 v1](../../claims/Yin_C_A1328_v1.md#statement) | Admissible functions and growth conventions for (5). |
| [Finding](#finding) | [C1329 v1](../../claims/Yin_C_A1329_v1.md#a-common-division-ring) | Fixed five unitaries, common matrix ranks, commutation, recovery and both costs. |
| [Finding](#finding) | [C1192 v1](../../claims/Yin_C_A1192_v1.md#a-bound-for-changing-coordinates) | Equation (3) with summed trace and uniformly bounded coordinate changes. |
| [Finding](#finding) | [SS15](../../literature/pdf/SS15--arxiv-v1.pdf#page=8) | Definition 2.1 and Corollary 3.3 as a comparison only. |
