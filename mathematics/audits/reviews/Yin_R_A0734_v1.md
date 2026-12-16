---
author: Yin
---

# Independent review of logarithmic loss per translation in C782 v1

## Finding

At 2026-12-16T12:57 UTC I independently reviewed for Yin the full [C782 v1 proposal](../../claims/Yin_C_A0782_v1.md#decision-initial) at Git blob `914560bb5b71079259649dc0b77b9137d79a7ad1`.
I worked in an isolated agent context without a role in proof development or repair.
I received the fixed input and assignment without proposer discussion, defenses or earlier verdicts.
I formed and reported my initial findings from the proposal, the relevant contract, rules, supporting mathematics and source units before consulting the independent reviews of the inputs.

The proof establishes (1), the failure of (2) for every stated weight, and the logarithmic comparison and minimum order under the stated restriction on computations.
The counterexamples use a single finitely presented torsion-free group and boundedly invertible matrices.

### The group and the repeated omissions

With \(\zeta=1\), the tree path variables recover each tree edge as \(q_A^{-1}q_B\) and each other edge as \(q_A^{-1}(q_A e q_B^{-1})q_B\).
Each triangle gives a conjugate of its based relation, leaving the nonbase path variables free.
The full complex has complete bipartite apex links.
At either tip the other tip index is determined by the line color, giving precisely the full incidence graph.
There is no four-cycle by uniqueness of the line through two collinear points, and a six-cycle would give a dependence of three directions with distinct parameters, contrary to the Vandermonde determinant.
The angular circuit bounds are \(4\pi/2\) and \(8\pi/4\).
The subdivision in C754 keeps these lengths and separates parallel edges.
The complete CAT(0) universal cover has a unique circumcenter for each finite orbit by the midpoint inequality, so a torsion deck transformation fixes a point and is trivial.
Cyclic reduction now excludes torsion in the free product.

The distinct marked lines in C754 serve its matrix calculation.
For the elimination, fix the full family at every polynomial label \(g\) of leading coefficient \(A\) and degree \(j\).
If \(A(w_u\otimes w_v)\ne0\), any other occurrence of the assigned line generator must have index \(g(I-cT N_u\otimes N_v)\) with \(c\ne0\).
Its degree is \(j+1\) since the coefficient of \(T^{j+1}\) is \(-c A(w_u\otimes w_v)(v_u\otimes v_v)\).
The remaining pairs form a forest since two rows with two neighbors each would put a spanning set in the kernel of \(A\).
Assigning each edge its child leaves the parent unassigned or earlier.
The forest precedes the line assignments at the same degree, and any line generator in a forest word that has an assignment receives it at smaller degree.
The substitution thus uses finitely many predecessors for each word and can prescribe a different free symbol at every omitted position, even for several points on the same line.
Solving for the assigned letter with exponent \(1\) or \(-1\) gives inverse substitutions by induction.

The triangle maps into \(K\rtimes B\) with the inverse letter \(r^{-1}\) at index \(LXR^{-1}=1\), so its first coordinate is the indicated word at index one.
In \(K_{\rm ab}\) the omitted words span a nonzero direct summand permuted by \(B\).
The differences generate exactly the kernel of the coefficient sum on this summand.
The common class of the omitted words in the quotient is fixed by \(B\), central in the semidirect product and of infinite order.
Its inverse is the required image of \(\zeta\) in (3).
The central cyclic kernel and torsion-free quotient prove torsion-freeness of \(H\).

The free vertex words distinguish unequal endpoints and exclude identity letters.
For fixed endpoints \(u,v\), equality of the degree-one coefficients on two lines forces their displacement \(z\) to satisfy \(N_u\otimes A_u(z)=B_v(z)\otimes N_v\).
Applying a functional taking \(N_u\) to one on the first factor gives \(A_u(z)\in\mathbb F_p N_v\), including the zero case.
The entries \(1,u+t,-(u+t)^2\) span the polynomials of degree at most two.
Thus \(A_u\) is injective, and the displacement lies along \(d_{v-u}\) since \(A_u(d_{v-u})=N_v\).
Conversely that direction has zero coefficient difference, proving exact separation of parallel lines.

### Integral and operator identities

The restriction of a product of grid weights to any line has degree at most \(6(s-1)<p-1\) modulo \(p\).
The constant sums to zero and scaling by a nonzero scalar whose given power differs from one handles each positive exponent.
Thus every entry of \(F_iF_i^{\mathsf T}\) is divisible by \(p\), with rational rank at most the number \(p\) of columns of \(F_i\).
In (3) centrality gives \(\lambda^{-1}\rho=\zeta\xi\) at each exception.
The integral column of grid weights there is exactly the corresponding coordinate vector.
Consequently the corrections add separately to diagonal positions even when their letters agree, giving (4) with the positive sign on \(\zeta D\).

The free product supplies a free pair \(a,b\).
In both successive HNN extensions the edge maps from \(\mathbb Z\) are injective.
Normal form preserves the preceding group and the action without inversions on the tree puts any finite cyclic subgroup into a conjugate of the vertex group.
The finite presentation thus qualifies for the fixed \(U\) of C413.
The embedding preserves individual coefficients and decomposes the regular operator over right cosets into copies, with its trace at the identity unchanged.

The upper triangular pivot is invertible with two scalar blocks \(pI_m\) and two unitary blocks \(t_xD\).
Solving its equations gives the Schur complement
\[
 \sum_{x=a,b} T_x(Z-LJ/p)D^{-1}t_x^{-1}
   =p^{-1}\sum_{x=a,b}(1-x^{-1})t_x(1-\zeta)t_x^{-1}
   =p^{-1}hI_n .
\]
This order requires no commutation with \(t_x\).
The parent and child estimate on every free tree bounds the adjacency form in absolute value by \(3/\sqrt3+\sqrt3=2\sqrt3\) times the squared norm.
Hence \(h\) is in the fixed positive interval of C479, proving bounded invertibility and \(\mathcal P(h)=O(1)\).
All factors in the block elimination are bounded and invertible, so the ordinary and omitted-zero logarithms agree.
Multiplying each normalized corner logarithm by its dimension gives the sum trace used here.
The unit triangular factors have logarithm zero, leaving \(2m\log p+n(\mathcal P(h)-\log p)\) as in (5).
Since \(n/m\to2048/216>5\), \(k=2m+3n\asymp p^3\) and the loss is comparable to \(k\log k\).

### Translation counts

Restricting to the grid rows in one copy of \(J\) witnesses rank at least one at each of \(n\) distinct nonidentity labels, unaffected by other blocks.
Each of two copies of \(J\) and four translates of \(L\) costs at most \(Rm\) in rank sum and one per label.
Each of two translates of \(D\) costs \(n\) and at most \(p\) per label.
For each of the \(R^2\) ordered pairs in \(I^2\) there are \(p^2\) lines, all the resulting \(\xi\)'s being distinct across this list.
Each of four translates of \(Z\) costs at most \(R^2p^3\) and \(p\) per label.
Subadditivity covers coincidences across lists, proving both \(n\le N\le6Rm+2n+4R^2p^3\) and \(r_g\le6+6p\) for \(g\ne1\).

A lift of a generator of a nonzero coordinate image splits the integral image as the direct sum of its span and the kernel of that projection.
Induction gives a basis also when some projections vanish.
Clearing denominators identifies the basis size with rational rank, so scalar integer operations and \(r_g\) translations realize each coefficient at \(g\ne1\), including zero rank with no translations.
The identity coefficient uses scalar operations alone.
For \(g\ne1\) and \(r_g>0\),
\[
       \frac{2n}{6+6p}\ \le\ \frac{2N}{r_g}\ \le\ 2N .
\]
The lower endpoint grows as \(p^2\) and the upper as \(p^3\).
The logarithms are uniformly comparable to \(\log k\).
The supremum of \(\phi(t)/\log t\) over the tail starting at the lower endpoint tends to zero, with no monotonicity assumption.
This proves the \(o(k\log k)\) estimate against (5), including \(\phi=1\).

For direct translations, each translated scalar combination contributes one outer product at its label, so \(n_g\ge r_g\).
The derivative of the total logarithmic cost with respect to a positive \(n_g\) equals \(\log_2(2n_*/n_g)>0\).
Continuity at zero on the union of the finite supports covers extra labels.
The rank counts therefore minimize this cost for direct translations.
Allowing compositions removes this rank argument.

### Sources and scope

I checked the upstream inputs at commit `695d1157b6fde220f97222a11c14bb88fc1c6513` and the relevant relationships and bindings of their reviews.
Restoring the initial selectors and excluding subsequent decisions in memory reproduced the proposal hashes in [R421](Yin_R_A0421_v1.md#modular-factorizations), [R557](Yin_R_A0557_v1.md#finding), [R704](Yin_R_A0704_v1.md#finding), [R705](Yin_R_A0705_v1.md#finding), [R706](Yin_R_A0706_v1.md#finding), [R708](Yin_R_A0708_v1.md#finding) and [R726](Yin_R_A0726_v1.md#finding).
I used the earlier checks of the free tree bound, Euclidean comparison, grid and labels, elimination and common central class at their original scopes.
The repeated omissions, changed presentation, ranks and cost estimates were checked here.
C774 supplies the weight and computation convention only.

I accept Chiodo v4, Theorem 3.9, and Diekert and Weiß v3, pp. 22–26, at the embedding, normal form and tree hypotheses checked in [R355](Yin_R_A0355_v1.md#source-completeness-and-limits).
I used the presentation and covering facts of Hatcher and the completeness statement, Theorem E and Theorem 2.1 of Osajda and Przytycki at the [passages checked in R706](Yin_R_A0706_v1.md#sources-prior-coverage-and-limits).
[Hungerford, II.1.6](../../literature/pdf/Hun74.pdf#page=99), checked in [R704](Yin_R_A0704_v1.md#sources-and-limits), identifies the finite-rank subgroup fact proved directly in the proposal.
I accept bounded multiplicativity and the bounded triangular formula at the inspected FK52 and HS07 source units below.
I found no unresolved mathematical or attribution issue at these uses.
I reused recorded primary-source checks without a fresh audit of the original proofs.

The result leaves the logarithmic inequality for general computations and the fixed-generator pencil question open.
The matrices have varying sizes and finite logarithms, so this finding does not settle individual divergence or the complexity and fixed-template questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0782_v1.md#decision-initial) | Entire proposal and declared inputs at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0782_v1.md#statement) | Fixed group, all sufficiently large primes, (1), rank counts, every weight in (2) and the restricted optimum. |
| [Finding](#finding) | [Central extension](../../claims/Yin_C_A0782_v1.md#a-central-extension-for-one-direction) | Full quotient, repeated omissions, infinite central generator, torsion and all letter distinctions. |
| [Finding](#finding) | [Integral corrections](../../claims/Yin_C_A0782_v1.md#integral-corrections-on-the-lines) | Divisibility, ranks, interpolation and (4). |
| [Finding](#finding) | [Bounded inverse](../../claims/Yin_C_A0782_v1.md#a-bounded-inverse-and-its-logarithm) | Both extensions, embedding, Schur complement, invertibility, trace and (5). |
| [Finding](#finding) | [Counts](../../claims/Yin_C_A0782_v1.md#counting-ranks-and-translations) | Rank estimates, integral image basis, exact counts, uniform ratios, contradiction and direct translations. |
| [Finding](#finding) | [C413 group](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Fixed finitely presented torsion-free universal group. |
| [Finding](#finding) | [C413 embeddings](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Universality, normal form and tree action for the cyclic identifications. |
| [Finding](#finding) | [C479](../../claims/Yin_C_A0479_v1.md#dimensions-supports-and-the-positive-target) | Free tree bound on right cosets. |
| [Finding](#finding) | [C753 labels](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Matrix formulas (5)–(6), line invariance and the degree-one coefficient. |
| [Finding](#finding) | [C753 sums](../../claims/Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Grid interpolation and (4) for all lines. |
| [Finding](#finding) | [C754 graph](../../claims/Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) | Graph and tree paths with the tree generators retained here. |
| [Finding](#finding) | [C754 elimination](../../claims/Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Assignments and ordering before omissions, finite inverse substitutions. |
| [Finding](#finding) | [C754 map](../../claims/Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling) | Action and images of individual triangle words. |
| [Finding](#finding) | [C754 geometry](../../claims/Yin_C_A0754_v1.md#the-euclidean-example) | Full links, angular lengths, subdivision, comparison and torsion. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Invariant differences and common infinite central class. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity in the bounded invertible finite tracial case. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Unit triangular factors and normalized corner weights. |
| [Finding](#finding) | [C774](../../claims/Yin_C_A0774_v1.md#statement) | Computation model and weight in (2) only. |
