---
author: Yin
---

# Independent review of strong Atiyah for finite permutation actions

## Finding

On 2026-12-12T18:42 UTC a separate reviewing agent for Yin inspected the full [statement](../../claims/Yin_C_A0393_v1.md#statement) and [argument](../../claims/Yin_C_A0393_v1.md#argument) in the working version identified by the [candidate decision](../../claims/Yin_C_A0393_v1.md#decision-permutation-products).
The agent had no role in developing or repairing the proof.
The initial assignment identified the fixed candidate, review requirements and execution conditions.
The agent read the mathematical inputs and their source evidence without development discussions, drafts, strategy reports, author defenses or earlier verdicts on this candidate.
The earlier review consulted for a source objection concerns the separate spectral-chain argument identified below.

I found no unresolved gap in either assertion.
The unitriangular case uses the assumed complex strong Atiyah property of the torsion-free acting group \(P\).
The passage to groups separated on finite sets by homomorphisms into integer unitriangular groups additionally uses the soficity of \(P\) and also proves soficity of the resulting group.
The finding covers every finite \(P\)-set, including the empty set and intransitive actions.
It gives no general finite-index ascent theorem, conclusion for infinite coordinate sets, or verification of a further graph application.

### The polynomial domain

Subgroup induction preserves the regular kernel trace because a matrix over a subgroup acts by identical copies on its right cosets, and the identity vector belongs to the subgroup copy.
Thus both \(K\) and \(P\) satisfy the division criterion.
The normality of \(K\) and the finite action image give (1) with all \(d\) coset components independent over \(D\).
The conjugation defect on \(D\) is inner by \(c(q,r)\), which commutes with the new variables.
Consequently their permutation action extends the multiplication without changing the cocycle.
No section of the quotient homomorphism is required to be multiplicative.

The filtration is stable under left multiplication by the entire degree-zero division ring, including inverses of nonzero constants.
Restriction of scalars on each filtered part of a left ideal therefore gives the divisibility in (3).
The ordering used for leading terms needs to be preserved only by left multiplication by monomials.
Such multiplication shifts every exponent by the same vector, leaving the components unchanged.
The maximal-degree convention ensures that all witnesses for leading terms of degree at most \(n\) actually belong to the filtered part.
Left elimination over \(D\) therefore gives exactly its dimension.

The finite-minima argument and inclusion-exclusion count each occupied component with eventual leading coefficient \(1/m_0!\).
The \(m_0\)-th forward difference preserves divisibility by \(d\) and gives the number of occupied components, forcing all \(d\) for any nonzero ideal.
If \(XY=0\) with both factors nonzero, every element of \(BX\) kills \(Y\), while any nonzero polynomial in \(R\) preserves a nonzero component of \(Y\).
Projection away from the identity component is then injective on the filtered ideal, contradicting its leading coefficient.
For \(m_0=0\) the constant ring itself suffices.

### Moments and affiliated fractions

The subgroup \(K\) centralizes \(L\) and is normal in \(W\).
The distinct cosets represented by \(g u_q\) give the asserted embedding of (4), even when \(L\) is infinite.
Rational interpolation in the coordinates separates every coefficient in a fixed component, and positive coordinate weights leave finitely many indices at the minimal weight.
In expanding a product moment, the two weights sum to the output weight term by term, since permuting copies preserves each superdiagonal.
At weight \(w_X+w_Y\), any split other than \((w_X,w_Y)\) forces one moment below its minimum.
At those minima a quadratic choice would put the combined ordinary degree above \(h_X+h_Y\), forcing one moment above its maximum there.
The surviving binomial terms split the factorial exactly, and \(h_{q^{-1}i}\) sends the second monomial's variable \(x_j\) to \(x_{qj}\).
The coefficient order is \(M_{\mu,q}(X)\sigma_q(M_{\beta,r}(Y))c(q,r)\) for the corresponding input exponents \(\mu,\beta\).
This verifies (5) prior to any assumption about nonvanishing of the product.

The superdiagonal filtration has free abelian factors and commutators increase filtration degree, also for the finite product.
Thus \(L\) is torsion-free elementary amenable, including the trivial case \(m=1\).
The extension used for \(K\times L\) has genuine normal kernel \(K\) and quotient \(L\).
It gives a division ring in the specified affiliated algebra before the Ore fractions are identified.
The domain \(D[L]\) is stable under adjoints since taking adjoints preserves the original complex group algebra and commutes with inversion.
The two Ore conditions apply, and its fractions lie inside \(D(K\times L)\) and form a division subring containing the original group algebra.
These inclusions establish the claimed equality.

The subgroup \(K\times L\) is normal of index \(d\), so the second finite-index formula applies.
Conjugation by each representative preserves the coefficient ring and its division closure.
Clearing common denominators on the left of \(X\) and on the right of \(Y\) preserves nonvanishing and tests the product \(aXYb\) in (4).
Finite right dimension now makes injective left multiplication surjective, and cancellation gives a two-sided inverse.
Torsion projects trivially to \(P\) and hence lies in the torsion-free coordinate group.

### Marked limits and the free case

The finitely generated reduction retains all coordinates and restricts the action, so it accommodates each finite matrix support.
Using one homomorphism on every coordinate ensures equivariance.
Every relation in a fixed marking persists in the images, and each nonrelation survives eventually, either by its \(P\)-coordinate or by injectivity on a sufficiently large ball of \(H\).
This gives convergence on every finite word ball without a nested-kernel assumption.
The separation property excludes torsion and gives residual finiteness by reduction of a nonzero entry difference modulo a suitable integer.
A common finite quotient on all coordinates and the retained permutation quotient separate the required elements in the second factor of the displayed embedding.
On the product model each word test holds wherever the first model passes its projected tests, since the finite regular action detects triviality in the second coordinate for all the tested words.
Word substitution for subgroup generators costs only a fixed factor in radius.
This proves the needed soficity for the limit and all image groups.

For each fixed matrix one may lift its finitely many support words to the same free marking throughout.
Inversion on the group basis changes left multiplication to right multiplication by the inverted group elements, with transposition of the matrix for row vectors.
This unitary fixes the identity vector and preserves the sum of the diagonal traces.
Thus the right-action ranks in JZ19 give the asserted left kernel dimensions by subtraction from the number of input coordinates.
Convergence of integer ranks forces integrality of the limit.

For free groups the truncation retains the monomial formed by taking one letter from each syllable of each nontrivial difference.
Each syllable contributes exactly one letter, including for negative exponents, so its coefficient is a nonzero product of signed exponents.
Left multiplication in decreasing degree is upper unitriangular and evaluation at the constant detects the multiplier.
This checks the construction directly for any finite list, with no bound on the rank of the original free group.

### Source evidence and limits

I accept the external theorems at the scopes below after checking the original statements and their use.
I did not re-audit the complete proofs of the external papers or their foundations.

- LL18, arXiv v3, pp. 9–10 and journal p. 42, Definition 2.2 and Theorem 2.3(1),(3), use the actual affiliated closure over a field that may be \(\mathbb C\).
  The algebraic kernel is the summand cut out by the kernel projection, with dimension given by its trace.
  The theorem explicitly names \(D\) as division closure, resolving the reversed order of the names in the preceding sentence on notation.
  In the journal edition, pp. 45–46, I also checked the conjugation, transversal independence and Artinian closure argument of Lemmas 2.7–2.9.
  The finite-index formulas alone assert no division conclusion for the larger group.
- Sch00, arXiv v4, pp. 2, 5, 8–9 and appended errata, PDF pp. 25–26, permit complex coefficients and the normal extension above.
  Lin06, arXiv v2, Theorem 2.6, p. 4, requires both amenability and the domain property, which have been established separately.
- JZ19, journal pp. 466–470, gives the regular rank convention and Corollary 1.4 for complex matrices along sofic marked groups.
  I checked the [constant-function objections](../literature/JZ19/Yin_U001.md#constant-function-defect) against pp. 512–520.
  A nonzero constant minor has zero torsion length, a nonzero constant difference has no zeros, and infinitely many distinct constants already have infinitely many values at each place.
  These cases require no field-degree estimate for constants.
  For pp. 526–532 I checked the [distinct-parameter completion](../../claims/Yin_C_A0002_v1.md#argument) and its [independent finding](Yin_R_A0003_v1.md#whole-argument-finding) against the use of Proposition 9.9.
  The full tensor codomain and bounded maps give the required lower bound over distinct eigenvalues, and the finite sums using (27) involve only parameters in the current coefficient field.
  The [remaining historical attribution question](../literature/JZ19/Yin_U001.md#exact-rank-to-length) leaves the mathematical extension statement supported.
- The [truncated calculation](../../ledger/Yin_L_A0065_v1.md#three-auxiliary-group-generators) and [Magnus attribution](../../claims/Yin_C_A0376_v1.md#a-nonzero-alternating-coefficient) were checked at their cited scope.
  [Ara and Dicks, author version of 31 March 2006, p. 6](https://mat.uab.cat/~dicks/PowerSeries.pdf#page=6), Theorem 2.11 and Remarks 2.12, confirm the attribution.
  [Nagel and Römer, arXiv v2, p. 3](../../literature/pdf/NR17--arxiv-v2.pdf#page=3), Remark 3.1(i), confirms the componentwise convention for Dickson's lemma.
  Both arguments needed here are supplied in the candidate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0393_v1.md#statement) | Both classes for every finite action, with the respective hypotheses, torsion-freeness, complex regular kernel integrality and the second assertion's soficity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0393_v1.md#argument) | Whole proof through (1)–(5), affiliated localization, finite-index division, marked limits and free group specialization. |
| [Finding](#finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) for complex coefficients and the actual affiliated algebra of a torsion-free group. |
| [Finding](#finding) | [Normal crossed product](../literature/LL18/Yin_U001.md#normal-crossed-product) | Lemmas 2.7–2.8 for conjugation and coset independence, including the action kernel in the full semidirect product. |
| [Finding](#finding) | [Finite-index closure](../literature/LL18/Yin_U001.md#finite-index-closure) | Lemma 2.9 at both normal finite-index inclusions with torsion-free subgroup and division closure a skew field. |
| [Finding](#finding) | [Normal extension](../literature/Sch00/Yin_U001.md#normal-torsion-free-elementary-amenable-extensions) | Corrected Corollary 3.2 at the direct product with torsion-free nilpotent quotient. |
| [Finding](#finding) | [Ore theorem](../literature/Lin06/Yin_U001.md#amenable-domain-localization) | Theorem 2.6 for the domain over the action-kernel division ring and the amenable group of coordinates. |
| [Finding](#finding) | [Sofic limits](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Right-action convention, finite word tests and Corollary 1.4 for fixed complex matrices on sofic marked images. |
