---
author: Yin
---

# Independent review of integer matrix tests for a complex central obstruction

## Finding

At 2026-12-16T13:56 UTC I completed an independent mathematical inspection for Yin of the [C789 v1 proposal](../../claims/Yin_C_A0789_v1.md#decision-initial), Git blob `eca4027c574a6747e3174b431d859cf94ed11ee9`.
The [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the ten declared mathematical inputs matched commit `3d9b2de66f1fcc64e4f7a446c9d15030c9c6f55e`.
I worked as a separate reviewing agent outside proof development and repair.
I formed and reported my initial findings from the contract, fixed proposal and necessary mathematics before consulting earlier reviews.
I received no development discussion, strategy record or author defense.
I then checked the selected input decisions, the applicable earlier findings and the source evidence below.

**The argument establishes all three parts of the [statement](../../claims/Yin_C_A0789_v1.md#statement).**
I found no unresolved mathematical dependency.
The conclusion for the unrestricted finite-rank equation holds under the stated extra hypotheses.
Neither the finiteness of the scalar nilpotence index nor the required small growth follows here from torsion-freeness alone.

### From a central cut to a test on a power

With both groups in [C409](../../claims/Yin_C_A0409_v1.md#the-gap-on-a-central-cut) equal to \(G\), the expectation is onto the full center.
The orthogonal family on a common central cut gives a scalar nilpotent of the corresponding length by chaining nonzero translates, so \(b\le B\).
The support gap therefore gives \(T_G(p)\ge z(p)/B\).
In [C420 (2)](../../claims/Yin_C_A0420_v1.md#word-balls-and-central-projections) each increase of the join costs at least \(1/B\) on its central support.
A stationary step on a cut makes the join invariant there under every generator and its inverse.
This proves saturation in radius \(B-1\), also when \(B=1\).
For \(p\in R_k(G)\) the finite join is a row support over that ring.
In the absence of nontrivial central projections there, every nonzero such \(p\) thus has scalar trace at least \(1/B\).
I checked the gap and join against [R351](Yin_R_A0351_v1.md#nilpotence-index) and [R362](Yin_R_A0362_v1.md#central-rank-tests).

A proper inclusion of principal right ideals gives a nonzero difference of their generating projections.
The gap bounds the length of these chains even before a trace lattice is known.
Splitting off minimal ideals gives a finite direct sum, and commuting each central idempotent with its range projection identifies the two.
Thus there is one block \(S=M_l(V)\).
Conjugation fixes the polar data of every member of its center \(F\), making these elements central in the actual affiliated algebra.

For the determinant, take a complex basis \(u_1,\ldots,u_m\) from the finite list of elements of \(F\) in the combination.
In the [alternation argument of C96](../../claims/Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings), multiplying by the same bounded affiliated unit in each coordinate preserves independence and makes the list bounded.
The alternating tensor on the identity vector then has squared norm \(m!\) times its positive Gram determinant.
This nonvanishing step, checked with [R132](Yin_R_A0132_v1.md#whole-finding), needs no division-ring assumption on a power.
The determinant belongs to the smaller regular closure by the coordinate embeddings and is central there.
If the original combination has nonzero kernel \(p\), its coefficient column is killed on \(p^{\otimes m}\).
Multiplying by the adjugate gives \(w c p^{\otimes m}=0\), so a nonzero entry of \(c\) forces \(w\) to vanish on a cut of trace \(\tau(p)^m>0\).
Thus the determinant has a proper nonzero kernel projection in the smaller ring, even though \(p\) itself need not belong to it.
This proves the unit assertion for the actual span \(\mathbb C F\) when every power has trivial central projections.

### Recovery of the complex closure

I checked [C778 (4)–(5)](../../claims/Yin_C_A0778_v1.md#central-variables-and-common-denominators) with [R728](Yin_R_A0728_v1.md#finding).
The shortest tensor argument works before any trace discreteness assertion about \(R(G)\).
Commuting with \(V\) after normalizing one coefficient to one forces all coefficients of a shortest nonzero ideal element into \(F\).
Consequently \(S\otimes_F K\) is simple and its unital map to each nonzero central cut is injective.
The polynomial dimension comparison over \(V\) gives common left and right multiples separately, also for an empty transcendence basis.

For \(P=vI_l\) the kernel projection belongs to \(R(G)\) because the nonzero elements inverted to form the scalar field are already affiliated units there.
If the kernel were nonzero, C420 would supply a finite family of translates spanning its nonzero central support \(z_0\).
A common left denominator \(u\) for the entries of the abstract \(gP^{-1}\) gives the polynomial identities \((uI_l)g=C_gP\).
Only these identities are evaluated.
The kernel of the evaluated \(uI_l\) must contain the join \(z_0\), contrary to injectivity on that cut.
This is the replacement for the finite-denominator argument of C778.
It uses no bound on any higher power.

The diagonal denominators commute with the matrix units and become affiliated units, so fractions give the claimed embedding.
The extension \(K/F(t)\) is finite, and multiplication by an invertible common left denominator moves any nonzero ideal element of \(A_K\) into the simple unital tensor subring without killing it.
This proves finite length and simplicity, hence injectivity of evaluation.
The same fraction representation gives inclusion when \(K\) increases, since an affiliated unit in the larger simple Artinian ring cannot have a nonzero right annihilator.
This also puts inverses of adjoint denominators in the same stage for adjoint-stable \(K\).

The kernel idempotent \(b\) given by matrix reduction in such a stage still generates the affiliated kernel after extension of scalars.
For \(H=b^*b+(1-b)^*(1-b)\), positivity gives zero kernel and \(Hb=b^*b\) makes \(bH^{-1}b^*\) the orthogonal projection onto the image of \(b\).
This verifies the use of [C783](../../claims/Yin_C_A0783_v1.md#translates-on-a-central-part) and [R735](Yin_R_A0735_v1.md#finding) for relative inversion.
The directed union of the adjoint-stable stages contains \(S\) and every complex scalar, is closed under relative inversion and lies in \(R(G)\).
Hence it equals \(R(G)\).
Every central projection is central at a stage containing it, so the preceding gap and splitting argument applies again over \(\mathbb C\).

In one block the image chain of a nilpotent matrix drops strictly until it reaches zero, so its index is at most the block size.
The shift attains that size, including the zero shift at size one, giving block size \(B\).
The diagonal matrix units generate equivalent minimal right ideals of equal dimension whose direct sum is the unit module.
Ranks of their generating idempotents are measured by their range supports.
Reduction in every matrix size gives multiples of \(1/B\), with \(1/B\) attained.
By [C399 v4 (8)](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) this is the exact rank group of the original complex algebra.
The sole block belongs to the strict minimum set of [C775](../../claims/Yin_C_A0775_v1.md#statement), so the surjection in its (1) is the actual equality \(D(G)=R(G)\).
I checked this use against [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) and [R727](Yin_R_A0727_v1.md#finding).

The finite systems of C399 apply to any unital \(*\)-subring, in particular \(k[G^m]\).
On each central cut the output map has image the module of the cut projection and kernel the cut auxiliary kernel, of dimension zero for empty auxiliary coordinates.
Taking the difference of the two unnormalized nullities on every cut gives the center-valued identity.
A proper nonzero central projection cannot be the difference of two scalar values.
Clearing rational denominators preserves kernels, giving the integral test.

### Joint values and small probabilities

The finite-conjugacy subgroup is abelian by [C399 v4](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications).
For each finitely generated subgroup its center has finite index \(s\), and the coset determinant applied to the central \(s\)-th power of a commutator product \(g\) gives \(g^{s^2}=1\).
Torsion-freeness forces \(g=1\).
Square summability of central coefficients now puts every central projection on the product of these abelian subgroups.
More generally a nontrivial binary projection supported as in part 2 has a nonidentity frequency in some coordinate.
After permutation, integrating its first-coordinate Fourier coefficient against the conjugate of the remaining character gives the selected nonzero coefficient, so a positive measure of sections are nonconstant.

The embeddings use disjoint positions for distinct source coordinates and preserve trace and relative inverses by the right coset representation.
On the abelian subgroups their action on characters gives the pullbacks in (4), which preserve null sets by Haar invariance.
All the resulting projections commute in a common abelian algebra.
The products with complements therefore give orthogonal projections over the original field with the full joint probabilities as traces.
No evaluation of a regular-closure expression at a chosen section is required.

For a nonconstant section, finite Fourier support would yield a continuous idempotent on the connected torus of its finitely generated frequency group, forcing constancy.
The restriction to that torus is Haar since all nontrivial character moments vanish.
There are thus \(N=2^{j-1}\) distinct nonidentity frequencies with nonzero coefficients for every row \(j\).
Each pairwise difference has infinite order, so a single character \(v\) separates the list almost surely.
The choices \(x_i=v^{2^{i-1}}\) produce precisely the powers \(0,\ldots,N-1\).
Polynomial root counting proves nonsingularity there, also for \(j=1\).
On the finite-dimensional torus of the chosen frequencies the determinant is consequently a nonzero Laurent polynomial.
Successive one-variable root counting off the zero set of one nonzero coefficient proves almost sure nonsingularity.
The Fourier rows kill the constant and separate the translates, proving independence of all \(N+1\) functions.

There must be at least \(N+1\) atoms of positive probability for the new list since all these functions are constant on each atom.
Conditioning on any positive previous pattern preserves the full-measure assertion on past inputs.
There are only finitely many children, so integrating the conditional probabilities retains at least \(N+1\) positive children.
This proves \(a_n\), including two children at the first step.
For all \(n\) at once, Fubini discards a countable union of null sets of sections on which a globally null pattern could have positive probability.

For the mixed event on the first two inputs, the integral of \(t_y(1-t_y)\) lies in \((0,1/4]\).
On a nonconstant section, a fixed product value on \(E\times E^c\) would make almost every point of \(E^c\) a period of \(E\), or almost every point of \(E\) a period of \(E^c\), by translation invariance and equality of measures.
Both are impossible since a period lies in the Haar-null kernel of a nontrivial character with nonzero Fourier coefficient.
Thus the two product values split the event into two positive probabilities, one at most \(1/8\).
Every positive continuation of that child is supported, up to null sets, on nonconstant sections.
The same finite branching argument gives a smallest positive child of probability at most the parent probability divided by \(2^{j-1}+1\) at each \(j\ge3\).
This proves the \(1/h_n\) bound, with \(1/2\) at \(n=1\).
The trace group calculation applies to these products in \(R_k\), giving \(d_k\ge h_n\), also valid for infinite denominator.

### Growth and the two tests

I checked [C455 (5)–(8)](../../claims/Yin_C_A0455_v1.md#the-probability-that-all-nonempty-subset-sums-miss-a-set), its [section argument](../../claims/Yin_C_A0455_v1.md#using-coordinates-from-projections-on-different-powers) and [(15)–(16)](../../claims/Yin_C_A0455_v1.md#a-further-phase-estimate) with [R397](Yin_R_A0397_v1.md#diagonal-projections).
One nonconstant section surviving all the null exclusions suffices.
Its chosen nonidentity frequency has infinite order by torsion-freeness and hence generates a rank-one subgroup.
For this frequency the translation estimate gives a linear small-set bound, and (6) with \(a=2\) makes the dyadic sum in (7) \(O(2^{-(i-1)})\) for row \(i\).
Thus the entropy of that row given the exact past is at least \(i-1-O(1)\).

For \(s=\lfloor n/2\rfloor\) phase bits per input, the two shifted bin estimates in (15) cost \(O(n)\) conditional bits.
In particular conditioning on the quantization errors leaves the other Haar inputs independent, so the distinct nonempty subset sums are pairwise independent for the variance estimate.
The errors at resolutions \(4\) and \(n+4\) give bounded mean offsets at the next respective resolutions \(n+4\) and \(2^s\).
The phase bins contribute \(ns\) bits and the later rows retain at least \(\binom{n-s}{2}-O(n)\) more, giving \((5/8)n^2-O(n)\) in (16).
Constants can depend on the fixed section.
All positive values survive in the full model, where disjointness and the rank grid bound their count by the finite denominator whenever it exists.
The fixed change from \(n\) to \(m+n-1\) preserves the quadratic coefficient.

The strict lower-limit hypothesis over \(\mathbb Q\) therefore excludes the obstruction transferred to a fixed power by part 1.
For the complex rank test on a single power, subgroup inclusion first gives \(d(G)<\infty\) and hence finite \(B\).
Applying part 2 with \(m=1\) would contradict \(d(G^n)<h_n\), including the square threshold \(h_2=8\).
Neither use requires the block size to be one.

### The equation and the strict probability threshold

The [initial C131 finding](Yin_R_A0165_v1.md#group-algebra-criterion) was a self-review.
I checked the equivalence with the [independent inspection in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
Epicity of the generated regular closure and its dominion in \(U_G\) give the balanced tensor equalizer.
Generator differences telescope for words including inverse letters.
Clearing both outer legs including \(u\) and negating the finite-rank tuple gives precisely \(sP_e b-aP_e t\).
Conversely finite-rank tensors have two \(L^2\) legs, and cancelling the given outer units after balancing gives membership of the same \(u\) in \(R(G)\).

I checked [C174](../../claims/Yin_C_A0174_v1.md#statement) with [R176](Yin_R_A0176_v1.md#angular-contractivity).
The [first varying coefficient in measure](../../claims/Yin_C_A0143_v1.md#statement) of a nonconstant lift restricts limiting contractive directions to the preimage of a closed semicircle under a positive power map.
A nonzero numerical value after bounded compression gives this semicircle, and the countable exceptional set has zero angular measure at every positive radius.
Compactness bounds the upper limit by \(1/2\).
A strictly larger upper limit therefore forces a constant series, whose entries belong to \(D(G)\) by [C141](../../claims/Yin_C_A0141_v1.md#descent-of-a-constant-series).
The graph projection recovers \(u\) by its lower left entry times the inverse of its upper left entry, including for unbounded \(u\).
Conversely membership in \(D(G)\) gives the constant lift with probability one and implies membership in \(R(G)\) unconditionally.
This verifies the existential directions at the same input.

### Source coverage and limits

I found adequate source evidence at these scopes.
I reused [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [Propositions 4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) for matrix regularity, supports and the tensor equalizer.
The [trace convention of KLS17, Definition 2.1](../literature/KLS17/Yin_U001.md#center-valued-trace-and-dimension) sums diagonal entries, and the [AP18 passages checked in R350](Yin_R_A0350_v1.md#source-completeness-and-limits) give affiliated operations and trace-preserving expectation.
I checked the [Ore conventions](../literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions) and the [finite-tracial topology of FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) at the fraction and angular arguments.

For the [Deninger Fourier convention](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface), left translation by \(h\) sends \(\delta_e\) to \(\delta_h\) and hence has symbol \(\chi_h\).
I reused the [source checks in R397](Yin_R_A0397_v1.md#source-completeness-and-limits), including [Hungerford, Theorem II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102) for freeness of each finitely generated torsion-free frequency subgroup and [Erdős, Theorem 1, p. 898](../literature/Erd45/readme.md#interval-theorem) for the antichain attribution in C455.
I accepted these established inputs within the recorded inspections without a new audit of the original papers or textbook proofs.
This finding assesses the fixed proposal and the dependencies at their uses, leaving the unrestricted A0003 question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A0789_v1.md#decision-initial) | Whole proposal at the stated blob, with all ten direct inputs at their uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0789_v1.md#statement) | All three parts, the field and power quantifiers, finite and infinite denominators, joint events and strict lifting criterion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0789_v1.md#argument) | Entire proof from finite joins through the actual scalar span, fraction embeddings, directed union, finite refinements, asymptotic bound and both tests. |
| [Finding](#finding) | [A0003](../../tasks/Yin_T_A0003_v3.md#contract) | Equation (1) for the same affiliated input and conditional implications only. |
| [Finding](#finding) | [C420](../../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | Word ball in (2) for scalar projections of the complex closure on the original group. |
| [Finding](#finding) | [C409](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Central gap on support and scalar nilpotence bound with equal groups. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Subgroup embeddings, (8) for both fields and central cuts, principal ideals, ranks and the finite-conjugacy subgroup. |
| [Finding](#finding) | [C778](../../claims/Yin_C_A0778_v1.md#decision-reviewed-central-comparison) | Central polar data, shortest tensors, polynomial fractions and finite scalar extension in (4)–(5). |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Nonvanishing of the affiliated alternating tensor before any division-ring hypothesis. |
| [Finding](#finding) | [C783](../../claims/Yin_C_A0783_v1.md#translates-on-a-central-part) | Kernel idempotent and recovery of the actual support and relative inverse at each adjoint-stable simple Artinian stage. |
| [Finding](#finding) | [C775](../../claims/Yin_C_A0775_v1.md#decision-reviewed-radical) | Equality of actual closures for one block after proving finite denominator. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Existential unrestricted equation for membership in the regular closure. |
| [Finding](#finding) | [C174](../../claims/Yin_C_A0174_v1.md#decision-angular-contractivity) | Strict upper limiting probability for membership in the division closure. |
| [Finding](#finding) | [C455](../../claims/Yin_C_A0455_v1.md#decision-reviewed-diagonal-projections) | Product Haar model, section selection and the one-frequency estimate (16) for the lists themselves. |
| [Finding](#finding) | [Finitely generated abelian groups](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 for the finitely generated torsion-free frequency groups, using the earlier source inspection in R397. |
