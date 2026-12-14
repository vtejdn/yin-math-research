---
author: Yin
---

# Independent review of descent to an infinite cyclic subgroup by finite rotations

## Finding

At 2026-12-14T03:04 UTC I completed the mathematical check for Yin of the [open C548 v1](../../claims/Yin_C_A0548_v1.md#decision-initial) of 2026-12-14T02:48 UTC, unfiltered Git blob `43ea05365a7c6b780124fc76ee4beff317c99f95`.
The fixed project inputs were in the checkout at `cf1a166ec910b0eaa70ca62e318d2c424126862e`.
I received the locator, hash and questions for review in a separate agent context without development dialogue, proposer defenses or prior verdicts.
I took no part in developing the proof.
I formed my findings from the candidate, mathematical inputs and source evidence before consulting the earlier assessments and reviews of those inputs.

**The whole argument establishes the statement, including both alternative phase tests and the application to graphs.**
The decisive estimate is \(d_{q_n}+d_{q_{n+1}}=o(b_n)\).
Small degree relative to each period separately would leave a gap in the passage to constant coefficients.

### Phase and cost

Write \(\delta:=\max_{g\in F'}d(g)\) with \(d\) as in C548.
The imaginary part of
\[
  \langle(\pi(k)-I)\xi,(\pi(g^{-1})-I)\xi\rangle
                 =c(gk)-c(k)-c(g)+1
\]
gives the claimed defect with the inner product linear in the first variable.
On a word of length \(L\) in \(F'\) and inverses the total defect is at most \(\binom L2\delta^2\), by bounding each prefix displacement by its length times \(\delta\).
The additive sum on each commutator is zero.
Clearing a rational basis of relations and killing the torsion of its finitely many images therefore bounds each of these relations on \(v|_F\) by \(O_F(\delta^2)\).
The common real kernel consists precisely of restrictions of characters, since a rational linear functional with values in \(\mathbb R\) extends from the span of the images of \(F\).
Inverting the relation map on a complement gives the stated error, also when the list is empty.

When the image of \(h\) in the abelianization is torsion, the correcting character kills \(h\).
On \(F\), \(|\chi|\le\delta+O_F(\delta^2)\) and \(\delta\le2\).
Consequently \(|c-e^{i\chi}|\le d^2/2+|v-\chi|+\chi^2/2=O_F(\delta^2)\).
Taking infima proves the upper bound for \(a_F\), and the reverse comparison follows from \(d^2=2(1-\Re c)\).
The enlarged finite set and the constants are independent of the angle and tensor power.
Tensor products multiply the coefficients and add the eigenphases, yielding (7) for positive integer \(m\) with linear cost in \(m\).
For \(Q=q_n,q_{n+1}\) and \(m=O(Q/b_n)\) the bound tends to zero by (2) on \(F'\).
If the image of \(h\) has infinite order, extension in the rationalization instead gives \(\chi(h)=1\).
The resulting scalar coefficients give the quadratic bound, and the switch to dyadic periods makes both ratios \(Q/b_n\) bounded.

For lower semicontinuity the diagonal limit of the coefficients retains every finite Gram inequality.
The vectors modulo the null space have a unitary left action, with \(\|v_1\|=1\) and \(\langle v_h,v_1\rangle=e^{2\pi i\theta}\), forcing the eigenvector identity with the prescribed sign.
The maximum on a finite test passes to the limit.
For the first alternative, subadditivity at \(\lfloor x/\theta_j\rfloor\) copies bounds the approximating cost by \(Cx\).
For (4) the greedy partial sums converge to \(x\) since the residual after step \(j\) is less than \(\theta_j\).
Their costs are bounded by the indicated tail, including zero digits since the trivial representation has cost zero at zero.
Lower semicontinuity in either case gives \(e_F(x)\rightarrow0\) as \(x\downarrow0\).
The choices for each enlarged test can thus differ while the dyadic sequence works for all tests.
On a divisibility chain the second term of (2) controls \(e_F(1/q_{n+1})\) itself, hence the shifted first term tends to zero too.

### The event, the rank estimate and the model

On an exhaustion by finite tests, choose successive thresholds after which the corresponding infima are less than \(1/j\), and use pairs of cost less than \(2/j\) for the \(j\)-th test until the next threshold.
This uses only convergence on each fixed test.
In [C544](../../claims/Yin_C_A0544_v1.md#an-event-with-a-small-boundary) the separable orbit span suffices.
The complex linear Gaussian family has invariant covariance and zero pseudocovariance, so translation of its labels preserves its law.
Only \(X_{\pi(h)\xi}=e^{2\pi i m/q}X_\xi\) is needed to rotate the Haar phase.
The two real coordinates determining the half-plane signs have correlation \(\Re c(g)\), and the disagreement probability is \(\arccos(\Re c(g))/\pi\le d(g)/2\), including the degenerate endpoints.

The commuting right action in [C540](../../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary) gives a separating identity vector for the left algebra.
The group subalgebra has its regular trace, and the normal inclusion preserves affiliated ranks through the supports.
For \(Y=T^\dagger\), \(R=YT\), \(L=TY\) and \(\partial T=DT-TD\), the supported corner \(R(\partial Y)L\) equals \(-Y(\partial T)Y\).
The two adjacent corners factor through adjoints of \(RD(I-R)=-Y(\partial T)(I-R)\) and \((I-L)DL=(I-L)(\partial T)Y\), while the last corner vanishes.
This gives the factor three.
The rank for a letter equals the event disagreement, so each fixed expression has vanishing commutator rank by subadditivity and the product bound.
The uniform error \(2\epsilon\) for a fixed approximant in [C547](../../claims/Yin_C_A0547_v1.md#commutators-in-rank) permits passage to any fixed matrix over \(E_J\).
I checked these uses against [R487](Yin_R_A0487_v1.md#finding), [R483](Yin_R_A0483_v1.md#finding) and [R490](Yin_R_A0490_v1.md#finding).

For (10), the kernel of \((I-P)DP\) inside \(P\) is exactly the orthogonal sum of \(P\wedge D\) and \(P\wedge(I-D)\), by splitting a vector into its two \(D\)-components.
The remaining compression of \(PDP\) is a positive contraction on a space of trace \(\operatorname{rk}((I-P)DP)\le\operatorname{rk}[D,P]\).
The crossed-product trace pairs \(D\) with the identity Fourier coefficient of each diagonal entry, giving \(\operatorname{tr}(PD)=\operatorname{tr}_J(P)/2\).

The forward shift conjugates the diagonal to \(e^{2\pi i m/q}W\), including at the wrap.
A monomial \(h^aW^c\) has zero diagonal unless \(q\mid a\).
In that case integration in \(\lambda\) kills every nonzero \(a\), and integration in \(w\) kills every nonzero \(c\).
These are the moments in the crossed product, since \(h\) has infinite order.
The relation reduces all words to these monomials up to scalars.
The trace Hilbert space isometry thus intertwines the generated algebras normally, which preserves bounded spectral functions and meets, also after matrix amplification.
Repeated diagonal entries when \(\gcd(m,q)>1\) do not affect this argument.
The fiber trace divides by \(q\) and the graph coordinates use the sum trace.

### The field and the equation at each power

For \(m=1\) shifting the \(l\) selected coefficients into the initial interval preserves the spectral subspace for \(S\).
The \(q-k\) complementary evaluations have rank \(\min(l,q-k)\) by the Vandermonde minors.
The root average is an \(L^2\) contraction by averaging the squared absolute values and integrating in \(\lambda\).
Its limit on Laurent polynomials is the constant coefficient, hence \(k/q\rightarrow |S|\) in \(L^2\).
Since \(l/q\rightarrow1/2\) uniformly off null endpoints, the normalized meet trace tends to \((|S|-1/2)_+\).
Equality with \(|S|/2\) forces \(|S|\in\{0,1\}\).
The relative inverse of a nonzero element of \(E_J\cap U_H\) is then its actual inverse, since their product is a nonzero support projection in the same intersection.

For each \(q\ge2\) the fold of \(J'\) onto \(J\) fixes \(h\) in the first copy and transports the \(m=1\) vectors.
This proves the field property there without applying descent to \(H_q\).
The inverse of a full-support function of \(h^q\) belongs to \(U_{H_q}\), so \(F_q\) is itself a field.
By [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) the right support of the row \(X\) is a bounded projection over \(E_J\).
The increasing finite joins of its copies converge in rank to their join by normality.
The reduced words off \(H_q\) can be moved to disjoint lists of copies, so permutation invariance and square summability place the join over \(M_{H_q}\).
For a projection \(U\) there, \((I-U)\mathbb E_{H_q}(P)(I-U)=0\) is equivalent by faithfulness to \(P_i\le U\) for each copy.
This proves the support identity of [C545](../../claims/Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup), checked with [R488](Yin_R_A0488_v1.md#finding).
Only this join argument is used, with the field property obtained above independently of torsion.

In the spectral coordinate of \(H\), expectation onto \(H_q\) averages over all \(q\) roots, as is seen on the Fourier powers.
The kernel of the average of the positive support projections is the common kernel of the rows.
The first \(q\) columns form an invertible Vandermonde matrix, so this kernel is a line and every nonzero vector on it has nonzero last entry.
In particular \((I-V)_{q+1,q+1}>0\) almost everywhere.
Dividing the last column by that entry gives the unique relation with last coordinate one.
The negatives of its first \(q\) entries are the coefficients of \(f\) over \(F_q\).

The powers through \(h^{q-1}\) remain independent even over \(U_{H_q}\), and \(h^q\in F_q\).
Thus the extension over the field has degree \(q\).
Since \(2(\lfloor q/2\rfloor+1)>q\), dependence gives a denominator of degree less than \(q\) with nonzero evaluation, hence an affiliated unit by the field property.
The same reasoning applies to each nonzero factor removed in reduction.
After making the denominator monic, a Bézout identity and full support of each nonzero leading coefficient give coprimality and the same maximum degree on almost every fiber.
The denominator misses all \(q\) roots there, since a positive measure of exceptional fibers would give a positive measure of exceptional roots.
The case \(f=0\) uses the constant pair \((0,1)\).

### Loss on the intervals and passage to the common divisor

The graph has dimension one at each spectral point, so \(\operatorname{tr}(P_fD)=1/2\).
For \(d=d_q\ge1\) and \(1\le m\le q/(2d)\) the alternating real intervals and gaps have length at least \(d\) and almost surely no integral endpoint.
Each contains at least \(d\) indices, even at equality.
A common cyclic shift preserves the graph and places a gap at the end.
The last selected index is at most \(q-d-1\).
In \(AX=BY\) the products therefore have degree less than \(q\) and the contributions of different intervals have disjoint supports.
On a length \(l\) interval coprimality forces \(X=BC,\ Y=AC\) after removing the initial monomial.
The larger degree \(d\) imposes exactly \(\deg C<l-d\), with just the zero solution when \(l=d\).
The dimension is \(l-d\), and the expected total length is \(q/2\).
Thus \(\operatorname{tr}(P_f\wedge D)=1/2-md/q\), proving (12) also for a nonprimitive rotation.

For either adjacent \(Q\), if \(d_Q\ge c b_n\) on a subsequence then \(1\le m=\lfloor Q/(2d_Q)\rfloor\le Q/(2cb_n)\) and \(md_Q/Q\ge1/4\).
The same fixed graph has commutator rank tending to zero by (8)–(9), contrary to (10) and (12).
Zero degrees need no test.
For all large \(n\) the cross product thus has degree less than \(b_n\) and coefficients over \(U_{H_{b_n}}\).
Its evaluation is zero, so independence on the \(b_n\) roots makes it identically zero, including the constant case \(b_n=1\).
Pull both Bézout identities back to the same Haar point of the dual circle \(\widehat H\).
Uniqueness of a reduced quotient with monic denominator gives identical coefficients there.
The countably many comparisons hold on one conull set.
Each stabilized coefficient belongs to every tail power algebra, and the bounded injective transform in C548 puts its Fourier support in \(\bigcap_{n\ge n_0}q_n\mathbb Z=\{0\}\).
This proves rationality even for initially unbounded \(f\).

For the factorial example the tail is a function of \(x^{n!}\), leaving degree at most \((n-1)!\) with denominator one.
In the product by any nonzero polynomial, sufficiently late shifted blocks of its coefficients are disjoint from all others and nonzero.
They preclude a polynomial product even as an almost everywhere identity, by absolute convergence of the series.
This illustrates only the limitation of the degree bound relative to \(q\).

### Descent, applications and sources

Folding \(\Omega\) preserves the displacement tests by taking the finite image of each test.
A rank limit in \(U_H\) uses only countably many labels in its regular approximants.
The subgroup they generate together with \(h\) inherits the tests by restriction, and the same sequence converges to the same element there by the trace-preserving subgroup inclusion.
This proves (5) at arbitrary cardinality since every nonzero rational function of \(h\) is a unit with full support and the field is rank discrete.
The inclusions \(\mathbb C(h)\subseteq D_G\subseteq R_G\subseteq E_G\) follow from actual inversion and regularity.

I checked [C417, parts 1–2](../../claims/Yin_C_A0417_v1.md#conclusions) with [R359](Yin_R_A0359_v1.md#rank-filtrations).
In the amalgam the largest maximizer is permutation invariant, hence over \(M_H\) by the same reduced-word argument.
Equation (5) places it over \(E_H\), so the intermediate maximum over \(E_G\) is the same.
This gives equality for each subgroup input almost everywhere in the parameter.
Part 1 supplies the support assertion for every finite matrix projection and the algebraic multiplication injection over \(E_H=\mathbb C(h)\).
For part 2 each injective cyclic incidence has its own test, including both ends of a loop.
Each edge has \(R_H=E_H\), so the result for the original regular rings applies to arbitrary connected graphs with no common rank denominator.
It gives the claimed nullity group and the implication from equality of the vertex closures.

For attribution I checked the [BHV08 draft of 23 February 2007, Theorem C.4.10, pp. 376–377](../../literature/pdf/BHV08--draft-2007.pdf#page=382) and [Proposition C.1.6(iv)–(v), p. 365](../../literature/pdf/BHV08--draft-2007.pdf#page=371).
The kernel in the proof is \(\varphi(y^{-1}x)\), and continuity on the discrete group is automatic.
These are the GNS realization and permanence under products and pointwise limits proved locally in C548.
I also checked the [Gaussian half-space calculation, §6.3, pp. 283–284](../../literature/pdf/BHV08--draft-2007.pdf#page=289).
The real coordinates give precisely that angle calculation, without using any mixing conclusion.
I reused the [JZ19 regularity conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [AP18 tracial foundations checked in R350](Yin_R_A0350_v1.md#source-completeness-and-limits) and [DW13 normal form checked in R490](Yin_R_A0490_v1.md#source-coverage) at their recorded scopes.
The general tracial results apply also before countable reduction, and every reduced word uses only finitely many copies.
I found no unresolved substantive source input and did not re-audit the full external proofs.
The [divided difference test](../../claims/Yin_C_A0419_v1.md#families-of-representations) and [sofic descent](../../claims/Yin_C_A0454_v1.md#statement) have the stated comparison scopes in [R361](Yin_R_A0361_v1.md#divided-differences) and [R396](Yin_R_A0396_v1.md#sofic-descent).
Neither supplies a premise.

This review does not infer a phase test from absence of relative property (T) alone.
The graph implication leaves [universal deletion](../../tasks/Yin_T_A0003_v3.md#contract) and the [determinant bounds](../../tasks/Yin_T_A0006_v2.md#contract) undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0548_v1.md#decision-initial) | Open proposal of 2026-12-14T02:48 UTC at the inspected hash, with all declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0548_v1.md#statement) | All groups and finite tests, (1)–(4), divisibility chains, equality of filtrations, intersection, support, tensor and graph conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0548_v1.md#argument) | Whole proof, (5)–(13), both abelianization cases, all changes of scale, fibers, common coefficients, applications and factorial example. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Part 1 by the intersection in the amalgam and part 2 for the original regular rings. |
| [Finding](#finding) | [C417 operations](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Actual subgroup embeddings, rank limits, matrix supports and joins. |
| [Finding](#finding) | [C544](../../claims/Yin_C_A0544_v1.md#an-event-with-a-small-boundary) | Orbit Gaussian construction and half-plane estimate for a single eigenvector. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary) | Faithful tracial crossed product, letter ranks and relative inverse bound for regular expressions. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Join and expected support over the subgroup of powers, independent of any universal field assertion. |
| [Finding](#finding) | [C547](../../claims/Yin_C_A0547_v1.md#commutators-in-rank) | Uniform rank approximation error for the fixed graph projection and the cyclic spectral cut. |
| [Finding](#finding) | [C419](../../claims/Yin_C_A0419_v1.md#families-of-representations) | Comparison with sublinear ranks of divided differences. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#statement) | Comparison for an amenable subgroup of a sofic ambient group. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=382) | 2007 draft, Theorem C.4.10 and Proposition C.1.6, attribution for the positive definite construction. |
| [Finding](#finding) | [BHV08 Gaussian signs](../../literature/pdf/BHV08--draft-2007.pdf#page=289) | 2007 draft, §6.3, pp. 283–284, real Gaussian disagreement. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal edition, §§3–4, regular matrices, supports and finite expressions. |
| [Finding](#finding) | [AP18](Yin_R_A0350_v1.md#source-completeness-and-limits) | Author draft, Theorems 7.2.8 and 9.1.2 and Remark 9.1.3, affiliated operations and faithful conditional expectation. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) | arXiv v3, pp. 23–25, Proposition 3.7, Corollary 3.9, Example 3.11 and Remark 3.13(ii) for vertex injections and reduced words as checked in R490. |
