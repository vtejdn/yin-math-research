---
author: Yin
---

# Independent review of the finite orbit obstruction for graded unitaries

## Finding

At 2026-12-14T01:19 UTC I independently reviewed for Yin the entire [C533 candidate](../../claims/Yin_C_A0533_v1.md#decision-initial) of 2026-12-14T01:15 UTC.
Its unfiltered Git blob was `545863066360603886ba0776081f73f1dbc5ffb4`.
I worked in a separate agent context and took no part in proof development.
I received the fixed locator, hash and review scope without development dialogue, defenses or prior findings on the proof.
I formed my findings from the candidate, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the cited original passages before consulting the supporting reviews.

**Verdict.** I found no mathematical gap in the finite orbit implication or any of the three consequences.
The obstruction applies to every nonzero corner under (1), (2) and the site orbit hypothesis, including infinite-dimensional site images.
The augmentation and semidirect product applications use finite-dimensional images to establish the orbit hypothesis.
The determinant and coefficient implications retain the rationality and failure hypotheses in part 2.
The proof leaves other covers and the unrestricted determinant questions open.

### The deformation and the fixed section

Taking separate copies of the site images is equivariant because \(f\) intertwines the action on each summand with the action on its image.
Discarding zero copies preserves \(f\theta\).
If no site remains then \(c=0\) by surjectivity and zero is a fixed point.
This also covers finite \(H\).
For countably infinite-dimensional images, the uniform laws on finite-dimensional restrictions determine the stated character law and are preserved by every site isomorphism.

For \(j\) over \(g\), right multiplication by \(\lambda_j^{-1}\) takes the homogeneous component onto \(N\) by replication on right cosets.
On the kernel the phase is a character, and the extra phase in a product at \(jk\) is \(x(g\theta(k))=(g^{-1}x)(\theta(k))\).
The inverse phase at \(j^{-1}\) gives \(\Psi_x(T)^*=\Psi_{g^{-1}x}(T^*)\).
The component maps are isometries for both norms, and (4) extends to a single \(L^2\) factor by density when the other factors are bounded.
The Fourier formula also gives joint measurability on \(L^2\) by finite truncation.

In (6) the left multiplier has initial projection \(E(g^{-1}x)\), and multiplication on the right preserves the norm on the right support \(e\).
The invariant measure and (5) give a unitary action, with the two exterior multipliers of the composition combining in the prescribed order.
For a homogeneous \(T\) the integrated squared errors tend to zero coefficientwise and are dominated by the summable family \(4|\widehat T(j)|^2\).
In the ambient space this puts both \(E(x)e\) and \(V_g(x)U_g^*\) within \(o(1)\) of \(e\), whose norm is \(\sqrt{\tau(e)}>0\).
One \(n\) thus suffices for the entire finite test set.
No normality of \(H\) or estimate on the distance to its fixed vectors is needed.

The adjoint in \(R\) reverses the supports, and \(\Psi_x(E(x^{-1}))=e\).
The involution law follows from \(\Psi_x\Psi_{x^{-1}}=\mathrm{id}\) on \(N\).
In \(RS_g\) the last factor becomes
\[
 \Psi_{g^{-1}x}\big(V_g(x^{-1})^*\big)
 =\Psi_{g^{-1}x}\Psi_{g^{-1}(x^{-1})}(U_g^*)=U_g^*.
\]
The middle factor is \(R\xi\) at \(g^{-1}x\), proving commutation.
At least one of the two real components of a nonzero fixed vector is nonzero.
An \(R\)-fixed bounded approximant sufficiently close to this component has nonzero invariant projection.
The unique least norm element in the closed convex hull of its \(H\)-orbit is invariant and thus equals that projection since all vectors in the hull have the same invariant projection.
The convex hull has a common operator norm bound, which passes to its \(L^2\)-closure since a weak operator limit in the ball agrees on the trace vector with the \(L^2\)-limit.

For the polar part the transported modulus is conjugated by \(U_h\), and the transported partial isometry has exactly the corresponding initial support by (5).
Uniqueness therefore preserves (6) and also \(R\), which takes the adjoint followed by an automorphism on \(N\).
Conjugation by \(U_h\) preserves \(eNe\) in both directions by the grading.
In the diagonal action on the right support, every nonconstant component indexed by a finite set of sites has infinitely many translates of equal norm.
Their orthogonality forces all these components to vanish even after taking the Hilbert space tensor product with \(L^2(eNe)\).
The constant right support \(a\) is nonzero, and \(Rv=v\) gives the left support \(\Psi_x(a)\).

### Passing to Haar measure

The color classes give the required marginal laws even though the extracted characters are dependent.
The support and intertwining identities hold simultaneously outside one null set by finiteness of the list and countability of \(H\).
For \(y_j:=x_1\cdots x_j\) with \(y_0=1\), the \(j\)-th factor carries \(\Psi_{y_{j-1}}(a)\) onto \(\Psi_{y_j}(a)\).
Only \(v(x_j)\) needs a value on a set of full sparse measure.
The prefixes enter through automorphisms defined everywhere.
Transporting the \(j\)-th identity by \(\Psi_{y_{j-1}}\) moves \(V_h(y_j)\) past that factor and leaves \(V_h(y_{j-1})\).
At the last step this gives \(V_h(1)=U_h\), proving (8).

For a bounded coefficient depending on the colors and a character of label \(l\), a Fourier term at \(j\) of \(U_h\) gives the new label \(\theta(j)+hl\).
Its image is \(c(h)+hf(l)\).
Truncation of \(U_h\) has the same \(L^2\) error at every \(z\) after deformation, and the other factors here have bounded operator norms.
This proves the subspace inclusion by density.
Although \(T_h\) need only be contractive on the full space, bijectivity of the affine permutation and \(T_h w=w\) give the projected norm inequality and the reverse one using \(h^{-1}\).
Parseval gives total mass \(\|w\|_2^2=\tau(a)>0\).
Equal masses on every orbit force any orbit of positive point mass to be finite.

### Augmentation, graph and transfer

Adding \(\delta_1\) sends the affine action to translation of the coordinates of configurations of augmentation one.
Under an infinite \(H\), the support union of a finite orbit would be a nonempty finite invariant subset of \(G\).
The same test excludes finite orbits of nonzero vectors for the linear action on \(B_p\).
Since a finite-dimensional image over \(\mathbb F_p\) is finite, a finite orbit of its site forces that image to vanish.
Projection onto \(B_p\) retains this argument with the extra trivial coordinate.
The two exceptional basis positions \(1,g^{-1}\) as well as every other position give differences in the span of \(u_1,u_g\), including in characteristic two.

The free abelian group on the countable set \(B_*\) realizes the required equivariant surjection, and the cocycle identity closes the graph under products and inverses.
A prime-order element would project to one of the same order \(p\) by torsion-freeness of \(K\).
In the integral permutation module its norm equation kills every fixed coordinate and gives sum zero on every cycle of length \(p\).
Integral partial sums on the finitely many occupied cycles solve \(\eta(k)=w-gw\).
Projection to the \(p\)-component would then give an invariant configuration of augmentation one, impossible because every regular orbit of \(g\) has length \(p\).
Each individual prime component has image dimension at most one at each basis site, so even one prime suffices for the obstruction under the infinite subgroup hypothesis.

I checked the transfer argument in C529 and the corner inverse argument in C532 directly.
The [R472](Yin_R_A0472_v1.md#finding) input differs from C529 at blob `1522d921c5c6e175dc0ad936e586a0c2c6eacffb` only by the assessment.
The C532 input was the [R475](Yin_R_A0475_v1.md#finding) candidate at blob `23fe458a279a21f2571b0ec9cf876b39654914d5`.
Only the implications for given unitaries are used here.
The inverse unitary maps each compressed fiber onto the identity fiber, giving copies of the regular representation with trace factor \(t:=\tau(e)>0\).
The rational kernel condition at the identity includes \(e\), and multiplying each kernel coefficient by its lift gives a rational expression over \(J\).
Only finitely many group letters occur in the expressions for a given matrix, permitting restriction to a finitely generated torsion-free subgroup by right coset replication.
Extension by zero preserves the scaled positive singular measure, so C516 gives \(tL_-(A)\le L_-(B)\) with integral \(B\), and C461 gives the injective Gram implication.
For a scalar \(\lambda\) in the rational division closure the pencil \(\lambda e-ze\) has rank zero precisely at \(\lambda\), as needed for C529's field argument.
The further complex rank consequences retain the individual determinant hypothesis of C529.

At each inverse in the rational expression, if \(a\) is invertible in the affiliated corner with unit \(P\), then \((a+1-P)^{-1}P\) realizes its corner inverse.
Thus each actual rational output over algebraic coefficients lifts, and the kernel at an eigenvalue inside the corner still has \(t\) times its original positive trace, even for an unbounded output.
By C497 part 2 a transcendental eigenvalue would force \(F_{\rm tf}\) to contain a transcendental element.
Part 3 then gives the torsion-free determinant obstruction under failure of complex strong Atiyah, possibly on a different group.

### The two property (T) tests

Specialization of a torsion element lands in the torsion-free level-three subgroup by the binomial residues of C121, including the extra power of three when the prime is three.
The first nonzero coefficient at positive degree cannot disappear in a positive power over \(\mathbb Z\).
Reduction of \(\Gamma\) modulo two realizes every elementary parameter by a multiple of three.
Both rings used in EJZ10 are finitely generated unital associative rings, and the finite transversal argument of C121 applies to \(\Gamma\).
Over the dual numbers the kernel is additive, and conjugation by \(I+E_{ji}\) supplies \(r(E_{jj}-E_{ii})\) after subtracting the available off-diagonal terms.
These differences span the trace-zero diagonals, giving exactly the stated split extension.

The finite test on the orthogonal complement of the \(\Gamma\)-fixed space bounds the distance of almost invariant unit vectors to that space by \(o(1)\).
The kernel of the acting quotient fixes the \(B\)-translates of the projected vectors pointwise, so their closed span carries a representation of the Kazhdan quotient with almost invariant unit vectors.
This yields the required invariant vector for \(G\).
The direct sum argument supplies a finite test, and the invariant vector on its subgroup's transitive coset space forces finite index and hence finite generation.
All torsion lies in \(B\).
Equality of two elementary conjugates kills a nonzero multiple of the commutator with \(E_{ij}\), so the domain property forces commutation.
The common centralizer consists of scalars, and \(3=1\) in \(\mathbb F_2\) excludes a nonzero trace-zero scalar.
The affine action contains every translation, so the finite image argument applies to this cocycle as well.

For the lamp test, \(A_g^{-1}-P_g^{-1}=A_g^{-1}(P_g-A_g)P_g^{-1}\) has image supported on some finite set \(F_g\).
Coupling the two dual transforms of one sample bounds the total variation norm by \(2|F_g|/n\).
This is uniform on finite sets of elements without requiring the chosen permutations to form an action.
The trivial character has mass zero for each \(n\) by the infinite product, while every neighborhood of it has mass tending to one.
These are precisely the three conditions for CT11 on the countable discrete semidirect product.

### Source coverage

I checked Pop07, arXiv:math/0512646v8, pp. 21 and 32–33, including Definition 4.1 (4.1.1) and the comparison representation, convex hull and polar decomposition in Lemma 4.2.
The varying supports and the passage to Haar measure are justified in C533 itself.
I checked and accept EJZ10, arXiv:0809.4095v2, Theorem 1.1, p. 1, and CT11, arXiv:0911.3371v3, Theorem 1, pp. 1–2, at the statement and application level.
I did not re-audit those theorem proofs.
CT11, Corollary 5, p. 3, concerns relative property (T) after dividing out a trivially acting normal subgroup of the discrete actor and serves only as a comparison.
I found no missing substantive source input at these scopes and made no assessment of novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0533_v1.md#decision-initial) | Fixed proposal of 2026-12-14T01:15 UTC and all declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0533_v1.md#statement) | Finite orbit implication, augmentation, graph, conditional transfers, Kazhdan group and lamp contrast. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0533_v1.md#argument) | Whole proof including (1)–(8), both measure constructions, torsion, transfers and both property (T) arguments. |
| [Finding](#finding) | [Pop07](../../literature/pdf/Pop07--arxiv-v8.pdf#page=32) | Definition 4.1 (4.1.1) and the method of Lemma 4.2, pp. 32–33. |
| [Finding](#finding) | [Pop07 comparison](../../literature/pdf/Pop07--arxiv-v8.pdf#page=21) | Tensor product invariants under weak mixing. |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 with size three for the integral polynomial ring and the dual numbers over the polynomial ring in characteristic two. |
| [Finding](#finding) | [CT11](../../literature/pdf/CT11--arxiv-v3.pdf#page=2) | Theorem 1, (P) implying failure of relative property (T). |
| [Finding](#finding) | [CT11 comparison](../../literature/pdf/CT11--arxiv-v3.pdf#page=3) | Corollary 5 for quotienting the acting group. |
| [Finding](#finding) | [C121](../../claims/Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Level-three torsion test and finite-index induction, also checked in [R158](Yin_R_A0158_v1.md#whole-finding). |
| [Finding](#finding) | [C529](../../claims/Yin_C_A0529_v1.md#the-regular-representation-and-the-two-transfers) | Regular decomposition, trace, determinant and coefficient implications with the respective hypotheses of [its statement](../../claims/Yin_C_A0529_v1.md#statement). |
| [Finding](#finding) | [C532](../../claims/Yin_C_A0532_v1.md#transfers-and-uniformity) | Corner inverse and conditional eigenvalue implication for given rational unitaries. |
| [Finding](#finding) | [R472](Yin_R_A0472_v1.md#finding) | Independent coverage of the unchanged C529 transfer arguments. |
| [Finding](#finding) | [R475](Yin_R_A0475_v1.md#finding) | Independent coverage of the C532 eigenvalue argument. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Integral lower-tail comparison (1) with [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#statement) | Injective Gram reduction within the torsion-free class with [R403](Yin_R_A0403_v1.md#uniform-nullities). |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#statement) | Field of definition and parts 2 and 3 for the torsion-free class with [R439](Yin_R_A0439_v1.md#finding). |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Division closure by inverses of actual units. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Complex strong Atiyah hypothesis whose failure is assumed in the conditional transfers. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero logarithm, summed trace and remaining unrestricted questions. |
