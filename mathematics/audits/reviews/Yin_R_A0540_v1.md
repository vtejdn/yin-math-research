---
author: Yin
---

# Independent review of character tests for rational evaluation at a prime

## Finding

At 2026-12-14T10:42 UTC I independently reviewed for Yin the entire [C592 v1 candidate](../../claims/Yin_C_A0592_v1.md#decision-character-tests) dated 2026-12-14T10:38 UTC.
Its unfiltered Git blob was `074c47b0656ba33e5bb8099e801f13a8068c807d`.
I worked in a separate agent context and took no part in developing the argument.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the project arguments and the source evidence before consulting the supporting project reviews and R508 as a format example.

**The proof establishes the full statement at its stated scope.**
The single-group test (2) requires \(D(L)\) and the stated hypotheses on \(F,H\).
The character and support assertions use the bounds on all positive powers of \(G\) and the finite conjugacy hypothesis.
The additional restriction excluding two independent Prüfer groups suffices for injectivity.
The proof leaves general injectivity beyond these hypotheses and the lower bounds of A0006 open.

### The single-group comparison

In an entry of \(H-T\) the sum of coefficients in each \(F\)-coset is divisible by \(p\).
Subtracting this sum at one representative leaves integral multiples of the scalar differences on the left.
In expanding \(K^d\), a difference commutes with \(H^{-1}\) in the affiliated algebra and crossing a group label merely conjugates its index within \(F\).
After collecting the differences, one index \(z\) occurs at least \(\operatorname{ord}(z)\) times in each term lacking an explicit factor \(p\).
The factors commute in \(\mathbb Z F\), and \((1-z)^{\operatorname{ord}(z)}\) vanishes modulo \(p\).
Thus division by \(p\) leaves only integral matrix factors and copies of \(H^{-1}\), including for \(F=\{1\}\).

The upper right inverse block of the product pivot is \(A_1^{-1}C_1B_2A_2^{-1}\).
The diagonal pivots and their inverses belong to the logarithmic ring, since the bounded weak isomorphisms have finite logarithm.
The inverse shears also belong to this ring, and conjugation by a diagonal sign change combined with multiplicativity gives determinant one.
The summed logarithm of each new pivot is therefore zero.
This construction of \(V=BA^{-1}C\) needs no modular invertibility of \(H\).
For a nonzero kernel projection \(e\) of \(T\), the equality \(K^de=e\) gives \(BA^{-1}Ce=p^{-1}e\).
Hence \(A^{-1}Ce\ne0\) is killed by \(A-pCB\), contradicting C591 v2 (2) with the integral lift \(A\).

For general \(X\) the normalized integral border after the two shears has blocks \(A,(I-A)C,B(A-I),BC-B(A-I)C\) in row order.
Its reduction is the reduction of \(\operatorname{diag}(I,H)\), which commutes with \(F\) and has zero logarithm.
Removing the shears and eliminating the invertible pivot gives the asserted affiliated inverse.
For central \(e\) the entrywise lifts from \(I_{F,e}\) can be subtracted without changing the action on any column \(v=ev\), since every affiliated entry commutes with \(e\).
This proves the required exclusion on that summand without assuming a determinant bound for \(L/F\).

### Division and restriction

The monic relations give free bases over \(\mathbb Z_p\) and at each extension \(O_j\subset O_{j+1}\) for \(j\ge1\) by substitution of \(U^p\) for \(T\).
These inclusions and the scalar inclusion at \(j=0\) remain injective modulo every \(p^a\).
For \(j\ge1\) the defining polynomial reduces to \((T-1)^{d_j}\) in characteristic \(p\).
After substituting \(1-X\), the constant term is \(p\), so \(\varpi_j^{d_j}\) equals \(p\) times a unit by completeness and \(\varpi_j^{d_j}\in pO_j\).
Multiplication by \(\varpi_j\) is injective since \(\varpi_j\) divides \(p\) and \(O_j\) is free over \(\mathbb Z_p\).
This also gives the claimed divisibility and separation for \(p=2,j=1\).

The projection uses the inverse character, giving the factor \(\chi(z)\) for multiplication by \(z\), exactly as in the coefficient sum (3).
In a coset of \(BC\), the polynomial in the chosen generator has value divisible by \(p\) at one.
Its difference from that value is divisible by \(1-T\) over the integers.
The same division of \(p\) follows on the character component by subtracting the defining polynomial from \(p\).
Both polynomial identities hold also at the complex root, where \(1-T\) is nonzero.
Thus multiplying the proposed new expression by \(\delta\) recovers both the old coefficients (3) and the old analytic value on \(e_\chi\).
For \(j=0\) this uses the collected coset sums and \(\delta=p\).
After fewer than \(ad_j\) divisions the first nonzero reduction is reached, and each coset originally zero modulo \(p^a\) still vanishes in this reduction.

Every finite conjugacy orbit gives a homomorphism to a finite permutation group, so \(S\) centralizes all its points.
This makes \(N\) abelian, and finitely many full \(G\)-orbits in \(N\) generate a finite subgroup normal in \(G\).
Each nontrivial finitely generated subgroup of \(N\) is finite abelian of \(p\)-power order and has a quotient of order \(p\).
Thus \(N\) itself is among the normal subgroups in the finiteness special case.
Conversely the finite conjugacy hypothesis puts each normal torsion locally \(p\)-indicable subgroup in \(S\) inside \(N\), by testing cyclic subgroups of prime order.

For (4) the choice of \(F_0\) captures every contributing element of \(N\) after translation by \(t^{-1}\), and also every difference in \(N\) between two support labels.
The identity diagonal entry of the finite-index representation restricts coefficients to \(H_0\) at every precision.
The represented pivot still has its modular inverse, and affiliated inversion gives the same entry of the zero analytic value.
The division bound therefore allows representatives from the original support in \(H_0\), pairwise distinct modulo \(N\).
The subsequent common left translation preserves those differences and the vanishing on the central projection.

### Interpolation and exclusion

The finite product of separating maps and the finite cyclic wreath construction apply also to the trivial target.
The commuting lamp factors give a nonzero projection integral at \(p\), and the translated average meets its complement for each unwanted site.
The subgroup \(H_0\times G^r\) inherits the bound from \(G^{r+1}\), and the normalized permutation trace test of C559 adds the sofic factor \(J\).
The projection \(e\) is central because \(F_0\) is central in coordinate zero and normal in the other copies.
Every diagonal embedding is injective on its first coordinate and sends \(F_0\) into \(F\).
The auxiliary image of \(F_0\) is trivial and the averaged copies contribute one, so \(e\iota_U(e_\chi)=e\).
Consequently the compressed residues belong to the same ideal for every subset \(U\).
The subset sum for a surviving label \(s\) contributes the factor \(\prod_i(s^{(i)}-g_i^{(i)})\).
Each unwanted \(s=g_i\) is killed and the coefficient at the identity is a unit, giving (5).

Each \(K_i\) lies in \(S\) and contains a label outside \(N\), so it fails at least one of torsion and local \(p\)-indicability.
The two-sided expansions of replacement differences commute across coordinates and descend to \(L/F\).
The infinite-order choices have zero logarithm and full support by the circle integral, and commute with \(F\) by the finite conjugacy argument.
For each remaining \(B_i\) the map \(b\mapsto 1-b\) onto \(\mathfrak a_i/(\mathfrak a_i^2+p\mathfrak a_i)\) has zero image since \(B_i\) has no quotient of order \(p\).
Expanding in left generators gives the exact integral relation of C591 v2 (9).
Such a \(B_i\) cannot lie in \(F_0\), so at least one entry of \(e_{\rm triv}y_i\) is a difference of nonzero averages on disjoint cosets.
Independent coordinates give \(eP_0y\ne0\).
The identity \(P_0^2=cP_0\) and \(Vy=y\) make \(T\) kill that column, while the replacement differences and \(c\equiv1\bmod p\) put \(q_F(T-hI)\) in the ideal entrywise.
This contradicts the central projection test also when \(r=0\), in which case the column is \(eP_0\).

### Recovery of coefficients and injectivity

The divisible group \(C_{p^\infty}\) allows extension from every subgroup of the abelian groups used here.
In particular characters separate points of \(A\).
At a nonidentity element the evaluation map on \(\widehat A\) has equal fibres over a nontrivial cyclic image, whose sum vanishes by grouping into \(C_p\)-cosets.
At the identity the sum is \(p^d\).
Using precision \(a+d\) in a common \(O_j\) therefore permits cancellation down to precision \(a\) by freeness, proving (6).
Monic division gives a multiplier of degree below \(p^{j-1}\), so every coefficient repeats on the full \(C_p\)-coset, also outside the finite cyclic group where all values vanish.
Passing through all precisions gives exact constancy of \(b_l\) on these cosets.
If \(b\) is constant on \(C_{p^l}\)-cosets, the \(p^l\) roots of \(w^{p^l}\) give \(b_l(w^{p^l})=p^l b(w)\).
Cancellation in \(\mathbb Z_p\) gives constancy on \(C_{p^{l+1}}\)-cosets.
Thus \(b\) is constant everywhere and must vanish by finite support at each precision.

To pass to \(M\), the separating finite product can depend on the precision and its image is finite abelian of \(p\)-power order.
For the further descent, all finite quotients kill \(U\), and the intersection of each nonempty descending chain preserves (4) by character extension and simultaneous exclusion of the finitely many unwanted labels at each precision.
Zorn's lemma applied in reverse inclusion gives a minimal \(V\).
The argument on its finite residual gives vanishing of every fibre sum there and hence (4) by grouping at fixed precision.
Minimality forces the residual to be \(V\), so \(V/V^p\) must vanish since every nonzero vector space over \(\mathbb F_p\) admits a nonzero linear functional.
The other prime powers act bijectively and hence \(V=U\).
In a finite noncyclic subgroup of \(U\), a kernel of size at most \(p\) for the \(p\)-power map would bound the order of the subgroup by its exponent.
Two independent elements of order \(p\) therefore exist and successive roots give two Prüfer groups with disjoint nontrivial elements, as an intersection would already identify their order-\(p\) subgroups.

For either \(W\) the nonzero term at the chosen origin forces a second term in each character kernel by extension from \(D\).
This excludes cyclic \(D\) and covers \(\widehat D\) by annihilators of index at least \(p\).
Even \(p\) such subgroups fall short because they share the identity, proving the bound \(p+2\).
Division by the minimum coefficient valuation in C587 now rules out every nonzero kernel element in the indicated locally cyclic cases.
Affiliated elimination gives bordered rank \(n+\operatorname{rk}_G(\theta_G(BA^{-1}C))>n\) when the completed value has nonzero reduction.
The rationality input of C582 uses \(D(G)\) alone, and applying its denominator argument also to \((BA^{-1}C-BFC)/m\) for a lift \(F\) of the inverse modulo \(m\) gives the full congruence, including prime powers.

### Sources and limits

I checked the cited project arguments and compared their uses with the independent findings linked below.
I read HS07, author edition pp. 3–7, including the fraction and multiplicativity arguments with the corrections recorded in the source unit.
The determinant there is used on units of the logarithmic ring, where the kernel is zero, with the normalized logarithm multiplied by the matrix size.
I checked Hungerford's Lemma IV.3.9 and its proof on pp. 195–196, and the [statement of Zorn's lemma on p. 13](../../literature/pdf/Hun74.pdf#page=39).
I also checked the augmentation identification in [Milne, II, Lemma 2.6, pp. 76–77](../../literature/pdf/Mil96--v4.03.pdf#page=85), as cited in C591 v2.
Replacing \(b-1\) by its negative preserves surjectivity after reduction modulo \(p\).
I accept these inputs at the indicated scopes and use the recorded circle formula without a new proof audit of its analytic foundations.
I found no outstanding source or applicability issue for these uses.
This review covers neither novelty nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0592_v1.md#decision-character-tests) | The open decision of 2026-12-14T10:38 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0592_v1.md#statement) | All hypotheses and conclusions, including (1), the assertions for \(M,U\), the support bound, injectivity, the prime and composite comparisons and the separate test (2). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0592_v1.md#argument) | Whole proof of (1)–(6), the central projection test, finite-index restriction, division, interpolation, character extension, descent and boundary cases. |
| [Finding](#finding) | [C591 v2](../../claims/Yin_C_A0591_v2.md#decision-reviewed-forest-selection) | Single-group inequality (2), normalized border, infinite-order differences, (9) and the sofic projection as in [R538 v2](Yin_R_A0538_v2.md#finding) and [R539 v2](Yin_R_A0539_v2.md#finding). |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation, block operations, normalization, (6), the finite cyclic permutation construction and bordered rank as in [R533](Yin_R_A0533_v1.md#finding). |
| [Finding](#finding) | [C582](../../claims/Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | Finite-index representation, rational coefficient recovery under \(D(G)\) and passage from (3) to (5) as in [R527](Yin_R_A0527_v1.md#finding). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right coset copies preserve affiliated inverses, ranks and spectral laws as in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product with a sofic group by fixed polynomial tests as in [R503](Yin_R_A0503_v1.md#finding) and [R504](Yin_R_A0504_v1.md#finding). |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 for inverse logarithms, the ring and multiplicativity. |
| [Finding](#finding) | [Hun74](../literature/Hun74/Yin_U003.md#proof-audit) | IV.3.9 for extension of characters with divisible target across abelian subgroup inclusions. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | One-variable Mahler measure for \(1-t\) used through C591 v2. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, sum trace and limits of the conditional result. |
