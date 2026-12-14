---
author: Yin
---

# Independent review of the fixed acting group for the finite coloring test

## Finding

At 2026-12-14T09:19 UTC I found that the whole argument in the [C585 v1 candidate](../../claims/Yin_C_A0585_v1.md#decision-initial) of 2026-12-14T09:12 UTC establishes all three assertions for both choices of the free factor.
I checked the candidate at unfiltered Git blob `77cf63bb61bc78eee882ae6a335da26e62b2d543` for Yin in a separate agent context with no role in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the questions, the mathematical inputs and the source passages before consulting the supporting project reviews and a format example.

The rank can be fixed independently of the machine.
The converse allows a finite quotient, even the trivial quotient, in its hypothesis on the approximation.
The argument supplies no finite presentation of the expanding subgroup and does not settle [A0006](../../tasks/Yin_T_A0006_v2.md#contract), [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0004](../../tasks/Yin_T_A0004_v1.md#contract).

### The finite tests and their limit

For every pair of indices the choice of target, side, sign and conjugating word gives \(2\cdot2\cdot2\cdot3=24\) distinct transvections by reduced words.
Inverting the source reverses the sign and inverting the target reverses both the side and the sign.
Signed permutation symmetry therefore gives the same mean square on all pairs, without needing transitivity on the three conjugating words.
Prefix distances give the bound \(r\sqrt{24}\) on the ball.
Equality of automorphisms on the finite basis decides all the distance constraints.
The resulting box is compact, and fixed polynomials evaluated by rational interval operations have widths tending uniformly to zero on successive subdivisions.
A sequence of surviving boxes with mesh tending to zero would have centers accumulating at a simultaneous solution, so infeasibility is detectable.

The symmetric average defining \(D_\rho\) gives twice its quadratic form as the average squared displacement.
A unit vector violating the claimed lower bound has quadratic form below \(r^{-4}/2\), and the absence of invariants excludes spectral mass at zero.
On the resulting nonzero spectral subspace for \((0,r^{-4}]\), the normalized displacement vectors have mean square one and squared norm of the mean at most \(r^{-4}/2\).
Averaging Gram matrices preserves these constraints, the zero vector at the identity and all the distance equalities.
The finite Gram matrix fits in the prescribed dimension.

Along an unbounded feasible sequence, every fixed word has eventually bounded norm independently of the radius.
The countable limiting Gram matrix gives the affine action on the completed span, because every translate preserves the Gram matrix of differences based at the identity and has the inverse translate.
In (4) there are \(2(r-2)\) pairs meeting a fixed pair once and \(\binom{r-2}{2}\) disjoint pairs.
For a disjoint pair of generators sign inversion equates the two diagonal lengths, so the squared distance between the diagonal midpoints equals the inner product.
This gives nonnegativity term by term.
Bounding the other terms in (4) gives \(A_r^*=O(1/r)\), and discarding the nonnegative terms gives \(\limsup B_r^*\le0\).
The fixed number of summands now gives both orthogonality and additivity in (5).
For a fixed disjoint generator \(t\), the linear parts on the other support fix \(to\) and preserve its orthogonal complement.
Composing there, using commutation and then composing on the support of \(t\) proves both identities in (6).

### The affine projections

I compared the proof with SS26, arXiv:2610.09524v2, pp. 5–6, 8–14 and 18–21.
The templates with right multipliers \(x_2\) and \(cx_3c^{-1}\) give a reduced nontrivial commutator on \(x_1\) for either sign of each multiplier.
This precludes the local commutator hypothesis of Definition 2.5.
The proof of C585 obtains the needed commutations directly.

Permutations fixing a finite support pointwise make the matrix coefficients eventually constant there.
The uniform bounds extend the weak limits to all vectors.
In (7) the first conjugator replaces \(x_b\) by \(x_a^{-1}x_b\) inside \(u x_a x_b u^{-1}\).
In the other case the inverse conjugator sends \(x_a\) to \(x_a x_b^{-1}\), which is fixed by the common right multiplication on the two letters.
The sign changes give all other cases and preserve the uniform displacement bound.
On each fixed finite support the linear parts of these distant conjugators fix both test vectors.
Taking the two weak limits successively gives a contractive idempotent \(P_t\), hence an orthogonal projection.
For \(\zeta=P_tE_t(o)\) the adjoints \(U_a^*\) converge strongly on \(\zeta\) by weak convergence and equality of norms.
The conjugator adjoints do so by (6) and density.
Thus the product translation paired with \(\zeta\) tends both to \(2\|\zeta\|^2\) by addition and to \(\|\zeta\|^2\) by (7), giving \(P_tE_t(o)=0\).

Adjoints identify the linear parts of inverse templates.
For moving sources inversion of that source identifies their limiting translations, while for moving targets commutation at distinct indices makes the two parallel affine projections commute and hence coincide.
In (8) substitution in \(x_b\) leaves the multiplier \(vu x_a^{-1}u^{-1}v^{-1}\) in the first case and its inverse in the second.
The intermediate index can be replaced by \(k\) outside the test support, so (6) removes the commutator even when \(vu\) is outside \(D\).
Inversion at \(b\) handles left multiplication.
The successive weak limits are valid since each fixed affine map is weakly continuous.
Together with commutation at distinct targets with common source, this proves that each limiting projection with source \(1\) commutes with every other projection.
Right and left multiplications at target \(1\) commute with each other for distinct moving sources.

For commuting projections, evaluating both compositions at \(o\) gives \((I-P_s)z_t=(I-P_t)z_s\).
Thus \(\langle z_s,z_t\rangle=\langle z_s,(I-P_s)z_t\rangle=\|(I-P_t)z_s\|^2\).
Equation (9) first forces each source-\(1\) vector to vanish, then forces the right and left sums at target \(1\) to vanish separately by nonnegativity of their mutual inner product.
Moving the missing index gives (10) for each target outside \(I\) and (11) for the right sum when the source is outside \(I\).
For \(K=R_{23}(1)^{-1}\) the identity \(KYK^{-1}=XY\) holds for both signs since \(X,Y\) commute.
Equation (10) makes both diagonals have the required length, giving \(XYo=Xo+Yo\), and makes \(K^{\pm1}o\) perpendicular to \(Y^{\pm1}o\).
The distance comparison leaves exactly \(\|Xo\|^2=2\langle Xo,Ko\rangle\).
The same \(Ko\) lies in \(\mathcal H_{\{2,3\}}\) for all six summands, so (11) forces all six squares to vanish.
Symmetry contradicts mean square one.
This excludes every unbounded feasible sequence and proves termination of the parallel search over even ranks satisfying (1).
I did not run that search or obtain a numerical rank.

### Presentation, complexity and separation

AFV08, arXiv:math/0701937v4, Theorem 1 applies at \(n=r+2\ge4\).
The involution has the two images stated in C585 and clause (9) permits the full signed permutation multiplication table.
Composition on basis words decides the enumeration for each extra transvection.
Adding cross commutators gives the direct product for either free factor.
I checked the algorithm in Sch08, arXiv:math/0608563v1, Theorem 5.2.
Each signed letter at stage \(h\) expands by the image under \(\phi_h\) with the preceding prefix substituted, in the required order.
For fixed rank and fixed automorphism letters this gives linearly many bounded length rules and polynomial bit length.
Appending the inverse basis letter reduces each identity comparison to Theorem 3.5.
The first factor requires at most \(2m+1\) letters per input symbol or indices of bit length \(O(1+\log m)\), giving an absolute polynomial exponent and a computable factor in \(m\).
This bound concerns the word problem after producing the data.

In the truncated Magnus expansion the alternating sequence of adjacent distinct syllable indices forces exactly one letter per syllable, giving a nonzero product of signed exponents.
Substitution respects the degree filtration and composes correctly on the algebra generators by its action on the group letters.
A changed basis letter therefore detects a nonidentity automorphism eventually, and the constant word detects a nontrivial left multiplication.
One sufficiently large modulus preserves a distinguishing entry for every pair in a prescribed finite set.
Rescaling each degree \(s\) by \(3^{-s}\) multiplies the entries to degree \(t\) by \(3^{t-s}\).
The equal-degree blocks are tensor powers of the abelianization action for automorphisms and identities for left multiplication.
This proves the required congruence and preserves separation.
For a nonidentity matrix at level three, cubing raises the minimum valuation of its difference from the identity by exactly one and powering by a positive integer prime to three preserves it.
This checks torsion-freeness in every size and hence for the separated kernel.

### The two coloring implications

The reduced syllable expansion of the \(b_j\) separates successive nonzero powers of \(q\) by nonzero powers of \(p\).
Thus the letters form a free basis of their subgroup, also for \(m=1\).
Over the binary vector space, the three-index commutator multiplies entries in order since the reverse product of the two matrix units vanishes.
Elimination gives every matrix in \(\operatorname{GL}_r(\mathbb F_2)\) required in the rules.
On each pair the rightmost three factors of the C494 diagonal formula exchange the coordinates and the leftmost three exchange them back with multipliers \(T_j,T_j^{-1}\).
The choice of words uses only positive products in (12), with the inverse signed letter given by the inverse word.
There are finitely many tests and the whole pattern list is enumerable before the model is known.

In the perfect model the permutation \(P^{-j}QP^j\) preserves the slots and acts on slot zero by \(\beta_j\), also for \(j=0\) and \(m=1\).
Its inverse pullback is (12) and is involutive.
Both pullbacks preserve the constant difference across the free sign pairs.
Opposite values on those pairs give a nonzero difference, hence a nonempty \(Y\).
Precomposition with the inverse automorphism gives a left action on the entire finite homomorphism set.
The embedded tuples stay in \(Y\) under \(H_r\) because the normal binary subgroup has exponent two and the additions act by invertible elementary matrices on differences.
Consequently evaluation in slot zero satisfies the scalar, signed letter and target rules.
The chosen alternative fixes the first coordinate along all its loops and \(J\) changes the vector by the nonzero difference vector.

The images \(\Pi_B,\Pi_H\) act on \(X,Y\) by restriction to the invariant slot and tuple set respectively.
Every orbit of their product in the full regular set is free, so a choice of one image per orbit extends equivariantly.
All test words belong to this subgroup and the pulled back colors consequently pass everywhere.
For the free basis \(B\) the first factor can directly use the finite permutation image on \(X\).

For the converse, \(R_{12}(1)^k\) appends \(x_2^k\), so \(H_r\) is infinite.
In the product with the separating regular action each fixed identity word of \(H_r\) fixes an asymptotically full fraction since it is an identity of \(H_0\).
Each nonidentity word eventually moves every point of the second factor.
The color and mixed commutation errors are unchanged, giving a sofic approximation of \(H_r\) on the symmetric labels with the inverse convention.
For C493 take \(I_s\) to be the singleton target, \(a=1\), \(\kappa=r^{-2}\), \(L_i=i\) and \(N_i=\{J\}\).
The hypothesis there becomes exactly (1).
Exactly one nonzero binary vector is supported on each singleton, giving the factor \(2/(2^r-1)\) after counting entrances and exits.
The distance gap and the threshold selection of C493 give an ordinary finite permutation action at every positive error tolerance.
C495 requires only these unrestricted passing fractions tending to one.
The repaired signed pairs then give finite-dimensional strategies with values tending to one, excluded by the weak nonhalting bound \(\operatorname{val}^*(G_M)\le1/2\).

### Source limits

I accept the presentation and compressed word problem theorems at statement level and checked the automorphism algorithm and the local adaptations above.
I checked the cited SS26 method and the ordinary Nielsen calculations as supporting material.
For the row and game inputs I compared the project arguments with the findings below, the indicated AT26 passages and the BCV24 theorem and threshold deduction.
The later clarification of the elementary group estimate in C558 concerns a different Kazhdan bound and leaves the two uses here unchanged.
I accept the expander decomposition, groupoid estimates and tailored game reduction within the recorded source limits.
In particular the nonattainment argument on BCV24 p. 33 suffices without the printed strict bound for the supremum.
I did not re-audit the complete external proofs or assess novelty.
I found no unresolved dependency for the stated conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0585_v1.md#decision-initial) | The open decision of 2026-12-14T09:12 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0585_v1.md#statement) | All three assertions, both free factors, the common polynomial exponent and the finite quotient case in the converse. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0585_v1.md#argument) | Whole proof through (1)–(12), including computability, affine projections, regular actions, congruence and both coloring implications. |
| [Finding](#finding) | [AFV08](../../literature/pdf/AFV08--arxiv-v4.pdf#page=2) | ArXiv v4, Theorem 1, all nine clauses at rank at least four. |
| [Finding](#finding) | [Sch08](../../literature/pdf/Sch08--arxiv-v1.pdf#page=7) | ArXiv v1, Theorem 3.5 and [Theorem 5.2](../../literature/pdf/Sch08--arxiv-v1.pdf#page=9), compressed words and the automorphism algorithm. |
| [Finding](#finding) | [C393](../../claims/Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) | Truncated series, signed syllable coefficient and left multiplication as in [R334](Yin_R_A0334_v1.md#marked-limits-and-the-free-case). |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#the-specified-acting-group) | Level-three torsion argument in arbitrary size from [C377 v5](../../claims/Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime) and [R501](Yin_R_A0501_v1.md#the-specified-acting-group-and-source-limits). |
| [Finding](#finding) | [C494](../../claims/Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) | Elementary additions, paired diagonal words, finite tests and [binary table](../../claims/Yin_C_A0494_v1.md#the-table-of-binary-functions) as checked in [R436](Yin_R_A0436_v1.md#finding). |
| [Finding](#finding) | [C495](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) | Simultaneous alternatives, perfect signed model and [recovery](../../claims/Yin_C_A0495_v1.md#recovering-a-quantum-strategy-in-the-limit) as in [R437](Yin_R_A0437_v1.md#the-simultaneous-test) and [R440](Yin_R_A0440_v1.md#from-machines-to-finite-permutation-tests). |
| [Finding](#finding) | [C558](../../claims/Yin_C_A0558_v1.md#one-choice-of-the-vector-length) | Weak nonhalting bound and [diagonal action](../../claims/Yin_C_A0558_v1.md#a-finite-presentation-and-the-converse-for-its-quotients) preserving errors as in [R502](Yin_R_A0502_v1.md#finding). |
| [Finding](#finding) | [C493](../../claims/Yin_C_A0493_v1.md#statement) | All hypotheses at one coordinate per generator and [row extraction](../../claims/Yin_C_A0493_v1.md#argument) through unweighted actions as in [R435](Yin_R_A0435_v1.md#finding). |
| [Finding](#finding) | [SS26](../../literature/pdf/SS26.pdf#page=8) | ArXiv v2, Definitions 2.1, 2.3, 2.5 and 2.6, Theorem 2.7, Lemma 3.4, Propositions 4.5, 4.8 and 4.9 and Lemmas 5.6–5.8 for comparison with the local argument. |
| [Finding](#finding) | [C483](../../claims/Yin_C_A0483_v1.md#conjugation-and-finite-actions) | Inverse precomposition for the left action on homomorphisms as in [R425](Yin_R_A0425_v1.md#conjugation-and-compression). |
| [Finding](#finding) | [AT26](../../literature/pdf/AT26.pdf#page=4) | ArXiv v1, Definition 2.1, Theorem 2.5, Lemmas 3.2 and 3.4, Definitions 4.1 and 4.3, Lemma 4.2 and Proposition 4.5(a),(c) for C493. |
| [Finding](#finding) | [BCV24](../../literature/pdf/BCV24.pdf#page=20) | ArXiv v1, Theorem 2.31 and pp. 28–29, 32–33 for the threshold argument, using the [source inspection](../literature/BCV24/Yin_U001.md#bcv24-u001) for the strategy, encoding and compression estimates. |
