---
author: Yin
---

# Independent review of the quadratic spectrum on one selfadjoint variable

## Finding

At 2026-12-21T10:53 UTC I found that the [argument of C1067 v1](../../claims/Yin_C_A1067_v1.md#argument) proves its [statement](../../claims/Yin_C_A1067_v1.md#statement), including uniqueness, the five equivalent conditions and the example.
I checked Git blob `1ef48145d12b7ef3d349518fcf84bd73fde482c5`.
This finding concerns the Claim alone.

I reviewed the mathematics for Yin in an isolated agent context without participating in proof development or repair.
I received the objective, the fixed Claim, its input scope and the applicable rules.
I formed my initial findings from the mathematics before consulting the assessments and prior project reviews.
I received no proof-development discussion, author defense or prior verdict on the Claim.

### Degrees and comparison

The kernel of the map for a stack is the intersection of the individual kernels, so the gain for \(b_k\) is the rank on \(K_k(S)\).
On this subspace the second inequality of (3) bounds the degrees of both \(Lz\) and \(TLz\).
The first inequality makes the kernel of the resulting observation modulo \(P_k\) a subspace of the kernel for \(C\).
The rank of the composite is at most the rank of the observation on \(K_k(T)\).
This proves the comparison, and direct sums, scale invariance and zero normalization hold from the definition.

Each cancellation lowers the sum of column degrees and preserves full rank at every real input, excluding a zero column.
The map \(z\mapsto Uz\) identifies the space where \(Y'z\) has degree less than \(k\) with \(K_k(X)\), since the top block of \(Y\) is the identity.
Independent leading vectors give both the separate bounds on the degrees of \(z_i\) and the nonzero leading Gram determinant in (4).
This proves the limit formula, including degree zero and empty matrices.

Polarization supplies a nonzero pivot in every nonzero remaining rational form, so diagonalization can stop with a zero block.
Clearing a squared denominator preserves nonnegativity away from finitely many points and continuity supplies those points.
I checked the complex case of [HS19, arXiv v1, Proposition 2.2 and Theorem 2.6, pp. 6–8](../../literature/pdf/HS19--arxiv-v1.pdf#page=6), including the cancellation proof.
The images at conjugate roots are orthogonal, so the two projected numerators vanish at their respective denominator roots.
At a real root \(Q(\zeta)=0\).
Orthogonality removes the cross terms in the Gram product and each step lowers the denominator degree, even for singular forms.
I checked the column reduction directly and used [For75](../literature/For75/readme.md#yin-edition-and-inspection-limits) only for context.

At both ends of the line the normalized columns retain full rank, and the polynomial square result converts the two uniform bounds to the required algebraic order.
The congruence identity of C1064 applies to the product of shears because both endpoint forms have a uniform positive lower bound.
Its homomorphism vanishes on each shear, and zero normalization removes the scalar factors in (5).
This gives (6) without requiring bounds for intermediate forms.

### Coefficients and the law

Stacking \(S,T\) preserves the value for \(T\) before and after appending \(C\) by the same two-sided comparison up to constants.
The shear in the \(S\) stack leaves two leading vectors distinguished by the last row and the second row of \(S\), also for \(k=1\).
The \(T\) stack already has independent leading vectors.
The two gains are therefore successive differences of \(h\), with the first at least the second by the additional background.
Comparison of successive scalar forms up to constants gives \(h_j\le h_{j+1}\).
Thus the nonnegative differences \(h_k-h_{k-1}\) decrease to a limit, and telescoping gives the unique coefficients of total mass \(h_1\).
The bound \(b_k(X)\le b_\infty(X)\) gives finite values in the converse and permits passage to the limit in each gain comparison.

I checked the split and its compatibility with restriction in C1062 and the representation step of C1066.
The iterated localization supplies every positive inverse required for recognition, and those inverses remain bounded in the generated affiliated realization.
The [logarithmic ring property](../literature/HS07/Yin_U001.md#affiliated-logarithms) preserves the required integrability.
The spectral law of the marked selfadjoint image has mass one and is fixed by the normal trace preserving identification.
The summed matrix trace gives the logarithm of the determinant with the stated base conversion.
The logarithmic condition on \(x\) controls all polynomial entries, so multiplication on the probability space gives the converse.

### Symmetry, extension and closure

For \(L_d\) each monomial from degree \(k\) through \(k+d-1\) occurs independently modulo \(P_k\), while the adjoint has one column of degree \(d\).
Their difference in value is \(d h_1-h_d\), since the integral is unchanged by adjoints.
Vanishing for every \(d\) is exactly the vanishing of the finite coefficients.
The remaining determinant terms respect adjoints at every size.

The adjugate formula gives all successive inverses in \(R\).
Conversely the inverses of the scalar positive quadratics give both linear factors as units since each factor commutes with the product and its inverse.
Thus the fraction map is defined even with a noncommutative target, and uniqueness of the successive inverses identifies \(R\) with the localization.
C1064 gives the unique extension of the continuous part.
For \(q\) without real zeros the lower bound for \(q^*q\) makes \(q^{-1}\) algebraically bounded, so its invariant value vanishes.
By (6) the value on \((x-i)^d\) is \(h_d\), so the congruence homomorphism gives \(h_d=d h_1\) and contributes \(n w(q)\) on \(q I_n\).
Clearing a denominator therefore determines the invariant extension uniquely.
The rational growth limit of C1062 restricts to \(b_\infty\), proving sufficiency.

In (7), \(4\log((1+y)/(1+y/2))\) dominates \(y\) on \([0,1]\) and \(1\) on \([1,\infty)\).
Taking the pointwise limit first and then sending \(s\) to zero forces linearity of \(h\).
Bounded points are continuous at zero by C1059.
Truncation and finite partitions approximate every finite set of integrals, and the additional atom has vanishing weight with contribution tending to \(h_1 b_\infty\).
Each approximant has finite support and hence satisfies the scalar boundedness test.
For \(b_1\) the first two values are both one, violating linearity.

I compared the invoked results with [R1018](Yin_R_A1018_v1.md#finding), [R1020](Yin_R_A1020_v1.md#finding), [R1022](Yin_R_A1022_v1.md#finding) and [R1023](Yin_R_A1023_v1.md#finding) at the uses above.
For each of those four Claims, restoring the initial selector and omitting the later decision reproduces the reviewed Git blob.
I also checked the representation passage of C1066 before and after its assessment update.
I relied on the recorded source checks for the affiliated algebra and logarithmic ring, without re-auditing those original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1067_v1.md#statement) | All finite rectangles, the measure and coefficient classification, the five equivalent conditions, uniqueness and the example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1067_v1.md#argument) | Whole proof including (1)–(7), both converses, sums of squares, localization and both pointwise closures. |
| [Finding](#finding) | [C1059](../../claims/Yin_C_A1059_v1.md#definition-of-the-spectrum-of-finite-systems) | Quadratic comparison, empty sizes, normalization, topology and scalar boundedness. |
| [Finding](#finding) | [C1062](../../claims/Yin_C_A1062_v1.md#decision-reviewed-scale-decomposition) | The split on both algebras, pullback and the rational determinant limit at infinity. |
| [Finding](#finding) | [C1064](../../claims/Yin_C_A1064_v1.md#decision-reviewed-extension) | Forms at zero normalization, congruence homomorphism and unique extension through the iterated localization. |
| [Finding](#finding) | [C1066](../../claims/Yin_C_A1066_v1.md#the-points-and-their-comparison) | Generated realization of the continuous point, spectral law for the marked generator, converse and uniqueness. |
| [Finding](#finding) | [Sources and scope](../../claims/Yin_C_A1067_v1.md#sources-and-scope) | Complex pole cancellation in HS19 including singular forms and the background-only use of For75. |
