---
author: Yin
---

# Independent review of recursive presentations and incompatible direct products

## Finding

At 2026-12-14T07:48 UTC I independently reviewed for Yin the entire [C575 v1 candidate](../../claims/Yin_C_A0575_v1.md#decision-initial) dated 2026-12-14T07:46 UTC.
Its unfiltered Git blob hash was `5c4456663ad0d1f0bbc52a87c80f4bf16db24daa`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and review scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the relevant contracts and the mathematical inputs before consulting supporting reviews and a format example.

The proof establishes all three parts for each of the two indicated classes, including the first-power product criteria and the separate degree assertions.
The product criteria are sufficient conditions.
The construction of incompatible pairs in every nonempty open set assumes absence of recursively presented members in the corresponding space.
I found no unresolved mathematical gap at these scopes.

### The finite tests

The single pair \((P,w)\) from C559 works for both spaces because its positive example satisfies the stronger conditions, and its exclusion of sofic quotients detecting \(w\) has no rank or torsion qualification.
In each finite power a word on the coordinate generators is trivial exactly when its coordinate words are all trivial.
Thus each rational polynomial trace uses finitely many original bits.
The normal subgroup axioms and the prohibitions \(v^a=1,\ v\ne1\) for \(a\ge1\) are effective finite constraints too.

I read the coefficient bound before (5) with the convention of [C559 (3)](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions), namely \(M\ge\max(1,(\sum |c|)^2)\) over the formal coefficients of all entries.
Taking an absolute value only after signed summation would give no such norm bound.
With that convention \(0\le Y^*Y\le M I\), even after labels coalesce.
By C466 the decreasing polynomial traces tend to \(2\mathcal P(Y)\), including at zero and for an integral of \(-\infty\).
A common negative trace \(q\) therefore gives \(\epsilon=-q/2\) in (3).

If \(\mathcal P(Y)\ge0\), the negative part of the logarithm on the positive Gram spectrum has integral at most \(k\log M\).
The mass through \(2^{-j}\), excluding zero, is at most \(k\log M/(j\log 2)\le2kM/j\).
Above that cutoff the contribution to \(t_n\) is at most \(k(1-2^{-j}/M)^n\), and the zero mass contributes the full nullity.
This proves (5) for this matrix alone, including \(M=1\) and rank zero.
Taking \(j\) large and then \(n\) large gives arbitrarily small widths.
Failure of a single interval test thus implies (4) even on a group where the other determinant tests are unknown.

Under \(D\), evaluation at the distinct roots identifies the integral multiplication matrix up to constant similarity with the direct sum of the conjugate blocks.
By [C469, part 1](../../claims/Yin_C_A0469_v1.md#statement) their ranks coincide, so the summed trace gives exactly \(e\) times one rank.
Clearing denominators in a primitive element basis and padding by zeros includes all algebraic rectangular inputs.
C476 with constant zero extends integrality to all complex coefficients.
This justifies both the effective closedness of the joint class and the conclusion about \(A\) when divisibility fails under \(D\).

### Intersections and splitting

For each word \(v\), a finite cover by forbidden patterns for \(C\) together with the prohibition of \(v=1\) certifies that \(v\) vanishes throughout \(C\).
Compactness gives such a cover whenever the word vanishes throughout, and the finite truth table is decidable.
Dovetailing gives a uniform enumeration of the kernel without deciding its complement.
The diagonal image in the product is torsion-free, satisfies \(P\) and detects \(w\) because \(C\) is nonempty.
Each finite pattern of this image occurs on a finite subproduct by choosing a detecting coordinate for each negative bit, or one arbitrary coordinate if there are none.
Closedness proves the finite-list criterion.
Conversely the marked kernel of a recursively presented member can be enumerated using fixed words for its generators in the presentation.
Imposing this entire kernel on \(X\) retains the member itself, so the intersection is exactly that kernel.
The resulting recursively presented torsion-free group embeds in \(U\le V_*\) by C413 and C561.
That inclusion transfers its regular tests without asserting either bound for all of \(V_*\).

In the absence of a recursively presented member take \(C\) to be a nonempty relative cylinder.
Then \(U_C\) fails a finite test of the chosen class.
At the first failed prefix of a finite list realizing the test, the previous prefix lies in the same cylinder because every prescribed bit is preserved by conjunction.
It still belongs to \(X\).
The next member differs from that prefix as a marking since pairing a marking with itself leaves it unchanged.
The paired group is torsion-free, so a failed class test can be chosen on a positive power from the determinant or rank tests above.
Restriction to subgroups preserves the regular trace by decomposition into right cosets, ruling out membership of the direct product as well.

One can fix the differing bit, the bits needed by that test on both sides and the prescribed initial segment of the word enumeration.
Enumerating such disjoint cylinder pairs and failed tests requires only a finite check of the conjunction on the tested bits and a \(0'\) decision of nonemptiness on each side.
The preceding existence argument ensures termination at every node.
Compactness and increasing initial segments give a unique marking on each path, with each output bit determined at finite depth.
The first separation of any two paths supplies the same failed test for every pair across that split.
The low basis argument applies separately in the incomparable cylinders \(0^i1\), each given by finitely many ordinary bits even though its selection used \(0'\).
These low choices need not lie on the selected infinite paths.
Embedding two incompatible members in a common member would embed their product into its square, contradicting subgroup inheritance.

### Powers and two generators

At each wreath step torsion projects trivially to the shifts and then vanishes in the base.
For every finite power of the base, coordinate projections separating the nonidentities on successive balls give marked convergence on each finite tuple.
The projected groups inherit the required tests from finite powers.
For \(D\) the box compressions of C555 are integral over the base, have the same uniform norm bound and recover the trace of each fixed Gram polynomial after division by the box size, since only a vanishing fraction of starting sites can meet the boundary.
For \(A\) the projected groups have common logarithmic constant zero in C476.
This supplies the convergence needed in C558 without assuming soficity.
On adjoining one shift at a time the complex rectangular sections in C509 have integral ranks over the preceding kernel, so their successive differences have integral limit.
These arguments apply to the restricted base and both subsequent unrestricted bases.

Write \(h_1,h_2,s\) for the three words recovered by C555 (5), with \(s\) the lamp shift.
The odd displacement \(2^i-1\) isolates the outer position one, and the inner commutator isolates zero.
Thus the words \(s^r h_i s^{-r}\) for \(i=1,2\) and \(0\le r<j\) recover independent sites in one copy of the restricted wreath product.
On paired generators they give the same site on both sides.
At each site their image is precisely \(G\triangle H\), and distinct sites commute and have independent coordinates.
This proves injectivity in (6) with substitutions independent of both markings.
Right cosets preserve the entire singular law and rank under these inclusions.
The two individual evaluations come from the corresponding separate powers, retaining the divisibilities in (4) and the inequalities in (3).
The test and any margin are common within a split and may vary between splits.

If \(U_X\) fails membership, the first failed prefix argument applies directly to \(X\) even if some other member of \(X\) is recursively presented.
Its two preceding inputs detect \(w\), and their enlargements contain them and hence remain nonsofic.
Equation (6) transfers the failed power test to their ordinary product, contradicting the respective mixed product hypothesis.
For the further separation in the determinant case, multiplying each proposed approximating subgroup by the other fixed group gives a subgroup of a higher power of that group times a sofic factor.
C559 gives \(D\) on each such group and the separate product markings converge coordinatewise.
Closedness contradicts (3) in either direction.

### Word problems and limits

The finite outer support and finite interval partitions of the inner step functions in C555 reduce each word test to finitely many tests in the restricted wreath product.
Its finite lamp lists reduce these to finitely many original word tests.
The fixed words at site zero recover the original marking, proving continuity, injectivity and equality of word problem degrees, also for the countable low family.

For a path \(\eta\) of degree at least \(0'\), the original word problem is computable in \(\eta\oplus0'\), hence in \(\eta\).
The extra group of C466 has degree exactly that of \(\eta\) by its displacement commutators and finite coordinate arithmetic.
Its finite powers are sofic by local finite embeddings and locally indicable by projecting to a nontrivial factor and then to the shift, first additive coordinates or center.
This preserves \(D\) by C559.
For the joint case every finitely generated subgroup with finite abelianization projects trivially to this locally indicable quotient.
The [division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) on the torsion-free kernel and C513, part 1, therefore give integral ranks on the product at every power.
The product degree is exactly that of \(\eta\) by the two projections and the inclusion of the extra group.
The final two-letter construction preserves this degree and recovers the first two positions by the same words for every path.
Consequently the earlier paired witnesses persist for any selection of one path per such degree.
This last assertion concerns further embeddings and does not require the resulting markings to belong to \(X\).

I checked the project interfaces directly and used the supporting inspections below for their unchanged inputs.
The low basis attribution is covered by R410, the division criterion by R503 and the recursive embedding by R355 and R506, including the positive exponent convention in Chiodo's construction.
I found no outstanding source issue for these applications.
I did not re-audit the original source proofs, repeat the literature search or assess novelty.
Neither the existence of a recursively presented member of \(X\) nor the mixed product hypothesis is decided here.
A negative logarithm need not be infinite, and the tests give no sequence of unbounded loss at fixed size and coefficient bound.
This is a Claim review and leaves the three Task contracts open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0575_v1.md#decision-initial) | The open decision of 2026-12-14T07:46 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0575_v1.md#statement) | Both classes, all three parts, the universal embedding, the conditions on products and the distinct degree assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0575_v1.md#argument) | Whole proof of (1)–(6), including finite tests, compactness, oracle choices, power substitutions and limits. |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#decision-reviewed-simultaneous-bounds) | The fixed presentation, rank tests, sofic product, degree changes and division criterion as in [R503](Yin_R_A0503_v1.md#finding). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#argument) | Rational majorants, finite inconsistency, low basis and groups of prescribed degree as in [R410](Yin_R_A0410_v1.md#finding). |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Common site, interval partitions and [determinant bounds on powers](../../claims/Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree) as in [R498](Yin_R_A0498_v1.md#finding). |
| [Finding](#finding) | [C558](../../claims/Yin_C_A0558_v1.md#two-generators-preserving-the-rank-condition) | The rank argument of [R502](Yin_R_A0502_v1.md#finding) with the required uniform bound supplied by the power conditions. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Parts 1 and 3 with common constant zero as in [R418](Yin_R_A0418_v1.md#finding). |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Successive rank differences for the cyclic shifts as in [R452](Yin_R_A0452_v1.md#finding). |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-rank-reduction) | Part 1 for the locally indicable quotient over the complex field as in [R456](Yin_R_A0456_v1.md#finding). |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Chiodo, arXiv v4, Theorem 3.9 for recursively presentable torsion-free groups as in [R355](Yin_R_A0355_v1.md#conjugacy-orbit). |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | Inclusion of the universal group in the fixed finitely presented torsion-free group as in [R506](Yin_R_A0506_v1.md#finding). |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and the distinction between negativity and failure of a finite lower bound. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Integral ranks and kernel dimensions in the torsion-free setting. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v1.md#contract) | Scope of embedding in a finitely presented torsion-free group. |
