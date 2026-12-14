---
author: Yin
---

# Independent review of odd roots, bounded torsion-free index and the two-generator determinant example

## Finding

Reviewed at 2026-12-14T03:40 UTC for Yin.
I worked in a separate agent context and took no part in developing any of the three proofs.
I received the candidate locators, the hash of C555 and the requested checks without proposer dialogue or prior verdicts.
I formed my findings from the arguments, the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical and source inputs before consulting a sample review for format.
I relied on no earlier project proof verdict.
The following are the unfiltered Git blob hashes of the open inputs.
The older fixed project inputs below are from revision `b2fd824e623c5f49d0be34f693ba4530229cc136`.

| Candidate | Unfiltered Git blob |
| --- | --- |
| [C553 v1](../../claims/Yin_C_A0553_v1.md#decision-initial) | `c474c6aacb1eb98d9a787f9c0b7b2fc6e52f28cd` |
| [C554 v1](../../claims/Yin_C_A0554_v1.md#decision-initial) | `4e9adbae456f16a5473e48f73f1c59939012e224` |
| [C555 v1](../../claims/Yin_C_A0555_v1.md#decision-initial) | `5ca94eafc896329a8d2e9da652f57852a9b9f6ce` |

**Mathematical finding.**
The full arguments establish C553, both assertions of C554 and all conclusions of C555 at the external-input scope below.
In particular the same two-generator torsion-free nonsofic example satisfies the zero lower bound simultaneously for every positive finite power and every square integral matrix, including singular matrices.
The word problem can be low, or in a separate example it can have any prescribed Turing degree at least \(0'\).
The proof gives existence without a finite presentation of the example.
The universal and complexity-controlled lower bounds of A0006 v2 remain outside this finding.

### C553 and the two component decompositions

Restricting to the finitely generated subgroup of the data preserves asymptotic separation of unequal fixed words, in particular \(xj\) and \(jx\).
If no pattern is allowed the shear kills \(j\).
If \(\Delta\) is finite the doubling conjugacies force all pattern orders to be odd, so \(a,a+j,j\) have odd order by commutativity.
Either possibility contradicts detection since \(x\) centralizes \(j^2\).
The restricted approximation of the infinite \(\Delta\) thus satisfies AT26, Theorem 2.5.
Word evaluations still have the required agreement and separation after the edits by the fixed path length bound.

For each normalizer, expansion applied to the nonlargest target classes bounds the total mismatch by the crossing count divided by the common expansion constant.
Using the inverse permutation as well gives mutual choices and bounds both sides of the overlap.
The exceptional sets have small **vertex weight**.
On the retained pairs the ratio of sizes tends to one uniformly.
The defect of a pulled back allowed map is at most
\[
 O(\delta_n)+\frac{|C'|}{|C|}\varepsilon_n\sum_t |w_t|.
\]
Indeed each failed letter test pulls back through injections, and restricting to the overlap costs only the omitted vertices at each occurrence.
A single fixed factor above all the length sums and two suffices since \(\delta_n=o(\varepsilon_n)\).
BJ26, Lemma 2.1 applies to the restricted approximation independently of the order of \(j\).
The proof of Lemma 2.2 uses only this bound, overlap and the individual conjugation tests.
Repair changes agreement fractions by \(o(1)\), so the agreement dichotomy gives injectivity and compatibility with products.
This justifies (11) for the full finite list, including inverse dilations and all required subset sums.
The argument uses no involution premise from the application in BJ26.

For finite \(\Theta\) the order \(u\) of \(j\) is finite and even.
The fixed tests through power \(u\) force that exact order on the retained components, using the identity test and separation of every lower positive power.
For infinite \(\Theta\) the second restriction again gives an actual sofic approximation.
The two edits may produce partitions that are not nested.
Every edited generator of \(\Theta\) is close globally to its fixed \(\Delta\)-word, and the edited \(\Theta\)-word \(B\) for \(j^2\) preserves the smaller action's components and almost commutes with \(X\).

The delicate point in (4)–(10) is uniformity when the odd modulus grows.
For each fixed vertex and shift, the disagreement indicator for the component row at \(i,i+s\) changes under simultaneous translation by \(h\) only if one of two instances of (6) fails, by injectivity of the partial matching.
The two starting positions \(i,i+h\) are independent, so its variance is at most \(e_v\) for **every** shift.
The matching at \(v,P_2v\) and the product estimate give vanishing mean for \(r_v(2)\).
On the good vertices the small shifts then form a subgroup by subadditivity and the uniform gap around \(1/2\).
They include the generator \(2\).
Comparison with the row based at \(D(v)\) costs \(e_v+f_v+\mathbb E_i r_v(i)\), giving average component preservation.

Completing inside each \(D\) costs only this average, which suffices because the two indices in every increment are uniform.
In (10), the common right factor \(F_h\) cancels, leaving mean cost \(2b_D(F)\) independently of the shift.
For the two families the mean absolute deviation of \(z_i\) from \(q_D(s)\) is at most \(2b_D(F)+2b_D(G)\).
Expansion of the agreement set bounds the mean of \(\min(z_i,1-z_i)\) by \(2(c_D(F)+c_D(G))/\kappa\).
Since the minimum function is 1-Lipschitz, their sum gives the required uniform gap for \(q_D(s)\).
Only the fixed shifts \(1,2\) require (8) on the good components.
Thus either the squares disagree almost everywhere there or the roots agree almost everywhere there.
Neither argument takes a union bound over the cyclic group.

The allowed representatives of all powers on odd components give a product error at most \(2\eta_n\) for each pair, since composition and the chosen output each agree with the repair except on a fraction at most \(\eta_n\).
Arbitrary extensions preserve every tested agreement.
Commutation passes to the edited smaller generators uniformly by their fixed words, and conjugation by \(X\) adds at most twice its commutation error per generator.
The squares equal \(B\) up to vanishing global error on \(O\) and \(X^{-1}O\), respectively, and are identity on the respective complements.
Thus (5) applies and detection forces \(O\cap X^{-1}O\) to have vanishing weight.
The even part has weight at least \(1/2-o(1)\).

Inverse dilation transports \(2a_\alpha\) to \(a_\alpha\), giving the stated decrement of \(p_\alpha\) and preserving the comparison thresholds involving \(q\) and the other exponents.
Stationarity therefore excludes positive ties up to vanishing weight.
A unique positive maximum \(p\) survives addition, as multiplication by the odd parts followed by \(2^{p-1}\) shows.
Transport of \(a\) to \(a+j\) while fixing \(j\) excludes a maximum below positive \(q\).
This gives (13), and transport of the two subset sums in (2) gives exactly the rightmost-letter convention in (14).
The same transport of \(j\) preserves the even part up to vanishing relative loss.
Completing restricted permutations there and using their inverses costs \(o(1)\) along each fixed relator and each prefix in the ball.
The resulting simultaneous pattern and relator errors tend to zero.

### C554 and the exact model

The triangular product is associative by the block realization retaining the independent middle coordinate.
The displayed generators recover both diagonal coordinates independently by subtracting the middle block from a scalar and recover the other entries by multiplication.
Both rings for EJZ10, Theorem 6.9 are finitely generated unital associative integer algebras.
With size seven and integer basis \(1\), the listed relations (E1)–(E6) give effective covers.
The second cover maps onto its image in the presentation because its relators are imposed on the specified words.
The identity \(VU=0\) leaves only \(UV E_{ii}\) beyond the identity in the opposite-root commutator.
This verifies all central lifts, including the smaller lift of \(j_0\).
Explicit centrality, the square relation and conjugation in both directions force precisely the necessary subgroup properties in every quotient.
Property (T) passes to both images by pullback.
A presentation of the trivial group works for an empty pattern list.

For a nonempty exact model the cycle and coordinate projection give all matrix units, including at size one.
Only the off-diagonal entries are specialized.
Left multiplication on the two columns respects the right module actions and \(uv'\), and direct block multiplication gives (6) in its indicated order.
The action preserves the kernel of evaluation at two in both directions.
The common row of \(W_0\) ensures that \(j\) is fixed, and selecting rows before permutation gives the color at \(ws\) before the step and at \(w\) afterwards.
The disjoint projections and the shear give the other relations, with second central values \(W_0/2,W_0\) for \(j,j_0\).

For (7), the linear term in \((I+3^lD)^p-I\) has exact valuation \(l\) for primes \(p\ne3\) and \(l+1\) for \(p=3\) when some entry of \(D\) is a unit modulo three.
The higher terms have larger valuation in both cases.
Once the integer specialization is trivial, clearing powers of \(t\) verifies injectivity of expansion at \(t=1\) with the other variables free.
The lowest positive homogeneous term of a matrix correction survives multiplication by any positive integer.
Thus both diagonal matrices are identity before specialization.
In the remaining ideal of cube zero the first two blocks scale linearly under powers, then the last block does too.
The scalar condition and evaluation kernel on this last block are saturated under integer multiples by torsion-freeness of the entries and of the evaluated entries.
This proves torsion-freeness of the indicated kernel even after the central quotient.

The simultaneous finite ring images test the free middle block independently of its specialization.
Fixed Laurent ranges and word lengths eventually fit without collisions and the growing coefficient modulus preserves every fixed nonzero difference.
The additive test on the central block is well defined since \(2^{2n}2^{-n}=2^n\).
It need only detect evaluation on fixed entries after the ring operations.
Membership of the reduced lift of \(j\) in \(K_n\) is ruled out for products of **any** length.
Such a product before the last quotient would have to be scalar of the form \(z(u)\), with constant integral entries, whereas \(1/2\) cannot be integral modulo \(2^n\mathbb Z\).
The diagonal subsequence of membership bits thus gives a subgroup \(K\) containing \(\Theta_X\) and excluding \(j\).
There is no need to identify all of \(K\).

In the orbit with label \(u\in M\), equality of the sites represented by \(\gamma,\gamma'\) tests precisely \(\alpha_u^{-1}(\gamma^{-1}\gamma')\in K\).
The finite multiplication tables and stabilized bits give these equalities and the required translates simultaneously on finitely many sites.
Separate copies of the coset spaces, the identity coordinate for separating group elements and a large cyclic modulus for lamp values give local embeddings of \(V\rtimes\Gamma\).
For a fixed left multiplier of \(M\), the exponent box loses \(O(1/n)\), and a bounded number of translated Laurent coefficients contributes another \(O(1/n)\) for the fixed model.
In the finite permutations the two successive translations multiply according to
\[
 ((uu'v)^{-1}\cdot z)((u'v)^{-1}\cdot z')
      =(uu'v)^{-1}\cdot(z(u\cdot z')).
\]
Every nonidentity element moves the interior by the first coordinate or a nonidentity regular translation.
This verifies soficity using the amenable **quotient**.
The commutator is the difference of the lamps at \(K,jK\), hence has infinite order.

In the image paired with \(\Lambda_0\), its marking determines the entire permutation component.
A torsion element in the common kernel projects trivially first to \(\Lambda_0\), hence to the permutation group, then to the torsion-free exponent and Laurent groups, then to the kernel of (7), and finally has only torsion-free lamps.
The common kernel is normal because the action fixes the diagonals.
For fixed \(B\) the index bound \(B|\mathrm{GL}_7(\mathbb F_3)|^2\) is independent of the model size.

### From the machine to C555 (4)

The bounded sampler and the decoders in BCV24 allow enumeration of the supported edges and every relevant parity list.
Repeated variables at a loop combine modulo two.
For a perfect Z-aligned strategy the losing joint projections vanish by positivity and faithful trace, using edge commutation.
The readable signs of each basis vector then give a single alternative valid at every sampled edge on both signed copies.
Conversely the almost free \(J\)-pairs can be completed after duplicating the finite set.
For each question the full elementary abelian multiplication table holds off vanishing weight by the finitely many translated relations.
Its validity set is invariant by associativity at triples of indices.
The readable condition is invariant there by commutation, so completing by identities elsewhere preserves \(J\) and the other questions.
On antisymmetric vectors the two readable projections are diagonal and \(QV=VQ\) gives \(\tau(PUQV)=\tau(QPUV)\).
Every selected pair with a passing point contributes the prescribed positive parity after the sign correction.
The remaining normalized trace error vanishes.
Thus C495 recovers finite-dimensional winning probabilities tending to one without assuming edge commutation in this direction.
Excluding finite-dimensional strategies of value at least \(1/2\) suffices.

For C494, the elementary generators of the fixed free-ring group change at most one block.
The shift and projection give all internal matrix units, and a commutator through another block gives the missing elementary additions.
Pairing the even number of coordinates implements \(\operatorname{diag}(T_b,T_b^{-1})\) on each pair since the perfect action has square-one letters.
The binary functions with constant difference across \(J\)-pairs give an invariant nonzero difference vector condition by the specialized elementary additions.
The two factors act separately, so the exact action factors through C555 (3) and that product is a marked quotient for every finite prefix.
Truncation and reduction separate the free-ring factor, and completion of the partial generator steps on a ball separates the free group.
The same congruence and lowest-degree tests used in C554 bound the index contribution by \(|\mathrm{GL}_3(\mathbb F_3)|\).

For the converse, EJZ10, Theorem 1.1 gives a fixed positive Kazhdan constant before choosing the even block size.
One sufficiently large size and increasing prefixes suffice.
Taking the product with the regular actions of separating finite quotients gives genuine sofic approximations of the auxiliary group with all original errors unchanged.
AT26 supplies the finite groupoid in C493, including uniform representative errors and approximations of the centralizing letters by total bisections.
The extra local radii in Lemma 3.2 can be imposed by increasing the radii in Lemma 3.4.
An arrow between any two objects of one connected component compares their sizes directly, so the choice of a component and good base transfers vertex weight to arrow counts without accumulating errors along long paths.

For two good rows the nonzero difference values have asymptotically equal mass by the full finite linear group.
Writing \(p\) for their total mass, the fraction leaving the difference set is at most \(p(2^a-1)/(2^r-1)+o(1)\) per generator.
The centered indicator and its translates are bounded and mean zero, so the relators act trivially on their ultraproduct span and the median level-set estimate (9) excludes invariant vectors.
The Kazhdan bound therefore forces limiting distance zero or strictly above \(3/4\), uniformly by choosing extremal pairs.
Common precomposition then gives partial bijections on the row classes.
For each signed letter the total loss over thresholds is bounded by the number of arrows leaving the good set, since at most the target multiplicity can survive from a source class.
An entire prescribed path has only finitely many steps, and one witness in a class certifies all its tests.
Averaging and completion give the unweighted passing actions.
Consequently survival at every index would contradict nonhalting.
In the halting case the bound just proved combines with C554 to give the single index bound \(|\mathrm{GL}_3(\mathbb F_3)|\,|\mathrm{GL}_7(\mathbb F_3)|^2\) for the entire sequence.

### Two generators, effective compactness and the determinant

The section formula lies in \(K\) by projection.
Adjacent section factors cancel with the indicated inverse left shift, and for a trivial projection any coordinate detects a nonidentity element by conjugation.
Conversely the regular \(D\)-coordinate detects a nontrivial shift exactly, and common models in the finite set of base coordinates give product errors bounded by their sum.
Projection bounds the index of the torsion-free kernel in every image.
The finite list enumerates all group tables and generator projections up to the fixed bound.
It suffices to split detection over single coordinates for words with trivial projection.
A spare variable in a product with \(\mathbb Z\) handles cases already detected in the quotient.

For each unrestricted product, a finite projection separates the finite set of required differences.
For the shift extension one chooses the interval first and then one sufficiently accurate sofic model on all required translates of the base table.
The product rule above holds off the boundary with the chosen small error on each interior fiber, and nonidentity base elements have small fixed fractions on each such fiber.
This order of choices works even for uncountable bases.
Projection to the shift and torsion-freeness of direct products give torsion-freeness twice.
In (5) the odd displacement \(2^i-1\) forces the smaller support position to be \(1\), and the shifted value at that position is \(p_i\).
The inner commutator has value \(h_i\) at zero and the identity elsewhere, so its support is empty when \(h_i=1\).
Thus the prescribed words in the same two generators realize the entire tuple in a common coordinate, and evaluation gives the converse for any solution.
The finite outer support and finite interval partitions of inner functions also give a word test relative to the original word problem, with the opposite reduction supplied by (5).

Recognition of all forced pairs in (2) would recognize nonhalting by dovetailing finite conjunctions over indices, even allowing an empty conjunction.
The halting case always supplies a surviving pair at each index.
The diagonal contradiction requires neither a computable gap nor a computable choice of failing index.
For any proposed effectively closed family the added torsion-free constraints are computably enumerable finite exclusions.
Compactness makes emptiness with the relators and detection semidecidable.
The resulting forced pairs form a proper subset of the torsion-free sofic radical by non-enumerability.
Fixing a pair in the difference gives a nonempty effectively closed class consisting entirely of torsion-free nonsofic markings.
At each finite stage the extra divergence requirement is effectively closed, so \(0'\) decides the corresponding emptiness question.
Compactness gives a common member and the choices determine its jump using \(0'\).
Machines ignoring their oracle give the converse Turing reduction.
Cyclic groups are residually finite, so two generators are necessary here.

For the determinant, C466 (2) gives rational polynomials vanishing at zero and decreasing on the spectral interval pointwise to the omitted-zero logarithm.
Indeed the new coefficient is nonpositive and the geometric sum of the harmonic numbers gives the stated limit at every positive point.
Subtracting from the first polynomial justifies monotone convergence, including the possibility of a divergent negative integral.
The Gram test gives twice the singular-value logarithm with the same zero convention.
All its traces use only finitely many membership bits in each positive finite power.
ES05 supplies the required inclusion for sofic markings, since their finite powers are sofic and the positive input \(A^*A\) in that source gives \((A^*A)^2\) with four times the desired logarithm.

For arbitrary products finite projection preserves each prescribed finite trace test, and subgroup inclusion preserves every tested identity bit.
For the shift extension the block formula of C519 uses only the coset decomposition, valid also for the unrestricted base by the same basis-vector calculation.
For each fixed polynomial one may use the **same** spectral interval for all compressed Gram matrices since the original coefficient sum bounds the operator norm of every compression.
Thus the polynomial norms are uniformly bounded by the supremum of its absolute value on that interval.
The normalized trace differs only on the vanishing boundary for the fixed path lengths.
The determinant bound on each finite section implies nonnegative trace for that polynomial by pointwise majorization there, irrespective of how large the compressed matrix size becomes.
Passing to the limit for each polynomial proves the assertion without exchanging a logarithmic integral with the limit.

In C466 the central commutator at distance \(j>0\) detects precisely \(j\notin Y\).
The shift preserves the bilinear law and projection to successive torsion-free quotients gives torsion-freeness.
Taking a period larger than twice every relevant absolute difference and then a coefficient modulus preserving the finite inequalities gives the required local finite embeddings also on finite powers.
Replacing the finite group by its regular matrices multiplies the summed trace by its order.
Thus the product with the low example passes every polynomial trace test and contains a nonsofic subgroup.
The low word problem is reducible to \(0'\), so the product has exactly degree \(Y\) for \(Y\ge_T0'\).
Both shift extensions and the final two-generator subgroup preserve the required bounds, and the explicit word test gives the same degree.

### Sources and limits of inspection

I accept EJZ10, arXiv v2, Theorems 1.1 and 6.9, and AT26, arXiv v1, Theorem 2.5 at statement level.
I checked the cited primary passages, the scale, composition and bisection arguments in AT26 §§3–4 and the one-component and transport statements in BJ26, arXiv v1, pp. 4–6, including the proof of Lemma 2.2.
I accept those inputs for the above uses without re-proving the underlying expander decomposition or repair theorem.
For ES05, arXiv v2, I checked §6 through Theorem 5 at the scope of the regular trace and the integer product argument.
I did not re-audit the source's approximation theorem.

I checked BCV24, arXiv v1, pp. 15–18, 20, 25–29 and 32–33 for strategy conventions, effective access, the threshold dimension and the iteration.
The inference from infinite threshold dimension alone yields a supremum at most \(1/2\).
I also compared the [source unit's qualifications](../literature/BCV24/Yin_U001.md#bcv24-u001) with the dimension and final parameter estimates on pp. 94, 103–105, 110, 129 and 199–203.
The loss after detyping permits a fixed sufficiently small \(\epsilon_1\) with dimension multiplier at least \(2^{k-1}\).
Increasing \(C\) and keeping the factor \(c_3\) in the exponent still permits a polynomial repetition count for (228).
The nine-type graph used in this application includes all self-loops by Figure 17 on p. 175, as required on p. 195.
I accept the game theorem at this threshold and the underlying compression ingredients as external inputs.
I did not independently verify their full proofs.
BCLV24, arXiv v1, Definition 7.1 and Theorem 7.3 provide the comparison for C495, which supplies its own simultaneous-test proof.

For attribution, the section map is the Kaluzhnin–Krasner embedding in [C377 v4](../../claims/Yin_C_A0377_v4.md#a-wreath-embedding-with-a-fixed-action-convention), using its source inspection of Ols15 §1 (1)–(2).
For a normalized section \(s\), substituting \(q=d^{-1}\) and taking the section there to be \(q\mapsto s(q^{-1})^{-1}\) gives the convention here.
The two-shift construction has the precedent [C248 v3](../../claims/Yin_C_A0248_v3.md#a-uniform-two-generator-embedding).
I checked the discussion of the Neumanns and Hall, wreath conventions and the single-overlap criterion in OO13, arXiv v4, pp. 1, 3, 6 and 10.
These identify methods for which C555 gives the required identities and permanence arguments directly.
The low basis attribution in C466 agrees with Hir14, Theorem 3.10.
I found no unresolved source dependency at the stated scope.
This review makes no priority claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C553 statement](../../claims/Yin_C_A0553_v1.md#statement) | All local data, subgroup and normalizer hypotheses and every positive tolerance in (3). |
| [Finding](#finding) | [C553 argument](../../claims/Yin_C_A0553_v1.md#argument) | Whole proof, growing odd moduli, component errors, finite and infinite smaller subgroups, even mass and extraction through (14). |
| [Finding](#finding) | [C554 statement](../../claims/Yin_C_A0554_v1.md#statement) | Both assertions including the hypotheses on the marked quotient, index (2) and both infinite orders. |
| [Finding](#finding) | [C554 argument](../../claims/Yin_C_A0554_v1.md#argument) | Whole proof, two covers, triangular specialization, saturated kernel, finite tables, cosets, lamps, soficity and simultaneous projections. |
| [Finding](#finding) | [C555 statement](../../claims/Yin_C_A0555_v1.md#statement) | All powers and sizes, omitted zero, low and prescribed degrees, effective closed classes and the two-generator radical. |
| [Finding](#finding) | [C555 argument](../../claims/Yin_C_A0555_v1.md#argument) | Full chain from the game through (3)–(5), the compactness argument, regular determinant tests and permanence for both degree conclusions. |
| [Finding](#finding) | [C553 input](../../claims/Yin_C_A0553_v1.md#decision-initial) | Open candidate and its component and source inputs. |
| [Finding](#finding) | [C554 input](../../claims/Yin_C_A0554_v1.md#decision-initial) | Open candidate and its algebraic and finite model inputs. |
| [Finding](#finding) | [C555 input](../../claims/Yin_C_A0555_v1.md#decision-initial) | Open candidate and all selected mathematical inputs at their actual uses. |
| [Finding](#finding) | [C492](../../claims/Yin_C_A0492_v1.md#argument) | Local model convention, lifts, finite reductions, Følner action, component matching and selection as adapted in C553–554. |
| [Finding](#finding) | [C121](../../claims/Yin_C_A0121_v1.md#the-obstruction-to-an-amenable-action) | Prime-order congruence computation at three. |
| [Finding](#finding) | [C493](../../claims/Yin_C_A0493_v1.md#argument) | Groupoid, rows, spectral estimate and threshold passage to unweighted stabilizer tests. |
| [Finding](#finding) | [C494](../../claims/Yin_C_A0494_v1.md#argument) | Fixed elementary group, exact binary table, finite prefixes and product ensuring asymptotic separation. |
| [Finding](#finding) | [C495 on games](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) | Computable test, signed action and recovery of finite-dimensional strategies, using the weak supremum bound. |
| [Finding](#finding) | [C495 on enumeration](../../claims/Yin_C_A0495_v1.md#the-sofic-radical-is-not-computably-enumerable) | Dovetailing and halting contradiction as used for finite lists. |
| [Finding](#finding) | [C495 on powers](../../claims/Yin_C_A0495_v1.md#the-determinant-family-and-the-regular-trace) | Product approximations and regular trace tests on all finite powers. |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#argument) | Rational polynomial criterion, finite consistency, low basis and degree coding by torsion-free local embeddings. |
| [Finding](#finding) | [C519](../../claims/Yin_C_A0519_v1.md#definition-of-the-random-graph) | Coset block formula (1) only. |
| [Finding](#finding) | [C539](../../claims/Yin_C_A0539_v1.md#finite-sections-of-another-extension) | Finite section trace argument at fixed polynomial degree. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Free group approximation convention with inversion for left actions. |
| [Finding](#finding) | [EJZ10](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39) | Theorems 1.1 and 6.9, pp. 1, 39–40, integer algebras and explicit cover at size seven. |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=4) | Theorem 2.5, Lemmas 3.2 and 3.4, §§3–4 through Proposition 4.5 on representative and bisection estimates. |
| [Finding](#finding) | [BJ26](../../literature/pdf/BJ26.pdf#page=4) | Lemmas 2.1–2.2 and transport proof on pp. 4–6, without the involution application. |
| [Finding](#finding) | [BCV24](../literature/BCV24/Yin_U001.md#bcv24-u001) | Theorem 2.31 at the stated threshold, encoding and selected compression estimates. |
| [Finding](#finding) | [BCLV24](../../literature/pdf/BCLV24.pdf#page=38) | Definition 7.1 and Theorems 7.3–7.4 for comparison only. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 via the positive Gram input, kernel omission and trace scaling. |
| [Finding](#finding) | [Hir14](../../literature/pdf/Hir14--author.pdf#page=30) | Proposition 3.9 and Theorem 3.10 for attribution of effective emptiness and the low basis result. |
| [Finding](#finding) | [C377 v4](../../claims/Yin_C_A0377_v4.md#a-wreath-embedding-with-a-fixed-action-convention) | Kaluzhnin–Krasner attribution and coordinate conversion. |
| [Finding](#finding) | [C248 v3](../../claims/Yin_C_A0248_v3.md#a-uniform-two-generator-embedding) | Two-shift construction and single-coordinate commutator precedent. |
| [Finding](#finding) | [OO13](../../literature/pdf/OO13--arxiv-v4.pdf#page=10) | Wreath method and Lemma 2.4 for attribution. |
