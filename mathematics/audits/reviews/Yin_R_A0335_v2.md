---
author: Yin
---

# Independent review of the tensor tests in Gardam's group

## Whole finding

At 2026-12-12T19:27 UTC a separate agent for Yin reviewed the entire [statement](../../claims/Yin_C_A0110_v10.md#statement), [argument](../../claims/Yin_C_A0110_v10.md#argument) and [scope discussion](../../claims/Yin_C_A0110_v10.md#scope-and-relation-to-earlier-versions) of the [19:23 candidate](../../claims/Yin_C_A0110_v10.md#decision-tensor-detection-candidate).
The reviewer had no part in developing the proof and received the fixed object, scope and operational instructions without development dialogue, drafts, an author defense or a prior verdict on v10.
An earlier project summary identified the skew model and the older three-term problem.
I reconstructed the three arguments and formed initial findings before consulting the independent reviews of the unchanged inputs cited below.

All three assertions hold with their stated quantifiers.
The first example passes every indicated test up to a prescribed dimension, and the second passes the square test on its common degree-ten part in every indicated tensor product.
Both full squares are nonzero.
The third assertion detects the full product with a bound depending on the collected product set and the word lengths.
I found no mathematical gap.

### The group and the separated alternation

I checked the [presentation and normalizer](../../claims/Yin_C_A0105_v2.md#identifying-the-seven-triangle-presentation), the [skew model](../../claims/Yin_C_A0108_v1.md#argument) and the [whole-group torsion argument](../../claims/Yin_C_A0383_v1.md#the-actual-faithful-model-and-torsion-freeness).
The displayed triangles yield the same presentation.
In each triangle the type sum is three and the sum of the seventh-character labels is divisible by seven.
The constant exponents \(3\psi(p)\) give all residues modulo seven.
Clearing an inverse uses the remaining two factors in a cyclic triangle with central product \(1+X^3\).
In the faithfulness proof, the cleared polynomial of a nonempty normal word has rank one or two at \(X:u\mapsto u^2\) on \(E\), whereas a central polynomial has rank zero or three.
I reused [R145](Yin_R_A0145_v1.md#whole-finding) for the finite predecessor and normal-form tests.
The faithful division-ring lift and residual two-finiteness eliminate torsion in \(\ker d\).
Any remaining torsion element has cube one, so its representative at zero has constant coefficient one since \(E^\times\) has order seven.
Its central cube has a central cube root, unique among series with constant term one by comparison of the first differing coefficient.
Projective faithfulness then eliminates this case too, as checked in [R317](Yin_R_A0317_v1.md#whole-finding).

I checked the hypotheses and order of both [injections in C390 v2](../../claims/Yin_C_A0390_v2.md#separating-the-two-occurrences-of-the-same-element) against [R330 v2](Yin_R_A0330_v2.md#whole-finding).
In the actual group a noncentral lift has a cubic field as centralizer, and a projective commuting scalar has cube one in \(\mathbb F_2(s)\), hence equals one.
Conjugating a nontrivial element to one commuting with it preserves the cubic field and induces an automorphism of finite order.
For a nonidentity conjugator, a positive power therefore centralizes the element and remains nontrivial.
The abelian centralizer of this power contains both the conjugator and the element.
This proves malnormality since commuting nonidentity elements have the same centralizer.
The \(X\)-coefficients in the two orders of \(a,b\) differ since \(c_a+c_b=\theta^2+1\notin\mathbb F_2\).
The separation result therefore applies to every finite nonempty pair used here, allowing an identity coordinate and collecting equal middle products.

The powers of \(a\) are distinct since \(d(a)=1\) and \(\Gamma\) is torsion-free.
At each stage the first injection recovers the preceding word and the next letter, so induction distinguishes even tuples with repetitions.
Thus the permutations give \(r!\) distinct group labels, where \(r=d_0^2+1\).
In dimension \(d\le d_0\) the \(r\) matrix arguments are dependent in the \(d^2\)-dimensional matrix space.
The argument remains multilinear with fixed matrices between the arguments.
Swapping two equal arguments pairs identical products with opposite signs, also giving zero in characteristic two.
Expanding a dependent argument therefore proves vanishing without dividing by a factorial.

The [translated rectangle](../../claims/Yin_C_A0105_v3.md#argument) uses exactly the rows \(a u_i\) for \(i\in I_1\) and all 28 columns.
I reused [R142 v2](Yin_R_A0142_v2.md#whole-finding) for exact equality of words and of product fibers, and [R142 v3](Yin_R_A0142_v3.md#whole-finding) for the translated table and its subrectangles.
Left translation preserves every fiber.
The 476 cells have no singleton product, but every proper nonempty subrectangle has one.
On full support the [three pair equations](../../claims/Yin_C_A0105_v1.md#three-short-contradictions) give \(x_0/x_3=-y_1/y_6\), so the triple forces \(x_7y_8=0\).
This proves the exclusion over every field at exactly the scope needed.

The first choice of \(t\) distinguishes both \(B\times T\) and \((AB)\times T\).
The first injection for \(s\) then distinguishes the \(476r!\) labels.
For fixed \(w,ab\), conjugating \(btwsa\) by \(b^{-1}\) gives \(tws(ab)\).
The pair and triple weights sum to zero on each such block after multiplication by the common sign of \(w\), even if several blocks lie in one class.
All weights are units and remain nonzero under reduction at two.
The polynomial vanishing applies with either embedding of the cube roots into a field of the indicated characteristic.
Replacing \(ab'\) by another factorization changes the ordered pair in every product, even with both permutation indices fixed.
In particular a single fixed permutation already gives a proper subset with repeated products since \(r\ge2\).

Suppose \(D=\sum_{u\in U,a\in A}m_{ua}\,usa\ne0\) satisfies \(D^2=0\) over a field.
For \(k\in AU\) the second injection for \(s\) gives
\[
 (D^2)_{u s k s a}
 =\sum_{b\in A,\ v\in U,\ bv=k}m_{ub}m_{va}
 =\left(\left(\sum_{b\in A}m_{ub}b\right)
         \left(\sum_{v\in U}m_{va}v\right)\right)_k .
\]
Choose a nonzero row \(\alpha\) and a nonzero column \(\beta\).
The decomposition \(\beta=\sum_w\beta_wtw\) has some \(\beta_w\ne0\), and the distinct coordinates in \((AB)tT\) make every \(\alpha\beta_w\) zero.
This contradicts the rectangle exclusion even with zero entries in the original matrix.
The first assertion follows, including the square conclusion over the fraction field of the integral coefficient ring and over the residue field.

### Simultaneous coefficients and the tensor identity

I checked the [ordinary lift](../../claims/Yin_C_A0110_v9.md#two-families-of-finite-quotients) and the [splitting and normalization](../../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity) against [R335 v1](Yin_R_A0335_v1.md#whole-finding) and [R147](Yin_R_A0147_v1.md#whole-finding).
The substitution works since \(CD(u)C^{-1}=D(u^2)\).
At zero the cube root is central and cancels the triangle factor, leaving constant term \(D(\theta^{3\psi(h)})\).
At infinity the leading monomial of a signed word is \(X^e\), canceled by the normalizer even for negative \(e\in3\mathbb Z\).
Here \(X^{-1}\) maps to \(zC^{-1}\), so the central parameter \(X^{-3}\) maps to \(z^3\).
Both constant terms are \(I\) on \(L\), giving additivity in (3).

The two normalized cubes of \(c\) have first coefficient one.
Conjugation by \(b^{3j}\) multiplies the first coefficient at zero by \(\theta^{9j}/\theta^{18j}\) and leaves the coefficient at infinity unchanged.
As \(9\) is prime to seven this gives \(E^\times\times\{1\}\).
Sums of two such pairs supply \(E\times\{0\}\), allowing repeated choices for zero.
At infinity the right factors \(X\) cancel in \((X+c_p)(X+c_q)^{-1}\), yielding first coefficient \(c_p+c_q\).
Raising to the seventh power preserves this coordinate and puts the word in \(L\).
These sums cover \(E\), and the first coordinate can be adjusted independently.

The three rows of \((\gamma^i(v_j))\) evaluate \(1,T,T^2\) at the distinct points \(\theta,\theta^4,\theta^2\).
A quadratic vanishing at all three is zero, proving invertibility.
With the same three group elements for both places, \(C^{-1}D(u)=D(\gamma(u))C^{-1}\) gives exactly the transpose at infinity.
Applying \(\gamma\) to the scalar interpolation equations advances the target row by one.
It therefore permutes the fourfold summands of \(Q\), fixing every collected coefficient in \(\mathbb F_2\).

The linear part of inverse transpose at \(I\) is transpose in characteristic two.
The linear part of a group tensor is the sum of its individual linear parts with identities elsewhere.
This proves the stated convention for all four slot types after linear extension.
In \(A_i^2\) and \(D_i=A_iA_{i+1}+A_{i+1}A_i\), different slots commute and cancel in pairs.
Within one slot the first square is zero and the second expression gives \(E_{i+1,i-1}\) or its transpose, whose square vanishes.
The same cancellation gives \(D_i^2=0\).
Expanding that square equates the two alternating fourfold words because terms with adjacent equal letters vanish.
Any two cyclic pairs, even equal pairs, share a letter which can thus be placed at the touching ends of their words.
Every resulting product is zero, so \(N^2=0\).

The degree-one part for \(c^3-1\) is \(\sum_i A_i\) by its pair \((1,1)\).
The square gives \(M\) in degree two, and \(Q\) starts in degree at least four with degree-four part \(N\).
All three inserted group elements have identity constant matrix.
The commutator therefore vanishes below degree ten and contributes \(NMN-MN^2=NMN\) there, even when some leading matrices vanish.
The degree-ten part has square \(NMN^2MN=0\).

For three natural slots at zero the expression \(A_iA_{i+1}D_i\) uses three distinct slots since the first two outputs \(i+1\) cannot serve as later inputs.
Only \(i=1\) acts on \(e_{010}\), giving the two terms \(xe_{221}+ye_{122}\) of the candidate.
The outer \(N\) can reach \(e_{002}\) only with \(i=2\).
After \(M\) lowers one index, the contributing states are \(e_{121}\) with coefficient \(xz_1^2+yz_3^2\) and \(e_{211}\) with coefficient \(xz_2^2\).
The state \(e_{112}\) has its last index forced to zero in the output.
The resulting matrix entry is
\[
 z_1^6z_2^2z_3^2+z_1^3z_2^2z_3^5+z_1^3z_2^5z_3^2 .
\]
In particular \(Q,YQ\) are both nonzero, independently of any later choices of separators.

### Integral support and the full square

Centralizers of nonidentity elements in \(L\) are intersections with the corresponding malnormal abelian centralizers in \(\Gamma\), so they retain both properties.
The powers \(a^{21},b^{21}\) lie in \(L\) and cannot commute since each has the same centralizer as its base.
Thus the hypotheses for both injections hold inside \(L\).
The choice of \(r\) gives unique coordinates in \(V_0rU\).
Each forbidden equality \(sv_0r=1\) or \(sv_0ru=u'\) excludes just one \(s\), so the infinite subgroup admits the required \(s\).
The word normalizer decides the finite injectivity and disjointness tests, and existence ensures termination of the stated enumerations.

With left coordinates \(U\cup VU\) and right coordinates \(V\cup\{1\}\), the first injection for \(t\) separates the two blocks and all their labels.
Uniqueness in \(VU\) gives coefficient \(-1\) in the negative block.
The two terms \(utv,vut\) are conjugate by \(v\in L\), giving integral class balance and full support after reduction.
For \((wt)(utv)\) the second injection forces the coordinates \((w,u,v)\).
Since \(w\in VU\) lies outside \(U\), the first factor must be \(wt\), which leaves precisely \(utv\).
Its product coefficient is \(-1\) before reduction and one afterwards.
This proves the second assertion without imposing the repeated-product hypothesis of the first.

### The finite detection bound

The skew substitution is injective on polynomials because distinct powers give distinct degrees with invertible matrix coefficients for nonzero \(u_m\).
For \(g,h\in ST\), a word for \(gh^{-1}\) has length at most \(4\ell\).
After clearing each inverse by a cyclic triangle, every letter costs at most two degrees and the scalar series factor is a unit.
Agreement through degree \(8\ell\) survives multiplication by \(R_z^+(h)^{-1}\).
It would make the cleared polynomial matrix scalar in every possible degree.
Its skew polynomial then commutes with the generators \(E,X\) by injectivity and hence with the central localization.
It is a nonzero representative of the projective class of \(gh^{-1}\), so faithfulness forces \(g=h\).
This uses group faithfulness alone.

The three entries on the cyclic diagonal at degree \(m\) give the three conjugates of \(u_m\).
The same invertible evaluation matrix represents every binary coordinate as an \(E\)-linear combination of these entries on the binary basis and hence throughout \(E\).
The resulting binary functions separate the labels before the coefficients in \(k\) are applied.
In particular no binary functional needs to be linear over \(k\).

Starting with \(b=|\operatorname{supp}(\alpha\beta)|>0\), a separating function leaves a smaller nonempty side of size at most \(\lfloor b/2\rfloor\) whenever \(b>1\).
After \(j\) such steps at most \(\lfloor b/2^j\rfloor\) labels remain, giving the asserted floor bound even for nonpowers of two.
The product of the chosen indicators isolates one coefficient, nonzero also in the common extension field.
Expanding complements gives products with at most \(j\) factors after \(j\) steps, with the empty product supplied by augmentation.
Independence of the variables identifies each term with a linear combination of tensor matrix coefficients having every individual exponent at most \(8\ell\).
All these coefficients survive the indicated ideal truncation.
Summing against the group-algebra coefficients and using multiplicativity proves the converse of (1), and multiplicativity gives the forward direction immediately.
For singleton product support augmentation alone suffices, covering \(|ST|=1\) and \(\ell=0\).
Zero factors satisfy all tests.

### Source verification and limits

For attribution I checked [KSV18, arXiv v2, pp. 6–7](https://arxiv.org/pdf/1702.01753v2#page=7), Section 2.1 and the first display in the proof of Proposition 2.3.
The \(r\)-th Capelli polynomial there gives \(W\) by substituting the \(x_i\) in the permuted positions and the \(t_j\) in the fixed positions.
This identifies the formula and name only.
That paper works in characteristic zero.
The all-fields vanishing follows directly from the pairing and dimension argument above, and no converse or involution theorem from that paper is used.
The evaluation matrix also agrees up to transpose and reversal of powers with the Vandermonde convention in [GGRW05, arXiv v4, Section 5.1, p. 43](../../literature/pdf/GGRW05--arxiv-v4.pdf#page=43).
The elementary quadratic argument suffices here.
I found no unresolved source dependency.

For the original group presentation and appendix lists I used the inspections in R142 v2 and v3 of Gardam's Warwick slide 12 and Mian–Siddique arXiv v1, pp. 2 and 10.
For nilpotent traces I checked the [Bass source record](../literature/Bas76/Yin_U001.md#linear-prime-separation) and reused R317's direct inspection of Proposition 8.6, printed p. 183.
Conjugation on the nine-dimensional division algebra is faithful modulo its center, so the actual group satisfies the linearity hypothesis.
The finite exceptional-prime set for class collisions suffices for C383's scalar reduction.
I did not repeat those original-page inspections or the earlier finite enumerations.

By the row and column construction a zero product with two nonzero factors in this group gives a nonzero square-zero element over the same field.
For complex coefficients C383 gives zero class sums.
The finitely generated coefficient field embeds into \(\overline{\mathbb Q}_2\) by choosing a finite transcendence basis in \(\mathbb Q_2\) and extending algebraically as in C110 v9.
Division by a coefficient of minimum valuation makes all coefficients integral and at least one a unit.
Reduction preserves the square and class-sum equations while permitting loss of labels.
A square-zero matrix has image in its kernel, giving only the stated rank upper bound.

The first support varies with \(d_0\), and the second has a uniquely represented product.
The degree-ten conclusion allows individual evaluations to vanish in that degree.
Even for a homogeneous matrix polynomial, maximal support of a multi-index need not isolate its squared coefficient.
For example over \(\mathbb F_2\) the square of \(\left(\begin{smallmatrix}xy&x^2\\y^2&xy\end{smallmatrix}\right)\) vanishes while the coefficient of \(xy\) is the identity.
This illustrates the coefficient issue alone.
The full product uses all the convolution equations between homogeneous parts.
No conclusion on existence of a zero divisor in this lattice, the [all-group domain problem](../../tasks/Yin_T_A0002_v1.md#contract) or regular von Neumann ranks follows from passing the preliminary tests.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0110_v10.md#statement) | All three assertions, fields, supports, conjugacy classes, slot choices, word lengths, truncations and quantifier order. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0110_v10.md#argument) | Whole proof including (1)–(6), both constructions, the explicit nonzero entry and both directions of finite detection. |
| [Whole finding](#whole-finding) | [Scope](../../claims/Yin_C_A0110_v10.md#scope-and-relation-to-earlier-versions) | Same-field square reduction, complex class sums, possible support loss, homogeneous tests, rank and Task limits. |
| [Whole finding](#whole-finding) | [C108](../../claims/Yin_C_A0108_v1.md#decision-skew-triangle-model) | Characters, constants, faithful projective model, center, cyclic triangles, inverse polynomials and signed type-kernel lift. |
| [Whole finding](#whole-finding) | [C110 v1](../../claims/Yin_C_A0110_v1.md#decision-norm-tests) | Splitting convention and normalized leading term at infinity, including negative signed exponents. |
| [Whole finding](#whole-finding) | [C110 v9](../../claims/Yin_C_A0110_v9.md#decision-reviewed-tensor-triples) | Ordinary lift on the full group at zero and minimum-valuation reduction for arbitrary finite complex supports. |
| [Whole finding](#whole-finding) | [C383](../../claims/Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Torsion-freeness and the class-sum conclusion for complex nilpotents of the actual group. |
| [Whole finding](#whole-finding) | [C390 v2](../../claims/Yin_C_A0390_v2.md#decision-reviewed-square-supports) | Noncommutation, centralizers, both injections in the group and subgroup, exact coefficient equations and same-field square equivalence. |
| [Whole finding](#whole-finding) | [C105 v3](../../claims/Yin_C_A0105_v3.md#decision-first-radius-sum) | Translated seventeen rows and twenty-eight columns, fiber multiplicities and exclusion for every field and all sub-supports. |
| [Whole finding](#whole-finding) | [C105 v2](../../claims/Yin_C_A0105_v2.md#decision-exact-balls) | Identification of the presentations and complete rewriting system deciding the required group equalities. |
