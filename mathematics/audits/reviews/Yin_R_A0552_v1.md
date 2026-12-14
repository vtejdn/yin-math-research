---
author: Yin
---

# Independent review of computable rank bounds from finitely many direct powers

## Finding

At 2026-12-14T12:13 UTC I independently reviewed for Yin the entire [C603 v1 candidate](../../claims/Yin_C_A0603_v1.md#decision-initial) of 2026-12-14T12:10 UTC.
The unfiltered Git blob was `0e00a0228a048145794d17e8b339eafe777b59ff`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and assignment without development dialogue, author defenses or earlier findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical arguments and the source records before consulting the supporting project reviews and R508 as a format example.

**The proof establishes (2), its explicit large-prime case and (3) at the stated scope.**
The algorithm is uniform with oracle access to the envelope under (1).
The input element needs the support bounds only through the returned level.
The proof gives no running time estimate and leaves open sufficiency of \(D(G)\) alone for all primes and the general lower bounds in A0006.

### The two rank estimates

The \(p\) multiples of the nonzero reduction are distinct even if its support has fewer than \(s\) elements.
Padding by zeros uses at most \(m^s\le\sqrt p<p\) boxes.
Their collision gives a nonzero lift \(H\) of a nonzero scalar multiple, with \(\|H\|\le sp/m\).
The floor costs at most a factor two and \(p^{1/(4s)}>4s\), giving the asserted norm bound.
Tracing \(H^*H\) on its support and using the coefficient bound \(\|H\|\le\sqrt{s}\|H\|_2\) gives \(\operatorname{rk}H\ge1/s\).
On the positive singular spectrum the logarithm is bounded above by \(\log\|H\|\).
In C598 (3) take the integral lift \(H\) and the corresponding scalar multiple of \(x\).
The reductions agree, and the nonzero scalar preserves analytic rank.
Thus the loss is at most \((1-1/(4s))\operatorname{rk}H\), giving \(1/(4s^2)\).

For (4)–(7), restricting to a subgroup preserves the trace and affiliated inverses by right cosets.
Representing a finite factor \(J\) by its regular permutation matrices multiplies the summed trace by \(|J|\), so \(D(G^r)\) suffices for the product.
The remainder \(x-a_k\) is in the value ring.
Each of the \(k\) divisions in C587 (6) is allowed since the current remainder still reduces to zero before that division.
The normalized pivot identity \(A^{-1}-I=p A^{-1}Z\) requires no analytic vanishing.
The resulting tail reduces to \(b_k\).
All coefficients of \(W\) belong to the value ring by scalar pivots prime to \(p\).
The other rational coefficients in (4) are used only in the affiliated algebra, where every nonzero integer has an inverse.

Each diagonal map has a nonempty set of coordinates and preserves rank.
Thus analytic substitution in each of the \(z\) terms factors that row through a copy of \(\theta_G x\), giving rank at most \(\operatorname{rk}_G(\theta_G x)\).
On the affiliated image of \(\theta(W_x)\), the kernel of \(P\) has dimension at most \(d-\operatorname{rk}P\).
Adding the dimension of the image under \(P\) gives the upper bound in the candidate.
Multiplication by \(U,V\) cannot increase rank.
By (5) every entry of \(UW_xV-A\) reduces to zero, which lies in the ideal in C598 (3).
Dropping the positive part there bounds \(\operatorname{rk} A-\operatorname{rk}\theta(UW_xV)\) by \(\mathcal P(A)/\log p\), giving (7) with the stated sign.
Here \(D\) ensures finiteness of the logarithm, though the search may also certify (6) on groups with logarithm \(-\infty\).

### Obtaining the formal identity

In the product of two normal locally finite \(p\)-subgroups, each finitely generated subgroup has finite \(p\)-group image modulo the first factor and a finitely generated kernel of finite index.
The kernel is a finite \(p\)-group as well.
The directed union of finite products therefore gives \(N\) in the entire group.
Projection onto the factors and the order of \(J_0\) give exactly \(N_0=N^l\times\{1\}\) in \(H_0\).

The coefficient at the identity of the translated restriction is a unit.
The restricted counts are bounded by \(n(j)\), so (1) implies the divergent sum of C601 at base \(p\).
Its algebraic implication (2) uses only local finiteness of this \(p\)-group and the count condition.
In particular the twisted trace bounds mixed products with a factor \(|F|^{s+1}\) for \(s\) output coordinates, independently of word length.
The two character selections have their costs fixed before choosing the finite subgroup.
Thus failure of \(P^*\) gives one finite \(F\), precision \(k\) and number \(l\) of coordinates, including the possibility \(l=1\).

Coordinate zero detects membership in \(N\), and the last coordinate separates the cosets of the distinct \(z_D\).
Changing the lifts in C600 (2) adds elements of the integral group algebra.
In the enlargement to \(E\), any mixed product with \(j\) scaled coefficients and intervening group elements lies in \(K^j\).
A common valuation bound would survive finite sums and extension to the \(\mathbb Z_p\)-span, hence restriction to \(F^l\) with no index loss.
This contradicts the choice of \(F,k,l\).

The finite-group part of C595 applies before any use of its analytic hypotheses.
A normalized subsequence has nonzero limit modulo \(p\).
Averaging the two regular actions gives the central idempotent for its ideal, and the traces of the finite \(p\)-power order operators on the ideal give rational coefficients for that idempotent.
The nonzero limiting minor has inverses with bounded denominators at late stages, giving \(eK^q\supseteq p^{-1}eTE\) for some \(q\).
In the descending order of the lattice bases, \(p^k\gamma\) contributes strictly below the current block or with coefficients in \(pT\) at the return, also for \(q=1\).
For \(v\ne s\), membership of \(vs^{-1}f\) in \(N_0\) would force \(N_0v=N_0s\).
The constant part of \(y'\) is integral since the two lifts agree modulo \(p^k\).
Consequently the substituted restriction has diagonal one and zeros above it.
Expanding the column before substitution gives (8) in the exact order \(\gamma\widehat w s^{-1}f\).
Expanding \(\widehat w\) on this right side gives terms of the form in (4), with the column position supplied by a coordinate row.

### Passing the identity through the averages

For each excluded label the normal closure cannot be a locally finite \(p\)-group.
If it is torsion and locally \(p\)-indicable, all orders are powers of \(p\) and one finitely generated subgroup is infinite.
Bounded orders there would give a common prime-power exponent.
The [restricted Burnside theorem used in C602](../../claims/Yin_C_A0602_v1.md#subgroups-used-in-the-proof) bounds the finite images for the fixed generator count.
There are only finitely many generating tuples for each such image, so the kernels have intersection of finite index.
This infinite finitely generated intersection has a quotient of order \(p\), whose kernel yields a finite coset action contradicting the intersection property.
This proves the required alternative inside one fixed finitely generated subgroup without a sofic restriction.

In each copy the initial average absorbs the extra coordinates of \(\lambda\).
Thus it transports (8) to the copied variables by multiplication on the left alone.
Each composition of diagonal embeddings copies to a nonempty set of \(H\)-coordinates with trivial finite component.
The alternating sum on a substituted label \(s\) has the factor \(s^{(i)}-g_i^{(i)}\) at each extra coordinate, killing every listed label.
Its remaining diagonal comes from \(s=1\).
For varying orders the suffix expansion of a generator word changes only right multipliers.
In the case with no quotient of order \(p\), the augmentation calculation of C591 v2 (9) gives \(V_i y_i=y_i\) integrally with augmentation zero modulo \(p\) for the matrix entries.
These fixed differences and the infinite-order ones also need only finitely many left labels.

The finite enlargements in \(N_0\) therefore work throughout the sequence.
For each left label \(k'\), the larger average absorbs \(k'E_{\rm init}(k')^{-1}\), giving \(E'k'E_{\rm init}=E'k'\).
The row on coordinate zero commutes with these averages and multipliers.
Hence every new block inherits a sum of the same form by distributivity, without commuting any variable past a group element.
Writing \(z_{\rm row}\) for the row called \(z\) in C602, one has \(z_{\rm row}E'=z_{\rm row}\) and \(z_{\rm row}V^*=z_{\rm row}\).
The first identity handles the new blocks and the second kills the added constant term.
In each augmentation case a generator outside \(N_0\) gives two disjoint averaged supports.
The independent coordinates and nonzero \(\lambda\) now give one fixed nonzero rational row \(P\), also for empty products.
Permuting indices preserves (4) and leaves diagonal blocks \(\bar h_{n'}I_m\) after the two contributions containing \(\overline{V^*}\) cancel.

The two outer copies of \(h_{n'}I_d\) confine both input and output to its support corner, even for strictly lower entries that do not commute with the support.
There the triangular matrix is injective with diagonal \(h_{n'}^3\).
The bounded triangular determinant formula with inherited trace weights gives \(3d\,\mathcal P(h_{n'})\) by normality.
Each finite order \(o\) contributes support mass \(1-1/o\) and logarithm \((\log o)/o\) before weighting by the other support masses.
Infinite-order differences have full support and zero logarithm.
Thus the left side of (6) tends to \(\operatorname{rk}P>0\), including the constant case.
Only after choosing one successful index must one count the finitely many terms and choose \(\epsilon>0\).
No uniform bound on that count or determinant assumption on \(H\) enters existence.

### Effective search and the border

The normal subgroup axioms, consistency after collecting repeated labels and nonvanishing at level one each have finite witnesses of failure.
The finite alphabets are computable from \(n\).
Every valid point gives an actual completed element on the marked quotient, where all labels used in an existence witness have word representatives.
Searching rational data, finite group tables and words therefore reaches such a witness without deciding which subgroup or order alternative produced it.
The coefficient pairs on either side of each variable are tested separately from constants.
The congruence uses only the collected lifts through \(k+1\).

The traced polynomials \(I-(I-B^*B/M)^j\) increase to the trace of the initial support for both \(B=A\) and the row \(B=P\).
For the logarithm use half the trace of C466 (2) on \(A^*A\), taking an integer majorant before evaluating words.
The polynomials vanish at zero and decrease to the logarithm elsewhere, so monotone convergence of the differences gives upper bounds even for limit \(-\infty\).
For a current upper bound \(u\) and \(0<a\le\log p\le b\), an upper bound on the quotient is \(\max(u/a,u/b)\).
The narrowing rational intervals thus work with either sign of \(u\).
All traces at a finite stage involve only finitely many identity bits and rational arithmetic.
Enumerating the stages together with the proposed data detects every strict inequality.

The nonempty finite alphabets are compact and the cylinders are open.
Keh25 gives a finite subcover by certificates and violations, and coverage of any proposed finite family is decidable on its finite set of coordinates.
The trivial group with completed element \(1\) gives a valid point, so the cover contains a certificate.
Including the levels of the defining tests as well as all queried marks and both lift levels in \(K\) ensures that honest markings through \(K\) avoid every selected violation.
Higher coefficients may be arbitrary.
The resulting certificate holds in \(G\) itself, since equality tests and traces for the marked subgroup agree there.
Subgroup restriction gives \(D(G^r)\) for every \(r\le R\).
Taking maxima of the two integer bounds and a minimum of the rational bounds over the finite prime range and the large-prime case preserves (2).
The divergence promise enters the existence proof only.

For the border the largest degree in \(Z\) needed at level \(j\) is \(j-1\).
The outer letters add two, and identity padding bounds the support by \((1+M)^{j+1}\), independently of the number of matrix paths or their coefficients.
The logarithm in (1) grows at most linearly, so the sum diverges.
The residue is \(BC\bmod p\) and affiliated elimination leaves the pivot and \(-\theta_G x\), giving exactly the rank increment in (3).

### Sources and limits

I checked the cited project interfaces and compared them with the findings below.
Restoring the initial selectors and omitting subsequent decisions in memory reproduced the reviewed candidate hashes for C602, C601, C600, C598, C595, C587 and C466.
The product section of C559 agrees with the blob inspected in R504.
I accept the recorded source inspections at their stated scopes, including the prime-power finite-image result in C602, the bounded corner formula and product compactness.
I found no unresolved source identification or applicability issue for these uses.
I did not re-audit the original external proofs, implement the search, assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0603_v1.md#decision-initial) | Open decision of 2026-12-14T12:10 UTC and each selected input at its actual use. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0603_v1.md#statement) | Oracle promise (1), uniform finite hypotheses and conclusion (2), explicit large-prime bounds and border (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0603_v1.md#argument) | Whole proof including (4)–(8), formal substitutions, fixed row, support calculation, effective finite cover and transfer to an arbitrary ambient group. |
| [Finding](#finding) | [C602](../../claims/Yin_C_A0602_v1.md#decision-reviewed-all-rational-relations) | Subgroup alternatives, fixed left labels, averaging and triangular comparison as in [R550](Yin_R_A0550_v1.md#finding) and [R551](Yin_R_A0551_v1.md#finding), with the entire group and formal identity checked here. |
| [Finding](#finding) | [C601](../../claims/Yin_C_A0601_v1.md#decision-reviewed-twisted-traces) | Algebraic (2) for the translated restriction on a locally finite p-group as in [R549](Yin_R_A0549_v1.md#finding). |
| [Finding](#finding) | [C600](../../claims/Yin_C_A0600_v1.md#simultaneous-application-of-the-finite-subgroup-test) | Diagonal copies, separate cosets and scalar extension as in [R548](Yin_R_A0548_v1.md#finding). |
| [Finding](#finding) | [C598](../../claims/Yin_C_A0598_v1.md#decision-reviewed-singular-lifts) | Part (3) for exact equality of reductions with a singular lift at one prime as in [R546](Yin_R_A0546_v1.md#finding). |
| [Finding](#finding) | [C595](../../claims/Yin_C_A0595_v1.md#a-row-from-consecutive-powers) | Finite-group idempotent, minor and lattice calculation through (7) as in [R543](Yin_R_A0543_v1.md#finding), retaining the right side in (8) here. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Single-group evaluation, ring operations, repeated division and affiliated elimination as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product with a finite factor by regular permutation matrices as in [R504](Yin_R_A0504_v1.md#finding). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusion and preservation of ranks by right cosets as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial majorants (2), factor two for the Gram matrix and finite word tests as in [R410](Yin_R_A0410_v1.md#finding). |
| [Finding](#finding) | [Keh25](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | May 2025 notes, pp. 7–8, Proposition 1.21 and Theorem 1.22 for the finite subcover of the product of finite alphabets. |
| [Finding](#finding) | [Zel92](../../literature/pdf/Zel92.pdf#page=2) | English issue, pp. 543–544, Theorem 2 and its Corollary for finite images at prime-power exponent, using the statement inspection in [R551](Yin_R_A0551_v1.md#sources-and-limits). |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Theorem 7.2.8 of the cited draft on sums and products in the affiliated algebra. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Author edition pp. 22–23, Proposition 2.24 on the bounded support corner with the inherited sum trace. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization, omitted zero and the scope of this conditional rank result. |
