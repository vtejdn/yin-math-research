---
author: Yin
---

# Independent review of deletion at a prescribed word problem degree

## Finding

At 2026-12-27T16:01 UTC I independently reviewed the whole [statement](../../claims/Yin_C_A2099_v1.md#statement) and [argument](../../claims/Yin_C_A2099_v1.md#argument) of Yin_C_A2099_v1 for Yin, with the inputs of the [initial decision](../../claims/Yin_C_A2099_v1.md#decision-initial) dated 2026-12-27T15:56 UTC.
I was a separate agent outside proof development.
I formed my mathematical findings from the fixed text, the two Task contracts and the needed mathematics before comparing the selected dependency decisions and their review coverage.
I received no development discussion, author defense or prior verdict on this proof.

**The argument proves the statement at all the indicated degrees and class restrictions.**
The equivalences compare universal assertions on classes.
They do not require a counterexample to integrality and a failure of deletion on the same initial group.
The existence of either failure remains open in this argument.

### The list and the oracle quantifiers

In (4) the finite kernel lies in the global kernel and is supported on the input cosets.
Compression of the global kernel projection therefore dominates its projection and has trace \(|F|\nu(M)\).
Subtracting from \(k|F|\) gives the lower rank estimate.
Compression of the global range projection to the output cosets similarly bounds the closed image from above by \(|SF|\operatorname{rk}M\).
Both traces use the sum on matrix diagonals.
For the common multiplier \(b=(1+\sum_i a_i^*a_i)^{-1/2}\), one has \((a_i b)^*(a_i b)\le 1\) and \(b\) has full support.
It acts by an affiliated unit on every input coordinate before and after compression because it commutes with the quotient letters.
No expression for \(b\) in the enumerated ring is needed.

The word oracle tests cardinalities of finite products and hence finds windows with error \(k(|SF|/|F|-1)\) as small as prescribed.
On a window over \(V\), the graph equations for each relative inverse impose membership in the initial support and specify the output there uniquely.
Auxiliary variables can have a kernel, accounted for by subtracting the solution dimension at zero input.
This reduces nullities to differences over the rational group ring of \(B\times\mathbb Z^s\).
After clearing denominators, the window estimate over \(\mathbb Z^s\) reduces these to the promised uniform integral procedure on \(B\).
Thus the computation works on every enumerated expression, even those producing nonscalar coefficients.

For coverage, \(F_0\) is countable by finite expressions on a countable group.
For a fixed word template the same multiplication representation of its coefficient field works before forming any of the windows.
Over \(\mathbb C\) a basis change splits that representation into the \(d\) embeddings over \(F_0(t)\) by separability.
Repeat the basis change on input and output coordinates.
Each block has the original window rank by C1025 on \(W\), since the embeddings extend to automorphisms fixing \(F_0\).
The rank comparison uses no compatibility between those automorphisms and adjoints.
A common nonzero polynomial denominator stays nonzero at every algebraically independent tuple.
Such tuples have full Haar measure by countability and the finite root bound applied successively in the variables.
The field isomorphisms sending \(t\) to these tuples extend since the remaining transcendence degrees over the countable fields agree.
Consequently the integrated expanded window rank is exactly \(d\) times the original, also for \(s=0\) with no variables.
Subgroup inclusion preserves ranks, and the same windows exhaust the error in both estimates (4).
The index in (3) is independent of \(V\), with width \(dh\) for original width \(h\).
This gives a procedure from an index and an existence assertion for the index of each complex template.

### Effective exclusion

After the bounded reduction, other factors are finite tracial coefficients for C2093.
The partial specializations before the first difference are identical.
Extra independent central variables give a rank at least that of their identity specialization by the [bounded Laurent matrix estimate](../../claims/Yin_C_A0012_v2.md#statement) used there.
At a subsequent index \(i\) the exponent bound \(D_l(1+\sum_{j<i}M_j)\) and C2093 (12)–(13) limit the downward loss to \(\epsilon_i k|F_l|\).
Only the larger set needs this loss estimate, since completing the smaller set cannot increase rank.
Dividing by \(d|F_l|\) and allowing the larger window its enlargement error gives exactly the sign and factor \(k/d\) in (5).

The error tail is \(O(2^{-(l+1)^2})\), hence eventually smaller than each specified \(cb^l\).
Early comparisons partition the line into finitely many intervals with a rational separating point assigned to the left interval.
Two distinct parameters in one interval have a first differing comparison by density, so (6) strictly increases there.
Each integer target therefore has only finitely many preimages even without an effective bound on their number.

The fixed second subsequence prevents eventual periodicity, including dyadic ambiguity.
The infinitely many distinct computable extensions relative to \(X\) therefore have decidable rational comparisons.
Dovetailing finds a strict exclusion and its finitely many oracle answers are forced by a finite prefix because each comparison is strict.
Strict prefix growth makes the limit computable in \(X\), also for a prescribed prefix or uniformly interleaved lists.
The cut recovers the first subsequence by dyadic comparisons.
The commutator is either trivial or a positive power of the infinite order central generator, and the array multiplication uses finitely many cut queries.
These two directions give degree exactly \(X\).
Coverage of every rank in (3) now gives (7), even though the list may have extra entries.

### One integral sample

C2090 supplies a singular nonzero rational expression in a finite power with \(0<\alpha<1\).
Schur elimination preserves nullity because the added block is invertible, and integer scaling and the adjoint square preserve kernels.
A noncomputable \(\alpha\) thus suffices immediately.
Otherwise C446 applies to that power with its \(X\)-decidable word problem and supplies the actual rational kernel projection in the required overgroup.
Independent translates in distinct direct factors have product trace.
Nonzero shift terms have trace zero, so the bit model computes the trace of the kernel projection by spectral approximation.
The two lines and the plane require finitely many generators up to translation.
Projection to the shifts and then finite support give torsion-freeness and the word algorithm, also using free product normal form for \(B\).

A fixed rectangle has four boundary zeros and \(n+m-2\) interior ones on its two defining intervals.
For a prescribed ordered pattern with \(t\) ones in its \(lmn\) plane bits, the extra weight is \(\alpha^t(1-\alpha)^{lmn-t}\).
Repeated letters retain their several patterns.
The \(u\)'s give one variable per column and the \(v\)'s are determined by successive partial sums, with the rightmost sum zero.
This includes either side of length one.
Summing the origin diagonals over all positions gives the block nullity once, without another area factor.
In (8) the majorant obtained by replacing each nullity by \(n\) sums to \(1-\alpha\) by two geometric series and has an effective tail using a rational upper bound below one for \(\alpha\).

Each pattern has a positive weight computable in \(X\).
The word tests give decreasing upper moments for its nullity.
Omitting exactly one pattern gives upper bounds converging to the remaining sum by the effective tail and finite weighted sums.
If the total is computable in \(X\), subtraction and division by the positive weight yield lower approximations to the missing nullity uniformly in the chosen pattern.
Copies and fresh multiplication variables give a graph over the original kernel and use only the listed letters, since \(w=a v\) can be imposed as \(a v-w=0\).
Hence all integral ranks on \(B\) are computed uniformly in this branch.

In either noncomputable case the extra direct factor encoding \(X\) preserves the rank and gives exact degree.
If \(ar+s\) were an integer for another complex rank \(s\) and positive integer \(a\), lower approximations for \(s\) would give upper approximations for \(r\).
C446 also gives lower approximations for \(r\), a contradiction.
In the uniform case the singular expression in \(H^b\le B\) has nullity computable in \(X\) by the same Schur construction.
The activated terms in the rank formula survive the cyclic substitution because \(d^{M_j}-1\) is injective.
The geometric tail is effective and the first change contributes at least \(a\alpha^2(1-\alpha)^l\) to \(ar\).
Applying (7) simultaneously to all positive integers \(a\) proves (2), and (3) gives individual computability for every complex rank there.

### Restricted classes and the universal implications

The lamp subgroup in each product power is a restricted direct sum of copies of \(H\).
Finite support gives its determinant bound after free extension, and the quotient by it is amenable, in the direction required by C695.
The three different heights in \(W*\mathbb Z\) give freely joined copies of \(W\) by normal form.
Two supply infinite cyclic subgroups, so restriction gives the bound on \(B\).
For a rectangular integral matrix one applies the square determinant bound to \(T^*T\).
The logarithmic contribution on \((0,D^{-j}]\) is at most \(-j\log D\) times its mass, while the positive contribution is at most \(h\log D\).
Thus the moment error is at most \(h/j+h(1-D^{-j-1})^m\), giving uniform computation without counting zero eigenvalues in the logarithm.
This forces the second construction in the determinant class.

For sofic \(H\), finite products preserve soficity and the trivial edge satisfies both edge assumptions of C695 (2).
A finite product of separating maps suffices for each test, so C451 supplies the determinant bound.
The finite coset labels multiply correctly wherever the intermediate cosets remain in the Følner set.
Fixed cosets of nonidentity elements carry nonidentity labels there.
The finitely many labels lie in a finite power of \(H\), so boundary and fiber errors can both be made arbitrarily small.
This verifies soficity of the output product.
For amenable \(H\) the lamp subgroup and quotient are amenable, giving amenability and hence soficity as required.

Schur realization shifts ranks by integers, forcing each nonzero scalar in \(D_G\) to have full rank under integrality.
The division ring is then star-regular.
If \(D_G=R_G\), matrix regularity gives a rational kernel projection of rank \(h-r\) for each width \(h\) matrix of rank \(r\), providing the negative residue by Schur realization.
I checked the use of C131 v1 separately because its selected R is a self-review.
The [epic closure and dominion statements](../literature/JZ19/Yin_U001.md#epic-rank-linearization) give the tensor equalizer \(R_G\).
Clearing the two sides of the finite tensors gives \(a\otimes t-s\otimes b\), so negating their finite-rank images gives the required commutator sign.
In reverse the finite-rank tensors have \(L^2\) factors in \(U_G\), and balancing and cancellation by the same \(s,t\) recover the equalizer for every affiliated \(u\).
Thus the existential condition in [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) detects \(D_G\) exactly when \(D_G=R_G\).

Failure of integrality at any degree bounded by \(X\) yields failure of the monoid condition at exact degree \(X\), retaining each stated class separately.
In the unrestricted case C2095 v2 preserves the degree and residues in the two-generator group with trivial linear images.
Each new rank differs by an integer from some old rank, sufficient for individual computability.
Together with inclusions and the pointwise implications this proves every comparison in (1).
The low oracle in C414 is fixed independently of any failure in [A0001](../../tasks/Yin_T_A0001_v1.md#contract), and its test permits varying groups.
This gives the claimed low-degree consequence without deciding either Task.

**Source scope.**
I checked the thirteen selected dependency decisions, their applicable mathematical passages and their matching review scopes.
The selected findings other than the one for C131 v1 are independent.
I found no missing source for the substantive inputs used here.
I used existing source inspections at their stated scopes and did not repeat the full proofs of all transitive inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2099_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T15:56 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2099_v1.md#statement) | All equivalences at exact and bounded degrees, both alternatives and exclusions, all group restrictions and the low oracle. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2099_v1.md#argument) | Whole proof through (1)–(8), including the uniform list, parameter selection, biased sample, determinant estimates and transfers. |
| [Finding](#finding) | [C134](../../claims/Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Coset trace and support bounds for kernels and images, without the stronger attainment hypothesis. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Array law, commutators, window comparison, singular rational scalar in a power and the integral word matrix in (5)–(7) there. |
| [Finding](#finding) | [C502](../../claims/Yin_C_A0502_v1.md#decision-reviewed-integral-list) | Relative inverse graphs and effective subtraction of two ordinary nullities. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Actual scalar field from the auxiliary free product and rank invariance on the original group. |
| [Finding](#finding) | [C2093](../../claims/Yin_C_A2093_v1.md#decision-reviewed-cyclic-center) | Computable central powers, word tests, preservation of the specified rank, and the uniform window loss in (11)–(14) there. |
| [Finding](#finding) | [C446](../../claims/Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Rational projection recovery in a torsion-free overgroup and individual lower semicomputability of arbitrary complex ranks. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Letter reduction, rectangular sample and recovery from one total, with the biased weights checked here. |
| [Finding](#finding) | [C695](../../claims/Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Amenable quotient transfer after free extension, trivial edge separation and finite coset labels. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound for sofic groups with zero singular values omitted. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur stabilization, integer shifts and negative residues from rational kernel projections. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Tensor equalizer and exact existential finite-rank characterization for all affiliated elements. |
| [Finding](#finding) | [C2095 v2](../../claims/Yin_C_A2095_v2.md#decision-reviewed-numbered-embedding) | Two-generator embedding retaining degree and monoid, with trivial finite-dimensional linear images over every field. |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | The fixed low oracle and the varying-group test for the full complex strong Atiyah assertion. |
