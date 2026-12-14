---
author: Yin
---

# Cyclic amalgams in a two-generator group with polynomial-time word problem

The main agent for Yin proposed the row amalgams and the choice of sparse positions depending on computation time on 14 December 2026 UTC for [S32](../strategies/Yin_S_A0032.md#mechanism) in [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The research delegate investigating recursive presentations developed the proof.
The [two shifts in C555](Yin_C_A0555_v1.md#two-generators-suffice) encode a finite tuple.
Here a countable list of tuples may require arbitrarily long preparation.
We place the corresponding entries far enough apart that a short word only needs the preparation for its first few entries.
The same positions work under projection to any one row.

## Statement

Let \((K_{ij})_{i,j\in\mathbb N}\) be a uniformly computable double sequence of finitely generated torsion-free groups, with \(\mathbb N=\{0,1,\ldots\}\).
For each pair the finite generating tuple includes a distinguished element \(w_{ij}\) of infinite order.
Allow arbitrary terminating computable preparation on input \((i,j)\) to produce the tuple of names, the distinguished index and the data for a word problem algorithm.
Assume the word problem after this preparation takes time at most
\[
                        c_{ij}(N+1)^d                              \tag{1}
\]
on a word of \(N\) signed letters, with a common fixed exponent \(d\) and computable positive integer constants \(c_{ij}\).
Use ordinary explicit words throughout, with the finite alphabet of each tuple indexed by its positions.
Assume also that whenever a word of length \(N\) represents \(w_{ij}^k\), one has \(|k|\le N\).

Define
\[
 \begin{split}
    A_i&=*_{\langle w_i\rangle,\,j\in\mathbb N}K_{ij},
                       \qquad w_{ij}=w_i\quad\text{in }A_i,\\
    B&=\left(\bigoplus_{i\in\mathbb N} A_i\right)\times\langle z\rangle,
                 \qquad B_i=A_i\times\langle z\rangle,
 \end{split}                                                        \tag{2}
\]
where the displayed amalgam identifies the indicated infinite cyclic groups by their generators, the sum is the restricted direct product and \(z\) generates an independent infinite cyclic group.
The row projection \(B\to B_i\) keeps \(z\).

There is an effective construction of two-generator groups \(L,L_i\) and marked epimorphisms \(L\to L_i\) having the following properties.

1. All groups in (2) and \(L,L_i\) are torsion-free.
   There are embeddings of \(B\) in \(L\) and \(B_i\) in \(L_i\) intertwining the indicated projections, with computable words for the images of their specified generators.
   In particular there is a computable sequence of words \(\omega_i\) on the two generators of \(L\) representing \(w_i\).
   The word problems on the countable markings in (2) are uniformly decidable.
   The word problem of \(L\) is solvable in polynomial time.
   For \(L_i\) this holds uniformly in the word length plus the binary length of \(i\).
   There is no polynomial bound required on the length or construction time of the embedding words.
2. If every \(K_{ij}\) in row \(i\) is sofic then \(A_i,B_i,L_i\) are sofic, and the quotient \(L\to L_i\) detects \(\omega_i\) with infinite order.
   If some \(K_{ij}\) has \(w_{ij}\) killed by all its sofic quotients then every sofic quotient of \(L\) kills \(\omega_i\).
   More precisely, for \(m\in\{2,3,\ldots\}\cup\{\infty\}\), the image of \(\omega_i\) can have order \(m\) in a sofic quotient of \(L\) if and only if for every \(j\) there is a sofic quotient of \(K_{ij}\) in which \(w_{ij}\) has order \(m\).
3. Suppose all the groups \(K_{ij}\) are sofic.
   Then all the groups constructed above are sofic and their finite direct products satisfy the lower bound of zero on the omitted-zero logarithmic determinant of each square integral group-ring matrix.
   Suppose in addition that for every finite list of \(K_{ij}\), with repetitions allowed, its direct product times any subgroup
   \[
                         H\le I+3M_r(\mathbb Z_3),\quad r\ge1,      \tag{3}
   \]
   has integral complex ranks.
   The same assertion holds with any finite list from the enlarged family \(K_{ij}, A_i, B, B_i, L, L_i\).

Here the groups in (3) are taken as discrete, and integral complex ranks means that the trace of the range projection of each finite rectangular complex group-ring matrix acting by left convolution is integral, using the sum of the group traces on the diagonal.
The rank hypothesis in part 3 includes products of different input factors.

## Argument

### Cyclic amalgams

Take successive free products with amalgamation over the specified cyclic subgroup.
The [amalgam normal form](Yin_C_A0377_v3.md#normal-form-source) makes all vertex inclusions injective, including the inclusions of earlier products into later ones.
It gives the following rule for each finite list of factors.
A word with at least two syllables in successively different factors, each syllable outside the common subgroup, lies outside the common subgroup.
Indeed, when a new factor is adjoined, any nonempty block of such a word in the earlier factors is outside the cyclic subgroup by induction, including a block consisting of just one syllable.
Apply the two-factor normal form, multiplying by any cyclic element at the end if testing membership.
Every finite word uses finitely many factors and the union gives (2).
The groups are torsion-free, since finite-order elements in a finite amalgam are conjugate into vertex groups by the [action on the associated tree](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).

There is a uniform algorithm for testing membership in the common subgroup and recovering the exponent.
For a single syllable of length \(n\) in \(K_{ij}\), compare it with \(w_{ij}^k\) for \(-n\le k\le n\).
The length assumption makes this exhaustive and infinite order gives uniqueness.
It uses at most \(2n+1\) word problem calls of length at most \(2n\).
For a row word, combine neighboring syllables in the same factor.
Whenever there are at least two syllables and one lies in the cyclic subgroup, transfer it to a neighbor by writing its recovered power in the neighbor's distinguished letter, and concatenate in the original order.
The new total length does not increase.
This also handles the identity by deletion.
Each combination or transfer lowers the number of syllables.
An empty word gives exponent zero, a single syllable uses the first test, and any remaining reduced word lies outside the cyclic subgroup.

This proves decidability for \(A_i\), and hence for \(B,B_i\) by testing the finitely many row words and the exponent of \(z\).
The procedure only calls factors present in the input.
On words of length at most \(N\), even rescanning the syllables after each operation uses polynomially many calls of length at most \(2N\).
All newly written letters belong to the already represented factors.

### The sparse marking

**Definition.**
Use the unrestricted wreath product
\[
                  \mathcal W(C)=C^{\mathbb Z}\rtimes\mathbb Z
\]
where conjugation by the positive shift takes \(f(k)\) to \(f(k-1)\) as the new value at \(k\).
Write \(u\) for the inner shift and \(b\) for the outer shift in \(\mathcal W(\mathcal W(B))\).
For \(h\in B\) let \(p(h)\) be the function with value \(h\) at all nonnegative integers and identity elsewhere.
Then \([p(h),u]\) is supported at most at zero with value \(h\), with \([x,y]=xyx^{-1}y^{-1}\).

Make a single effective enumeration of letters
\[
                 h_1=z,\qquad h_n=g_n z\quad(n\ge2),               \tag{4}
\]
where \(g_n\) runs through every generator occurrence of every \(K_{ij}\), mapped into \(B\).
Use increasing \(i+j\) and then increasing indices and tuple positions.
Record the indices and the distinguished position for each factor.
Every \(h_n\) has infinite order, also after any projection \(B\to B_i\), by its last coordinate.
The list generates \(B\).

For precise control of the positions, fix a deterministic machine enumerating full records for (4) on a sequential output tape.
Include for each \(n\ge2\) the prepared data of its factor, the tuple information and the integer \(c_{ij}\) in unary.
A record may contain a code for a prepared word problem machine, or data for one common machine.
Preparation and copying the data take ordinary machine steps.
Write the delimiter ending each record in a separate step.
Let \(b_n\ge1\) be the number of steps elapsed when the \(n\)-th record ends and put
\[
                            P_n=2^{b_n}.
\]
Thus \(b_n\) is strictly increasing.
All positions used are computable, even if the enumerator runs very slowly.

Choose \(a\in\mathcal W(B)^{\mathbb Z}\) with
\[
                a(1)=u,\qquad a(P_n)=p(h_n)\quad(n\ge1)
\]
and identity elsewhere.
Let \(L=\langle a,b\rangle\le\mathcal W(\mathcal W(B))\).
Apply the row projection at every base coordinate, keeping both shifts.
The image with its resulting marked generators is \(L_i\le\mathcal W(\mathcal W(B_i))\).
All these groups are torsion-free by considering the base and the quotient at each shift.

As in [C555, (5)](Yin_C_A0555_v1.md#two-generators-suffice), set
\[
                  C_n=[b^{1-P_n}a b^{P_n-1},a].                   \tag{5}
\]
A positive difference of two distinct powers of two determines its ordered pair of endpoints, since its largest dividing power of two is the smaller endpoint.
Consequently the two functions in (5) have overlapping support only at \(1\).
There the commutator is \([p(h_n),u]\).
Thus the copy of \(B\) at outer coordinate \(1\) and inner coordinate \(0\) lies in \(L\), with \(C_1\) representing \(z\) and \(C_nC_1^{-1}\) representing \(g_n\) for \(n\ge2\).
The same formulas in \(L_i\) give the projected elements at the same pair of coordinates.
For \(\omega_i\) use the word \(C_nC_1^{-1}\) at the distinguished occurrence in \(K_{i0}\).
This procedure is computable by running the enumerator through that record and expanding the powers in (5).

### The word problem

Consider a word in \(a,b\) of length \(N\ge1\), in \(L\) or any \(L_i\).
Move the outer shifts to the right, retaining the ordered list of translates \(b^s a^\epsilon b^{-s}\) with \(|s|\le N\) and \(\epsilon=\pm1\).
First test that the total outer shift vanishes.
For each occurring \(s\) let \(e_s\) be the sum of the signs on that translate.

If \(P_n>4N\), its distance to any other support position of \(a\), including \(1\), is at least \(P_n/2>2N\).
At coordinate \(P_n+s\) the only contributions are therefore from this same position with the same shift \(s\).
Their product is \(p(h_n)^{e_s}\), with \(h_n\) projected in the case of \(L_i\).
There are arbitrarily large \(P_n\), and \(p(h_n)\) and each of its row projections have infinite order.
Thus the word cannot be trivial if any \(e_s\ne0\).
If all \(e_s=0\) the contributions from all such positions vanish.

It remains to consider the shifts of \(1\) and of \(P_n\le4N\).
Simulate the enumerator for exactly \(\lfloor\log_2(4N)\rfloor\) steps.
Its completed records give precisely the needed \(P_n\), together with all their data, and an unfinished record can be ignored.
There are polynomially many translated coordinates to check, all in \([1-N,5N]\).
At each coordinate form in order the word of length at most \(N\) in the inner shift and the available step functions.
For \(L_i\), replace \(h_n\) from a different row by \(z\), retaining every step position.

Move all inner shifts to the right and test their total exponent.
The remaining functions are constant on the integer intervals between at most \(N\) change points, also on the two outer intervals.
Their product on each interval is an ordered word of length at most \(N\) in the \(h_n^{\pm1}\) or their projections.
Extract the central \(z\)-exponent and send the remaining letters to their respective rows.
In each row apply [the syllable reduction for the amalgam](#cyclic-amalgams).
This gives a complete test, with the empty input handled separately.

All factor data now used have length at most \(\lfloor\log_2(4N)\rfloor\), and each needed \(c_{ij}\) is at most that number by its unary entry.
No factor outside the completed records is needed even when transferring a power from one syllable to another.
Thus the polynomially many calls are each bounded in (1) by \(\lfloor\log_2(4N)\rfloor(2N+1)^d\).
Simulating a supplied machine code costs at most polynomial overhead in its size, input size and number of steps.
For example one may scan its transition list and its used tape segments at each simulated step, with each tape using at most its initial length plus the number of steps in new cells.
All tuple and index manipulations have polynomial cost, including the comparison to a supplied row index \(i\) when the size of that index is counted.
This proves the stated time bounds.
The algorithms are obtained uniformly from the preparation and bound procedures.

For comparison, the [overlap test in C562](Yin_C_A0562_v1.md#the-regular-traces-on-the-two-generator-groups) treats an infinite list for a perfect group.
In a search on 14 December 2026 UTC for complexity bounds in countable wreath product embeddings, we checked [Darbinyan, Dar15, arXiv v1, pp. 2–3](../literature/pdf/Dar15.pdf#page=2) and [pp. 5–7](../literature/pdf/Dar15.pdf#page=5).
Theorem 1 and Corollary 1 use the complexity of the word problem on a countable generating set with binary indices.
The proof on p. 5 places step functions at successive powers of two, and Lemmas 2–4 compare exponent sums and restrict the coordinates that must be tested.
Here we use the shift convention of C555, the elapsed times \(b_n\) and the extra \(z\)-coordinate to handle arbitrary computable preparation and all the row projections.
Our time bound uses no complexity estimate from Dar15, and we have not audited its general time, space or membership conclusions.

### Mixed ranks and soficity

For a single row of sofic groups, every finite subamalgam is sofic by successive applications of [Elek and Szabó, ES10, arXiv v2, Theorem 1, p. 2](../literature/pdf/ES10--arxiv-v2.pdf#page=2).
We accept this theorem at statement level after checking pp. 1–2, without a new review of its proof.
The identified subgroup at each step is infinite cyclic, hence amenable.
Every finite multiplication table lies in such a subamalgam, proving soficity of \(A_i\).
Products with \(\mathbb Z\), the two unrestricted wreath products and restriction to subgroups preserve soficity by [C555](Yin_C_A0555_v1.md#two-generators-suffice), proving it for \(B_i,L_i\).
When all rows are sofic, finite products of the \(A_i\)'s and the union of the finite subproducts are sofic as well.
Hence this also gives soficity for \(B,L\) and every finite product from the enlarged family.
For the determinant conclusion use [Elek and Szabó, ES05, Theorem 5](../audits/literature/ES05/Yin_U001.md#es05-u001).

Assume the extra hypothesis on mixed ranks.
We first prove the same assertion for products of \(K_{ij}\)'s and \(A_i\)'s with \(H\) as in (3), by induction on the number of \(A_i\) factors.
At each step write the target as \(W\times A_i\), with all the other factors and \(H\) included in \(W\).
One can restrict \(H\) to countable subgroups throughout by taking the coefficients of a single matrix.
It is sofic by reduction modulo powers of three, hence \(W\) is sofic and satisfies the integral determinant bound on all powers.
For each \(j\) the vertex \(W\times K_{ij}\) has integral ranks by induction.
The inclusion
\[
             W\times\langle w_{ij}\rangle\ \le\ W\times K_{ij}
\]
has equality of the filtrations in the rank closures by [C459, (2)](Yin_C_A0459_v1.md#statement), using the sofic factor \(K_{ij}\) and its amenable cyclic subgroup.
All edge groups have integral ranks by restriction to subgroups, since right cosets give copies of the smaller regular action and the trace is evaluated at the identity.
Thus their regular closures are rank closed by [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices).
The amalgam of these vertices along the common edge \(W\times\langle w_i\rangle\) is \(W\times A_i\).
Indeed the copies of \(W\) are identified, and the common copy commutes with every factor of \(A_i\).
The presentation gives inverse maps in the two directions.
By [C417, (5)](Yin_C_A0417_v1.md#conclusions) its additive nullity group is the sum of the vertex nullity groups, hence integral.
Equivalently one can first apply this formula to a finite tree of the vertices and then restrict each matrix to its finite support.
Since nullity plus rank equals the number of columns, this proves the induction.

Every matrix on \(B^l\times H\) for \(l\ge1\) uses only finitely many rows.
The extra factor \(\mathbb Z^l\times H\) embeds in a group of the form (3) by sending each integer \(n\) to \(I+3nE_{12}\) in its own two-dimensional block and using a separate block for \(H\).
The preceding induction therefore gives integral ranks on \(B^l\times H\).
Apply [the unrestricted wreath product argument of C558](Yin_C_A0558_v1.md#two-generators-preserving-the-rank-condition) twice to \(B\).
Its hypotheses are torsion-freeness, soficity and integral ranks on all powers with every extra group (3), as just established.
In that argument finite projections of the base preserve the relevant word tests in the limit, and the shift extensions give rank as a limit of integer rank differences.
This gives the required ranks on every power of \(\mathcal W(\mathcal W(B))\) with the extra \(H\).
All members of the enlarged family embed in this same group.
For \(L_i\) use the inclusion of \(B_i\) in \(B\) at the \(i\)-th row and the \(z\)-coordinate, applied to all base entries in the two wreath products.
Thus any mixed finite product embeds in a finite power, which proves part 3.

### The sofic quotients

Restriction of any homomorphism of \(L\) into a sofic group to the embedded \(K_{ij}\) has sofic image.
The image of \(w_{ij}\) is that of \(\omega_i\).
This gives the necessity of the common order condition in part 2, including the stated obstruction when just one factor kills the word in all sofic quotients.
When the entire row is sofic the projection to \(L_i\) detects the word by (5) and the embedding of \(A_i\) in \(B_i\).

For sufficiency let \(Q_j\) be sofic quotients of \(K_{ij}\) with the specified common order \(m\) of the images of \(w_{ij}\).
Amalgamate the \(Q_j\)'s along these cyclic subgroups, identifying the given generators.
The resulting group \(Q\) is sofic by the same theorem of Elek and Szabó and passage to the union, since a finite cyclic group is also amenable.
The common element still has order \(m\) by normal form.
The maps to \(Q_j\) induce a homomorphism \(A_i\to Q\).
Project \(B\) to \(A_i\) and compose with this map.
Applying the homomorphism at each coordinate of the two wreath products gives a homomorphism of \(L\) into \(\mathcal W(\mathcal W(Q))\).
Its image is sofic and the image of \(\omega_i\) has order \(m\) since it is supported at the specified pair of coordinates.
This proves sufficiency without requiring the chosen quotients or their approximations to be computable.

## Current assessment

[Selected decision](#decision-reviewed-padded-amalgams)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T08:06 |
| status | open |
| reason | The cyclic amalgams, choice of positions for the polynomial time bound, common order criterion and rank transfer await review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All input hypotheses, uniform algorithms, embeddings, order tests, soficity, determinant bounds and mixed ranks. |
| argument | [Argument](#argument) | Whole proof including (1)–(5), the restriction to completed records and both directions of the common order criterion. |
| dependency | [Normal form](Yin_C_A0377_v3.md#normal-form-source) | Amalgam injections and reduced words over the specified cyclic subgroup. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Torsion in finite subamalgams. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Shift convention, the commutator calculation and soficity through unrestricted products and shifts. |
| dependency | [ES10](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 for two sofic factors over an amenable subgroup, applied successively to finite or infinite cyclic identifications. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 for the integral determinant bound on sofic groups. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Equality of the filtrations in (2) with the remaining product as the coefficient group. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Part 2 with rank-closed edges and formula (5) for nullity groups. |
| dependency | [C558](Yin_C_A0558_v1.md#two-generators-preserving-the-rank-condition) | Integral ranks on powers with the extra factors of (3) under two successive unrestricted wreath products. |
| support | [C562](Yin_C_A0562_v1.md#the-regular-traces-on-the-two-generator-groups) | Infinite lists and the earlier overlap test. |
| support | [Dar15](../literature/pdf/Dar15.pdf#page=5) | arXiv v1, Theorem 1 and Corollary 1 on p. 3, construction on p. 5 and Lemmas 2–4 on pp. 6–7, for comparison with the unmodified countable embedding. |

### Decision reviewed-padded-amalgams

| Field | Value |
| --- | --- |
| date | 2026-12-14T08:22 |
| status | proved |
| reason | The common cyclic powers can be transferred without increasing word length. At distant positions all nonzero powers are detected even after projection to a row. The time bound on the remaining records and the finite amalgam comparisons prove the word and mixed rank assertions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All input hypotheses, uniform algorithms, embeddings, order tests, soficity, determinant bounds and mixed ranks. |
| argument | [Argument](#argument) | Whole proof including (1)–(5), the restriction to completed records and both directions of the common order criterion. |
| dependency | [Normal form](Yin_C_A0377_v3.md#normal-form-source) | Amalgam injections and reduced words over the specified cyclic subgroup. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Torsion in finite subamalgams. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Shift convention, the commutator calculation and soficity through unrestricted products and shifts. |
| dependency | [ES10](../literature/pdf/ES10--arxiv-v2.pdf#page=2) | Theorem 1 for two sofic factors over an amenable subgroup, applied successively to finite or infinite cyclic identifications. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 for the integral determinant bound on sofic groups. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Equality of the filtrations in (2) with the remaining product as the coefficient group. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Part 2 with rank-closed edges and formula (5) for nullity groups. |
| dependency | [C558](Yin_C_A0558_v1.md#two-generators-preserving-the-rank-condition) | Integral ranks on powers with the extra factors of (3) under two successive unrestricted wreath products. |
| support | [C562](Yin_C_A0562_v1.md#the-regular-traces-on-the-two-generator-groups) | Infinite lists and the earlier overlap test. |
| support | [Dar15](../literature/pdf/Dar15.pdf#page=5) | arXiv v1, Theorem 1 and Corollary 1 on p. 3, construction on p. 5 and Lemmas 2–4 on pp. 6–7, for comparison with the unmodified countable embedding. |
| review | [Independent finding R524](../audits/reviews/Yin_R_A0524_v1.md#finding) | Entire construction, including the projection to a single row, precise common-order criterion and all input hypotheses for the simultaneous estimates. |
