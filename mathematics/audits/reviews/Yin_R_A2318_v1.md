---
author: Yin
---

# Independent review of central actions, reversals and state tests

## Finding

At 2026-12-29T14:45 UTC I independently reviewed the entire statement and argument of C2351 v1 for Yin.
I worked in an isolated agent context outside proof development, with the fixed Claim, the A0009 v6 contract and the mathematical inputs cited below.
I received no prior verdict on C2351, development discussion or author defense.
The reviewed working file had Git blob identifier 14b058890223261c88fb298445d9e23d900b75c2 with checkout head 2d1c0c7795ed420d887a7bafe123cc0ceb7556e7.

**The proof establishes the stated equivalences, existence and order tests, including their separating examples.**
The representation criteria concern unital involution-preserving representations in the specified scalar convention.
The states test squares, and positivity on an optional larger preorder would be an additional condition.
This review covers the linear and involutive criteria of A0009 v6 at this interface and leaves the analytic specialization and full-chain completion outside its scope.

### Operations and paths

I checked the two evaluation identifications and the arrow test in C2346.
The graph of a left translation forces commutation in the forward construction.
In the converse the separating unit tests give unique translations, and the two-variable relation condition recovers the orbit closures by character separation.
Testing the arrow inclusion on \(x,L_{h(u)}x\) gives \(x(h(ua))=x(h(u)h(a))\), as needed even for nonsurjective maps.
Thus \(T_aT_b=T_{ab}\) and \(L_aL_b=L_{ba}\) hold on the entire envelope.
The scalar and involutive axioms use these intrinsic families and require no coordinates indexed by an input ring.

Their intersection gives precisely central multiplication, so a scalar choice may have a kernel.
The order of \(\epsilon\) detects \(n1=0\), distinguishing the characteristic-zero and characteristic-two examples and giving characteristic one for the zero ring.
Conjugation by \(j\) takes \(T_a\) to \(L_{aj}\) by its unit test, reversing products.
Conversely precomposition with the involution gives this conjugation, also for inversion extended to the integral group ring.
Evaluation against separating sections gives both directions of scalar compatibility and of the arrow conditions.
Transporting adjoints entrywise with transposition preserves rectangular congruences.
Every rectangular square is a sum of row squares, which can be padded with zero rows, proving minimality in each size.
Congruence by a real scalar square root gives nonnegative scaling.

The local circle lift has additive defect of absolute value below one, hence zero.
Subdivision gives unique slopes, and dual evaluation realizes every additive slope by a continuous path.
On \([0,1]\) a slope difference of magnitude at least \(1/4\) reaches circle distance \(1/4\), while smaller magnitudes are read exactly at \(t=1\).
Thus uniform convergence recovers pointwise convergence of slopes.
The reverse implication follows by the bound on the parameter.
Real scalar covariance gives real linearity.
Testing also at \(\mathrm i a\) recovers the imaginary part in (2), Hermitian symmetry from \(jp=p\), and the complex trace identity from equality of translations.
Composition with an arrow evaluates the slope on the pulled-back section, preserving normalization and square positivity.

### Cones and representations

For a bare ring a square in the real scalar extension involves finitely many coefficients.
The extended functional on that square is a polynomial in them, nonnegative on rational tuples by clearing a common denominator.
This verifies positivity even when the map into \(B\) has a kernel.
Taking Hermitian parts determines the functional on \(B\), and in the complex case testing also the commutator with one entry multiplied by \(\mathrm i\) kills its imaginary part.

Both cones contain \(\frac{1+r(h)^2}{2}1\pm h\) for selfadjoint \(h\), also after adding the commutator subspace.
Exclusion of \(-1\) bounds the defining infimum for \(m\) below and gives \(m(t1)=t\).
Real Hahn–Banach domination applies since \(m\) is finite and sublinear and \(-m(v)\le m(-v)\) controls negative multiples on the initial line.
The extensions attain \(m(v)\), are normalized on the unit and are nonnegative on the cone.
Thus \(m(-h)\le0\) is exactly the test with every positive \(\delta\), without assuming closure.
For \(B=0\) both cones contain \(-1\).

