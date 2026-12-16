---
author: Yin
---

# One diffuse group with arbitrarily small regular rank fractions for every prime

On 16 December 2026 UTC I investigated [the distinction between the two evaluation tests in A0008](../tasks/Yin_T_A0008_v2.md#original-question) and the [characteristic dependence in S46](../strategies/Yin_S_A0046.md#question-and-criterion).
The two shift constructions in [Mghirbi and Douglas, Lemma 8.1](../literature/pdf/MD26b.pdf#page=21) and [C579](Yin_C_A0579_v1.md#the-sparse-marking) first use functions on a half-line to realize elements as commutators.
We need control of stable finiteness through the whole embedding.
A finite cyclic permutation of factors suffices for the first step if the diagonal embedding is corrected on the free abelianization and the remaining torsion is killed by repetition.
This also gives control of which finite products must be tested.

## Statement

There is a single two-generated diffuse group \(P\) such that over **every** field all its finite direct powers have group algebras with no zero divisors and only trivial units.
For every integer \(m>1\) and every \(\epsilon>0\) there is a square integral group-ring matrix \(S\) of some size \(d\) over \(P\) such that
\[
             S\equiv I_d\bmod m,\qquad
                   0<\operatorname{rk}_P S<\epsilon d.               \tag{1}
\]
Here ranks use left convolution and the group trace summed on matrix diagonals.
Thus for every integer \(m>1\), every noninteger rational \(a/m\) in this form occurs as an eigenvalue of an integral selfadjoint matrix, with normalized spectral mass arbitrarily close to one.
The group fails \(\mathrm{EF}_p\) at every prime and fails \(D\).
For a unital coefficient ring \(R\), stable finiteness of \(R[P^j]\) for all finite \(j\ge1\) is equivalent to stable finiteness of
\[
                           R[G_{p_1}\times\cdots\times G_{p_s}]       \tag{2}
\]
for every finite list of primes, allowing repetitions, where \(G_p\) are the [bases of C743](Yin_C_A0743_v1.md#the-base-matrix).
No assumption on the actual stable finiteness of (2) is made.
For any prescribed finite nonempty set of primes one can instead obtain (1) for every \(m>1\) whose prime factors belong to the set, with a two-generated **finitely presented** diffuse group and just the finite products from those primes in (2).

The following embedding result is used.
For every countable group \(K\) there is a two-generated group \(J\) containing \(K\) such that, for every unital \(R\),
\[
  \big(\forall j\ge1,\ R[J^j]\text{ stably finite}\big)
  \quad\Longleftrightarrow\quad
  \big(\forall j\ge1,\ R[K^j]\text{ stably finite}\big).          \tag{3}
\]
The same equivalence holds for \(D^\infty\), and \(J\) is hyperlinear exactly when \(K\) is.
Torsion-freeness, diffuseness, and left orderability each pass to \(J\).
Finite presentation can also be retained if \(K\) is finitely presented.
The construction for finitely generated \(K\) preserves the property that all finite powers have integral complex regular ranks.
This last conclusion also holds for a countable restricted direct product of finitely generated groups, with the integrality assumption on every finite mixed product allowing repetitions.
In the general countable case it holds under the additional assumption \(D^\infty(K)\).
These comparisons concern the actual trace and all rectangular matrices for [A0001](../tasks/Yin_T_A0001_v1.md#original-question), and the approximation notion of [A0007](../tasks/Yin_T_A0007_v4.md#upgraded-question).

## A finite cyclic action and two commutators

For a group \(H\) and integer \(l\ge1\) let
\[
                  V_l(H)=H^{\mathbb Z/l}\rtimes\langle b\rangle ,
       \qquad  (b f b^{-1})(i)=f(i-1),\qquad \langle b\rangle=\mathbb Z .
\]
The action is periodic but the acting generator has infinite order.
Suppose \(H\) is finitely generated.
Given any finite set \(F\subset H\) we construct an embedding into some \(V_l(H)\) carrying all of \(H\) into its commutator subgroup and every \(g\in F\) to a product of two commutators.

Use the decomposition \(H_{\rm ab}=\mathbb Z^r\oplus T\) with \(T\) finite.
Let \(n_i:H\to\mathbb Z\) be the free coordinates and choose lifts \(x_i\) of the standard free basis with torsion coordinate zero.
Use the homomorphism
\[
                 g\longmapsto
                    (g,x_1^{-n_1(g)},\ldots,x_r^{-n_r(g)})
\]
into a direct product of \(r+1\) copies.
Repeat the list \(|T|\) times and allow additional identity coordinates.
This embeds \(H\) and makes the sum of its coordinate classes zero in \(H_{\rm ab}\).
In particular, writing its coordinates \(z_0,\ldots,z_{l-1}\), the descending product \(z_{l-1}\cdots z_0\) lies in \(H'\).
Additional positions will be appended at the high end.

For any tuple \(y\) with descending product one there is \(f\) with \(y=[f,b]\), using \([f,b]=f b f^{-1}b^{-1}\).
Indeed \(y_i=f_i f_{i-1}^{-1}\) is solved successively starting with \(f_{-1}=1\), and the final value is \(1\) by the product condition.
For an arbitrary tuple with descending product in \(H'\), divide out that product in the last position on the left to get such a \(y\).
The removed entry is itself a product of commutators, proving the commutator subgroup assertion.

For the specified finite set choose enough additional positions for each of the finitely many descending products to be written as a product of individual commutators in \(H\), one per new position, padding by identities.
In these new positions place a tuple \(c\) of individual commutators whose **inverses** multiply in descending order to the inverse of the original product.
Use identity entries elsewhere.
Then \(c\) is one commutator in the direct product and \(c^{-1}z\) has descending product one, so \(z=c[f,b]\).
This proves the two-commutator assertion with a common embedding on \(H\).

## From countably many elements to one sparse function

We use genuine embeddings of \(K\) in the following groups \(Q\), with image in \(Q'\).

* For finitely generated \(K\), use one \(V_l(K)\) as above.
* For \(K\) a countable restricted direct product of finitely generated \(K_i\), use the restricted product of \(V_{l_i}(K_i)\).
  Each element has finite support, so concatenation of the finitely many commutator expressions suffices.
* For arbitrary countable \(K\), exhaust it by finite sets \(F_n\), increasing, and take \(H_n=\langle F_n\rangle\).
  Use \(V_{l_n}(H_n)\) for \(F_n\) as in the preceding section.
  Take the group of sequences in these groups modulo the subgroup of sequences eventually equal to the identity.
  Map \(g\in K\) to the class of its prescribed images for \(n\) large with initial entries chosen to be the identity.
  Every multiplication identity holds eventually, and every nonidentity element is nonidentity eventually.
  For each \(g\) choose sequences of the four witnesses to the two commutators for \(n\) with \(g\in F_n\), filling the initial terms by identities.
  Thus the embedding takes values in the derived group of the countable subgroup \(Q\) generated by the embedded elements and these witnesses.
  A nonuniform number of commutators for fixed \(g\) would not justify this step.

In every case \(Q\) locally embeds into finite products of \(V_l(H)\)'s with \(H\le K\).
Here local embedding means that each finite set with its internal multiplications and identity admits an injective partial homomorphism to a member of the class.
For the third case choose representatives for the finitely many elements.
A single tail retains the multiplications.
Each pair of distinct chosen elements differs somewhere in that tail, so finitely many coordinates there together separate every pair.
In the other two cases restrict to the finitely many factors used.

For the sparse construction, enumerate \(Q\) with repetitions as \(u_1,u_2,\ldots\), every element occurring at least twice.
Use the unrestricted shift \(Q^{\mathbb Z}\rtimes\langle t\rangle\) with the same convention as above.
Take \(f(2^i)=u_i\) and all other entries the identity.
Put \(J=\langle f,t\rangle\).
For distinct indices \(i,j\), the functions \(t^{-2^i} f t^{2^i}\) and \(t^{-2^j} f t^{2^j}\) have no common possible support outside zero.
Indeed the smaller of two distinct powers of two is determined by the two-adic valuation of their difference.
Their commutator puts \([u_i,u_j]\) at zero alone.
Thus \(J\) contains \(Q'\) at zero, including the desired copy of \(K\).
The use of a sparse support is the [second shift argument of C579](Yin_C_A0579_v1.md#the-sparse-marking).

We need the following further fact.
The group \(J\) locally embeds into the groups \(V_m(Q)\).
Indeed any fixed finite list of words has a common bound \(L\) on their lengths, after including the tests of multiplications and distinctness by words for their differences.
Exclude nonzero total shifts first, since the acting group is infinite cyclic in both constructions.
With zero total shift, a coordinate value depends only on the original positions within distance \(L\).
For each nonidentity word with zero shift, keep a coordinate witnessing this.
Truncate the sparse list at an index beyond all the witness windows with the next gap larger than \(2L\).
Repeat the resulting finite pattern periodically, with a gap larger than \(2L\) across the join.
Each window of radius \(L\) is now empty or a translate of a window in the original sequence.
Thus identities persist and the selected witnesses persist, giving the partial embedding.
A finite table in \(V_m(Q)\) in turn uses only a finite table of \(Q\), since the cyclic set of coordinates is finite.
This gives a local embedding into groups
\[
              V_m\left(\prod_{\nu=1}^s V_{l_\nu}(H_\nu)\right),
                             \qquad H_\nu\le K .                   \tag{4}
\]

## Finite presentation

When \(Q=V_l(K)\) is finitely generated use instead the finite cyclic marking of [C589](Yin_C_A0589_v1.md#a-finite-cyclic-set-of-coordinates).
Take a list of nonidentity generators of \(Q\), of length \(u\ge1\).
Repeat it twice on \(2u\) distinct cyclic positions with all nonzero ordered differences distinct as there.
Here \(Q\) always contains a shift.
Take identity elsewhere, with infinite cyclic shift of the finite set of positions.
As before commutators of generators occur individually at zero, and the subgroup generated by translates of the tuple projects onto the whole of \(Q\) at zero.
By conjugation this realizes the normal closure of the generator commutators in that position, exactly \(Q'\).
The group \(J\) still embeds into a group of the form (4).

If \(K\) is finitely presented so is \(V_l(K)\) by finite product and the presentation of a semidirect product with \(\mathbb Z\).
The subgroup generated by all translates projects onto each pair of factors in \(Q^{\mathbb Z/m}\).
Indeed for a generator and a specified pair of sites there are two translates putting it at the first site, of which at most one is occupied at the second, by uniqueness of the difference.
Apply [Bridson, Howie, Miller and Short, Theorem 3.7, p. 15](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) as in C589 to this finite family of translates and finitely presented factors.
The translates are distinct because the support has at least two positions and any nonzero translation can give at most one overlap.
The theorem supplies a finite presentation for their subgroup.
Adjoining the infinite shift cyclically permuting them supplies the required finite presentation for \(J\).

## Which properties pass

Each \(V_l(H)\) contains \(H^l\times\langle b^l\rangle\) with index \(l\).
For stable finiteness, adjoining a free abelian factor of finite rank is allowed by reducing that factor modulo large integers on finite sets and using the finite regular representation.
For a finite-index overgroup, left multiplication on the free right module on the coset representatives embeds its group ring in a matrix ring over that of the subgroup.
Both arguments work with other product factors held fixed.
They imply stable finiteness on every finite product of the groups (4) whenever all \(R[K^j]\) are stably finite.
A witness against stable finiteness uses only finitely many products and distinctions of labels.
Local embedding on each coordinate transfers such a witness to an actual finite product of groups (4), a contradiction.
This proves (3), the converse being subgroup restriction.

The same argument for \(D^\infty\) uses [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) to add a free abelian factor.
In the finite-index comparison the matrix of left multiplication uses the integral coset basis, and the spectral trace of the matrix absolute value in this representation is the original spectral trace multiplied by the index.
For polynomials in the Gram matrix this follows from the diagonal coefficients, since the identity coefficient in each diagonal coset position is the original identity coefficient.
Approximation on the bounded spectrum gives the measure equality, hence also the assertion with zero omitted.
For local embeddings use the [finite polynomial tests of C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation), since each uses only finitely many group products and identity tests.
Hyperlinearity passes through products and cyclic extensions by [C700](Yin_C_A0700_v1.md#hyperlinearity-through-the-cyclic-constructions), and through local embeddings by using one model on each finite multiplication and trace test.
All converse implications follow by restriction.

Torsion-freeness is preserved by products, extensions and local embeddings, the last by retaining all powers of a proposed finite-order element.
Diffuseness is preserved by extensions by [C740](Yin_C_A0740_v1.md#the-extension-and-its-action), hence by finite products.
For local embeddings include the finite set together with all differences testing which points fail extremality and their two translates.
Any two extremal points of the partial image thus give two in the original set.
Left orderability passes by products and extensions as in C740 and by local embeddings using compactness of the product of two-point sign spaces on nonidentity elements.
Each finite set of sign constraints from inversion and multiplication of positive elements holds in one target.
The resulting positive cone gives a left order.

Integral complex ranks pass through a cyclic extension by [C509 (1)](Yin_C_A0509_v1.md#statement), since every rank is a limit of differences of ranks of finite matrices over the kernel.
Apply this with the remaining product factors fixed.
For the finite construction use this repeatedly starting with the appropriate power of \(K\).
For the restricted product case the powers of \(Q\) likewise have integral ranks by restriction to finite subproducts.
In the base subgroup of \(J\) generated by translates of the sparse function, finitely many translates have only finitely many positions occupied by two or more of them.
At each other position at most one translate contributes, so the generated group maps there into a cyclic group.
These cyclic groups are torsion-free since \(Q\) is torsion-free.
Indeed integral ranks exclude a nontrivial element of finite order by taking the rank of its cyclic sum.
A finitely generated subgroup of this base therefore embeds in \(Q^c\times A\) for some finite \(c\) and finitely generated torsion-free abelian \(A\), namely its image on all the other positions.
The same reasoning applies to each of finitely many such subgroups at once.
This proves integral ranks on the powers of the base and C509 adds the shifts.
In the general case assuming \(D^\infty(K)\), all groups (4) and all their mixed products have the determinant bound and integral ranks by the steps above.
Use [C476](Yin_C_A0476_v1.md#statement) for the limit of markings given by local embeddings of increasing balls, exactly as for [the mixed products of C589](Yin_C_A0589_v1.md#mixed-products-in-the-sofic-case).
This proves the stated integrality assertions.

## Integral lifts on the resulting groups

Use \(K\) equal to the restricted product of countably many copies of each \(W_p\) from [C743](Yin_C_A0743_v1.md#statement), and the corresponding countable embedding.
For a finite nonempty set of primes one may instead take the direct product over that set of the [groups \(J(W_p)\) of C744 v2](Yin_C_A0744_v2.md#a-graph-with-one-edge-orbit) and then apply the finite construction here.
This gives a finitely presented diffuse group containing the same countably many commuting copies for each specified prime.

At a fixed \(p\), write \(S_0=I+pD_0\) for the matrix of C743.
For \(e\ge1\) the matrix
\[
           S_1=S_0\sum_{j=0}^{e-1}(-pD_0)^j=I-(-pD_0)^e
\]
is the identity modulo \(p^e\) and has regular rank fraction at most \(7/10\).
Using \(n\) distinct copies of \(W_p\), the external product \(S_1^{\boxtimes n}\) has rank fraction at most \((7/10)^n\) by independence of the image projections on different factors.

For general \(m\), let \(p^e\) range over its exact prime powers and choose integers \(c_p\) with \(c_p\equiv1\bmod p^e\) and \(c_p\equiv0\) modulo the remaining exact prime powers.
Take for each \(p\) the last external power and tensor it with identities on the matrix positions for all the other primes.
Thus all these square matrices \(A_p\) have a common size equal to the product of their individual sizes before padding.
The integral matrix
\[
                               S=\sum_{p\mid m} c_p A_p
\]
is the identity modulo \(m\), with rank fraction at most the number of distinct prime divisors times \((7/10)^n\) by subadditivity.
Choose \(n\) to make this less than \(\epsilon\).
Regular ranks on the product subgroups agree with those in the ambient group by the coset decomposition of left convolution.
Since \(S\) has at least one nonzero entry and the group trace is faithful its rank is positive.
The integral selfadjoint matrix \(a(I-S^*S)/m\) has the claimed eigenvalue on the kernel of \(S\), of dimension \(d-\operatorname{rk} S\).
We obtain the failures at the primes by (1) and [C739](Yin_C_A0739_v1.md#a-finite-comparison-certificate).
This argument varies the matrix sizes and gives no bound independent of \(m,\epsilon\) on their support or coefficient norms.

For the set of all primes, testing stable finiteness of the restricted direct product and its powers is equivalent to testing every finite product of the \(W_p\)'s with repetitions by finite supports.
The same is true with the indicated finite set of parameters for the finite presentation construction.
Indeed for sufficiency apply (2) of [C744 v2](Yin_C_A0744_v2.md#all-powers-in-one-group) successively to each type of factor, using the group algebra of all the other factors over \(R\) as coefficient ring.
At each step retain the assertion for all finite lists of the other factors.
Necessity uses the embedded direct products.
In either case (3) and [the ring assertion of C743](Yin_C_A0743_v1.md#statement) now give exactly (2) of this result, replacing each \(W_p\) by \(G_p\) one at a time with the other factors held fixed.
All the input groups \(W_p\) are diffuse by C743 and this property passes through all the indicated constructions.
The assertion about group algebras over fields follows by the [two extremal points argument there](Yin_C_A0743_v1.md#the-base-matrix).

## Current assessment

[Selected decision](#decision-reviewed-all-moduli)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T04:31 |
| status | open |
| reason | Check the simultaneous power assumptions, ordinary direct products versus local embeddings, the common two-commutator bound and the simultaneous moduli. The numerical witnesses do not determine the stable finiteness of the mixed products. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All moduli in one group, any fixed finite prime list with finite presentation, stable finiteness equivalent to the mixed base tests, and all scope distinctions in the embedding assertions. |
| argument | [Commutators](#a-finite-cyclic-action-and-two-commutators) | Corrected diagonal embedding, torsion coordinate and the uniform commutator count on each finite set. |
| argument | [Sparse positions](#from-countably-many-elements-to-one-sparse-function) | Reduced product, embedding and local finite tables for the sparse shift. |
| argument | [Finite presentations](#finite-presentation) | Distinct differences, the derived group at one position and paired projections. |
| argument | [Properties](#which-properties-pass) | Arbitrary ring comparison, signs, hyperlinearity, orders, torsion and integral ranks. |
| argument | [Lifts](#integral-lifts-on-the-resulting-groups) | Commuting copies, prime powers, Chinese remaindering, spectrum, mixed products and all direct powers. |
| dependency | [C579](Yin_C_A0579_v1.md#the-sparse-marking) | Permutation of positions and extraction of commutators. |
| dependency | [C589](Yin_C_A0589_v1.md#a-finite-cyclic-set-of-coordinates) | Cyclic set of positions and the finite presentation argument. |
| dependency | [BHMS13](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | Theorem 3.7 on pair projections. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Direct product with a free abelian factor in the determinant test. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Finite polynomial tests for the determinant sign. |
| dependency | [C700](Yin_C_A0700_v1.md#hyperlinearity-through-the-cyclic-constructions) | Hyperlinear models on products and cyclic extensions. |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Integral ranks under a cyclic extension by (1). |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Integral ranks in marked limits with uniform signs. |
| dependency | [C740](Yin_C_A0740_v1.md#the-extension-and-its-action) | Diffuseness and order through extensions. |
| dependency | [C743](Yin_C_A0743_v1.md#statement) | Each prime, all coefficient rings and the rank and unit conclusions. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#statement) | The group containing all powers, especially the finite presentation for a finitely presented input and the equivalences (2). |
| dependency | [C739](Yin_C_A0739_v1.md#a-finite-comparison-certificate) | Determinant failure from a deficient modular pivot. |
| support | [MD26b](../literature/pdf/MD26b.pdf#page=21) | Lemma 8.1 on two generators for countable diffuse groups by two shifts. |

### Decision reviewed-all-moduli

| Field | Value |
| --- | --- |
| date | 2026-12-16T04:52 |
| status | proved |
| reason | The corrected diagonal embedding, the finite products and the sparse tests have the stated quantifiers. The independent verification covers every modulus in a single group, with finite presentation at this stage for a prescribed finite prime set. Which of the mixed products are stably finite remains unresolved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All moduli in one group, any fixed finite prime list with finite presentation, stable finiteness equivalent to the mixed base tests, and all scope distinctions in the embedding assertions. |
| argument | [Commutators](#a-finite-cyclic-action-and-two-commutators) | Corrected diagonal embedding, torsion coordinate and the uniform commutator count on each finite set. |
| argument | [Sparse positions](#from-countably-many-elements-to-one-sparse-function) | Reduced product, embedding and local finite tables for the sparse shift. |
| argument | [Finite presentations](#finite-presentation) | Distinct differences, the derived group at one position and paired projections. |
| argument | [Properties](#which-properties-pass) | Arbitrary ring comparison, signs, hyperlinearity, orders, torsion and integral ranks. |
| argument | [Lifts](#integral-lifts-on-the-resulting-groups) | Commuting copies, prime powers, Chinese remaindering, spectrum, mixed products and all direct powers. |
| dependency | [C579](Yin_C_A0579_v1.md#the-sparse-marking) | Permutation of positions and extraction of commutators. |
| dependency | [C589](Yin_C_A0589_v1.md#a-finite-cyclic-set-of-coordinates) | Cyclic set of positions and the finite presentation argument. |
| dependency | [BHMS13](../literature/pdf/BHMS13--arxiv-v1.pdf#page=15) | Theorem 3.7 on pair projections. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Direct product with a free abelian factor in the determinant test. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Finite polynomial tests for the determinant sign. |
| dependency | [C700](Yin_C_A0700_v1.md#hyperlinearity-through-the-cyclic-constructions) | Hyperlinear models on products and cyclic extensions. |
| dependency | [C509](Yin_C_A0509_v1.md#statement) | Integral ranks under a cyclic extension by (1). |
| dependency | [C476](Yin_C_A0476_v1.md#statement) | Integral ranks in marked limits with uniform signs. |
| dependency | [C740](Yin_C_A0740_v1.md#the-extension-and-its-action) | Diffuseness and order through extensions. |
| dependency | [C743](Yin_C_A0743_v1.md#statement) | Each prime, all coefficient rings and the rank and unit conclusions. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#statement) | The group containing all powers, especially the finite presentation for a finitely presented input and the equivalences (2). |
| dependency | [C739](Yin_C_A0739_v1.md#a-finite-comparison-certificate) | Determinant failure from a deficient modular pivot. |
| support | [MD26b](../literature/pdf/MD26b.pdf#page=21) | Lemma 8.1 on two generators for countable diffuse groups by two shifts. |
| review | [R696](../audits/reviews/Yin_R_A0696_v1.md#finding) | All inputs, transfers and conclusions, including direct verification of the cyclic step in the present C700. |
| support | [Sku20](../literature/pdf/Sku20.pdf#page=3) | Lemma 1 for the comparison with the finite cyclic acting group. |
| support | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Finitely generated abelian groups, II, Theorem 2.1. |
| support | [CR16](../literature/pdf/CR16--arxiv-v1.pdf#page=14) | Theorem 1.32 and Definition 1.37 for sign compactness. |
| support | [Luc22](../literature/pdf/Luc22.pdf#page=24) | Theorem 14.18(4) and (5) for finite index and induction. |
