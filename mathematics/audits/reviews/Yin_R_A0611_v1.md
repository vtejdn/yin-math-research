---
author: Yin
---

# Independent review of the ranks from the augmentation filtration

## Finding

At 2026-12-15T17:38 UTC a separate agent for Yin independently checked the full [statement](../../claims/Yin_C_A0660_v1.md#statement) and [argument](../../claims/Yin_C_A0660_v1.md#argument) of C660 v1, Git blob `93d5cecbdd901c15bd22f020b4387ade2516682f`.
I had no part in development and worked in isolation from the researchers' discussions, drafts, strategies and defenses.
I used the fixed claim, the [A0008 v2 contract](../../tasks/Yin_T_A0008_v2.md#contract) for scope, applicable rules, the relevant passages of C650 and C651 and the original sources.
I formed my findings before consulting [R601](Yin_R_A0601_v1.md#finding) and [R602](Yin_R_A0602_v1.md#finding).
Removing the later decisions from the two upstream claims and restoring the initial selectors in memory reproduced the Git blob identifiers in those reviews.
I reuse R601 for the compactness argument of C650 and checked the comparison with C651 at the scope of R602.

All four assertions hold for the stated fields and groups, including the continuous version with continuous finite quotients.
For each \(\delta>0\) one can fix \(0<z<\min(1,\delta)\) once for all powers of \(\mathbb Z\).
The generator difference has rank exactly \(z\) on every diagonal, so the freedom to choose an arbitrarily small positive value lies in the initial choice of family.
This limits the indicated operations on that family and leaves open the unrestricted matrix tests of C651 and both characterization questions in A0008.
This review covers no Task completion decision.

### The finite ranks

For a nontrivial finite \(p\)-group \(B\), the class equation gives a central element \(c\) of order \(p\) after taking a power.
If \(J_B^n\) maps to zero on quotienting by \(\langle c\rangle\), then \(J_B^{np}\subseteq (c-1)^p kB=0\) by the coset description of the kernel and centrality.
Thus induction from the trivial group yields a finite filtration.
An adapted change of basis and its inverse send weight \(w\) only to weights at least \(w\), so both transformed matrices have entries in \(k[[t]]\).
This proves choice independence in (5).

At each nonzero stage of elimination the pivot of least order divides every entry.
The successive differences of the ordinary ranks modulo \(t^m\) count the exponents \(v_i<m\), starting with rank zero at \(m=0\).
For \(0<z<1\), the weights \(m(1-z)^2z^{m-1}\) sum to one, and summing the normalized contributions \((m-v_i)_+/(m|B|)\) gives \(z^{v_i}/|B|\).
Each truncation is a unital representation on a space of dimension \(m|B|\), so the normalized ranks obey all the rectangular Sylvester axioms, including the lower bound for triangular blocks.
Reduction modulo \(t\) repeats the augmentation on the graded pieces, while inverting \(t\) recovers the original regular action up to conjugacy.
For an idempotent, lift bases of the two complementary images modulo \(t\) and apply the corresponding projections over \(k[[t]]\).
The resulting vectors form a basis because their determinant has nonzero constant term.
Hence all nonzero invariant factors are units.
Entries in \(J_B^a\) give matrices divisible by \(t^a\), proving (3) also at both endpoints.

### Products and the comparison

The two summands of the product augmentation ideal commute as ideals, and (7) spans exactly the tensor basis vectors of total weight at least \(a\).
Thus (5) respects the external product up to permutations, and tensoring the two reductions gives all pairwise sums of the finite exponents with denominator \(|B||C|\).

For any \(\phi:B\to C\), the diagonal of \(B\) respects total weight, and multiplication in \(kC\) sends \(J_C^i\otimes J_C^j\) into \(J_C^{i+j}\).
The linear extension of \(b\mapsto\phi(b)^{-1}\) reverses products and still preserves every augmentation power.
Consequently the graph permutation and its inverse both respect the filtration, so they give inverse matrices over \(k[[t]]\) after the change in (5).
On each basis vector the intertwining identity follows from \(\phi(xb)=\phi(x)\phi(b)\).
It applies on every input and output copy of a rectangular matrix, giving the graph image the rank of \(X\boxtimes 1\).

In decreasing \(B\)-weight the regular action of \(b\) has identity on each graded piece since \(b-1\in J_B\).
Grouping all source and target copies by their \(B\)-basis vector therefore puts \(|B|\) copies of the filtered matrix of \(\phi X\) on the diagonal.
For an upper block triangular map the projection of the image onto the last output block equals the last diagonal image, and the kernel of this projection on the image contains the preceding triangular image.
Induction gives the required sum bound even for rectangular blocks.
This works over the fraction field and over \(k\) after each truncation, so division by \(|B||C|\) with the appropriate truncation factor proves the comparison for all \(z\).
No splitting of the image is required.

### Arbitrary quotients and the series

Intersections of finitely many quotient kernels give common refinements, with open kernels in the continuous case.
Thus for each \(z\) the projected ranks increase along one directed system and are bounded by the smaller matrix dimension \(N\).
All finite rank inequalities pass to the common limit, and a single nonzero projection forces strict positivity for \(z>0\).
Finite \(p\)-quotients extend uniquely to the pro-\(p\) completion and are recovered by restriction to the dense image, giving the same inverse system.
Factoring each target projection through the finite image of the source gives compatible components and the rank comparison.
A left inverse supplies the reverse inequality for split injections.
Product quotients are cofinal because the two restricted images in any finite quotient commute and generate it.
This proves the product formula, including consistency on adjoining unit coordinates and invariance under permutations.

The closures of all tails of the net of coefficient vectors in the product of the intervals \([0,N]\) have the finite intersection property by directedness.
At a cluster point the partial coefficient sums remain bounded by \(N\).
For \(0\le z<1\) the contribution from degrees at least \(l\ge1\) is bounded by \(Nz^l\) uniformly on the system and at the cluster point.
The resulting series therefore has the prescribed value there.
If two expansions first differed at degree \(d\), their difference divided by \(z^d\) would have a nonzero limit as \(z\downarrow0\), contradicting equality on \((0,1)\).
At \(1\), nonnegativity gives \(\sum_d c_d=\sup_{0\le z<1}r_{G,z}(X)\), which equals \(\sup_B r_{B,1}(X_B)\) by exchanging the two suprema and evaluating the finite polynomials.
This avoids assuming monotonicity of the individual coefficients.

### Pullback and matrix tests

Separating all pairs in a finite support detects its nonzero linear combinations, while an element killed by all finite \(p\)-quotients has its difference from \(1\) in the kernel.
For a finite subgroup separated in one quotient, every refinement restricts to copies of its regular module indexed by right cosets, giving the claimed idempotent normalization.
The degree bound passes through projections, including for groups without residual separation.

For finitely generated \(G\), the finite word expansion modulo \(J^{a+1}\) over the prime field makes \(1+J/J^{a+1}\) a finite group of \(p\)-power order.
Extension of scalars preserves this algebra quotient since the differences \(g-1\) span the augmentation ideal and their products span its powers.
Let \(B\) be the image of \(G\) in this finite group.
The quotient map to \(kG/J_G^{a+1}\) factors through \(kB\), so an entry of exact order \(a\) retains this order in \(kB\).
Acting on \(1\) exhibits a coefficient of order \(a\) in (5), forcing a least exponent \(a\) and a positive lower bound \(z^a/|B|\) for \(z>0\).
Together with (3), or the size bound for \(a=0\), this gives precisely the first nonzero degree.
Membership in every power gives zero on every projection, covering the zero matrix as well.
For \(C_q\) the filtered action of \(g-1\) is \(t\) times a nilpotent shift of length \(q\).
Its \(a\)-th power has \((q-a)_+\) surviving columns, each carrying \(t^a\), including the identity at \(a=0\).
Taking unbounded \(p\)-powers gives the infinite cyclic formula, and a basis extension splits each elementary abelian injection.

Block sums average the normalized ranks, and tensoring such sums or composing the substitutions gives blocks of group homomorphisms up to conjugacy.
The upper bound by the initial rank is closed under pointwise limits.
In (8) the positive degree terms contribute at most \(z(d-c_0)\), and nonnegativity gives the reverse bound by \(c_0\).
These estimates apply separately to every error matrix and every difference, with no uniformity assumption on the sizes.
For a nonidentity element surviving with order \(s\) in a finite quotient the ordinary normalized rank of its regular difference is \(1-1/s\) by the orbit decomposition, at least \(1/2\) in all refinements.
Thus the unrestricted tests can have genuine ordinary separation.

### Source scope

I checked the cited statements and their applicability in the originals, without a full review of the external proofs or a priority search.
The nilpotence and diagonal reduction arguments prove locally the cases of the results from Webb and Hungerford used here.
In the latter case each nonzero ideal of \(k[[t]]\) is generated by an element of least order, and the zero matrix needs no reduction.
The truncated polynomial classification concerns one algebra at a time.
For the endpoint, a descending normal chain with trivial intersection is cofinal by compactness of the complement of any open normal subgroup.
In Jaikin-Zapirain's setting the comparison applies to the indicated scalar extension \(K\otimes_R R[[G]]\) through its finite quotient matrices in characteristic \(p\).
Jaikin-Zapirain and Souza use \(\mathbb F_p\), and their inner rank conclusion further requires a finitely generated torsion-free pro-\(p\) group with an open free-by-\(\mathbb Z_p\) subgroup.
These comparisons supply no premise for the interpolation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C660 v1 statement](../../claims/Yin_C_A0660_v1.md#statement) | All four assertions, field and group hypotheses, continuous scope, endpoints, faithfulness and choice of the parameter. |
| [Finding](#finding) | [C660 v1 argument](../../claims/Yin_C_A0660_v1.md#argument) | Whole proof, including (1)–(8), arbitrary rectangular matrices, directed limits, exact order and the restriction on matrix tests. |
| [Finding](#finding) | [C650 v1 statement](../../claims/Yin_C_A0650_v1.md#statement) | Sylvester axioms, external products, symmetry and consistency. |
| [Finding](#finding) | [C650 v1 compactness](../../claims/Yin_C_A0650_v1.md#choice-and-compactness) | Cluster point of coefficient vectors by the finite intersection property for all directed tails. |
| [Finding](#finding) | [R601](Yin_R_A0601_v1.md#finding) | Unchanged compactness argument, including its foundational use of Zorn's lemma. |
| [Finding](#finding) | [C651 v1 statement](../../claims/Yin_C_A0651_v1.md#statement) | Comparison with arbitrary approximate representations and the diagonal operations in its argument. |
| [Finding](#finding) | [R602](Yin_R_A0602_v1.md#finding) | Unchanged scope of the approximate tests and the projective diagonal construction for comparison. |
| [Finding](#finding) | [Hungerford, p. 13](../../literature/pdf/Hun74.pdf#page=39) | Zorn's lemma for the compactness input of C650. |
| [Finding](#finding) | [Webb, Proposition 6.3.3(3)](../../literature/pdf/Web16--author.pdf#page=99) | Author text of 23 February 2016, p. 92, nilpotence of the augmentation ideal of a finite p-group in characteristic p. |
| [Finding](#finding) | [Hungerford, VII, Proposition 2.11](../../literature/pdf/Hun74.pdf#page=365) | Page 339, Smith normal form and uniqueness of the invariant factor ideals for rectangular matrices of positive rank over a principal ideal domain. |
| [Finding](#finding) | [Jaikin-Zapirain and López-Álvarez, Section 2.1](../../literature/pdf/JL20--arxiv-v1.pdf#page=9) | arXiv:2012.15844v1, p. 9, shorter cyclic modules and the classification in Proposition 2.2. |
| [Finding](#finding) | [Jaikin-Zapirain, Proposition 11.2](../../literature/pdf/JZ19b--author.pdf#page=42) | Author manuscript, pp. 41–42, coefficient hypotheses and chain independence in characteristic p. |
| [Finding](#finding) | [Jaikin-Zapirain and Souza, Example 2.5](../../literature/pdf/JZS26--published.pdf#page=9) | Published p. 461, the normalized rank over the prime field along an open normal chain. |
| [Finding](#finding) | [Jaikin-Zapirain and Souza, Theorem 1.1](../../literature/pdf/JZS26--published.pdf#page=2) | Published p. 454, additional hypotheses for equality with inner rank. |
