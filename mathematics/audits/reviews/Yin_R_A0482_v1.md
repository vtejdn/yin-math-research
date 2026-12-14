---
author: Yin
---

# Independent review of polynomial determinant bounds and the limiting lines for shifts

## Finding

At 2026-12-14T01:55 UTC I independently reviewed for Yin the entire [open C539 v1 candidate](../../claims/Yin_C_A0539_v1.md#decision-initial) dated 2026-12-14T01:50 UTC.
The unfiltered Git blob was `11ec50182c109fd0c3ec65281f43ca28ef6a5768`.
The supporting project claims and source units below were present at commit `8aafc933d457d83835b296fc3d3dfa3f7e589305`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and review assignment without development dialogue, defenses or prior findings on the candidate.
I formed my initial findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and source evidence before consulting the supporting project reviews.

**The argument establishes (1)–(6) with the stated traces and quantifiers.**
The two-sided estimate (4) holds uniformly as \(s/n\rightarrow\infty\) for the first ring.
For the torsion-free family it is the loss per coordinate in growing sizes that attains the order in (2).
The shift example separates the limiting cost from any \(j=o(N^2)\) stages, with every individual logarithm in (6) finite.
This finding leaves the unrestricted lower bounds and individual divergence in A0006 open.

### The integral matrices and their laws

The relator identity in C465 bounds the regular rank of \(W\) by one.
Both \(a\) and \(b^{-1}a^2\) have infinite order by the affine action there.
The multipliers \(1+z\) on their cyclic cosets have null zero set and logarithmic mean zero.
Bounded multiplicativity thus gives zero logarithm for \(W_{11}\), including when the factors fail to have bounded inverses.
The tensor construction in C480 preserves rank one and gives the same injectivity and zero logarithm for \(V_{11}\).
The first row has rank one, so equality of the traces of its kernel and the contained kernel of \(V\) gives equality of the projections.

In C480 the target \(d^4 I_d-S\) is nonzero for \(d>1\) by rank.
It has zero augmentation, so the list of nonidentity coefficients is nonempty.
Thus \(b\ge1\) and a first pivot is available.
Reordering the \(m\) copies on both sides preserves the congruence at every prime and the coefficient norms.
Squarefreeness gives the integral lower right block before modification.
In (7) the changes put the selectors on opposite sides of the pivot, giving precisely the two linear terms and \(C_2^*PC_1\) in the stated order.
The bound \(2b\le8m/\sqrt N\) leaves room outside the first coordinates.

Before restricting the columns of \(J\), the last two row groups after scaling have constant parts \(PC_1,PC_2\) on the \(dm\) columns.
They vanish on the first coordinate in each copy and give separate diagonal blocks \(P,P\) on their chosen columns.
The triangular constant term therefore has ordinary logarithm \(2\sum_p b_p\log p\).
In the mixed derivative calculation of C468 one may take the polynomial divided by \(\sqrt\epsilon\) and add half the trace of the identity times \(\log\epsilon\).
The circle inequality then compares ordinary logarithms by decreasing the regularization from a common upper bound.
A finite lower bound excludes any kernel on the square corner by faithfulness.
Adding columns increases the output Gram operator, so its logarithm is still bounded below and its support has trace \(m+3b\).
Polar decomposition identifies its positive spectrum with that of \(J^*J\) off \(E\).

On \(E\) the last \(dm\) coordinates are killed by \(R'\), \((L')^*\) and \(S^{\oplus m}\).
Thus \(A'\) and \((A')^*\) both act by \(-d^4/q_N\) there.
The new pivot \(a e_{11}\) vanishes there and is positive on the ambient space for \(a\ge0\).
On \(I-E\) this gives \(\mathcal P(D_a)\ge2\mathcal P(J)\) with the inherited trace.
Multiplication by \(w\) leaves the singular law unchanged and gives constant coefficient \(D_a\) in the polynomial for \(Y(a)-zI\).
The corner is independent of \(w\), so for each fixed complex \(z\) the circle argument proves (9) after division by the corner trace.
Any atom would contradict this bound at its own location.
The exceptional eigenspace has relative trace \(1-(m+3b)/k\rightarrow1\), since \(d\rightarrow\infty\) and \(b/m\le4/\sqrt N\).

### Norms, trace weights and growth

