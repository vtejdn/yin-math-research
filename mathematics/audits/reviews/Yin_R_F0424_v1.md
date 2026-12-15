---
author: Yin
---

# Independent review of sparse records and the extension of a common approximate kernel

## Finding

At 2026-12-15T17:26 UTC I reviewed the [two conclusions](../../claims/Yin_C_F0420_v1.md#statement) and full argument of Yin_C_F0420_v1 in the 2026-12-15T17:23 candidate for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my initial findings from the candidate, its mathematical inputs, the Task scope and applicable rules, without prior review conclusions, proposer discussion or defenses.
I then checked the earlier independent findings on the inputs at the scopes below.
The proof establishes (2)–(3) and the stated consequences of (4) at each fixed positive exponent.
In the skew case (5) is necessary and (6) applies to the full graph once (5) holds.
The result gives no converse and leaves the convergence questions of [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) open at this step.

### Spread and deletion

Dropping the unrestricted error moves each singular value by at most \(e^{-cn}\) and changes a transpose discrepancy by at most \(2e^{-cn}\).
Any fixed smaller positive exponent below both \(b,c\) absorbs these losses.
On the required events one can impose deterministic vanishing bounds on the missing fractions, \(h/n\) and the mean squared diagonal norm by slow selection.
Conditional on the sample, the expected squared frame mass erased by a uniform initial list of length \(l\) is \(2lh/n\), and the corresponding bound on a further list in \(I\) is \(2lh/|I|\).
Together with the union bound for the excluded sites this permits a slowly growing initial list and, after each fixed deletion, all but a vanishing fraction of the source lists.
The surviving frame Grams are bounded below by \(1-o(1)\).

For a unit input with residual at most \(e^{-2tn}\) off the sources, the upper equation bounds the additional component by \(e^{o(n)}(\|x\|+e^{-2tn})\).
Thus the ordinary projection has minimum singular value at least \(e^{-o(n)}\) on any such frame.
The same bound uses \(V\) on the adjoint side.
The channel change acts on the output by \(C^{-1}\) for the direct equation and on the input by \(C^*\) for the adjoint.
All extra outputs remain in the permitted tensor space after restriction and multiplication on the right by the inverse polar factor.
The resulting residual is at most \(e^{-tn}\), and returning through the dual frame maps costs \(e^{o(n)}\), absorbed by the detection exponent \(t/2\).
Discarding the bounded source list itself preserves a positive fraction, including the empty-list case.

Fix a prefix and a loss exponent \(v>0\).
At count at least \(k=2(q^2+2q+1)\), left detection gives linearly many eligible sites even after excluding record endpoints.
Division by the detected block norm gives (7).
On the right, zeroing the site and removing \(L\) and the frozen range costs at most \(q+q^2+q<k\) dimensions.
Restriction preserves the unit norm, and projection onto \(Q\) costs at most \(e^{-vn/2}\) while retaining both orthogonalities.
Compactness and irreducibility exclude common kernels on either side, also at \(q=1\) by the nonzero tuple assumption.
The bounded inverse of \(C\) preserves both margins.
Testing the surviving vector against the normalized direction \(B_j^* C^*a\) of uniformly positive norm gives (8) after absorbing the projection error.
The relative radius in the exterior estimate is \(O(\exp(-[v/2-(q+1)t]n))\).
It tends to zero with the stated choice of \(t\).
Projection into the enlarged space is contractive, so the expected squared Hilbert–Schmidt norm of the random sum remains bounded by \(\sum_j\|CB_j\|_{\rm HS}^2\).
The mixed exterior contractions still use at most \(q(q-1)\) previous dimensions and only eligible ordinary sites.
This also handles \(q=1\) after removing the frozen range.

### Conditioning and repeated restorations

The choice of \(T\) is fixed before revealing edges disjoint from \(A\).
Once the edges touching \(T\) are also revealed, the remaining unordered edges keep their independent laws.
For a prescribed restoration, freeze all but the specified cross edges and fill their records with defaults.
This determines the trial old matrix, its projections, the offsets and all coefficients, even when these objects could have changed with a single actual record.
The unfrozen variables enter only through the two orientations in the pencil.
On the event that restored sites miss nonzero record endpoints the entire trial matrix agrees with the actual one.
Hence a true passing site on that event passes the trial tests, whose probability is bounded using the full independent law.
For (8) the quantified projection test is Borel at fixed size.
Summing the uniform \(o(1)\) bound over prescribed good sites gives \(o(n)\) expected passes, excluding a positive fraction by Markov.

For the one-site and paired experiments, intersect a putative failure of positive mass with matching, norm bounds and a slowly increasing finite collection of the old spread tests.
Equality transfers those tests to the frozen trial old matrix.
Integrating the conditional probability of this intersection gives frozen choices with positive conditional mass and all required old tests eventually.
Thus even a highly selective matching event needs no lower bound on its conditional probability outside those choices.
For the symmetric test the trial cross discrepancies at distinct old sites are independent before imposing symmetry.
A conditional success probability \(p>0\) gives \(\sum_i p_i\le-\log p\) for the individual discrepancy failures.
Subtracting a copy of one color cancels the offsets and gives weighted probe failure \(O(\eta_n^2\sum_i p_i)=o(1)\).

For \(m>k/q+2\) single restorations the count bound at \(b/4\) costs vanishing probability at all \(m+1\) actual prefixes.
On these counts the probability that any normalized loss lies within \(\delta<b/8\) of the independent cut is at most \(8\delta(m+1)k/b\).
Infinite losses count but exclude no finite cut.
The two observation ranks impose a dimension cost \((q-k')^++(k'-q)^+\) at old count \(k'\), yielding a final count at most \(q\).
The trial estimates transfer to these actual nested restrictions on matching, with no need to couple different trial completions.
The gap subsequence then leaves at most \(q\) old exceptional directions for \(2q\) restored sites and at most one for the subsequent symmetric test with two sites.
The common \(n-o(n)\) good positions retain the variance and cutoff normalization in both tests.
In even dimension the skew part has paired singular values, so a violation at the first index would also violate the second-index estimate at a smaller exponent.

### Extension and lift

In real coordinates on \(\mathcal D\), orthogonality of \((u,v)\) to \(J_\tau(x,Hx)\) for all \(x\) gives \(v=\tau H^{\mathsf T}u\).
Antiunitarity therefore gives the asserted distance on the graph.
For the low space \(W\) the off-diagonal Gram blocks have norm at most \(\xi\).
The inverse square root differs from the identity by \(O(\xi)\) in operator norm and commutes with the indicated source antiunitary.
This gives an isotropic first half of the polar frame with a dimension-independent error.
Changing the original frame by a unitary \(D\) multiplies the pair on the right by \(\operatorname{diag}(D,\bar D)\), preserving the chosen space.

The unused complement remains invariant under \(J_\tau\).
For the skew sign its last two dimensions admit two distinct isotropic lines from a real orthonormal pair.
At dimension \(s-1\) the first projection has rank \(s-1-d_0\), so the vertical directions orthogonal to \(J_\tau W''\) have dimension \(d_0+1\).
Modulo the existing vertical intersection there is exactly one additional line.
Only one extension can contain it, which proves the parity choice whenever \(W\) is proper.
The full-space construction also covers \(s=0\).

Isotropy forces the input space to equal \(\mathcal D\ominus\bar D_0\) by dimension.
Taking outputs perpendicular to \(D_0\) and extending by zero gives the transpose identity on all pairs, since pairings across the removed input space vanish.
The left singular directions above one lie in that output space, and the right ones are their conjugates.
Thus the two border frames are isometries in \(\mathcal D\), the inverse block has norm at most one and the skew split adds an even number of directions.
The bottom equations in (9) vanish for the stated lift because \(U_0^{\mathsf T}x=0\) and the last input is \(\Theta U_1^{\mathsf T}x\).
The lift may increase the input norm arbitrarily without increasing the output norm.

Using \(z\) in the second graph costs \((1+\|P_0\|)e^{-an}\) up to a fixed factor, with no factor involving \(\|H\|\).
After projection to the first graph, the component outside \(W\) in the restricted graph costs at most \(e^{-an+o(n)}/\xi\).
The polar adjustment costs \(O(\xi)e^{o(n)}\).
Multiplication by \(P_0\) preserves the resulting exponential rate up to \(o(n)\) in the exponent.
Since \(\|x\|\ge1/2\), the lifted vector forces \(s_1\le e^{-bn}\) for any fixed \(0<b<a/4\) eventually.
The border choices use only the allowed graph data and fixed thresholds, independently of the witnesses.
The first conclusion excludes the symmetric case and every even skew choice, forcing the full low space and the odd parity in (6).

### Source scope

I found no unresolved source issue in the new argument.
I used the unchanged independent checks of [spread](Yin_R_F0423_v1.md#finding), [row selection](Yin_R_F0410_v1.md#finding), [restoration](Yin_R_F0414_v1.md#finding), [deletion](Yin_R_F0420_v1.md#finding), [exterior powers](Yin_R_F0403_v1.md#finding) and [enlargement](Yin_R_F0421_v1.md#finding) at the interfaces above.
The source inspections below cover the indicated applications.
I did not repeat the original publication proofs or the full proofs of all antecedent Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0420_v1.md#statement) | Both conclusions, positive fixed exponents, event intersections, signs and parity. |
| [Finding](#finding) | [Data](../../claims/Yin_C_F0420_v1.md#data) | Edge records, allowed functions, dimensions, normalization and probability rates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0420_v1.md#spread) | Whole proof starting with perturbation, random prefixes, source lists and both polar frames. |
| [Finding](#finding) | [Trials](../../claims/Yin_C_F0420_v1.md#restore) | Projection, measurable tests, conditional law, count, uniform cut, pairs and signs. |
| [Finding](#finding) | [Extension](../../claims/Yin_C_F0420_v1.md#extension) | Graph distance, polar adjustment, measurable completion and parity. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0420_v1.md#relation) | Domains, transpose split, border, lift and exponential residuals. |
| [Finding](#finding) | [Additional outputs](../../claims/Yin_C_F0419_v1.md#statement) | Input laws, revelation, simultaneous spread on both sides with unrestricted translations. |
| [Finding](#finding) | [Good sites](../../claims/Yin_C_F0406_v1.md#selection) | Common cutoff and independent fresh positions. |
| [Finding](#finding) | [Restoration tests](../../claims/Yin_C_F0410_v1.md#statement) | Event convention, permitted offsets, spread, dimensions and replacement of the count hypothesis. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_F0410_v1.md#linear) | Frozen selection and ranks for bounded counts. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_F0410_v1.md#threshold) | Common gap and dimension loss at every count. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_F0410_v1.md#pair) | Old gap, ordinary forcing lists and both orientations with offsets. |
| [Finding](#finding) | [Symmetry](../../claims/Yin_C_F0410_v1.md#symmetry) | Conditional weighted probe argument and even skew test. |
| [Finding](#finding) | [Frozen terms](../../claims/Yin_C_F0416_v1.md#deletion) | Orthogonality cost and projection of the fixed range. |
| [Finding](#finding) | [Exterior power](../../claims/Yin_C_F0399_v1.md#exterior) | Relative threshold, contractions and random sum on eligible sites. |
| [Finding](#finding) | [Principal deletion](../../claims/Yin_C_F0399_v1.md#deletion) | Residual transfer and projection measurability. |
| [Finding](#finding) | [Signed split](../../claims/Yin_C_F0417_v1.md#border) | Conjugate spectral spaces and inverse bound. |
| [Finding](#finding) | [Modified restoration](../../claims/Yin_C_F0417_v1.md#restore) | Variable ordinary size and finite counts in place of total logarithmic loss. |
| [Finding](#finding) | [Perturbation](../literature/Mec19/readme.md) | Meckes, 2019, Corollary 4.39, p. 47, with the maximum gauge and operator norm. |
| [Finding](#finding) | [Quantifiers](../literature/Cos00/readme.md#ordered-real-field) | Coste, October 2002, Theorem 2.6, p. 28, for real formulas with fixed parameters. |
| [Finding](#finding) | [Concentration](../literature/BCH24/Yin_U001.md#bch24-u001) | Bai, Cui and Hu, arXiv v2, (4.8), p. 9, independent complex summands of a good row. |
| [Finding](#finding) | [Matching](../literature/MNV16/Yin_U001.md#matching-rank) | Theorem 1.6, journal PDF p. 3, fixed-degree real projections of polynomials in independent signs. |
| [Finding](#finding) | [Skew pairing](../literature/You61/Yin_U001.md#skew-congruence) | Youla, (2)–(3), p. 694, even multiplicities including nullity in even dimension. |
