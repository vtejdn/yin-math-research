---
author: Yin
---

# Independent review of the conormal operator, its measurement and the right commutators

## Finding

At 2026-12-20T02:12 UTC I independently reviewed the full [statement](../../claims/Yin_C_A0841_v1.md#statement) and [argument](../../claims/Yin_C_A0841_v1.md#argument) of C841 v1 for Yin, registered in the [open decision](../../claims/Yin_C_A0841_v1.md#decision-initial) of 2026-12-20T02:04 UTC.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the claim, its mathematical inputs, the applicable rules and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my mathematical findings before consulting the reviews of the input claims.
I then checked the additional Fox and Bergman–Dicks source references and reread the affected passages.
I received no previous finding on C841, development discussion or author defense.

**All four parts follow at the stated scopes.**
For (A5) the argument gives the right-exact sequence, the augmented cocycle equations and the exact gauge identities.
The Hilbert–Schmidt comparison uses the trace space of the generated algebra and identifies a closure.
The calculation of the commutators themselves applies in any right representation with the indicated multiplication order.
This finding leaves the wider completion criteria of A0009 outside its scope.

### Presentation and descent

On the multiplication kernel the defect of left linearity in the proposed universal map is \(\delta(c)\sum_i a_i b_i=0\) for a left multiplier \(c\).
The inverse to the base change identification sends \(b\otimes\omega\otimes a\) to \(\omega\otimes(a\otimes b^{\rm op})\).
Moving a left or right factor of \(F\) across either balanced tensor product gives the same element by the stated right action.
After base change both terms in \(d(I^2)\) vanish and \(d(upv)=u(dp)v\) for \(p\in I\).
Thus the quotient by the image in (2) represents exactly the derivations annihilating the ideal, which proves right exactness.

Both \(xx^{-1}\) and \(x^{-1}x\) differentiate to zero under the given inverse rule.
Consequently arbitrary generator values give precisely the free derivations and the evaluated rows give all the conditions for descent.
Every ideal expression uses finitely many rows, so intersection suffices even for an infinite list.
The inner derivation on a free bimodule generator gives \(Jd_0=0\) as a matrix identity.
The triangular multiplication test works for distinct diagonal actions and independent formal adjoint letters.
Inverting each triangular pivot uses the two actual diagonal inverses on the indicated sides of \(\delta(D)\).
Factoring through another quotient requires and suffices that both diagonal maps and the derivation kill its kernel.

### Measurements with the same letter

I checked [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) with [R793](Yin_R_A0793_v1.md#finding) for the scalar amalgam of \(N\) and the circle algebra.
In the mixed trace \(\tau(z^*a^*c z d b^*)\), replacing \(a^*c\) by its centered part gives zero after expanding \(d b^*\) into its trace and centered part.
This yields the product inner product on the tensor square including the opposite factor.
The same isometry works on every coordinate and every finite row list.
The marked law from [C832](../../claims/Yin_C_A0832_v1.md#recovering-the-marked-law) with [R786](Yin_R_A0786_v1.md#finding) fixes the input algebra and its generators, hence all these mixed evaluations by the reduced rule.

In products and inverses of the triangular letters the off-diagonal block depends linearly on the variations, since products of two strictly upper triangular blocks with a diagonal factor between them vanish.
At a relation the diagonal vanishes, so the sole possibly nonzero diagonal block of the Gram matrix is \(|t|^2\sum_i ((Jh)_i+k_i)^*((Jh)_i+k_i)\).
The summed trace gives (3) without a matrix normalization factor.
The substitution \(L(\epsilon t)=\epsilon L(t)\) cancels the scalar logarithm at any positive scale.
Subtracting the two separate squared norms from the combined measurement at \(k\) and \(ik\) gives \(2\Re\langle Jh,k\rangle\) and \(-2\Im\langle Jh,k\rangle\).
Thus the tests determine the operator on a dense set with arbitrary output references, even for dependent rows.
Boundedness gives its unique extension and adjoint, and summing the vector states on the coordinate identities gives the required trace for every spectral projection of the modulus.

For [C838, (4)](../../claims/Yin_C_A0838_v1.md#gluing-several-relation-pencils-at-one-vertex) with [R792](Yin_R_A0792_v1.md#finding), at trivial holonomy both residual kernel projections are identities.
A negative letter differentiates the inverse of the initial edge label, and all occurrences of one generator carry the same variation.
The repeated input and averaged output give exactly \(-1/\sqrt{N_0m_i}\) times each word derivative.
The final edge of cycle \(i\) has its own row and ends at the common vertex, where the input gauge is the identity.
An arbitrary reference on that row in the common vertex column is multiplied by an invertible unitary row gauge and by \(1/\sqrt{N_0m_i}\).
The gauge and its inverse preserve the test span, so one can prescribe all these references simultaneously, including on length-one loops.
A trivial empty word gives a zero derivative.
[C832, (2)](../../claims/Yin_C_A0832_v1.md#a-perturbation-at-the-regularization-scale) applies to these bounded rectangular perturbations in the free product without requiring a unitary path.

### Right multiplication and closure

The rank-one map is \(\xi\mapsto a\langle b^*,\xi\rangle\), giving exactly the preceding tensor inner product.
Allowing both vectors in \(L^2(N)\) exhausts finite rank by taking finite sums.
Cyclicity gives \(\rho_c(\lambda_a P_\Omega\lambda_b)\rho_d\,\xi=ac\,\tau(db\xi)\), the tensor of \(ac\) and \((db)^{\rm op}\).
Hence both row operations have the stated order.
Taking adjoints in \(L^2(N^e)\) reverses each product and conjugates its coefficients, yielding \(J^*\) and \(d_0^*\) on columns.
Density of the finite-rank inputs and boundedness of the maps identify the closed image with \(\overline{\operatorname{ran}J^*}=(\ker J)^\perp\).
No assertion of equality of algebraic images follows from this step.

Independently, expanding \([\rho_b\rho_{x_j}\rho_a,K]\) places \(\rho_a K\rho_b\) in the \(x_j\) commutator.
For a negative occurrence the inverse identity gives \(-\rho_{a x_j^{-1}}K\rho_{x_j^{-1}b}\) there.
These operations are bilinear in the tensor factors and preserve every two-sided ideal, proving (1) on operators and on the corresponding algebraic quotients.

### The two group calculations

Right augmentation deletes each suffix and retains the signed prefix including the inverse letter for a negative occurrence.
The relator equations are necessary and sufficient since the cocycle rule extends linearly to a derivation with this right action.
For the two-sided calculation write \(U_j=1\otimes(x_j^{-1})^{\rm op}\).
If \(a x_j b=e\), then \(\Phi(a)U_j=a\otimes b^{\rm op}\).
If \(a x_j^{-1} b=e\), then \(\Phi(a x_j^{-1})U_j=a x_j^{-1}\otimes(x_j^{-1}b)^{\rm op}\).
This verifies the matrix identity entrywise before any restriction to tangent vectors.
The same unitary coordinates give \(U_j(d_0)_j=\Phi(x_j)-I\).
In the regular group representation the diagonal group unitaries have the regular trace, so [C836](../../claims/Yin_C_A0836_v1.md#inclusions) with [R790](Yin_R_A0790_v1.md#finding) applies to the whole family in these coordinates.
The normal inclusion preserves matrix operations, graph and spectral projections and their traces.

For each bounded matrix the affiliated inverse on its support gives the same kernel projection on affiliated columns, bounded columns and Hilbert space vectors.
On affiliated columns the image is the full range projection summand.
The invariant vectors are constant functions in the regular representation, giving zero projection for infinite \(G\) and a projection of trace \(1/|G|\) for finite \(G\).
The inner image therefore has dimension \(1\) or \(1-1/|G|\), respectively.
The additive dimension formula for the cocycle exact sequence gives the asserted values, including zero for the trivial group.

### Source coverage

I accept the degree-one dimension equality of [Peterson and Thom, arXiv v2, pp. 5–6](../../literature/pdf/PT11--arxiv-v2.pdf#page=5).
I checked the dimension convention, cocycle sequence, Theorem 2.2 and Remark 2.3 there against the [source unit](../literature/PT11/Yin_U001.md#rank-dense-and-affiliated-cohomology).
Finite presentation implies countability, and right multiplication by the group von Neumann algebra commutes with the left action.
Theorem 2.2 suffices for \(G\) itself.
The source unit also accounts for finite groups by averaging.
I did not re-audit the underlying dimension theory.

I verified [Fox, pp. 549–551](../../literature/pdf/Fox53--journal.pdf#page=4), (1.2)′, (1.5)–(1.6) and (2.1)–(2.2), with scalar extension and evaluation of the coefficients in the quotient group.
[Bergman and Dicks, p. 296](../../literature/pdf/BD78--journal.pdf#page=5) gives the differentiated presentation, and [p. 300, (11)](../../literature/pdf/BD78--journal.pdf#page=9) gives the quotient relations before the idempotence simplification in that example.
Their [pp. 298–299, (4), (8)–(9)](../../literature/pdf/BD78--journal.pdf#page=7) agree with the localization and inverse formulas.
I checked the comparison with [KV12, arXiv v2, p. 22](../../literature/pdf/KV12--arxiv-v2.pdf#page=22) at tensor length one in (4.6)–(4.7).
[CS05, arXiv v1, (1.1)–(1.2)](../../literature/pdf/CS05--arxiv-v1.pdf#page=3) and [(2.18), p. 18](../../literature/pdf/CS05--arxiv-v1.pdf#page=18) give the Hilbert–Schmidt realization and right multiplication.
The bilinear trace pairing there agrees with the [source unit's warning](../literature/CS05/Yin_U001.md#general-tuple-applicability-and-pairing-correction) about conversion to Hilbert space orthogonality.
These attributions match the direct calculations.
I found no unresolved source use at this scope and made no whole-paper review.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0841_v1.md#statement) | All four parts, including finite lists, the common free letter, exact ideal identities, the Hilbert space closure and both group dimensions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0841_v1.md#argument) | Whole proof of (1)–(3), both realizations, cycle tests, right multiplication, Fox specialization and simultaneous transfer of the inner column. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Marked tracial law from affine data and the scaled normal Hessian (2). |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Trace-preserving inclusions on spectral and affiliated operations. |
| [Finding](#finding) | [C838](../../claims/Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) | Formula (4) at trivial holonomy for simultaneous variations with inverse letters. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced product over the scalars and determination of the mixed law. |
| [Finding](#finding) | [PT11](../literature/PT11/Yin_U001.md#rank-dense-and-affiliated-cohomology) | Theorem 2.2 and Remark 2.3 for degree one, including the finite-group qualification. |
| [Finding](#finding) | [BD78](../literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | Section 2.1 for the universal localization and two-sided inverse rule. |
| [Finding](#finding) | [BD78 presentation](../../literature/pdf/BD78--journal.pdf#page=5) | Section 1 on p. 296 and the quotient relations in (11) on p. 300. |
| [Finding](#finding) | [Fox53](../../literature/pdf/Fox53--journal.pdf#page=4) | Product, inverse and generator formulas on pp. 549–551. |
| [Finding](#finding) | [KV12](../literature/KV12/Yin_U001.md#kv12-rational-difference-differential) | Opposite second factor in the free-field product and inverse rules. |
| [Finding](#finding) | [CS05](../literature/CS05/Yin_U001.md#general-tuple-applicability-and-pairing-correction) | Bilinear pairing versus Hermitian orthogonality. |
| [Finding](#finding) | [CS05, arXiv v1](../../literature/pdf/CS05--arxiv-v1.pdf#page=3) | Hilbert–Schmidt identification and tensor actions on pp. 3 and 18. |
