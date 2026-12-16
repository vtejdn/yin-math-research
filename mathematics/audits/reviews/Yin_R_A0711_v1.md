---
author: Yin
---

# Independent review of the diagonal weight and the triangle tests in C759

## Finding

At 2026-12-16T06:56 UTC I found the full [C759 v1 argument](../../claims/Yin_C_A0759_v1.md#decision-initial) at Git blob `c856dfd399d07ea2bec18a2c1805c6bc3c80caf8` sufficient for its stated conclusions under [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) at blob `0b4f0ddc4166a18c0e0e02f47cbf94636ff7c7f9`.
I reviewed for Yin in an isolated agent context with no part in development.
I formed and reported initial findings from the fixed proposal, the contract, the applicable rules and the necessary mathematical inputs before consulting prior independent findings on those inputs.
No proposer dialogue, author defense, working draft, strategy or previous verdict on this proposal was supplied.

The single matching in the second assertion is the translation matching \(v=u+t_*\) specified in the argument, with any subset of its positions allowed to be omitted.
The general permutation in the paragraph following (3) suffices for diagonalization, but the subsequent simultaneous detection argument uses the translation rule.
I found no unresolved mathematical premise for the conditional implications or the exclusions proved here.
The construction with a surviving boundary does not establish hyperlinearity, and the obstruction for scalar words leaves the general unitary test open.
This finding makes no Task completion assessment.

### Diagonal weights

The site shift has order dividing \(d_i\) when the cyclic subgroup is finite.
For an infinite cyclic subgroup, reduction modulo a multiple of \(b_i\) retains the lamp action and separates any fixed finite list of nonzero exponents for large enough multiples.
Finite images give the required unitary models by their regular actions.
The successive amalgams have countable factors and a common finite or infinite cyclic subgroup with its regular trace, including the trivial subgroup.
The inclusions in [C647](../../claims/Yin_C_A0647_v1.md#embeddings-for-amalgamated-products) keep these subgroups and the lamp algebras embedded, even for coincident \(h_i\)'s.

For each fixed \(b_i>1\), one displaced site and its image must agree in all \(s\) cyclic coordinates for a nontrivial shift to stabilize the choices.
The identity coefficients of the product projections give independent probabilities, so the union bound is \((b_i-1)(l^{-2}+(1-1/l)^2)^s\), tending to zero.
On each full orbit the omitted member has exactly \(1/b_i\) of its weight.
The product of \(b_i\) consecutive translated copies of \(Q_i\) vanishes by orthogonality, giving \((Q_i h_i Q_i)^{b_i}=0\) even if \(h_i^{b_i}\ne e\).
The case \(b_i=1\) contributes zero.
These are identities over \(\mathbb Z[1/l]\), so the corner inverse by geometric summation survives reduction for every \(p\ne l\), independently of divisibility of \(d_i\) by \(p\).
Compressing \(UV\) on both sides and multiplying by this inverse in the corner gives a factorization of \(\overline Q\) through \(I_m\).

The strict margin allows a finite choice of all the infinite-order site counts first and a common finite \(s\) second.
In [C464](../../claims/Yin_C_A0464_v1.md#statement) the first projection is \(I_m\) and the second is \(Q\).
Their common denominator is a power of \(l\), so there are powers \(P>1\) of \(p\) congruent to one modulo it.
The two invertible pivots have absolute values \(P I_m\) and \(P^{-1}Q+(I_n-Q)\) before repeating the projections \(a\) times.
The integral lift has a rational group-ring inverse, size \(a(m+n)\) and summed logarithm \(a(m-\operatorname{tr}Q)\log P<0\).
If the \(r\) nontrivial entries all have infinite order, restricting to those rows and columns retains width \(m\).
The shear calculation in [C753](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) applies to this identity since each infinite-order label has Haar spectral measure.
Its injective dense-range diagonal target gives \(a(m-r)\log p\) directly on \(H\), without an assertion of a rational inverse for that matrix.
Each nonidentity label has weight at least \(1/2\), giving the stated sufficient survivor count.

For the sofic inequality, choose words for the finitely many labels and products.
The permutation trace test makes the columns failing any required word equality a set of vanishing fraction, hence bounds the rank error in each fixed block by \(o(D)\) for permutation degree \(D\).
Over every field the fixed space of a permutation has dimension the number of cycles.
For finite order \(d\), fixed fractions for \(d\) and its proper divisors force asymptotically full weight on cycles of length \(d\).
For infinite order the number of cycles divided by \(D\) is at most the fraction in lengths at most \(L\) plus \(1/(L+1)\), and \(L\) can be taken arbitrarily large after the limit.
The normalized diagonal rank therefore converges to the sum in (1), whereas the product rank is at most \(mD\).

### Incidence and the two grids

Condition (2) bounds the degree along every line strictly below \(q-1\).
The constant sums to zero in \(k\), and scaling gives the other vanishing power sums.
The difference \(\lambda^{-1}\rho-\xi=\lambda^{-1}(1-r)\rho\) has coefficient \(\delta_{bc}\delta_{b'c}\) at a defect point \(c\) in the grid.
This proves (3) with \(q^3\) intermediate positions even when several defects occur on one line.
The outer units depend separately on the row and column, so their removal precedes the permutation of the columns.
The conjugate of the inverse has the same order as \(r\).

The matrix \(A_{\tau,\gamma}\) in (4) has determinant \(\gamma^3\) and sends \(d_t\) to \(d_{\tau+\gamma t}\).
The additional scaling by \(\beta\ne0\) and translation take each smaller line into a well-defined larger line of that direction, which suffices for the middle labels.
For the one-point matching, sending \((u,u+b_0)\) to the detected pair with \(\gamma=1\) sets \(\tau=t_*-b_0\).
The inverse image of the whole matching is exactly \(v=u+b_0\) at \(b\).
Each required position survives in at least one product coordinate, and all unmarked words vanish in every coordinate.
There are finitely many factors for fixed \(q\), so trace multiplication and the sum bound on multiplication errors give hyperlinearity of the generated subgroup.
Cartesian powers and products give the corresponding permutation test.
The bound \(n/m\ge q/343>8\) more than suffices for (1).

The injectivity in [C753, (8)](../../claims/Yin_C_A0753_v1.md#a-degree-bound-for-the-integral-relations) is on the full triangle module.
In particular, the leading matrix detects an occupied tensor when every row and column sum vanishes, and any competing coefficient at the corresponding line symbol would require a label of higher degree.
An arbitrary omitted summand thus injects modulo the retained boundaries.
In the semidirect law \(LX=R\) gives precisely \(e^L+Le^X-e^R\) as additive component.
The augmentation map defining \(\varphi\) is equivariant for the trivial action on \(A\).
Its graph with the negative sign intersects \(0\oplus A\) trivially, so the central cyclic group embeds.
When all coefficients are one and an omission exists, the lifted image contains the generator of \(A\), giving surjectivity and common inverse value \(-z_A\).

For the binary grid the sizes \(2^{10},q/8,q/8\) give ratio \(16\) and satisfy (2).
The cross term in the third coordinate vanishes, and \(ax,a^2x\) belong to the common subfield for grid inputs.
The indicated bijections preserve the omission rule and can carry the origin to every omission.
Conjugation on the two tensor factors shifts the parameters by \(d,d+a\), respectively.
For \(v=u+t\) this gives the new difference \(t+a\), so the claimed identities for \(L,R\) hold on \(d_t\) and extend by linearity since three such directions with distinct parameters form a basis.
Twisting the \(X\) symbol by \(L_{z_*,u'}\) is invertible, and \(\theta(L_{z,u})L_{z_*,u'}=L_{z',u'}\) by the square-zero left tensor factor.
The semilinear map carries each boundary to its primed boundary and preserves the retained submodule in both directions, as required for the group automorphism.

For the \(K\)-linear hyperplane the ratio is \(Q^9/Q^8=Q\) and \(6(Q^3-1)<Q^4-1\).
Since \(\beta K\cap C=\{0\}\), successive coordinates force \(z_0,z_1,z_2\) to vanish whenever the point maps into the grid.
At zero the chosen shifts leave precisely the diagonal matching and retain the designated value.

### Exact block maps and scalar operations

Multiplication on the left preserves disagreement of maps on a block, and multiplication on the right permutes source blocks with their dimensions unchanged.
For each finite test and each block size the finitely many internal generator maps generate a finitely generated linear group.
One product of finite quotients distinguishes all tested nonidentity return maps for that size.
Translation in the quotient moves every point for a nonidentity return, while a changed base block already has no fixed points.
Taking fibre size equal to the dimension times a common multiple of the quotient orders realizes the weights exactly.
For finitely many surviving words, a common positive moved fraction on an ultrafilter set first fixes the Cartesian power, and the trivial-word errors can then be made arbitrarily small for that power.
This proves soficity using actual block maps, including scalar discrepancies.

Distinct scalars disagree on every nonzero block, so the scalar subgroup uses equality along the ultrafilter.
Tensor products multiply the chosen scalars on the product of the good blocks, with lost weight bounded by the sum of the exceptional weights.
Conjugation of entries supplies the negative in additive notation.
All sums, pullbacks and edge corrections here use only finitely many factors or scalar sequences for each fixed field.
For weighted sums, if a bounded output error has mean square bounded away from zero, a positive weight of summands has that error bounded below.
The sum of the finitely many nonnegative input errors, including the exceptional weights, tends to zero in mean, so one can select such a summand with input errors tending to zero.
This retains the exact scalar hypotheses on its good blocks.
On the discarded blocks the squared Hilbert–Schmidt contribution is at most four times their weight.

### Prime-field array at a point

Scalar changes at the point allow subtraction of its first column and first row with the corner restored.
Every remaining entry is then a mixed difference.
Summing the direction sums counts zero \(p+1\) times and every other displacement once.
The axis sums have zero mixed differences.
If an entry has infinite order, some nonaxis direction sum has an infinite-order difference, since a finite sum of torsion elements is torsion.
If instead every entry is torsion, a common annihilator \(d\) exists and the \(d\)-torsion of \(A\) consists exactly of constant sequences of \(d\)-th roots.
Indeed the finite partition by the possible values has one cell in the ultrafilter on the set where the \(d\)-th power is one.
Multiplication by the order of the generated cyclic subgroup divided by a prime divisor yields a nonzero matrix of prime order.
For prime order different from \(p\) the direction sum identity again supplies a nonaxis difference \(b\) with \(pb\ne0\).

For \(f(\alpha u+\beta v)\), both coefficients nonzero, simultaneous dilations sum all values except \(f(s)\) off the zero line and give \((p-1)f(s)\) on it after translation by \(s\).
Subtracting two such sums and the constant off the line isolates \(pb\) on a perfect matching.
Translations in \(z\) have disjoint point supports, so tensoring copies preserves that nonzero value on every grid matching.
The rank inequality contradicts \(p\lfloor p/6\rfloor^3>8p^3\).

For order \(p\), interpolation with separate degrees at most \(p-1\) is unique by the root bound in each variable.
In the normalized nonzero matrix some term is mixed.
The prescribed differences leave only a term with coefficient \(c i!j!\) at \(uv\) modulo row and column terms, since a smaller chosen exponent in either elimination leaves degree at most zero in that variable.
This coefficient is invertible.
After copying the resulting array, the scalar \(g\) still has exact order \(p\) in the discrete group.
In the evaluation matrix for \(g^{uv}\), the monic column change is triangular with diagonal one.
Above the new diagonal the entries vanish, and on or below it every factor \(g^u-g^a\) has linear coefficient \(u-a\ne0\) in \(T=g-1\).
Thus the matrix is an invertible lower triangular matrix times \(\operatorname{diag}(T^j)\) over \(\mathbb F_p[T]/(T^p)\).
The sum of regular ranks is \(\sum_{j=0}^{p-1}(p-j)=p(p+1)/2\).
The all-ones matrix costs at most \(p\) in ordinary rank on a regular cycle.
Almost all points of the permutation models lie on \(p\)-cycles for the same word representing \(g\).
Hence (3) would give \(\lfloor p/6\rfloor^3(p-1)/2\le p^3\), impossible in the stated range.
This proves the row-plus-column assertion for all orders.

### Cubic restriction and the two limits

Summing translates over \(\ker L_c\) gives the fibre sum without a multiplicity.
Summation over \(K^\times\) after dilation about the specified level gives \((Q-1)(F_c(x)-F_c(y))\) there and \(F_c(y)-F_c(x)\) elsewhere.
The latter depends only on \(u,v\) and can be subtracted via \(\xi\), since a line determines \(v-u\).
This yields (5).
Writing \(r=(\tau-c)/\gamma\), the three coefficients of the restricted form divided by \(\gamma^2\) are \(r^2,2r,1\).
They form a prime-field basis because \(p\) is odd and any \(r\) outside the prime field has degree three in this extension.
Each level therefore restricts to one point, giving (6).

No division by \(Q\) in \(A\) is justified here.
Instead \(\Delta_u\Delta_v(F_c(x)-F_c(y))\) lies in the constant \(Q\)-torsion subgroup, where the ordinary circle limit is injective.
The difference between the restricted fibre array and its constant limit consequently has zero triple differences.
Removing the value at a base point in \(z\) by a middle-edge correction leaves only row and column terms for each \(z\).
Changes to \(\lambda,\rho\) remove these with the respective signs.
This realizes the limiting fibre array exactly in the discrete comparison, even at \(p\)-power orders.

For a surviving entry, choose \(c\ne t_*\) and \(\gamma\) with the required ratio outside the prime field.
The limiting fibre array is supported at one point with a diagonal matrix there.
The rectangle with rows \(0,1\) and columns \(0,2\) detects its nonzero corner alone, contradicting the preceding assertion.
The hyperplane restriction preserves the hypotheses.
With exact scalar unmarked words the projective image at each coordinate is finitely generated and linear by conjugation on the full matrix algebra.
A surviving projective word would survive in a finite quotient and contradict the sofic exclusion.
Thus the marked words are scalar and the limit argument applies.

### A common scalar and its consequences

For \(s=\lfloor Q/6\rfloor\) the remainder \(Q-6s\) is between one and five and is nonzero modulo \(p\).
The fibre \(L_0=x\) fixes \(z_2=x\) and the matching fixes \(z_0=v-u\), leaving \(s\) choices for \(z_1\) when both tests pass.
The complement of \(C\) has more than \(p\) elements, so one can choose an affine prime-field line meeting both sets and avoiding zero.
On such a line zero mixed differences for \(f(v'-u')\) imply \(f(x+y)-f(0)=f(x)-f(0)+f(y)-f(0)\).
An additive map from the prime field has image of size one or \(p\), excluding exactly two distinct values.
Using (6) across \(C\) therefore gives \(Qsa=0\) in the circle.
A fixed tensor power reduces any nonzero such \(a\) to prime order \(l\).

For \(l=p\), the three commuting augmentation generators have \(p\)-th powers zero, so any product of more than \(3(p-1)\) generators vanishes.
The nonzero augmentation of \(\mathbf 1_C\) makes it invertible in this group algebra.
The bijection in the restricted coordinate realizes all translates, and the inverse combination isolates one point with the nonzero two-valued matrix, a contradiction.
For \(l\ne p\), \(c=-1/2\) makes \(L_c=z_2+z_1+c^2z_0\), giving the convolution in (8).
Orthogonality over a splitting field holds because \(p\) is invertible there, so a nonzero nontrivial Fourier coefficient stays nonzero on squaring, including in characteristic two.
At \(t\in C\setminus\{c\}\) some fibre difference is nonzero.
An outside point off the line through \(t,c\) supplies a line through \(t\) avoiding \(c\).
There (6) makes the difference constant since \(Q\) is invertible modulo \(l\) and the additive part must vanish.
The outside point contradicts constancy.

A uniform gap from the scalar circle forces the finitely many approximate relators, including the ratios identifying marked words when required, to be scalar eventually.
For the common value the finite quotient argument applies to every mark at once, giving the same contradiction to (1) if that projective value survives.
For a common finite Weyl normalizer, a nontrivial label permutation fixes at most half the labels, and a nontrivial phase character with identity permutation sums to zero.
The squared distance bound \(2-\sqrt2\) from [C644](../../claims/Yin_C_A0644_v1.md#defects-confined-to-the-hypercenter) is uniform and requires no bound on scalar orders.

For a central quotient of a group locally embeddable in finite groups, finite tests can include all prefixes, inverses and commutators with the lifted generators.
Centrality of the unmarked words and, when needed, the marked ratios holds inside the finite subgroup generated by the images.
Its quotient by its center forces the marked words to vanish by the corresponding finite test.
Injectivity on tested portions then forces centrality of the lifted marks inside the generated subgroup of \(E\).
The image of the lifted triangle subgroup is finitely generated abelian, so projection onto a cyclic summand and a circle character separate a surviving element.
Pullback preserves the required equalities.

The joint eigenspaces of the central words in a finite regular representation are invariant under every label.
Sampling with dimension weights makes the monomial expectation the regular trace.
For any fixed \(N\) the finitely many tested monomials have eventual traces zero or one according to the lifted relations, with character multiplier one in the latter case.
The Laurent coefficients in one variable are \(4^{-N}\binom{2N}{N+j}\) for \(-N\le j\le N\).
They are nonnegative, and the central term is largest, giving the lower bound \((2N+1)^{-b}\) from the constant monomial alone.
Outside any prescribed neighborhood the product decays exponentially in \(N\), so choosing the power first and then the tested portion gives a nonzero joint space in the neighborhood.
Shrinking neighborhoods yield the forbidden scalar models, without a rank condition on the central kernel.

### Unrestricted unitary formulation

For fixed \(q\) there are finitely many unmarked words.
The proposed error bound kills them in the unitary metric ultraproduct and the lower limit keeps the designated word nontrivial.
On each finite test the nonidentity images have a simultaneous positive distance \(\delta\) from the identity on an ultrafilter set.
Adjoining an identity summand of equal dimension gives trace modulus squared at most \(1-\delta^2/4\) by the normalized Hilbert–Schmidt identity.
Choosing a fixed tensor power before the coordinate controls traces and multiplies the error bound by at most that power.
Conversely the regular trace tests on the finite list of prefixes and inverse pairs give convergence of the identity and adjoint errors to zero by unitarity.
The marked squared distance tends to two while the unmarked sum tends to zero.
The equivalence concerns the presentation with just the unmarked relations and supplies no construction of the required sequence.

### Source checks and prior coverage

I checked the independent arrangements and bindings of [R406](Yin_R_A0406_v1.md#finding), [R408](Yin_R_A0408_v1.md#finding), [R595](Yin_R_A0595_v1.md#finding), [R596](Yin_R_A0596_v1.md#finding), [R598](Yin_R_A0598_v1.md#finding), [R704](Yin_R_A0704_v1.md#finding) and [R705](Yin_R_A0705_v1.md#finding).
Removing the later adoption decision and restoring the original selector in memory reproduced the recorded proposal blobs of C464, C467, C644, C645, C647 and C753, respectively, with both last reviews on the same C753 input.
I reused the unchanged projection comparison, Weyl gap, tracial amalgamation, grid, boundary, lift and logarithm arguments only at the interfaces checked above.
The [bounded product rule](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) applies to invertible factors in C464.
The [kernel-removed product and triangular rules](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) apply to the weak isomorphisms in C753, using the positive singular values and summed trace.
I checked [Brown, Dykema and Jung, Corollary 4.5](../../literature/pdf/BDJ08--arxiv.pdf#page=20) for separable preduals and a hyperfinite common algebra, with the subgroup expectation and normal form verified in C647 and R598.
The projective count in C645 and the specific character choices in C467 supply comparisons only.
I checked the construction using equality of block maps and the local character selection directly.

I verified the finite-field description in [Hungerford, V.5.6–5.9](../../literature/pdf/Hun74.pdf#page=306) on printed pp. 280–281 and the cyclic decomposition in [II.2.1](../../literature/pdf/Hun74.pdf#page=102) on p. 76.
The roots of \(X^Q-X\) remain roots of \(X^{Q^r}-X\) by iteration, and their distinctness follows from the derivative \(-1\).
I checked [Balci and Skandalis, Proposition 3.4 and Remark 3.6](../../literature/pdf/BS15.pdf#page=7) on pp. 7–8 for the countable quotient and the permutation traces on a free presentation.
I checked [Nica, p. 1](../../literature/pdf/Nic13--arxiv-v1.pdf#page=1) for Malcev's theorem, applied separately to each finitely generated linear image.
The Weyl calculation uses [Prasad, Proposition 6.1 and Theorem 6.2](../../literature/pdf/Pra09--arxiv-v1.pdf#page=5) for attribution as recorded in C644, with ordinary trace divided by the matrix size before taking the squared modulus.

For the contract's hyperlinear equivalence I checked [Ozawa, Proposition 7.1](../../literature/pdf/Oza04--arxiv-v2.pdf#page=23) on pp. 23–24 and [Pestov, Definition 3.2](../../literature/pdf/Pes08.pdf#page=6) and [Theorem 8.5](../../literature/pdf/Pes08.pdf#page=20).
These cover countable groups and the regular trace construction, whereas [Rădulescu, Proposition 2.5](../../literature/pdf/Rad08.pdf#page=4) alone assumes infinite nontrivial conjugacy classes.
I accept the established external inputs at these checked interfaces without a full review of their original proofs.
I found no outstanding source issue affecting this use and make no priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C759 v1 proposal](../../claims/Yin_C_A0759_v1.md#decision-initial) | Fixed proposal and declared mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0759_v1.md#statement) | All three assertions, with the single-point translation matching defined in the argument. |
| [Finding](#finding) | [Projective hypotheses](../../claims/Yin_C_A0759_v1.md#a-restriction-on-projective-approximations) | All three cases, varying dimensions and phases, entire good blocks and weighted sums. |
| [Finding](#finding) | [Weight](../../claims/Yin_C_A0759_v1.md#the-exact-weight-for-the-diagonal-test) | All orders, successive amalgams, projection compression, integral inverse test and sofic inequality. |
| [Finding](#finding) | [Incidence](../../claims/Yin_C_A0759_v1.md#triangle-relations-and-restriction-of-the-indices) | Rectangular grids, (2)–(4), subfield pullbacks and simultaneous detection. |
| [Finding](#finding) | [Other grids](../../claims/Yin_C_A0759_v1.md#semidirect-products-central-quotients-and-transitivity) | Omissions, central quotient, binary automorphisms and linear hyperplane restriction. |
| [Finding](#finding) | [Discrete comparison](../../claims/Yin_C_A0759_v1.md#the-discrete-comparison) | Equality of internal maps, weighted fibres, soficity and scalar operations. |
| [Finding](#finding) | [Prime-field point](../../claims/Yin_C_A0759_v1.md#scalar-defects-at-one-point-over-the-prime-field) | Mixed differences in every order and regular ranks in characteristic p. |
| [Finding](#finding) | [Cubic restriction](../../claims/Yin_C_A0759_v1.md#projection-onto-a-coordinate-over-the-cubic-extension) | Fibre sums, (5)–(6), torsion and exact realization of limiting arrays. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_A0759_v1.md#the-matching-at-one-point) | Diagonal contradiction, hyperplane restriction and exact projective images. |
| [Finding](#finding) | [Common scalar](../../claims/Yin_C_A0759_v1.md#the-original-grid-with-a-common-central-value) | Arbitrary sets of the stated size, both prime-order cases, (7)–(8). |
| [Finding](#finding) | [Models](../../claims/Yin_C_A0759_v1.md#consequences-for-concrete-models) | Uniform distance, Weyl normalizers and approximate equality of marks. |
| [Finding](#finding) | [Central quotients](../../claims/Yin_C_A0759_v1.md#central-quotients-of-groups-locally-embeddable-in-finite-groups) | All three patterns, local embeddings, separation by characters and selection of joint eigenspaces. |
| [Finding](#finding) | [Remaining test](../../claims/Yin_C_A0759_v1.md#remaining-unitary-question) | Both directions for a fixed field and fixed mark with unrestricted unitaries. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0759_v1.md#sources-and-scope) | Attribution, comparisons and limitations. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#upgraded-question) | Determinant convention and hyperlinear equivalence only. |
| [Finding](#finding) | [C647](../../claims/Yin_C_A0647_v1.md#embeddings-for-amalgamated-products) | Countable hyperlinear factors amalgamated over cyclic subgroups. |
| [Finding](#finding) | [C464](../../claims/Yin_C_A0464_v1.md#statement) | Comparison (1)–(2) with finite scalar extension and rational inverse. |
| [Finding](#finding) | [C753 integral](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Infinite-order labels and shear elimination. |
| [Finding](#finding) | [C753 grid](../../claims/Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | Grid size, interpolation and vanishing power sums. |
| [Finding](#finding) | [C753 labels](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Tensor factors, label products and direction changes. |
| [Finding](#finding) | [C753 degree](../../claims/Yin_C_A0753_v1.md#a-degree-bound-for-the-integral-relations) | Full boundary injectivity before omissions. |
| [Finding](#finding) | [C753 omissions](../../claims/Yin_C_A0753_v1.md#omitting-the-marked-relations) | Free summand and reference for cyclic decomposition. |
| [Finding](#finding) | [C753 lifts](../../claims/Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Lifted triangle identities and conjugation convention. |
| [Finding](#finding) | [BS15](../literature/BS15/Yin_U001.md#bs15-u001) | Permutation criterion and restriction to finitely many labels. |
| [Finding](#finding) | [Hun74 fields](../../literature/pdf/Hun74.pdf#page=307) | Finite fields and prescribed extension degrees, pp. 280–281. |
| [Finding](#finding) | [Hun74 groups](../../literature/pdf/Hun74.pdf#page=102) | Finitely generated abelian groups and separating characters. |
| [Finding](#finding) | [Nic13](../literature/Nic13/Yin_U001.md#nic13-u001) | Malcev's theorem for coordinate linear groups. |
| [Finding](#finding) | [C644](../../claims/Yin_C_A0644_v1.md#defects-confined-to-the-hypercenter) | Uniform gap for a common finite Weyl normalizer. |
| [Finding](#finding) | [C645](../../claims/Yin_C_A0645_v1.md#passing-to-permutations-and-finite-linear-images) | Comparison with the projective block argument. |
| [Finding](#finding) | [C467](../../claims/Yin_C_A0467_v1.md#selected-characters) | Comparison with the earlier phase selection. |
