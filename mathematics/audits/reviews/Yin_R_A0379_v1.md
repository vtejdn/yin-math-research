---
author: Yin
---

# Independent review of rank and finite generation for neighboring maps

## Neighboring maps

At 2026-12-13T05:23 UTC I reviewed the [working candidate of 2026-12-13T05:18](../../claims/Yin_C_A0437_v1.md#decision-neighboring-maps) for Yin as a separate agent outside proof development.
I received the fixed claim, the research objective and the review scope, without drafts, development discussions or proposer defenses.
I reconstructed the argument and reported my initial findings before reading the earlier independent findings on its inputs.
I checked the final clarification identifying the annihilator by dualizing an inclusion, the interpretation used in my initial review.
I find the entire [statement](../../claims/Yin_C_A0437_v1.md#statement) proved by the [argument](../../claims/Yin_C_A0437_v1.md#argument).

### The two actions and the coefficients

For a finite orbit, deleting the leaves of its finite spanning tree equivariantly until one vertex or one edge remains gives a fixed vertex in the absence of inversions.
An element of finite order therefore fixes a pair and is trivial.
Each stabilizer acts freely without inversions on the other tree, and stabilizers on the same tree are commensurable because spheres are finite.
For an edge its stabilizer is the intersection at the ends.
I checked the ring assertions of [C436](../../claims/Yin_C_A0436_v1.md#the-two-rings-as-modules) against [R378](Yin_R_A0378_v1.md#two-factors).
The [graph ring argument of C407](../../claims/Yin_C_A0407_v1.md#the-graph-ring-before-adjoining-the-other-denominators) works for the componentwise action alone, taking the ambient group equal to \(K\).
In particular \(D\) is a division ring and \(A\) is hereditary on both sides.
Subdivision is unnecessary here and would only add stabilizers contained in original vertex groups.
For right modules the isomorphism \(A=R\otimes_{\mathbb CH_c}D_{H_c}\) computes tensor and Tor by restriction, since free \(R\)-resolutions stay free there.
The same applies to \(B\) at each \(V_z\).

I checked the [category argument of C436](../../claims/Yin_C_A0436_v1.md#finite-presentation-inside-an-induced-module) in the right convention.
The image of a map between objects satisfying (1) has zero tensor as a quotient and zero first Tor as a submodule by heredity.
The exact sequences give the other closure assertions.
The intersection of such a subobject with a finite partial sum of simples satisfies (1) by projection to the complement.
The finiteness observation of C436 applies to this intersection inside the finitely presented partial sum.
It thus splits there and is a sum of simples in the finite category.
The intersections exhaust the subobject, and any nonzero intersection of a simple with a sum is detected in a finite subsum.
This justifies both maximal independent families and the asserted splitting, even for infinite sums.

On restriction to a stabilizer \(J\), the sum over its orbit of a vertex \(z\) is induced from the coefficient restricted to \(J\cap V_z\), as seen by transporting the fiber along coset representatives.
For a second-tree stabilizer both indices are finite, so the restriction and induction results of C436 apply summand by summand.
For \(J=H_c\) the intersection is trivial, giving freeness.
At a white vertex take one such induced source for each orbit of black neighbors under its stabilizer.
The image of the sum is exactly the sum of neighboring images.
For finite input each induced coefficient is finite, and the finitely many black orbit representatives have only finitely many neighbors.
This proves the required finiteness of the white assignment.

### Comparing the two tests for injectivity

I checked [C435](../../claims/Yin_C_A0435_v1.md#statement) with [R377](Yin_R_A0377_v1.md#intrinsic-edges).
The intrinsic spaces and \(\nu_J\) use the free action of each second-tree stabilizer or its finite-index subgroup on \(\mathcal X\).
Every exact sequence of the finite semisimple coefficients splits, so split additivity gives modularity of \(\nu_J\) on their subobjects.
It is strictly increasing by positivity on nonzero quotients.
The rank tests of C435 use the other free action, that of \(H_c\) on the colored tree \(\mathcal T\), and allow arbitrary coefficient dimensions and infinitely many orbits.

For (6), supermodularity and modularity force both the sum and the intersection of two maximizers to attain the maximum.
A maximizer of largest size thus contains every other one.
The maximum of finitely many affine functions has the indicated slope off finitely many breakpoints.
The zero object supplies the constant zero, and each other slope is negative.
For increasing \(f\) integration gives precisely \(f\) of the whole object, including when that object is zero.

For (7), finite total dimension gives finitely many nonzero \(H_c\)-orbits on the black side and local finiteness gives the same on the white side.
Basis vectors at these black representatives involve only finitely many simple summands after transport to representatives modulo \(K\).
The resulting finite assignment and its neighboring images contain the transported spaces at every pair.
For a fixed \(z\), only finitely many \(V_z\)-orbits of \(b\) contribute, since these correspond to orbits of pairs under \(K\).
This remains true after finite-index restriction.
The intersection function is increasing and supermodular by the dimension formula for the sum of the two intersections.
Its range and that of the size are bounded sets of integers.

For \(J\) normal of finite index in \(V_z\), transport preserves both functions and hence fixes their greatest maximizer.
This invariant object satisfies (1) over \(V_z\) by reflection, and a finite presentation ascends by giving the action of coset representatives on a finite generating set.
On the descended objects both functions scale on restriction by \([V_z:J]\).
For the intersection sum this uses freeness on \(b\), and for the size it uses C435 (2).
The maximum over \(J\) is therefore attained on a descended object, and comparison in both directions identifies the greatest maximizers.
For arbitrary finite index use the same normal core inside both groups.

On an incidence with common stabilizer \(J\), write \(a=C_{xy}\) and \(P,P'\) for the two maximizers there.
The isomorphism \(P/(P\cap a^{-1}P')\simeq(P'+aP)/P'\) equates the size changes.
For each \(b\) the induced map from the lost intersection quotient into the gained one is injective because its kernel before passage to the quotient is exactly \(U_{b,y}\cap P\cap a^{-1}P'\).
Summing over the same \(J\)-orbits gives the required inequality for \(f\).
Neither objective can improve, so both new objects maximize and \(aP\subseteq P'\).
For the maximizing black and white assignments \(P_s,Q_s\) at the full stabilizers this gives \(\partial P_s\subseteq Q_s\).
Hence \(\nu(Q_s)\ge\nu(\partial P_s)\ge\lambda\nu(P_s)\).
Integration gives (7), since counting the pair orbits first at \(z\) and first at \(c\) gives the same dimension sum.

At \(\lambda=1\) this gives injectivity over \(D_{H_c}\), hence over \(A\).
At \(1+\epsilon\) it gives strict expansion for every nonzero assignment of finite ordinary dimension, so C435 (3) also gives the natural injection of the cokernel.
Freeness over \(\mathbb CH_c\) gives the injection before extension and zero first Tor for \(F_0\).
The Tor sequence then identifies the first Tor of \(M\) with the zero kernel of \(C_A\).
Conversely the intrinsic vertex spaces at \(c\) of a finite \(S\) map into those of \(\partial S\) by functoriality on the common finite-index subgroup.
Their sums are split free over \(\mathbb CH_c\), by choosing complements at orbit representatives.
In (8) both orders of counting give the dimension sum on orbits of pairs, finite by C435 (2), and the same holds for \(\partial S\).
Extended injectivity on each of these finite free inputs bounds its dimension by the corresponding target dimension.
Summation proves necessity.

### The dual of the incidence map

For finite assignments induction and extension preserve finite presentations.
Extending a projective resolution first to \(B\) gives an acyclic complex by (1), the restriction formula and heredity of \(\mathbb CV\).
It splits from degree zero upwards, so further extension to \(D\) is acyclic.
The same final complex computed through \(A\) starts with a resolution over \(A\) by freeness over \(\mathbb CH\).
This gives both vanishings over \(A\) with \(D\).
Kernels and cokernels remain finitely presented with these vanishings by the hereditary argument.
Maps into \(A\) vanish by adjunction into \(D\) and the embedding of \(A\).
Transposing a finite projective resolution of length one thus gives another such resolution invertible over \(D\), using the linear anti-involution preserving both rings.
Evaluation on finite projectives gives biduality and the Ext sequence gives exactness.
Consequently failure of surjectivity is detected by failure of injectivity of the dual.

For \(J\le G=V_z\) of finite index let \(\pi_J\) keep the coefficients on \(J\).
For representatives \(a\) of \(G/J\) the two identities
\[
        q=\sum_a a\,\pi_J(a^{-1}q)
          =\sum_a\pi_J(qa)\,a^{-1}\qquad(q\in\mathbb CG)
\]
follow by partitioning the group basis into cosets on the two sides.
On free terms the first identity recovers a functional from the transferred projected functionals, and the second recovers its values from the translates of the input.
Thus projection identifies the restricted dual, and the transfer \(s\otimes r\mapsto\sum_a sa\otimes a^{-1}r\) and the balancing quotient transpose to one another with no index factor.
The identifications pass to projective summands and to degree one on the resolutions.
The middle coefficient map transposes over the common edge group.
Induction preserves the resolutions by freeness, and extension to \(A\) preserves the induced resolutions and their duals by freeness on restriction to \(H\).
Summing the reversed edge maps therefore computes the dual of \(C_A\).
For finite assignments and surjective \(C_A\) apply (3) to the whole \(W^\vee\) as input on the reversed coloring.
Its boundary lies in \(E^\vee\), and C435 preserves the two weights under duality, giving the asserted necessary inequality for surjectivity.

### Support and generators

Under (4) the preimage \(U\) is an extension of \(Z\) by \(F_1\).
The assumption at the one group \(V\) transfers to every \(V_v\) by restriction to the intersection and reflection.
Projecting away from a ball gives (1) for the kernel, and induction from edge stabilizers gives (1) for the sum in (9).
Both split inside the indicated semisimple modules, so choices at representatives can be transported.
Finite support gives generation in (10) by induction on the radius.

In a finite relation an absorbed term lies in the summand being factored out in (9).
For distinct centers use the first step toward the smaller ball, and for coincident centers the radii differ by at least two by parity.
The receiving class therefore stays nonzero.
After absorption select a ball maximizing \(d(o,v)+r\).
If another occupied ball covered an outer vertex in the forward direction, equality in the distance chain would put both centers on its path from the root, with radii equal to their distances to that vertex.
One ball would then have been absorbed.
The selected term must vanish at every such vertex.
For radius zero it vanishes, and for positive radius the remaining outer vertices lie toward the parent.
Interior white vertices have distance at most \(r-2\), so all remaining support lies in the parent ball of radius \(r-1\).
At the root any neighbor suffices, including when no outer vertex exists.
This contradicts the nonzero class and proves independence, also for trees with leaves.

At radius one \(E'_y\) is a kernel after projection by the neighboring \(U_x\).
The image of a complement maps isomorphically to its image modulo those spaces.
It can be included in the radius-one complement together with a lift of \(\Delta_y\).
Quotienting by \(C(F_1)\) removes those image summands and imposes just the relations from \(E'\) on the radius-zero sum, giving (11) equivariantly.
Every induced simple at the remaining centers is nonzero and free over \(\mathbb CH\), hence survives extension to \(A\).
Finite generation there allows only finitely many such summands, counting multiplicity.

Lift a finite set of generators of the extended first quotient to finite sums of elementary tensors.
Their coefficient supports give \(F_*\).
For each finite \(F\supseteq F_*\), right exactness supplies preimages modulo \(F_*\) for generators of the extension of \(F/F_*\), with finite black support contained in some \(T\subseteq E'\).
The restriction to \(F+\partial T\) preserves these equalities because the coefficient inclusions split equivariantly after choosing splittings at representatives.

Write \(B_S=(\partial S+F)/F\) and maximize \(\nu(S)-\nu(B_S)\) in \(T\).
For \(S\subseteq P\subseteq T\) the boundary of \(P/S\) in the quotient is \(B_P/B_S\).
Maximality therefore gives (3) for the quotient map.
If the extended map from \(S\) to \(B_S\) failed to be onto, the reversed map would give \(N\subseteq B_S^\vee\) with boundary \(I\subseteq S^\vee\) of strictly smaller weight.
The annihilator \(I^\perp=\ker(S\to I^\vee)\) maps incidence by incidence into \(N^\perp\), by dualizing the inclusions on the common stabilizer.
Thus replacing \(S\) by \(I^\perp\) loses \(\nu(I)\) on the source and at least \(\nu(N)\) on the boundary modulo \(F\), contradicting maximality.

The chosen preimages map to zero modulo \(\partial S+F\), so injectivity on the quotient puts them in the extension of \(S\).
Their images cover \(F/F_*\) after extension, and the surjectivity just proved covers the quotient by that subassignment.
This gives the surjection onto the extension of \((\partial S+F)/F_*\).
Its necessary weight inequality bounds \(\nu(F)-\nu(F_*)\) by the maximum difference.
For \(u=\nu(S)\) and \(b=\nu(F)\), the difference is at most \(\min(u,b-\epsilon u)\) by (4) on \(S\subseteq E'\subseteq E\).
Splitting at \(u=b/(1+\epsilon)\) proves (12), also when \(F_*=0\).
Infinitely many simple summands at representatives would give arbitrarily large finite weights by adding them to \(F_*\) in a complement.
This proves finite generation over \(R\).

### Sources and limits

I found the sources adequate for the uses above.
I reused R377 for the free group inputs and R378 for the graph rings, finite-index expansions and the application of Schofield, arXiv v1, Theorem 2.4 to the finite category.
The finite length concerns objects satisfying both vanishings in that category.
I did not re-audit the underlying external proofs.
No argument uses flatness of arbitrary scalar extensions, a length formula over \(A\) or an exchange of the two trees.
The generator argument needs one positive \(\epsilon\) valid for every finite black subassignment and both conditions on \(Z\).
This finding neither verifies them for another proposed presentation nor settles [A0001](../../tasks/Yin_T_A0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Neighboring maps](#neighboring-maps) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Neighboring maps](#neighboring-maps) | [Statement](../../claims/Yin_C_A0437_v1.md#statement) | All assumptions, (1)–(5), the finite surjectivity bound and finite generation for every stated submodule, including infinite assignments. |
| [Neighboring maps](#neighboring-maps) | [Argument](../../claims/Yin_C_A0437_v1.md#argument) | Whole proof, both rank implications, scalar extensions, transpose, support decomposition, extremal subassignments and (6)–(12). |
| [Neighboring maps](#neighboring-maps) | [C435 v1](../../claims/Yin_C_A0435_v1.md#statement) | Intrinsic spaces, finite-index maps, weight and duality, and both tests in (3) for arbitrary dimensions and orbits. |
| [Neighboring maps](#neighboring-maps) | [C436 v1 rings](../../claims/Yin_C_A0436_v1.md#the-two-rings-as-modules) | The two directions without an exchanging group, (2), hereditary rings and tensor and Tor on the right. |
| [Neighboring maps](#neighboring-maps) | [C436 v1 coefficients](../../claims/Yin_C_A0436_v1.md#finite-presentation-inside-an-induced-module) | Vanishings (4), finite length, finite-index transfer, induced modules and splitting inside arbitrary sums of simples. |
