---
author: Yin
---

# Strict expansion and reflected phases for affine coefficients

## Finding

At 2026-12-15T18:38 UTC an isolated Codex reviewer for Yin checked the entire [F0424 v1 candidate](../../claims/Yin_C_F0424_v1.md#decision-expansion-candidate) dated 2026-12-15T18:35 UTC.
The reviewer took no part in development and first inspected the statement, proof, applicable contracts and necessary mathematical inputs without development dialogue, defenses or earlier review conclusions.
After forming the findings below, the reviewer compared the relevant field and density checks in [the review of F0423](Yin_R_F0427_v1.md#finding).

All three assertions hold at the stated scope, including singular or zero drift.
The phase conclusion is deterministic and permits a different minimizing pattern at different sizes.
This review establishes no probabilistic estimate or Task completion.

### Expansion and the two maps

An annihilator of dimension at least \(q-\dim V\) cannot map into \(V^\perp\) for a nonzero proper \(V\) under (1), using fullness if the annihilator is the whole space.
Here the transpose uses the bilinear pairing, and conjugation gives the adjoint result.
A common noise kernel line would have total image dimension at most one, contradicting (1) for \(q>1\).
The same argument for the adjoint gives the other positive Gram sum, with nonzero noise sufficient in dimension one.

For \(A_pU=VA'_p\), expansion on \(\operatorname{im}U\) gives \(\operatorname{rank}U\le\operatorname{rank}V\) and expansion on \(\ker U\) gives the reverse inequality.
Thus the common rank is zero or full.
Subtracting an eigenvalue in the endomorphism case and composing with one inverse pair in the general case prove scalarity and proportionality, respectively.
For fixed signs the involution \((T,H)\mapsto(H^{\mathsf T},T^{\mathsf T})\) therefore acts by one sign \(\tau\) on any nonzero solution line.
Substituting \(T=\tau H^{\mathsf T}\) yields \((H^{-1}A_p)^{\mathsf T}=\tau\sigma_p H^{-1}A_p\) with \(\sigma_0=1\).
The substitution reverses, and normalization preserves the homogeneous equations.

Equality in the first-column dimension estimate forces equality on the remaining kernel \(F\) and excludes additional kernel directions in \(AE\).
The induction hypothesis and fullness give \(AF=F\).
If the first projection is full, quotienting out the free columns of \(F\) leaves two graphs whose component maps intertwine every coefficient and hence are matching scalars.
This gives exactly the asserted row subspaces, including the zero projection case by induction.
Conversely, changing column basis reduces such a space to free columns, preserved in span by fullness.
A proper row subspace has a common nonzero annihilator.
The lower bound on \(\sum_{Y\in\mathcal B_E}Y^*Y\) excludes it and defines a closed condition since each entry of the sum is a sum of entries of the plane projection.
On the resulting compact set the positive image sum has rank at least \(h+1\), giving the stated eigenvalue margin.

### Specialization and sources

The fixed invertible evaluation injects \(U\otimes\mathbb F^b\) into \(AU\otimes\mathbb F^b\).
Equality gives square diagonal blocks, both retaining the invertible evaluation, so the dimension descent terminates.
For the matrix-unit list on each block, invariance gives \(PV\supset AU\otimes\mathbb F^b\) by extracting each site coordinate and sending it to each output site, including for the drift.
Since \(V\subset U\otimes\mathbb F^b\), strict expansion forces every nonzero invariant space to be full.
Conversely, equality for a proper nonzero \(U\) would make \(U\otimes\mathbb C^b\) invariant at a regular complex specialization.

I checked the cited Hungerford statements and locators against the printed pages below and accept them as inputs without auditing their original proofs.
The unital matrix algebra acts faithfully and simply, with scalar commutant by the eigenvalue argument over the algebraic closure.
Jacobson density thus realizes arbitrary images on a finite basis, so finitely many words have nonzero basis determinant.
All basis changes lie in a common finite separable extension in characteristic zero.
In the primitive element presentation the multiplication determinant of any nonzero field element is nonzero rational and equals the product of its sheet values away from poles and ramification.
This excludes only finitely many base points for the word determinants, basis changes, active entries and nonzero pivots.
The signed systems have nullity at most one, and elimination in the same extension preserves each existing solution line and transpose sign after removing singularities.
With no active letters strict expansion forces a scalar nonzero drift and the positive transpose sign.
I found no missing substantive source input.

### From averaged errors to a common phase

For total error \(\epsilon_n\) in (3), take \(t_n=(\epsilon_n+1/n)^{1/3}\).
Thresholding squared errors at \(t_n\) loses \(O(t_n^2 n)\) sites for the drift and \(O(t_n^2 n^2)\) edges in either direction.
Discarding sites incident to more than \(t_n n\) bad edges loses \(O(t_n n)\) further sites.
Uniform boundedness and the mean lower bound therefore give a good reference with \(\|H_r\|_{\rm HS}\) bounded away from zero, and good neighborhoods have the required intersections.
The variance term controls the replacement of \(\bar\rho\) by a unit phase even at zero.

The two triangle products are conjugate because every edge reverses by conjugation.
Before identifying signs, multiplying transpose coefficients by arbitrary unit phases already preserves (1).
Thus the first orientation and drift give an invertible limiting pair, forcing equality of the two product limits in each active color and hence real signs.
Normalizing the limiting pair then controls \(r\) for the varying tuples.

Through one common neighbor the two ratios are \(u_{al,j}\bar u_{ar,j}\) and \(u_{ra,j}\bar u_{la,j}\), which agree.
A sequence of sites violating (6) for every choice of the site phase would therefore give a limiting endomorphism pair \(X,Y\) with \(DX=YD\) and \(B_jX=YB_j=v_jB_j\).
Scalarity and any one active color force a unit scalar, a contradiction.
Returning to the original errors gives \(\sigma_j\lambda_l-\bar\rho_{il,j}\lambda_i=o(1)\) uniformly on good pairs since the reference products have nonzero limits.
This has exactly the phase convention of F0406, and the omitted pairs contribute \(o(1)\) by boundedness.
Every subsequence admits this further extraction, proving (4) and the uniform lower bound by contradiction for fixed compact family, bounds and positive mean margin.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0424_v1.md#statement) | All three assertions, quantifiers and uniform conclusion. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0424_v1.md#pairs) | Complete proof beginning with duality, ranks, scalarity and signed forms. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0424_v1.md#amplification) | Equality characterization and compact plane margin. |
| [Finding](#finding) | [Flags](../../claims/Yin_C_F0424_v1.md#flag) | Two bases, fixed evaluation, matrix units and specialization on all sheets. |
| [Finding](#finding) | [Triangles](../../claims/Yin_C_F0424_v1.md#triangles) | Both orientations, uniform site comparison and averaged conclusion. |
| [Finding](#finding) | [Pencils](../../tasks/Yin_T_F0013_v2.md#contract) | Arbitrary square drift and noise convention only. |
| [Finding](#finding) | [Phase distance](../../claims/Yin_C_F0406_v3.md#statement) | Ordered pairs, conjugation, signs and common site phases only. |
| [Finding](#finding) | [Duality](../../claims/Yin_C_F0385_v12.md#low) | Annihilators and joint noise kernels only. |
| [Finding](#finding) | [Word algebra](../../claims/Yin_C_F0423_v1.md#flag) | Density and specialization of a finite word basis. |
| [Finding](#finding) | [Field zeros](../../claims/Yin_C_F0423_v1.md#curve) | Primitive element and multiplication determinant on simple sheets. |
| [Finding](#finding) | [Primitive element](../../literature/pdf/Hun74.pdf#page=313) | Hun74 V.6.15(i), pp. 287–288, finite separable extension. |
| [Finding](#finding) | [Density conventions](../../literature/pdf/Hun74.pdf#page=444) | Hun74 IX.1.5 and IX.1.8, p. 418, faithful simple action and interpolation. |
| [Finding](#finding) | [Density](../../literature/pdf/Hun74.pdf#page=446) | Hun74 IX.1.12, pp. 420–421, natural representation and finite basis. |
