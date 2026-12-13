---
author: Yin
---

# Independent review of invariant random partitions and subgroup supports

## Invariant partitions

At 2026-12-13T02:23 UTC I independently reviewed for Yin the [working-tree candidate dated 2026-12-13T02:19](../../claims/Yin_C_A0422_v1.md#decision-invariant-partitions).
I received the fixed work, the research objective and a whole-proof review assignment in a separate context.
I had no role in development or repair and read no drafts, development dialogue or proposer defenses.
I reconstructed the argument and reported my initial findings before reading earlier review conclusions.
I then compared the unchanged inputs with the independent findings identified below.

The [argument](../../claims/Yin_C_A0422_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0422_v1.md#statement).
I found no unresolved mathematical dependency.
The kernel argument needs almost sure finiteness of the intersections, while the central coefficient calculation needs a separate finite corner for each approximation.
Neither step requires a uniform bound on the intersection sizes.

### The two actions

For a fixed partition the section of \(F\) consists of the block of \(1\), and the section of \(gF\) consists of the block of \(g^{-1}\).
Counting the two different blocks when they disagree gives twice the separation probability, unchanged under replacing \(g^{-1}\) by \(g\) by right invariance.
The return set of a pair is \(H\cap C\).
The measurable enumeration of the blocks gives a countable union of sections of finite measure, so halving the requested error suffices for (2).
For the [set action in C145](../../claims/Yin_C_A0145_v1.md#statement), use the orbits meeting the chosen finite Følner set.
These are countable, and the returns to each point are empty or a coset of a finite stabilizer.

Conversely, any nonempty finite union of the \(A_g\) has finite positive measure.
Successive hits in a subunion are independent with the restricted normalized law, and deleting the other indices preserves the equality relation among first hits.
Thus the finite partition laws are consistent, and the countable extension uses conditional probabilities on finite sets of partitions only.
In particular no conditional distributions on a general \(Y\) are required.
Right invariance follows from \(A_{gb}=b^{-1}A_g\).
By (9) the separation probability for \(1,g\) is \(\mu(F\triangle g^{-1}F)/\mu(F\cup g^{-1}F)<\varepsilon\) on the given tests.

For fixed \(g,a\), each finite-list count in the block of \(g\) and coset \(Ha\) has tail at level \(r\) bounded by
\[
  \frac{\mu\big(\{y\in A_g:\lvert\{h\in H:hay\in F\}\rvert>r\}\big)}{\mu(F)}.
\]
Indeed the first hit in \(A_g\) has the same normalized law on every list containing \(g\).
The bound tends to zero by the return hypothesis at \(ay\) and measure preservation.
For each fixed \(r\) the events on increasing lists increase to the full count event.
This proves finiteness even if the return count has infinite mean, and countability gives it simultaneously for all blocks and cosets.

### The kernel and the graph implications

I checked the operator conventions against Anantharaman and Popa, [Proposition 1.2.1](../../literature/pdf/AP18.pdf#page=11), [Theorem 1.3.6](../../literature/pdf/AP18.pdf#page=14) and [Example 5.1.1(b)](../../literature/pdf/AP18.pdf#page=71).
In countable matrix coordinates the field algebra consists of bounded operators whose entries are multiplication operators, a weakly closed condition.
The pointwise norm bound follows by testing the operator bound on indicators times a countable dense family of finite vectors.
For a \(\sigma\)-finite base one can do this on countably many pieces of finite measure.
Equivariance is preserved under weak limits by the simultaneous action.
In the identity diagonal of \(V^*V\) the term for \(a\) becomes the term for \(a^{-1}\) in \(VV^*\) after translating the base by \(a\).
Integration and summation of nonnegative terms give traciality.
If the integrated column norm vanishes, translating gives zero in all columns almost everywhere.
The identity vector gives normality, also with the base indicator in a finite corner.

Right translation preserves the interior rule \(Sa\subseteq C(a)\).
The initial support of \((I-E)P\) is \(P-(P\wedge E)\), and its final support is at most \(I-E\).
Taking traces and the union bound gives (10), with the factor \(n\) for the input coordinates.
The powers of \(PEP\) converge strongly to the meet, fiberwise and on the whole Hilbert space by bounded convergence.
By left convolution the separate block restrictions of a vector in the meet have images in mutually orthogonal block spaces.
Their sum is zero, so every restriction solves the equation.
The fixed span in (3) is right invariant because each right translation permutes the cosets \(Ha\).
Its projection belongs to \(M_n(M_G)\) by the commutant theorem above.
Its trace deficit relative to \(P\) is bounded by \(n|S|\varepsilon\) for arbitrarily small \(\varepsilon\), giving equality by faithfulness.

The projection onto the closure of the image of \(J^*P\) is \(s((J^*P)(J^*P)^*)\).
Compression deletes the coefficients outside \(H\) and hence gives the subgroup expectation by [Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146).
The vectors from (3) restrict to finite columns on \(H\).
The closed span of the right translates of each column is the closure of its convolution range.
Its range projection belongs to the matrix regular closure by relative inversion.
Their arbitrary join belongs to the rank closure by [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits).

For the countable amalgam of copies each finite test has finite image under the fold, which takes each \(Ha\) bijectively to \(Hf(a)\).
Thus the same support conclusion holds for every group-ring kernel in the amalgam.
This is the full test of [C417, part 1](../../claims/Yin_C_A0417_v1.md#conclusions), verified in [R359](Yin_R_A0359_v1.md#graphs-copies-and-the-kernel-test).
It yields equality for each finite input projection almost everywhere in the filtration parameter and gives both assertions in (4), including the algebraic tensor product.
Part 2 applies at every incidence of a connected graph with injective edge maps.
For the rank-closed coefficients the target is the regular closure of the evaluated graph, between \(R_G\) and \(E_G\).
Returning to \(R_G\) and the original vertex rings uses \(R_C=E_C\) separately at each edge.
The sum of vertex nullity groups then holds, and \(D_G=R_G\) follows if every vertex has that equality.

### The cyclic action and the compression estimate

In \(J=C_G(g)\) the first coset used by a block is unchanged by the cyclic action.
The least exponent in this coset exists by (1), and the orbit coordinate is its negative, so \(g\) increases that coordinate by one.
This gives a measurable free action with the indicated transversal.
The measure is the product with counting measure by invariance.
Commutation with the cyclic action gives (11), and partitioning the slice by the integer offsets shows that the induced bijections preserve its measure.
In particular \(g\) fixes the base and \(c(g,y)=1\).

Summing the indicator along the fibers is an \(L^1\) contraction intertwining translation since the offsets permute each integer fiber.
The sum of the translation errors of \(m\) over \(S\) is thus less than \(\eta\) if the initial separation errors are less than \(\eta/(2|S|)\).
The integer level sets have total measure one when their measures are summed.
Their summed symmetric differences give exactly the errors of \(m\), so some level of finite positive measure has total error less than \(\eta\) times its measure.
The union bound gives (12).

For \(e_D\) equivariance follows from \((bt^{-1})(ty)=by\).
The central unitary \(u_g\) commutes with every field because it acts as right translation by \(g\) and the corresponding base action is trivial.
Since \(1\in S\), both corners lie in the finite corner \(e_{SD}\).
The shift by \(a\in S\) takes sites with \(by\in D\) to sites with \(aby\in SD\).
Consequently \(A_D=Ae_D\), and \(P_D\le P,e_D\) gives \(P_D\le e_DPe_D\).
The positive contraction \(e_{SD}\operatorname{lp}(A)e_{SD}\) acts as the identity on the closed range of \(A_D\), hence dominates its range projection.
For \(r=\operatorname{rk}_J A\) the unnormalized traces satisfy
\[
 \operatorname{tr}P_D\ge n\mu_0(D)-r\mu_0(SD),\qquad
 \operatorname{tr}(e_DPe_D)=(n-r)\mu_0(D).
\]
Their difference gives (13), including \(A=0\).
The kernel here excludes the complement of the input corner.

### The phase calculation and the center

The cocycle identity gives \(c(bt^{-1},ty)=c(b,y)-c(t,y)\), so the change in \(L_z\) under simultaneous translation is a scalar on each fiber.
Conjugation preserves equivariance, the diagonal trace and both corners.
The exponent difference at the shift \(b\mapsto ab\) is \(c(a,by)\), in particular one for \(g\).
In the corner normalized by \(\mu_0(SD)\), the projections corresponding to \(D\cap\{c(a,\cdot)=l\}\) are orthogonal with the indicated normalized measures.
The scalar difference quotient for \(z^l\) has rank at most \(\min(N,|l|)\), also for negative \(l\) by invertible row and column factors, and zero for \(l=0\).
Dividing the sum by \(N\) permits dominated convergence for the fixed corner, uniformly in the lists and without a moment assumption.

I checked [C419](../../claims/Yin_C_A0419_v1.md#operations-on-the-matrices-of-differences) with [R361](Yin_R_A0361_v1.md#the-rank-estimates-and-the-cocycle-representation).
The sum, product and relative inverse rules require only a fixed finite tracial algebra and the uniform bounds for the functions used.
They apply to the compressed shifts even though these shifts need not form a representation.
The relative inverse commutes with the automorphism by uniqueness, so the rules give the bound for \(e_D I_n-\theta_z(A_D)^\dagger\theta_z(A_D)\).

Each spectral projection of the fixed corner unitary \(U=e_{SD}u_g\) commutes with every \(\theta_z(P_D)\).
Cutting by it leaves projections, and multiplying their two block diagonals on opposite sides by the invertible scalar Cauchy matrix preserves ranks.
The rank of their difference after these multiplications is bounded by the Loewner rank.
This is the [trace comparison in C419](../../claims/Yin_C_A0419_v1.md#traces-against-a-fixed-unitary).
For simple approximations of \(U^*\), the error after division by \(N\) is bounded by \(2n\) times the uniform error.
Trace preservation and \(\theta_z(U)=zU\) give the factor \(z\) in the pairing with \(U^*\).
Lists shrinking to \(1\) and \(-1\) force the coefficient to vanish, also after restoring the unnormalized corner trace.
By positivity in (13) and commutation of \(e_D\) with \(u_g\),
\[
 \mu_0(D)\lvert\operatorname{tr}_J(u_g^*P)\rvert
 \le \operatorname{tr}(e_DPe_D-P_D)<\eta\mu_0(D)r
 \quad (r>0).
\]
For \(r=0\) the trace difference is zero.
Only now is \(\eta\) sent to zero.

For a projection \(W\) over \(R_J\), use the coordinate system \(X,X'\) from [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures), checked in [R341 v4](Yin_R_A0341_v4.md#from-finite-systems-to-8).
Every central projection \(q\) commutes with the coordinate map and both kernels.
Cutting its initial and final supports by \(q\) preserves their equal traces by polar decomposition, hence
\[
  \operatorname{tr}(qW)=\operatorname{tr}(q\pi_{\ker X})
                          -\operatorname{tr}(q\pi_{\ker X'}).
\]
The auxiliary term is zero when there are no auxiliary inputs.
Simple approximation now gives the same difference with \(q\) replaced by \(u_g^*\), and both terms vanish.
This uses the identity on cuts without assuming that either cut kernel has vanishing coefficient separately.
For projections, \(\|W-W'\|_1\le\operatorname{rk}(W-W')\) since the difference is a selfadjoint contraction.
Taking supports of rank approximants as in C417 therefore gives the result on \(E_J\).

By the [coset calculation checked in R361](Yin_R_A0361_v1.md#coefficients-of-center-valued-dimensions), amplification preserves the regular operations and multiplies ranks by \([G:J]\), so it applies also to \(E_G\).
The diagonal blocks for the cosets \(bJ\) read the coefficients at \(bgb^{-1}\), once each.
Averaging gives the coefficient of the orthogonal projection onto class functions, proving (5).
Infinite classes already have zero coefficient by square summability.
Under torsion-freeness the given tests for nonidentity finite classes thus give constant center-valued dimensions.
The [last implication in C417](../../claims/Yin_C_A0417_v1.md#center-valued-comparison), checked in [R359](Yin_R_A0359_v1.md#center-valued-comparison-and-the-three-questions), starts from this constancy alone.
At the trivial quotient in [C409](../../claims/Yin_C_A0409_v1.md#free-quotients-and-amenable-kernels), every central character reads the same nullity group.
This yields \(d(G)=\iota(R_G)\), including infinity.
For finite \(d(G)\) there is one block since every central block projection is constant.
Its size is the reciprocal of a minimal projection trace by the coordinate formula, and its identity belongs to \(D_G\), giving equality by [C412, condition 2](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring).

### The two constructions

For (6), replacing all labels by their right translates applies a common affine isometry to the scaled points.
For a sublist the larger Gaussian densities factor into the sublist densities and a common normal density in orthogonal directions.
Scaling the vertical variable by that positive factor and integrating it out preserves every nonempty membership pattern.
This verifies consistency of the full laws, including repeated points and dimension zero.
For separation distance \(b\), the overlap \(p\) equals twice the upper standard normal tail at \(b/2\), by splitting at the bisector.
It is at most \(\exp(-b^2/8)\) by the geometric mean bound.
The collision probability \(p/(2-p)\le p\) tends to one as \(b\) tends to zero.
Thus any fixed positive scale gives summability on \(H\) by (6), and a sufficiently small one fits the finite tests.

For (7) the action on walls is induced by translation of both parts.
Finite-list separation patterns are measurable and the nontrivial ones have finite total measure by the finite union bound.
Restriction groups disjoint Poisson counts into independent Poisson sums and discards the trivial pattern.
Inversion of the orbit labels gives right invariance.
Equality in the partition is precisely absence of a separating count, giving \(\exp(-s w(h))\).
In both constructions summability gives finite expected size of \(C(1)\cap H\).
Right invariance gives finiteness of \(C(a)\cap Ha\) for all \(a\) almost surely, and any nonempty block intersection contains such a member.
Subexponential ambient growth bounds the shell contribution eventually by \(\exp(tC-tcj/2)\) for every \(t>0\).
Positive stable length bounds the number of powers in each ambient ball by a linear function of the radius, using symmetry between opposite powers.
No bare properness condition is used.

### Amenability, relative property (T) and conjugation

Restricting to \(H\) gives finite blocks.
Translating the summand at \(a\in C(1)\) of the average of \(b\) by \(a^{-1}\) gives the expectation of \(b(1)\mathbf 1_{\{a^{-1}\in C(1)\}}/|C(1)|\).
Summation gives \(\mathbb E b(1)\), arbitrarily small for each finite test.
On a finite block the total symmetric difference ratio is twice this block average, yielding the [Følner condition](../literature/Bar19/Yin_U001.md#amenability-and-finite-support-conventions).

For infinite \(H\), normalized indicator vectors have squared displacement \(\mu(aF\triangle F)/\mu(F)\).
The return condition and dominated convergence on \(F\) give coefficients tending to zero along \(H\) outside finite sets.
Countability allows exhausting tests with summable square roots of the errors.
On each tensor tail the telescoping bound gives strong convergence first on finite stages and then everywhere by the uniform norm bound.
Applying it to inverses gives unitary limits, and multiplication passes to the limit.
For any finite-stage unit vector the coefficient at \(h_i\) factors through the \(i\)-th reference coefficient once \(i\) is beyond that stage.
Its modulus is then at most \(1/2\), incompatible with approximation of an \(H\)-fixed unit vector since the coefficient error is bounded by twice the norm error uniformly in \(h_i\).
The direct sum has no such vector and has almost invariant tail vectors.

For the [families in C419, (2)](../../claims/Yin_C_A0419_v1.md#families-of-representations), the two diagonal actions define a unitary representation on the normalized trace Hilbert space.
The finite geometric series for \(C_N\) uses \((w_j/z_i)^N=-1\), giving a product of two unitary Fourier matrices with diagonal phases.
Right multiplication of the displacement by the second diagonal gives \(2/N\) times the Loewner matrix.
Its operator norm before this multiplication is at most two, so the normalized squared Hilbert norm is at most \(4\ell_N/N\).
For \(k=\chi(h)\ne0\) the exponent at \(h^{N/|k|}\) is \(\pm N\).
The common unitary part cancels on the scalar matrix and the two phases are opposite.
Adding the trivial summand makes the coefficient zero while preserving almost invariance.
A subsequence with summable displacements on each fixed group element gives the same tensor argument.

For (8), writing \(h'=aha^{-1}\), the identity \(v_z(a)v_z(h)=v_z(h')v_z(a)\) gives the exponent \(\chi(h')-\chi(h)\) with the stated sign.
If this difference is nonzero the two eigenvalue lists are disjoint for all multiples \(N\) of its absolute value, including when \(\chi(h)=0\).
Every cross pair of unit vectors is then orthogonal.
The squared displacement of \(C_N\) at \(a\) equals \(2\sum_{ij}|(C_N)_{ij}|^2/N=2\), a contradiction.
For the semidirect product example the level shift loses and gains one level out of \(m\), and the unit translation shifts level \(j\) by \(2^{m-j}\) places in an interval of length \(2^{2m+1}+1\).
The same estimates hold for inverses, and conjugating translations gives all dyadic translations.
These tests give (2) by the regular action, whereas doubling the generator of \(H\) contradicts (8) for every nonzero exponent.

### Source coverage and limits

I found the source coverage adequate for these uses.
I read [Manasse, McSherry and Talwar, §1](../../literature/pdf/MMT10--author-20080702.pdf#page=2) for the intersection-to-union probability.
The title page is dated July 2, 2008 and the [Microsoft Research listing](https://www.microsoft.com/en-us/research/publication/consistent-weighted-sampling/) gives MSR-TR-2010-73 in June 2010.
The general measure-space sampling and the almost sure coset conclusion are proved locally.

I read Mukherjee and Recke, arXiv:2303.17429v3, [Lemma 3.6 and its construction](../../literature/pdf/MR26--arxiv-v3.pdf#page=21), [Theorem 3.7](../../literature/pdf/MR26--arxiv-v3.pdf#page=23) and [Theorem 4.3](../../literature/pdf/MR26--arxiv-v3.pdf#page=33) at the cited comparisons.
Their Cayley graph results concern finitely generated groups.
The void probability bounds bond connectivity from above because every open path must avoid every separating wall.
The partition calculation gives equality for its own event and works directly on finite lists.
The relative property (T) comparison uses the same representation definition, with the obstructions proved here for countable groups.
I checked the cited operator algebra statements in the Anantharaman and Popa draft and used the recorded source inspections for the unchanged project inputs.
I did not re-audit the complete external proofs or make a priority assessment.

For [A0003](../../tasks/Yin_T_A0003_v3.md#contract) I checked [C131](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) with the [independent verification in R172 v2](Yin_R_A0172_v2.md#free-factors-sources-and-limits).
The original [R165](Yin_R_A0165_v1.md#group-algebra-criterion) is a self-review.
The [epicity and dominion statements](../literature/JZ19/Yin_U001.md#epic-rank-linearization) give the tensor equalizer for \(R_G\).
Clearing the two outer legs for the same \(u\) and negating the finite-rank tuple gives the required commutator sign.
Conversely canceling those outer units after balancing recovers the equality for that \(u\).
Thus wherever \(D_G=R_G\) is obtained, the unrestricted equation detects \(D_G\) for every affiliated input, including unbounded inputs, with existential witnesses for each finite generating marking in the contract.
The unnormalized trace agrees with [A0001](../../tasks/Yin_T_A0001_v1.md#contract).
The proof neither forces \(d(G)=1\) in general nor supplies a torsion-free example with a nonintegral nullity or a zero product of nonzero group-ring elements for [A0002](../../tasks/Yin_T_A0002_v1.md#contract).
This finding gives no completion judgment for the unrestricted Tasks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Invariant partitions](#invariant-partitions) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Invariant partitions](#invariant-partitions) | [Statement](../../claims/Yin_C_A0422_v1.md#statement) | Both action tests, (3)–(8), all group, matrix and action quantifiers, graph and center consequences, constructions and obstructions. |
| [Invariant partitions](#invariant-partitions) | [Argument](../../claims/Yin_C_A0422_v1.md#argument) | Whole proof including (9)–(13), sampling, traces, the cyclic transversal and limits, the two partition laws, tensor representations, the example and scope. |
| [Invariant partitions](#invariant-partitions) | [Rank closure](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Joins, rank limits, kernel test on the ray, graph passage at both coefficient choices and the consequences of constant dimensions. |
| [Invariant partitions](#invariant-partitions) | [Coordinates](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Coordinate image and auxiliary kernel with the trace identity on each central cut. |
| [Invariant partitions](#invariant-partitions) | [Divided differences](../../claims/Yin_C_A0419_v1.md#decision-reviewed-divided-differences) | Family hypotheses, operation bounds, Cauchy comparison in the finite corner and centralizer amplification. |
| [Invariant partitions](#invariant-partitions) | [Unrestricted equation](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | All affiliated inputs on a finite marking when the original closures coincide. |
| [Invariant partitions](#invariant-partitions) | [Earlier action](../../claims/Yin_C_A0145_v1.md#statement) | Only the finite-set condition and finite stabilizers in the subgroup. |
| [Invariant partitions](#invariant-partitions) | [Consistent sampling](../../literature/pdf/MMT10--author-20080702.pdf#page=2) | Section 1 and the collision probability comparison. |
| [Invariant partitions](#invariant-partitions) | [Measured walls](../../literature/pdf/MR26--arxiv-v3.pdf#page=23) | Theorem 3.7 and the Poisson construction for bond percolation. |
| [Invariant partitions](#invariant-partitions) | [Relative property (T)](../../literature/pdf/MR26--arxiv-v3.pdf#page=33) | Theorem 4.3 and the finitely generated Cayley graph comparison only. |
