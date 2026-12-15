---
author: Yin
---

# Independent review of the finite presentations with a central Prüfer subgroup

## Finding

At 2026-12-15T22:35 UTC I concluded that the [C697 v1 candidate](../../claims/Yin_C_A0697_v1.md#decision-initial) at Git blob `12e8967533bba42bca12f47281384bd0e67b26d7` proves its entire [statement](../../claims/Yin_C_A0697_v1.md#statement).
I acted for Yin in a separate isolated agent context with no role in the development or repair of the argument.
I received the fixed input, scope and references to the contracts without development discussions, author defenses or prior verdicts.
I formed and reported my initial findings from the mathematics and relevant sources before consulting earlier independent findings.
I then compared the unchanged inputs with the findings below and checked all changes of hypotheses and constructions directly.

The finite presentations are uniform for the starting groups \(Q_i\) and their covers \(J_i\).
The assertion about the quotient by the entire central line is residual finiteness.
The determinant conclusions include every indicated finite expression in the starting groups and an arbitrary sofic direct factor added last.
The evaluation and stable finiteness conclusions apply before this last operation.
These are positive instances under [A0007 v4](../../tasks/Yin_T_A0007_v4.md#upgraded-question) and [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question).
This review assesses neither Task for completion.

### The group and the finite relations

In the pruned list every nonzero residual has a coefficient one at a test site away from the identity.
It can replace that basis vector while keeping the entire identity site and \(j\), and \(a\) can then replace any one of the \(a_\alpha\).
This gives a direct summand separately for each edge, also for a singleton list and with \(j\) used just once for \(z=j\).
All the entries in these changes of basis lie on the clique \(C_*\).
For \(g^{-1}g'=c^{-1}c'\) the two sites belong to \(gc^{-1}C\), so translating the clique relations covers every adjacent pair.

Composing (2) for \((v,\ell)\) after \((v',\ell')\) gives the row action for \(\ell\ell'\) and the last-coordinate correction \(-u(\ell\ell')^{-1}(v+\ell v')\).
In the order of factors used here the last coordinate in the Heisenberg convention is \(z+uv\), giving the positive sign in (3).
The opposite scalings of row and column in (4) preserve their pairing.
Every original loop acts by an \(R\)-linear automorphism on its edge and fixes \(Rj\), so it respects both actions.
In (5) the first row and second column commute with each other and with the third pair.
Their coordinates are independent of those of the third pair even when \(y=j\).
The third pair generates the full last star entry by (3), and scaling the first row alone commutes with the action of \(t\).
Thus these are injective incidences and every edge contains and fixes the central line.
Successive HNN normal forms embed the vertex and detect every reduced word with a loop, since a reduced intervening word with earlier loop letters lies outside the vertex.
Both central quotients are obtained by dividing the vertex and incidences by the same subgroup.
In particular \(Z(j)\) has exact order two in \(Q(e)\).

In the group defined by the finite list the two relations with \(t\) give compatible representatives at successive denominators.
A common denominator gives the additive and commuting relations separately for rows on each clique and for all columns.
The action of \(s_y\) on the first row extends to all dyadic entries by commutation with \(t\), and applying it to the half entry proves the inverse formula without extracting roots.
For any two integer exponents \(p,q\) in the mixed commutation take \(m=-q\) and \(a=p+q\) in the conjugations preceding (7).
Integer powers, the signed permutations in \(L\) and translations therefore give (7) for every basis position.

The transvection \(I+E_{ik}\) sends the row at \(i\) to its difference with the row at \(k\) and the column at \(k\) to the sum of those columns.
The two subgroups \(N_i,N_k\) commute, so (8) puts the common commutator in their intersection and hence in both centers.
It commutes also with the remaining subgroup.
Separate additivity follows, making the commutator independent of the index and giving
\[
 C_i(2^{-m},2^{-l})=C_i(2^{-m-l},2^{-l})^{2^l}=C_i(2^{-m-l},1).
\]
Thus all matching commutators have value \(Z(rb y)\).
Choosing an index different from the index of a given neighboring row makes both entries defining \(Z\) commute with that row.
The column commutations then give all required last-coordinate commutations within cliques.
The pairing is invariant under \(L\) and \(t\), and reversing the commutator for column conjugation gives the subtraction in (2).
This proves all relations needed for the map from the vertex.
Powers of \(t\) supply every denominator of the edge generators, and their matching commutators supply the last coordinates.
Consequently the finite prescriptions give the full loop relations and the two maps fix every generator in either composite.
Centrality makes the single squared commutator relation exactly the quotient by \(Z(2\mathbb Zj)\).

### Word tests and separating finite images

The star is adjacent to every other site, so taking the central quotient changes only its last entry.
For a trivial acting translation, graph support followed by the four module tests on the clique decides the original incidences.
For (5) the third pair supplies any residual last star value after the rows and columns in (9) have been matched.
The first two factors add no other last value.
Thus (9) together with the acting and support tests is necessary and sufficient on both sides, independently of the lift.
Each successful pinch fixes the column, linear and scaling entries and deletes two loop letters.

There are linearly many vertex products and pinches, and each pinch adds at most a machine-dependent constant number of syllables.
An acting translation word has length at most \(N\), so repeated prefixing gives labels of quadratic length.
The acting coordinates come from products of sublists of the input.
Each column contribution uses a prefix matrix of linear bit length and a power of two with exponent of absolute value at most \(N\).
Summing at most \(N\) such terms uses linear bit length with a common dyadic denominator.
In a graph update the only variable scalar product in the last entry pairs a row with an acting column.
Using the maximum common denominator exponent, both that exponent and the bit length at this denominator grow by at most \(O_e(N+1)\) per multiplication, join or pinch.
The resulting quadratic bound permits the divisibility test at the star and the scans of C586 with a common polynomial exponent and computable constants after preparation.

A finite quotient of \(\Lambda\) retaining equality and comparison of each tested difference with \(C^{-1}C\) preserves the reduced lists and the necessary clique tests.
Identified sites respect the graph relations because their images are abelian.
In (10) the additive module on shuffle classes remains free over \(\mathbb Z/b\mathbb Z\) after deleting the forbidden classes.
The order of occurrences at each site fixes the variable choices for a given top monomial.
For a reduced word no representative admits a forbidden join.
The selected coefficient is the reduction of one fixed nonzero dyadic product, so taking \(b\) odd and larger than its absolute numerator suffices even for composite \(b\).
Deletion outside a clique intertwines the two retractions, so detection of \(x\rho(x)^{-1}\) excludes every image from that clique.
All reduced acting coordinates are recorded separately and the chosen cyclic order respects both scalings.

On a clique degree one reads precisely the retained entries.
For an incident summand \(E\) in the finite graph module \(D_n\) one has
\[
 E\cap bD_n=bE,\qquad E\cap(bD_n+Rj)=bE+Rj.
\]
The second equality uses \(Rj\subseteq E\) and applies only to the last entry when the star center is deleted.
These kernels are invariant in both directions, and a nonzero complementary coordinate survives sufficiently large odd moduli.
For the auxiliary edges the independent first row is multiplied by a unit modulo \(b\) and the other coordinates are unchanged.
This gives the required edge isomorphisms and preserves the exclusions in both graphs.
For the resulting finite vertex group the restricted loop translations match entire source and target orbits on the visited paths.
The remaining free orbits have equal sizes and counts, so the equivariant completions preserve all paths and the faithful vertex action.
This proves both residual finiteness assertions and gives order \(b\) on the image of \(Z(j)\) in the cover.

### Traces and the obstruction

One finite factor kills the whole line and eventually detects any fixed element outside it.
The other realizes its cyclic reduction of order \(b_n=2^{2n}+1\), so the joint image has exactly the central characters used in C696.
For \(r/2=a/2^d\), the residue representative \(a(1-b_n)/2^d\) yields complete periods in the average over \(0\le k<2^n\) once \(n\ge d\), up to a phase error at most \(2\pi |a|2^n/(2^d b_n)\).
The limit is one exactly on \(2\mathbb Z\), and translation on central cosets gives trace zero off the line eventually.
These finite-image monomial representations pull back to the free group on the marking.
Section defects have trace tending to one and squared normalized Hilbert–Schmidt distance tending to zero.
The resulting representation in the tracial ultrapower has the regular trace, hence generates a copy of the group von Neumann algebra by the trace representation.
This applies to the countable groups here without any condition on conjugacy classes.

All the elements compared in C696 (8)–(9) lie in the same integral clique module.
Each smaller Kazhdan image is conjugated onto the required smaller image, including the group for \(2a_\alpha\) after a doubling.
The inclusions and conjugations of C556 therefore compare their central exponents in the common larger image on one subsequence.
The detected involution has exponent one with probability tending to one.
Testing \(p_\alpha<M\) at the inverse doubling permutation gives the comparison \(p_\alpha\le M\) at the starting vertex up to vanishing error for the preserved positive threshold \(M\).
Uniform measure excludes the positive ties.
The shear preserving \(z\) then excludes a larger exponent for \(z\) than for \(a\), since that would force an equal positive exponent for \(a+z\) and \(z\).
Starting with \(j\) gives the strict maximum needed for the subset sums.
The translated residual identities consequently give the pattern transition on a fraction tending to one.
The cross commutations and the quotient approximation of \(H_r\) follow by restriction of the same model, as required by C585.

The separate automorphism doubling both row and last entries respects (2), (4) and the auxiliary third pair with column fixed.
It commutes with every edge map and has the simultaneous halving inverse on the cover.
The \(k\)-fold induced epimorphism has kernel \(Z(2^{1-k}\mathbb Zj)/Z(2\mathbb Zj)\).
In the nonhalting case every map to a sofic group factors successively through these epimorphisms.
Their kernels exhaust the central Prüfer subgroup, while the residually finite full-line quotient separates every element outside it.

### The sofic case

With an exact coloring, retain its finite action jointly with the separating quotients of \(\Lambda\).
For \(P_0\) the last star quotient is unchanged in these approximants.
The same graph support tests preserve every fixed reduced table eventually.
In the kernel of projection onto \(\Lambda_n\), the subgroup \(\Lambda_0\) fixes all sites.
An expanded pinch with representatives \(c,c'\) requires \(c^{-1}vc'\) in the original edge and hence \(c=c'\) by projection.
This gives precisely the translated incidences, also after the central quotient.

With inverse pullback on the color functions the map \(P\) kills each residual and sends \(j\) to \((0,\mathbf 1)\).
The disjoint pattern indicators give the supported doublings even for empty individual supports, and the shear at \(j\) preserves its image.
Thus \(m'P\theta_f=mP\) on the entire indicated summand for \(m'=mM_f^{-1}\).
One lattice suffices for every required multiplication and both sides of each tested pinch because the acting columns are integral at this stage.
The first map retains all rows, and the second applies the same additive map to every slot, so both intertwine (2) and kill \(Z(2\mathbb Zj)\).
The common modulus handles the integral action and inverse matrices in all the finite images.
The two kernel equalities above hold before restricting to the lattice.
After restriction the forward domain contains exactly those lattice edge entries with lattice image, and its image supplies the reverse domain.
The second component agrees across the step and detects each remaining nontrivial pure last star class because \(X\ne\varnothing\).
Deletion of this coordinate cannot remove a clique exclusion since it belongs to every edge.
The complement and acting-coordinate tests therefore exclude both orientations of every unwanted pinch.

In the product of the state images a forward pinch starting at \(m'\) reads the inverse step to \(m\), uses the \(m\)-factor and returns to \(m'\) with its prescribed image.
The opposite orientation uses the inverse isomorphism.
No reduced reading acquires an indexed pinch, including for a stationary step.
The finite path construction then detects every nonidentity reading together.
The right Følner condition controls the finitely many partial products, and completing the partial bijections leaves good fibers unchanged.
This proves soficity of the kernel, then of its finite extension by the section argument of C555 and of \(P_0\) by finite tables.

The enlarged edge groups intersect the old vertex in exactly the old edge groups, giving the injection into \(P_R\).
Applying \(\beta^{-l}\) clears all column denominators in a finite word while preserving the dyadic rows and last entries.
The copies \(\beta^l(P_0)\) are increasing, so one contains each finite table.
In the unrestricted product the shift sends the coordinate function \(k\mapsto\beta^{-k}(g)\) to the one for \(\beta(g)\).
Evaluation at zero and the shift exponent give injectivity, establishing the cyclic extension step.

The auxiliary edge quotient has a normal series with abelian factors given by the last star subgroup, the remaining row and column coordinates and the infinite cyclic scaling.
For the [Følner condition](../../literature/pdf/CD11.pdf#page=2), finite tests in each dyadic additive factor lie in a cyclic lattice and those in the last star quotient lie in a finite subgroup.
Intervals, products and finite subgroups thus suffice on the factors.
In an extension choose a finite Følner set \(F\) in the quotient and lifts \(s(x)\) for its points.
For each tested \(g\) and internal step \(x\mapsto\bar g x\), use \(s(\bar g x)^{-1}g s(x)\) among the finitely many test elements in the kernel.
Taking the same kernel Følner set in each lifted fiber bounds the lost proportion by the sum of the two losses.
This verifies amenability at each step of the series.

In the line of copies the relation identifies \(a\) at \(l+1\) with \(\theta(a)\) at \(l\) by conjugating the defining relation by \(s^l\).
Shifting the line and including the copy at zero give the inverse presentations.
Finite intervals embed by amalgam normal form and remain sofic by the amenable amalgamation theorem.
Their increasing union and the cyclic extension are sofic.
Each subsequent incidence still embeds, so all auxiliary letters can be restored.
In the halting case the identity map now detects the involution and the common kernel is trivial.

### Selection and source limits

The flag and word algorithms are total at the indicated stages without any halting oracle.
Each eligible product and finite lamp configuration has a terminating word test recursively.
For a fixed matrix the rational upper polynomials of C466 decrease on its common Gram interval and vanish at zero.
Monotone convergence on their differences from the initial majorant yields twice the omitted-zero logarithm with the sum trace, even at \(-\infty\).
A negative value has a finite rational witness.
All such tests and flags can therefore be dovetailed over the entire family before evaluating the simultaneous program at its own code.

Acceptance there would force every encoded machine to halt, excluding flags and making every leaf sofic.
Products preserve the finite permutation tests, C587 handles finite cyclic lamps, and sufficiently large cyclic reductions preserve all tested differences for infinite lamps.
A trivial cyclic lamp leaves the group unchanged.
The sofic determinant theorem then contradicts acceptance.
Thus there are no flags or violations, and halting of the encoded machine is exactly halting of the original one.
Together with the two implications above this proves the three-way equivalence and supplies the single example by any machine looping forever.
For the final sofic factor C559 uses the finitely many labels of each matrix, a common norm majorant and division by the permutation degree alone before taking each fixed polynomial limit.
For each earlier expression and prime \(p\) the list includes its wreath product with a cyclic lamp of order greater than one and prime to \(p\).
C587 therefore gives both evaluations, equivalence of vanishing and stable finiteness in positive characteristic.
The characteristic-zero comparison in the [accepted C696 decision](../../claims/Yin_C_A0696_v1.md#decision-reviewed-hyperlinear-family) uses C590, since finitely many coefficients generate a field embeddable in \(\mathbb C\) and the regular representation lies in a finite matrix von Neumann algebra.

I checked the cited original passages of AM15 and ES10 at statement level and accept them for arbitrary site groups on a simple graph and for the countable sofic groups with amenable amalgams used here, respectively.
I checked the presentation in FV01 (26), the comparison in Thom's Remark 3.5, the countable-group statements in Ozawa and Pestov and the convention and kernel calculation in Collins and Dykema.
The latter uses \(t^{-1}ht=\theta(h)\), corresponding to \(s=t^{-1}\) here.
Its Corollary 3.6 assumes monotileable amenability and its left endpoint index is corrected in the cited source unit.
The proof of C697 uses ES10 for the amalgams and needs only ordinary amenability.
I used the recorded DW13 normal forms and the upstream inspections for the fixed coloring, Kazhdan, determinant and evaluation results at their recorded depths.
I checked the reviewed candidate hashes after reconstructing the initial decision selections, except for C555, C558 and C559 where I compared the invoked passages directly with the reviewed blobs.
I found no outstanding mathematical or attribution gap for these uses.
I did not re-audit the complete external proofs, run the machine construction or assess priority.
The proof yields no universal determinant implication for hyperlinear groups and no detecting map for the earlier dyadic examples.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0697_v1.md#decision-initial) | Initial decision of 2026-12-15T22:25 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0697_v1.md#statement) | Uniform presentations and algorithms, all C696 clauses on the new groups, evaluations and stable finiteness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0697_v1.md#argument) | Whole proof through (1)–(10), including both central quotients, finite separation, traces, detection, the sofic case and the final selection. |
| [Finding](#finding) | [Finite presentation](../../claims/Yin_C_A0697_v1.md#a-finite-presentation) | All four types of finite relations, dyadic commutators, action, inverse maps and the final relation. |
| [Finding](#finding) | [Selected groups](../../claims/Yin_C_A0697_v1.md#the-selected-groups) | Simultaneous construction, three-way equivalence, all operations, extra factor and modular conclusions. |
| [Finding](#finding) | [C696](../../claims/Yin_C_A0696_v1.md#statement) | All clauses, with the original [argument](../../claims/Yin_C_A0696_v1.md#argument), including the edge modules, characters, order comparisons, coloring states and diagonal argument as in [R647](Yin_R_A0647_v1.md#finding). |
| [Finding](#finding) | [C585](../../claims/Yin_C_A0585_v1.md#conclusions) | Fixed presented group, word bound, residual finiteness and both coloring implications as in [R531](Yin_R_A0531_v1.md#finding). |
| [Finding](#finding) | [C586](../../claims/Yin_C_A0586_v1.md#the-patterns-and-the-sites) | Clique, vertex convention, starting presentations, normal forms and word estimates as in [R532](Yin_R_A0532_v1.md#finding). |
| [Finding](#finding) | [C558](../../claims/Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) | Presentation of the linear group as in [R502](Yin_R_A0502_v1.md#finding) and [FV01, (26)](../../literature/pdf/FV01.pdf#page=30). |
| [Finding](#finding) | [AM15](../../literature/pdf/AM15--arxiv-v3.pdf#page=7) | ArXiv v3, pp. 7–8, Section 2.2, Theorem 2.2 and full subgroups in Section 3. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) | DW13 v3, pp. 22–25, amalgam and HNN normal forms and vertex injections. |
| [Finding](#finding) | [C588](../../claims/Yin_C_A0588_v1.md#a-finite-algebra-for-the-graph-product) | Algebra, first kernel and translated edge tests as in [R534](Yin_R_A0534_v1.md#finding), with composite moduli and star changes checked here. |
| [Finding](#finding) | [C577](../../claims/Yin_C_A0577_v1.md#the-permutation-model) | Indexed steps, equivariant completion on finite paths and good fibers as in [R522](Yin_R_A0522_v1.md#finding). |
| [Finding](#finding) | [C556](../../claims/Yin_C_A0556_v1.md#statement) | Fixed orders, sums, powers, nested exponents and conjugations as in [R500](Yin_R_A0500_v1.md#finding). |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates) | Finite-rank Kazhdan groups and [triangular actions](../../claims/Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter) as in [R501](Yin_R_A0501_v1.md#finding). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Shift and [finite extension](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) arguments as in [R499](Yin_R_A0499_v1.md#finding). |
| [Finding](#finding) | [ES10](../../literature/pdf/ES10--arxiv-v2.pdf#page=2) | ArXiv v2, pp. 1–2, Theorem 1 on arbitrary amenable amalgams. |
| [Finding](#finding) | [CD11](../literature/CD11/Yin_U001.md#kernel-mechanism-and-limits) | [Printed pp. 102–103](../../literature/pdf/CD11.pdf#page=2) and [Corollary 3.6, p. 114](../../literature/pdf/CD11.pdf#page=14), Følner convention and comparison with the kernel argument. |
| [Finding](#finding) | [Thom](../../literature/pdf/Tho10.pdf#page=11) | Printed pp. 204–205, Lemma 3.4 and Remark 3.5 as a central quotient comparison. |
| [Finding](#finding) | [Ozawa](../../literature/pdf/Oza04.pdf#page=23) | Proposition 7.1, pp. 23–24, regular trace and the generated algebra for a countable group. |
| [Finding](#finding) | [Pestov](../../literature/pdf/Pes08.pdf#page=20) | Theorem 8.5, p. 20, countable-group equivalence. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Rational upper tests including zero as in [R410](Yin_R_A0410_v1.md#finding). |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 at the omitted-zero and sum-trace convention as checked in [R647](Yin_R_A0647_v1.md#finding). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product with any sofic group as in [R503](Yin_R_A0503_v1.md#finding). |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | [Finite cyclic construction](../../claims/Yin_C_A0587_v1.md#finite-cyclic-coordinates), both evaluations and positive characteristic as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C590](../../claims/Yin_C_A0590_v1.md#evaluation-at-every-prime) | Characteristic-zero extension as in [R536](Yin_R_A0536_v1.md#evaluations-and-inspection-limits). |
