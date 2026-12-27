---
author: Yin
---

# Independent review of shortening by surface fillings

## Finding

At 2026-12-27T22:23 UTC I found the full statement and argument of [Yin_C_A2152_v1, initial decision of 2026-12-27T22:19](../../claims/Yin_C_A2152_v1.md#decision-initial) correct at their stated scope.
Yin is the human record author.
I reviewed this version in a separate agent context and took no part in its development or repair.
I used the fixed mathematics, the relevant Task contracts, the rules and necessary sources, without development dialogue, defenses or a prior verdict on this proof.
I formed my mathematical findings before checking the selected dependency decisions and their review scopes.

The conclusion lifts every specified solution of a fixed system eventually, with the original coefficients, even when the solution lengths are unbounded relative to the scale.
The rank and spectral comparisons concern the selected free markings and their common limit.
This is partial progress on [integrality](../../tasks/Yin_T_A0001_v1.md#contract), [deletion](../../tasks/Yin_T_A0003_v3.md#contract) and [determinant bounds](../../tasks/Yin_T_A0006_v2.md#contract).
The sign conclusion concerns the marked limit.
The argument gives neither a bound on the full negative logarithmic tail at the sites nor a section on an entire site.

### The sample and the surface estimate

The signed alphabet has \(16513+3\) letters, giving the required even rank \(8258\).
The cone loops have lengths \(l\ge L\), so their subdivisions use at most \(2l/L\) discs each, with perimeter at most \((2d+1)L\).
The total cone length and the thinness estimate of C2114 give uniform constants.
C2118 covers four generators in their actual position, and (2) there applies to every subarc in the hull, as required for the estimate following (5).
For C2115 use a family consisting of the empty language and protect the fixed coefficient positions, eventually fewer than \(\alpha L\).
Use one name per position of each variable word across all occurrences.
Every maximal cancellation discharges a stack interval or the current insertion, so the recorded inverse matches and final reduced strings have boundedly many pieces and total length \(O_B(L)\) for a fixed system.
A common substitution therefore lifts all the unreduced equations.
For any finite initial list of systems and integer length bounds, the intersection still has probability tending to one.
Choosing successive thresholds with failure at most \(1/j\) for the first \(j\) tests gives the stated events.

For (S), when the neighborhoods are capped, the difference between the ambient genus and the sum over the cut pieces is twice the cycle rank of their connected gluing graph.
This counts Euler genus also in the nonorientable case.
In adjoining a band component the first strip joins components and adds their genera.
Each subsequent selected strip uses a still untouched boundary of the band component and a different boundary meeting the preceding ball.
Each of these further strips adds two to Euler genus.
Further edges cannot decrease it, which proves (S) even with several original components.
The previous ball is connected by shortest paths.
Spokes and at most \(b_B-1\) handles give radius at most \(k+2\) at the genus cost counted in (S).

After triangulation the complement of the primal tree is connected, so the complementary edges contain a dual tree.
Euler's formula leaves precisely the capped Euler genus in edges of neither tree.
The marked dual subtrees in each dyadic weight range are disjoint by halving, giving at most \(2|B|/K\) marks in all.
A vertex outside the deleted root paths has every descendant outside them and no marked corner or exceptional edge.
Reading cyclically except at the parent edge, consecutive incident faces are joined in the unmarked dual tree directly or by induction through a child.
Thus every surviving connected component has all its assigned weights in one remaining dual component.
The deletion count is bounded by \(n/k+(k+4)(6n/K+2g)\) including the removed levels.
This argument counts incidences at repeated corners and requires no degree bound.

In a minimum diagram, a narrow neighborhood of the retained discs and all their internal ribbons misses the transverse circles.
Only ends going to a removed disc or the old boundary can contribute to (3).
Substitution on an enclosing disc preserves every path value in \(G\) between its boundary points.
After filling complementary discs for the other neighborhoods, the enlargements have disjoint interiors since a connected neighborhood inside an added disc belongs to the enclosing-disc case.
Their cutting circles are essential, so the remainder has no disc component and the negative Euler characteristics cost at most \(\max(0,-\chi(S))\) in total.
An annulus also requires the specified connecting value.
The section on its two boundary values and the connector preserves the conjugacy equation, while the two collars cost at most \(D(1+C)b_U/L\) even if the connector is long.
The square of the lifted core gives the same estimate for a Möbius band.
These replacements preserve the based morphism, including trivial boundary values.
Consequently the coefficient of \(N\) to absorb is \(\epsilon(1+D(1+C)R)\), and \(g\le 2+\max(0,-\chi(S))\) gives (2) uniformly.

### Markings and recovery on the surface

The transverse circles are two-sided and have trivial holonomy.
For the essential classes after filling the discs, annuli between distinct representatives are excluded by parallelism.
An annulus with the two copies of just one cut as boundary would give a closed connected component after gluing, impossible here.
Boundary annuli are bounded by the original boundary count, negative pieces by Euler characteristic and Möbius pieces by the independent mod-two classes of the disjoint one-sided cores after capping.
The last independence follows from their identity intersection matrix.

With \(O_S(b+L)\) arc ends, the exterior cellulation and its total incidences have the same bound.
Merging over a dual tree keeps the boundary and leaves a polygon.
After pruning and suppression, Euler characteristic bounds the edge count because only the boundedly many marks can have degree below three.
The finite signed polygon data include the marks, cut identifications and original boundary directions.
They give finitely many reference pictures by extension of the boundary parametrizations over the polygons.
In each picture fixed generators have bounded edge traversals.
The suppressed chains have disjoint interiors, and even at high-valence vertices perturbing the paths costs at most a bounded multiple of the total incidence count.
Paths on the retained graph use no relator disc interior.
Thus the pullback after erasure has the required lengths and exactly the old based boundary values.

Killing the reference curves upstairs suffices after undoing the homeomorphism, since all other erased circles are contractible or freely homotopic up to direction to a representative.
Extending to the cut objects by lifting the joining paths fixes the projected frames on every complementary piece.
Each collar then identifies trivial loop images on both sides, so its transverse path can independently receive any lift of the old crossing value.
This recovers the original morphism after projection while leaving the lifted original boundary circles fixed.

### Minimality, the action and the splitting

The leading rank-one matrix factors have nonzero contractions for every allowed adjacent pair, since inverse cancellations are excluded and same-sign repeats give a generic diagonal entry.
The degree at infinity proves faithfulness.
Finite type Noetherianity applies after adjoining inverse determinants.
Taking cumulative ambient intersections before restricting to \(F^k\) justifies both minimality and the later finite subsystem assertion.
An enlargement by a relation of \(\Lambda\) still fails on infinitely many of the original tuples.
Equality of free solution sets therefore holds separately for each relation and implies simultaneous factorization of every free solution, even if the free solution set is empty.
For a relative free splitting the generator counts from Sta71 give two strictly smaller lists.
Only finitely many factor equalities are used in free reduction of the substituted defining equations, with the coefficient equations in the first factor.
The two lifts recombine and recover the original site tuple.
Without coefficients a commuting tuple generates a cyclic group by successive two-generator sections, and with coefficients the copy of the free group excludes the abelian case.

In the pointed limit \(L_i/M_i\to0\) gives thinness tending to zero and the excess estimate gives uniqueness of segments.
A word in the limiting kernel is the identity at the sites on a set in the ultrafilter, so translations descend.
For an arc the common section takes both stabilizing elements and representatives of both endpoints.
The displacement formula in the free tree leaves a common axial segment of length comparable to \(M_i\), with both periods \(o(M_i)\).
The two orders of translation agree at an interior vertex, forcing commutation.
Conversely commuting nonidentity elliptics use one axis and thus have identical fixed sets, proving superstability.
For a tripod the four inputs are one element and three vertices.
The middle axial projection and the projected chord estimate give collinearity in the limit.
For (4) only three inputs are needed, since rounding to powers costs at most one period.

A global fixed point would shorten by simultaneous conjugation in the coefficient-free case.
Otherwise the nonabelian coefficient group has exactly the origin fixed, and some marked generator moves it distance one.
The fixed-subtree intersection argument gives a hyperbolic element, and every invariant subtree contains the hull of the axes.
If that hull omitted the origin, the segments from the origin to a point of the hull and its two translates would share a nondegenerate initial segment fixed by two noncommuting coefficient elements.
Thus the coefficient attachment belongs to the minimal tree.

In the double, pairing the basis uses even rank.
The equivariant map to a simplicial tree with trivial edge stabilizers cuts the closed surface along null curves.
The complement outside the outermost discs still carries its fundamental group and maps into a single component off the edge midpoints on a connected lift, forcing a fixed vertex.
Relative indecomposability for \(\Lambda\) and the nontrivial common subgroup then exclude a free splitting of \(D_*\).
A nonidentity finite-order element would fix a vertex in the amalgam tree, contrary to vertex torsion-freeness.
The cyclically reduced commutator product cannot be a proper power by the signed letter counts.
Its axis stabilizer in the second free factor is therefore precisely its cyclic group.
The two intervening edges there give malnormality of \(C_0\) in \(A\).

The equivariant gluing is along points in a tree, and projection of an invariant subtree disjoint from a copy would give a single fixed attachment in that copy.
The retraction sends \(A\) into the stabilizer of \(p\), so (5) agrees on gluings.
Any finite arc is drawn from finitely many copies, and two distinct copy stabilizers intersect trivially by malnormality at an intervening \(A\)-vertex.
A nontrivially fixed arc is thus in one copy, where the retraction is injective on its fixator and the subarc properties persist.
A reflection would have nontrivial square fixing a line in one copy, contradicting equality of the two elliptic fixed sets there.
For a nontrivial translation kernel its normality and commutativity force the line stabilizer to centralize a nonidentity kernel element by the free two-generator axis test.
The three-generator test makes that centralizer abelian.
With trivial kernel injectivity into the translation group suffices.

I checked Guirardel's journal text in arXiv v5 directly, pp. 1443–1447, 1449–1450 and 1453–1454.
Theorem 5.2 requires a minimal superstable action of a finitely generated freely indecomposable group with trivial tripod fixators.
All hold here, and the theorem itself imposes no prior free action on an \(\mathbb R^n\)-tree.
Lemma 4.7, Definition 4.8 and Lemma 4.9 yield the stated transverse covering and minimal bipartite skeleton.
Finite generation gives finite quotient by the translates of a finite generating hull.
In a nonsingleton skeleton collapsing the other edge orbits retains a nontrivial minimal tree, excluding trivial edge groups.
The stabilizer of an incidence is the full stabilizer of its point in the member group.
For a nonlinear surface member the action kernel fixes a tripod, hence vanishes.
Torsion-freeness leaves the surface case, and the arational foliation facts on pp. 1453–1454 identify the nontrivial point stabilizers with full conjugate boundary groups.
Uniqueness of the peripheral fixed point prevents two distinct incidence orbits for the same boundary.
The proof permits unused boundaries.
On arcs and lines the point stabilizers are respectively the whole member group and the translation kernel.
None of these point stabilizers can contain the nonabelian \(A\), forcing its attachment to be a point vertex.
A lone member can only be of surface type by minimality and noncommutativity.

### Return to the specified solution

The tree presentation uses edges from points to members with (7) in the member frame.
The frames in (8) telescope on paths, and (5) makes point stabilizers short in their own frames.
For (9), \(a_i\ne1\) follows from (6) and the limiting kernel test.
Its displacements at \(1\) and \(B_i(u)^{-1}\) are the lengths of \(a_i\) and \(B_i(u)a_iB_i(u)^{-1}\).
Hence (4) gives exactly the right multiplication in (9).
The finitely generated translation image is free abelian and the member group is abelian, so lifting a basis splits off the complement.
Every required fixed commutator with \(a_i\) vanishes exactly eventually, which permits unbounded exponents.
An exact lifted morphism permits the inverse operations on the entire abelian group, including an infinitely generated kernel.

At a surface vertex the artificial boundary is killed and one auxiliary object per incidence allows coincident quotient point vertices.
Full peripheral images give the chosen boundary generators up to direction.
The finite surface presentation gives exact site morphisms on this piece eventually.
For unused circles a frame at their fixed point gives short based values as well.
After shortening, each needed path has length \(o(M_i)\) and each based boundary value is unchanged.
Finitely many surface vertices and finite reference lists give a single fixed set of curve equations along the ultrafilter.

At the unchanged coefficient root the additional identifications for the retraction already hold.
Consequently evaluation of each fixed loop agrees eventually with its word through \(\rho\) on the shortened tuple, in particular for (10).
Any free lift satisfying \(E,Q\) factors through \(\Lambda\) by the first minimality argument.
Formula (11) then gives an exact morphism by cancellation of the joining paths.
Agreement after projection requires a fixed finite list only, independent of the proposed lift.
On each surface, agreement on generators and incidence paths gives agreement on the entire groupoid of that piece, even for the varying inverse marking.
The based equations kill the required curves upstairs.
For (9) one includes the selected kernel elements and the finitely many kernel parts in the root loops.
Both restorations preserve all incidence equations and give the original tuple after projection, up to the removable common conjugation without coefficients.
Thus \(E,Q\) fails infinitely often on shortened tuples.
Its free solution set equals that for \(E\) by minimality, contradicting the original minimum length.
Finite subsystems suffice over \(F\), and an inequation true downstairs holds on every lift by the homomorphism property.
In the reverse direction each fixed nontrivial free word survives eventually by the shortest relation bound, giving the existential conclusion.

### Marked limits and source scope

For (12) one finite subsystem of the limit relations cuts out all free solutions.
The site markings satisfy that subsystem simultaneously on a set in the ultrafilter, and prescribed basis coordinates can be added.
Projection detects nonrelations, so the resulting free images converge to the same marking and any finite list of nonidentity elements survives simultaneously.

The argument of C2126 applies starting with these free lifts.
Its free-group determinant bound and (6) give the sign and integral ranks at the limit, hence the division ring and deletion assertions.
For fixed complex word matrices the upper bound follows from (7) by free polynomial factorization with invertible pivots, and weak convergence of the Gram laws gives the lower bound (9) on positive mass.
All tuples are unitaries and one includes their adjoints, giving the fixed affine ranks and moments for C972 and C2148.
Cyclic sections imply torsion-freeness and the site Cayley graphs are bounded-valence hyperbolic graphs with free vertex actions, so C1165(1) gives integral site ranks.
Over each resulting division ring, reducing rectangular matrices to an identity block and zeros gives integral rank.
In a full rank factorization \(UV\), the relative inverse is \(V^*(VV^*)^{-1}(U^*U)^{-1}U^*\) for positive rank, with the zero case immediate.
Thus taking matrix relative inverses stays inside the same ring and the limiting projection lattice has \(d=1\).
Uniform rank errors below one give equality simultaneously for all parameters, whereas joint spectral tests give uniform convergence.
A failure along the ultrafilter yields an ordinary subsequence on growing word balls with the same lifts and a fixed violation tolerance, contradicting the ordinary comparisons.

I found the source coverage adequate for these uses.
I checked the selected Claim decisions and the scopes of their cited findings after the mathematical inspection.
The revised whole-sample assessments preserve the inputs used here.
I used the recorded Stacks 00FM inspection in C_F0091 and its isolated finding, and checked Sta71, 1.B.5, p. 6, with the rank deduction in its source unit.
I accept the external theorems at statement and applicability depth without re-auditing their proofs or recursively reviewing the underlying Rips theory.
The comparison materials below supply no additional premise for the shortening conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2152_v1.md#statement) | All three uniform hypotheses, finite and infinite systems with fixed coefficients, specified solutions, existential sentences, surface recovery, (2), marked limits, (13), joint spectral tests and matching events. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2152_v1.md#argument) | Whole argument including (S), (1)–(13), the nonorientable cases, changing and restoring markings, coefficient doubling, tree decomposition, fixed relations at the sites and both limit conventions. |
| [Finding](#finding) | [C2106](../../claims/Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original matching alphabet, girth, scale, diameter and shortest reduced relation. |
| [Finding](#finding) | [C2114](../../claims/Yin_C_A2114_v1.md#decision-scope-on-the-whole-sample) | Cone pictures with immersed inner boundaries and linear total length, and uniform triangle thinness. |
| [Finding](#finding) | [C2118](../../claims/Yin_C_A2118_v1.md#decision-scope-on-the-whole-sample) | Section in the given position for at most four generators, hull and chord estimates, and the triangle excess bound. |
| [Finding](#finding) | [C2115](../../claims/Yin_C_A2115_v1.md#decision-reviewed-literal-paths) | Common interval substitution with protected coefficient positions for the bounded systems. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentation without inversions, normal forms and conjugated incidence inclusions. |
| [Finding](#finding) | [C1165](../../claims/Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part 1 for untwisted finite complex matrices on the torsion-free hyperbolic sites. |
| [Finding](#finding) | [C2126](../../claims/Yin_C_A2126_v1.md#decision-scope-on-the-whole-sample) | Comparison (6)–(9) after obtaining free lifts independently, with sign, division and deletion at the limit. |
| [Finding](#finding) | [C2148](../../claims/Yin_C_A2148_v1.md#decision-reviewed-moving-cuts) | Discrete limiting ranks with denominator one and the joint projection tests with arbitrary interval conventions and moving parameters. |
| [Finding](#finding) | [C972](../../claims/Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Fixed affine ranks and moments for the enlarged tuple give uniform ranks including relative inverse forms. |
| [Finding](#finding) | [Gui04](../../literature/pdf/Gui04--arxiv-v5.pdf#page=23) | Journal text in arXiv v5, Sections 4.3–4.5, Theorem 5.2 on pp. 1449–1450 and peripheral stabilizers on pp. 1453–1454, statement and applicability. |
| [Finding](#finding) | [Sta71 U001](../literature/Sta71/Yin_U001.md#number-of-generators) | Grushko–Wagner and strict generator reduction for both factors. |
| [Finding](#finding) | [C_F0091](../../claims/Yin_C_F0091_v1.md#decision-isolated-current-review-20261022) | Recorded Stacks 00FM on finite type algebras over a field for the descending chain condition. |
| [Finding](#finding) | [C2129](../../claims/Yin_C_A2129_v1.md#statement) | Comparison with its larger coefficient class in the original model only. |
| [Finding](#finding) | [C2116](../../claims/Yin_C_A2116_v1.md#counting-the-letters-outside-a-marked-graph-in-the-inverse-map) | Provenance of the generic leading matrix construction verified locally. |
| [Finding](#finding) | [Gui04 U001](../literature/Gui04/Yin_U001.md#gui04-u001) | Earlier inspection of other passages, separate from the direct check of Theorem 5.2. |
| [Finding](#finding) | [GH19](../../literature/pdf/GH19--arxiv-v1.pdf#page=17) | Alternative formulation in Definitions 4.13–4.14 and Theorem 4.15, checked for comparison only. |
| [Finding](#finding) | [GH19 U001](../literature/GH19/Yin_U001.md#gh19-u001) | Background on uniform actions only. |
| [Finding](#finding) | [KS24b U001](../literature/KS24b/Yin_U001.md#ks24b-u001) | Comparison with shortening in the density model only. |
