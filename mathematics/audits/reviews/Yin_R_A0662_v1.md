---
author: Yin
---

# Independent review of the Haar law on commuting projections under the determinant bound

## Finding

At 2026-12-16T00:19 UTC I independently reviewed for Yin the [initial C711 v1](../../claims/Yin_C_A0711_v1.md#decision-initial) of 2026-12-16T00:08 UTC, Git blob `dcfeb774894c0870db08906aceacd90f5a0af62f`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without the proposers' discussion, drafts, defenses or prior verdicts.
I formed and reported my first findings from the Claim, the relevant contracts, the necessary mathematical inputs and the lattice source before consulting prior independent findings.
I then compared the earlier findings with the actual uses, checked the additional sources below and obtained two original sentences of C710 for the comparison with its reviewed blob.

**The argument establishes parts 1–3, the quantitative bound (6) and the separate applications (13)–(14) under the stated hypotheses.**
The one-group result uses the nonnegative omitted-zero logarithm for every square integral matrix, with the canonical trace summed on the diagonal.
Neither the group nor the subgroup needs a countability assumption.
The proof of the stronger conclusions about the filtrations uses the indicated hypothesis on the countable amalgam of copies.
I found no unresolved mathematical dependency.
This finding makes no Task completion assessment.

### Weighted polynomials and the determinant estimate

For fixed \(T,j\) and a single embedding, compression to degrees \(0,\ldots,N\) makes the two reciprocal analytic multipliers into inverse triangular matrices, both with diagonal one.
The coefficient norm agrees with the circle \(L^2\) norm and both multipliers have norm at most \(e^T\).
For \(q>20T\), the coefficient of degree \(jq\) has modulus bounded by \((e/20)^q\), giving the claimed tail even at \(|a|=1\).
Output rows after degree \(N+20jT\) see only this tail, so multiplication by the truncated inverse costs at most \(e^T\) there.
For the Gram matrix of \(BR^{-1}\), the middle rows contribute a positive matrix of rank at most \(20jT\) and norm at most \(e^{4T}\).
The last rows contribute at most \(e^{-18T}I\).
The determinant is unchanged because \(\det R=1\), proving (4).
For (5) Cauchy–Schwarz costs \(\sqrt{N+1+20jT}\) on the first coefficients and at most \(\sqrt{N+1}\) on the input to the tail.
The pointwise reciprocal bound gives \(\|f\|_2\le e^T\|wf\|_2\).

Since \(i\in K\), taking real and imaginary parts at one embedding per pair gives exactly \([K:\mathbb Q]\) real coordinates.
Evaluation on a primitive power basis is nonsingular, and passing to a basis of \(O\) preserves the full lattice property.
In each complex block the real determinant of the positive square root is the square of its complex determinant.
By (4) the logarithm of the resulting covolume is bounded above by a constant times \(D=N+1\), with \(K,O,j\) fixed.
Thus a fixed cube side can give strict volume excess in dimension \([K:\mathbb Q]D\).
The lattice difference is nonzero and bounds the transformed Euclidean norm in each block by \(O(\sqrt D)\).
Conjugation and reflection of the circle give the same estimate at the omitted embeddings.
Equation (5) now costs only \(O(\log(2T))\) in (3).
This uses the box argument of [C475 with R417](Yin_R_A0417_v1.md#denominators-embeddings-and-limits), independently of the ideal estimates there.

### Restriction of scalars and spectral cuts

Multiplication on a basis of \(O\) gives rational matrices for all coefficients of \(B\) and integral matrices for all coefficients of \(f\).
The selector acts identically on every scalar copy.
The evaluation isomorphism therefore carries the closed coordinate image onto the sum of the \(W_\sigma\), even for embeddings that do not preserve adjoints.
The rational kernel projection and left support of its selected rows are over \(R_{\mathbb Q}(G)\).
Since \(u\) is integral, \(T_f\) is integral, and [C676 with R627](Yin_R_A0627_v1.md#finding) gives the lower bound \(-H(W_0)\) by dropping the nonnegative kernel and image heights.

Each polynomial obtained by an embedding is nonzero, so its zero set on the circle has zero spectral projection by the Haar law and faithfulness.
In particular the restricted maps are injective on their initial spaces.
The identity with \(D_1,D_2\) compares maps between the actual initial and final supports.
By [C347 v7 with R241](Yin_R_A0241_v1.md#intrinsic-complementary-determinants-on-the-time-chains), the change of logarithm is the restricted logarithm of \(D_2\) minus that of \(D_1\).
Both restricted logarithms have absolute value at most \(n[K:\mathbb Q]\log\max(1,\|D_0\|,\|D_0^{-1}\|)\).
The corner formula uses the inherited trace after polar identification, including nonclosed ranges, with zero contribution from a zero corner.
This proves (7) uniformly in \(f\) and excludes a divergent negative summand since every other summand is bounded above for that \(f\).

For (8) the algebraic Laurent polynomials are dense in \(L^2(m)\) since their coefficients can approximate any finite list of complex numbers.
Evaluation multiplies the squared norm by \(n\), and compression on both sides by projections is contractive.
If a positive cut above \(c>0\) for the limit had dimension exceeding \(\eta(W)\), its intersection with each approximating kernel would have at least the excess dimension.
The squared error would then be bounded below by \(c^2\) times this excess.
Taking the increasing limit of the cuts gives the desired rank bound.
Projecting the closed image of \(eP\) onto \(W^\perp\) has kernel \(W\cap e\ell^2(G)^n\) and image dimension \(\operatorname{rk}((1-P)eP)\).
The trace of the positive contraction \(PeP\) is at most its support dimension, giving (8).

For (9) the spectral comparison is inside \(W\), so omitting the zero singular values loses exactly the exterior kernel.
A vector in the strictly higher spectral space cannot belong to the indicated low-norm intersection unless it vanishes.
The distribution bound follows by the dimension formula, including equality at the cutoff.
For a shifted logarithm \(y\le1\), the integral of \(1_{\{y\le t\}}\) from \(-1\) to \(1\) is \(1-\max(-1,y)\).
Thus truncation can only increase the logarithmic integral, and the loss from (8) is at most \(2\eta(W)\).
For \(b\in[-1,1]\) this truncation leaves \(b\) unchanged, giving (10) with the stated sign.

Conjugation in the group basis fixes \(u\) entrywise and carries the given restricted map to the conjugate one.
These equal summands in (7) come from distinct embeddings since \(i\in K\).
Every remaining summand is bounded above by \(nT\delta_T\).
After division by \(2T\) all errors tend to zero for the fixed presentation and field.
Choosing \(a=-\overline{z}/|z|\) for \(z=\operatorname{tr}(u^jP)\ne0\) gives (6), and zero requires no phase choice.
No height or degree bound uniform in a sequence of fields was used.

### Simultaneous specialization and the two limits

The finitely many coefficients generate a finite separable extension of a rational function field over \(k=\overline{\mathbb Q}\).
For the chosen primitive element, nonvanishing leading coefficient and discriminant give a common neighborhood with one continuous root in the specified disk.
Indeed bounded roots have convergent subsequences, and the limiting factorizations force exactly one root in each disk.
Shrinking the neighborhood once avoids all denominators in the coefficient formulas.
No denominators arising from new matrix expressions are needed.

At every independent tuple there, the substitution is a \(k\)-embedding, since it transports the irreducible equation over the rational function field.
[C476 with R418](Yin_R_A0418_v1.md#finite-extensions-and-inverses) applies to each ordinary matrix over the resulting coefficient field.
The expressions involve no conjugation of the parameters.
For each fixed expression every point is a limit of such independent tuples, by countability of \(k\) and nullity of each polynomial zero set.
Norm continuity and the rank comparison used in (8) give the upper bound at every point.
The neighborhood is the same for all expressions, so choosing the algebraic sequence there gives (11) also for tests chosen after the sequence.
The roots over algebraic tuples are algebraic, and transcendence degree zero allows the constant sequence.

By [C158 v2 with R172 v2](Yin_R_A0172_v2.md#relative-inverses-coordinates-and-tensor-relations), the affiliated coordinate module is exactly the module of the left support of the selector on the kernel.
That left support is the projection onto the closed Hilbert image.
The two nullities for \(B_l\) and the system augmented by \(s\) converge separately by (11) and lower semicontinuity of rank at \(B\).
Their difference therefore gives \(d(W_l)\to d(W)\).
For the kernel projections, the fixed powers of the positive contractions converge in norm and their squared errors are the traces of the doubled powers less the nullities.
For the compressed projections one only has \(2\)-norm convergence at this stage.
It suffices because the compressions are contractions, so telescoping controls every fixed power in \(2\)-norm.
The support errors then tend to zero in the same order of limits using convergence of the dimensions.
This is the two-step argument of [C454 with R396](Yin_R_A0396_v1.md#fixed-systems-and-two-copies) in a single algebra, without a soficity premise.

On \((\ker B)^{\oplus2}\) the last block row of \(M_b(B)\) has kernel \(\ker M_b(B)\) and closed image \(W+b(u)W\).
Projection of that sum onto \(W^\perp\) removes exactly \(d(W)\).
Consequently (12) involves \(b\) only in the subtracted nullity.
Its lower bound at every \(B_l\) is simultaneous, so the upper error for \(\eta(W_l)\) is independent of \(b\) and tends to zero.
The trace pairings converge by Cauchy–Schwarz.
This proves (6) at \(B\) without passing a supremum through a pointwise limit.

[C417 with R359](Yin_R_A0359_v1.md#rank-limits-and-extrema) gives projection approximants by taking left supports in each fixed size.
For rank distance \(r\), expanding the two changed outer projections gives two terms of rank at most \(r\), irrespective of the norm of the middle Laurent polynomial.
The pairing changes by at most \(r\) since the projection difference has norm at most one.
Thus (6) passes to all projections over \(E_{\mathbb C}(G)\) with error at most \(5r\).
Commutation with the unitary implies commutation with its inverse, so \(\eta=0\) in part 1.
The negative moments are conjugates of the positive ones by cyclicity, and the measure has mass \(\operatorname{tr}P\).
Fourier uniqueness gives (1), including zero mass.

### Central dimensions, abelian cuts and roots

Restriction to \(J=C_G(h)\) preserves the integral determinant by right cosets.
In the representation of \(G\) over \(J\), the diagonal block at \(vJ\) of an entry \(x\) is \(\mathbb E_J(v^{-1}xv)\).
The representation preserves supports and relative inverses and multiplies rank by \([G:J]\).
The left cosets enumerate the conjugates of \(h\) once, so pairing against \(h^{-1}\) gives the class size times the coefficient of the central expectation.
Part 1 applies on \(J\) since the powers of the infinite-order central element have zero trace at nonzero exponents.
Square summability handles the infinite classes.
I checked the transfer with [R488](Yin_R_A0488_v1.md#central-coefficients-and-arbitrary-measurable-cuts) and [R393](Yin_R_A0393_v1.md#the-class-average-and-the-rank-closure).

The [denominator argument in R393](Yin_R_A0393_v1.md#denominators-blocks-and-deletion) uses the support conclusion of C451 without its original direct-power premise.
For torsion-free \(G\) every central dimension is constant, giving the same nullity group at every character in the scalar nilpotence criterion, also when the denominator is infinite.
With finite denominator the locally finite subgroup of finite-order elements with finite conjugacy class is finite, since subgroup averages force every finite subgroup order to divide the denominator.
Thus the central block projections belong to the complex group algebra and the block criterion gives equality of the three closures.
In the torsion-free case with finite denominator there is one block and the trace group of a matrix ring of size \(d\) over a division ring is \(d^{-1}\mathbb Z\).

For (2) conjugation by each element of \(A\) fixes the largest maximizer, including at ties.
It therefore commutes with \(eI_n\), and (1) makes the diagonal sum of its subgroup expectation constant.
This step only requires the nonidentity elements of \(A\) to have infinite order.
The meet at the maximum is the product, so the maximum is zero, with the endpoints immediate by faithfulness.
A scalar projection in the intersection has trace \(t\le t^2\), hence is zero or one.
Relative inverses belong to both rings, so every nonzero element of the commutative intersection is invertible there.

The order \(d\) of \(v+A\) divides \(r\), and \((x^d/u_{dv})^{r/d}=1\) forces a scalar by factorization in the field.
One can absorb its inverse by a scalar \(d\)-th root whose \(r\)-th power is one.
The only relation needed to extend to \(A'\) is then \(x^d=u_{dv}\), and \(|x|=1\) almost everywhere.
In row \(k\) of \(U_bD\) the entry is \(d^{-1/2}\chi(b+v_i-v_k)\chi(v_i)^{-1}=d^{-1/2}\chi(v_k)^{-1}\chi(b)\).
The invariant column is reducing since the identity also holds for \(-b\).
For \(b\ne0\) each nonzero power of \(U_b\) either has zero diagonal or has a nonidentity group element on every diagonal entry.
Its spectral mass is \(d\), so (1) annihilates the trace on \(DD^*\).
If \(d>1\), none of the \(v-c\) for \(c\in A\) is zero, contradicting Fourier completeness for the unitary \(x\).
When \(a=0\) or \(r=1\), \(d=1\) already.

### Amalgams and graph groups

Applying the scalar projection test on \(J=*_{A,\,i\ge1}G_i\) supplies exactly the additional hypothesis of [C710 (2) with R661](Yin_R_A0661_v1.md#coefficients-and-rank-limits).
The test holds over the complex rank closure on \(J\) itself.
Renumbering the copies fixes \(A\), as required for the gap and double arguments there.
This yields (13) for the stated fields and the complex filtration comparison.
The expected support and multiplication assertions follow at all finite sizes by C417 (3).
The alternative sufficient condition uses [C695 with R646](Yin_R_A0646_v1.md#the-graph-and-the-kernel) on a tree of copies.
Every incidence satisfies the required separation, and boxes in the free abelian subgroup generated by a given finite test set give the required Følner sets.
Restriction from \(J*\mathbb Z\) gives \(D(J)\).

For (14) the graph is connected as in C417, or one works on the chosen connected component.
At each incidence the preceding comparison applies separately.
A nonzero Laurent polynomial on a finitely generated subgroup of an edge is nonzero almost everywhere by successive one-variable root bounds.
Thus the fraction field is regular and rank discrete as in [C552 with R495](Yin_R_A0495_v1.md#reduction-and-prescribed-characters).
This supplies edge rank closedness for [C417 (5) with R359](Yin_R_A0359_v1.md#graphs-copies-and-the-kernel-test) without a denominator bound at the vertices.

For a finite list of finite denominators with least common multiple \(d\), Bézout's identity gives the sum \(d^{-1}\mathbb Z\).
The sum over all vertices is the union over finite lists.
If no finite common multiple exists, no finite denominator can contain all the summands.
In the Bass–Serre tree a finite subgroup preserves a finite orbit hull whose center is a vertex or one edge.
There are no inversions, so in either case the subgroup fixes a vertex and is conjugate into a vertex group.
Vertex inclusions give the reverse divisibility.
The comparison with [C399 v4](../../claims/Yin_C_A0399_v4.md#the-two-operations) concerns its graph formula.
The finite subgroup argument occurs in [its applications](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) and [R341 v4](Yin_R_A0341_v4.md#the-single-block-and-the-applications).
This proves the claimed finite subgroup denominator and torsion-free specializations.

These are sufficient conditions in [A0005](../../tasks/Yin_T_A0005_v1.md#contract) and its [torsion-free case](../../tasks/Yin_T_A0001_v1.md#contract).
The closure implications are conditional in the setting of [A0003](../../tasks/Yin_T_A0003_v3.md#contract).
No implication from hyperlinearity in [A0007](../../tasks/Yin_T_A0007_v4.md#contract), product permanence or algebraic characterization in [A0008](../../tasks/Yin_T_A0008_v2.md#contract) follows from this argument.

### Source coverage

I reproduced the candidate hashes in the respective independent findings for C676, C475, C476, C545, C552, C695 and the comparisons [C546 with R489](Yin_R_A0489_v1.md#finding) and [C694 with R645](Yin_R_A0645_v1.md#finding) by restoring the initial selector and omitting the later decision with LF endings.
In reconstructing the C710 input I also restored the two C698 links and the two earlier descriptions of the integer coefficients.
This reproduced the R661 hash and the current clarifications preserve the passages and the order checked there.
For the other earlier findings I compared their version and section bindings with the arguments used above.
The comparisons concerning masks and divergence allow a change of group and supply no premise for the one-group bound.

I checked [Vaughan, The Geometry of Numbers, Theorem 3.8, p. 4](../../literature/pdf/VauND.pdf#page=4) for attribution of the lattice difference argument to Blichfeldt's principle.
The primitive element applications are finite separable extensions in characteristic zero as in [R418's check of Stacks Project Tag 030N](Yin_R_A0418_v1.md#source-scope).
I used [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and [the finite-trace adaptation of FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) for bounded multiplicativity on the identified supports.
I checked the injectivity after Definition D.1.1 and Theorems D.1.2–3 in [Bekka, de la Harpe and Valette, 23 February 2007 draft, pp. 393–394](../../literature/pdf/BHV08--draft-2007.pdf#page=399) and [Tao, 245C Notes 2, Theorem 21](../../literature/pdf/Tao09/fourier-transform-20090406.html#planch).
Changing the sign of the Fourier index has no effect on completeness or uniqueness.
Counting measure on a discrete abelian group pairs with Haar probability on the dual, and no classification of invariant subspaces under a second countability hypothesis is needed.
I checked the coset description of vertices and the action without inversions in [Diekert and Weiß, arXiv v3, p. 26](../../literature/pdf/DW13--arxiv-v3.pdf#page=26).

For attribution of (4), I checked [Simon, OPUC on One Foot, p. 449, (8.1)–(8.5)](../../literature/pdf/Sim05.pdf#page=19) and [Theorem 8.5, p. 451, (8.17)](../../literature/pdf/Sim05.pdf#page=21).
The strong Szegő theorem gives a sharper bound on this Toeplitz determinant.
For each fixed \(T\), put \(Z=\int |w|^2\,dm\) and use the probability density \(|w|^2/Z\), strictly positive and continuous with integrable logarithm and no singular part.
The mean logarithm is \(-\log Z\), so \(F=1/Z\) in Simon's notation.
Writing \(\alpha_q\) for the Verblunsky coefficients, the Gram determinant satisfies
\[
 \det(B^*B)=\frac{D_N}{F^{N+1}}
   =\prod_{q\ge0}(1-|\alpha_q|^2)^{-\min(q+1,N+1)}
   \le G=\exp\!\big(jT^2|a|^2\big).
\]
Indeed the only possibly nonzero positive Fourier mode of the logarithm has index \(j\) and modulus \(T|a|\).
This comparison holds at each finite \(N\) and needs no uniform limit theorem for changing weights.
In the proof sketch of Theorem 8.1 at the foot of p. 449, the displayed mean of \(\log|\Phi_n^*|\) is printed as one.
It is zero by harmonicity and \(\Phi_n^*(0)=1\) for the reversed polynomial, which has no zero on the closed unit disk.
The misprint affects neither (8.5) nor the direct proof of (4).

The extra source identifications supplement the local proofs and comparison locators.
I found no remaining substantive attribution gap at these uses.
I did not re-audit the complete external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0711_v1.md#decision-initial) | Fixed proposal and declared inputs at the stated blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0711_v1.md#statement) | All quantifiers, traces, commuting projections, central dimensions, arbitrary abelian cuts under torsion-freeness of the subgroup, field and roots. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_A0711_v1.md#weighted-polynomials-at-the-embeddings) | Whole proof of (3)–(5) at all embeddings, constants and order of limits. |
| [Finding](#finding) | [Coordinate images](../../claims/Yin_C_A0711_v1.md#a-subspace-given-over-a-number-field) | Complete proof of (6)–(10) including the restriction of scalars, logarithms, rank loss and phase. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_A0711_v1.md#passing-to-complex-coefficients-and-to-rank-limits) | Complete proof of (11)–(12), both support limits, simultaneous supremum and rank closure. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_A0711_v1.md#consequences-on-the-same-group) | Whole centralizer, denominator, maximization, field and root arguments. |
| [Finding](#finding) | [Amalgams](../../claims/Yin_C_A0711_v1.md#a-consequence-for-all-comparisons-on-an-amalgam) | Statements and full arguments of (13)–(14), filtration, sufficient hypotheses and graph applications. |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_A0711_v1.md#sources-and-scope) | Mathematical comparisons and source roles only. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#statement) | Condition 2 under the single-group bound on the rationalized image. |
| [Finding](#finding) | [C347 v7](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Change of metric on both supports with inherited trace. |
| [Finding](#finding) | [C417 operations](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Kernel and image projections, relative inverses and rank approximation. |
| [Finding](#finding) | [C417 maxima](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Largest maximizing projection including ties. |
| [Finding](#finding) | [C417 conclusions](../../claims/Yin_C_A0417_v1.md#conclusions) | Parts 1–2 on countable amalgams, expected supports, tensor multiplication and graph groups with rank closed edge rings. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Coordinate images on actual affiliated modules and their Hilbert supports. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Part 2 for ordinary matrices over the coefficient field on the given group. |
| [Finding](#finding) | [C476 extensions](../../claims/Yin_C_A0476_v1.md#algebraic-extensions-of-the-parameter-field) | Primitive element and embeddings for independent parameters. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Transfer and consequences of central support, without the direct-power proof of support. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#measurable-cuts) | Coset matrices and the argument from the largest maximizer. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#kernel-subspaces-in-a-sofic-approximation) | Two successive support approximations and the separate sofic comparison. |
| [Finding](#finding) | [C475](../../claims/Yin_C_A0475_v1.md#a-multiplier-balanced-at-the-embeddings) | Box argument at the complex places. |
| [Finding](#finding) | [Vaughan](../../literature/pdf/VauND.pdf#page=4) | Theorem 3.8 for Blichfeldt's principle. |
| [Finding](#finding) | [C710](../../claims/Yin_C_A0710_v1.md#statement) | Equation (2) and the filtration comparison with the scalar projection condition on the countable amalgam. |
| [Finding](#finding) | [C695](../../claims/Yin_C_A0695_v1.md#statement) | Part (1) on the tree of copies with amenable edge groups detected by the vertex quotients. |
| [Finding](#finding) | [C552](../../claims/Yin_C_A0552_v1.md#intersections-and-countable-groups) | Intrinsic regular and rank closures of torsion-free abelian edge groups. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#the-two-operations) | Comparison for the denominator formula. |
| [Finding](#finding) | [C399 v4 applications](../../claims/Yin_C_A0399_v4.md#the-torsion-free-case-and-the-applications) | Finite subgroups and vertex stabilizers. |
| [Finding](#finding) | [C546](../../claims/Yin_C_A0546_v1.md#statement) | Integral masks with a change of group, for comparison. |
| [Finding](#finding) | [C694](../../claims/Yin_C_A0694_v1.md#statement) | Divergence with a change of group, for comparison. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regularity in finite matrix sizes and relative inverses. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant product on the support corner. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=399) | Draft pp. 393–394 on injectivity, Plancherel and duality. |
| [Finding](#finding) | [Tao09](../../literature/pdf/Tao09/fourier-transform-20090406.html#planch) | Theorem 21 for Haar probability. |
| [Finding](#finding) | [DW13](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) | Coset action on vertices without edge inversions. |
| [Finding](#finding) | [Simon](../../literature/pdf/Sim05.pdf#page=19) | Equations (8.1)–(8.5) and the misprint in the proof sketch. |
| [Finding](#finding) | [Simon, Theorem 8.5](../../literature/pdf/Sim05.pdf#page=21) | Attribution of the stronger bound related to (4). |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Determinant convention and single-group scope. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Scope of the determinant hypothesis. |
| [Finding](#finding) | [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract) | Finite subgroup denominator in the graph consequence. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Conditional scope of the closure implications. |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Torsion-free graph application only. |