The individual lifts cost at most \(N^{4960}\) each, so either assembled lift costs at most \(N^{4961}\).
The selectors and \(P\) each cost at most \(N^{1243}\).
Thus the new linear terms cost at most \(N^{6204}\) each, the triple product at most \(N^{3729}\), and each change of lift at most \(N^{2486}\).
Together with \(m\|V\|_1\le m d^4\) this gives \(\|J\|_1\le N^{4963}\) eventually, hence \(\|J^*J\|_1\le N^{9926}\).
The original \(N^{10000}\) bound gives (10) for \(A'\) as well.
The \(w\)-coefficient of \(Y_N\) is positive and dominates \(N^h e_{11}\).
Compression between cyclic coordinates gives the lower norm bound, and \(2N^h+4N^{10001}\le3N^h\) gives the upper one.

For (12), the binary characters used in C478 supply \(rk\le\Delta-1\) orthogonal diagonal projections of trace \(1/\Delta\).
The matrix units preserve adjoints and products, and their trace formula is faithful, giving isometry.
The \(w\)-coefficient remains positive and its first block gives norm at least \(\Delta a_*\).
The coefficient cost apart from \(2\Delta a_*\) is \(O(N^{11249})\) by \(\Delta\le2N^{1245}\) and \(r\le2N^3\).
Since \(\Delta a_*<N^h+\Delta\), the factor three in (1) holds also for the scalar.
The remainder \(1\le\Delta-rk\le k\) gives the asserted strictly positive \(\delta_N\).
Scaling the continuous laws replaces their potential at \(z\) by their potential at \(z/\Delta\) plus \(\log\Delta\).
Consequently zero has no mass, the continuous contribution at zero is nonnegative, and its upper bound per unit mass is \(O(\log N)\).
The negative atom has mass tending to one and log modulus \(-\log q_N+O(\log N)\) in both constructions.

The middle binomial coefficient gives \(\log q_N\ge N\log2-\log(N+1)-\sqrt N\log N\).
For (11) each increase of the prime valuation in passing from \(L(u)\) to \(L(2u)\) contributes one in the binomial valuation.
Summing the resulting bounds up to the least dyadic integer above or equal to \(r\) gives at most \(4r\log2\), including \(r=1\).
These estimates establish (1).
The disjoint intervals and distinct sites embed the direct sum with the product trace by right coset decomposition.
Translations generate all copies from generators at zero and generate all adjacent transpositions from one, proving finite generation.
The negative logarithmic determinants of the integral examples exclude soficity of each group by ES05, since normalization by \(k\) preserves the sign.
In the second ring any torsion element of the ambient group must lie in \(H_0^I\) by the quotient map, where it is trivial.
In particular the exchange action of \(\mathbb Z\) on two equal factors qualifies even though its image has order two.

### Polynomial entries and finite models

The unitary \(P_g g\) translates the group and matrix factors together, so normal ordering gives the stated integer polynomials and the normalized inner trace gives the product law.
The trace vanishes on terms indexed by \(g\ne1\), and compression between cosets separates the group indices in the norm estimate.
For a maximal weight monomial, extracting the designated cyclic exponents forces every contributing exponent to be at least the designated one.
Since every \(N(x)>1\), a strict increase in any exponent would exceed the chosen weight, even if other monomials tie for the maximum.
At each positive exponent only the first Fourier coefficient can occur in every factor.
Its positivity gives equality between the norm of its power and the power of its norm.
Independent tensor factors, the integer coefficient and the contractive extractions prove (13), including a nonzero constant row.

For every prime the maximal power in the row denominators is bounded by \(W_i\), even if different monomials realize different maxima.
Thus \(Q_i\mid L(W_i)\).
Empty rows cost zero, which also handles the zero matrix in (2).
In a single type, (13) gives \(h e_i\log N\le\log\max(1,\|C\|)\).
For the first ring, if \(s_i\) is the coefficient norm of row \(i\), then \(\log Q_i\le c s_i^{1/h}\) by (11) and (13).
Summing and applying concavity gives the upper order in (4) from (14).
Write \(x=(s/(3n))^{1/h}\).
For \(s/n\) sufficiently large the largest even \(N\le x\) satisfies \(N\ge x/2\) and all preceding estimates.
At any one site the \(n\) diagonal copies cost at most \(3nN^h\le s\) and lose at least \(nN/4\ge nx/8\) by (1).
This gives an absolute lower constant independently of \(n\), the action and the nonempty set of sites.

In Definition 2.1(3) of GKP25 substitution of \(gi\) for the tested position gives exactly \(\pi_{\sigma_g v'}(gi)=\pi_{v'}(i)\).
Taking a product with an ordinary sofic approximation supplies separation for nonidentity elements.
For finite \(I\) the identity \((gu)^{-1}gi=u^{-1}i\) works even with an action kernel, and for translations \((gi)^{-1}g=i^{-1}\) gives the required good-root test.
Only the permutation and injection conditions of C460 enter here.
No soficity of the lamp group is required.
Finite paths including reversed steps meet failed multiplication, inverse or injection tests on a vanishing fraction of roots by permutation invariance of counting measure.
For an identity path, transporting all sites to one root distinguishes each distinct pair of site and type, with repeated pairs using the same value.
The expected normalized Gram moments therefore have the claimed limits.

Conditioning on the atomic choices leaves independent atomless labels.
Repeated or identified labels do not increase the denominator beyond the product over occurrences, and zero at a bad root adds no denominator.
For each fixed conditioning with a nonzero polynomial matrix, choose a minor of largest size whose determinant polynomial is nonzero.
Induction on the variable count gives almost sure nonvanishing, so the matrix rank equals the chosen size almost surely.
Induction on leading coefficients, using (9) for every root, bounds the expected log modulus of this minor below by that of a nonzero integer.
Compact support bounds the positive parts, justifying iterated integration even before finiteness is known.
This includes constant nonzero minors when no labels remain.
Taking the exterior power of the attained rank bounds the unscaled minor by the product of positive singular values.
At most \(|V'|\) copies of each row were scaled, so the total logarithmic cost divided by \(|V'|\) is at most \(\sum_i\log Q_i\).
The identically zero specialization has omitted-zero logarithm zero.

For the expected measures of mass \(n\), compact support and the finite lower bound give a common bound \(K\) on the integrals of the negative logarithmic part off zero.
The triangular test at \(\epsilon<1\) differs from the zero mass by at most \(K/|\log\epsilon|\).
Weak convergence at fixed \(\epsilon\), followed by shrinking \(\epsilon\), therefore gives convergence of zero masses.
The logarithm truncated below at \(\log\epsilon\) with the zero contribution subtracted preserves the lower bound.
Decreasing the cutoff after taking the weak limit proves (14) even for singular matrices.

### Extensions and the two lines

At output \(u\) and input \(v\) the group label is \(uv^{-1}\), and moving \(v_u\) to the left gives the coefficient twist \(\beta_{u^{-1}}\).
For each fixed Gram moment, finitely many left translates suffice to test whether a path stays inside a section.
Their common good fraction tends to one by the left Følner condition.
Trace invariance, the compression norm bound and division by the section cardinality give exactly the same \(n\) and norm bounds as above.
For (3) the action preserves the corresponding single-\(N\) ring.
The preceding zero-mass argument applies at each extension.
For the square injective pencil, the lower bounds on all interval sections bound the upper limit in C534 (5) from below.
In C534 (3) the ranks in the two upper bounds sum to \(n\), giving (5) with the normalized inner trace.
Both projection products are contractions.

For the example the coefficient norm is bounded by \(4\|Z_N\|_1+2\Delta_N+5\).
The height action makes the two circle comparisons exact on the boundary, with central values \(z_0t\) and the identity at parameter zero.
Both ordinary logarithms have finite lower bounds, so triangular factorization gives injectivity and \(\mathcal P(T_N)\ge\mathcal P(z_0)\).
On the first plane \(A_N\) sends \((u,v)\) to \((f_0u,v-f_0u)\).
Thus the inverse image of a line of slope \(y\) has slope \(f_0(1+y)\), and the inverse image of zero is zero for \(f_0\ne0\) and the first axis for \(f_0=0\).
The last two coordinates must vanish.
Multiplication by \(z_0\) preserves the closed image line almost surely.
This gives (15) and \(Y_j=\alpha(X_j)\) with the stated shift.
The increment in either trace is \((1-\delta_N)^j\delta_N>0\), with total trace one in the limit.

Given a proposed finite set, choose \(m\ge0\) at least as large as every index in the set and enlarge it by \(0,\ldots,m\).
On the positive probability event \(z_0=\cdots=z_m=\lambda_N\), the two specified continuations use only sites beyond \(m\).
Both have positive conditional probabilities and yield different slopes by injectivity of the repeated affine map and its nonzero value at zero.
Tensor conditional expectation onto those sites would integrate the remaining variables and cannot fix the line projection.
Relative inverses preserve affiliation to the finite set supporting the expression by polar decomposition and spectral calculus.
Every bounded entry so obtained lies in that finite von Neumann algebra, excluding both limiting projections from the matrix ring over the actual regular closure.
This uses finite expressions only and makes no exclusion from its rank completion.

In the graph of \(-z_0 I_2\), a unit direction parallel to the line loses its first component under the complementary projection and retains length \(|z_0|/\sqrt{1+z_0^2}\).
The perpendicular direction retains length one.
The line event for \(\alpha(X_j)\) uses precisely the next \(j\) sites, independently of \(z_0\).
This gives the exact factor in (6) and \(a_N=\mathcal P(z_0)+O(\log N)\).
In C534 (4) the first block at radius one has logarithm \(\mathcal P(z_0)\) by the almost sure rank one, and the remaining rank three costs at most \(3\log\max(1,\|T_N\|)\) from above.
The earlier lower bound gives the stated asymptotic for the pencil.
Finally \(|a_{N,j}|\le j\delta_N|a_N|=O(j/N^2)\), proving the full moving-stage assertion.

### Source coverage

I checked the cited mathematical interfaces directly and compared them with [R407](Yin_R_A0407_v1.md#finding), [R420](Yin_R_A0420_v1.md#scalar-determinant-loss), [R409](Yin_R_A0409_v1.md#lamp-comparison), [R402](Yin_R_A0402_v1.md#filtration-limits), [R462](Yin_R_A0462_v1.md#finding) and [R459](Yin_R_A0459_v1.md#finding) at the scopes below.
I reused [R422](Yin_R_A0422_v1.md#torsion-free-polynomial-loss) for the underlying torsion-free constructions and fixed embedding, and [R477](Yin_R_A0477_v1.md#finding) for the established cyclic pencil formulas.
I checked the original passages of GKP25, Luc22, FK52, HS07 and ES05 specified below and accept the bounded determinant inputs with the source units' finite-trace adaptations.
In particular ES05 applied to \(A=B^*B\) uses \(\Delta=A^*A\), whose omitted-zero logarithmic integral is four times that for \(B\).
The cited circle calculation for \(1+z\) uses the leading coefficient one and the root on the unit circle.
I found no unresolved input at these scopes.
I did not re-audit the underlying geometric and embedding theorems, the full original analytic proofs or the approximation proof of ES05.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0539_v1.md#decision-initial) | The open input and its declared dependencies at the hash above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0539_v1.md#statement) | All quantifiers, (1)–(6), both rings and traces, examples, extensions and limiting projections. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0539_v1.md#argument) | Whole proof through (7)–(15), including both norm estimates, finite labels, singular limits, sections and the explicit shift pencil. |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Fixed group, tensor rank, prime pivots, supports, sizes, lift bounds and integral block in (2)–(5). |
| [Finding](#finding) | [C465](../../claims/Yin_C_A0465_v1.md#a-rank-one-matrix-with-augmentation-four-times-the-identity) | Relator identity, rank and infinite orders in the first entry of (4). |
| [Finding](#finding) | [C478](../../claims/Yin_C_A0478_v1.md#decision-reviewed-scalar-loss) | Prime product and binary character matrix units, coefficient norms, denominators and trace rescaling. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Regularized mixed derivative and circle mean for bounded polynomial matrices. |
| [Finding](#finding) | [C460](../../claims/Yin_C_A0460_v1.md#the-base-of-a-permutational-wreath-product) | Equation (6), separation, exact finite action and translation constructions only. |
| [Finding](#finding) | [C519](../../claims/Yin_C_A0519_v1.md#limits-of-moments) | Singular measure limit with a finite negative lower bound and compact supports. |
| [Finding](#finding) | [C534](../../claims/Yin_C_A0534_v1.md#decision-reviewed-cyclic-flags) | Recursion, ranks, triangular logarithms, projection costs and upper limit for intervals in (1)–(5). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#statement) | Actual rational regular closure by finite expressions, as in [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions). |
| [Finding](#finding) | [GKP25](../../literature/pdf/GKP25--arxiv-v3.pdf#page=3) | arXiv v3, Definition 2.1(1)–(5), action and separation conventions. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | arXiv v2, p. 23, Definition 14.14 and Example 14.17 in dimension one, with the unit's circle formula. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Published p. 529, positive sandwich and ordinary bounded product, with the unit's finite-trace argument. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Author edition p. 22, Proposition 2.24, bounded triangular blocks and corner trace weights. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#the-integral-bound-for-sofic-groups) | arXiv v2, pp. 17–18, Proposition 6.1(b), Lemma 6.4 and Theorem 5 for integral matrices. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Norm and trace conventions and the limits of these restricted results. |
