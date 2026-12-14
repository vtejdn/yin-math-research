---
author: Yin
---

# Independent review of the finitely presented family with a fixed word detecting halting

## Finding

At 2026-12-14T10:13 UTC I found that the whole argument of the [C590 v1 candidate](../../claims/Yin_C_A0590_v1.md#decision-initial) dated 2026-12-14T09:59 UTC establishes the stated conclusions.
I checked the unfiltered Git blob `9cb1cce11d8af4287c5fc6e158f970085a44a636` for Yin in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without the developers' dialogue, defenses or prior findings on the candidate.
I formed my findings from the candidate, the three contracts, the mathematical inputs and the relevant source evidence before consulting the supporting project reviews and a format example.
I then compared the unchanged arguments of C585 through C589 with R531 through R535 and the arithmetic and simultaneous tests with R418 and R528 at the scopes below.

The nonhalting case supplies a two-generator finitely presented torsion-free nonsofic group with polynomial word problem, the omitted-zero determinant bound and integral complex ranks on all its positive powers.
The mixed rank assertion includes the additional finite table embeddings.
The determinant assertion extends to the indicated iterated products and arbitrary sofic direct factors.
I found no unresolved mathematical dependency at these scopes.
The examples leave open the general rank questions in [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../../tasks/Yin_T_A0004_v1.md#contract) and the general lower bounds in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

### From a program to the fixed action

BCV24 gives a bounded sampler and terminating computations for the lengths and the lists of parity equations at the chosen index.
Exhausting the finite branching tree and then the readable assignments gives the finite input to C495 without a halting oracle.
In the perfect strategy each losing joint projection on a sampled edge vanishes by positivity, commutation on that edge and faithfulness of the normalized trace.
Thus every selected parity word fixes both signs of each basis vector with the specified readable signs.
The flip \(J\) has no fixed points.

Conversely, after making the size even, keep the good two-cycles of \(J\) and match the remaining points.
On each question the full multiplication table of its elementary abelian group holds simultaneously on an invariant subset of relative size tending to one.
Indeed applying the table at a point to pairs, including products of two indices, gives the table at each of its translates.
The readable condition is invariant there by commutation, and the other letters can be made trivial on the complement, keeping \(J\).
On the antisymmetric space of the resulting pairs the readable projections \(P,Q\) are diagonal.
In C495 (3), moving \(Q\) past its own product \(V\) and cycling the trace puts \(QP\) together without commuting the two questions.
On every selected pair containing a passing point the signed parity product fixes the difference vector.
Hence the parity error tends to zero after summing the fixed finite tests.
Finite-dimensional synchronous values tending to one contradict the weak bound \(\operatorname{val}^*\le1/2\) in the nonhalting case.

I checked the finite Kazhdan tests in C585 directly.
The 24 letters per unordered pair have mean square displacement one by pair symmetry, bounding each fixed word in the growing balls.
A unit vector violating the claimed lower bound gives a nonzero spectral subspace for \(0<D_\rho\le r^{-4}\), since \(2\langle D_\rho\xi,\xi\rangle\) is the mean squared displacement and the kernel is zero.
Normalizing there and averaging the Gram matrices gives the feasible test (3).
Conversely infeasibility is detectable by compactness of the coordinate box and uniform decay of the interval widths.

In a putative unbounded feasible sequence the disjoint commuting quadrilateral has equal diagonal lengths by source inversion.
The squared norm of \(v_s+v_t-v_{st}\) is \(4\langle v_s,v_t\rangle\).
In the pair average (4) the nonnegative disjoint term has quadratic multiplicity and the overlap term has linear multiplicity.
Thus each disjoint inner product tends to zero and the limiting overlap average is nonpositive.
In the affine action obtained from the limiting Gram matrix this gives orthogonality and additivity on disjoint supports, hence (6) by composition.
For (7) the two conjugations cancel \(x_a\) in the product \(x_a x_b\) or cancel the common right multiplier on \(x_a x_b^{-1}\), respectively.
The distant conjugators fix the test vectors under their linear parts.
Taking successive weak limits gives \(P_t^2=P_t\), and contractivity gives orthogonality.
On \(P_t E_t(o)\) the adjoints converge in norm since this vector is fixed by the limiting linear projection.
Pairing the two expressions for the product translation with this vector gives twice its squared norm and once its squared norm, forcing it to vanish.

Inversion of the moving source identifies the corresponding inverse projections.
For moving targets, commutation at distinct indices and equality of the linear parts also identify the affine projections.
The two commutators (8) append the conjugates of \(x_a^{-1}\) and \(x_a\) by \(vu\) to \(x_b\), respectively.
Using an unused intermediate index expresses each commutator on a support disjoint from any fixed test space, so projection and successive weak limits give the required commutations.
The limiting sum in (9) vanishes by the overlap estimate.
The inner product for commuting affine projections is a squared norm, so each source-\(1\) translation vanishes and the two remaining sums vanish separately.
In the last distance comparison \(K=R_{23}(1)^{-1}\) works for both signs and every \(u\).
The orthogonality relations in (10) leave \(\|Xo\|^2=2\langle Xo,Ko\rangle\).
Summing over the six choices kills the right side by (11), contradicting the original mean square.
Thus the search over even ranks with \(2/(2^r-1)<r^{-4}/4\) terminates.

For this fixed rank the free automorphism presentation uses the full signed permutation table.
Composition gives straight line programs of the basis images of linear size in the word length, so the compressed free word test has a common polynomial exponent.
In the truncated Magnus substitution the coefficient obtained by taking one letter from each successive syllable of a reduced word is the product of its nonzero exponents.
Rescaling degree \(s\) by \(3^{-s}\) multiplies the entries to degree \(t>s\) by \(3^{t-s}\), while the diagonal blocks on the kernel are identities modulo three.
This gives simultaneous separation on finite lists and the required torsion-free congruence kernel.

The signed permutation model on the \(m\) slots realizes \(P^{-j}QP^j\) on slot zero as \(\beta_j\), also for \(m=1\).
Precomposition by the inverse free automorphism gives the ordered elementary additions on the binary functions.
The vector of constant differences across \(J\)-pairs transforms by invertible binary additions and stays nonzero.
Three-index commutators multiply the prescribed entries in order and the paired diagonal words use \(T_j=T_j^{-1}\).
The subgroup orbits in the regular action of the full finite image are free, so the coloring pulls back to that action without requiring the tuple set to be invariant under every automorphism.
Pruning preserves every occurring pattern by the bijection \(\xi\mapsto s\xi\).

For the converse, adjoining a separating finite regular action diagonally gives a sofic approximation of \(H_r\) even if its image in the detecting group is trivial.
This leaves all colors and mixed commutation errors unchanged.
In C493 the edited expanding components can retain arbitrarily large tested radii, and the bisection estimates identify the finitely many paths up to vanishing vertex weight.
Within a selected connected family the ratios of the sizes of the objects tend uniformly to one.
For two good rows the scalar additions distribute their nonzero differences uniformly in the limit.
If \(p\) is the limiting fraction of disagreement, the singleton target gives
\[
             r^{-4}p(1-p)\le 2p/(2^r-1).
\]
Here fixed relations act trivially on the span generated by the bounded centered indicators in the ultraproduct, and expansion excludes invariant vectors on that span.
Thus either \(p=0\) or \(p>3/4\).
The uniform gap follows by taking a maximizing pair at or below the threshold.
Common precomposition preserves it, giving partial bijections of the row classes.
Summing missing steps over all class-size thresholds costs at most the number of arrows leaving the good set.
The same averaging counts all unwitnessed classes with their weights.
One threshold therefore permits permutation completions with vanishing losses along the finitely many prescribed paths.
This gives precisely the passing fractions used above.

### The presentation, word problem and obstruction

Every graph edge between \(g,g'\) with \(g^{-1}g'=c^{-1}c'\) belongs to \(gc^{-1}C\).
The universal site and the integral commutations on \(C_*\) therefore suffice by translation and passage to common dyadic denominators.
Increasing the denominator exponent and doubling the numerator preserves the entry by the defining relation for \(t\).
Each nonzero residual replaces one basis element at its nonidentity site with coefficient one, independently for each loop.
The action on the four slots sends \((u,z)\) to \((u\ell^{-1},z-u\ell^{-1}v)\), so the linear edge changes commute with it.
The dyadic loop equations extend by commuting past \(t\), and conjugating the \(x_0\) equations by \(t^i\) gives the subgroup \(2^{i+1}\mathbb Zj\) for every signed \(i\).
These operations recover the inverse map to the finite presentation.
Rewriting each relator at each quotient element and killing the chosen representative paths identifies the finite-index kernel by telescoping, including inverse steps.
The graph product is torsion-free by induction on a finite support, splitting off one site over its link.
Finite-order elements in a finite family of HNN loops fix a vertex in the tree.
Normality then reduces torsion in the kernel to the torsion-free vertex, and the final height has infinite cyclic target.
Since \(Z(\pm j)\) lies outside the \(x_0\) subgroup, nonzero powers of the commutator retain two loop letters per copy.

For the word algorithm moving powers of \(t\) to the right only rescales entries and reindexes loops.
Reduced graph support detects the clique, and membership there needs four linear tests, including divisibility with integral quotient for the shifted edge.
The \(\Lambda\)-coordinate must be trivial for a pinch.
Each pinch deletes two letters and inserts at most one clique list.
Consequently the number of joins is linear for fixed data.
The acting words do not duplicate, giving at most quadratically long site labels.
Products of the integral affine matrices have linear bit length.
Each pinch adds a bounded denominator exponent and each operation adds at most linearly many numerator bits.
All list scans, arithmetic and calls to the automorphism algorithm therefore have a fixed polynomial exponent with a computable factor from the prepared data.

For detection, the integral clique group and its indicated subgroups have property (T) by the linear group and the relative estimates on the row and column planes of C557.
The commutator supplies the central directions and boundedly many such factors cover each element.
This passes to the images.
I checked the comparisons of C553 and C556 with separately chosen component decompositions.
One can use a common multiple of the component periods because the finite groups of partial permutations give uniform product errors for arbitrary pairs of powers.
On a smaller component the right factor \(Q_s\) preserves the component.
Averaging the disagreement of \(P_{i+s}\) with \(P_iQ_s\) over \(i\) and comparing \(i\) with the independent \(i+h\) costs at most twice the averaged large-group product error, uniformly in \(s\).
Expansion makes these averages uniformly close to zero or one.
The small shifts are closed under addition and contain \(1\).
Majority assignment of each smaller component to a larger one thus permits testing the larger period and, when even, its half.
The smaller period divides the larger and retains its two-adic exponent up to vanishing vertex weight.
Conjugation supplies both divisibilities.

For the odd classes of \(Z(j)\), the two families before and after conjugation by \(x_0\) have squares preserving the smaller components up to vanishing error.
In C553 the averaged component disagreements under shifts have the same zero-or-one gap by injectivity of the majority component matching.
The small shifts contain \(2\), which generates the odd period group.
After completion within components the increments \(F_{s+i}F_i^{-1}\) and \(G_{s+i}G_i^{-1}\) again have the gap by expansion and averaged multiplication.
Thus agreement of the squares on the overlap forces agreement of the first powers there up to vanishing error, contradicting separation of the two commutator paths on any overlap of positive limiting mass.
The even subset has relative size at least \(1/2-o(1)\).
For a finite smaller image the square already has finite order and odd order of the original element would force commutation.

Under inverse doubling the selected exponent \(p\) becomes \(\max(0,p-1)\) with the comparison threshold \(M\ge1\) fixed.
Stationarity of the event \(p<M\) excludes a positive tie \(p=M\).
The shear excludes a larger residual exponent by the unique maximum rule for a sum.
Thus on the even subset the maximizing pattern is unique and its exponent exceeds those of all residuals.
The sum identity for \(sa-a\) preserves the maximum across the edge, and the two partial sums attain it precisely at the matching pattern values.
Restriction and completion on that subset preserve each fixed path test by its positive relative size.
The converse on \(H_r\) now forces halting.
For a detecting map on the finite-index subgroup take the normal core of the kernel of that map in the whole group.
The quotient of the subgroup embeds in a finite product of the sofic image, and its finite extension still detects the marker.

### Exact colorings, finite models and ranks

The site quotients in C588 retain the action of \(\Lambda\) through finite permutations of the sites while keeping the acting group itself in the vertex.
On each finite list, testing differences against \(C^{-1}C\) preserves adjacency in both directions eventually, hence reduced words and nonmembership at every intervening loop.
In the truncated algebra a surviving top word has a uniquely determined sequence of variables at each site, since swaps never change that order.
Its coefficient is a product of nonzero entries.
Reducing at a sufficiently large odd prime retains all the required nonzero coefficients simultaneously.
Deletion of sites commutes with the map, so separating \(w\rho(w)^{-1}\) excludes an image from the clique.
Within a clique the degree-one terms detect a nonzero component off a direct summand.

The first kernel in C588 has one loop copy per site quotient representative, with \(T\) on the edge.
In the congruence kernel representatives from the linear group commute with all loops, leaving one copy per \(\Lambda/\Lambda'\) representative and \(T'\) on the edge.
In both descriptions a pinch after expansion requires equal quotient representatives and exactly the listed subgroup membership.
The two kernels thus serve different purposes.

For the first kernel the pattern identity gives \(P(r_{s,w,i})=0\) by inverse pullback.
All the triangular changes fix \(P(j)\), and a right transition satisfies \(m'P\theta_f=mP\) on the edge.
On the lattice restricted at both ends, reduction modulo the odd prime has matching kernels because \(E_f\cap pD_n=pE_f\) for the dyadic summands and the other edge map is the identity.
The second component has finite image by bounded lattice denominators and agrees along the transition.
If \(\lambda j\) agrees there with an entry from \(2^{i+1}\mathbb Zj\), their scalar difference belongs to \(2^{l+1}\mathbb Z\subseteq 2^{i+1}\mathbb Z\) for \(-l\le i\le l\).
This also tests negative \(i\).
The common affine modulus acts on both finite components, proving the claimed edge isomorphisms on the finite images.

In the auxiliary HNN extension a forward pinch read from the right goes from \(m'\) to \(m\) and back, using exactly that isomorphism.
The nonmembership tests prevent new pinches.
On the finite union of visited vertex orbits the residual source and target orbits are free and have matching cardinalities and counts.
Equivariant completion preserves the tested paths.
Only the boundary of the finite right Følner sets for finitely many partial products causes loss, which tends to zero by the triangular group calculation.
This proves soficity through finite extension, directed union and finite table separation.
For doubling, shifting \(\alpha^{-i}(g)\) gives \(\alpha^{-i}(\alpha g)\).
The resulting embedding into the unrestricted shift preserves soficity by the finite interval tests of C555.

On products of congruence vertices, the \(3v\) block for \(T'\), the rescaled free representations and the finite tables for the additional factor combine by block sums.
Cubing raises the minimum valuation of a nonzero deviation from the identity by one at level three.
The successive congruence quotients are elementary abelian groups of exponent three and finite reductions separate elements.
Thus JZ19 applies to the torsion-free analytic pro-three groups in the discrete convention.
Increasing balls retain every fixed word through its successive products, giving integral ranks on the base by marked convergence.
In the rational truncated algebra each detected kernel element moves the unit by left multiplication.
The degree quotients factor through the base, starting with the tensor product of the four-dimensional slot action and a finite permutation action in degree one.
Higher degrees are quotients of its tensor powers.
These satisfy C428 (F), including the quotient step by wedging with the top exterior power of the kernel.
This applies the filtered representation criterion to the whole product with the extra factor.
In that criterion the homogeneous leading images of the Taylor matrices in C427 form a graded right submodule over the domain of C426.
Multiplying by a fixed nonzero homogeneous element of each nonzero coordinate ideal embeds the shifted layers in the ideal, so its normalized dimension tends to one.
The resulting integer rank passes through block triangular induction and the separating representations.

At a retract \(B\le A\rtimes B\) of the residually finite vertex, retain \(B\times W\) and reduce only \(A\).
This preserves nonmembership eventually and gives a finite-index comparison by the normal core.
Each mixed amalgam retains \(B\times W\) and has a free product of the finite kernels with a finite simultaneous action.
Keeping the projection onto \(B\times W\) and the free product with this finite action gives an embedding into a direct product.
The second factor is the amalgam of finite groups over their common action image.
Thus every pure and mixed approximant is sofic and the two indices can tend independently to infinity as required in C460.
In the mixed maximization test, the optimizer and its meets with the individual optimizers have the same limiting traces at differentiability parameters.
This gives rank convergence of the optimizing projections by the dimension formula, without compactness of the projection space.
The clique retraction is equivariant for the four-slot action.
Rescaling \(j\) by \(2^{-i}\) reduces the shifted edge to \(2\mathbb Zj\), of finite index in every sufficiently large intermediate dyadic lattice.
These finite coset tests and commensurability give the amenable action comparison.
C459 with the trivial amenable subgroup of the action kernel and the final finite-index step give both incidences in C588 (9).

In C589 the incident cyclic subgroups are amenable, so C459 applies with all unchanged factors as the sofic coefficient group.
Extra cyclic vertex factors fit in separate transvection blocks at level three.
In both constructions, at each loop step the current vertex product has integral ranks, as do the edge products by restriction, making their regular closures rank closed.
C417 (5) keeps the additive nullity group equal to \(\mathbb Z\).
In the two-row calculation the two diagonal HNN corners use the sum trace, and the incidence filtrations give the same maximum after integrating the edge trials.
The other factors commute with the loop by the identity edge map on those factors.
This proves the induction on mixed products including repetitions.
Unions use finite support and site limits use the common determinant bound.
For each cyclic extension the twisted sections in C509 have entries over the preceding group ring.
Their successive rank increments increase to the regular rank by nested kernel restrictions and the interval compression bound, and remain integers.
Right cosets preserve the regular ranks on restriction to the two-generator subgroups.

### The fixed word and the common time bound

In C589 both cyclic embeddings are injective by their \(u\)-coordinate, including for a repeated or trivial marked generator.
The commutator replaces each \(h_j\) in the vertex relators.
The two associated cyclic subgroups for \(v_1\) already lie in \(\langle h_1\rangle\times\langle u\rangle\cong\mathbb Z^2\).
A reduced word in this smaller HNN extension acquires no pinch in the larger one.
Eliminating \(h_1\) gives exactly \(W_*\), with \([v,u]\) of infinite order.
CD11 applies successively to the cyclic edges in the sofic case, using \(v_j^{-1}\) in its stable letter convention.

In C590 (4) the nonzero signed differences avoiding position \(1\), divided by \(P_0\), determine the difference of indices by rounding after division by \(L\), then the sum of indices from the quadratic remainder.
This includes the index zero.
The two signs for differences involving position \(1\) are distinguished modulo \(P_0\) and all remaining values of either sign are distinct.
The period precludes wraparound coincidences.
The sole overlap of \(b_0^{-1}a b_0\) with \(a\) is at zero, in the order \(v_1,u\).
For a prescribed letter and first coordinate, at most one of its two translates also occupies a given second coordinate.
This proves surjectivity to every pair.
The translated tuples are distinct since all the entries on the support are nontrivial and two translates intersect at most once.
The algorithm in BHMS13 Theorem 3.7 therefore terminates on the explicitly presented factors and gives the presentation on precisely these tuples.
Adjoining an infinite shift with the indicated cyclic conjugations presents the semidirect product by collecting shifts and projecting to \(\mathbb Z\).
Substitution then eliminates all translates except \(a\).

For \(N<T\) the cyclic distances from the other positions exceed \(2N+1\), so the entire first interval is the calculation in \(G_*\).
At coordinate \(t\), projecting \(u\) to one and \(v\) to zero reads the signed sum of the \(a\)-occurrences translated by \(t\).
Vanishing of the first interval thus kills every isolated power of a repeated letter as well.
The displacement must vanish as an integer, even for the finite coordinate set.
This proves the equivalence in both directions.
For a marked ball of radius \(r\), testing word equalities and generator edges requires at most length \(2r+1\), so \(i\ge 2r+1\) suffices for agreement with the limit.
The latter is torsion-free and sofic by cyclic HNN extension and the shift construction, and has the same nontrivial commutator at zero.

The word algorithm simulates exactly the preparation used to define \(T\), stopping after \(N\) steps even on a large binary input.
In the completed branch \(m,c_{x,i},T\le N\) give \(M=O((N+1)^4)\).
Each coordinate receives at most \(N\) letters.
For a pinch at exponent \(j\) the required first component is \(1\) or \(h_\nu^j\), with \(|j|\le N\) since the sum of absolute exponents does not increase.
At most \(N/2\) pinches per coordinate and polynomially many scans suffice, with comparison words of length at most \(N^2+N\).
The common exponent of C586 and the unary bound on the constant give polynomial time even after scanning the produced machine descriptions at each step.
The other branch uses only the fixed limit calculation, including the empty word.
This bound is independent of the run of the presentation algorithm.

### Simultaneous tests and the diagonal

In C466 the common Gram interval uses the squared sum of the absolute coefficients before evaluation, enlarged to at least one.
The majorants vanish at zero and decrease to the logarithm on the positive interval.
The Gram logarithm is twice the singular logarithm with the same omission, so a strict rational violation detects even a value of \(-\infty\).
Inserting permutation matrices for a sofic direct factor preserves the operator norm bound by the triangle inequality.
Dividing by the number of sites and taking each polynomial limit transfers \(D\) to this product.
For sofic groups themselves the finite Gram matrices have positive eigenvalue product at least one by their integral characteristic polynomial, including the empty product.
This also verifies the determinant input independently of the overlapping column prescriptions on ES05 p. 17.

Under \(D\), the positive Gram mass through \(2^{-j}\) is at most \(k\log M/(j\log 2)\le 2kM/j\).
The remaining moment error tends to zero at fixed \(j\), giving arbitrarily narrow rational intervals as in C575 (5).
In the multiplication representation of a number field of degree \(e\) the rank is the sum over its embeddings.
The equal nullities in C469 follow by applying the integral kernel test to multiplication by elements of an order.
A lattice box with logarithmic side changes proportional to the mean weight minus each weight preserves volume and would give a negative weighted logarithm for unequal weights.
Consequently divisibility by \(e\) tests integrality after denominators are cleared and rectangles padded.

C476 applies with constant zero.
In its parameter argument a rank drop at independent coordinates forces a logarithmic loss on each nearby algebraic specialization outside the rational exceptional polynomial.
The sum over embeddings in C472 exceeds any fixed multiple of the degree and height cost in C475, contradicting such a drop.
The field and tuple are fixed when taking the power limit in C475, so the change of basis costs disappear before invoking C472.
Restriction of scalars over the parameter field attains the sum of the component-wise maxima, hence every chosen sheet attains its maximum.
The algebraic evaluation averages approximate each such rank with error at most \(k(1-h_l/h_{l+c})\) uniformly in the group.
This supplies both the algebraic rank test and the marked limit on the selected products, even when they are nonsofic.

For a three-adic table one must certify realizability, including the inequations.
The derivative inequality of C559 gives a root at distance of valuation at least \(v(f(a))-v(f'(a))\), sufficient for the integral-coordinate and nonvanishing tests.
Conversely rational approximation of a transcendence basis and integral approximation of the scaled primitive element preserve the cleared equation identities and eventually stabilize the nonzero derivative and inequation valuations.
This gives the enumeration without a word algorithm for the extra group.
A failed determinant premise already rejects the conjunction, so all these tests can run concurrently.
Increasing finite tables preserve all prefix products on each finite marking.
Finite reductions give soficity of the additional factor, and C559 and C476 give the required common determinant bound and integer rank limit.

The word problem for each iterated expression is uniform by collecting lamp values on equal sites recursively.
In the finite cyclic model the increment at \(u\) from \(h^{-1}b\) is carried on composition to \(\sigma(u^{-1})\sigma(k)v\), equal on good sites to \(\sigma((k^{-1}u)^{-1})v\).
Distinct sites of a nonzero lamp remain distinct on almost all starting points.
For infinite cyclic lamps a common large modulus preserves every nonzero difference on the finite test.
This proves the positive case at every finite depth.

The preparation uses only the code \(e(x,i)\), and a flag still gives a total group construction via the cyclic substitute.
Thus the semidecision, including any one fixed computably enumerable list, is specified on all inputs before choosing the program in (5).
If \(\mathcal E(d_*)\) held, every encoded machine would halt.
No flag could then occur, all groups would be sofic, and C588 and C589 would supply the mixed rank conclusion simultaneously.
The wreath products would satisfy \(D\) and no sound forbidden pattern would occur.
This excludes every disjunct.
The false disjunction gives the actual bounds, without asserting soficity of the selected family.

Now (5) recovers the original halting set.
The identity detects the infinite order word in the positive case, and restriction to the embedded kernel kills it in every sofic image in the negative case.
In a finite image of the whole coloring group, conjugacy to the square forces \(Z(j)\) to have odd order, so \(x_0\) centralizes it.
The action on cosets of the kernel of any finite image of the finite-index subgroup transfers this vanishing to that subgroup, hence to every finite image of \(G_i\).
Hardcoding \(i\) gives the promised word algorithm together with the computable presentation.
Either proposed negative recognizer would recognize nonhalting on empty input, contradicting the diagonal argument in C495.
Choosing a looping machine yields the single group, and LL18 applies to each torsion-free power with its actual affiliated division closure.

### Evaluation and source limits

Every required wreath enlargement of \(P\) remains in \(\mathcal L\).
For C587 normalize the pivot by multiplying it on the right by a lift of its inverse, also multiplying \(B\) on the right by that lift.
C469 gives affiliated units and the geometric inverse exists at every finite precision.
The block triangular product pivot has upper right inverse block \(A_1^{-1}C_1B_2A_2^{-1}\).
Differences can thus be tested by one expression.
If the completed value vanishes, apply C584 with \(V=(A\ C)\), \(Y=(B\ 0)\) and multiplier \(BS_a\) modulo \(p^a\).
On the effective supports the saddle matrix has outer diagonal maps \(V|_{(\ker V)^\perp}\) and its adjoint and middle block \(p^{-2a}(Y|_E)^*(Y|_E)\).
Its determinant bound forces \(a\dim E\log p\) to stay bounded, hence \(Y\) kills the kernel of \(V\), including the affiliated column \((-A^{-1}C,1)^{\mathsf T}\).

For the reverse implication, division in C587 (6) lowers the first nonzero valuation without changing analytic rank.
In the infinite cyclic construction the relation \(g z_1^j=z_g^j g\) gives the stated interpolation.
Inverting the conjugates of \(h\) permits simultaneous clearing of the truncated inverse and its error on the left.
The scalar Schur term is \(-p^{-a}h_a\).
Every individual coordinate difference in \(h_a\) is a unitary times a circle difference with logarithm zero, and the logarithmic ring permits the two shears by multiplicativity and sign conjugation.
This gives \(s\mathcal P(A)-a\log p\), contradicting the wreath bound for large \(a\).

For the finite cyclic calculation choose the order prime to \(p\).
Independent strings on disjoint site sets have tie probability at most \(\binom{d+1}{2}\max(1/l,1-1/l)^k\).
The translated minimum event reverses the strict comparison between the identity and the specified neighbor, so \(P_k gP_k=0\) for each unwanted term.
The denominators are units modulo \(p\) and the bordered Schur complement reduces to one.
Analytic invertibility forces rank at least \(\tau(P_k)\) on the compressed corner.
The limit gives \(1/(d+1)\ge1/(2s-1)\), also for \(s=1\).
Thus the evaluation rings agree and the reverse matrix identity for \(Y(XY)^{-1}X\) descends to the residue field.
Multiplication matrices and a finite residue extension preserving one nonzero coefficient give stable finiteness in every field of that characteristic.
In characteristic zero the finitely many coefficients generate a finite extension of a rational function field over \(\mathbb Q\).
Choose algebraically independent complex values on a transcendence basis, extend to splitting fields by Hun74 and restrict.
Support trace equality in the finite matrix von Neumann algebra gives the reverse identity there.

I found no unresolved source or attribution issue for these uses.
I checked the external inputs at the stated scopes, using the retained source units for the analytic foundations, CD11, ES05 and the residue field assertion.
In particular BCV24 p. 33 excludes attainment at \(1/2\), which suffices without the strict inequality for the supremum printed there.
I used the recorded corrections to the compression estimates and did not independently audit the full compression, expander decomposition, effective fibre product or analytic foundation proofs.
I did not execute the search for an even rank, produce a presentation for a particular machine, or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0590_v1.md#decision-initial) | Open decision of 2026-12-14T09:59 UTC and the selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0590_v1.md#statement) | Single group, uniform family, fixed word, finite quotients, recognition, mixed products, iterated wreath products, rational evaluations and optional forbidden list. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0590_v1.md#argument) | Whole proof through (1)–(5), including both time branches, effective convergence, all disjuncts, detection, all primes and the limits of the result. |
| [Finding](#finding) | [C585](../../claims/Yin_C_A0585_v1.md#decision-reviewed-nielsen-action) | Finite search, Nielsen expansion, congruence representations, word bound and two coloring implications as in [R531](Yin_R_A0531_v1.md#finding). |
| [Finding](#finding) | [C586](../../claims/Yin_C_A0586_v1.md#decision-reviewed-finite-coloring-graphs) | Both algorithm outcomes, graph presentation and kernel, polynomial complexity, marker, exact model and obstruction as in [R532](Yin_R_A0532_v1.md#finding). |
| [Finding](#finding) | [C588](../../claims/Yin_C_A0588_v1.md#decision-reviewed-mixed-finite-graphs) | Exact coloring, finite models of the whole group, filtrations and ranks on mixed products with repetitions as in [R534](Yin_R_A0534_v1.md#finding). |
| [Finding](#finding) | [C589](../../claims/Yin_C_A0589_v1.md#statement) | Cyclic HNN extensions, translated generators, embedding, presentation, word algorithm and mixed product implication as in [R535](Yin_R_A0535_v1.md#finding), with (4) checked here. |
| [Finding](#finding) | [C589 argument](../../claims/Yin_C_A0589_v1.md#argument) | Direct inspection at unfiltered Git blob `f702f17c84057ea21e066687d4e22267343820f6`, independently of adoption of the review. |
| [Finding](#finding) | [BHMS13](../../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | ArXiv v1, Theorem 3.7 on the given finite tuple set with all pair projections of index one. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Vertex inclusions, reduced paths, tree action and the smaller vertex for \(v_1\) by [DW13 v3](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), pp. 23, 25–26. |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Shift models and subgroup restriction, also the [finite extension argument](../../claims/Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups). |
| [Finding](#finding) | [C580](../../claims/Yin_C_A0580_v1.md#decision-reviewed-simultaneous-detection) | Simultaneous test (4) on a countable list and passage to finite tables as in [R528](Yin_R_A0528_v1.md#effective-tests-and-the-diagonal-program). |
| [Finding](#finding) | [C575](../../claims/Yin_C_A0575_v1.md#effective-tests-and-the-universal-marked-quotient) | Equation (5) with the Gram mass bound and degree divisibility. |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Sofic extra factors, restriction of scalars and [realizable three-adic tests](../../claims/Yin_C_A0559_v1.md#testing-all-three-adic-factors-effectively), including [ConND, Theorem 4.1](../../literature/pdf/ConND.pdf#page=6). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial tests (2)–(3) with the omitted zero and the formal coefficient bound. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Parts 1 and 3 with common constant zero, algebraic ranks and fixed complex word matrices as in [R418](Yin_R_A0418_v1.md#finding). |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | ArXiv v2, Theorem 5, kernel omission and the [p. 17 correction](../literature/ES05/Yin_U001.md#columns-of-the-finite-approximation), also the [permutation proof in C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes). |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Both wreath tests, finite permutation construction, quantitative bound and stable finiteness at each prime as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C495](../../claims/Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable) | Nonenumerability of nonhalting on empty input, also the [stabilizer tests](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) and [strategy recovery](../../claims/Yin_C_A0495_v1.md#recovering-a-quantum-strategy-in-the-limit). |
| [Finding](#finding) | [L1](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | [LL18 v3, Theorem 2.3(3)](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) for complex coefficients and torsion-free powers. |
| [Finding](#finding) | [BCV24 U001](../literature/BCV24/Yin_U001.md#bcv24-u001) | [ArXiv v1](../../literature/pdf/BCV24.pdf#page=20), Definitions 2.24, 2.27, Theorem 2.31 and pp. 26–29, 32–33 for effective data, the empty-input convention and the weak threshold under the recorded compression qualifications. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=286) | V, Theorem 3.8, printed p. 260, for splitting fields of the minimal polynomials over the chosen rational function field. |
| [Finding](#finding) | [C493](../../claims/Yin_C_A0493_v1.md#argument) | Component comparison, ultraproduct estimate and threshold for unweighted actions using [AT26](../../literature/pdf/AT26.pdf#page=4), Theorem 2.5, Lemmas 3.2, 3.4, 4.2 and Proposition 4.5. |
| [Finding](#finding) | [C556](../../claims/Yin_C_A0556_v1.md#argument) | Nested order comparison and conjugation, [BJ26 Lemma 2.1](../../literature/pdf/BJ26.pdf#page=4) and [odd powers in C553](../../claims/Yin_C_A0553_v1.md#odd-roots-for-two-approximate-actions). |
| [Finding](#finding) | [C576](../../claims/Yin_C_A0576_v1.md#comparison-of-the-central-orders) | Positive ties, shears and pattern extraction in (5)–(8) on the integral clique. |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates) | Property (T) from [EJZ10 v2](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1), Theorem 1.1 and [Sha99](../../literature/pdf/Sha99.pdf#page=9), Theorem 2.1, and [triangular group amenability](../../claims/Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter). |
| [Finding](#finding) | [AFV08](../../literature/pdf/AFV08--arxiv-v4.pdf#page=2) | ArXiv v4, Theorem 1 in the fixed rank, with [Sch08 v1](../../literature/pdf/Sch08--arxiv-v1.pdf#page=7), Theorems 3.5 and 5.2 for the word algorithm. |
| [Finding](#finding) | [FV01](../../literature/pdf/FV01.pdf#page=30) | Equation (26) used in the [presentation of C558](../../claims/Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients). |
| [Finding](#finding) | [AM15](../../literature/pdf/AM15--arxiv-v3.pdf#page=7) | ArXiv v3, Theorem 2.2, support and deletion in the graph product. |
| [Finding](#finding) | [C577](../../claims/Yin_C_A0577_v1.md#the-permutation-model) | Indexed loop readings and finite equivariant completion in C588. |
| [Finding](#finding) | [CD11](../literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 at infinite cyclic edges, including the cyclic input for the limit. |
| [Finding](#finding) | [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) | Filtered kernel detection and the tensor and quotient conditions on the vertex product. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Journal Corollary 1.2(4), discrete groups, and the [sofic approximation conventions](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Finite index, amenable actions and (5) with rank closed edge rings using the [two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel). |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | Equation (2) for the trivial and infinite cyclic subgroups with sofic coefficients. |
| [Finding](#finding) | [C460](../../claims/Yin_C_A0460_v1.md#transfer-across-amalgamated-products) | Fixed subgroup comparison with independent mixed indices, using [ES10 v2](../../literature/pdf/ES10--arxiv-v2.pdf#page=2), Theorem 1 for finite common subgroups. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#ranks-on-the-interval) | Rank differences for each doubling and shift extension in the mixed products. |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#statement) | Conjugate nullities and analytic invertibility of pivots invertible after reduction. |
| [Finding](#finding) | [C584](../../claims/Yin_C_A0584_v1.md#restriction-to-the-kernel) | Saddle identity (1) on the effective supports with [HS07 triangular factorization](../literature/HS07/Yin_U001.md#bounded-triangular-factorization). |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Inverses and shears using the [HS07 logarithmic ring](../literature/HS07/Yin_U001.md#affiliated-logarithms). |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Theorem 10.34.1(1), finite residue extension for the final specialization. |
