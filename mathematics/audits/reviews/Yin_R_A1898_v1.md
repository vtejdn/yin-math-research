---
author: Yin
---

# Restricting the triple intersection in a positive congruence

## Finding

At 2026-12-26T09:39 UTC I independently reviewed the full statement and argument of [C1932 v1](../../claims/Yin_C_A1932_v1.md#decision-initial) for Yin.
I was an isolated agent outside proof development.
I formed my mathematical findings from the fixed text, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no prior verdict on C1932 or development discussion.

The logarithmic conclusion under (2) is correct for both displayed constructions, as are the periodic exclusion, the shorter test and the examples.
The finite-orbit implication holds for both displayed constructions.
I cannot endorse it for the unrestricted intermediate choices permitted immediately after (L).
The issue concerns the assertion that (2) holds for the **chosen** groups.
It does not refute the integrability of \(Z,Z^{-1}\) or give a periodic solution.

### Scope of the finite-orbit implication

For finitely generated \(M_I\), finite presentation of its image gives finitely many relators on the images of a generating list of \(M_I\).
Adding the new generators by defining words and eliminating the old ones preserves the presented group, including when some of the images coincide.
Mapping the relators into \(M_I\) normally generates \(M_I\cap D\).
The finite union of their \(H\)-orbits for the two sides generates a normal subgroup of \(H\) in \(D\) containing both kernels, and its permutation action determines the action on that subgroup.
Both the short-word lists and (L) are finite.
The abelian case follows by lifting a finite generating set of the relation subgroup of a finite rank free abelian group, using induction on the rank by projection.
For \(J=K=D\) the images are trivial.

To test arbitrary intermediate subgroups, consider the [first shift example](../../claims/Yin_C_A1932_v1.md#infinite-action-even-in-the-group-generated-by-the-supports) of C1932 with \(C_n=\mathbb Z/(|n|+1)\mathbb Z\).
Use its \(H,D\) in the general congruence with
\[
  J=H,\qquad K=D,\qquad a=pq,\qquad b=t,\qquad R=S=1.
\]
Both subgroups are normal and locally indicable, by projection onto the shift, then the free abelian coordinates and finally \(D\).
The two group elements are unitaries, so (1) holds.
Take \(E=\{e\}\).
Both lists (L) give trivial groups, and the original short-word \(M_J\) is \(\langle pq,t\rangle\).
Choose intermediate groups
\[
 L_J=L_K=M_K=\{e\},\qquad M_J=D\cap\langle pq,t\rangle .
\]
They satisfy even \(L_I\le M_I\) as well as all the stated conjugation inclusions.
Both images in the test are trivial, and every element of \(D\) has finite orbit.
Yet for \(n>0\) the commutator of \(pq\) with \(t^n(pq)t^{-n}\), in the order \(xyx^{-1}y^{-1}\), belongs to \(M_J\cap D\) and equals
\[
                    d_{n,0}-d_{-n,[n]}
\]
in additive coordinates, by subtracting the two cross terms of \(\omega\).
Its orbit has length \(n+1\), since the two basis labels have different first indices and both second indices shift with that period.
No \(D_0\) containing this intersection can have finite action.
In particular \(M_J\) cannot be finitely generated, as each finite subset of this abelian \(D\) uses only finitely many first indices.
The proof of the finite presentation test applies to intermediate choices with finitely generated \(M_I\), but this condition does not follow from being intermediate.
If the intended choices are only enlargements by sublists of the finite generating lists, that restriction needs to be explicit.

### Recovery and the copy

Normality puts \(gRh^{-1}\) on \(Jgh^{-1}\) and gives the corresponding \(K\)-expansion on the other side.
C1930 separates the double cosets after bounded left and right cuts, then inverts the Gram matrix over the intersection, giving precisely the possible \(D\)-cosets of (3).
The representatives can be changed within those cosets by multiplying the coefficients by elements of \(D\).

For (4), a row \(p\) killing \(\mathsf B\) on the left gives \((\sum_i p_i g_i)a^*=0\).
The adjoint is an affiliated unit by injectivity and finiteness of the trace.
The left cutoff \((1+\sum_i p_i p_i^*)^{-1/2}\) reduces the remaining relation to orthogonal right-coset subspaces, forcing \(p=0\).
Since \(V\le J\) is locally indicable, elimination gives a right inverse over \(F_V\).
The labels of \(\mathsf B\) and the translated \(z\)'s have length at most four and three, respectively, and belong to \(V_J\) for (L).
Right multiplication recovers \(x_1\) over \(DV\).
Conjugating back costs two letters, and \(a_1^{-1}\) lies in \(F_{L_J}\) since \(a_1\ne0\) has labels \(s_J^{-1}g\) when using (L).
The same operations on coefficients over \(F_{D_0}\) yield (5), since central multipliers commute with each operation and \(D_0\) is normal.
This argument applies separately to the \(K\)-side.

For the copy on \(D M_I\), two factorizations differ by an element of \(D\cap M_I\subseteq D_0\).
The first coordinate in a product is
\(\bar d^{-1}{}^{dm}(\bar d'^{-1})={}^m(\bar d'^{-1})\bar d^{-1}\),
which gives the inverse of \(\overline{d\,{}^m d'}\) in the required order even for nonabelian \(D/D_0\).
Projection to \(H\) proves injectivity.
The restriction in (6) uses \(D L_I\subseteq D M_I\), automatic from the nesting \(L_I\le M_I\) in both displayed constructions.
For intermediate choices my verification of this restriction assumes the same nesting.
The condition \(gL_Ig^{-1}\le M_I\) alone addresses the conjugated terms.

The first coordinate is trivial exactly for \(d\in D_0\), proving (6).
Conjugation by each support element sends \(D L_I\) into \(D M_I\), since the length increases from six to at most eight or the required generators occur in (L).
On \(d\ell\) the two maps then have first coordinate \(\overline{g d g^{-1}}^{\,-1}\) and the same second coordinate.
Normal trace-preserving embeddings and bounded transforms extend this identity to affiliated operators.
All right-hand labels multiplying the conjugated coefficients in (8) and the translated \(f_z\)'s are fixed by the copy.
Summation after restoring \(v_j\) gives (7), with the same map on \(D\) on both sides.

For positive inputs, the expectation to \(\mathcal N(H)\) restricts bounded elements of each copied subgroup to the subgroup in (6) by Fourier projection.
C1926 therefore gives (9) by its intersection identity and covariance under the two affiliated units \(a,b\).
Only the bounded relative resolvents enter the expectation.
Positivity and invertibility are preserved without any logarithmic assumption.

### The restricted solutions and their logarithms

For any restricted solution, \(W=D_0M_J\) satisfies \(D\cap W=D_0\) by (2).
For the coset in (8), \(k_z=zv_j^{-1}\) lie in \(W\) on distinct right \(D\)-cosets.
The right cutoff \((1+y^*y)^{-1/2}\) in \(\mathcal N(W)\) and the common left cutoff for the \(f_z\) in \(\mathcal N(D)\) justify applying \(E_D\) to bounded products.
Bimodularity removes the left cutoff after expectation and Fourier restriction puts both the Gram entries and the resulting row in \(\mathcal N(D_0)\).
Faithfulness sends each row \(p\) of the kernel projection to a relation \(\sum_z p_z k_z r=0\).
Canceling the right cutoff and separating the cosets gives a zero kernel projection, hence an affiliated matrix inverse over \(D_0\).
This proves (10) even for solutions without positivity.

The kernel of the action of \(D_0\) on itself has finite index \(k\).
The determinant of left multiplication on \(\mathbb C D_0\) over the group ring of the center kills commutators and raises central elements to their \(k\)-th powers.
Each commutator has central \(k\)-th power and hence trivial \(k^2\)-th power.
Local indicability gives torsion-freeness and hence abelianness.
C1930's Vandermonde system applies to the actual finite image on \(D_0\), including the trivial image.
For each of \(J,K,J',K'\) the kernel of the restricted action has finite index and contains \(D_0\) centrally.
These are locally indicable groups, so C1930 (7) applies by the same shortest-relation argument in that kernel and finite coset expansion.
Normality of \(J',K'\) in \(H\) is unnecessary.

After expanding (10), (5) uses the same central coefficients on both sides.
Separating the original \(J,K\)-cosets and then using (7) of C1930 gives the individual rational congruences.
For a rational first input, including \(1\) in the independent coefficient list makes all the other first components vanish by injectivity over \(J'\).
Invertibility of \(a,b\) then makes their common values and second components zero.
Thus the rational solution space injects into a sum of at most \(|E|\) copies of the finite extension \(F/F_0\), and its scalar extension contains the positive solution (9).

Taking a nonzero selfadjoint part of a rational pair gives units \(r,s\), since the congruence forces the two components to vanish together.
For another rational pair \((r',s')\), \(Zr'r^{-1}Z^{-1}=s's^{-1}\).
This verifies the finite-dimensional division algebra identification and the membership of \(R_0r^{-1}\) in its scalar extension.
In C1930's sign argument the involution \(x\mapsto r x^*r^{-1}\) transports to \(y\mapsto s y^*s^{-1}\).
The bounded basis comes from summing conjugates of \(R_0\) over an algebra basis containing the identity and rescaling by the central bound on the multiplication matrices.
Averaging \(E_{D_0}\) over the finite action gives a faithful expectation, so independence of the bounded basis gives an affiliated Gram inverse.
Applying it to the convergent expected columns recovers convergence of the coordinates in measure for the bounded polynomial approximants of the sign.
The sign thus belongs to the represented scalar extension.
The trace pairing is nondegenerate since each nonzero algebra element pairs with its inverse to give the dimension.
The trace bound in C1930 (8) therefore expresses the sign coefficients by a matrix over \(F_0\) applied to a bounded column.
For the preimage \(x\) of the sign, C513 and HS07 give the logarithmic estimates for \(x\) and \(ZxZ^{-1}\).
Both square to the identity, so multiplication by the rational units \(r,s\) gives the estimates for \(R_1,S_1\) and their inverses.
The unitary \(S_1^{-1/2} Z R_1^{1/2}\) gives both required factorizations using square roots, which halve the logarithmic integrals.

For the periodic equation, \(X=2Z\) and \(\alpha(X)=X^{-1}\) give logarithmic determinant zero.
Multiplicativity gives zero for \(\beta^2(X)\beta(X)X\), while the original positive pair makes it similar through \(P^{1/2}\) to eight times a unitary, with logarithmic determinant \(3\log 2\) by C1930's similarity input.
Common left translation preserves \(Z\), and subgroup inclusion preserves spectral laws.
No relation involving \(\beta\) is required of the new positive pairs.
These are partial exclusions within the torsion-free question of A0006.

### Shorter test and examples

When \(J=K=D\), the coset labels relative to \(v\in V\) lie in \(D\cap VV^{-1}\).
Their normal closure is fixed pointwise by the copy, and conjugation intertwines on all of \(D\).
The coefficient comparison includes zero on a coset missing on either side.
Normalization gives a pair over the normal subgroup \(D_0\) on both sides, exactly the finite-action case of C1930.

Bilinearity gives the asserted group law and commutator, and shifting both indices acts by the shift on the second label of \(d_{n,r}\).
Varying the two indices generates the full basis.
Projection through the cyclic and free abelian quotients proves torsion-freeness.
The amalgam normal form gives pairwise intersection \(D\), and a cyclically reduced word of length at least two has powers of unbounded reduced length, so torsion would be conjugate into a factor.
The sign change preserves the bilinear term, fixes \(D\) and commutes with the shift.
The common supports generate \(H\) even by ratios after translation, and each coset pair meets its counterpart in an infinite coset.
The nonconstant norm is at most six.
At height zero the supports of the ratios lie in the embedded free abelian subgroup on \(p,q\), and heights \(1,-1\) separate by cancellation of \(t\) and inversion.
Thus \(V\) projects injectively, while the shift has unbounded finite periods in the first example and infinite basis orbits in the second.

In the product example the permutation gives precisely the two displayed intersections.
Projection to a nontrivial factor proves local indicability for the products.
Even in (L), the differences of labels in the identity \(J\)-coset generate a subgroup containing \(X_1\), since that coset includes the identity and all three generators.
Hence \(M_J\cap D\) contains \(D_1\) with unbounded periods, despite finite individual orbits.
This last example separates the hypotheses for the explicit finite lists.

### Sources and limits

The selected inputs are adequate for these uses.
I checked the corresponding decisions and the independent review scopes in [R1896](Yin_R_A1896_v1.md#finding), [R1892](Yin_R_A1892_v1.md#finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R456](Yin_R_A0456_v1.md#finding), [R354](Yin_R_A0354_v1.md#comparison-of-block-ranks), [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding) and [R1068](Yin_R_A1068_v1.md#finding).
I used the recorded scrutiny of DW13 v3, pp. 22–25, for amalgam normal forms and HS07, author edition, pp. 3–7, for the logarithmic ring with faithful normal tracial state, including the corrections in the source unit.
I checked the applications here without re-auditing those original proofs or the entire earlier dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1932_v1.md#statement) | All quantifiers, both displayed lists, intermediate choices, finite orbits, the periodic consequence, shorter test and examples, with the finite-generation objection above. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1932_v1.md#argument) | Whole argument through (1)–(10), including the nesting used in (6), the sign construction, the examples and the scope of the finite presentation argument. |
| [Finding](#finding) | [C1930](../../claims/Yin_C_A1930_v1.md#decision-reviewed-positive-congruence) | Intersection, right multiplication, finite-action scalar extension, sign construction, periodic contradiction and translated supports. |
| [Finding](#finding) | [C1926](../../claims/Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Covariance and subgroup intersection for positive affiliated units without a moment assumption. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusion, preservation of spectral laws and affiliated inverses, and both cutoff orders. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division rings and positive logarithms over locally indicable subgroups with complex coefficients. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Central coset determinant and torsion-freeness for abelianness of the finite-action subgroup. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Amalgam normal forms and intersections of the factors. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion in an amalgam of torsion-free factors. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Closure under products and sums and logarithmic determinant multiplicativity on the units used here. |
