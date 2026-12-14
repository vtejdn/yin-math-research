---
author: Yin
---

# Independent review of finitary actions and traces at one prime

## Finding

At 2026-12-14T14:45 UTC I independently reviewed for Yin the entire [C618 v1 candidate](../../claims/Yin_C_A0618_v1.md#decision-initial) of 2026-12-14T14:40 UTC.
Its unfiltered Git blob was `52076b5c64ae416bf105ab35e9cbe16de2781131`.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed input, review scope and instructions without proposer dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the supporting mathematics before consulting the project reviews and R508 as a format example.

The proof establishes (2) with finite support at each precision, (3) under the stated divergence assumption, the counterexample to removing that assumption and the conditional injectivity result, including both examples of separating families.
I found no mathematical gap.
The determinant hypothesis is on one group, and the application still assumes local finiteness of the radical and separation as specified in the statement.
This leaves both the unrestricted comparison and the lower bounds of A0006 open.

### Integrality and translation

For finitely many integral elements the monomials with each exponent below the corresponding monic degree span a module containing one and stable under multiplication by every element of the generated ring.
The matrix on the list can be taken over \(\mathbb Z_{(p)}\) even if the list is dependent.
The list, viewed as a column, is an eigenvector of this matrix with the multiplier as eigenvalue, so the characteristic polynomial annihilates that multiplier.
A rational root of negative valuation would have a uniquely smallest valuation in the leading term of a monic equation.
Consequently \(p^jR\cap\mathbb Z=p^j\mathbb Z\), which embeds \(\mathbb Z_p\) in \(\widehat R\).
If \(p^s x=0\) in the completion, a representative of \(x\) at level \(j+s\) lies in \(p^jR\) by cancellation in \(\mathbb C\).
Thus \(x=0\), and the other prime factors of any nonzero integer are units.

For each fixed \(F,j\), the algebra in (1) lies between \(\mathbb Z_pF\) and \(p^{-d}\mathbb Z_pF\) for some \(d\).
Each nonzero coordinate projection of a submodule in this range admits a generator of smallest valuation, so successively splitting off lifts gives a full lattice basis.
The divided integral lift differs from the original generator by an element of \(\mathbb Z_pF\).
Left multiplication preserves the lattice, and its characteristic polynomial in the group basis is rational, hence has coefficients in \(\mathbb Z_p\cap\mathbb Q=\mathbb Z_{(p)}\).
Applying the characteristic polynomial identity to the unit gives a relation in \(\mathbb Q F\), valid in every complex representation by scalar extension.
All the eigenvalues and hence the trace belong to \(R\).
After multiplication by \(p^j\) this gives the congruence in (4) for each character combination on \(F\).
Outside \(F\) every term vanishes at this precision.

For the left translate the visible set is \(t^{-1}E_j\).
If \(F\) contains it, then \(\langle F,t\rangle\) is finite and contains \(E_j\).
Multiplication by \(t^{-1}\) in that larger algebra followed by subtraction of the integral terms outside \(F\) gives the translated generator.
The smaller algebra inherits the bound, and the counts are unchanged.

### The first intersection

The union of the supports on a finite subgroup is finite and invariant since conjugation permutes them.
In the finite field case the orbits of finitely many preimages span an invariant finite dimensional space on which every prescribed difference has its full image.
The normalized fixed-vector character there is \(q^{-\operatorname{rank}(\rho(g)-I)}\), with \(q\) a unit at \(p\).
Both functions \(w\) are therefore admissible in (4) and vanish exactly on the corresponding kernels.

For a positive integer \(z\), reduction of \((1+T)^{z-1}\) modulo \(p\) and \(T^{p^m}\) leaves the exponent \((z-1)\bmod p^m\).
The coefficient of \(T^{p^m-1}\) detects \(p^m\mid z\), with the stated sign also valid for \(p=2\).
Continuity on \(\mathbb Z_p\) and density give integrality and this congruence for every rational argument used here.
At zero \(P_m(0)=1\) exactly, and at each fixed nonzero argument the power in the proof eventually lies in \(p^{p^m}\mathbb Z_{(p)}\).
Clearing denominators makes each finite product times \(f\) an admissible character combination by tensor products, and the original values are integral, so integer cancellation applies in \(\widehat R\).
For a fixed precision only \(E_j\) matters, first for passage to the limit and then for choosing finitely many kernels that exclude \(E_j\setminus K\).
This yields (5), including the empty family, and translation gives (2).

### Recovering the individual characters

On each finite subgroup the sum of the difference images is invariant and finite dimensional.
It computes the finite-rank trace because each difference acts trivially on the quotient.
For \(h\in K\), substitution \(u=hg\) in (5) with coefficients \(b_{h^{-1}u}\) gives (6) by conjugacy of \(hg\) and \(gh\).

On \(K\) every difference image is preserved by all the commuting operators.
An operator of order \(n\) is diagonalizable over \(\mathbb C\) because \(T^n-1\) has simple roots.
Splitting by one nonscalar operator and inducting on dimension diagonalizes the whole family on each such image.
For each \(g\in K\) the image of \(\rho(g)-I\) is exactly the direct sum of the simultaneous eigenspaces on which \(g\) acts nontrivially.
Thus each nontrivial character has finite multiplicity, only finitely many are detected on any finite set, and (7) needs no simultaneous basis of the whole space.

In the induction for a target with no product of length less than \(m>0\), an element detecting the target forces at least one factor from a finite list.
After removing that factor a product of length less than \(m-1\) for the quotient would contradict the original lower bound.
The induction also handles a quotient with no product of length at most \(m-1\), since at length zero a single witness separates a nontrivial target from the identity.
The union of the tests therefore generates a finite \(H\) with the claimed property.
Every shortest representing tuple has each factor nontrivial on \(H\), since deletion would otherwise give a shorter agreement there.

For fixed \(g\) only the characters detected on \(\{g\}\cup H\) enter the expansion.
Summation against \(\eta(h)^{-1}\) annihilates every nonmatching product by translation on \(H\), even if \(H\) is nonabelian.
Any constant choice or factor trivial on \(H\) leaves fewer than \(m\) factors there and cannot survive.
All global representing tuples occur, using only the finite list detected on \(H\).
Their positive multiplicities thus give a single positive integer independent of \(g\), cancellable together with \(|H|\) even when divisible by \(p\).
This proves (8), and finite sums and complex conjugation supply every finite product with inverses.

### Mixed orders and the count hypothesis

On \(K\cap E_j\) the coprime exponents \(p^u,t\) allow the two component maps to be recovered by powers, including when either exponent is one.
The prime-to-\(p\) averages have denominators dividing \(t^r\) and select the joint identity on those coordinates.
All terms in the resulting test come from (8), giving (10) separately at each precision.
No averaging by a growing \(p\)-power denominator occurs.

After replacing the finitely many coefficients by integer lifts the resulting sum belongs to a rational cyclotomic field and lies in \(p^jR\).
The compatible primitive roots in C597 define embeddings on these fields since irreducibility over \(\mathbb Q_p\) implies irreducibility over \(\mathbb Q\).
The quotient of the sum by \(p^j\) is integral over \(\mathbb Z_{(p)}\), hence has nonnegative local valuation by the monic equation.
This transfers each finite congruence without requiring a map of the entire completion into one field.
Every character on the product of Prüfer groups agrees with a monomial on the finite level containing the visible images.
Regrouping on fibres of \(\beta_p\) within \(\ker\beta'\) is valid at each precision, and each coefficient of valuation below \(j\) needs a distinct original term of valuation below \(j\).
Thus \(n_a(j)\le n_b(j)\), so C597 (2) applies with the same divergence by comparison.
The equality \(a_1=0\) gives (9), with the empty list already covered by (2).
Every \(g\in K\setminus L\) is detected by some simultaneous character on a nonzero difference image.
A finite list suffices on \(E_j\), and taking all precisions and translating proves (3).

On the product of two Prüfer groups the two diagonal coordinates give a faithful representation with commuting image.
For a convergent envelope in C606 the integer family has identity coefficient one and all Fourier sums zero.
Its simultaneous bounds include \(r=0\) in C606 (8), exactly (1) here.
With \(K=U\) and \(L=\{1\}\) the identity coefficient violates the asserted vanishing if the growth condition is dropped.
An exponential count bound would force vanishing by C597, excluding this example from the rational expressions.

### Application and sources

Under \(D(G)\), C587 gives a well-defined homomorphism on the completed values without assuming injectivity.
For \(x\) in its kernel the restriction of a lift of \(t^{-1}x\) modulo \(p^j\) to \(S\) may be supported on \(F\) containing \(E_j\).
C604 (1) puts the divided restriction in \(\mathcal A_S\cap\mathbb QF\).
By C604 (2) for the identity quotient, the \(\mathbb Z_p\)-span is an algebra between \(\mathbb Z_pF\) and \(|F|^{-1}\mathbb Z_pF\).
The actual generator differs by an integral element as in C615.
Truncation of the normalized inverse through degree \(j-1\) uses words of length at most \(j+1\) with the two exterior labels.
Hence C597 (7) gives divergence by harmonic comparison on each coset.
For trivial \(L\) this forces \(x_t=0\) for every \(t\).
In a monomial action each cycle of length \(k>1\) has fixed space of dimension at most one on its coordinate span, and cycles are finite by local finiteness.
Finite rank permits only finitely many moved lines, and the common kernel of the permutations acts diagonally in each original representation.
Separation therefore gives precisely the required trivial intersection.

I checked Hungerford's retained printing, Theorem VII.5.2(ii) and the remark on p. 367, and accept the characteristic polynomial identity used in the two finite matrix calculations.
Both matrices can be taken over \(\mathbb Q\), so the field statement suffices.
The candidate gives no locator for that identity.
The decision can cite the checked passage below and identify Theorem VIII.5.5 on p. 396 as attribution for its local proof that the integral elements form a ring.
I inspected the statements and accompanying arguments on pp. 367 and 395–396 without rechecking the underlying invariant factor theory.
I checked the distributed zeros and valuation bounds of Fresnel and de Mathan, Lemmas 2–3, against C597 and used the recorded inspection of Hungerford IV.3.9 for extension to the abelian group in C606, since the Prüfer target is divisible.

Restoring the original selectors and omitting the later decisions in memory reproduced the reviewed candidate hashes for C587, C597, C604, C606 and C615.
I checked the invoked arguments and interfaces against the findings below and reused their unchanged supporting results at those scopes.
I found no outstanding mathematical dependency or unidentified source for these uses.
I did not re-audit all underlying source proofs, assess novelty or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0618_v1.md#decision-initial) | Open decision of 2026-12-14T14:40 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0618_v1.md#statement) | Both fibre conclusions, the growth limitation, the injectivity assertion and the separating families. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0618_v1.md#argument) | Whole argument through (4)–(10), including translation, integer cancellation, kernel tests, finite detection, mixed orders, the example and the application. |
| [Finding](#finding) | [C615](../../claims/Yin_C_A0615_v1.md#application-to-the-sofic-radical) | Passage from a kernel to the bounded algebra on each finite subgroup as in [R565](Yin_R_A0565_v1.md#finding). |
| [Finding](#finding) | [C604](../../claims/Yin_C_A0604_v1.md#the-determinant-bound-and-finite-subgroups) | Divided lifts (1) and the identity quotient in (2) under the single group hypothesis as in [R553](Yin_R_A0553_v1.md#finding). |
| [Finding](#finding) | [C597 valuations](../../claims/Yin_C_A0597_v1.md#valuations-and-distributed-zeros) | Compatible cyclotomic fields, valuations and regrouping as in [R545](Yin_R_A0545_v1.md#finding). |
| [Finding](#finding) | [C597 uniqueness](../../claims/Yin_C_A0597_v1.md#fourier-uniqueness-and-a-limitation) | Condition (2) on every finite product of Prüfer groups with pushed coefficients in \(\mathbb Z_p\). |
| [Finding](#finding) | [C597 support](../../claims/Yin_C_A0597_v1.md#support-of-a-rational-expression-and-the-normal-subgroup) | Exponential count (7) for a rational expression and its restriction to a coset. |
| [Finding](#finding) | [C606 example](../../claims/Yin_C_A0606_v1.md#statement) | Integer family on two Prüfer groups with identity coefficient one and zero Fourier sums as in [R555](Yin_R_A0555_v1.md#finding). |
| [Finding](#finding) | [C606 bounds](../../claims/Yin_C_A0606_v1.md#a-criterion-for-the-finite-tests) | Abelian implication in (3), including the single copy in (8), and exclusion from rational evaluation as in [R556](Yin_R_A0556_v1.md#finding). |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Homomorphism and normalization under \(D(G)\) as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [Hungerford, VII.5.2(ii)](../../literature/pdf/Hun74.pdf#page=393) | Cayley–Hamilton over a field, p. 367, for the two rational matrices. |
| [Finding](#finding) | [Hungerford, VIII.5.5](../../literature/pdf/Hun74.pdf#page=422) | Attribution for the finite module argument on integral elements, pp. 395–396. |
| [Finding](#finding) | [Hungerford, IV.3.9](../literature/Hun74/Yin_U003.md#proof-audit) | Extension into a divisible abelian group in C606. |
| [Finding](#finding) | [Fresnel and de Mathan](../../literature/pdf/FM78.pdf#page=8) | Lemmas 2–3, pp. 231–232, on the coset counts and valuation estimates used in C597. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, regular trace summed on the diagonal and the remaining lower-bound questions. |
