---
author: Yin
---

# Independent review of polynomial determinant loss for invertible integral scalars

I reviewed both arguments for Yin at 2026-12-13T18:13 UTC in a separate agent context, with no role in either development.
I received the review instructions and the two initial candidates identified below, without development dialogue, defenses or prior project review conclusions.
I formed my findings from the candidates, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), their mathematical inputs and the original sources.
Only afterwards did I consult R405 as a format example and check the additional comparisons with HS07 and Luc22.
Neither finding relies on an earlier project proof verdict.
The hashes below identify the unfiltered working files.

## Prime field compression

I find the entire [C477 candidate](../../claims/Yin_C_A0477_v1.md#decision-initial), blob `d3f1304a050438ceec304de1777b3f41735351e6`, valid, including the support estimate and termination for all sufficiently large primes.
I checked the construction against [Ope26a, 23 September 2026, pp. 4–23](../../literature/pdf/Ope26a.pdf#page=4).
Its Theorem 5.1 has different field and density assumptions, so the changed estimates and the packing require their own checks.

### Geometry and probability

I accept [Xylouris, Theorem 1.1, pp. 65–66](../../literature/pdf/Xyl11.pdf#page=1) at the statement level, without a new proof audit.
The positive coprime pair is \(p^{100}-1,p^{100}\), giving \(p^{100}-1\le\ell\le Cp^{518}\).
Thus \(s,n\) are uniformly bounded, \(p\mid D\) and \(p\nmid\ell\).
There are enough distinct extension-field lines for the two-dimensional \(W_r\) and the \((b-1)\)-dimensional \(E_j\).
Taking the first \(h\) coordinates for any \(h\le10\) gives a nonsingular Vandermonde matrix.
For two labels in one bundle, the distinct lines in its common plane still intersect trivially.

The simplex proportion is at least \(1/(3^nn!)\) for large \(q=p\).
I get \(M>q^{8s+203}\), so the probability of deviating from \(5M\) by more than \(M\) is at most \(5/M\).
The occupancy exponent is \(2s+2+10b+100(b+7-2s)=2902-88s\).
The two deletion bounds follow by counting at most \(NDq\) pairs and \(ND^2q^8\) witness tuples, multiplying by \(2\theta^2\) and \(4\theta^4\), respectively.
Relative to \(M\) the resulting orders are \(q^6/D\) and \(q^{23}/D^4\), both vanishing.
Opposite witness planes are disjoint and adjacent ones share only the corner, excluded for either witness.
Consequently deleting the distinct witness tuples suffices.

A hole pair in one coset has nonzero \(E_j\)-difference by plane occupancy.
In a candidate closed sequence of three to five steps the \(E_j\)-components sum separately to zero and cyclic nonadjacency limits each generic label to two occurrences.
With one such label the replacement directions and \(d_j\) are independent, forcing a mixed rectangle.
With two, the only alternatives are a generic rectangle and a pentagon whose single replacement direction needs both generic directions in its bundle.
The direct sum of the two generic spaces determines the last two generic vectors.
For each repeated generic label a single intervening step in one cyclic direction changes its coset, so even repeated vertices cause no identification of the required random variables.

At a fixed variable I obtain at most \(100^2\) pairs and, up to bounded ordering factors, \(Dq^{3b}\) generic rectangles, \(q^3+D\) mixed rectangles and \(q^{3b+2}\) pentagons.
For the mixed count both endpoints lie in the same \(C\cap T_r\), of size at most \(100q\) in the matching bundle and \(100\) in each of the others.
The pentagon allows at most \(q\) choices of the other label.
With \(p_*\le2q^{3-b}\), the respective probability sums have exponents at most \(-s-17,-7,\max(-2s-31,-s-33),-s-6\).
I checked the conditional induction in Ope26a, Lemma 5.7.
Twice the event probabilities give total neighboring weight at most \(1/2\), and conditioning on avoidance of nonneighbors preserves the event probability.
The product of the remaining conditional avoidance bounds is at least \(1/2\), inductively giving the claimed bounds and positive simultaneous avoidance.

For \(x\ne0\), the basis \(x,Jx\) gives one functional for each prescribed height, so the lifted lines partition the complement of the axis.
Their directions have nonzero plane projection.
The trades remove all axes once, preserve the degree of each retained point separately and cannot duplicate lines across labels.
Two distinct affine lines meet in at most one point.
An incidence cycle of length less than twelve would therefore yield one of the tested three- to five-step sequences or an alternating replacement rectangle, since independent replacement directions must each recur.
This proves the required girth.

### Groups and matrices

I checked the proof of Ope26a, Lemma 3.2, including the planar reduction on pp. 7–9.
The local multiplication tables generate all local zero-sum relators, including inverse pairs.
Contiguous insertions and deletions give planar token paths with opposite weights at creation and deletion, leaving only the initial token with an exceptional nonzero balance.
In a minimal connected comparison graph summing parallel weights preserves the balances, retaining the exceptional component if deletion disconnects it.
Contracting an arc in an empty sector merges consecutive equal-labelled neighbors without altering incidence maps or the exceptional sum.
Thus black degrees are at least three by distinctness of the assigned one-dimensional spaces.
White degrees are at least two apart from the one possible leaf.
Counting bridge sides separately, every face except possibly the leaf face projects to a nonbacktracking walk of length at least twelve.
For \(a\) edges the bounds \(a/3,(a+1)/2,a/6+1\) on the two vertex counts and face count contradict Euler's formula.
This embedding uses only the incidence assumptions and the additive groups over \(\mathbb F_\ell\).

The Newton evaluation matrix is triangular with nonzero diagonal, and \(2d_0\le q-2\) ensures the line sums vanish including the constant term.
Removing the coordinate vectors gives \(-I_m\), so the minus sign in \(X\) is needed.
In \(XY\) each common line average has coefficient proportional to its zero line sum and the remaining term is \(I_m\).
The [C464 trace calculation](../../claims/Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction) supplies motivation only.

Here \(0<m<t\) follows from \(3M\le m\le6M\) and \(6q^5/D^2=o(1)\).
Rounding adds at most \(1/m\) to \(r/m\), leaving \(r/m\le q^{-4}\).
Each graph twist is invertible by subtracting the functional after identifying the coordinates.
The two associated subgroups have order \(\ell^3\), so their free actions on the base admit an equivariant orbit pairing for each independent stable letter.
This embeds the base and fixes \(z\) under every letter.
For distinct forms in a common row, the difference surjects onto \(\mathbb F_\ell\).
The product of graph averages is then the full average, killed by \(e\).
Conjugating back gives zero off the diagonal in \(F^*F\), with diagonal \(eP_{K_v}\).
Centrality now gives \(XF^*FY=eI_m\) and both corner relations over the prime field.
The uncollected count \(2mt(\ell+1)\ell^4\) allows one uniform \(B\) for all bounds.
Zero padding to the stated half size is possible and preserves the product.
The finite incidence tests, presentations and word expressions require no decision of word inequalities.
I checked termination mathematically and did not execute the search.
I found no missing substantive source input.

## Scalar determinant loss

I find the entire [C478 candidate](../../claims/Yin_C_A0478_v1.md#decision-initial), blob `948454b46f35c7e2739f6e24124badd6b2b839f5`, valid with the [independently checked input above](#prime-field-compression).
The same absolute exponent \(B\) works throughout.
The following checks concern every sufficiently large even \(N\) on a single group.

### Simultaneous congruences

The factorial valuation difference at each power is zero or one, so each prime up to \(\sqrt N\) costs at most \(\log N\) and each larger prime occurs at most once.
The middle coefficient bound thus gives \(\log q\ge N/2\).
In particular the prime set is nonempty and eventually every member is odd and above the C477 threshold.
For each cyclic amalgam the two generators have the same exact order, giving injective edge maps in [Diekert and Weiß, v3, Corollary 3.9 and Example 3.11](../../literature/pdf/DW13--arxiv-v3.pdf#page=23).
The permutation \(c_p^{-1}a\) has cycle \((1,2,3,\ell_p,\ell_p-1,\ldots,4)\), including the case \(\ell_p=5\).
Hence \(a=c_ps_pc_ps_p^{-1}\).
In the second block product \(z_ps_p(1-z_p)e_ps_p^{-1}\), the identity \((1-z_p)e_p=1-z_p\) applies before the final right multiplication.
Together with \(1-z_p\) this gives \(1-a\) even if \(z_p\) has lost centrality.

Each \(m_p\ge p^4>N^2\).
Taking matching rows and columns of the repeated product retains the entire \(t\)-dimensional diagonal.
The ceiling costs a factor at most \(2t/m_p\), giving \(d_p\le4t/p^4\) and \(\sum d_p\le4t/N\).
Both \(2\) and \(q/p\) are units modulo \(p\).
Thus the scaled product cancels \(qF=q+(1-q)e\) modulo \(p\), while all other products in \(qW\) vanish there.
Oddness makes \(qF\) integral and squarefreeness gives divisibility coefficient by coefficient.
Neither argument requires commuting \(e\) through the factors.

Each copy expands support by at most four, so either lifted factor has norm at most \(8N^{2B+1}\) with the chosen representatives.
The sums of the norms for the off-diagonal blocks and for the weighted products are at most \(16N^{2B+2}\) and \(64N^{4B+3}\), respectively.
The pivot has norm at most \(4t\) and \(FI_t\) has norm exactly \(t\).
The two coefficients of \(F\) are \((1\pm q^{-1})/2\).
This verifies (3).

### Determinant and spectral subspace

Left elimination by the lower shear with entry \(-LJ^{-1}\) and right elimination by the upper shear with entry \(-J^{-1}R\) give \(\operatorname{diag}(J,-FI_t)\).
Both pivots have rational group-ring inverses, so the shears, the diagonal matrix and \(A\) are bounded invertibles.
I checked [Fuglede and Kadison, pp. 521–524](../../literature/pdf/FK52.pdf#page=2), including Lemmas 2–3 and Theorem 1(1).
Cyclicity inside the differentiated resolvent integral gives \((\sigma(\log X))'=\sigma(X^{-1}X')\) on the positive invertible path \(X=e^{uA^*}e^He^{uA}\) with \(H=H^*\).
The spectrum stays in a compact subinterval of the positive axis.
Integration gives the increment \(2\operatorname{Re}\sigma(A)\), and applying this to the two positive polar factors proves the product rule for any finite tracial state.
Rescaling gives the summed trace.
Conjugacy of each shear to its inverse makes its logarithmic determinant zero, also the calculation in [HS07, Proposition 2.24, (2.61)–(2.62)](../../literature/pdf/HS07--author.pdf#page=22).
No singular determinant rule is needed.

Since \(a\) remains a nonidentity involution, \(\tau(e)=1/2\).
Thus the logarithm is \(\sum d_p\log p-(t/2)\log q\), with the sum at most \(4t\log q/N^2\), giving (4).
For \(d'=\sum d_p\), the polar partial isometry of the stacked restriction identifies the complement of its kernel inside \(eI_t\) with the closure of its image in \(2d'\) coordinates.
Hence \(\dim E\ge t/2-2d'\ge t/3\).
On \(E\), \(R\) kills the correction in \(W\) and \(L^*\) kills the adjoint correction in \(W^*\).
These are also the respective upper blocks on \(0\oplus E\), so both \(A\) and \(A^*\) act there by \(-1/q\).

### Scalar and fixed group

I checked the precedent in Ope26a, §4.5, pp. 13–14.
Here \(D>k\) supplies \(k\) nontrivial binary characters in one orbit.
Their orthogonal projections have trace \(1/D\), and the translates have norm one in the coefficient norm and are integral after scaling by \(D\).
Orthogonality annihilates products with mismatched middle indices, while matching indices cancel the two middle permutations.
The complement therefore supplies the identity outside the matrix corner and the asserted inverse works on both sides.
Every translated projection has augmentation zero, yielding the lower norm bound.
The upper bound follows from \(D\le6t\) and \(6N^B(1+2N^B+100N^{4B+3})\le N^{5B+4}\) eventually.

The finite matrix-unit sum is normal entrywise and preserves adjoints.
Off-diagonal traces vanish by cyclicity, so the summed trace scales by \(1/D\).
The complementary corner contributes zero before scaling, and multiplying the whole scalar by \(D\) adds exactly \(\log D\).
Thus the logarithm is at most \(\log(6N^B)-N/36\le-N/50\) eventually.
The common projection has trace at least \(t/(3D)\ge1/18\), and both \(b_N\) and \(b_N^*\) act on its range by \(-D/q\).
Thus \(b_N^*b_N\) has eigenvalue \(D^2/q^2\) with reduced denominator \(q^2\) since \(D\) is a power of two and \(q\) is odd.

All the individual direct products are finitely presented.
Enumerating finite presentations with separate generator labels recursively enumerates the generators and relators of their free product, and factor retractions ensure injectivity.
This meets [Chiodo, v4, §2.1 and Theorem 2.2](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) without deciding which factors realize the examples.
I accept this embedding and the cyclic amalgam embeddings at their cited statements, without auditing their underlying embedding proofs.
Right cosets replicate the left convolution representation and the identity coset preserves the trace, also on the common projection.
The coefficient norm, rational inverse and involution survive inclusion.
For comparison, inversion of the group basis transports left translation by \(g\) to right translation by \(g^{-1}\) as in [Luc22 v2, §§14.1–14.4](../../literature/pdf/Luc22.pdf#page=21).
Only the positive half-line in Definitions 14.11 and 14.14 is needed.
The coset calculation agrees with Theorem 14.18(5) and proves the needed specialization directly.
I found no unresolved source use.

The largest even integer below or equal to \(s^{1/(5B+4)}\) is eventually at least half that power, giving the factor \(1/100\).
Linear loss in \(N\) dominates the logarithm of the polynomial norm bound already at size one.
The coefficient norms diverge and each inverse is bounded.
This leaves the bounded-norm and fixed-template questions, individual determinant class in general and the torsion-free case unresolved by these examples.
Neither finding is a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Compression](#prime-field-compression) | independently reviewed |
| [Scalar](#scalar-determinant-loss) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Compression](#prime-field-compression) | [C477 initial](../../claims/Yin_C_A0477_v1.md#decision-initial) | Fixed open candidate and its declared inputs. |
| [Compression](#prime-field-compression) | [C477 statement](../../claims/Yin_C_A0477_v1.md#statement) | All primes above a common threshold, all bounds, both corner relations, padding and termination. |
| [Compression](#prime-field-compression) | [C477 argument](../../claims/Yin_C_A0477_v1.md#argument) | Whole argument from the least prime through graph averages and finite search. |
| [Compression](#prime-field-compression) | [Xyl11](../../literature/pdf/Xyl11.pdf#page=1) | Theorem 1.1 at the positive coprime residue and modulus, pp. 65–66. |
| [Compression](#prime-field-compression) | [Ope26a local groups](../../literature/pdf/Ope26a.pdf#page=7) | Finite presentation and proof of Lemma 3.2 at girth twelve, pp. 7–9. |
| [Compression](#prime-field-compression) | [Ope26a avoidance](../../literature/pdf/Ope26a.pdf#page=20) | Proof of Lemma 5.7 and the new event weights, pp. 20–21. |
| [Compression](#prime-field-compression) | [Ope26a construction](../literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) | Lemmas 2.1–2.2, local groups, averages, HNN embedding and the proof of Theorem 5.1 compared with the new parameters. |
| [Compression](#prime-field-compression) | [C464 antecedent](../../claims/Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction) | Trace comparison and local average formulas as provenance. |
| [Scalar](#scalar-determinant-loss) | [C478 initial](../../claims/Yin_C_A0478_v1.md#decision-initial) | Fixed open candidate and all declared inputs. |
| [Scalar](#scalar-determinant-loss) | [C478 statement](../../claims/Yin_C_A0478_v1.md#statement) | Whole scalar, spectral, denominator, norm, determinant and supremum conclusions on one group. |
| [Scalar](#scalar-determinant-loss) | [C478 argument](../../claims/Yin_C_A0478_v1.md#argument) | Whole proof including the common involution, simultaneous congruences, estimates, trace, projection, scalar and embedding. |
| [Scalar](#scalar-determinant-loss) | [C477 statement](../../claims/Yin_C_A0477_v1.md#statement) | Uniform support, size, ratio, group, prime order and modular product for every prime used. |
| [Scalar](#scalar-determinant-loss) | [C477 argument](../../claims/Yin_C_A0477_v1.md#argument) | Full input chain checked in the compression finding above. |
| [Scalar](#scalar-determinant-loss) | [Diekert and Weiß](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Corollary 3.9 and Example 3.11 for each single-edge cyclic amalgam. |
| [Scalar](#scalar-determinant-loss) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Invertible product proof in a finite tracial algebra and change to the summed trace. |
| [Scalar](#scalar-determinant-loss) | [Chiodo](../../literature/pdf/Chi14--arxiv-v4.pdf#page=3) | Countably generated recursive presentation in §2.1 and embedding in Theorem 2.2. |
| [Scalar](#scalar-determinant-loss) | [Ope26a matrix units](../literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) | Section 4.5 as precedent for the new binary character construction. |
| [Scalar](#scalar-determinant-loss) | [C464 lifting](../../claims/Yin_C_A0464_v1.md#keeping-both-corners-in-the-lifting) | Single-modulus provenance only. |
| [Scalar](#scalar-determinant-loss) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Conventions and logarithmic scale in question (2) only. |
