---
author: Yin
---

# Independent review of mixed character differences and additive relations on virtually abelian cosets

## Finding

At 2026-12-27T10:09 UTC I completed the mathematical check for Yin of the [initial decision of C2062 v1](../../claims/Yin_C_A2062_v1.md#decision-initial), dated 2026-12-27T10:06 UTC.
I was the isolated reviewing agent and took no part in developing the proof.
I read the fixed statement and argument, the relevant Task contracts and the necessary mathematical inputs, without development discussions, drafts, defenses or prior verdicts on this claim.
I formed my findings before checking the selected decisions and review coverage of the two direct Claim dependencies.

I find the entire statement proved, including stability for the fixed compact-group list and the assertions about actual finite sums in the affiliated algebra.
I found no unresolved mathematical dependency.
I record a printing error in the cochain source below.
The argument gives neither a general closedness theorem for the sums in (3) nor preservation of the smaller coefficient spaces of C2059.
It does not decide the [finite-rank criterion](../../tasks/Yin_T_A0003_v3.md#contract) or the [determinant bounds](../../tasks/Yin_T_A0006_v2.md#contract).

### The twisted module and its cohomology

The action is jointly continuous because it is isometric for the bounded integral metric and continuous on each orbit by approximation by continuous functions.
Dividing by \(e_{h_j}\) turns \(D_{j,w}f=0\) into invariance under \(w\).
For a bounded truncation, averaging over \(U_j\) recovers the function almost everywhere by Fubini, even when the exceptional set depends on \(w\).
The averaged functions descend, and their limit descends since pullback is an isometry from a complete space.
This identifies the closed simultaneous kernel with \(V_j\).

For the general \(K,c\) action, division leaves the scalar \(\alpha(w)=w(c-h_j)\).
The quotient \(K/(K\cap U_j)\) maps isomorphically to the kernel of \(X/U_j\to X/(K+U_j)\).
In section coordinates \(K\) acts by translation on this fiber alone, with the indicated scalar, and averaging first in the fiber gives Haar probability on the total space by translation invariance.
For \(W=K\cap U_j\) the function \(F(t)=\alpha(t)^{-1}b(t+W)\) satisfies
\[
 F(t+w)=\alpha(w)^{-1}F(t),\qquad
 F(t-a)=\alpha(t)^{-1}\alpha(a)b(t-a+W).
\]
Multiplication by \(\alpha\) and descent give the inverse.
Thus the coinduction convention on p. 19 of Aus13 gives precisely the required action.
Using the alternative sign on p. 20 instead exchanges the character and its inverse, both covered by compact vanishing.
Shapiro and Theorem A apply since \(W\) is compact metrizable and the coefficient line is a real two-dimensional Fréchet module with continuous action.

The cochain groups are Polish and the differentials are continuous since the argument projections and adjacent sums preserve product Haar measure and the actions here are isometric.
Closed cocycle groups therefore admit Borel choices of primitives whenever the preceding differential is onto.
In the opening argument for this assertion Baire gives a neighborhood in the closure of the image of each ball by subtracting two images from a half-radius ball.
Shrinking the error neighborhoods to zero and taking preimage radii of sum strictly below the prescribed radius gives a convergent lift in that ball.
The first admissible dense point at each stage is Borel by the open error tests, including the initial translation for a general target.
The quotient metric is complete by lifting a subsequence with summable successive errors and using the original Cauchy property.
These arguments apply to all the sections and open maps used here.
Under the cochain identification by Fubini, applying the Borel lift to the fiber cocycles gives a measurable primitive on the whole space.
No integrability of an arbitrary cochain or Fréchet structure on \(L^0\) is required.

### Exactness and stability

The induction begins with the identity product and the zero module.
Commutativity gives the easy inclusion in (1), and for the converse \(w\mapsto D_{m,w}f\) takes values in the previously closed \(S_{m-1}\).
It is a cocycle for the twist \(h_m\), so vanishing in degree one gives a single \(b\in S_{m-1}\) with the same differences.
Continuity and full Haar support remove the exceptional set in \(w\), giving \(f-b\in V_m\).
The resulting intersection of closed kernels proves closedness before cohomology of \(S_m\) is used.

On \(V_m\) the scalar in the translated term of the \(j\)-th difference is \(w(h_j-h_m)\).
For a missed coset, separation modulo \(E_j+E_m\) makes the whole difference a nonzero scalar.
For a meeting coset the scalar is \(w(r_j)\), and restriction of \(E_j^\perp\) gives the full annihilator of \(E_j\cap E_m\) in \(\widehat E_m\).
Indeed the character first descends to the image of \(E_m\) in \(H/E_j\), then extends by successive cyclic adjunctions, taking a root whenever a positive multiple first returns to the preceding subgroup.
This extension also proves the separation assertion and the surjectivity identifying \(X/U_m\) with \(\widehat E_m\).
The remaining product has fewer factors on a countable abelian group, so (1) at the preceding lengths gives exactly (2), including zero if all cosets miss.
The addition kernel is the signed diagonal copy of this shorter sum on the original \(X\).
Its cohomology vanishes in degree \(p+1\) and that of the direct sum in degree \(p\) for \(p>0\).
The long exact sequence now gives the asserted vanishing for every \(K,c\) without circularity.

For stability, on every subsequence the inner bounded integral has a further subsequence tending to zero almost everywhere in the last parameter by its \(L^1\) convergence.
The shorter stability assertion there gives convergence in the quotient metric on \(Q=M/S_{m-1}\), hence convergence in probability of the original sequence of quotient cochains by the subsequence criterion.
In the sequence for \(S_{m-1}\subset M\), the groups flanking \(H^1_{\mathrm m}(U_m,Q)\) are zero by the whole-coset case in degree one and the induction result in degree two.
Every quotient cocycle therefore comes from some representative in \(M\).
The map from \(M\) to these cocycles is continuous, and its kernel is exactly \(S_m\) by continuity in the parameter and (1).
Openness gives distance tending to zero from \(S_m\), so choosing within \(1/n\) of each infimum gives the asserted approximants.
The converse and uniformity follow from the bound \(2^m\) on the Lipschitz constant, including \(m=0\).

### From the lamp identities to finite sums

For the translated list the \(j\)-th lamp pair cancels on a label of projection \(h\) exactly when \(hL_j=g^{-1}b_jL_j\).
Different families commute, and fixedness on a coset passes to affiliated coefficients by bounded approximation.
This gives (4) in the larger group and hence in the subgroup with acting group \(H\) by faithfulness.
For \(T_jZ=Z\), the identity \(\lvert u_jZv_j^*\rvert=v_j\lvert Z\rvert v_j^*\) preserves the right cutoffs under \(T_j\).
On labels without the \(j\)-th family a failure of the coset test introduces a nonzero component of that family.
The permutation of labels is injective, so such coefficients vanish in each cutoff.

Empty support forces \(Z=0\).
Otherwise on the permitted projection \(h_jE_j\) the multiplier \(w(h_j)\overline{w(h)}\) equals one.
The character of the projection implements a trace-preserving automorphism by diagonal unitary conjugation on the regular space.
It fixes all lamps, so the resulting difference can be moved to the input and the argument repeated with every independent choice of characters.
Fourier transformation gives precisely the sign of (1), and pullback along restriction identifies the resulting summands with \(h_j U_{E_j}\).
Multiplication by \(g\) proves (5).
For uncountable \(G\) the countably many cutoff supports together with the representatives generate a countable subgroup.
Bounded subgroup expectation restricts the Fourier coefficients, and completeness in measure puts the original coefficients in the corresponding subgroup intersections.
Enlarging back only enlarges the available spaces.

In (6) each label permutes left cosets with entries in \(A\) where nonzero.
A nonidentity label fixing a coset has a nonidentity conjugate on that diagonal, hence normalized matrix trace zero.
This proves trace preservation by normality.
Taking each matrix entry is continuous in measure by multiplication with matrix units and the fixed trace scaling on a corner.
The first column reconstructs a bounded operator on the identity vector, which is separating, and passage to cutoffs reconstructs each affiliated operator.
No normality of \(A\) in \(H\) is needed.

In a finite-index refinement the other pieces are disjoint from the chosen piece, so including them on the opposite side adds no intersection terms.
In the elimination of a relation each internal transfer preserves the sum on the first list, and each transfer to the second list decreases it by exactly the transferred term.
This proves (3), with the reverse containment by inclusion.
The stabilizer of each nonempty intersection is a subgroup of a virtually abelian group, hence again virtually abelian.
This allows iteration, and a single remaining position in a zero relation must itself be zero.
Empty lists and repeated positions cause no exception.
For a square integrable total the expansion on any label outside the union has distinct lamp patterns for all subsets and retains its original projection.
Its coefficient must vanish by (4).
Partition of the remaining Fourier support gives square integrable summands, and the difference of the tuples is a relation on the first list.
Rewriting a right coset by conjugation transports the coefficient algebra as well.

### Sources and limits of verification

I checked Aus13 v5, pp. 18–20, 27–28 and 31, and AM13 v4, pp. 7 and 12, against the retained PDFs.
In [Aus13 (13), p. 27](../../literature/pdf/Aus13--arxiv-v5.pdf#page=27) the printed summand has \((-1)^p\) in place of \((-1)^i\).
The constant sign would give \(d^2d^1(1)=2\) for the constant one-cochain with trivial scalar action, where the superscripts index the differentials.
The formula in the Aus13 source unit uses the correct alternating sign as printed in [AM13 (2), p. 12](../../literature/pdf/AM13--arxiv-v4.pdf#page=12).
The cochain sequence is exact by Borel lifting, so the algebraic long exact sequence applies with this convention.
I accept Shapiro and compact vanishing at statement and applicability depth and reuse the retained FK86 inspection of §§1.2 and 1.4–1.5 for finite traces.
I did not re-audit their original proofs or reopen the FK86 article.

The selected [C1934 review](Yin_R_A1901_v1.md#finding) covers the lamp test with extra families, and the [C373 v3 review](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring) covers the actual subgroup inclusions.
For the latter the relevant observation starts [immediately before the cutoff argument](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Right cosets give copies of the subgroup regular action, so spectral laws and the measure topology are preserved without any division-ring hypothesis.
I checked the interfaces used above without rechecking unrelated conclusions of these claims.
For comparison only, the C2059 factor with \(\chi=\overline w\) becomes \(D_{j,w}\) after multiplication by \(-w(h_j)\).
Aus13 v5, pp. 11–12 and Example 2.2, gives the untwisted comparison and the reduction to cosets of the generated subgroup.
Neither comparison supplies a premise for the twisted proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2062 v1 initial decision](../../claims/Yin_C_A2062_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T10:06 UTC and actual roles of all selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2062_v1.md#statement) | All quantifiers in (1)–(3), closedness, stability, vanishing, iterated intersections, relations, square integrable allocation and right cosets. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2062_v1.md#argument) | Whole argument through (6), including measurable selection, both inductions, character substitution, countable reduction, refinement and elimination. |
| [Finding](#finding) | [Aus13 U001](../literature/Aus13/Yin_U001.md#aus13-u001) | Polish modules, alternating cochain differential and algebraic long exact sequence with the printing error explained above. |
| [Finding](#finding) | [Aus13 Shapiro](../literature/Aus13/Yin_U001.md#coinduction-and-shapiro) | Theorem 3.2 and the inverse character on the fiber stabilizer with translation by subtraction. |
| [Finding](#finding) | [AM13 U001](../literature/AM13/Yin_U001.md#am13-u001) | Theorem A applied to the complex line with a continuous scalar character on a compact second countable group. |
| [Finding](#finding) | [C1934](../../claims/Yin_C_A1934_v1.md#decision-reviewed-two-directions) | Independent commuting lamps and the fixed cutoff test with other families present. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Faithful trace-preserving affiliated inclusions for arbitrary subgroups. |
| [Finding](#finding) | [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness and continuity of operations in measure for the finite tracial algebras and matrix corners used here. |
| [Finding](#finding) | [C2059](../../claims/Yin_C_A2059_v1.md#statement) | Comparison only with the earlier coefficient restrictions and character convention. |
| [Finding](#finding) | [Aus13 comparison](../literature/Aus13/Yin_U001.md#euclidean-comparison) | Untwisted Euclidean decomposition and zero-sum corollaries for comparison only. |
