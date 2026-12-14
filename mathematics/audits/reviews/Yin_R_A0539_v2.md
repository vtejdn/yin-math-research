---
author: Yin
---

# Independent review of the simultaneous selection in the direct-power determinant argument

## Finding

At 2026-12-14T10:16 UTC I independently reviewed for Yin the entire [C591 v2 candidate](../../claims/Yin_C_A0591_v2.md#decision-forest-selection) dated 2026-12-14T10:09 UTC.
The unfiltered Git blob was `88dc501607ac3782d01f1c9b19b9dfd22ccae99a`.
I had identified the [gap in v1](Yin_R_A0539_v1.md#the-missing-normal-subgroup-argument) in a separate agent context and took part in neither proof development nor repair.
After reporting the gap I had received notice that a revision using products of differences was planned.
For this recheck I received the fixed revised candidate and scope, read the revised text and compared the two versions.
I checked the cited [R538 v1 objection](Yin_R_A0538_v1.md#the-missing-implication) and my own [R539 v1 finding](Yin_R_A0539_v1.md#finding) against their common v1 input.
I reused the unchanged independent checks specified below and examined the new selection and every affected implication afresh.
I received no author defense and consulted no other review of v2.

**The revised argument establishes the stated conclusions.**
For a fixed prime the general construction gives a single suitable normal subgroup for each finite list under \(D(G^{b(s)})\), where \(s\) counts the union of the supports.
Under the bounds on all positive powers it gives one subgroup for the whole residue ideal and stable finiteness over every field of that characteristic.
The proof gives the exponent based on the largest individual support under the additional largest-subgroup hypothesis of v2.
This resolves the proof gap without establishing the normal product assertion of v1.

### The list of sets in (7)

The negation of (7) puts the product with \(\bar P\) in the ideal for **every tuple** of choices.
For \(v_i\in K_i\), conjugation and the product and inverse identities express \(1-v_i\) as a finite sum of two-sided multiples of the \(1-u\) with \(u\in D_i\).
In expanding across coordinates, each summand is a two-sided multiple of one of the tested products since the different coordinates and the auxiliary factor commute with each other.
This proves the simultaneous replacement even when several \(D_i\) coincide.
The relevant hypothesis concerns the normal closure of the whole \(D_i\).
Individual elements of that set may generate normal subgroups with quite different properties.

For a closure having an element of infinite order the corresponding factor contributes a weak isomorphism of logarithmic determinant zero.
Every other closure in the list contains a nontrivial finitely generated subgroup \(B_i\) without a quotient of order \(p\).
The map from \(B_i\) to \(\mathfrak a_i/(\mathfrak a_i^2+p\mathfrak a_i)\) given by \(b\mapsto 1-b\) has additive image spanning the vector space, which must therefore vanish.
The left generators of the augmentation ideal then give the integral equations (9).
In the tensor product \(Vy=y\), and the independent coordinates give \(P_0y\ne0\).
The equation \(P_0^2=cP_0\) gives \(h(cI-P_0V)P_0y=0\).
By (8) and \(c\equiv1\bmod p\) the entries of the difference from \(hI\) reduce into the ideal.
The nonzero regular kernel of \(h(cI-P_0V)\) therefore contradicts (3) with \(H=hI\).
The empty tensor gives the same contradiction when there are only infinite-order factors, and taking \(h=y=V=1\) covers the empty list.
In particular \(\bar P\) alone is excluded even in an enlarged auxiliary group satisfying the bound.

### Interpolation, the forest count and the common subgroup

Nonempty coordinate subsets in (10) use injective diagonal maps.
When \(m\ge k\), expanding on \(k\) coordinates leaves only the constant term unaccounted for in the ideal.
The product of the fixed group labels is a unit, so (7) for the empty list forces the augmentation to vanish.
Zero polynomials already satisfy this condition.
Once augmentation is zero, every term of the expansion of \(Z(t)\) uses a variable in a subset of its \(|A||B|\) coordinates and fixed factors in the others.
Equation (10) applies also to the empty subset by the zero coefficient sum.
On \(B\) the two products cancel, and on \(A\) one factor of the second product vanishes.
Thus a nonzero sum on \(A\) forces membership of the product with \(\bar P\) on any assigned distinct coordinates by the coordinate embedding.

There are at most \(2^{s(s-1)/2}\) edge sets on \(s\) vertices.
Rooting each tree at its least vertex and mapping every vertex to its parent, with roots fixed, recovers a forest from a function on \(s\) vertices.
This proves the independent bound \(s^s\), also for isolated vertices.
Both bounds are nondecreasing and at least \(s\) for \(s\ge1\).
Thus the same power \(b(s)\) suffices for augmentation and for the list of forests, since the applications use separate embeddings into powers no larger than \(b(s)\).

For a path \(a_0,\ldots,a_d\) the ordered product of \(a_{j-1}^{-1}a_j\) is \(a_0^{-1}a_d\), so a spanning forest preserves \(K(E)\) even in a nonabelian group.
The empty forest has trivial normal closure.
Each of the \(r\) forests whose normal closure fails the required condition has a nonempty set of differences and (7) applies to their list if \(r>0\).
For a difference occurring on several edges, fix one actual edge of that forest yielding the chosen difference.
Deleting the selected edges hits every listed forest.
If \(K(E_0)\) failed the condition, a spanning forest of \(E_0\) would be listed and would contain a deleted edge.
This proves that \(N=K(E_0)\) is normal, torsion and locally \(p\)-indicable, including \(r=0\).

For each listed polynomial all pairs in its support were available.
Every pair crossing from the chosen \(N\)-coset to the rest must have been deleted, since an undeleted pair has difference in \(N\).
Distinct crossing pairs have disjoint nonempty sets of selecting coordinates, even if labels coincide or an edge was selected several times.
Thus \(|A||B|\le r\), and one coordinate per crossing pair suffices.
Left multiplication of \(a-b\) by \(a^{-1}\) or by \(-b^{-1}\) gives the required orientation.
If the sum on \(A\) were nonzero, interpolation followed by multiplication by the unused selected factors would contradict (11).
This uses only one copy of \(\bar P\).
When \(r=0\) no nonempty crossing is possible and augmentation settles the claim.
The same \(N\) works for all the polynomials, without joining any previously obtained subgroups.

### The radical, compactness and the field quantifiers

The separating maps are chosen on \(F^{-1}F\), which contains every translated label \(a^{-1}t\) used in the compression.
Their finite product is sofic, including the trivial target when no separation is needed.
I rechecked the finite cyclic permutation construction of C587 and the normalized polynomial trace limit of C559 for \(G^{b(s)}\) as first factor.
They give the determinant bound on the required product, with all smaller powers available by subgroup inclusion.
For \(d=|\pi(F^{-1}F)\setminus\{1_Q\}|\) the common projection has trace \(l^{-1}(1-l^{-1})^d>0\) and denominators prime to \(p\).
Conjugation supplies the orthogonal lamp factor at each unwanted image.
Consequently compression of the embedded \(a^{-1}f\), followed by multiplication by \((a,1)\), gives exactly \(\bar P\) times the restriction to \(aS\).
All restrictions use the same \(P\) and are supported in the original \(F\).
Every available edge has difference in \(S\), so normality gives \(N\le S\).
Summing once per coset proves (4).

For fixed \(G,p\) the forbidden generating tuples are determined in \(G\) itself.
Excluding inclusion of any one such tuple is a closed finite-coordinate condition on subsets of \(G\), as are the individual subgroup, conjugation, torsion and containment tests.
The coefficients in a quotient are summed according to a partition determined by finitely many difference bits per residue.
Finite collections of these conditions are realized by (4), or by the trivial subgroup if all involved residues are zero.
In an ultrafilter extending this family the preferred bits on any finite set occur simultaneously, so their assignment satisfies every test.
This gives a single subgroup without any countability assumption.

For \(XY=I_n\) over \(\mathbb F_pG\) the defect \(E=I_n-YX\) is idempotent and has entrywise augmentation zero.
Writing \(A=X_0Y_0\) for integral lifts gives \(A\equiv I_n\bmod p\) and \(Y_0A^{-1}X_0=I_n\) in the finite affiliated matrix algebra.
Thus the entries of \(E\) are residues of analytic zeroes.
Applying (4) simultaneously makes \(I_n-E\) the identity in the quotient.
By the unchanged descent it is injective on columns before the quotient, so \((I_n-E)E=0\) forces \(E=0\).
When \(N_*\) exists, the normal closure of a crossing difference for an \(N_*\)-coset cannot be torsion locally \(p\)-indicable, since it is not contained in \(N_*\).
The singleton form of (7) therefore suffices entry by entry with the same \(N_*\).
For an entry of support size \(k\le t\), at most \(\lfloor t^2/4\rfloor\) coordinates are needed because the augmentation is already zero.
The lower cutoff of one ensures the initial bound \(D(G)\).

In the specialization the equations preserving all originally zero defect coefficients prevent growth of any support, and inverting one coefficient preserves a nonzero defect.
The finite extension from C587 acts faithfully by multiplication matrices over the prime field.
Each block entry is supported inside the corresponding old support, so neither the union size nor the largest entry size increases.
Monotonicity and subgroup restriction justify both stated exponents over arbitrary fields of characteristic \(p\).

### Unchanged inputs and limits

I reused the [analytic checks of v1](Yin_R_A0539_v1.md#the-determinant-computation-and-the-two-evaluations) for the unchanged determinant computation, its inputs, the evaluation map and the rank estimate.
In particular (6) uses precisely the deleted kernel and cokernel, the scalar logarithm \(-j\nu_G(T)\log p\) and the inherited sum traces.
The reduction to (3) uses entrywise kernel subtraction and then integral shears on the normalized pivot.
The \(2^{s-1}\) embeddings in (5) all contain coordinate zero, so each preserves rank and the surviving product has full rank.
The two-term multiplier still works at \(p=2\).

I reused the [descent and rationality checks of v1](Yin_R_A0539_v1.md#the-descent-the-defect-and-finite-support) only for the unchanged arguments.
The descent splits at least one normalized component and preserves total support, and restriction to finitely many coset columns includes all their outputs.
It applies to the selected \(N\) in (4).
An idempotent over the evaluation kernel reduces to zero by the residue assertion and vanishes by repeated squaring in the separated completion.
When \(S\) has no nontrivial eligible normal subgroup, (4) gives \(I_p(G)=0\), and division in C587 at the minimum coefficient valuation excludes any nonzero analytic kernel.
The bordered rank is the pivot size plus the analytic rank.
A group without elements of order \(p\) has no nontrivial eligible subgroup, so for a torsion-free group the comparison applies at every prime divisor of a modulus.
C582 supplies rationality and the full prime powers through its equation (12).

For product compactness I checked [Keh25, Proposition 1.21 and Theorem 1.22, pp. 7–8](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) against the original statements and the maximal-family proof on p. 8.
The factors here are nonempty finite discrete spaces.
This supplies the standard attribution for the compactness argument in v2, which the candidate gives without a source locator.
The other source checks and their proof-inspection limits in [R539 v1](Yin_R_A0539_v1.md#sources-and-limits) remain applicable.
I found no unresolved mathematical dependency.
The proof gives neither stable finiteness from \(D(G)\) alone nor a divergent logarithmic determinant, and this finding does not decide either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0591_v2.md#decision-forest-selection) | The open decision of 2026-12-14T10:09 UTC and its precise inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0591_v2.md#statement) | All conclusions of (1)–(5), both support measures, simultaneous subgroup, idempotents, evaluation and finite support. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0591_v2.md#argument) | Whole proof including (6)–(11), the new simultaneous selection, radical compression, compactness, descent and specialization. |
| [Finding](#finding) | [R539 v1](Yin_R_A0539_v1.md#finding) | Prior gap and independent checks of unchanged arguments at the scopes specified above. |
| [Finding](#finding) | [R538 v1](Yin_R_A0538_v1.md#finding) | Prior normal product objection used as provenance only. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Normalization, both evaluations, division, wreath products, bordered rank and specialization. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Affiliated logarithms, inverses and multiplicativity for the compressed map. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusion, ranks and spectral measures for all coordinate embeddings. |
| [Finding](#finding) | [C434](../../claims/Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism) | Infinite-order differences with logarithmic determinant zero. |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product of the required direct power with the sofic auxiliary group. |
| [Finding](#finding) | [C582](../../claims/Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | Finite-support rationality and comparison modulo a composite integer. |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#an-integral-test-confined-to-a-kernel) | Off-diagonal power precedent and the unchanged algebraic-rank use within C582. |
| [Finding](#finding) | [C580](../../claims/Yin_C_A0580_v1.md#statement) | Definition of the sofic radical. |
| [Finding](#finding) | [Milne](../../literature/pdf/Mil96--v4.03.pdf#page=85) | II, Lemma 2.6, augmentation calculation checked in v1. |
| [Finding](#finding) | [Cochran–Harvey](../../literature/pdf/CH08.pdf#page=13) | Proposition 4.11 and its remark, attribution of the descent as checked in v1. |
| [Finding](#finding) | [Keh25](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Proposition 1.21 and Theorem 1.22 for arbitrary products of two-point compact spaces. |
