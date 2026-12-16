---
author: Yin
---

# Independent review of integral ranks on the torsion-free hyperlinear family

## Finding

At 2026-12-15T23:09 UTC I concluded that the [C702 v1 candidate](../../claims/Yin_C_A0702_v1.md#decision-initial) at Git blob `b02d97afb5589f3e0b9ac01852799b5af84891b5` establishes its entire [statement](../../claims/Yin_C_A0702_v1.md#statement).
I reviewed the complete argument for Yin in a separate isolated agent context and took no part in development or repair.
I received the fixed input, the scope and the two contract references without development dialogue, author defenses or previous findings on the proof.
I formed and reported my initial mathematical findings before consulting the upstream project reviews.
I then compared the inputs and interfaces with the independent findings identified below and checked the attribution for the finite amalgam step.

Before selecting indices, the proof gives integral ranks for \(K(e)\times T\) at each unflagged machine.
The mixed rank assertion concerns the selected groups, including repetitions, with the finite table condition on the extra factor.
The determinant conclusion permits an arbitrary sofic extra factor.
These are positive instances within [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) and [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract).
Neither universal question is resolved, and this finding does not assess Task completion.

### Coefficients and the kernel presentation

For an \(m\)-by-\(n\) matrix the partial isometry in its polar decomposition identifies the complement of the kernel with the range projection, so rank plus nullity equals \(n\).
A cyclic subgroup of finite order \(q>1\) would give a scalar averaging projection of trace \(1/q\).
Hence integral ranks give torsion-freeness and the division criterion applies.
I checked [Lück and Linnell, arXiv v3, pp. 9–10, Definition 2.2 and Theorem 2.3(3)](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) with \(F=\mathbb C\).
The algebraic kernel is the summand cut out by the kernel projection.
Transposing the matrix indices and inverting group labels transports right action to left action with the same sum trace.
This also transports the actual affiliated division closure.
Subgroup inclusion repeats the regular action on right cosets, preserving supports and reflecting invertibility.
Minimality gives inclusion of the subgroup division closure, and adjoint stability follows by taking adjoints of the inversions.
This division ring is regular and rank closed since every nonzero difference has rank one.

For a fixed projection of size \(n\), the possible traces of trial projections in this ring are \(0,\ldots,n\), by elimination over the division ring.
Away from finitely many crossings the optimizer is unique and constant on a neighborhood.
If (1) holds, every such neighborhood contains a parameter where the optimizer is over \(M_C\), hence its entries belong to \(E_A(C)\).
Uniqueness in the larger class gives the agreement required by C382 v9.
Conversely that agreement puts the projection over \(M_C\) since its entries are bounded.
For an increasing sequence of overgroups with union \(A\), the union of their actual division closures is a division ring containing \(\mathbb C A\) and contained in \(\mathscr D_A\).
Thus the finitely many entries of each optimizer occur at a common stage.
Excluding the countable union of exceptional sets for this input lets one use uniqueness there.
The finite-index and amenable quotient cases of C417 (6) use respectively the normal core and the given normal kernel, reducing in each case to equality on the kernel itself.
Full equality yields the smaller intrinsic ring by C417 (3) at integral ranks.
Once the vertices have integral ranks, the graph criterion only needs agreement with the intersection rings and transport of those rings at every edge.

The original and auxiliary loops preserve \(z^2\), and imposing commutation with \(\Theta\) gives precisely the old relations with the extra central identification.
The loop \(x\) centralizes the whole second factor.
The three projected finite groups are independent because the identifying relation dies in all three.
The vertex surjects onto their product.
Each loop dies there and commutes with the representatives of the second linear image, and each original loop also commutes with representatives of the first linear image.
Moving representatives through the word therefore gives exactly the generators asserted in (2)–(3).
For either orientation of a pinch the projection of \(c^{-1}v c'\) to the omitted coordinates must vanish.
This forces the chosen representatives to be identical and leaves exactly the stated edge intersection with the kernel.
Normal form proves injectivity and rules out any further relations.
Conjugation by each representative preserves the kernel vertex and transports the whole incidence condition.
Adding \(Y\) to each vertex and edge with identity edge maps on \(Y\) imposes just the extra commutations with all letters.

### Integral ranks on the vertex products

In site coordinates before the column factor, the kernel of \((c,c')\mapsto c+2c'\) on \(R\oplus\mathbb Z\) consists of \((2k,-k)\) for \(k\in\mathbb Z\).
The star commutes with every other site.
The two column actions contribute \(-u\ell^{-1}v\) and \(-2u'(\ell')^{-1}v'\) in the combined coordinate, giving (4)–(5) with the two independent linear actions.
Deleting \(t\) leaves the kernel of its exponent, since it fixes that identification.

For \(I+3M_d(\mathbb Z_3)\) the congruence layers have elementary abelian quotients and the group is an open analytic matrix ball.
If the minimum valuation of the entries of a nonzero deviation from the identity is \(a\ge1\), cubing raises this valuation to \(a+1\), while prime-to-three powers preserve it by the binomial expansion.
This proves torsion-freeness.
I checked [Jaikin-Zapirain, journal pp. 467–468, Corollary 1.2(4)](../../literature/pdf/JZ19.pdf#page=5) for these analytic pro-three groups with discrete regular rank, including the convention for uncountable groups and restriction to subgroups.
The trace conversion is the same as above.
The scaled affine blocks are injective even on dyadic columns, since two is a three-adic unit.
The separating representations of C585 on the congruence kernel have identity diagonal blocks modulo three and off-diagonal entries divisible by three.
Direct sums with the varying table for \(T\) separate each finite table of the quotient product.
Finite reductions give soficity, and the table of a finite cyclic subgroup excludes torsion.
On each finite marking, tables on growing balls preserve every fixed word through its successive prefixes and detect its nonidentity.
The marked image subgroups inherit integral ranks by restriction and have the common determinant bound by residual finiteness.
Part 3 of C476 therefore gives integral ranks on this quotient product.

For a nonidentity kernel element it suffices to retain one nontrivial graph word.
A quotient of \(\Lambda\) separating its labels and all comparisons with \(C^{-1}C\), where \(C=\{1\}\cup S\), preserves the reduced list.
In the truncated algebra a top monomial chosen from nonzero entries survives, since a forbidden join would also reduce the graph word.
Shuffles preserve the order of occurrences at each site, so its coefficient is a single nonzero product.
The representation detects the word on the unit.
Each graph kernel unit acts trivially on the associated graded space by its constant term.
On degree one the nonstar action has a four-dimensional factor and a finite permutation factor.
The star has an invariant last coordinate line and quotient the sum of the two three-dimensional row actions.
These satisfy (F), as do higher degrees by equivariant multiplication from the tensor powers and the quotient property in C428.
This checks the filtered rational representation criterion element by element, without a finite generation hypothesis on the graph kernel.
For each restored \(t\), and later for every shift or cyclic automorphism, moving the heights into a nonnegative interval makes the finite sections in C509 (1) matrices over the previous complex group algebra.
Their successive integer rank differences converge to the new rank, so it is integral even for singular rectangular inputs.
The vertices embed in the residually finite central products of C700.

### The three kinds of incidences

In (6) the intersection of \(\Theta_0\) with the last star line consists exactly of \(Z(2\mathbb Zj)\).
The whole line has odd order in any finite image because doubling is surjective, so the image of \(z\) lies in the subgroup generated by the image of \(z^2\).
This confirms nonseparability in \(A\).
After dropping \(t\), the lattices for the first rows and columns are stable under the integral linear action and their pairings land in \(2^{-2m}\mathbb Z\).
They form increasing subgroups exhausting \(A^\circ\), including the identifying relation at \(m=0\).
For a first component outside the last star line, passage to \(V/Z(Rj)\) detects the coset of \(\Theta_0\) in a finite image by C697.
Otherwise only the central parameter matters.
After deletion and scaling in the proof, its image vanishes exactly when
\[
           2^{2m}r\in 2^{2m+1}\mathbb Z
                  \quad\Longleftrightarrow\quad r\in2\mathbb Z .
\]
The two scalings in the pairing multiply to the required last-entry scaling.
Killing \(\Theta_0\) is therefore legitimate.
These tests ignore \(Y\) and separate \(\Theta_0\times Y\) at each stage.
The union argument and full equality across the cyclic quotient give (1) for (6).
The identity loop preserves the resulting intersection ring without any intrinsic descent assumption.

For \(A_y\circ\Theta_0\), both the second factor and the entire last star line already lie in the subgroup.
The remaining exclusions are exactly the support, acting entry and zero-coordinate tests of C697 (9) in the quotient deleting the last star coordinate.
The clique retraction detects a support failure, and large odd reductions detect nonzero forbidden entries.
The subgroup \(A_y\) has trivial first linear image.
Both linear subgroups in (7) contain the level-six kernel, since conjugation in either direction by \(d\) introduces at most one factor of two in any denominator of a matrix difference from the identity.
Thus both finite-index groups contain the incidence.
The simultaneous changes of row, column and matrix cancel in \(u\ell^{-1}v\), commute with the scaling and preserve the central identification.
They double exactly the prescribed first row on the edge, including when \(y=j\), and the reverse changes give the inverse.
Extending by the identity on \(Y\) verifies the finite-index transport hypothesis of C382 v9.

For an original edge the needed conclusion is full equality in the rank closures.
In the retract calculation the map on \(D_0\rtimes B\) reduces just \(D_0\) and retains the actual \(B\), so equality to any named subgroup element is preserved and every nonidentity kernel coordinate eventually survives.
The subgroup has finite index in each approximant.
After pulling out the common \(Y\), the amalgam embeds by the two projections displayed in the proof, since the finite action quotient retains the free product kernel in the second coordinate.
The second target is the amalgam of the finite \(D_{j_a}\rtimes\Pi\) over the common finite \(\Pi\).
It is sofic by repeated finite amalgamation as in C588.
The first target \(B\) is residually finite.
Consequently C559 requires only \(D(Y)\) to give the determinant bound for these amalgams.

In (9) deleting the other sites and projecting every clique entry along the chosen complement commute with the column, linear and scaling actions.
The projection fixes \(Rj\), hence passes to the central product.
This gives a retract in \(G_n\) without requiring equivariance for translations outside it.
The kernel \(\Lambda_1\) of the finite action commutes with \(G_n\).
With the residual finiteness below, C559 gives \(D((G_n\times Y)^r)\) for every \(r\ge1\) from \(D(Y^r)\).
Thus C459 (2) applies with coefficient \(G_n\times Y\), sofic group \(\Lambda_1\) and trivial amenable subgroup.
Finite index and transitivity give the desired equality in \(A[n]\times Y\).

In (10) the finite site graphs need only agree on the named clique.
The truncations can be chosen separately before taking a common large odd prime \(b\) and a common period \(l\) divisible by the order of two modulo \(b\).
They preserve the prescribed nonidentity words and the differences from the clique retractions.
On each clique the linear term reads all coordinates, and a nonzero component in the free complement of \(E_h\) survives sufficiently large reductions.
The finite translation image can be refined independently in each graph to retain every requested translation test.
The two retained central generators have order \(b\), and the image of the identifying cyclic subgroup projects injectively to both factors because two is invertible modulo \(b\).
Hence a pure central element of parameter \(r\) survives exactly when \(r\bmod b\ne0\).
For all other elements projection onto one of the two factors modulo its central line gives the required nonidentity test.
This also works for a single vertex and proves the residual finiteness used above.

For an edge representative \((g,\eta)\), membership in the kernel means that the second reduction is \((z')^{-r}\) and the first is \(Z(2rj)\) for the same \(r\bmod b\).
The latter requires zero height modulo \(l\), trivial reduced column and linear entries and exactly the displayed clique vector modulo \(b\).
The edge has no translation entry, so these conditions give identical kernels in every factor.
Normal form now preserves a nontrivial reduced word, including one lying in the common subgroup.
In the finite permutation construction the prescribed vertex orbits cover the visited points.
For each vertex their complement after enlargement is a union of free common subgroup orbits of total size divisible by the vertex order.
Grouping these orbits into regular vertex sets gives agreeing actions and retains the right-to-left path with its distinct endpoints.
This proves the claimed finite separation.

In both uses of C460 every word equal to a specified subgroup element has that same value under the maps.
The site maps eventually preserve all nonmembership tests because each reduced syllable list remains reduced and membership on the retained clique is unchanged.
The central identification is contained in the subgroup.
Reduction therefore stabilizes in both the pure and mixed amalgams, retaining distinct copies even at equal indices.
After adjoining \(Y\) both families have the determinant bound by C559.
Restriction to finitely many names preserves this bound and all regular ranks by right cosets.
Part 3 of C476 with constant zero gives convergence along every sequence with both mixed indices tending to infinity independently.
The second transfer of C460 yields (8).
No integral rank hypothesis on the approximating amalgams was needed.

### Iteration and the finite conjugacy class condition

The three incidence checks apply together under exactly the hypotheses of (11).
For the first assertion the extra factor can be restricted to the subgroup generated by the finitely many matrix labels in \(T\).
Its table property supplies soficity, hence the power bounds.
For mixed products, at each replacement the other factors are previously inserted \(K_i\)'s, remaining vertices and the restricted \(T\).
Every power of the first subproduct occurs in the simultaneous list of C700.
The remaining factors are sofic, so C559 applies to that power, and the empty first subproduct presents no exception.
This proves the induction without assuming soficity or a determinant bound for an unselected kernel.

Under (12), conjugation by \(P\) preserves the input, the trial ring and the objective, hence the unique generic projection.
Its bounded entries have square-summable coefficients constant on \(P\)-conjugacy classes, forcing support in \(\Delta(P)\times Y\).
Full equality for finite-index \(P'\times Y\) puts the same projection over this subgroup for almost all parameters.
Countability allows a single countable family cutting out \(R_f(P)\) and a single exceptional null set for the given input.
The remaining Fourier support lies in \(Y\), so the subgroup expectation fixes the projection.
This verifies (1) for the identity incidences of the centralizing letters.
Their presentation gives \((P*F_m)\times Y\), including \(m=0\).
The automorphism in (13) has inverse \(v_i\mapsto h_i v_i\) fixing \(P\), and \(u v_i u^{-1}=h_i^{-1}v_i\) is equivalent to \(v_i u v_i^{-1}=h_i u\).
This works for repeated or trivial marking entries.
The cyclic extension gives the second transfer with no determinant input.

By C700 the finite residual of each selected kernel is free of countably infinite rank even at halting indices.
Conjugation of any nonempty reduced word by fresh basis letters produces infinitely many distinct conjugates within that residual.
Thus (12) applies to each designated factor separately.
For each \(B_i\) take the finite number of copies in C700 (14), apply (13) to the required kernel factors and adjoin the independent infinite shifts.
The actions have finite period on the coordinate sets while the shifts themselves have infinite order.
Restriction to the specified two-generator subgroups preserves ranks.
This construction leaves the word algorithm, hyperlinearity and the common kernel calculation of C700 unchanged.
The latter gives a product of nontrivial free groups for the sofic kernel at nonhalting indices.
The determinant assertions use the simultaneous list itself for all three types of factors and C559 for any further sofic factor.
The rank assertion excludes cyclic lamp constructions and products with unrestricted sofic factors.

### Source coverage and limits

I accept the stated external inputs at their checked statement and applicability scopes.
For syllable and HNN normal forms I used the [AM15 and DW13 inspections in R648](Yin_R_A0648_v1.md#selection-and-source-limits) and the [orientation checks of C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source).
For the finite common subgroup and the coefficient comparison with Wade I used [R534](Yin_R_A0534_v1.md#source-checks-and-limits).
The latter comparison concerns right-angled Artin groups and supplies no required assertion about the seven-coordinate star here.
For attribution I checked [Diekert and Weiß, arXiv v3, pp. 32–33, Lemma 3.23 and Theorem 3.24](../../literature/pdf/DW13--arxiv-v3.pdf#page=32).
The lemma identifies two free actions on a finite set and the theorem attributed there to Karrass, Pietrowski and Solitar gives virtual freeness for finite connected graphs of finite groups.
The finite amalgam after reduction in (10) is the case of a tree with the common subgroup at the center.
The local argument proves the needed residual finiteness directly while preserving a prescribed path.

For the determinant theorem I used the [ES05 inspection](../literature/ES05/Yin_U001.md#es05-u001) with the [permutation calculation of R651](Yin_R_A0651_v1.md#sources-and-limits).
For an integral \(X\) the positive input \(X^*X\) there gives \(|X|^4\), with zeros omitted.
The permutation argument divides only by the number of sites and avoids the repeated column condition in the source.
For C559 the same substitution with group coefficients preserves the original sum-of-coefficients norm bound, and word traces converge for each polynomial upper test separately.
The hyperlinearity conclusion uses the countable-group scope recorded in R651, without a requirement of infinite nonidentity conjugacy classes.

I checked the relationships, bindings and relevant reasoning of the findings below against the actual statements and proof passages.
For C700, C697, C588, C585, C476, C509 and the comparisons C589 and C590 I reproduced the recorded candidate hashes by restoring the initial selections in memory.
For C700 this included joining the four split pairs of identical-scope dependency rows as specified in its [adopted decision](../../claims/Yin_C_A0700_v1.md#decision-reviewed-torsion-free-hyperlinear-family).
The product argument used from C559 agrees with the reviewed blob despite a later source clarification elsewhere.
For the earlier findings identified by dated versions I used the corresponding unchanged mathematical interfaces at their recorded scope.
In particular the coloring assumption on the full result of C588 is unnecessary for the finite site, algebra and retract arguments used here.
I found no remaining mathematical dependency or source identification issue for these applications.
I did not re-audit the complete external proofs, run the machine construction or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0702_v1.md#decision-initial) | The initial decision at 2026-12-15T23:00 UTC and its precise mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0702_v1.md#statement) | All unflagged kernels, selected mixed products, repetitions, the two ranges of additional factors, division closures and both general transfers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0702_v1.md#argument) | Whole proof through (1)–(13), including the kernel presentation, all incidence maps, vertex ranks, subgroup and limit arguments and source scope. |
| [Finding](#finding) | [Centralizing and auxiliary loops](../../claims/Yin_C_A0702_v1.md#the-centralizing-loop-and-the-auxiliary-loops) | Nonseparability, lattice tests at every level, partial doubling and finite-index transport. |
| [Finding](#finding) | [Original loops](../../claims/Yin_C_A0702_v1.md#the-original-loops-with-an-extra-direct-factor) | Retracts, finite graphs, common edge kernels, residual finiteness, pure and mixed limits and equality of filtrations. |
| [Finding](#finding) | [Products](../../claims/Yin_C_A0702_v1.md#passing-to-the-full-groups) | Iteration under the exact power hypotheses, conjugation, finite residuals, free products, cyclic extensions, shifts and restrictions. |
| [Finding](#finding) | [C700](../../claims/Yin_C_A0700_v1.md#statement) | [Kernel and cover](../../claims/Yin_C_A0700_v1.md#a-centralizing-letter-and-two-descriptions-of-its-group), [finite residual](../../claims/Yin_C_A0700_v1.md#passing-to-the-torsion-free-subgroup), constructions (13)–(15), algorithms and [simultaneous tests](../../claims/Yin_C_A0700_v1.md#the-diagonal-choice) as in [R651](Yin_R_A0651_v1.md#finding). |
| [Finding](#finding) | [C697](../../claims/Yin_C_A0697_v1.md#the-graph-and-the-scaling) | Graph of sites, dyadic edge maps, [finite algebra and exclusions](../../claims/Yin_C_A0697_v1.md#a-finite-algebra-and-the-action) with or without the star center as in [R648](Yin_R_A0648_v1.md#finding). |
| [Finding](#finding) | [L1](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | [LL18 v3, Theorem 2.3(3)](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) at complex coefficients, torsion-free groups and actual affiliated closure. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup inclusions and actual inverses as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C382 v9](../../claims/Yin_C_A0382_v9.md#intersection-and-agreement) | Generic agreement, separability, finite-index transport and [graph conclusion 1](../../claims/Yin_C_A0382_v9.md#graphs-and-their-two-coefficient-choices) as in [R316 v2](Yin_R_A0316_v2.md#separable-graph-kernel-finding). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Rank closures, equality, intersection (3) and quotient transfer (6) as in [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [C585](../../claims/Yin_C_A0585_v1.md#the-ambient-group-and-its-congruence-kernel) | Residual finiteness and separating congruence representations as in [R531](Yin_R_A0531_v1.md#finding). |
| [Finding](#finding) | [C588](../../claims/Yin_C_A0588_v1.md#ranks-on-products-of-the-vertices) | Finite site graphs, graded algebra, finite quotient kernels, [retract proof](../../claims/Yin_C_A0588_v1.md#filtrations-at-retracts-and-at-the-loop-subgroups) and table argument as in [R534](Yin_R_A0534_v1.md#finding), with changed star and extra factor checked here. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Journal pp. 467–468, Corollary 1.2(4), discrete group convention and subgroup restriction. |
| [Finding](#finding) | [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Filtered rational representations detecting the kernel and tensor and quotient operations on (F) as in [R370](Yin_R_A0370_v1.md#unipotent-extensions). |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Equation (1) for successive rectangular section rank differences as in [R452](Yin_R_A0452_v1.md#finding). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | An additional sofic factor under the integral determinant bound as in [R503](Yin_R_A0503_v1.md#finding). |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | Equation (2) for the trivial amenable subgroup and power bounds on the coefficient group as in [R401](Yin_R_A0401_v1.md#coefficient-descent). |
| [Finding](#finding) | [C460](../../claims/Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Fixed subgroup, all copy counts and independently varying mixed indices as in [R402](Yin_R_A0402_v1.md#filtration-limits). |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 3 for each finite list of names, common constant zero and complex rectangular matrices as in [R418](Yin_R_A0418_v1.md#finding). |
| [Finding](#finding) | [C589](../../claims/Yin_C_A0589_v1.md#mixed-products-in-the-sofic-case) | Earlier sofic-input rank argument as in [R535](Yin_R_A0535_v1.md#finding), for comparison. |
| [Finding](#finding) | [C590](../../claims/Yin_C_A0590_v1.md#products-wreath-products-and-rational-evaluations) | Earlier product scope as in [R536](Yin_R_A0536_v1.md#finding), for comparison. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=32) | Lemma 3.23 and Theorem 3.24 for attribution at the finite tree step. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 for sofic groups with zeros omitted, as in [R651](Yin_R_A0651_v1.md#sources-and-limits). |
