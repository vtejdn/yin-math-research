---
author: Yin
---

# Independent review of ordered subquotients and the first determinant coefficient

## Finding

At 2026-12-14T16:36 UTC I independently reviewed for Yin the entire [C627 v1 candidate](../../claims/Yin_C_A0627_v1.md#decision-initial) of 2026-12-14T16:33 UTC.
Its unfiltered Git blob was `79c8d9570bcf53311d4950a32f60d0fee0987408`.
I worked in a separate agent context and took no part in developing the argument.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and their source evidence before consulting the supporting project reviews and a format example.

The proof establishes (2) for the stated class and support bounds, the nilpotent normal subgroup criterion, both bounds in (3) and the additional alternative (4).
I found no mathematical gap.
The example distinguishes the hypotheses for the given order and action.
The unrestricted lower bounds in A0006 remain open in this argument.

### Positive words and the initial case

For convex \(W\) the left cosets are disjoint ordered intervals, and \(ax>x\) for \(a>1\) gives \(axW\ge xW\).
In comparing strict itineraries, a first extra letter gives a strict inequality which matched letters preserve and extra letters cannot reverse.
Thus C521's finite alphabet lemma gives finitely many strict itineraries between the prescribed endpoints.
Stationary letters add no vertices.
For finite index the entire coset set is finite even without convexity.

For a path from \(C\) to \(D\) with successive letters \(a_1,\ldots,a_k\), the label is \(s_D^{-1}a_k\cdots a_1s_C\).
In particular every nonempty return has positive label.
The path induction keeps a realized translate for each bound, initially the edge label or the identity of an empty path.
Products preserve this feature since the translates concatenate and
\[
                Q^*u R^*v\ \subseteq\ (Q\cup uRu^{-1})^*uv .
\]
At a return vertex all realized translates can therefore be included as positive letters after deleting identities.
The empty return realizes the new translate.
Splitting at successive internal visits to the added vertex gives the claimed bounds also when it is an endpoint.
Multiplication by \(s_{bW}^{-1}b\in W\) recovers the element in (5).
This argument includes an empty alphabet and an empty collection of accepted paths.

The bounds by two members of \(N\) are closed under products and inverses by bi-invariance.
Their intersection with \(V\) is \(N\) by convexity there, and conjugation by \(V\) preserves the bounds as a family.
Consequently right multiplication by \(V/N\) on \(B/\bar N\) is well defined, preserves order and commutes with the left action.
At \(x\bar N\), two lifts give the same coset precisely when their ratio belongs to \(V\cap\bar N=N\).
Their order is the order of the distinct cosets in \(V/N\), by left multiplication by \(x\).
This verifies the strict orbit hypothesis even when \(\bar N\) is not normal in \(B\).
Every degree from (1) is reached from \(b\bar N\) in the orbit of \(\bar N\).
C622 therefore gives both finiteness below in each jump quotient and stabilization on decreasing convex cosets for the actual entry supports.

Lifting a finite generating set in \(\Gamma\) gives an ordered subgroup of \(V\) in which preimages preserve strict inclusions of convex subgroups.
Thus the local order hypothesis descends in the initial case.
The scalar hypothesis on each unit of \(S\) and its inverse forces \(v\) to vanish on the unit group.
The unique least pair in a series product, invariance of \(v\) and the unit factors give the asserted homomorphism, so C623 v2 (3) applies.
No bound on inverse supports enters.

### Closure and the two orders of taking coefficients

An ordered subgroup uses its own letters in the larger group.
In a convex normal quotient, lifts of positive letters are positive, and lifting the translates and pulling back both \(V,N\) recovers the original degree modulo the pulled back \(N\).
For a directed union there is a single stage containing all letters and translates for the finite matrix.
Every witnessing product then belongs to that stage, so the support is in the image of the intersection of \(V\) with the stage.
The kernel there is its intersection with \(N\).
Elimination over the resulting division subring detects the same fullness and first values.

In the convex extension \(V_1\) is convex normal in \(V\).
For \(V_1\le N\) the projection to \(B/W\) loses only degrees already identified by \(q\), and the ordered subquotient is unchanged.
For \(N<V_1\), the convex cosets of \(Y=V_1/N\) identify the original well-ordered supports with well-ordered outer supports having well-ordered fibers.
The same finite convolution contributions are grouped together, and removing the first occupied coset representative costs zero.
This proves equality of the two first values also on determinants by elimination.

For \(S_Y\), products of lifts in \(V_1\) stay there and the conjugated alphabet bound above applies in \(W\).
Conjugation by representatives in \(V\) preserves \(W,V_1,N\), positivity and the coefficient subring.
The outer multiplication factors and their inverses are single monomials with unit coefficients, allowed by (1) with empty alphabet.
The first value on \(\mathcal E_Y\) is invariant under these conjugations and the hypothesis for \(W\) supplies the matrix inequality on \(S_Y\).
After removing a representative for an outer degree, all lifts of that fiber lie in \(V_1\) since \(N\le V_1\).
Applying (5) in \(W\) before cutting by \(V_1\) puts each such coefficient in \(S_Y\).
Projection to \(B/W\) drops only identity letters from the projected alphabet and bounds the outer supports for \(V/V_1\).
This verifies every coefficient and support hypothesis for the second application of (2).

### Finite index

The right \(\mathcal E_Y\)-basis separates the left cosets \(g_iY\).
Translation preserves well-ordering and there are only finitely many cosets, so the decomposition holds on the full division ring.
The inverse of \(D\) gives the inverse of \(\mathcal L(D)\) by the same representation.
Projection of \(u_i^{-1}x u_j\) onto \(Y\) gives exactly the \((i,j)\) entry, since all other output cosets remain disjoint from \(Y\) after this translation.
Its coefficients remain in \(S\).

Write a translated lift over \(Y\) as \(a n\) with \(a\in V_1,\ n\in N\).
Since \([N:N\cap V_1]\le [B:W]\), write \(n=n_0 t\) with \(n_0\in N\cap V_1\) and \(t\) from a fixed finite list.
Right multiplication by \(t^{-1}\) places the lift in \(V_1\) without changing its degree in \(\Gamma\).
These finitely many translations and (5) give (1) in \(W\) for \(V_1/(N\cap V_1)\), with its order inherited from \(Y\).

Block shears are products of ordinary elementary additions and permutations have value zero.
A monomial permutes the cosets and contributes its coefficient value in each of the \(m\) columns.
For the remaining factor \(I+Z\), a term of degree \(h\) in a correction at \((i,j)\) corresponds to the positive degree \(g_i h g_j^{-1}\).
At a diagonal pivot the correction itself has positive degrees, so the inverse pivot has constant one and only positive remaining degrees.
For degrees \(h,h'\) in the two off-diagonal factors and \(t\) in the intervening inverse pivot, the shifted product is
\[
      (g_i h g_k^{-1})(g_k t g_k^{-1})(g_k h' g_j^{-1})>1 ,
\]
since the middle factor is at least one.
Every surviving correction term therefore still satisfies (7).
All pivots have first coefficient one, proving (6) by scalar factorization and elimination, with no normality or convexity requirement on \(Y\).
The inequality for \(W\) gives (2) since \(m>0\).

### Convex subgroups and rational ranks

For \(a\in A\), the first commutator with \(g\) belongs to \(A\), and each further commutator with \(a\) advances in its lower central series.
If \(a\) fixes \(g\ne1\) by conjugation it preserves the jump of \(g\) and fixes its nonzero image.
Comparisons of integer multiples with that image force the increasing automorphism on the real subgroup to be the identity.
Inductively this applies to the jump of nontrivial \(\delta(g)\).
Membership of \(g\) in its upper subgroup would put \(\delta(g)\) in its lower subgroup.
Thus \(\delta(g)\) lies strictly below the jump of \(g\), and \(\delta(g)g\) has the same jump and image as \(g\).
Applying this also to \(a^{-1}\) gives normalization of every convex subgroup.

Equality of the sums of ranks forces equality at every level by monotonicity.
Clearing rational denominators in each abelian factor and then killing a possible torsion difference puts a positive power of \(g\in D_i\) in \((C\cap U_i)D_{i-1}\).
The normalizer induction works because an increasing permutation of a chain with a periodic point fixes it.
Once \(C\) is normal in \(D\), iterating the same power calculation in \(D/C\) reaches the image of \(D_0\).

Strict monotonicity of positive powers gives unique roots in this ordered quotient.
Conjugating a root proves the centralizer equality for a nonzero power.
If \(x^n y^{-n}\) is central then \(y\) centralizes \(x^n\), hence \(x\), and the centralizer equality applied to \(xy^{-1}\) puts it in the center.
This gives unique roots modulo the center.
Every element of the center of the image of \(D_0\) commutes with a power of each element of \(D/C\), hence with the element itself.
Quotienting by the center of \(D/C\) therefore lowers the class bound for this image by one and preserves the power property.
The trivial subgroup case follows from torsion-freeness, proving (8).

For a finitely generated nilpotent subgroup, commutation into \(\gamma_{i+1}/\gamma_{i+2}\) multiplies in each argument by centrality modulo \(\gamma_{i+2}\).
Thus each successive factor has a finite generating list.
The power calculation down to the trivial subgroup and convexity force strict increase of the rank sum at every proper inclusion.
This verifies the local order condition for all nilpotent factors used here.

Finitely many witnesses for the rational dimensions in the union \(J_r\) lie together in one subgroup of rank \(r\).
Every convex subgroup of that rank is normal in \(J_r\) by (8), and each contains all commutators of length \(c+1\) in \(J_r\).
Thus their intersection \(I_r\) gives a quotient of class at most \(c\).
If \(I_r\) has smaller rank, it contains the preceding union and is contained in it by maximality of the preceding attained rank.
If \(I_r\) has rank \(r\) and a preceding rank exists, there is no intermediate convex subgroup between the preceding union and \(I_r\), giving a normal jump with abelian quotient.
The trivial subgroup and the full group occur at the two ends, including the case of one attained rank.
The finite tower thus uses only the allowed extensions.
Directed unions give the local variant and the metabelian case since the abelianization of each finitely generated subgroup is finitely generated.

### The logarithmic estimates and the example

For each comparison the primitive lattice direction extends rationally by extending a linear functional from its rational span.
The normalized weight in C624 is invariant under \(J_{[P]}\), and the localized ring contains \(H\) as units and satisfies the coefficient matrix inequality.
The selected comparisons give the same additive value on conjugating by the elimination maps.
The single denominator in C624 (6) costs \(w_P\) once, and the forward powers contribute \(m(w_Q-w_P)\) before any positivity step.
The support calculation in C624 (7) uses the explicit comparison inverses and forward powers, so these assertions require no separation on a convex hull.

In (4), \(L\le H_0\le U\le W\) and \(U\) normalizes \(H_0\).
Thus \(H_0/L\) is convex normal in \(U/L\) and the final ordered quotient is \(U/H_0\).
Each nonzero outer coefficient contributes a full degree in its own coset.
Applying (5) to the expanded supports, then projecting modulo \(L\) and cutting by \(U/L\), gives exactly the containment needed for (2).
The fixed direction works for every \(m\), so a negative \(w_Q-w_P\) would contradict the estimate for large \(m\).
The normalization in C624 counts each signed multiplicity on the transported orbit once.
The logarithmic weight is constant on that orbit and nonnegative, and the finitely many changes of normalized pivot restrictions telescope from the kernel to \(G\).

For the subgroup assertion I used the last paragraph of [C568's jump comparison](../../claims/Yin_C_A0568_v1.md#from-the-count-to-the-logarithm), immediately preceding its section on equivariant quotients.
Power bounds recover the ambient jump from a nontrivial restricted one, and fixing a nonzero image forces the ambient dilation to equal one.
Intersecting \(W,L\) with the subgroup gives an ordered subgroup of \(W/L\) after taking the quotient.
The individual stabilizer condition is tested directly in each countable comparison.
For equivariant approximation the leading numerators and denominators survive on finite kernel sets.
The uniform logarithmic tail gives convergence for the kernel fractions, and regularizing the bounded Gram spectra gives upper semicontinuity of the ambient logarithm in the required direction.
Clearing denominators changes both sides by the same amount since \(x\mapsto\ell_K(c(x))\) is additive on products.
The full minor inequality at equal positive ranks and C567 (5) give the second chain for each specified minor.
Rank zero contributes zero, and restriction to finite index multiplies the summed trace by the index, preserving nonnegativity.

In the example the direct sum of the \(L_*\) has abelian derived subgroup and is the convex kernel of the exponent of \(s\) in \(B/H_0\).
The next kernel \(H_0\) is abelian, giving membership of \(B\) by two convex extensions.
The period of \(e_C\) under \(z_{2^{-i}}\) is \(2^i\), while any nonzero rational direction has unbounded powers of two in its reduced denominators.
On a quotient satisfying C626 (1), the periods on the image of this vector divide \(2^i\) and must therefore all divide one \(2^j\).
At \(i=j+1\) this identifies the two claimed images.
The class of \(1-2z_1\) still has width one and logarithmic weight \(\log 2\) by the cyclic integral.
The copy of \(B\) preserves the coefficient ring and fixes \(z_1\), giving the whole stabilizer also after the indicated quotients.
A nontrivial convex starting image contains a whole slot whose finitely generated lift meets \(H_0\) in the dyadics.
Starting at the identity instead forces the first nontrivial successor to contain a slot with an infinite decreasing chain of convex vector tails.
These are precisely the two obstructions to the tower test in that order.

### Sources and limits

I checked the cited project interfaces and compared them with the supporting findings below.
For C525 and C621–C626 I recovered the reviewed candidate hashes in memory by removing the later decision selections.
For C567 and C568 I checked the current equation references, orbit indexing and homomorphism in the denominator calculation against R512 and R513.
I accept the division-ring determinant in Cohn, Cambridge 2006, §7.10, p. 494, with the conventions on pp. xvi–xvii as inspected in [R570](Yin_R_A0570_v1.md#the-determinant-and-the-choice-of-comparison).
I checked [Higman's publication details](https://londmathsoc.onlinelibrary.wiley.com/doi/abs/10.1112/plms/s3-2.1.326) and used the [statement check in R464](Yin_R_A0464_v1.md#sources-and-limits) for Powell, Theorem 1, p. 49, with equality on a finite alphabet.
C521 proves the needed subsequence assertion directly.
I used the source inspections below at their recorded scopes, including the [JZLA20 clarifications](../literature/JZLA20/Yin_U001.md#source-corrections).
I found no unresolved source or attribution issue for these uses.
I did not re-audit the original external proofs, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0627_v1.md#decision-initial) | Open decision of 2026-12-14T16:33 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0627_v1.md#statement) | Ordered subquotients, closure operations, group criteria, both bounds, mixed jump alternatives and all countable, subgroup, quotient and finite extension provisions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0627_v1.md#argument) | Whole proof including (5)–(8), the rank tower, the application of (2) and the action with unbounded common divisors. |
| [Finding](#finding) | [C623 v2](../../claims/Yin_C_A0623_v2.md#statement) | Local order and support hypotheses for (3), with [R573](Yin_R_A0573_v1.md#finding). |
| [Finding](#finding) | [C622](../../claims/Yin_C_A0622_v1.md#paths-between-two-classes) | Strict itineraries, finiteness below and stabilization for subsets of finite unions, with [R572](Yin_R_A0572_v1.md#finding). |
| [Finding](#finding) | [C621 v2](../../claims/Yin_C_A0621_v2.md#series-operations) | Geometric inversion, first values and homogeneous units, with [R574](Yin_R_A0574_v1.md#finding). |
| [Finding](#finding) | [C625](../../claims/Yin_C_A0625_v1.md#passing-through-the-tower) | Regrouping over convex cosets and the [fixed comparisons](../../claims/Yin_C_A0625_v1.md#fixing-the-comparisons), with [R576](Yin_R_A0576_v1.md#finding). |
| [Finding](#finding) | [C525](../../claims/Yin_C_A0525_v1.md#finitely-many-jumps) | Convex closures, conjugation, real quotients and telescoping, with [R468](Yin_R_A0468_v1.md#finding). |
| [Finding](#finding) | [C624](../../claims/Yin_C_A0624_v1.md#testing-one-power) | Coefficient inequality, normalized invariant weight, (5)–(7) before positivity and signed orbit sum, with [R575](Yin_R_A0575_v1.md#finding). |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel) | Jump restriction in the preceding paragraph, equivariant approximation, full minors and finite extensions, with [R513](Yin_R_A0513_v1.md#finding). |
| [Finding](#finding) | [C567](../../claims/Yin_C_A0567_v1.md#statement) | Crossed series, regular rank, kernel logarithm and residue bounds (4)–(5), with [R512](Yin_R_A0512_v1.md#finding). |
| [Finding](#finding) | [C626](../../claims/Yin_C_A0626_v1.md#statement) | Other alternatives, period condition and [example](../../claims/Yin_C_A0626_v1.md#an-example-with-unbounded-periods-and-dyadic-denominators) with its order and tower obstruction, with [R577](Yin_R_A0577_v1.md#finding). |
| [Finding](#finding) | [C521](../../claims/Yin_C_A0521_v1.md#word-supports-and-finite-sums) | Finite alphabet lemma through C622, with [R464](Yin_R_A0464_v1.md#finding). |
| [Finding](#finding) | [Ordered series](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Coh06b, Theorem 4.1 on bi-ordered groups for the support rules used in C621 v2. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#key-induction) | Theorem 5.2 and Corollary 6.3 in arXiv v4 for Hughes-free uniqueness and the analytic division closure for locally indicable groups in C567. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithms and multiplicativity under the summed matrix trace. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#group-fourier-convention) | Trace and Fourier conventions for the cyclic integral. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, normalization and scope of the restricted result. |
