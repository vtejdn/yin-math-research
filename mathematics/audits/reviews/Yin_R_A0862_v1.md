---
author: Yin
---

# Coefficient fields and growth of rank denominators on powers of one group

## Finding

At 2026-12-20T08:24 UTC I independently checked the full statement and argument of [C905 v1 as registered at 2026-12-20T08:19 UTC](../../claims/Yin_C_A0905_v1.md#decision-initial).
I was a separate agent for Yin, outside proof development.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and the requested scope.
I followed the proof through the dependencies at their uses without receiving proposer discussion, defenses or prior findings on this claim.

**Mathematical finding.**
The argument establishes the stated conclusions.
In particular the common rate may be infinite, while the divisibility and the prime limits are asserted under finite growth.
I found no missing implication in the following checks.

### Preparation over smaller fields

In [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) the graph equations for a relative inverse use adjoints and auxiliary columns over the original star subring.
Subtracting the auxiliary nullity gives each projection trace in its rank group.
This works for all the conjugation-stable fields used below, and splitting off minimal right ideals gives length at most the finite denominator.
The subgroup maps preserve supports by the [right coset decomposition](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

For [C903](../../claims/Yin_C_A0903_v1.md#argument) the tensor product of finitely many witnesses has positive trace.
Tensoring a finite expression with this projection preserves relative inversion on the cut, so iteration recovers no further scalars.
[Replacing a vector](../../claims/Yin_C_A0496_v1.md#recovering-the-coordinates-on-powers) of an independent list by a linear combination in the alternating tensor isolates its coefficient on the nonzero range projection, by multiplication with the relative inverse.
Thus each such coefficient lies in \(F\), giving the asserted injection.
The bound for each reduced rank denominator follows by using the common projection once on every power.
At finite rational rate the individual denominators at fixed \(m\) are bounded integers, so taking their least common multiple and then testing its reciprocal is legitimate.

In [C904](../../claims/Yin_C_A0904_v1.md#argument) the tensor ring for a fixed finite extension \(K/F\) embeds by this injection.
It has length at most \([K:F]d_F(J)\) over the smaller ring before any rank comparison.
Stabilizing \((a^*a)^n A\) recovers the relative inverse by multiplication inside the ambient algebra, so this is the actual regular closure.
The length estimate bounds the number of orthogonal projections on all powers with the same factor \([K:F]\).
This justifies applying C902 before knowing \(d_K\).
Injection after base change puts the Fourier coefficients of each central projection in \(K\).
Its identity coefficient is the ordinary rank in the finite regular representation divided by the finite group order, hence rational.
Restriction therefore multiplies the summed trace by \([K:F]\), also for a nonorthogonal image idempotent.
Equivalence of the matrix units and elimination then give that factor for all rectangular ranks.
For fixed \(K\) the factor disappears on taking roots.
The resulting bound on \(d_K(G^m)\) is uniform in \(K\), and directedness gives an attained maximum.
Adjoining conjugates preserves finite degree, so the union covers the algebraic closure \(k\) and tensor associativity gives (3) of C905.

### Central projections and the unit test

The [finite conjugacy argument](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) needs only a bound on finite subgroup orders to make the locally finite torsion part of the finite conjugacy subgroup finite.
Every finite normal subgroup lies in this part.
In [C902](../../claims/Yin_C_A0902_v1.md#argument) retaining the old coordinate keeps distinct Fourier terms separate when the new coordinates are cut by the average over \(T\).
The old coset pieces are central because conjugation preserves their cosets in the abelian quotient.
Their countably generated abelian algebra admits the [joint trace measure](../../claims/Yin_C_A0849_v1.md#central-coordinates) used for the sections.
Square summability makes the relevant quotient countable even for uncountable \(G\).
Its dual is connected since the quotient is torsion-free.
A nonidentity Fourier term survives in a nonconstant character section on a set of positive measure.
For each fixed number of coordinates the zero-probability patterns can all be excluded on one conull set of sections.
I checked the [deletion and restriction count](../../claims/Yin_C_A0799_v1.md#counting-patterns-at-a-common-boundary) and the [unconditional cube estimate](../../claims/Yin_C_A0799_v1.md#the-elementary-quadratic-bound).
Continuity of the remaining pattern probabilities gives both colors at a common boundary, and the independent final columns exclude extra cube points with probability tending to one conditional on the invertible initial block.
Hence a coefficient outside \(T^m\) forces quadratic logarithmic growth, impossible under the length bounds.

The invariant orbit sums span a commutative star algebra.
Joint spectral interpolation of their selfadjoint parts in the finite regular representation puts every projection in \(k[T^m]\).
The orbits on the higher power are Cartesian products, so the equality of projection sets at **both** powers ensures that \(e^{\otimes l}\) is still minimal central.
By [C778](../../claims/Yin_C_A0778_v1.md#the-two-regular-closures) the block center commutes with the ambient affiliated algebra.
For [C96 v1](../../claims/Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) the common bounded left multiplier is an affiliated unit, so complex independence gives a nonzero alternating tensor on the trace vector after clearing.
This step uses no division-ring hypothesis.
The support of the original tensor is central in the regular closure by relative inversion and equals \(e^{\otimes l}\) by minimality.
A kernel projection \(0\ne P\le e\) of a nontrivial combination would annihilate that tensor on \(P^{\otimes l}\), whose trace is positive.
This contradiction works even if \(P\) belongs only to the ambient algebra.

In [C898](../../claims/Yin_C_A0898_v1.md#argument) a right independent tuple over the opposite endomorphism ring generates the direct sum of simple left modules.
The resulting map of copies of the [affiliated kernel](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) into one column is injective, bounding the tuple length by the reciprocal nullity.
The action then maps onto a simple matrix ring, so its kernel is nonzero since the polynomial ring has the proper nonzero ideal \((t)\).
Commuting a monic generator with constants forces it to be central by minimal degree.
Thus [C899](../../claims/Yin_C_A0899_v1.md#argument) can invert the transcendental polynomials successively, including in an idempotent corner identified with its range projection corner.
The minimal tensor length argument gives simplicity after the finite algebraic extension and clearing denominators on both sides gives the actual quotient.
For [C900](../../claims/Yin_C_A0900_v1.md#removing-the-nilpotence-assumption) the unit test leaves exactly the original central blocks.
By [C783](../../claims/Yin_C_A0783_v1.md#traces-and-scalar-specializations) specialization preserving two nonzero coefficients gives a tensor domain, and the polynomial growth of the coefficient spans gives both Ore conditions.
Central localization preserves the domain property, so each finite stage in the primitive corner is a division ring.
The directed union is regular and closed under adjoints and actual inverses, hence contains relative inverses by the kernel idempotent formula.
The primitive ranks remain \(\tau(e)/n_e\) on a block of matrix size \(n_e\).
This gives \(d_{\mathbb C}=d_k\) without presuming finite length over the complex numbers.

### Uniform divisibility and consequences

At fixed \(m\), take one finite extension \(K/F\) attaining \(b=d_k(G^m)\) and a signed sum of ranks over \(K[G^m]\) equal to \(1/b\).
Restricting each tensor product after expansion multiplies its rank by \(l_m=[K:F]\) once.
All resulting coefficients for every \(n\) are polynomials in the entries of the original multiplication matrices because the multiplication representation is a ring map.
One projection of trace \(t\) therefore works on the last \(s\) coordinates for every \(n\).
Writing \(t l_m=C/D\) in lowest terms gives \(D b^n\mid C d_{\mathbb Q}(G^{mn+s})\).
Neither constant depends on a prime.
Superadditivity gives a normalized valuation limit equal to the supremum, and \((mn+s)/(mn)\to1\) gives the claimed comparison for each prime.
For arbitrary fields the products of original matrix ranks and subgroup inclusions suffice for the root limit and the infinite case.
The inclusions \(\mathbb Q\subseteq E\subseteq\mathbb C\) give the intervening bounds without requiring adjoints over \(E\).

Each finite subgroup of \(G^j\) embeds into the product of its coordinate images, so its order divides \(L^j\).
For each prime dividing \(L\) the \(j\)-th power of a subgroup attaining its exponent shows that the least common multiple of the orders on \(G^j\) contains the full prime power in \(L^j\).
For \(L=1\) every finite subgroup is already trivial.
Averaging and the supremum formula now give exactly the three tests on the same powers.
At \(j=1\) the normalization agrees with [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
For finite growth the complex central projections already lie in the group ring.
In [C412](../../claims/Yin_C_A0412_v1.md#isolating-the-summands-and-recovering-kernels) the [polynomial multiplier](../../claims/Yin_C_A0412_v1.md#block-ranks-and-polynomial-multipliers) achieves the required block ranks by trace approximation and discreteness.
The positive Gram pivot on the amplified block, completed by the complementary identity, recovers the range projection and hence relative inverses in the division closure.
This proves equality of the actual closures and gives no finite-dimensionality assertion for the whole center.

### Sources and limits

I found the source coverage adequate at these uses.
I used [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and checked the orthogonal projection description in [AP18, Theorem 9.1.2](../../literature/pdf/AP18.pdf#page=146).
The compact abelian Fourier convention in [C455](../../claims/Yin_C_A0455_v1.md#projections-on-direct-powers), [Tao, Theorem 21](../../literature/pdf/Tao09/fourier-transform-20090406.html#planch) and [Hungerford, II.2.1](../../literature/pdf/Hun74.pdf#page=102) apply to the dual and its finitely generated frequency groups.
I checked the maximal ideal assertion of the [Nullstellensatz](https://stacks.math.columbia.edu/tag/00FV) for the finitely generated coefficient algebra with finitely many inverses adjoined.
The finite [density and Artinian arguments](../literature/Hun74/readme.md#density-and-simple-artinian-rings) and the [superadditive limit](../../literature/pdf/Zui19--arxiv-v2.pdf#page=1) are proved locally.
I accepted foundational inputs at their recorded statements and uses without a fresh audit of their full proofs.
[C779](../../claims/Yin_C_A0779_v1.md#a-single-direct-power) supplies a comparison only.
This review establishes no integral test unconditionally and does not assess completion of [A0009](../../tasks/Yin_T_A0009_v1.md#completion-criteria).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0905_v1.md#statement) | All discrete groups and coefficient subfields, finite and infinite rates, uniform divisibility and prime limits at finite growth, the bounded torsion equivalences, closures and central projections. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0905_v1.md#argument) | Whole proof including the interfaces of C898–C900 and C902–C904, support and tensor minimality, extension of scalars, fixed degree and projection, and all same-group consequences. |