The radical of the cyclic form is invariant by adjointness and Cauchy–Schwarz.
For any state, \(r(a)=\sqrt{\varphi(a^*a)}\) gives positivity on \(P_r\) by controlling \([a]\) at the cyclic vector.
Positivity on \(H_r\) tests \([ax]\) against \([x]\) for every \(x\), exactly the condition for bounded extension with the specified norms.
Unit vector functionals give the converse, taking real parts for a bare ring acting on a complex space.
The commutator condition concerns the cyclic state.
For faithfulness a detecting vector yields \(m(a^*a)>0\), and the common bound for each \(a\) permits the Hilbert sum of the detecting cyclic representations.
Testing images of nonzero ring elements separately detects any loss under real scalar extension.
In both algebraic pairings the dual action evaluates at \(a^*w\), giving the required adjoint, and acting on the unit detects \(a\).
The antilinear dual yields both signs by prescribing its value on one nonzero vector.

### Separations and real order

I checked the two evaluations of \(\mathbb F_p[t]\) on the prime field and the failure of complex linearity of conjugation.
On integral two-by-two matrices the fixed ranks are three and one, the transpose admits normalized trace, and the other reversal gives square \(-I\) on the stated diagonal.
The identity fails product reversal there.
The swapped conjugation on \(\mathbb C^2\) realizes \(u^*u=-1\), while positive characteristic precludes additive normalization.
The Laurent series square roots exist recursively and would force \(\varphi(z^{-2})\ge n\) for every positive integer \(n\).
The shift example has a vector state, but unitary conjugacy to \(H+m1\) would force \(\|H\|\ge m-\|H\|\) in a bounded representation for every positive integer \(m\).
The isometries with complementary ranges would force a normalized trace to assign the unit value two.

Row congruences generate the stated matrix extension of a scalar preordering.
Evaluation at \(-1\) separates the polynomial tests, and the sums of squares are invariant under automorphisms.
A prime support gives an ordered domain whose fraction signs are well defined by clearing squared denominators.
Pullback preserves the strict sign tests, giving Harrison continuity.
For an Archimedean preordering the coordinate bounds may depend on the element.
The normalized positive functionals form a closed subset of a product of compact intervals.
Nested compact faces intersect, and a separating coordinate rules out two points in a minimal face.
The two positive perturbations of an extreme minimizer have strictly positive weights, forcing multiplicativity.
Hence strict positivity gives \(m(-h)<0\) and membership in the preordering, with the case \(-1\in D\) already giving the whole algebra.

### Source scope

I checked the cited passages in the local editions identified below.
I accept Conway's real domination theorem and the standard Hilbert space and product compactness facts at their stated uses.
The character formula, cyclic calculations and strict positivity argument are proved locally.
The cited bounded GNS results use the opposite inner product convention, accounted for by exchanging arguments.
I found no unresolved source issue for these uses and did not audit the original proofs in full.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2351_v1.md#statement) | All hypotheses and conclusions, including scalar conventions, paths, matrix order, state and representation criteria. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2351_v1.md#argument) | Entire proof, both directions, faithfulness, indefinite forms, examples, real orderings and strict positivity. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0009_v6.md#contract) | Criterion 2 and the corresponding intrinsic construction, independence and omission tests. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Base duality, character separation, unique translations and contravariant arrows as used here. |
| [Finding](#finding) | [Mor77](../literature/Mor77/readme.md) | Chapter 3, Example 3, p. 48, real characters in multiplicative circle notation. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Theorem III.6.2 and Lemma III.6.3, p. 78, Hilbert sums on p. 24, product compactness on p. 130 and the comparison with Theorem VIII.5.14. |
| [Finding](#finding) | [Oza13](../literature/Oza13/readme.md) | Sections 3 and 6 and Theorem 1 for the comparison with an already bounded order. |
| [Finding](#finding) | [JSY22](../literature/JSY22/Yin_U001.md#real-spectrum) | Section 2, p. 3, prime support and strict sign subbasis. |
| [Finding](#finding) | [BSS12](../literature/BSS12/readme.md) | Corollary 4.4 and Theorem 6.1 for the Archimedean semiring acting on itself, with division by positive integers in the real preordering. |
