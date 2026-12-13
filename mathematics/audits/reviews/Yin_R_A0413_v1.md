---
author: Yin
---

# Independent review of simultaneous algebraic approximation over all embeddings

## Finding

Reviewed at 2026-12-13T17:55 UTC for Yin.
I reviewed the entire [initial candidate of 2026-12-13T17:46 UTC](../../claims/Yin_C_A0472_v1.md#decision-initial), unfiltered Git blob `a0480a7fd5cd598959224220f6d364772d30e59f`, in a separate agent context.
I had no role in developing the argument.
I received the fixed input and scope without the proposer's dialogue, defenses or prior mathematical verdicts.
I formed my first findings from the candidate, the original question and the cited originals before consulting another review for format or examining the strategy and supplementary references.
I used no earlier project proof verdict.

**Verdict.** The proof establishes (1) with the stated quantifiers, including the full common denominator ideal and every embedding counted once.
I found no mathematical gap or unresolved substantive source input.
This settles the approximation step of the [coefficient question](../../strategies/Yin_S_A0020.md#route).
It gives no comparable lower bound for one conjugate alone, no rank comparison by itself and no decision on the [soficity question](../../tasks/Yin_T_A0007_v1.md#contract).

### Incidence and section estimates

I checked the cited Stacks Project statements in The26b.
The incidence bundle is irreducible over \(\mathbb Q\) and its projection to the row space is projective, hence closed by [01WC](https://stacks.math.columbia.edu/tag/01WC).
The geometric components form one orbit, by [0364, Lemmas 33.8.8 and 33.8.14](https://stacks.math.columbia.edu/tag/0364) applied first over \(\overline{\mathbb Q}\) and then on extending to \(\mathbb C\).
Thus a rational form nonzero on \(Y\) is nonzero on each geometric component.
[0B2N, Lemmas 33.34.2–3](https://stacks.math.columbia.edu/tag/0B2N) give the projective nonemptiness and the dimension lower bound on each component in an affine chart.
Proper containment gives the opposite bound.
In characteristic zero the singular locus of a reduced equidimensional variety has smaller dimension.
The ambient sections generate \(\mathcal O(1)\) on each successive smooth open and give the inclusion there, so [0FD6](https://stacks.math.columbia.edu/tag/0FD6) applies.
The final general section avoids the original singular locus and has \(d_Y\) distinct points.

Over the generic \(m\) rows the remaining row ranges over a finite union of hyperplanes of codimension one.
This gives a hypersurface, and the irreducible equation over \(\mathbb Q\) stays irreducible over \(\mathbb Q(H)\) as a polynomial in the last row by Gauss's lemma.
Separability gives distinct linear factors in (2), also when \(m=0\).
The rows through an outside point have no base point on \(Y\), proving recovery of the support and hence finiteness at bounded \(T_Y\).
For attribution I checked [Jeronimo, Krick, Sabia and Sombra, arXiv:math/0210009v1, §1.1, pp. 6–8](https://arxiv.org/pdf/math/0210009v1#page=6) for the classical incidence description, row degrees, uniqueness and point product.
The candidate fixes the scalar by primitivity and does its own specialization.

The one-variable circle mean used in the norm estimates agrees with [Luc22, arXiv v2, (1.2), p. 3](../../literature/pdf/Luc22.pdf#page=3), including zeros on the circle.
For radii near one the negative part of the logarithm is bounded after rotation by a constant plus \(\lvert\log\lvert t\rvert\rvert\) in the angular coordinate near zero.
In the induction a nonzero coefficient polynomial gives a finite lower integral, and the positive part is bounded.
The accumulated loss is linear in total degree since the number of variables is bounded solely in terms of \(n\), also in orthonormal coordinates on the restricted rows.
The norm of a linear factor there is the length of the component of its unit representative perpendicular to \(v\).
Projecting the rows and bounding derivatives therefore gives (4) with the coefficient height cancelled.

For (7), changes in representatives cancel against \(a^e\), giving Galois invariance.
At each irreducible of \(\mathbb Z[H]\), including integer primes, [00IA](https://stacks.math.columbia.edu/tag/00IA) applies to the local subring of the splitting field.
The normalized product of linear factors has a nonzero reduction, forcing \(a\) to be integral there.
Domination and the discrete valuation on the base field exclude a pole of \(G\).
This proves integrality, and row scaling gives degree \(e d_Y\) in each row.

In the limiting argument one can approach any complex tuple by tuples of row entries algebraically independent over \(\mathbb Q\), so both generic identities hold along the sequence.
With unit representatives the product bound keeps \(a\) bounded.
If its limit is zero, every hyperplane meets the section, hence the section has positive dimension and meets \(V(g)\).
Otherwise the finite union of hyperplanes accounts for every point of the section, including specializations with coincident points.
This proves exactly the zero set needed for (8).
Unique factorization and primitivity give positive integral exponents on all rational components and a nonzero integer constant.
No assertion about scheme multiplicities is required.

On the section \(g=b\), so the coefficient size of the integral lift never enters (5).
For a restricted tuple with \(G(H)\ne0\), the lower product estimate in the remaining row gives \(P_Y\le A+\sum_j\ell(y_j)\), with \(A\ge0\).
If a restricted factor vanishes, the sum is infinite and the unrestricted estimate still gives \(A\ge0\).
If one distance logarithm exceeds \(U\), its truncation alone contributes \(U\).
Otherwise \(eA+\sum_j\ell(y_j)\ge P_Y\).
Together with the derivative estimate for \(b\) and \(\log\rho(G)\ge-O(e d_Y)\), this gives both versions of (6), including the use of \(P_{\mathbb P^n}=+\infty\).

### Hilbert functions and covolumes

The upper estimate in (9) is exactly the theorem on p. 2 of Cha89 with projective dimension \(m\).
Its perfect-field prime case applies even to a split geometric fiber, with the degree convention on pp. 1–3.
In CP99 the notation on p. 5 takes the intersection of primary ideals for isolated primes of codimension \(r\).
The prime of \(Y\) contains this intersection for the defining ideal generated in degree \(\delta\).
Corollaire 3 on p. 7 uses the strict range \(t>r(\delta-1)\), sufficient for \(t\ge2n\delta\).
I checked that the local proof also gives the binomial lower bound at \(t=r(\delta-1)\).

After slicing, the specified points avoid the other components.
All degree-\(\delta\) monomial multiples preserve the projective zero set, and successive choices avoiding the positive-dimensional components through the points give isolation in \(r\) cuts.
In the local algebra at \(p\), the adjugate identity gives \(\det B(x,Z)(x-Z)=0\) for every other specified point \(x\).
Since \(x-Z\) has a unit entry, \(\det B(x,Z)=0\).
At \(p\), isolation makes a power of each coordinate belong to \((f)\).
For the replacements in (10), clearing local denominators gives polynomial relations on \(z\).
In a single monomial the coefficients summing to zero decompose into pair differences, giving the indicated generators \(z_i e_j-z_j e_i\).
The corresponding cofactor difference is a minor with column \(Rz\), hence zero modulo \((z_i^N)_i\).
For \(r=1\) the relation is zero.
Since \(\det C\,f=\operatorname{adj}(C)(z_i^N)_i\), membership of \(\det B(p,Z)\) in \((f)\) would kill \(\prod_i z_i^{N-1}\), which survives even after localization.
This gives separators of degree at most \(r(\delta-1)\) without assuming reduced defining equations.
The coordinate ring quotient maps onto the reduced section ring, and summing the resulting first differences gives precisely the displayed binomial lower bound, including \(m=0\).

The integral equation lattices are saturated, so factoring basis volumes gives both projected covolumes with the stated signs.
For monotonicity, the kernel of projection onto monomials outside the coordinate multiple is exactly the smaller equation space by primality.
Thus the extra basis vectors project to independent integral vectors of volume at least one, and orthogonal projection off just the smaller equation space loses no more volume.
In each use of VauND, Theorems 3.8–3.9, the lattice is full in its real span and the half-sized box has volume strictly above the covolume.

In (12) all tests have \(u_j<\delta\).
If a test fails, one rational form cuts every component through \(Y\) properly, and a discarded component cannot later contain \(Y\).
Failure at every step would isolate \(Y\) in degrees below \(\delta\).
For proper \(W\), \(u_{j-1}\ge1\) and \(u_j\ge R u_{j-1}\ge C_0\delta_W\), so both (9) and the induction hypothesis apply.
For the ambient space \(u+1\ge\delta/R^n\) suffices even at \(u=0\).
The two Hilbert bounds then give \(d_W\delta^{k-m}\ll d_Y\), and monotonicity gives (13).

For each intermediate \(Z\), a defining equation of \(Y\) must survive on \(Z\) by maximality of \(Y\) as a component.
Multiplication in the rational domain gives (14), independently of geometric splitting.
The logarithmic covolume used there is \(A_Y(2\delta)-A_Z(2\delta)\le A_Y(2\delta)\).
In the recurrence the \(i\)-th error is multiplied by at most \(O(\delta^{k-m-i-1})\), leaving \(O(A_Y(2\delta)/\delta^{m+1})\) per step.
There are at most \(n\) steps, yielding (15).
For large \(h_Y/d_Y\) divide the resulting positive lower bound for \(A_Y(2\delta)\) by the upper Hilbert bound to get (16).
For bounded ratio use \(A_Y\ge0\).

The integral lift has nonzero class, so multiplication by its power preserves rational independence and hence real independence of the projected classes.
Using \(b^l\) gives the same projections with the claimed coefficient norm bound.
Here \(l\delta\ge t/8\) and \(p\ge t/2\ge2n\delta\).
Completion by projected monomials gives a full sublattice whose volume is at least the projected covolume.
Using the lower Hilbert bound on the positive term and the upper bound on the negative term proves (11) uniformly by the finite induction.

### Evaluation and minimization

Evaluation has real rank at most two.
The two short axes in (17) give an evaluation bound at most \(2^{-1/2}\exp(-cT_X e^{k+1})\), valid also at rank one.
Since \(s-2\ge s/2\gg d_Xe^k\) for uniformly large \(e\), first \(2c<c_1\) and then large \(M\) make the volume inequality strict for all ratios \(h_X/d_X\).
The number of retained components is at most \(\prod_{a<j} e_a\), and \(e_j\ge C_0\delta_{X_i}\) for \(j>0\).
For \(j=0\) take \(D\) above the same threshold.
The grid excludes fewer than \((s+1)^s\) tuples.
The loss \(2\log s=O_n(\log D)\) is absorbed uniformly because \(T_X\ge1\).
Agreement on the common \(Y\) suffices, and at \(k=m\) only \(Y\) remains.

The initial cut yields a ratio \(\gg D^n\) by averaging with weights \(a_ZT_Z\), and every component has size \(O(D)\).
This already gives the closed point when \(n=1\).
For larger \(n\), the positive constants in (21) are fixed before increasing \(D\).
In the downward case \(C_2DT_Y/V=C_2/(b_mD^m)\le1/2\) uniformly for \(m\ge1\).
The selected component meets the next threshold with a factor of at least two to spare and has objective at most one quarter of the old one.
In the other case \(U<V\) forces \(k>m\).
The initial hypersurface bounds \(V\) by \(b_{n-1}C_3D^{n+1}\), excluding the ambient space.
The near point belongs to the minimizing auxiliary component, so (4) costs only \(O(d_X)\) against \(U=c_*T_XD^{k+1}\).
The objective ratio is strictly below \(b_k/c_*<1\).
Both contradictions use the same minimization, whose existence follows from finiteness at bounded size.

### Arithmetic and limits of the source comparison

Equation (22) gives one point near enough to lie in the affine chart outside \(q=0\), since \(q(\alpha)\ne0\).
The entire orbit is then affine and consists of the images of \(\beta\) under the \(d\) distinct embeddings of the generated field by separability.
[032L](https://stacks.math.columbia.edu/tag/032L) applies over the normal Noetherian domain \(\mathbb Z\).
The constant term of a minimal polynomial of a nonzero element in a prime shows that the prime meets \(\mathbb Z\) nontrivially, and finiteness makes such primes maximal.
Thus [034X](https://stacks.math.columbia.edu/tag/034X) applies and localization gives \(IJ=\mathcal O_L\).
Clearing denominators gives a nonzero integer in \(I\), so its lattice has rank \(d\).
The inclusion determinant has absolute value \([\mathcal O_L:I]\).
Modulo any prime, the maps from \(I\) to \(\mathcal O_L\) still give module maps after scalar extension, even at ramified primes and for nonintegral \(\beta_i\).
Their images sum to the target by \(IJ=\mathcal O_L\).
Avoiding the proper linear subspace for each of the finitely many maximal ideals yields a surjective combination over the infinite residue field extension, proving primitivity in (23).
The Euclidean norm of each row factor is between \(\max(1,\|\sigma\beta\|_\infty)\) and \(\sqrt{n+1}\) times this value.
This proves (24), and the wedge estimate gives \(\Delta\asymp_{\alpha,n} r/(1+r)\) for \(r=\|z-\alpha\|_\infty\).
Since \(d\le T_Y\), choosing \(b_0D\) strictly above \(KC_4\) plus the uniform error constant proves the strict inequality.

I checked the cited preprint passages as comparisons.
Mas07b, §§4.1–4.2, uses shared equations and powers of short restrictions.
Mas07, §4.1, uses approximation cycles and moves to both larger and smaller dimensions.
Its p. 14 volume count charges one short direction although \(1,z\) are real-linearly independent for nonreal \(z\).
On p. 2 the general metric wording of Theorem 1.2 permits the metric in the candidate's objection.
Indeed \(\Delta\) is the operator norm distance between the corresponding rank-one orthogonal projections.
The defining series for \(f\) converges uniformly and gives a continuous subadditive function positive off zero.
For fixed height parameter on \(\mathbb P^1\), the indicated total height and degree bounds allow \(j=O(D)\).
The \(j\)-th summand alone then precludes the quadratic rate.
This concerns the literal metric quantifier, leaving the Fubini–Study convention of Mas07, p. 4, untouched.
No theorem from either preprint or the proof of CP99 is required.
I accepted the stated Stacks, Cha89 and VauND results at the checked interfaces without independently auditing their source proofs.
I made no full-paper or historical priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0472_v1.md#decision-initial) | Open candidate of 2026-12-13T17:46 UTC and its precise selections, without making an adoption decision. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0472_v1.md#statement) | Every algebraically independent complex tuple, every positive factor and every prescribed nonzero integral polynomial, with the full field, denominator ideal and embedding sum in (1). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0472_v1.md#argument) | Whole proof (2)–(24), including constants, exceptional sections, lattice ranks, both changes of dimension and strict affine conclusion. |
| [Finding](#finding) | [Cha89](../../literature/pdf/Cha89.pdf#page=2) | Author version, pp. 1–3, theorem for the upper bound in (9) and the dimension and degree conventions. |
| [Finding](#finding) | [VauND](../../literature/pdf/VauND.pdf#page=4) | Chapter 3, Theorems 3.8–3.9, full projected lattices and strict box volumes. |
| [Finding](#finding) | [Projective sections](../../claims/Yin_C_A0472_v1.md#chow-forms-and-norms) | The26b, Tags 01WC, 0B2N and 0FD6, closed image, pure cuts and smooth general sections. |
| [Finding](#finding) | [Valuation extension](../../claims/Yin_C_A0472_v1.md#cutting-a-variety-by-an-integral-form) | The26b, Tag 00IA, domination at each prime used in (7). |
| [Finding](#finding) | [Ring of integers](../../claims/Yin_C_A0472_v1.md#the-affine-chart-and-the-denominator-ideal) | The26b, Tags 032L and 034X, finiteness and local principality in (23). |
| [Finding](#finding) | [CP99](../../literature/pdf/CP99.pdf#page=7) | Author version, pp. 5–7, isolated-component notation and Corollaire 3 in the range of (9), with direct local proof checked. |
| [Finding](#finding) | [Mas07b](../../literature/pdf/Mas07b.pdf#page=14) | arXiv:0711.1667v2, §§4.1–4.2, pp. 14–21, provenance of the auxiliary variety and lattice arguments. |
| [Finding](#finding) | [Mas07](../../literature/pdf/Mas07.pdf#page=12) | arXiv:0711.3645v1, pp. 2–5 and 12–24, Theorems 1.2 and 4.9, Lemma 4.3, comparison of metrics, volume count and descent. |
| [Finding](#finding) | [Source comparison](../../claims/Yin_C_A0472_v1.md#source-comparison) | Direct checks of the metric obstruction, real rank example and limits of the claimed reliance. |
