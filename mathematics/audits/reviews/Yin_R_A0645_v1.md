---
author: Yin
---

# Independent review of a zero Fuglede–Kadison determinant from a cyclic trace

## Finding

At 2026-12-15T22:04 UTC I completed the mathematical inspection for Yin of the [C694 v1 candidate](../../claims/Yin_C_A0694_v1.md#decision-initial) dated 2026-12-15T22:00 UTC, unfiltered Git blob 25f6225d5ea6a131b383feea6be43dcaced23ddb.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input and scope without drafts, development discussion, author defenses or prior verdicts.
I formed and reported my first findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary mathematical inputs before consulting prior findings on those inputs.
I then checked the earlier independent findings and their bindings at the unchanged scopes used below and compared the indicated source passages.

**The argument proves the statement in both classes, including the rate on one injective integral Gram matrix and the conditional algebraic consequences.**
The fixed word comparison through finite Heisenberg subgroups is valid with torsion allowed.
The premise (1) remains open, and nonintegral constant dimensions alone do not supply it.
This review makes no Task completion assessment.

### Obtaining the two projections

I checked the passage from (1) to an integral kernel against [R489](Yin_R_A0489_v1.md#finding).
The central transfer of C545 allows an arbitrary original group and a projection in the complex rank closure.
Rank approximation of that projection preserves nonvanishing once the error is smaller than the absolute pairing, since the norm of a difference of projections is at most one.
One expression uses finitely many labels.
In C546 the central pairing of an affiliated kernel is the difference of the two graph kernel pairings, by the polar isometry of the coordinate map.
At maximal specialization rank both complementary central cuts attain their generic ranks, so adjoining a Haar parameter preserves the pairing.
At a strict drop the two tensor factors pair at opposite powers, and the sum over the finite exceptional set contains the squared modulus of the specified nonzero coefficient.
I reuse R489 for the realization of this set and the successive scalar eliminations in C546.
These operations preserve the selected class and supply a central element of infinite order.

By [R488](Yin_R_A0488_v1.md#finding), removing each coordinate support of the integral kernel preserves the pairing as a sum of scalar pairings, so some scalar term is nonzero.
The integral kernel projection and the scalar supports use only relative inverses and ring operations over the rationals.
The two edge maps send \(b^m v^n\) to \(u_1^m v^n\) and \(u_2^m v^{n-m}\).
They are injective even when \(v\) has finite order, since \(u_i\) has infinite order.
Each vertex projection commutes with the edge algebra by centrality of \(u_i\) and \(v\), as required in C545 (5).
Restricting Fourier coefficients to the edge gives expectations \(f(w)\) and \(f(w\lambda)\).
For the complemented second projection the conditional meet has trace \((f(w)-f(w\lambda))_+\).
Equal integrals of the translates give (3), and their first coefficients differ by \((1-\lambda)c_1\).
The integral defines a continuous function of every \(\lambda\), including individual roots of unity, independently of the representative of \(f\).

On the compact complement of each prescribed outer arc the lower bound is strictly positive, and continuity at one then gives the inner arc.
With disjoint copies the \(j-1\) successive joins give \(\min(1,2^{j-1}H)\).
The meet of two copies has expectation \(\min(1,(2^jH-1)_+)\), also at both clipping thresholds.
Vanishing of the trace of the corresponding positive compressions of the complement and of the projection gives (5) by faithfulness.
All the operations are finite, and the spectral bounds need no membership in the rational regular closure.
The amalgams use finitely many finitely generated vertices.
Reduced alternating syllables give freeness over the edge, and every power of a cyclically reduced word of length at least two remains reduced.
Hence torsion-freeness is preserved whenever required.
Right coset decompositions preserve the actual subgroup projections, their order, spectral laws and relative inverses.

### The omitted kernel and the lower bound

The three upper triangular entries distinguish the normal forms \(y^n x^a z^b\).
Left multiplication by \(x\) increments \(a\) by one and \(b\) by \(n\), giving the multiplier \(\mathrm e(w+nt)\) in the stated Fourier coordinates.
The \(y\)-action shifts \(n\), so modulation by \((-1)^n\) centers the complementary Fourier arc of length \(\delta=1-2\alpha_y\).
For each fixed irrational \(t\), [R487](Yin_R_A0487_v1.md#finding) verifies C544 (6) on a conull set of \(w\) simultaneously at all integer translates along the selected subsequence.
Thus any nonzero sample can serve as center.
The entire interpolation has growth bounded by \(C\exp(\pi\delta|\Im v|)\), and the circular mean of the exponent at radius \(R\) is \(2\delta R\).
The normalized weighted count of prescribed integer zeros tends to \(1-2\beta_x>\delta\) along that subsequence, contradicting C544 (7) divided by \(2R\).
For a given vector one can first take almost every \(t\) by Fubini, then apply this argument for almost every \(w\) at that \(t\).
No common subsequence in \(t\) is needed.
This proves (6) in the subgroup, and \(YX\xi=0\) puts \(X\xi\) in precisely the forbidden intersection in the overgroup.
Thus \(\ker(YX)=\ker X\), without central commutation of either enlarged projection.

The rectangle has area \(a^2/(32N^2)\).
At fixed allowed \(t\) the translated intervals begin at \(jt\), are disjoint by \(t\ge a/(4N)\), and end below \(a/(8N)+(N-1)a/(2N)<a\).
Consequently \(E_Ny^{j-i}E_N=0\) for distinct indices, giving the matrix units and the asserted inner products of the columns.
Divisibility by \((s-1)^{N/2}\) leaves a quotient of degree less than \(N/2\), hence \(N/2\) independent directions.
Only terms of degree at least \(N/2\) in the expansion at one survive.
The sum of absolute coefficients of a unit vector is at most \(\sqrt N\), so the bound is \(\sqrt N\,2^{-2N}\le2^{-N}\), including \(N=2\).
The resulting projection lies under \(X\) and has trace \(a^2/(64N)\).

Summing the traces of \(A_v^*J_yA_v\) uses orthogonality before applying \(Y\) and gives an average squared norm at most \(4^{-N}\).
The portion of the compression above \(2^{-N}\) therefore costs at most \(2^{-N}\tau(P_N)\).
The remainder lies in \((\ker T)^\perp\), and projection to the singular interval \((0,2^{-N/2}]\) is injective there since each nonzero vector supported strictly above it violates the norm bound.
Polar decomposition gives (7), with the upper endpoint included, as in [R390](Yin_R_A0390_v1.md#injective-determinants).
The estimates hold for one \(T\) at every even \(N\), without adding subspaces for distinct \(N\).

I checked the [single graph comparison in R459](Yin_R_A0459_v1.md#finding).
Clearing denominators in the equations leaves the graph kernel unchanged before stacking the unscaled output selector.
The restricted comparison retains the full stacked kernel, so its subtraction gives the positive count at \(s/\sqrt{1+s^2}\le s\).
Zero padding preserves positive counts with the diagonal sum trace.
Taking \(N=2j\) gives \(c=a^2/256\), and each interval \([2^{-j},2^{1-j}]\) contributes at least \(c\log(2)/j\).
Nonnegative integration counts each singular value in \((0,1]\) with weight \(-\log s\).
Boundedness controls the positive logarithm.

For the injective test I checked [R403](Yin_R_A0403_v1.md#uniform-nullities) and the [supplement and free rows in R201 v2](Yin_R_A0201_v2.md#all-real-nullities).
With \(m\) inputs and actual nullity \(d\), use a supplement of nullity \(m-d\).
Diagonal entries suffice for integral \(d\), including either endpoint.
For nonintegral \(d\) the torsion-free matrix itself meets the failure hypothesis of C248 v2.
With torsion allowed the independent order-two projections give kernel probability \(\eta=2^{-b}\) and attainable interval \([4\eta,5\eta]\).
Taking \(q=(m-d)/(5\eta)\ge4\) gives \(q\le\lceil q\rceil\le5q/4\), so copies realize the required positive complement.
The \(m\) fresh rows remove exactly the initial nullity \(m\) and cost at most \(m\) dimensions on the enlarged space of trace \(m+b_B(v)\).
Thus the stack is injective and its Gram matrix has at least \(b_B(v)\) positive mass up to \(v^2\le v\) for every \(0<v\le1\).
The same supplement works for all thresholds.
Passing to the finitely generated support subgroup preserves the conclusion.

### Finite comparison

I checked the change from the model in [R623](Yin_R_A0623_v1.md#finding) to absolute exponents.
For each nonzero central exponent \(t\) the new index \(i\) is \(t\) times the old one with commutator exponent one.
The shift becomes \(i\mapsto i+t\), and the eigenvector for \(\omega^j\) has entries \(p_0^{-1/2}\omega^{-ij/t}\).
The block has trace \(1/p_0\) and size \(p_0\), giving weight \(p_0^{-2}\) per rank.
Consecutive rows of the required length exist by the strict arc inequality, even across residue zero.
After removing nonzero column factors the square restriction evaluates powers of degrees zero through one less than the column count at distinct nodes \(\omega^{i/t}\).
The polynomial root bound gives invertibility.
Thus \(X\xi\) has zero component on every such block for \(\xi\in\ker T\).
For the selected block projections \(P\le X\) this gives \(P\xi=PX\xi=0\), regardless of the component at \(t=0\).

In the stated range of \(t\), \(a p_0/(4t)\ge2\), so \(a p_0/(4t)\le N_t\le a p_0/(2t)\).
The \(t\) strings are disjoint by their residues modulo \(t\) and all columns lie below \(tN_t\le a p_0/2\).
Each row on one string gives the same polynomial estimate up to a unit phase and the factor \(p_0^{-1/2}\).
Summing over at most \(p_0\) rows and the orthonormal directions gives the asserted compression trace bound.
The spectral cut leaves at least \(tN_t/4\) dimensions.
At a common threshold the eligible subspaces add because \(J_y\) preserves the blocks and dominates \(Y\).
Integrating yields the weight \((\log 2)tN_t^2/(8p_0^2)\), at least \(a^2\log(2)/(128t)\).
All clipping choices are independent of \(p_0\), and the same rational operations give fixed graph equations and an integral word matrix of uniformly bounded norm.
Only the Heisenberg subgroup is required to be finite.

### Consequences and limits

For finite \(L(B)\) the integral over \([2^{-j},2^{-j/2}]\) tends to zero and dominates \(j\log(2)b_B(2^{-j})/2\).
Thus individual finiteness implies (8), while (2) contradicts even its liminf requirement.
Applying the contrapositive to \(h^{-a}\) for each nonzero \(a\) preserves infinite order and commutation.
On the entire torsion-free class this is assertion 2 of C545, so [R488](Yin_R_A0488_v1.md#finding) covers all five assertions, including arbitrary abelian subgroups.
For the final inference in C417, [R359](Yin_R_A0359_v1.md#rank-filtrations) and [R351](Yin_R_A0351_v1.md#nilpotence-index) apply C409 with the trivial quotient.
Constancy makes every central character see exactly \(\Lambda(G)\), giving index \(d(G)\) when finite and excluding any finite index when the group has no uniform grid.
This concerns scalar elements of the regular closure, counting zero with index one.

At finite denominator [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations) gives semisimplicity, the projection trace group and the rank gap \(1/d(G)\), hence rank closedness.
Central block idempotents equal their range projections and commute with the group.
Their square-summable coefficients vanish on infinite conjugacy classes, and (8) excludes every infinite-order coefficient.
By [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks) the torsion in the finite conjugacy subgroup is locally finite, and its finite subgroups have order dividing \(d(G)\) by the averaging projection.
It is therefore finite, so each block identity belongs to \(\mathbb CG\).
C412, condition 2 implying 1, now gives \(D_G=R_{\mathbb C}(G)\).
This uses [R393](Yin_R_A0393_v1.md#determinants-and-center) only after the Fourier support conclusion, without any determinant sign hypothesis.
In the torsion-free case only one block survives, and a block of size \(k\) has primitive trace \(1/k\) and generates the trace group \(k^{-1}\mathbb Z\), giving \(k=d(G)\).

The original review of C131 v1 was a self-review.
I checked its equivalence directly and compared the independent checks in R393 and R487.
Epicity gives the tensor equality on the regular closure and the dominion property for regular rings gives its converse.
Balancing telescopes along words and inverses.
Clearing both outer legs together with the same affiliated input, then negating the balancing tuple, gives the sign \(sP_e b-aP_e t\).
Conversely the Hilbert space tensor factors of finite-rank operators belong to the affiliated algebra, so balancing and cancellation by the outer units recover the equality.
Hence the existential test detects the regular closure on every finite marking, including unbounded inputs.
Under (8) failure of deletion therefore forces infinite denominator and unbounded scalar nilpotence indices there.
Independently of (8), failure of equality at finite denominator leaves a central block projection outside the division closure, hence a nonzero infinite-order coefficient by the same finite support argument.
In the torsion-free class, a witness to (1) at any denominator violates universal constancy by C545 and gives the hypothesis of [C541 as reviewed in R484](Yin_R_A0484_v1.md#finding).
The resulting obstruction to deletion and the integral determinant example can each require a change of group.

### Source verification

I found no missing substantive source input at this scope.
I checked the following primary passages for the indicated uses and accept the established inputs without a new full review of the external proofs.

* [Diekert and Weiß, arXiv v3, pp. 23–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), Proposition 3.7, Corollary 3.9, Example 3.11 and Remark 3.13(ii), give vertex injections and preservation of reduced edge paths.
* [Belinschi, Bercovici and Liu, arXiv v2, pp. 6–8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6), Theorems 3.2 and 3.5(vii), apply to the free complements at zero with normalized trace and invertible expected kernel, using the [recorded corrections](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint).
  In [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) adjoining the low spectral cut to both projections bounds the expected meet below by half the cutoff and costs a trace tending to zero on full support.
  Bimodularity then kills both shifts in the invertible case, as checked in R488.
* [Jaikin-Zapirain, journal pp. 477–480](../../literature/pdf/JZ19.pdf#page=14), Propositions 3.2, 3.4 and 4.2, and [Proposition 6.1, pp. 491–492](../../literature/pdf/JZ19.pdf#page=28), give the relative inverses, finite iteration and the two ring map assertions for C131.
  Positive definiteness gives proper matrix involutions, and finite expressions pass through the finitely generated subgroup inclusions.
* [Ershov and Jaikin-Zapirain, arXiv v2, §4.1, p. 15](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=15) give the finite diagonal and shift representation at a nontrivial root.
  The diagonal fixed index is zero modulo the prime.
  The direct Fourier computation here needs no irreducibility assertion for infinite-dimensional representations.
* [Deninger, arXiv v1, §1](../../literature/pdf/Den09.pdf#page=1) mentions Jensen's formula.
  [Lück, arXiv v2, (1.2), p. 3](../../literature/pdf/Luc22.pdf#page=3) explicitly gives the polynomial circle mean, yielding \(\log R\) for \(\log|R\mathrm e(t)-w|\) when \(|w|<R\).
  C544 derives the disk estimate by removing the zeros, applying the mean value property to the remaining harmonic logarithm and approaching exceptional radii from below.
* [Lück, book manuscript, printed pp. 73–74](../../literature/pdf/Luc02--book-manuscript.pdf#page=86), Definition 2.1 and Lemmas 2.2(2) and 2.3, identify the variational bound at nonnegative thresholds.
  [Lück, arXiv v2, pp. 22–23](../../literature/pdf/Luc22.pdf#page=22), Definitions 14.7, 14.11 and 14.14, give the diagonal sum and omitted-zero convention on this domain.
  Inversion of group coordinates carries left translation to right translation by the inverse and preserves the trace at the identity.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0694_v1.md#decision-initial) | Fixed input at the stated blob with all declared dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0694_v1.md#statement) | Both classes, the common matrix and rate at all dyadic thresholds, the injective test, (8) and the algebraic conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0694_v1.md#argument) | Whole proof, including the two nested arc bounds, the omitted kernel, the matrix units, the rate and both quantitative transfers. |
| [Finding](#finding) | [Finite comparison](../../claims/Yin_C_A0694_v1.md#finite-comparison-when-torsion-is-allowed) | Fixed expression, finite cyclic edges, all nonzero central characters, strings and integrated lower bound. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_A0694_v1.md#consequences-for-complete-deletion) | Universal vanishing, finite denominator in both classes, scalar nilpotence, deletion and the unconditional alternative. |
| [Finding](#finding) | [C546](../../claims/Yin_C_A0546_v1.md#statement) | Assertions 1 to 2 on both classes, with the complex rank closure input and integral output. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#statement) | Scalar reduction, conditional meet, translations, finite clipping and the five universal implications. |
| [Finding](#finding) | [C544](../../claims/Yin_C_A0544_v1.md#a-rotation-and-two-spectral-projections) | Weighted density on translates and the disk bound with strict arc inequality. |
| [Finding](#finding) | [C672](../../claims/Yin_C_A0672_v1.md#small-singular-values-at-many-frequencies) | Binomial truncation, blockwise comparison and integration. |
| [Finding](#finding) | [C672 finite model](../../claims/Yin_C_A0672_v1.md#the-kernel-of-the-product) | Diagonal and shift matrices, changes of basis and rank weights. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Variational inequality on the orthogonal complement of the kernel. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One graph, integral clearing and positive singular counts at all thresholds. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero) | Both exact supplements and the Gram estimate with the actual nullity. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#center-valued-comparison) | Last implication from constancy alone, including unbounded index. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Dimension group, trace gap and semisimplicity at finite denominator. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#a-test-on-matrices-over-the-original-group-ring) | Central block identities in the division closure imply equality. |
| [Finding](#finding) | [C412 torsion](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Local finiteness and the finite subgroup order bound. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Consequences after Fourier support is known, including the single block size. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | Existential test on each finite marking and arbitrary affiliated inputs. |
| [Finding](#finding) | [C541](../../claims/Yin_C_A0541_v1.md#statement) | A failure of universal constancy yields a finitely generated torsion-free obstruction. |
