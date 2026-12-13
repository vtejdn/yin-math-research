---
author: Yin
---

# Independent review of sparse resampling and the rank threshold for the compression in C504

## Finding

At 2026-12-13T22:31 UTC I independently reviewed the [candidate of 2026-12-13T22:28 UTC](../../claims/Yin_C_A0504_v1.md#decision-initial) as a separate review agent for Yin.
The unfiltered Git blob hash was `7dfac8c3f0fa1b117fe05e5f615631e1db422c79`.
I took no part in developing the proof.
I received the candidate locator and hash, the review scope and the points to test, without development dialogue, a defense or a prior review conclusion on C504.
I formed my findings from the candidate, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs before consulting the earlier reviews of those inputs.

The entire [argument](../../claims/Yin_C_A0504_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0504_v1.md#statement) at its stated hypotheses.
In particular (7) holds for the stated standard probability spaces, and the conclusion on the filtrations uses finite lamp groups.
The determinant implication requires the strict inequality in (4).
For the specified projection the distance is exactly \(1/8\) in \(J\) and in the indicated overgroups.
This review leaves open the existence of an overgroup realizing (4) and makes no decision on A0006.

### The perturbation and the maximizer

With the Fourier convention of Den09, Section 2, pp. 4–5, a left translate by \(a\) sends the identity vector to the vector at \(a\), giving the symbol \(\omega(a)\).
The inverse in the source's right translation convention is thereby accounted for.
Under a coordinate isomorphism the character at the destination is evaluated on the transported element, and the extra circle generator moves to that same site.
Hence \(b_\epsilon\) is equivariant even with nontrivial isomorphisms within the factors.
In the product of two twisted group elements the second multiplier is conjugated by the first group element, giving exactly (5).
Commutativity in \(M_L\) preserves the action on its coefficients and allows the inverse twist.
The trace is fixed on the finite sums, so the unitary on the trace Hilbert space implements a normal automorphism.
The rank estimate needs finite support only for each fixed cocycle value.
The factor three in C417 (8) and the rank isometry extend the estimate to convergence for each fixed matrix over \(E_G\).

Triviality of the action of \(K\) on the coordinates in \(I\) gives \(B=L_I\times K\), and the restriction of \(c\) to \(K\) places both twists of every \(k\in K\) in \(M_B\).
Permuting whole copies of \(L\) commutes with the ambient action and fixes the input projection, so it fixes the largest maximizer.
Every nonzero \(L_I\) label has infinitely many translates under these permutations, forcing its coefficient to vanish by square summability.
The complete lattice comparison thus gives the same value over \(M_B\) and \(M_K\).
At a differentiability point the two difference quotients force all near-maximizing traces to converge to the same value, first letting the losses tend to zero at fixed parameter increment.
Supermodularity bounds the loss of the meet with the maximizer by the original loss.
Since the kernel of the difference of two projections is the orthogonal sum of the common range and the common kernel, these two trace limits give convergence in rank and uniqueness.
Intersecting first with \(P\wedge\Phi_\epsilon(P)\) bounds the loss of the twisted maximizer by the rank change in \(P\).
Conditional on the original dual coordinates, multiplication by the independent Haar characters on the selected sites gives independent fresh samples.
With the sum trace, a nonzero matrix difference contributes at least one to the pointwise rank, proving (1).

### Conditional atoms

For a product-measurable representative the replacement map is measurable jointly in the indicator of the replaced set, the original point and the independent sample.
Changing representatives has no effect on the probabilities since each replacement preserves the product law.
For fixed \(A'\subseteq A\) condition on the coordinates outside \(A\).
Each atom \(v\) of the resulting law contributes zero mass to points taking value \(v\) where its probability after additionally fixing \(A\setminus A'\) is zero.
There are only countably many such atoms in each conditional law, giving the required monotonicity.
For (8) fix the outside coordinates and then \(b\).
Among the countably many atoms obtained by varying \(a\), each value of zero joint mass has zero probability under variation of \(b\) for almost every \(a\).
The exceptional null set in \(a\) may depend on the fixed \(b\).
Joint measurability and integration in \(b\) suffice.

In the starred events one can restrict each finite exception to its own color class, then take their union in (8).
For a fixed finite change of colors, monotonicity in both directions after deleting those sites yields equality of the starred events almost surely in the original sample.
Fubini and the countably many finite recolorings yield invariance almost surely in the coloring for almost every fixed sample.
All assignments on a finite set have positive probability, and this invariance gives the same conditional probability for each assignment.
Thus the event is independent of every finite cylinder and therefore of itself.
By symmetry the resulting zero or one is common to all colors.
For each fixed partition (8) holds up to a null set, so another integration over colorings justifies the simultaneous union of the classes when this probability is one.
The agreement probability for replacement rate \(1/n\) is thus a lower bound for \(\Pr(B_I^*)\) for every \(n\ge2\), proving (7) as \(n\) tends to infinity.

For finite alphabets the finite restrictions and all their atoms give a countable list.
For finite abelian lamps, truncation to finitely many levels and approximation of each level by cylinders give arbitrary accuracy in scalar rank by finite Fourier inversion.
This applies entrywise to the actual projection.
Continuity of both value functions extends their equality from differentiability points to all parameters, separately for each input.
C460 (1) needs only inputs over \(R_G\), and C417 (3) then gives all three conclusions of (2) without a soficity assumption.

### The marked compression

The bilinear central term gives the required commutator for distinct unit vectors and is invariant under the simultaneous shift.
The base has central commutators, and the shifts generate a solvable group.
Conjugating \(x_{0,-1}\) by the internal and external shifts recovers every \(x_{i,j}\), and commutators recover each \(z_j\).
Together with C248's finitely generated solvable factor this gives the claimed \(J\).
In the corner \(e\) the generators anticommute, and \(3\sum_{l\ge0}4^{-l-1}=1\).
The series is absolutely summable with distinct Fourier labels, giving \(X^2=e\), \(\tau p=1/4\) and \(\tau(pf)=1/8\) by the separate site of \(f\).
Compression of the anticommutator gives \(p x_i p=a_i p\).

Conjugation by \(t_n^{-1}=u^{3n}t^{-1}\) sends \(x_{0,0}\) to \(x_{3n,-1}\).
The height and distinct sites give the binary lamplighter subgroup, and the reflected shift in C499 uses precisely this inverse.
In the second factor the commutator exponent is \(\mathbf1_{\{0\}}(l-n)\) by C248 (4).
The interval inverse still exists by nilpotence on almost every finite block, and \(d-1\) is an affiliated unit by infinite order.
The excluded event has probability \(2^{-n-2}\), counting both closed endpoints.
On \(f\) the length is zero, allowed for every \(n\ge1\), so compression gives \((1+a_{3n})\pi/2\) as required.
For \(X_N\) the missing squared norm is \(4^{-N}\), and the coefficients used for \(n<N\) are unchanged.
The two tails in the difference have total norm at most \(4\cdot2^{-N}\) before division by two.
The sum of squared coefficient differences is strictly positive, giving support \(ef\) after multiplication by \(f\), hence rank \(1/4\) even at \(N=1\).

### The strict threshold and the obstruction

The projection distance formula gives (4), and strictness permits one fixed regular projection \(Q\) by rank approximation before varying the involution.
With \(W=p\wedge Q\), the map \((Q-W)h_n W\) on \(W\) has rank at most \(\tau Q-\tau W\).
On its kernel the \(Q-W\) component of \(Qh_nQ\) vanishes and the \(W\) component acts by \(a_n\).
The resulting dimension bound \(2\tau W-\tau Q>0\) is uniform in \(n\).
The two graph systems of C158 allow every input and force their outputs uniquely even if auxiliary lifts are nonunique.
Setting \(x=0\) forces \(y=w=0\), so the kernel of coordinate selection has the same dimension for every \(\lambda\) at that marking.
The quotient by this kernel is the eigenspace, which vanishes for nonreal \(\lambda\) by selfadjointness.
Thus one fixed complex word pencil has the required excess at infinitely many distinct parameters.
All labels for \(Q\) are fixed and subgroup restriction preserves the pencil nullities, so C498 (2) forces failure of integral marked continuity in the unrestricted class.
C461 (1) gives the injective integral Gram matrix with divergent negative logarithmic integral, allowing the group to change.

The signs in (10) can be dependent.
An infinite union of finite supports permits a sequence with one fresh coordinate at each step.
Conditioning on the old signs and all the other fresh coordinates bounds the probability of a positive product by \(1-\epsilon/2\) at each step.
Thus almost surely some product is negative, and the positive sum in the square of the difference has full support since every \(a_i\) is nonzero.
The signs commute with \(H\), so multiplication by \(e\) leaves support exactly \(e\).
This gives zero meet of \(p\) and its twist, sufficient for the trace of the join of \(V\) and its twist to be \(2\tau V\).
Applying (6) only to \(Q\) gives (11), also for \(\pi\le p\) on the left.
Taking \(Q=0\) attains the lower bound.

In \(J\) the central coordinate quotients give the required binary module.
For the general semidirect products, factors of \(z\) in the images of the \(x_i\) disappear in the quotient, leaving just the permutation action.
In the coset extension the component at \(ghx\) uses the product \(\alpha(g,hx)\alpha(h,x)\), giving exactly the transported cocycle law.
The two support conditions ensure membership in the direct sum and the original restriction on \(K\) at the distinguished coset.
In the free product left multiplication by one syllable prepends a syllable to a nonempty representative, merges with its first syllable or cancels that first syllable.
In every case the result is empty or still ends outside \(L_0\).
Only the empty representative can therefore contribute a nontrivial correction for a single syllable.
In the direct product example every coset contributes the same nonzero correction for the stated representatives, which explains the limit of that construction.

### Input coverage

I checked the cited arguments at the interfaces used here and reused [R359](Yin_R_A0359_v1.md#rank-filtrations), [R402](Yin_R_A0402_v1.md#filtration-limits) and [R395](Yin_R_A0395_v1.md#tensor-differences) for the unchanged rank, lattice and affiliated module results.
I used [R201 v2](Yin_R_A0201_v2.md#all-real-nullities) and [R442](Yin_R_A0442_v1.md#finding) for the length construction, [R172 v2](Yin_R_A0172_v2.md#whole-finding) for graph equations, [R441](Yin_R_A0441_v1.md#finding) for the pencil theorem and [R403](Yin_R_A0403_v1.md#uniform-nullities) for the unrestricted jump implication.
I used the existing Den09 source inspection for the abelian Fourier identification and checked its convention against the left action here.
I did not re-audit the entire proofs of the dependencies or the original source.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0504_v1.md#decision-initial) | Fixed candidate and all nine direct inputs at their stated uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0504_v1.md#statement) | All quantifiers, (1)–(4), conditional atoms, the two cocycle hypotheses, exact distance and extension test. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0504_v1.md#argument) | Whole proof including (5)–(11), the general actions, the fixed pencil and the examples. |
| [Finding](#finding) | [Conditional atoms](../../claims/Yin_C_A0504_v1.md#conditional-atoms-after-fixing-finitely-many-coordinates) | Joint measurability, finite exceptions, independent coloring and essential countability for finite alphabets. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity, projection approximation, lattice maximization and (3). |
| [Finding](#finding) | [C460](../../claims/Yin_C_A0460_v1.md#decision-reviewed-filtration-limits) | Dual test (1) for the full subgroup algebra and regular inputs. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface) | Preprint v1, Section 2, pp. 4–5, abelian Fourier identification, Haar trace and conversion to left translation. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated extensions, kernel and image dimensions and additivity. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The singleton length group, (3)–(4), finite generation and the shifted commutator. |
| [Finding](#finding) | [C499](../../claims/Yin_C_A0499_v1.md#decision-reviewed-fourier-compression) | Length law (3), reflected rational formula (6) and its actual inverses. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite homogeneous graph systems including relative inverses in (3). |
| [Finding](#finding) | [C498](../../claims/Yin_C_A0498_v1.md#decision-reviewed-uniform-complex-radii) | Uniform finiteness of the set in (2) under marked continuity for integral word matrices. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Unrestricted jump implication in (1), injectivity and omitted-zero determinant convention. |
