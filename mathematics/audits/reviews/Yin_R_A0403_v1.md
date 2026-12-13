---
author: Yin
---

# Independent review of injective determinant obstructions and uniform nullity estimates

## Uniform nullities

At 2026-12-13T08:39 UTC I concluded for Yin that the entire [statement](../../claims/Yin_C_A0461_v1.md#statement) follows from the [argument](../../claims/Yin_C_A0461_v1.md#argument) in the [working revision dated 2026-12-13T08:34 UTC](../../claims/Yin_C_A0461_v1.md#decision-uniform-nullities).
I was a separate reviewing agent with no role in the development or repair of the proof.
I received the objective, the fixed candidate and the location of the author manuscript without a development discussion, draft, defense or earlier verdict on this candidate.
I reconstructed the branches and reported my initial findings before consulting the earlier reviews cited below.
I reused them only for the indicated unchanged inputs and checked the extensions to groups with torsion, the modified choices of oracles and the new deductions here.

The jump implication and the forward uniformity argument use failure of complex strong Atiyah in the torsion-free class.
The class of all finitely generated groups needs no such assumption.
The comparison of the two determinant-class assertions is unconditional in each class, allowing the group to change.

### From a jump to small positive spectrum

Both classes are closed under finite direct products and adjoining an infinite cyclic direct factor.
The [coefficient reduction](Yin_R_A0391_v1.md#products-with-the-limit) therefore applies to the jump by contraposition, with the extra copies of the limit group kept fixed and the product markings separate.
Passing to the adjoint square preserves the kernel for rectangular inputs.
For the resulting square integral matrix \(Y\) the trace moments decrease to nullity, so the limit superior along the sequence is at most the nullity at the limit.
A jump then forces a strictly smaller limit inferior.
One can first choose a dyadic \(d\) between this lower value and the limiting marking's nullity, then a rational \(\varepsilon>0\) with room for \(2\varepsilon\) above \(d\).
Infinitely many terms have nullity below \(d\).
Even at either extreme of the possible nullities, \(0<d<N\).
No algorithm must recover the limit or identify this subsequence.

In the torsion-free case I used the [fixed word problem finding](Yin_R_A0356_v1.md#fixed-word-problem) for the existence of the half-trace projection at word problem bounded by \(0'\).
In the unrestricted class \((1+g)/2\) for the generator of the order-two group is such a projection with decidable word problem.
The \(2^b\) products of the projections and their complements on \(b\) different factors are pairwise orthogonal, sum to the identity and have trace \(2^{-b}\) by product trace.
Among their \(N2^b\) diagonal copies one can choose exactly \(2^bd\) of them.
The resulting projection has nullity \(N-d\) for the unnormalized matrix trace.
The [Schur realization in the range proof](Yin_R_A0201_v2.md#all-real-nullities) preserves this nullity since the auxiliary diagonal block is a unit in the affiliated algebra.
The matrix size can increase in this step.
Only the nullity of the integral supplement \(Z\) enters the dimension count.

Inclusions into products and free products preserve spectral measures by replication on right cosets with the group trace evaluated in the identity coset.
For a bounded matrix with \(h\) inputs the new row \((1,w,\ldots,w^{h-1})\) has rank one on every nonzero scalar matrix projection \(Q\), since a nonzero column of \(Q\) gives a nonzero polynomial with finitely many zeros on the circle.
If the stacked kernel is nonzero, its expected support over the trivial edge is such a projection.
The [two-row identity](Yin_R_A0020_v13.md#whole-finding) then bounds the new nullity by the old one minus one.
The converse bound follows from the row size, and zero is always a lower bound.
That identity applies to arbitrary vertex groups and rectangular bounded matrices.
Using a fresh free cyclic factor each time gives \(\nu(W)=\max(0,\nu(Y)-d)\) after \(N\) rows, including equality at \(\nu(Y)=d\).

Write \(F_Y(v)=\operatorname{tr}\mathbf1_{[0,v]}(|Y|)\).
The direct sum of this spectral subspace with \(\ker Z\) has dimension \(F_Y(v)+N-d\).
The closure of the image of this sum under the added rows has dimension at most \(N\).
On their common kernel there, \(W\) has norm at most \(v\) because only the original \(Y\) output can survive.
The [spectral comparison](Yin_R_A0390_v1.md#injective-determinants) applies also at an atom at \(v\), since the strict reverse norm inequality holds on the spectral interval \((v,\infty)\) for every nonzero vector.
For \(\nu(Y)\le d\), faithfulness gives injectivity of \(W\).
Thus \(b_W(v)\ge F_Y(v)-d\), and \(b_{W^*W}(v^2)=b_W(v)\) gives (2) by \(v^2\le v\).

I checked the change of group class in the [prescribed-distance construction](Yin_R_A0389_v1.md#rank-jumps).
In each HNN extension projection onto the free generators exhibits free lists, as the reduced runs at different indices leave nonzero intervening powers.
Membership uses equality with the recovered lift in the base for both lists, including when a syllable projects trivially.
Killing the original group and sending \((a,x,y)\) to \((x,x,1)\) or \((1,1,y)\) respects the defining relations and gives the cyclic retractions.
The old interval retracts onto the neighbors of the new endpoint by killing the opposite parity, and the incident amalgam retracts onto the same free list by killing the shared endpoint.
Comparison with the image under these retractions supplies membership and rewriting for the finite amalgam normal forms.
Collecting shifts leaves only a finite interval to test at height zero.
These embeddings and word algorithms impose no restriction on the orders of the elements in the original groups.
Ignoring the tree argument when torsion is allowed affects only the torsion conclusion.

I used the [interval review](Yin_R_A0390_v1.md#injective-determinants) for the linearization, the two boundary equations, the Schur comparison with possibly unbounded inverse and the trace calculation.
Only the lamp projection and the embeddings just checked are needed for these steps.
The interval with \(j\) open edges has no free boundary variables, and summing the origin positions gives one block trace with weight \(2^{-j-2}\), including \(j=0\).
The fixed expression for the rational projection supplies a fixed denominator \(a\), so squaring after clearing gives the same admissible scale \(c=a^2\) for every sequence.
The extra direct factor encoding \(X\) by array commutators retains the spectral law and yields the reverse word problem reduction.

With \(A=W^*W\), both \(T\) and \(c\) can therefore be fixed before choosing \(X\) and \(u_j\).
For \(v_j=u_j/c\), the strict comparison \(N(1-v_j^2/D)^{k_j}<\varepsilon\) is a terminating rational search.
The first moment inequality holds on a tail of the separated subsequence by finite word tests, and on any such term some later moment is below \(d\).
Failure of normality and, when required, of torsion-freeness is witnessed by finitely many bits.
Emptiness with a finite pattern is witnessed by an empty level of the computable binary tree.
Thus \(0'\) suffices for consistency and successive viable prefix choices once the finite moment tests have been computed.
The enlarged markings have word problems uniformly decidable in \(X\) by the product and free product algorithms.
The portion of the first moment test from \(t>v_j\) is below \(\varepsilon\), so \(F_Y(v_j)>d+\varepsilon\).
The second test makes \(A\) injective.
The interval formula now gives zero total nullity and the required mass at each \(u_j\) from its own term.
For \(u_j=2^{-4^j}\) the same integral dominates \(\varepsilon 2^{j-2}\log 2\) for every \(j\).
This proves divergence without adding overlapping masses and uses no integrality hypothesis on finitely presented groups.

### Exact matching for determinant class

For the original rectangular \(Y\) with \(N\) inputs, set \(d=\nu(Y)\).
An integral \(d\) requires only \(N-d\) zero and \(d\) identity diagonal entries, covering \(d=0,N\).
For nonintegral \(d\) the matrix itself supplies the torsion-free failure hypothesis when that class is under consideration, so the [range finding](Yin_R_A0201_v2.md#all-real-nullities) supplies a positive integral supplement of nullity \(N-d\).
In the unrestricted class a sum of \(b\) independent order-two averaging projections is positive and its kernel is the intersection of their kernels, of trace \(\delta=2^{-b}\).
The outer lamp calculation of C248 v2 then has the same starting probabilities \(\delta^2(1-\delta)^j\) and block dimensions four or five.
The central commutator test still uses an infinite-order central generator in the separate array factor.
For \(b\ge1\) every selectable weight is bounded by the remaining tail, so the available interval is \([4\delta,5\delta]\).
For \(r=N-d>0\) choose \(b\) with \(q=r/(5\delta)\ge4\).
Then \(q\le\lceil q\rceil\le5q/4\), giving the target by that many copies of a realized block.
There is no required bound on the word problem of this supplement.

The previous row calculation at equality gives an injective integral Gram matrix \(A\) with \(b_A(v)\ge b_Y(v)\) on \((0,1]\).
Integrating there against \(dv/v\) counts \(-\log t\) once for each \(0<t\le1\) and excludes the atom at zero by nonnegative integration.
The positive log part is finite for bounded matrices of finite trace.
This proves the implication even for the zero matrix, and the other direction follows by inclusion.
Restriction to the subgroup generated by the supports also preserves the entire measure if one starts with a group without a finite marking.

### A single nullity for all finite matrices

For an oracle \(B\) as in the sample construction, the restricted direct sum has a computable numbering of the generator slots and a word algorithm using only the finitely many indicated components.
With trivial central subgroup the [countable HNN embedding](Yin_R_A0356_v1.md#fixed-word-problem) uses the negative prefix exponents in the free projection to recover finitely many indices and tests the lifted word in the base.
It gives computable words for all generators even with trivial or repeated labels.
Torsion control is needed only in the torsion-free branch.
For the finite alphabet, copying each occurrence separately permits \(a_jv-w=0\) and each final sum to use just one letter per entry.
Successive left multiplications read a monomial from the right.
The original inputs give a bounded coordinate inverse to the kernel graph, so polar decomposition preserves dimension, also for zero rows or unused inputs.

The two shifts and the generators at the three lamp origins generate the shift extension.
Word tests use finite support and the word algorithm for \(P\).
Any element of finite order projects trivially to the shifts and hence is trivial if the base is torsion-free.
The product trace applies to different sites and different lamp factors, with repeated line bits agreeing along the other axis.
Nonzero net translation has zero trace.
This identifies the trace on finite sums of products and shifts with the expected diagonal trace at the origin, and bounded spectral approximation extends it to kernel projections.
The separate \(H\) factor acts on each site.

Almost surely the origin belongs to a finite rectangle, since the four infinite open rays each have probability zero.
The same holds simultaneously at all sites by countability.
The left cut in (4) makes the first \(v\) in each row equal to the first summand, and the recurrence gives the successive partial sums of that row on the constant column inputs.
The last cut requires their total to be zero.
This includes width or height one, and leaves no free \(v\)'s.
The finite graph and its coordinate inverse are bounded on each block.
There is no need for a common bound on the inverses of different parametrizations since kernel projections are orthogonal and split over blocks.

At a prescribed corner the line events require \(n+1\) and \(m+1\) specified bits.
The ordered index pattern adds \(lmn\) specified bits independently of the cuts.
Each origin position has the same weight, and translating all positions to this corner sums exactly the diagonal entries of the block projection.
This gives (5) without an extra area factor and preserves repetitions even for identical letters.
As a check, \(\sum_{m,n\ge1}mn2^{-m-n-2}=1\).
The upper bound \(n\) for each nullity gives total bound \(1/2\).
In this majorizing sum the part with \(n>L\) equals \((L+2)2^{-L-2}\), and the part with \(m>L\) equals \(2^{-L-1}\).
Their sum gives an effective tail bound outside \(m,n\le L\).

The lamp indicators lie in the division closure, and all their inverse gates remain defined after inclusion.
Schur elimination thus gives one group-ring nullity, with denominator clearing and an adjoint square in the integral case.
For complex entries [C449 (2)](Yin_R_A0391_v1.md#products-with-the-limit) requires only one individual reduction for this whole matrix.
Each auxiliary direct power and cyclic extension has word problem decidable in \(B\), so \(\mathsf C\) makes that single real computable in \(B\).
With one pattern omitted, the computable tail and upper estimates on finite sums give upper approximations to the remaining real.
Subtracting these from lower estimates of the total and dividing by the specified positive weight gives uniform lower estimates for the chosen nullity.
Arbitrarily small weights affect the required precision only.

### Fixed complex constants

For computable letters the moments provide uniform upper estimates by taking rational upper bounds at increasing precision and running minima.
For an arbitrary fixed tuple \(z\), the \(B\)-computable numbers form a field \(k_B\), with division by a specified nonzero number using a search for a positive modulus lower bound.
Finite generation of the ideal of \(k_B\)-relations of \(z\) gives finitely many coefficient algorithms.
Strict nonvanishing of each such polynomial can be certified on rational boxes by interval bounds, making the nonempty zero set \(V\) effectively closed in \(B\).
The [chart and rank review](Yin_R_A0388_v1.md#computable-traces) applies to \(V\) and to the nonempty rational rank sublevels of each polynomial family.
The entries in the family are polynomial before taking adjoints, and conjugation enters only in the real moment estimates.

In any fixed degree the evaluation rows on a Zariski dense set of \(k_B\)-points of a sublevel span a space generated by finitely many such rows.
Gaussian elimination over \(k_B\) gives a basis over \(\mathbb C\) of the vanishing polynomials in that degree with coefficients in \(k_B\).
If the sublevel contains \(z\), all these basis polynomials vanish on \(V\), so every defining equation vanishes there.
Rational separation of ranks proves that the rank at \(z\) is maximal on \(V\).
The same separation and closedness show that it is the supremum along one fixed \(B\)-computable Zariski dense sequence in \(V\).
Running maxima of lower moment estimates over these points, exponents and precisions are uniform over all the matrices.
Subtracting from the input size yields the needed upper nullity estimates.
The sublevel charts were used for existence of points only.
Only the finite data for \(V\) enter the algorithm, and no enumeration of the field or test of equality between arbitrary complex constants is needed.

### Choice of oracles and diagonal argument

In the relative basis argument, the divergence condition at a specified input is effectively closed in \(X\), since a halting computation consults finitely many bits of the path.
Each nonempty restriction has a finite description relative to \(X\) once the preceding choices are fixed.
In the other case the halting cylinders for each input together with the complement cylinders cover binary sequence space.
A search in \(X\) finds a finite cover, and at least one halting cylinder is used since the class is nonempty.
The largest output on the halting cylinders of this cover bounds the program on the current class at this input.
Compactness gives a point in all the nested classes.
For a program total at that point its divergence restriction could never have been selected at its stage.
This gives a pointwise majorant for each total function individually, with no uniform selection of majorants required.

The countably many marked coordinates can be interleaved into one binary sequence.
For each triple, dovetail the searches over the given sequence, \(m\) and precision to certify a strict inequality (6).
A first certificate fixes only that coordinate to an actual member of the sequence, whose bits can be read in \(X\).
The resulting forbidden bits are enumerable in \(X\), the constraints on distinct triples do not conflict, and every unrestricted coordinate may take a trivial marking.
The extra torsion-free coordinate comes from a nonempty class of C414 (3), whose finite index can be fixed by the failure assumption.
This product is therefore nonempty and effectively closed relative to \(X\).

At the chosen path \(B=X\oplus Z\) reads all selected word problems.
For the extra coordinate, \(\mathsf C\) applied to the Gram matrix computes \(\alpha\) in \(B\).
The selected branch of C414 needs no low oracle once this number and the word algorithm are available.
Indeed \(1/64\le\delta=\alpha^6<1/56\), so \(4\delta<1/14<5\delta\).
The rounding tolerance \(1/8\) in C414 (5) keeps the next remainder in \([0,1]\) on either choice.
It gives \(B\)-decidable digits, hence the array word algorithm in \(B\).
Seven copies and the complementary free factors supply the actual half-trace projection in the rational division closure.
For groups allowing torsion the order-two seed is independent of \(X\).

Using (5) one can now search in \(B\) for a moment index with error strictly below \(2^{-k}\) at each selected coordinate.
The function is total on triples and can be extended by zero on invalid codes.
Take an index \(e_0\) for an \(X\)-computable pointwise majorant.
On \((e_0,A,k)\) its output \(b\) gives error strictly below \(2^{-k}\) on that coordinate by monotonicity.
Any success of (6) for this triple would force the same coordinate to satisfy \(h_b-\nu\ge h_b-h_m>2^{-k}\), a contradiction.
There is no circular choice since the coordinates already include every program index.
For each \(m\) the two finite moments are continuous in the marking with the same formal norm bound, so \(h_b-h_m\le2^{-k}\) extends to the closure.
Letting \(m\) increase proves (3) without assuming continuity of nullity.
The sum of absolute formal coefficients bounds the norm by the triangle inequality, and rational upper bounds suffice for computable constants.
The \(0'\)-selection from all consistent finite patterns gives a dense list at any fixed length.
Conversely the constant sequence with oracle its own word problem gives a computable approximation to the nullity by finite word tests.

For arbitrary fixed letters on the original sequence the proof obtains upper approximations using \(k_X\) and its own \(V\).
The sample calculation over \(B\), using just the extra seed choice when necessary, computes the values and hence a stage where these decreasing \(X\)-upper estimates are within any specified positive tolerance.
Pointwise domination of this stage function supplies an \(X\)-algorithm for values.
This uses no moment calculation at the possibly uncomputable tuple and supplies no rate for those moments.

### Source coverage and limits

I checked the [Hir14 author manuscript](../../literature/pdf/Hir14--author.pdf#page=31), title page and pp. 30–31, including the rendered statement and preceding definition on p. 31.
Theorem 3.13 attributes the unrelativized hyperimmune-free basis theorem to Jockusch and Soare.
The strict pointwise majorant in the definition follows by adding one to a weak majorant.
The relative form is proved in the candidate and checked above.
I did not inspect the original Jockusch and Soare proof.
The [published book record](https://dblp.dagstuhl.de/rec/books/daglib/0036095.html) gives a different subtitle and pp. I–V, 1–214, whereas the author manuscript ends on p. 199.
This comparison concerns the editions as a whole and supplies no theorem locator in the published edition.

For the field \(k_B\) I checked [Stacks, Lemma 10.31.3](https://stacks.math.columbia.edu/tag/00FO) and the [retained section](../../literature/pdf/The26b/00FM--20261101.html#00FO) cited through C_F0091.
The finite type assertion applies over any field and hence to this polynomial ring, independently of any effective presentation of the field.
I accept the lemma at statement and applicability level.
For the determinant I used the [corrected Luc22 convention](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) and the C448 review of arXiv v2, pp. 22–23, Definitions 14.7, 14.11 and 14.14.
Inversion of group coordinates and transposition with inversion of the group letters convert the row convention to left convolution on columns and preserve the identity trace.
The prior findings supply their recorded source checks only.
I did not repeat the underlying external proof audits or the development literature search.
The source evidence suffices for the stated uses.

The [small positive determinants](Yin_R_A0376_v1.md#rational-determinants) vary the integral data and impose no obstruction by themselves to a rate allowed to depend on the whole matrix.
The earlier compactness argument of C447 gave uniform convergence separately for each fixed matrix.
A failure of (3) under the stated class assumptions would refute \(\mathsf C\), and the [projection trace implication](Yin_R_A0388_v1.md#computable-traces) then excludes complete deletion in the torsion-free branch.
This review finds no constructed jump or failure of (3) and gives no completion verdict on [complex strong Atiyah](../../tasks/Yin_T_A0001_v1.md#contract) or [complete deletion](../../tasks/Yin_T_A0003_v3.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Uniform nullities](#uniform-nullities) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Uniform nullities](#uniform-nullities) | [Statement](../../claims/Yin_C_A0461_v1.md#statement) | Both classes, all jump and determinant conclusions, oracle quantifiers, uniform rates and the two fixed-coefficient extensions. |
| [Uniform nullities](#uniform-nullities) | [Argument](../../claims/Yin_C_A0461_v1.md#argument) | Whole proof (1)–(6), both supplements, embeddings, torsion, spectral bounds, rectangles, field of definition, relative basis argument, diagonalization, comparisons and limits. |
| [Uniform nullities](#uniform-nullities) | [Determinant convention](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Corrected nonnegative parameter and punctured integral for bounded rectangular inputs. |
| [Uniform nullities](#uniform-nullities) | [Countable embedding](../../claims/Yin_C_A0414_v1.md#the-common-ambient-group) | Trivial central subgroup, arbitrary word oracle and omission of torsion control in the unrestricted case. |
| [Uniform nullities](#uniform-nullities) | [Spectral tests](../../claims/Yin_C_A0414_v1.md#the-spectral-tests) | Existence of a successful closed class and the bounds on the selected nullity. |
| [Uniform nullities](#uniform-nullities) | [Half projection](../../claims/Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | Ordinary jump bound and the selected case given the word oracle and an algorithm for the nullity. |
| [Uniform nullities](#uniform-nullities) | [Word tests](../../claims/Yin_C_A0447_v1.md#word-tests-and-traces) | Moment limits, effectively closed classes, consistency and paths with or without the torsion-free axiom. |
| [Uniform nullities](#uniform-nullities) | [Distances](../../claims/Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | Both lift tests, retractions, embeddings, shift and uniform word algorithms. |
| [Uniform nullities](#uniform-nullities) | [Interval operator](../../claims/Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) | Fixed template and scale, endpoints, trace weights, positive Gram matrix, exact word degree and applicability with torsion. |
| [Uniform nullities](#uniform-nullities) | [Spectral estimate](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational inequality on closed subspaces and the Schur comparison. |
| [Uniform nullities](#uniform-nullities) | [Logarithmic integral](../../claims/Yin_C_A0448_v1.md#individual-finiteness-forces-uniform-bounds) | Integration over small positive singular values, including divergence. |
| [Uniform nullities](#uniform-nullities) | [Integral realization](../../claims/Yin_C_A0248_v2.md#statement) | All nonnegative nullities under torsion-free failure, including the exact complement. |
| [Uniform nullities](#uniform-nullities) | [Lamp trace](../../claims/Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions) | Independent sites, expected diagonal trace, interval formula with order-two lamps and adaptation to the plane. |
| [Uniform nullities](#uniform-nullities) | [Schur realization](../../claims/Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) | Formula (7), interval coverage by block sums, auxiliary units, clearing denominators and nullity preservation. |
| [Uniform nullities](#uniform-nullities) | [Free rows](../../claims/Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) | Formula (8) for bounded rectangular matrices, iterated with fresh generators. |
| [Uniform nullities](#uniform-nullities) | [Two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Formula (4) over the trivial edge for arbitrary vertex groups. |
| [Uniform nullities](#uniform-nullities) | [Coefficient reduction](../../claims/Yin_C_A0449_v1.md#statement) | Integral jump on products with the limit and individual computation of one complex nullity. |
| [Uniform nullities](#uniform-nullities) | [Polynomial basis theorem](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Stacks, Lemma 10.31.3 over the field of oracle-computable complex numbers. |
| [Uniform nullities](#uniform-nullities) | [Charts](../../claims/Yin_C_A0446_v1.md#an-algebraic-set-given-by-its-open-complement) | Finitely many charts for a fixed effectively closed algebraic set and existence of dense computable points. |
| [Uniform nullities](#uniform-nullities) | [Rank sets](../../claims/Yin_C_A0446_v1.md#all-ranks-on-fixed-supports) | Polynomial substitution, algebraic rank sublevels, effective closedness and lower moment estimates. |
| [Uniform nullities](#uniform-nullities) | [Deletion](../../claims/Yin_C_A0446_v1.md#statement) | Individual computability required by complete deletion for torsion-free groups. |
| [Uniform nullities](#uniform-nullities) | [Hyperimmune-free basis theorem](../../literature/pdf/Hir14--author.pdf#page=31) | Definition and Theorem 3.13 on p. 31 in the author manuscript for attribution. |
| [Uniform nullities](#uniform-nullities) | [Small determinants](../../claims/Yin_C_A0434_v1.md#statement) | Comparison with varying integral data only. |
| [Uniform nullities](#uniform-nullities) | [Earlier obstruction](../../claims/Yin_C_A0448_v1.md#statement) | The extra finite-presentation hypothesis of (3) there. |
| [Uniform nullities](#uniform-nullities) | [Earlier continuity](../../claims/Yin_C_A0447_v1.md#continuity-when-projections-can-be-recovered) | Earlier uniform convergence at each fixed matrix and its hypotheses. |
