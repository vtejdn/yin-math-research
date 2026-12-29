---
author: Yin
---

# Independent review of sharp probe sizes and the two square-zero constructions

## Finding

At 2026-12-29T15:55 UTC I independently reviewed the entire [statement](../../claims/Yin_C_A2370_v1.md#statement) and [argument](../../claims/Yin_C_A2370_v1.md#argument) of C2370 v1 for Yin.
The working file had Git blob identifier `68291dd9adbf46b1624f61faeccb7f07abb7de27` at the start of review with checkout HEAD `d8a5f7b74718c9871cd1881c78890a4aab8c2746`.
I worked in isolation outside proof development with this fixed Claim, the contract and the necessary mathematical inputs.
I received no earlier verdict on C2370, development discussion or author defense.
After forming my findings I consulted R2314, R2318, R2321, R2326 and R1219 on the earlier Claims at the interfaces below.

**The argument proves both sharp bounds and both categorical correspondences.**
For \(p,n>0\) the least sufficient level is \(\max(p,n)\) for unital linear probes with the product retained, and \(p+n\) for multiplicative probes on the stated square-zero extensions.
The review covers the Banach and operator space applications of the [analytic module](../../tasks/Yin_T_A0009_v6.md#contract) only.
It makes no Task completion judgment.

### Recovering a norm at the same level

In C2346 the graph of left translation forces the admissible right translations to have the original multiplication order.
The pair inclusion on \(x,L_{h(u)}x\) tests \(x(h(ua))=x(h(u)h(a))\) for every additive character, which detects multiplicativity even for nonsurjective maps.
The central action gives scalar multiplication on sections.
For \(x\in F_k\) the values on all real multiples of a matrix determine the real slope uniquely.
Multiplication by \(\mathrm i\) also reads the imaginary part, so C2353 (4) recovers the linear map without a prior norm measurement.
The trace restriction gives the identity matrix at the unit.

The extension step of C2357 applies to the unital linear subspace in its generated cover.
Indeed the functional from C2353 (7) extends with norm and unit value one, hence positively, and still restricts to the normalized trace on scalar matrices.
Testing against \((S\otimes I_k)k^{-1/2}\sum_i e_i\otimes e_i\) for arbitrary \(S\) gives positivity of the extended amplification on every positive \(k\)-block.
Compression of first-factor supports gives complete positivity.
This proves the forward implication of (4), since the extension preserves adjoints.
Conversely a vector in \(H^k\) has at most \(k\) components, and their span suffices to retain its entire quadratic form.
Direct sums with vector states pad the map to size \(k\) because the norm-one unit condition excludes the zero algebra.

In (5) the congruence by \(I+Z\) gives \(I-Z^*Z\).
For \(s>\|X\|\) completeness ensures inversion inside the matrix algebra.
Every successful \(s\) is at least \(\|X\|\), so the infimum works also at zero or when the endpoint fails invertibility.
A unital homomorphism carries the inverse and the rational expression to the corresponding ones before any probe is applied.
Precomposition therefore transfers the tests, proving the bound in (1).
In the other direction the composite is unital and contractive at size \(k\), sufficient by the matrix-target test of C2353.

Padding and compression preserve the rectangular norm.
For \(k=\max(p,n)>1\), the example in C2353 norms each transformed column at size \(m<k\) using a contraction isometric on the span of at most \(m\) output components.
At size \(k\times1\) the column of basis vectors has squared norms \(k\) and \(k-1\), by the trace bound on a contraction into \(\mathbb C^{k-1}\).
This persists for every orthonormal basis, excluding a completely isometric algebra isomorphism since an algebra isometry acts unitarily on the ideal.
When \(n=k>p\), the map \(a^*\mapsto\Phi(a)^*\) on the conjugate opposite algebra is complex-linear and intertwines full block adjoints at every size.
Thus the equal lower levels and the isomorphism obstruction persist, with the distinguishing column now a row.
At \(k=1\) the primitive idempotent norms \(1,1\) and \(\sqrt2,\sqrt2\) cannot be matched by permutation.
On \(\mathcal B(\ell^2)\) the two coordinate inclusions \(S_i\) satisfy \(S_i^*S_j=\delta_{ij}I\).
A unital multiplicative probe would give a left inverse for a \(k\times2k\) matrix, without needing to preserve adjoints.

### The two categories

The scalar coordinate of a square forces every square-zero element into the ideal.
The ideal is closed by continuity of squaring and the unital linear homomorphisms are precisely the scalar extensions of linear maps on it.
For the sum norm the product estimate follows by dropping the nonnegative term \(\|x\|\|y\|\) from the product of the two norms and applying the triangle inequality.
Completeness and contractivity reduce to the two summands over either field.
In the complex case restriction to the ideal identifies the unital norm-one functionals with its dual ball by the triangle inequality.
Commutativity gives traciality.
For C1268 item 4 the single-column test persists under stabilization, and transposition gives exponent \(p'\) on rows, including \(1,\infty\).
At scale one the bilateral condition requires equal finite exponents and the tracial one requires both equal to two, so each fails for \(p\ne2\).

In (6) the finite family of state bounds has compact convex image.
A strict separator from the required upper orthant must have nonnegative coefficients because every positive coordinate ray stays in the orthant.
Absorbing their square roots on both sides and adjusting phases turns the weighted sum into one functional evaluation on a block product.
The middle direct sum has norm at most one, and independent norming states for the two positive scalar sums attain the arithmetic mean bound, contradicting separation.
Compactness gives one pair for all sizes.
The infimum over reciprocal scalings gives the geometric mean even if a factor vanishes.

The pairing \(f(u^*zv)\) is conjugate-linear in \(u\) and separately linear in \(v\) and \(z\).
The estimate kills both null spaces and gives a linear operator on the row quotients.
For any amplification the two squared row lengths sum separately to \(\alpha(AA^*)\) and \(\beta(B^*B)\), so (6) bounds every coefficient.
With the two identity matrices the coordinate row tuples both have norm one and attain \(f(X)=\|X\|\).
Padding therefore gives norming complete contractions into \(M_{p,n}\).
Their direct sum is uniformly bounded at every size and has closed image by completeness.
The concrete axioms follow by taking direct sums and multiplying by scalar operators.

Every represented ideal annihilates the closed span of its ranges, yielding the upper corner even for a nonfaithful representation.
For \(s>\|Z\|\), elimination in \(I-W^*W/s^2\) leaves
\[
 I-Z^*Z/s^2-(X/s)^*(I-ZZ^*/s^2)^{-1}(X/s)
\]
with the scalar operators amplified on the appropriate Hilbert spaces.
Conjugating by the inverse square root of the first defect gives precisely the factor \(s\) in (7).
The diagonal already gives the lower bound \(\|Z\|\), so these strict thresholds determine the norm including the zero ideal case.
Entrywise maps commute with both scalar factors, proving contractivity of the extension at every size where the ideal map is contractive.
Restriction proves necessity.
The largest root in (3) gives the infimum, including \(x=0\) or \(\lambda=0\).
At \(|\lambda|=\|x\|=1\) it is strictly below two, excluding the sum norm on every nonzero complex ideal.
C2353 identifies ball preservation with contractivity in the opposite direction by double polarity.
Restricting to the two classes above gives the stated presentations without an involution.

### Multiplicative probes and sharpness

Every complete contraction \(E\to M_{p,n}\) yields a triangular probe of size \(p+n\) by (7).
For any \(s\) above the supremum of their norms on \(W\), (7) bounds by one the norms of the transformed ideal array after applying these contractions entrywise.
These maps norm that size by (6), so (7) applies back in the original algebra.
This proves (2) since complete contractivity gives the other inequality.

For a map into \(M_{r,s}\), the two testing vectors use at most \(r,s\) dimensions of their respective first factors.
Partial isometries onto those supports preserve the coefficient and reduce the input to \(U^*XV\) without increasing its norm, even when a support is smaller than the available dimension.
Thus contractivity at that one rectangular size suffices.
For \(d=p+n>2\) the compression model includes scalar corners and preserves the original norm at every size \(r+s<d\) by using the component spans of a norming pair.
It follows that the two structures give the same complete contractions into each such corner.
The range decomposition of every multiplicative probe of size \(j<d\) gives such a corner with \(r+s=j\) or the repeated scalar quotient, proving equality of all smaller probe families.

The array of matrix units has rank one with squared norm \(pn\).
After compression its squared norm is \(\operatorname{Tr}(U^*U)\operatorname{Tr}(V^*V)\).
The maxima \(\min(r,p)\) and \(\min(s,n)\) are simultaneously attainable, but at least one falls short of its respective target for every allowed pair.
There are finitely many dimension pairs, so the gap is strict also if \(p=1\) or \(n=1\).
The defining direct sum of the compressed algebra shows that the smaller probes norm it at all sizes.
This property passes through any completely isometric algebra isomorphism by composition and fails for the original algebra on the displayed array.
Both algebras have finite dimension \(1+pn\).
For \(d=2\) use the \(2\times1\) example, whose two structures have the same unique scalar character and admit no completely isometric algebra isomorphism between them.
Doubling the second ideal norms changes the scalar norm of a nonzero ideal element and preserves that structure up to complete isometry by \(x\mapsto2x\) from the rescaled ideal to the old one.

### Source scope

I checked the cited editions and found no unresolved source issue for these uses.
I accept Conway's norming functional, strict separation and Hilbert space results, with the inner product written linear in the second variable here.
Paulsen's Theorem 13.4 gives Ruan's realization under the rectangular scalar bounds and direct sum rule.
The sizes of the norming corners follow from the local proof.
Meyer's Section 2 gives the open-ball comparison and trivial unitization, with the codomain of Theorem 2.7 read as the second unitization as explained in the source note.
The fixed square levels of JKPP11 provide a comparison only.
I checked the project arguments independently and did not audit the original external proofs in full.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2370 statement](../../claims/Yin_C_A2370_v1.md#statement) | All hypotheses and conclusions, both sharp sizes, the failure in general and both categories. |
| [Finding](#finding) | [C2370 argument](../../claims/Yin_C_A2370_v1.md#argument) | Whole argument including (1)–(7), rectangular realization, extension, all examples and endpoints. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Analytic calibration for Banach spaces and complex operator spaces with product and scalar action retained. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Order of multiplication, character separation and pair inclusion for arrows. |
| [Finding](#finding) | [C2351](../../claims/Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central action and slopes in the polar construction. |
| [Finding](#finding) | [C2353](../../claims/Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Polar recognition, concrete representation, normalized maps, compression, Schur test and finite-level examples. |
| [Finding](#finding) | [C2357](../../claims/Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Completely positive extension on the generated cover for finite matrix targets. |
| [Finding](#finding) | [C1268](../../claims/Yin_C_A1268_v1.md#decision-reviewed-gauge-rigidity) | Item 4 and its exponent criteria for both spectra. |
| [Finding](#finding) | [C1258 v2](../../claims/Yin_C_A1258_v2.md#decision-reviewed-compatible-spaces-and-minimal-valuations) | Stabilized multiplier preorders and normalized valuations at scale one. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Second edition, I.3.4, I §6, III.6.5–6.7 and IV.3.9 for Hilbert duality, direct sums, norm attainment and strict separation. |
| [Finding](#finding) | [Pau02](../../literature/pdf/Pau02.pdf#page=195) | Theorem 13.4 and the rectangular definitions on printed pp. 180–181. |
| [Finding](#finding) | [Pau02 on maps](../literature/Pau02/readme.md#yin) | Printed pp. 73–75, 87 and 113 for normalized functionals, positive extension and the square matrix-target test. |
| [Finding](#finding) | [Mey97](../literature/Mey97/readme.md) | Preprint v1, pp. 9–12, Lemma 2.2 and Theorems 2.3, 2.5 and 2.7, for attribution of the transform and unitization. |
| [Finding](#finding) | [JKPP11](../literature/JKPP11/readme.md) | Preprint v1, Section 3, p. 4, fixed-level norms and Theorem 1 for comparison. |
