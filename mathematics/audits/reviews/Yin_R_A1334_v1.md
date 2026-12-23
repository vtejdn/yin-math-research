---
author: Yin
---
# Independent review of the lower bounds on cyclic coset supports

## Finding

At 2026-12-23T08:30 UTC I independently reviewed for Yin the complete [C1378 v1 submission](../../claims/Yin_C_A1378_v1.md#decision-initial) of 2026-12-23T08:27 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed submission and review instructions without development dialogue, author defenses or earlier findings on this submission.
I checked the estimates from the root condition through the two applications and inspected the cited inputs and their existing reviews at the scopes below.

**Mathematical validity.**
The argument establishes (1)–(9) under the stated hypotheses.
The positions counted are pairs of a matrix coordinate and a left coset.
The linear lower bound for the binary example is conditional on a realization of (5) with bounded \(M\) and a sparse exact solution of (6) on a set of positive measure.

### Fixed and varying supports

For each label, the map between input and output cosets is bijective, and two labels producing the same exponent between the same positions coincide.
The absolute row and column sums are therefore at most \(M\), giving the norm bound by weighted Cauchy–Schwarz.
A rational relation expressing the root column in terms of the others would yield a finite group vector whose root restriction is a nonzero denominator.
Thus \(r\ge1\) and the generic rank after deleting the root is \(r-1\).
Off the zeros of a nonzero maximal minor the rank is \(r\), so every kernel vector has root coordinate zero.
Projection onto the orthogonal complement of the kernel preserves the trial vector's root coordinate.
The minor is a matrix entry of the exterior power, whose norm in singular vector bases is at most \(\sigma M^{r-1}\).
This proves (9) and gives \(\log^-\epsilon_F\le r\log M-\log|Q_F|\) almost everywhere.
The integer leading coefficient gives a nonnegative circle mean for \(\log|Q_F|\), proving the fixed bound even when the other columns are dependent.

Different connected components of the trial support in the formal graph have disjoint output sets at every phase.
Keeping the root component gives an admissible support in \(U_k\), hence \(\epsilon_k\ge\epsilon_{U_k}\).
Integrality bounds the numbers of incident positions at each input and output by \(M\), so the input graph has degree at most \(M^2\).
The ball has size at most \(\sum_{a=0}^{k-1}M^{2a}\), and a tree traversal determines its visited set, giving the stated bound on the number of connected candidates.
For each candidate the trial image is a finite-dimensional affine space, hence closed.
Taking an infimum over a countable dense set of coefficients gives its measurable distance from zero, and choosing the first minimizing set is measurable even at exceptional phases.

### Degree and information

Two determinant terms use the same selected inputs and outputs, so their superposed matchings split into alternating cycles, including cycles of length two.
If \(sg=g'z^n\), the label adds \(n\) to every starting exponent and its inverse subtracts \(n\).
Each cycle therefore contributes its signed difference of exponents independently of where the tree walk reaches it.
The return steps of the tree cancel the outward increments even after all insertions.
At the identity representative the resulting word is exactly \(z\) to the difference of the two exponents.
Its length is at most \(4(|F|-1)+2r\le6k\), and the identity belongs to \(S\).
This controls the span of the surviving exponents despite cancellation of other terms and requires no normality.

Fixing one minor per candidate gives a deterministic polynomial choice with entropy at most \(\log\sum_{j=1}^k M^{4(j-1)}=O(k\log M)\).
There are only finitely many exceptional phases in the combined rank tests.
The determinant bound gives \(0\le h(Q_F)\le k\log M\), and (9) bounds the positive excess in (2) by \(\log^-|Q_F|\).
Thus the squared weight in C1375 is at most \(D(D+k\log M)\), and a monomial has zero loss, covering \(D=0\) as well.
Restriction to the given event yields (3), whose first bound and the ball size give the logarithmic lower bound.
Under linear distortion the right side of the second bound in (3) is \(O_{M,C_0}(k^3)\).
For \(P>2k\log M\) the excess is at least \(P/2\), while otherwise \(pP^2\le4k^2\log^2 M\).
These cases give (4) and the stated exponent for \(p\ge cP^{-1+\eta}\).

### Exact and approximate trials

The sign of the upper right block gives Schur complement \(d+cV^{-1}b\).
Its almost everywhere nonvanishing gives an affiliated inverse, so block elimination excludes any nonzero finite group kernel vector.
For each auxiliary support the incident rows together with the target rows suffice to test consistency.
Countability gives one support with consistency on positive measure, forcing equality of the generic rational ranks since each exceptional rank set is finite.
This includes the empty auxiliary support when \(k=1\).

A common right denominator \(q(z)\ne0\) is a unit in \(U_H\).
The cleared identity \(V(Xq)=bq\) is coefficientwise in the group ring and yields \(X=V^{-1}b\) without moving \(q\) past a group label.
The bounded group polynomial \(fq\) belongs to \(U_H\), so its value on the identity basis vector lies in \(\ell^2(H)\), forcing \(fq\in\mathbb QH\).
Away from the zeros of \(q\), the cleared identities therefore give the trial output supported at the scalar identity coset with value \(f(\lambda)\).
The fixed support including the root has size at most \(k\) and \(\epsilon_F\le |f|\), which gives (7) on the whole circle.
For any approximate trial, adjoining the root gives the displayed combined norm and bounds \(\epsilon_k\) from above, as required for (3).

### Binary example

The finite event masses are comparable to \(1/(i\log m)\), so their sum stays bounded below and the overshoot at half the total tends to zero.
The dyadic \(R_j\) and integer exponents give rational functions over \(\mathbb Q\).
On \(E_i\) all \(s_j\) are nonzero and the dominant term has modulus at least \(2^P(i+1)^8/R_i\).
The sum of the other moduli is bounded by \(C2^{-P}\sum_j j^2(j+1)^{-8}\), uniformly in the list.
The reverse triangle inequality bounds the denominator away from zero there, and the unwanted fraction has modulus at most \(C'4^{-P}\le e^{-P}\) for all sufficiently large \(P\).
The second union ensures \(f_P\ne0\), and the first contributes at least a constant times \(P\) to the negative logarithmic integral in (7).
This proves the claimed support requirement without a conclusion about infinite supports or growth of the matrix size.

### Source completeness

I found no unresolved substantive source input.
[C542](../../claims/Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) and [R485](Yin_R_A0485_v1.md#integrality-limits-and-examples) give the maximal minor comparison and the [circle formula](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) from Lück, arXiv v2, (1.2), p. 3, with Haar probability and the leading coefficient retained.
[C1375, (2)](../../claims/Yin_C_A1375_v1.md#statement) and [R1331](Yin_R_A1331_v1.md#finding) allow dependence on the same phase and use exponent span after removing a Laurent power.
The later [discriminant attribution](../literature/Cos00/readme.md#resultant-and-discriminant-for-an-arbitrary-leading-coefficient) in its selected decision addresses the source question in R1331.
For [C1370](../../claims/Yin_C_A1370_v1.md#disjoint-events) I checked (4), (6) and (7), the equality of trace weights with event probabilities and the [rounded digit construction](../../claims/Yin_C_A1364_v1.md#independent-finite-observations-of-one-phase) also inspected in [R1326](Yin_R_A1326_v1.md#events-and-operator-domains).
Only the rounded digit blocks need independence.
The ambient convention in (5) agrees with [Linnell, §2](../literature/Lin93/Yin_U001.md#routine-lemmas-and-induction) on the subgroup embedding for left convolution.
The intersection used after clearing denominators concerns finite group polynomials only.
[C809](../../claims/Yin_C_A0809_v1.md#statement) measures the word distance to an output coset and serves only as a comparison.
I accepted the recorded Fourier, circle and affiliated ring foundations without a new audit of their original proofs.
This review covers the submitted claim and its input interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Submission](../../claims/Yin_C_A1378_v1.md#decision-initial) | Initial decision of 2026-12-23T08:27 UTC and its three declared dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1378_v1.md#statement) | All hypotheses and conclusions (1)–(8), including the exact and approximate tests and the binary example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1378_v1.md#argument) | Whole proof, including (9), exceptional phases, the exponent walk, the affiliated identities and the uniform estimates. |
| [Finding](#finding) | [C1375](../../claims/Yin_C_A1375_v1.md#decision-reviewed-polynomial-information) | Information bound (2) for the phase-dependent integer Laurent minor, including monomials. |
| [Finding](#finding) | [C542](../../claims/Yin_C_A0542_v1.md#a-choice-among-finitely-many-matrices) | Minor bound and nonnegative logarithmic Mahler measure on the circle. |
| [Finding](#finding) | [C1370](../../claims/Yin_C_A1370_v1.md#decision-reviewed-successive-products) | Finite event weights and separation in (4), (6) and (7) with parameter one. |
| [Finding](#finding) | [C809](../../claims/Yin_C_A0809_v1.md#statement) | Scope of the comparison with the distance to an output coset. |
