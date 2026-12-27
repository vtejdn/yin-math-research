---
author: Yin
---

# Descent along intersecting cyclic directions and the obstruction to ordinary truncations

## Finding

At 2026-12-27T11:54 UTC I independently reviewed for Yin the full statement and argument of [C2077 v1](../../claims/Yin_C_A2077_v1.md#decision-initial), fixed at 2026-12-27T11:50 UTC.
I worked in a separate context and took no part in developing the proof.
I read the fixed mathematics, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary inputs without development discussions, drafts, defenses or prior findings on this claim.
I formed my mathematical conclusions before consulting the selected decisions and review findings for the inputs.

I find the argument correct for (1) and (2) under conditions 1–3 and either condition 4 or the stated regular coherence hypothesis at every successor step of the chosen order.
Both examples work, including failure of closure under ordinary truncations for each nonzero \(\lambda\) in the second one.
That failure leaves projective surjectivity under conditions 1–3 alone undecided.
The trace conclusion requires the stated row hypothesis or its specified approximation and leaves the unrestricted contract open.

### The two layers of the construction

An element of \(J_b\) permutes the directions in \(b\) within each conjugacy class, so it fixes them individually.
For \(s\notin b\), applying condition 2 to a group containing \(s\) gives \(E_s\cap J_b=\{e\}\) since a possible common direction differs from \(s\).
Condition 3 gives the corresponding test against a cyclic stabilizer when the two directions do not lie in a common group.
In a restricted test the rational span of the retained lines meets an omitted line only at zero, even when their integral lattice is unsaturated.
The stabilizer calculations use the original labels throughout, including trivial or coincident restricted groups.
Under condition 4 the image of \(H_b\) modulo a member \(E_v\) has an abelian subgroup of finite index in a free group, hence rank at most one.

For a fixed \(T\), exact commutative localization acts identically on \(D_T\) and embeds the flat quotient in its localization.
This proves injectivity for \(M\), and also identifies the quotient by \(M\) after localization with the corresponding quotient for \(M/D_T\).
In a lattice ring, a polynomial on a nonprimitive line still factors, up to units, into linear factors in the primitive generator.
No prime factor belongs to two distinct lines, as the exponent differences of associated binomials determine the same rational line.
Thus in a relation \(\sum_v a_v/p_v\in R_b\) each \(p_v\) divides \(a_v\), by clearing the product and using unique factorization.
Tensoring the resulting injection of the direct sum of single localization quotients with \(M/D_b\) preserves it by flatness.
This proves the asserted independence modulo \(M\) without requiring the denominator ideals to be comaximal.

Choosing the cyclic complements once and then a complement for each \(b\) gives the vector space decomposition asserted in (4).
The maps of its two layers are equivariant independently of the choices.
For \(h\in L_T\), translation fixes the label \(T\) and acts on \(V_T(M)\) by its module action since it centralizes the denominators.
Thus removing \(V_T(M)\) removes exactly the internal terms specified in the proof.
For every remaining \(c\) with nontrivial stabilizer \(E_s\) in \(L_T\), its intersection with the removed space is \(V_s(M)\), equal to \(M\) when \(s\) is inactive.
Two such images cannot share an external cyclic complement indexed by \(q\).
For a group test condition 3 first forces the same \(s\), and for a cyclic test \(s\) is fixed from the start.
Condition 2 then forces the same \(c\) since it contains both \(s\) and \(q\).
Conversely an external active \(q\) with nontrivial stabilizer has such a neighbor \(s\) and occurs in the corresponding image.

The spaces (5) consequently form an invariant direct sum modulo \(V_T(M)\).
For active \(s\), both numerator and denominator in (5) are modules over its fraction field with compatible actions.
For inactive \(s\), multiplication by any nonzero polynomial on \(s\) is injective on the localization quotient of \(R_c\) by the same prime factor argument.
Tensoring with the flat \(M/D_c\) gives this injection on (5).
Torsion-free modules over the one-variable Laurent principal ideal domain are flat by the directed union of finitely generated free submodules.
Each orbit sum is therefore induced from a flat module.
After removing those sums, the first layer consists of the unused cyclic terms and the second of the unused group terms, all with trivial index stabilizers.
Transporting bases gives free orbit sums in each layer.
Extensions with \(V_T(M)/D_T\) now prove preservation of (3).
This reasoning uses no simultaneous equivariant splitting and no compatibility between different \(D_T\).

Every active divisor is injective at each stage and gets preimages at the next.
The unique extensions by division agree on all incidences and commute with translation because conjugation transports the divisor.
This proves the scalar extension description by adjunction and (6) by filtered colimits.
For a short exact sequence satisfying (3) termwise, first take cokernels of the injective maps to the single localizations.
Then take cokernels of the injections of the cyclic quotient sums into the joint localization quotients.
The two resulting exact sequences and (4) yield exactness of the next stage, hence of the union on these inputs.

### Induction and the two localizations

In the cyclic case a test contains at most one point of \(Gw\), and the corresponding fiber admits division on every active member of the test.
For any other fiber a nontrivial stabilizer must be an \(E_s\) in the retained set neighboring its label.
It cannot belong to \(Gw\) since neighbors are nonconjugate.
It is therefore active, so the orbit is induced from a module over its field.
In the group case every cyclic stabilizer of a remaining fiber already acts through the corresponding field because all directions are active.
This verifies (3) in both cases, with free orbits when stabilizers are trivial.

Both sides of (7) represent maps from \(N\) that are linear over \(\mathbb CJ_z\), as inverse actions are forced.
Exact induction from \(\mathbb CJ_z\) followed by the preceding exactness gives right flatness over \(B_z\).
The original fiber embeds, with the same inverse actions, and \(N=B_z\) gives the ring injection.
Flatness of the quotient over the tested domain implies that all its polynomial torsion vanishes.
Thus for the torsion modules in the proof the original fiber is precisely the torsion submodule, and a different group orbit has none.
Adjunction gives exactly the claimed maps, since on the fiber at \(\mu\ne\lambda\) the operator \(t-\lambda\) acts by \(\mu-\lambda\).
This also checks kernels and cokernels after induction, including arbitrary finite sums.

For \(M=R\), (6) gives injectivity of \(t-\lambda\) on \(S_I\) by left multiplication.
Its centrality in \(B_w\) gives two-sided regularity there.
Before localizing at earlier neighbors, the quotient by \(t-\lambda\) has a unit basis over the quotient group because the central Laurent generator is set to a nonzero scalar.
Lifts of a free basis split the group extension over the finite-index free subgroup.
The tree resolution with diagonal action gives projective dimension at most one over its group algebra, also for an infinite basis.
A change of coset representative in the average multiplies the lifted unit by a scalar and a lifted subgroup element.
The scalar cancels and the subgroup element passes across the tensor sign.
This gives a linear splitting without assuming normality of that free subgroup.
The quotient after the earlier inversions is the universal localization of the quotient before them by the two universal properties.
For a universal localization \(P\to L\), the multiplication isomorphism and first Tor vanishing used in C424 give \(\operatorname{Tor}_1^P(L,X)=0\) for any left \(L\)-module \(X\) by a free \(L\)-presentation.
Extending a length-one projective resolution therefore preserves heredity.
Images between finite projectives are then finite projective, and the difference map on presentations computes the kernel modulo the source relations as claimed.
These checks establish the required regular coherence under condition 4.

A finite projective resolution over \(D_\lambda\) puts each cyclic module in the thick closure of \(D_\lambda\), represented over \(B_w\) by the regular element cone.
Exact induction carries that cone to the prescribed cone on \(S_I\).
For the remaining inversions, the cyclic localization is central inside \(\mathbb CJ_b\), so the coset bases persist over \(A_b\).
The Laurent ring is Noetherian of finite global dimension and exact localization of resolutions preserves the bound.
The finite quotient average splits multiplication over \(A_b\), including the inverses of the central cyclic denominators.
This bounds projective dimension over \(B_b\), and finite generation over the Noetherian subring gives left Noetherianity.
Each orbit product is central in \(B_b\), regular by the coset basis, and inverting it inverts each commuting factor.
Products of annihilators work for finite sums.
Taking the cone of multiplication by such a product \(p\) on perfect \(B_b\)-complexes is tensoring with the two-term bimodule cone, hence respects triangles and retracts.
On \(N\) killed by \(p\) this gives \(N\oplus N[1]\).
The converse generators are induced from \(B_b/(p)\).
Centrality is needed here in \(B_b\) before induction.

At either step the finite filtrations by the indicated additive category are extension closed.
For a source of length one, project to the last target quotient and restrict the kernel of that composite to the preceding target term.
The new map has the original kernel and its cokernel is the kernel of the map from the original cokernel onto the composite cokernel.
For a longer source, first restrict to its penultimate term, then map its last quotient into the resulting cokernel.
The latter map has the original cokernel and kernel equal to the original kernel modulo the restriction kernel.
These inductions give the two length bounds in C665 and closure under summands.
Cone cohomology and the truncation triangles now identify the generated thick category with the bounded objects having this filtered cohomology.
Its bounded ordinary \(t\)-structure therefore meets the hypotheses of Burklund and Levy for the identity functor.
The image generates and the restriction to the heart is fully faithful.

C424 gives the required cokernel injection because the projective classes over the localized ring split back from the idempotent-completed quotient via the endomorphisms of its free generator.
The resulting map agrees on old projective classes with the quotient functor, so vanishing of the first negative group suffices.
This uses no stable flatness of the ambient localization.
Linear factors and conjugation invert the whole next orbit.
At a limit every finite idempotent matrix and its finitely many equations descend together after enlarging the stage, even for noninjective transition maps.
Transfinite induction followed by the simultaneous group inversions proves (1), including empty families.

### Evaluation and examples

C2067 (1) applies with \(L=AA^*\), \(B=A^*\) and dimensions \((a,c,d)=(m,m,n)\), using its support count, coset count and strict rank threshold.
The exact fractions on that list belong to the indicated parent fields.
For (2), after taking adjoints the linear relation has left coset terms.
Each C2041 transfer uses a subgroup of both listed groups, so the two inverse images agree in \(S\) by uniqueness.
The denominator families are adjoint stable and their evaluations are invertible by the Haar-null zero sets of nonzero Laurent polynomials on the tori and the right coset decomposition.
Thus \(PA^*=0\) and \(PP^*=P\) hold already in \(S\).
Taking adjoints gives selfadjointness and then idempotence.
For the evaluated orthogonal kernel projection \(e\), \(Ae=0\) gives \(Pe=e\) in \(U\), while \(AP=0\) gives \(eP=P\).
This identifies the projections without applying an unbounded coefficient to an arbitrary Hilbert space vector.

The dimension homomorphism on \(K_0(U)\) uses adjoints to turn left row images into right column images.
For a group-ring idempotent the image of its adjoint has dimension equal to the summed trace of that adjoint, by multiplying in both orders with its range projection.
Only the identity conjugacy class survives the support theorem for torsion-free \(G\).
The finite coefficient sum is then exactly the trace of the augmented idempotent and hence an integer.
Taking differences and using (1) proves (2) with the unnormalized matrix trace.

In the crossing example reduced words separate the conjugates of the free factors.
Inside a product the stabilizer of an axis contains precisely that axis and the other factor, giving a free quotient.
Each listed product is its own normalizer.
An outside axis in the same product of free groups has exactly the opposite coordinate as neighbor in the tested lattice.
The three displayed lattices have two distinct infinite-index intersections with trivial common intersection and together contain generators of a nonabelian free group.
For the first two, the saturation of the common axis is that axis itself, and evaluation at \(a=2\) kills both generators in the ideal test of C2041 (3).

In the last example distinct conjugates of \(J\) have trivial intersection and in \(Q\) distinct conjugates of the two indicated cyclic free factors also intersect trivially and are self-normalizing.
This gives conditions 1–3, a single cyclic orbit with no neighbors and \(D_\lambda=\mathbb CQ\).
Conjugation by powers of \(xu^{-1}\) gives all required \(x\)-conjugates of \(y\) and \(u\)-conjugates of \(v\).
The remaining powers in a kernel element cancel in total exponent, proving the three-generator assertion.
The three differences identify exactly the coset labels in the left module presentation.
The \(y,v\) square in the product resolution has both boundary components zero after tensoring with \(N\), so its entire infinite-dimensional copy of \(N\) survives in degree two.
Induction to \(Q\) preserves that Tor calculation.
Over \(J\), the two-term resolution for the right character contributes zero differential after tensoring because \(t\) acts by the same \(\lambda\).
Consequently degree two contains the same infinite-dimensional summand after induction to \(G\).
A perfect complex evaluated at that one-dimensional character has finite-dimensional homology.
The cokernel of the finite presentation map between sums of the cyclic cone is therefore outside the perfect category.
Its occurrence as ordinary degree-zero cohomology obstructs truncation closure in every thick enlargement inside that category, for every \(\lambda\ne0\).
The final lattice observation also holds since \(x,y\) generate \(xy\) even if that line is omitted from the labels.

### Source coverage

I checked the six selected Claim decisions and their applicable findings [R2034](Yin_R_A2034_v1.md#finding), [R2008](Yin_R_A2008_v1.md#finding), [R2014](Yin_R_A2014_v1.md#finding), [R2016](Yin_R_A2016_v1.md#finding), [R366](Yin_R_A0366_v1.md#formal-vertex-localization) and [R616](Yin_R_A0616_v1.md#finding) at the interfaces below.
I found no unresolved mathematical or source dependency there.
I checked [Burklund and Levy, Theorem 1.3](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) in arXiv v1 and accept its stated vanishing without a fresh proof audit.
I checked [Ope26g, p. 3](../../literature/pdf/Ope26g.pdf#page=3) and [equation (10.1)](../../literature/pdf/Ope26g.pdf#page=30) against U001.
I rely on R308 for its independent support-theorem inspection in the 24 September 2026 edition and checked the torsion-free deduction directly.
The separate Section 10 finding of R308 is a self-review.
The pushout in C2048 and twisted average in C2050 supply comparisons only.

For background on the last example, [Bridson, Howie, Miller and Short, Theorem D](../../literature/pdf/BHMS13--arxiv-v1.pdf#page=5) relates rational finiteness properties to projections of subdirect products.
The kernel here projects onto each free factor, meets each nontrivially and has infinite index in the pair, so the displayed embedding with trivial abelian factor fails their finite-index condition.
Their homology criterion allows passage to a finite-index subgroup.
The explicit complex computation (9) for the stated module is supplied locally and uses no such passage.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2077 v1](../../claims/Yin_C_A2077_v1.md#decision-initial) | Fixed proposal of 2026-12-27T11:50 UTC and the inputs it selects. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2077_v1.md#statement) | All incidence assumptions, both alternatives for cyclic fibers, (1), (2), the approximation and the limitation under conditions 1–3. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2077_v1.md#argument) | Whole proof including (3)–(8), both examples, (9) and the limits of the method. |
| [Finding](#finding) | [C2067 v1](../../claims/Yin_C_A2067_v1.md#decision-reviewed-uniform-row-gap) | Exact row on the same finite list from the strict rank gap in (1). |
| [Finding](#finding) | [C2041 v1](../../claims/Yin_C_A2041_v1.md#decision-reviewed-abelian-denominators) | Actual intersection transfers, the formal projection, left-module dimension and the test in (3). |
| [Finding](#finding) | [C2047 v1](../../claims/Yin_C_A2047_v1.md#decision-reviewed-central-field) | Laurent localization, descent of idempotents at a filtered limit and the row lift in the specified fields. |
| [Finding](#finding) | [C2049 v1](../../claims/Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Finite quotient averaging and projective dimension after central localization. |
| [Finding](#finding) | [C424 v1](../../claims/Yin_C_A0424_v1.md#decision-reviewed-formal-vertex-localization) | First Tor and heredity, and the general cokernel injection (2) for square matrices. |
| [Finding](#finding) | [C665 v1](../../claims/Yin_C_A0665_v1.md#decision-reviewed-commensurator-heart) | Both filtration inductions, thick closure by ordinary truncations and the product cellular resolution method. |
| [Finding](#finding) | [BL23 v1](../../literature/pdf/BL23--arxiv-v1.pdf#page=2) | Theorem 1.3 applied to the identity of each small idempotent complete stable category with its bounded ordinary t-structure. |
| [Finding](#finding) | [Ope26g U001](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Corollary 1.2(i), summed trace and augmentation rank of algebraic matrix idempotents. |
| [Finding](#finding) | [R308 v1](Yin_R_A0308_v1.md#support-theorem) | Independent inspection of the proof of Theorem 1.1 at the fixed source edition. |
| [Finding](#finding) | [C2048 v1](../../claims/Yin_C_A2048_v1.md#absence-of-central-torsion-in-the-formal-ring) | Comparison with the earlier module pushout only. |
| [Finding](#finding) | [C2050 v1](../../claims/Yin_C_A2050_v1.md#projective-classes-on-the-twisted-fibers) | Comparison with cancellation of scalars in the earlier finite-index average only. |
