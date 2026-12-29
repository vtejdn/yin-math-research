---
author: Yin
---

# Which observations recover a ring and which recover only a measurement?

On 29 December 2026 UTC I compared the constructions of [S116](../strategies/Yin_S_A0116.md#route) for [A0009 v6](../tasks/Yin_T_A0009_v6.md#contract).
The distinction that changed the direction of the work was between **forgetting the name of a multiplier** and **forgetting which observations used the same multiplier**.
The first operation retains the whole ring.
The second can identify \(\mathbb Q(t)\) with \(\mathbb Q(\mathrm i)(t)\), since on a field the orbit of each nonzero character is dense.
The same issue recurs in matrix probes, in choices of ranks at several sizes and in limits of unitary matrices.

## What has to be kept together

The loss diagnosed in [L166](Yin_L_A0166_v1.md) concerns scalar spectra after coordinate labels are removed.
I initially considered using rational stalks to put those labels back.
The empty rank space of the ring of endomorphisms of a countably infinite-dimensional vector space rules out that approach as a universal base.
The [binary test](../claims/Yin_C_A2346_v1.md#statement) instead records where a pair of additive characters can move together under one right multiplier, taking the closure and dropping its name.
The graph of every left translation is preserved under these moves.
As a result a continuous endomorphism taking every pair into its lower set is determined by the single character obtained by evaluating it at one.

The two ways to reduce the structure have different costs.

| Question | Data retained | Decisive test |
| --- | --- | --- |
| Can the group law be recovered too? | Compact space, circle function and a comparison of triples | [C2448](../claims/Yin_C_A2448_v1.md#the-two-additions) recovers sums by testing a circle equality on the whole lower set. |
| Can the invisible points be removed? | Visible points, unit values, partial sums and comparison of visible pairs | [C2383](../claims/Yin_C_A2383_v1.md#reading-translations-and-testing-the-relation) recovers the missing translations using the diagonal preference and a unit shift. |
| Does lifting on visible pairs suffice for arrows? | Only the visible test, with the partial addition retained | [C2385](../claims/Yin_C_A2385_v1.md#statement) finds the two exceptional four-element quotients responsible for false positives in characteristic two. |

For a compact definition I retained triples in [C2451](../claims/Yin_C_A2451_v1.md#the-base-definition).
The binary presentation remains convenient for computing products, poles and matrix kernels.
The empty spectrum is the visible part of a singleton envelope.
Dropping the group law from the binary test would already admit extra automorphisms on the finite commutative local ring in C2448.

## Why the analytic comparisons differ

For a unital complex operator algebra the arc on the circle picks out closed dual unit balls after polarity.
At matrix size \(n\), fix the restriction to scalar matrices to be the normalized trace, in the slope convention of [C2353](../claims/Yin_C_A2353_v1.md#intrinsic-normalized-tests).
These are precisely unital completely contractive linear maps to \(M_n\).
In the selfadjoint case the first two levels give states and the Bloch family of [C2357](../claims/Yin_C_A2357_v1.md#two-levels-and-the-two-categories-of-arrows).
Over a state \(\varphi\), the maximum of \(\|\Phi(a)e_1\|^2\) among those probes \(\Phi\) with first diagonal state \(\varphi\) is \(\varphi(a^*a)\).
This recovers the square \(a^*a\).
Preserving the family gives the contravariant unital \(2\)-positive maps.
Preserving the square as well gives the unital \(*\)-homomorphisms.

Two possible shortcuts fail for different reasons.

* [C2374](../claims/Yin_C_A2374_v1.md#statement) shows that the affine maximum and closure assumptions already give a complex bilinear product by polarization.
  The seven-dimensional ball of [C2349](../claims/Yin_C_A2349_v1.md#statement) gives a nonassociative product.
  A scalar Cauchy–Schwarz inequality on the existing probes in [C2376](../claims/Yin_C_A2376_v1.md#statement) forces associativity and identifies the entire Bloch family.
  Even associativity alone would leave an interval of possible families.
  [C2379 v2](../claims/Yin_C_A2379_v2.md#statement) corrects the unrestricted arrow assertion of v1.
  A summand exchange can preserve the square and fail to preserve an independently chosen family.
* Beyond the selfadjoint case no fixed initial segment of the matrix levels suffices, even comparing finite dimensional structures on one algebra.
  For a \(p\)-by-\(n\) norm with the product retained, [C2370](../claims/Yin_C_A2370_v1.md#statement) gives the sharp cutoff \(\max(p,n)\).
  If one insists on multiplicative probes, the sharp cutoff even on split unitizations of square-zero ideals is \(p+n\).
  The ordinary norm in [C2442](../claims/Yin_C_A2442_v1.md#statement) works because it is taken on a **larger space** with the unit and two fixed unitaries marked.
  Its matrix blocks have unbounded size.
  Act by the proposed multiplier on the rows selected by a fixed projection and leave the other rows unchanged.
  Contractivity of this single operation detects left multiplication.

The orders in [C2363](../claims/Yin_C_A2363_v1.md#statement) also distinguish a joint comparison from two separate ones.
A comparison of sums of the two kinds of Gram matrices detects extension to a unital star homomorphism on the minimal generated covers.
The two separate tests can be witnessed by different representations.
Thus the choice of arrows matters even when all matrix norms are available.

## Five independent tests of the structure

1. An infinite weight has no normalized value at one.
   In [C2365](../claims/Yin_C_A2365_v1.md#statement) a closed coset in the compact character group records the finite domain by the sections constant on it.
   On positive sections in this domain the common slope gives the value.
   Outside, evaluation fills the circle.
   This also gives a way to ask which normality and semifiniteness conditions survive restriction.
2. [C2351](../claims/Yin_C_A2351_v1.md#statement) treats real orderings and state existence separately from scalar choice.
   Conjugating every proposed norm bound throughout the positive cone tests bounded Hilbert space representations.
   [C2388](../claims/Yin_C_A2388_v1.md#statement) first adjoins a symmetry to test bounded indefinite representations.
   The relation \(u^*u=-1\) excludes a state, yet admits a faithful bounded indefinite model.
3. For non-Archimedean seminorms, [C2353](../claims/Yin_C_A2353_v1.md#a-radius-version-for-ultrametric-seminorms) replaces the single arc condition by closed subgroups indexed by radii.
   Exact transport between radii under one translation, including the zero test, detects multiplicativity and gives the affine Berkovich points.
4. Norms on Banach spaces can be retained without Hilbert space positivity.
   Some of their geometry even survives forgetting the norm.
   A nonzero ring map between the two full bounded operator rings on complex \(\ell^p\) and \(\ell^q\) forces \(p=q\) by [C2390](../claims/Yin_C_A2390_v1.md#statement).
   At infinity the matrix units can agree without determining the representation up to similarity, as in [C2391](../claims/Yin_C_A2391_v1.md#statement).
5. [C2366](../claims/Yin_C_A2366_v1.md#statement) recognizes derivations by commutators with translations and handles higher cochains with coefficients.
   A faithful unital spectral triple needs representation data too.
   [C2367](../claims/Yin_C_A2367_v1.md#statement) marks a compact resolvent in a second space.
   Positivity of a two-by-two block then tests preservation of the domain and gives the commutator bound.

## Which information survives in a rank?

For the scalar comparison write the space as \((\mathcal R,s,\preceq_{\mathrm r},\preceq_{\mathrm c})\) and its valuation as \((V_{\mathrm r},V_{\mathrm c})\).
The row increment \(V_{\mathrm r}\) uses a common column count and stacks the new rows below the old ones.
The column increment \(V_{\mathrm c}\) uses a common row count and appends the new columns on the right.
These are respectively the second and first components in the convention of [C1258 v2](../claims/Yin_C_A1258_v2.md#statement) used for the comparison in [C2451](../claims/Yin_C_A2451_v1.md#ranks-states-and-traces).
The scale \(s\) here is distinct from the unit function \(e\) on the compact envelope.

The kernel of a matrix of translations in [C2361](../claims/Yin_C_A2361_v1.md#statement) is enough to read its rank.
In a unital \(C^*\)-algebra integrate the ranks of the spectral cuts of each positive matrix.
The integral is a trace on all matrix levels precisely when its value is the sum of its values on the diagonal entries.
In that case the component under finite chains of comparable ranks has a least member, the support rank of that trace.
On a group algebra one has fewer cuts, so the same reasoning cannot be applied there without checking which observations still belong to the ring.

Testing more scalar elements cannot replace testing larger matrices.
On \(k\langle u,x\rangle\) let \(g\) be the greatest rank and let
\[
                      H_m=(u^{i+j}x u^{2m-2-i-j})_{0\le i,j<m}.
\]
In the family of faithful extreme ranks of [C2398](../claims/Yin_C_A2398_v1.md#statement) the increment from \(H_{m-1}\) to \(H_m\) is the tail probability \(\mu\{j\ge m\}\).
When the first \(N\) tails are one, **every** test \(M\) with \(g(M)\le N\) returns \(g(M)\).
Yet the next increment can be any number in \([0,1]\).
The parameter is a probability law, even though its image is an extreme point.

For complex coefficients the passage to operators uses [rational optimizing subspaces](../claims/Yin_C_A2400_v1.md#statement) and [factor models](../claims/Yin_C_A2402_v1.md#statement).
Keeping the adjoints and [passing to three free unitaries](../claims/Yin_C_A2403_v1.md#statement) makes it possible to induce from the two cosets in [C2405](../claims/Yin_C_A2405_v1.md#statement).
Thus even on \(\mathbb C F_2\), for each finite cutoff in the greatest rank, faithful extreme ranks agreeing with the group rank through that cutoff need not be division points.
The traces producing those ranks can differ on words from the regular trace.
This is a limitation of a proposed test for division, with no change to the canonical group rank.

There are three useful levels of recovery from equations.

* [C2393 v2](../claims/Yin_C_A2393_v2.md#statement) detects the closed face generated by the division points by splitting along each unary projected equation.
  Its extreme boundary gives the ordinary primes with the constructible topology in the commutative case.
  It can be empty on a full matrix algebra even though the rank space is a singleton.
  [C2406](../claims/Yin_C_A2406_v1.md#statement) describes the strongly regular ring of sections over these points and tests when the rational stalk at a measure sees all sections over its support.
* For **prescribed ranked stalks**, [C2409](../claims/Yin_C_A2409_v1.md#statement) tests whether there are compatible sections generating the stalks by square inverses, with enough affine rank functions and finite proofs of nonnegativity for each strictly positive rational affine test.
  This is an existence criterion.
  A point detecting every other point, available for separable spaces, supplies a canonical choice of the ring to test.
  For regular rings complete in the uniform rank metric with ranks separating elements, [C2413](../claims/Yin_C_A2413_v1.md#statement) proves recovery from all compatible families when the rank space has countable tightness.
* For the **convex space alone**, the first obstruction I considered was the proposed tensor presentation in [Goodearl and Handelman](../audits/literature/GH86/readme.md).
  The midpoint of two products can be a product only if the two differ in at most one factor.
  Consequently a closed face with dense extreme points must vary in a single factor.
  [C2411](../claims/Yin_C_A2411_v1.md#statement) gives nonmetrizable rank spaces for which this rules out every such presentation with metrizable factors.
  To exclude a realization by a ring at all requires a stronger argument.

## Why a distance between two flags fails

For traces, and for ranks on regular rings, [C2454](../claims/Yin_C_A2454_v1.md#statement) finds affine squared distances for simultaneous approximations of any family of affine tests in the unit interval.
The counterexample starts with a cube and adjoins independent interpolants for rational affine bounds.
At weight at least \(\aleph_2\) one can choose three coordinates so that the squared distance observed for each pair misses the remaining coordinate in its finite approximation.
The construction lets two pairs see equal bits and the third see opposite bits at the same point.
The resulting distances violate the triangle inequality.

I tried to extend this proof to general rings by approximating an affine test with selected steps in a flag of unary equations.
The difficulty occurs even for three flags on \(M_2(k)\).
Use ordinary normalized matrix rank and three rank-one idempotents with distinct image lines in \(k^2\).
On the simple left module \(X=k^2\) take the flags \(0<p_i X<X\), with the intermediate term defined by \(p_i x=x\).
For two flags \(E,F\), use the mixed differences
\[
 m_{st}=d(E_s\cap F_t)-d(E_{s-1}\cap F_t)
                 -d(E_s\cap F_{t-1})+d(E_{s-1}\cap F_{t-1})
 \qquad (s,t\in\{1,2\})
\]
of the normalized dimensions \(d\).
The intermediate terms have dimension \(1/2\) and pairwise zero intersection.
For any two distinct flags the table therefore has \(1/2\) in each off-diagonal entry and zero on the diagonal.
Select the first step of flags one and three and the second step of flag two.
Summing the entries where exactly one step is selected gives disagreements \(0,0,1\) for the pairs \(12,23,13\).
This matching cannot give the required distances, even after taking square roots.

[C2457](../claims/Yin_C_A2457_v1.md#statement) uses the flag approximation from the [positive part formula of Liu and Zhang](../audits/literature/LZ26/readme.md#recovering-a-summand-by-finite-chains) asymmetrically.
On two blocks, maximize a strictly convex function of the two dimensions of **one** equation at a time.
If the two selected equations were far apart, taking their meet and join would improve the average in the case of equal bits.
Near maximality forces closeness.
Use the flag approximation on the third block to distinguish the two equations at the very same point.
This avoids assigning any distance to two flags.

Together with the [simultaneous realization by a diagram of matrix algebras](../claims/Yin_C_A2455_v1.md#statement), this makes \(\aleph_2\) the least weight of a nonempty Choquet simplex that cannot be a normalized Sylvester rank space.
The least weight for tracial state spaces of unital complex \(C^*\)-algebras is the same.
At each larger weight there are also realizable simplices, for instance spaces of probability measures.
The threshold leaves open a general intrinsic characterization without prescribed stalks.

## When traces and ranks coincide on a face

On the free algebra with at least two letters and any prescribed subset of them inverted, one faithful extreme rank detects every noninvertible square matrix exactly when the field is countable.
Over an uncountable field the least size of such a testing family is the cardinality of the field by [C2417](../claims/Yin_C_A2417_v1.md#statement).
Landing in the relative interior of **every** finite coordinate projection at one extreme point requires infinitely many letters as well by [C2420](../claims/Yin_C_A2420_v1.md#statement).
These tests measure different consequences of keeping many observations together.

For free unitaries [C2422](../claims/Yin_C_A2422_v1.md#statement) closes the **pairs** of word traces and ranks.
The fiber over the greatest rank already contains every trace in the trace projection.
Even after excluding the weights of finite dimensional indecomposable modules, the joint space for a finite alphabet of at least two letters fails to be a simplex, while its rank projection is a simplex with dense extreme points by [C2424](../claims/Yin_C_A2424_v1.md#statement).
This holds for both finite matrix limits and limits of arbitrary finite tracial models.

The cost of passing to a factor in [C2419](../claims/Yin_C_A2419_v1.md#statement) explains the role of one extra real observation.
For a finite alphabet of at least two letters the infimum of the total rank error over tracial couplings is
\[
                        \max_\pi w_\pi/(\dim\pi)^2
\]
for the central matrix atoms of masses \(w_\pi\), with zero for a diffuse algebra.
[C2432](../claims/Yin_C_A2432_v1.md#statement) tracks this quantity through bounded outputs of varying rational expressions of fixed form.
[C2435](../claims/Yin_C_A2435_v1.md#statement) reduces the relative commutant to the scalars by adjoining one projection of arbitrarily small positive trace in the indicated tracial ultraproduct.
With the extra observation on a prescribed initial tuple, [C2437](../claims/Yin_C_A2437_v1.md#statement) characterizes density of extensions having extreme rank by vanishing of that observation.
Without it, sufficiency of the finite module tests for unrestricted tracial models over proper coefficient subfields is left undecided there.

Forcing equality of the two kinds of data is possible on particular faces.
[C2408](../claims/Yin_C_A2408_v1.md#statement) gives faces of probability measures where one can still prescribe agreement with the greatest rank through any given finite cutoff.
A different construction also works for arbitrary nonempty metrizable Choquet simplices.
Start with the two generators of
\[
                \Gamma=\langle s,t\mid s^2=t^3=(st)^{1225}=1\rangle .
\]
The finite block construction in [C2428](../claims/Yin_C_A2428_v1.md#statement) and the common correction in [C2429](../claims/Yin_C_A2429_v1.md#statement) compare ranks and traces at the same time.
Iterating the block construction in [C2441](../claims/Yin_C_A2441_v1.md#statement) realizes any countable unital ring as the common centralizer of two fixed expressions in a quotient of \(\mathbb Z\Gamma\), preserving its entire rank space by restriction.
The [norm version](../claims/Yin_C_A2444_v1.md#statement) and [simultaneous comparison](../claims/Yin_C_A2446_v1.md#statement) control two distinct errors by geometric series.
One estimate uses the operator norm of a rotation entry and the other counts exceptional matrix columns.

In [C2458](../claims/Yin_C_A2458_v1.md#statement) a single countable list of integral equations on these two unitaries gives the prescribed simplex as an exposed face in all three spaces.
The joint face is the graph of the actual trace rank map and each projection is an affine homeomorphism.
Each point admits finite matrix approximation with the three displayed group relations exact, yet no positive matrix size supports a solution to the entire list.
For some simplices no finite list can suffice even for ranks alone over \(\mathbb C\).

Finally, the word estimates of [C2439](../claims/Yin_C_A2439_v1.md#statement) compare matrix limits at scales from rank to squared Hilbert–Schmidt norm.
[C2445](../claims/Yin_C_A2445_v1.md#statement) gives a different obstruction.
One integral sum of Hermitian squares vanishes on a generating pair of a \(\mathrm{II}_1\) factor satisfying the same group relations, with both normalized trace and rank bounded away from zero on **all** pairs of finite unitary matrices of a common positive size.
Thus even approximation can fail for a different choice of equations.

## Scope of the comparison

The [reconstruction proof](../claims/Yin_C_A2451_v1.md#argument) and its [full review](../audits/reviews/Yin_R_A2422_v1.md#finding) are independent of these further realization problems.
The comparisons above use the corrected versions of C2379 and C2393.
None of the tests on free unitaries decides a separate group-ring Task.
