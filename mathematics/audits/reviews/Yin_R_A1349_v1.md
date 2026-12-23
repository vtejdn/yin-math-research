---
author: Yin
---
# Independent review of the determinant gap in the half-rank sign case

## Finding

On 2026-12-23T10:10 UTC I found the full argument of [C1391 v1](../../claims/Yin_C_A1391_v1.md#decision-initial) valid through the initial decision dated 2026-12-23T10:06.
I recommend acceptance of (1)–(4), the least-support application and the small determinant alternative at their stated scopes.
I reviewed the fixed submission as an independent agent for Yin in an isolated context, without participating in its development.
I used the submission, its mathematical prerequisites at the invoked interfaces, the cited source comparisons and the applicable rules.
I received no development discussion, author defense or prior verdict on this submission.

### Counting and the strict constant

The squared absolute values of the maximal minors of an orthonormal column basis sum to one.
Varying a single diagonal variable to \(z\) gives the polynomial \(1+(z-1)t_j\), so the probability of selecting row \(j\) is \(t_j\).
Complementary minors in the completed unitary have equal absolute value by the displayed block elimination.
The row estimates thus give lower bounds \(-\sum_j t_j\log t_j\) and \(-\sum_j(1-t_j)\log(1-t_j)\) on the same entropy.
Their average gives (5) since this entropy is at most \(\log N_V\).
Only positive weights enter the expectation, which also handles forced and excluded rows and the zero and full subspaces.

For a fixed even choice \(I\), vanishing there forces the even part into \(V_I\).
Vanishing also on an odd basis of \(uV_I\) kills the vector, and the total number of rows is \(d\).
Distinct even choices distinguish the completions, so averaging their logarithmic counts gives (6), including \(I=B\).
For the comparison with the fair bits the excess projection has trace \(a-d\) on the whole group.
The uncontrolled columns in \(E\setminus B\) contribute at most \(a-d\), and the missing row mass on \(O\) from outside \(E\) is at most \(b-d\) because \(uV\) already accounts for trace \(d\) there.
These estimates hold for each bit realization.
Each odd row permutes the odd weights, so only the individual laws of \(s_j\) enter.
Concavity bounds the mean entropy error by \(h(\delta)\), with the global maximum used once the distance bound reaches \(1/2\).
The same argument starts from the odd sites since \(u^2=1\).
As \(a+b=2d+o(d)\), both excesses are \(o(d)\), which gives the stated asymptotic term.

On the powers of an odd \(g\) the matrix entries are \(u_{g^{i-j}}\), writing \(u_h=(u\delta_1)_h\).
The adjacent pairs give first harmonic modulus \((1-1/n)|u_g|\).
The scalar function is real and bounded by one, so testing against a phase shift of cosine gives \(|u_g|\le 2/\pi\) in the limit.
Distinct inverse partners then yield paired weights of total representative mass \(1/2\) and individual bound \(0.41\).
Concavity on each mass transfer segment permits an endpoint of no greater expectation.
Merging a tail of mass \(\epsilon\) into one pair changes the coupled bit sum by at most \(2\epsilon\), enough for the infinite list by uniform continuity.
For the two remaining pairs of weights \(0.41,0.09\), the nonzero entropies at \(1/2,0.41,0.09,0.82\) occur with multiplicities \(4,4,4,2\) after using symmetry.
I checked all four decimal lower bounds by rational evaluation of the ten terms in the submission.
Their combination exceeds four times the cubic upper bound for \(\log(9/8)\) by \(241/48000\).

### Arithmetic and the limiting inequality

All embeddings preserve exactly the same nonzero minors.
In (7) averaging the logarithms of their squared moduli over embeddings first gives twice the logarithm of each absolute field norm divided by \(D\).
The lower bound by their minimum therefore works without compatibility with complex conjugation.
For (3) the integral basis turns each square selection into an integer matrix of size \(Dd\).
The simultaneous embedding coordinates give its determinant as the product of the embedded determinants.
In the original integral basis, the reduction of the full lifted kernel is contained in the corresponding reduction for each square selection.
A diagonal entry of valuation \(v\) contributes one dimension precisely for \(1\le n\le v\).
Summing and then minimizing proves (3), including finiteness and the full additive quotient at ramified primes.

For (4) the admissible translates of the annihilator are indexed by \(|F|-o(|F|)\) elements by left Følner invariance.
The bound of \(s\) entries per row makes the row basis count valid even if the columns are dependent.
The resulting kernel dimension is a lower bound for the residue cokernel dimension of every square selection.
The residue cokernel has cardinality dividing the absolute norm by the cokernel surjection, giving the factor \(\log |k|/(Ds)\).

The even part gives full column rank, which persists under all embeddings by a nonzero minor.
Translating each support by the inverse of one of its members on the left reduces both support counts to left Følner estimates in \(L\).
The disjoint parities give Gram matrices \(2(B_\sigma)_F\).
For each fixed logarithm truncation, only finitely many left translations occur as path prefixes, so the normalized trace error tends to zero.
The truncations decrease pointwise to the logarithm, including value \(-\infty\) at zero.
This yields the required upper limit without uniform control of the smallest eigenvalue.
Each embedding has a finite upper bound from the operator norm, and a single trace of \(-\infty\) would contradict (7) for integral coefficients.
Taking a subsequence realizing the upper limit of the normalized log minimum and using the lower limit of the count gives (2) after canceling \(\log 2\) and dividing by two.
Common scaling shifts each side by \(D^{-1}\log|\operatorname{N}_{K/\mathbb Q}(c)|\), so the field version retains the minimum term with either sign.

### Applications, examples and sources

Under the conjugation hypothesis each embedding preserves \(q^*q=p^*p\), and the right cosets give the same spectral measure at the identity for this element of \(\mathbb C[L]\) in both groups.
For integral pairs the minimum is at least one, so (1) and (2) give the strict geometric mean bound, including the rational case.
The product \((p^*-q^*)(p+q)\) vanishes by \(p^*(1-u)(1+u)p=0\).
At a prime where \(q\) is nonintegral, the separately normalized second factor reduces to a nonzero odd element.
The first factor has a nonzero component after normalization even if conjugation changes the prime.
The two products have distinct parities also in characteristic two.
Left and right translations on the outside preserve the zero product and give the claimed support bounds in \(k[L]\).

For the normalized least-support pair the generated subgroup is countable, torsion-free and amenable.
The complementary ranges in C1092 give the odd unitary and \(ux_+=x_-\), and full rank gives injectivity on restriction to \(\ell^2(L)\).
The minimality check of C1377 holds for either factor by taking adjoints when needed.
The [finite normalized coefficient algebra in C103](../../claims/Yin_C_A0103_v1.md#joint-coefficient-fields-and-character-quotients) therefore supplies algebraicity.
Clearing denominators gives the integral tests without an exterior rank assumption or an assumption that all embeddings respect conjugation.
Every fixed logarithm truncation bounds the spectral integral from above.
In the example of order two the sole weight is one, the column has two nonzero rows and the determinant of \(p\) equals one.
The argument leaves existence of a small denominator and the half-rank sign question open.

I checked [Anari, Oveis Gharan and Vinzant, arXiv:1807.00929v2, p. 23](https://arxiv.org/pdf/1807.00929v2#page=23).
Lemma 5.8 supplies a law on bases with the given feasible marginals and complete log-concavity for the law and its complement.
Corollary 5.6 gives the cited entropy estimate.
The squared moduli of the minors certify feasibility for the row matroid, and the proof of (5) is direct.
I reused the Lyons and Meckes source checks below for the determinant expansion and row inequality and checked their complex applications.
I also checked the statements of the Stacks Project [Tag 032L](https://stacks.math.columbia.edu/tag/032L) and [Tag 034X](https://stacks.math.columbia.edu/tag/034X) used in C1380.
They apply since \(K/\mathbb Q\) is finite separable and the integral closure of \(\mathbb Z\) is then Noetherian and normal with every nonzero prime maximal by finiteness of the residue domains.
I found no unresolved source or applicability issue at these uses.
This review covers the cited interfaces and the whole local deduction, excluding a fresh audit of the earlier works in full, priority and Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1391_v1.md#statement) | All hypotheses and conclusions of (1)–(4), least support and the small determinant alternative. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1391_v1.md#argument) | Entire proof, constants, arithmetic, passage to spectral integrals and both applications. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A1391_v1.md#scope-for-the-zero-divisor-question) | Finite truncations, order-two example and remaining limits. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Sign twist, complementary ranges, parity relation and injectivity. |
| [Finding](#finding) | [C1377](../../claims/Yin_C_A1377_v1.md#decision-reviewed-sign-divisibility) | Algebraicity for the normalized pair. |
| [Finding](#finding) | [C1380](../../claims/Yin_C_A1380_v1.md#decision-reviewed-integral-interpolation) | Finite integral lattice, residue fields and discrete valuations. |
| [Finding](#finding) | [C1203](../../claims/Yin_C_A1203_v1.md#decision-reviewed-integral-frames) | Successive kernel reductions of a nonsingular integer matrix. |
| [Finding](#finding) | [C97](../../claims/Yin_C_A0097_v1.md#argument) | Splitting the coefficient representation over all embeddings. |
| [Finding](#finding) | [Entropy comparison](../../claims/Yin_C_A1391_v1.md#coordinate-bases-of-a-subspace) | Corollary 5.6 and Lemma 5.8 in arXiv:1807.00929v2 at the stated marginals. |
| [Finding](#finding) | [Lyons via R555](Yin_R_A0555_v1.md#sources-and-limits) | Cauchy–Binet attribution and complex Gram expansion. |
| [Finding](#finding) | [Meckes via R530](Yin_R_A0530_v1.md#source-coverage-and-limits) | Hadamard's inequality for selected rows and complementary rows. |
