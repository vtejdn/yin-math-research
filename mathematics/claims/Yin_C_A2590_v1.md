---
author: Yin
---

# Two generators, no sofic images and fixed groups for the determinant infima

I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) for Yin on 30 December 2026 UTC.
The two free lists of [C561 (4)](Yin_C_A0561_v1.md#the-two-lists) suffice for a reduction with no nontrivial linear images.
Here we kill all sofic images and control the word lengths through successive reductions.
The construction allows a polynomial time word algorithm when the original group has one.
We also require the support of a stabilized matrix to generate the entire ambient group.

## Statement

Let \(Q=\langle g_1,\ldots,g_n\rangle\) with any finite generating list, possibly with repetitions and trivial letters.
Write \(|\cdot|_Q\) for word length in this list with inverses.

### Embedding

One can embed \(Q\) into a group \(V=\langle a,d\rangle\) with the following simultaneous properties.

* Every homomorphism of \(V\) to a sofic group is trivial.
  The same holds for any metric ultraproduct of finite unitary subgroups or finite projective unitary subgroups with the distances of [C658](Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group).
  Every finite subgroup of \(V\) is conjugate into \(Q\).
* Presentations on the given list give presentations on \(a,d\) uniformly, preserving finite and recursive presentations.
  The words for the \(g_i\) depend only on \(n,i\).
  With an absolute constant \(C\),
  \[
                 C^{-1}|q|_Q\le |q|_{\{a,d\}}
                             \le C(1+n)^2 |q|_Q \qquad(q\in Q).       \tag{1}
  \]
* The word problem of \(V\) has a deterministic polynomial time algorithm relative to a word oracle for \(Q\), with bounds polynomial in \(1+n+N\) for words of length \(N\).
  In particular the word problem degrees coincide.
  At fixed \(n\) the construction is continuous on marked groups for the topology of finite word tests.

### Consequences for the logarithm

Use left convolution, regular trace summed on matrix diagonals, \(\mathcal P\) the integral of the logarithm of positive singular values omitting the kernel, and \(\|\cdot\|_1\) the sum of absolute group coefficients across all entries.
All singular measures, matrix sizes and coefficient costs of matrices on \(Q\) are unchanged on \(V\).

There is one fixed two-generator finitely presented torsion-free \(V_0\) with no nontrivial sofic images such that for any square integral word matrix \(Y\) on \(l\) variables
\[
  \inf_{G\ \mathrm{torsion\!-\!free},\ y\in G^l}\mathcal P_G(Y(y))
       =\inf_{y\in V_0^l}\mathcal P_{V_0}(Y(y))
       =\inf_{y\in V_0^l}\mathcal P_{V_0}\bigl(Y(y)\oplus R\bigr),     \tag{2}
\]
where \(R\) is a fixed positive two by two integral matrix of identity augmentation and \(\|R\|_1\le26\) on \(a,d\).
The support of every matrix in the last infimum generates \(V_0\).
With torsion allowed there is the analogous fixed finitely presented \(V_{\rm all}\) for all groups.
Thus the restrictions on sofic images and on the generating support can be imposed even when testing uniform lower bounds by fixed templates.
Equation (2) also gives the exact fixed-size, bounded-coefficient infima in the middle term, by taking the finite collection of templates with the given budgets.

For either class one can impose positivity and identity augmentation as well for testing **finiteness** of the lower bounds, with the following cost.
From a \(k\)-square integral \(A\) in the class, with \(L=k+\|A\|_1\), obtain a positive integral matrix \(T\) of identity augmentation on a two-generator group \(V\) in the same class, with no nontrivial sofic images, and with support generating \(V\).
One has
\[
   \begin{split}
       \operatorname{size}(T)&=2k+2,\qquad
       \|T\|_1\le8\cdot 2^{64}L^2+26,\\
       \dim\ker T&=\dim\ker A,\qquad
       \mathcal P_V(T)=2\mathcal P_G(A)+e,\qquad |e|\le80 k\log(4L).
   \end{split}                                                         \tag{3}
\]
The finite error is defined separately even at minus infinity.
This preserves bounded invertibility when present.
With a finitely presented starting group one may use the fixed group in (2) for the corresponding class.
For a fixed template with infimum minus infinity there is one positive template with fixed extra letters in that fixed group and infimum minus infinity as well.

The individual test (3) allows \(V\) to depend on the input group.
The equalities (2) are for unrestricted substitutions, including singular matrices.
They assert neither attainment of an infinite negative infimum nor the reduction of arbitrary individual divergence to a finitely presented group.
We do not claim preservation of the Bernoulli bound by this two-generator operation.

## Argument

### Labels distinguish the rows

Choose a fixed two-generator nonhalting group \(J=\langle b,c\rangle\) from [C2535 (3)](Yin_C_A2535_v1.md#conclusions).
By [C590](Yin_C_A0590_v1.md#statement), \(J\) is finitely presented and torsion-free with polynomial time word problem and
\[
                    w=[c^{-1}b c,b]
\]
has infinite order and dies under every homomorphism to a sofic group.
In particular \(1,b,c\) are distinct.
Use the commutator \(xyx^{-1}y^{-1}\).
In \(D=J*\langle r\rangle\), with the extra letter infinite cyclic, put
\[
               u=w r w r w r^{-2},\qquad v=r^4u r^{-4},
               \qquad z_j=v^j u v^{-j}\quad(j\ge1).
\]
They too die under every homomorphism to a sofic group.

The elements \(u,v\) freely generate.
Indeed the conjugates \(r^i J r^{-i}\) for different integer \(i\) generate their free product by the nonzero intervening exponents in free product normal form.
The element \(u\) is the product of the three conjugates of \(w\) for \(i=0,1,2\), and \(v\) uses \(4,5,6\).
Both have infinite order and belong to disjoint free factors after grouping those sets of indices.
The nonzero powers of
\[
                              u,\ v,\ z_j\quad(j\ge1)
\]
determine the element in this list and its exponent uniquely by reduction in \(u,v\).
The other labels will be \(r,br,cr\).
They have nonzero \(r\)-exponent on each nonzero power, and their powers distinguish the three labels too, by reduced form in \(D\).

Set \(\chi\) equal to the homomorphism counting the exponent of \(r\) on \(D\), and \(\psi\) equal to the number of \(r^{-2}\) syllables minus the number of \(r^2\) syllables.
Then \(\psi\) is antisymmetric under inversion and has additive defect at most three by canceling inverse syllables and merging at most one pair.
This is the split sum in [Rolli, Proposition 4](../literature/pdf/Rol13--arxiv-v2.pdf#page=7).
It satisfies \(\psi(u^k)=k\) by reduced form.
On every conjugate of \(u^k\) it differs from \(k\) by at most six, by applying the defect bound twice.
Hence
\[
         F(y)=\max\{|\chi(y)|,|\psi(y)|\},\qquad
         F(y y')\le F(y)+F(y')+3,\qquad
         \big|F(f^k)-|k|\big|\le6                                    \tag{4}
\]
for every label \(f\) above, including the three other ones, since their powers have \(\chi=k\) and \(|\psi|\le1\).
In \(Q*D\) use the same function after projecting to \(D\) by killing \(Q\).

### The amalgam

Take the left vertex \(A=(Q*D)*\langle a\rangle\) and the right vertex \(B=D'*\langle d\rangle\) with primes denoting a separate copy of \(D\).
Both extra letters have infinite order.
Set \(M=12+n\).
In the table a triple \((i,f,j)\) denotes \(a^i f a^{-j}\) on the left and \(d^i f d^{-j}\) on the right.
Row pairs are identified by an amalgamation over a free group with one generator per row.
\[
 \begin{array}{c|c|c}
        A&B&\\ \hline
        a^M &(0,u',0)&\\
        (0,u,0)&d^M&\\
        (1,u,1)&(1,v',1)&\\
        (2,v,2)&(2,u',2)&\\
        (4,z_1,3)&(5,z'_1,5)&\\
        (5,z_2,5)&(4,z'_2,3)&\\
        (i,f_{i-5},i)&(i,z'_{i-3},i)&6\le i\le8\\
        (i,z_{i-6},i)&(i,f'_{i-8},i)&9\le i\le11\\
        (11+j,g_j z_{5+j},11+j)&(11+j,z'_{5+j},11+j)&1\le j\le n
 \end{array}                                                           \tag{5}
\]
Here \((f_1,f_2,f_3)=(r,br,cr)\).
The last row family remains recognizable after killing \(Q\) because all its projected labels are distinct and fresh.

For either column, including after this projection, there is one pure power of the extra letter, one directed pair of distinct residues \(4,3\) and one loop at each remaining residue.
Read an inverse by reversing the pair and inverting its group label.
A reduced word in the abstract edge generators has between successive group labels a separating exponent
\[
                             i'-j+kM                                  \tag{6}
\]
of the extra letter, with \(j\) the preceding terminal residue, \(i'\) the next initial residue and \(k\) the signed exponent of the intervening pure generator.
It vanishes only when \(k=0\) and \(j=i'\).
At the nonloop this means a forbidden reversal.
At a loop it combines successive uses of the same generator in the same direction.
After collecting these runs, all group syllables are nontrivial with nonzero intervening exponents of the extra letter.
A word without group syllables is a power of the pure generator.
This proves both injections as in C561.
Write \(C\) for the abstract free edge group and \(V=A*_C B\).

The normal form and tree facts of [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) give the inclusions and show that every finite subgroup is conjugate into \(Q\), since a finite subgroup fixes a vertex, also in the free product decompositions.
Indeed the center of the finite subtree spanned by a finite orbit is a vertex or an edge preserved without inversion.
The first four rows recover \(u,u',v,v'\) in the letters \(a,d\).
The next two rows force \(a=d=1\) in every sofic image because all the \(z\)'s die.
The rows from \(i=6\) to \(11\) recover the generators of \(D,D'\) and the last rows recover every \(g_j\).
This gives generation, as well as triviality of all sofic images.
In particular \(V\) is perfect since a finitely generated abelian group is sofic.
The claim on finite unitary and projective unitary subgroups follows from [C658 (1)](Yin_C_A0658_v1.md#a-homomorphism-to-a-sofic-group).
There is no assertion for unrestricted unitary ultraproducts.

The four initial words have length \(O(M)\).
Each used \(z_j,z'_j\) then has length \(O(M^2)\).
This gives the upper bound in (1), and eliminating the old generators by these formulas gives the presentations on \(a,d\).

### An additive estimate when returning to the edge

Write \(|\cdot|_C\) for the ordinary reduced length in the row basis of (5).
Work in either vertex.
Use as individual letters the extra cyclic generator, the generators \(b,c,r\) of the appropriate copy of \(D\), the \(g_j\) on the left, and their inverses.
Suppose \(y\in C\) is represented by a product of blocks \(c_i\in C\) and \(l\) individual vertex letters in any order.
We claim, with an absolute constant \(C_0\),
\[
                             |y|_C\le\sum_i |c_i|_C+C_0 l .          \tag{7}
\]
If \(l=0\) this is the triangle inequality.
Otherwise combine consecutive edge blocks into single reduced blocks, so there are at most \(2l+1\) pieces, counting the individual letters.

In the vertex free product with the extra cyclic group, write a reduced edge block in free product normal form.
Assign a cost to each syllable as follows.

* A group syllable is a power of one of the loop labels or a single nonloop label with sign.
  Its cost is the absolute exponent, which is exactly determined by its projection to \(D\) or \(D'\), even for the two loops with repeated label.
  By (4) it differs by at most six from \(F\) of the syllable.
* A syllable of the extra letter with exponent \(s\) has cost \(|k|\) from (6).
  At either end use the missing residue zero.
  This cost differs from \(|s|/M\) by less than one.
  Any absent run at an end has \(k=0\), and a pure block uses just the exponent \(kM\).

These costs sum to the abstract length, by the free list check.
Apply the same rule to the normal form of the output \(y\).
We compare the costs through the free product reduction.

In a product of \(p\) reduced pieces, the surviving source syllables in each piece form an interval, and only its ends can participate in a merger with syllables of other pieces.
One way to see this is to append the reduced pieces in order.
Each time a suffix cancels against a prefix, followed by at most one merger of boundary syllables.
Track the ordered sources of each remaining syllable, discarding the sources of a canceled syllable together.
At each step this removes a suffix from the retained intervals on the left and a prefix on the right, and only their new ends can join.
An earlier merger still present in an interval remains at an end.
This proves the assertion, allowing empty intervals.

For a surviving untouched group syllable from an edge block the output cost is the same as the input cost by the projected power test.
For an untouched syllable of the extra letter strictly between two untouched group syllables from that same interval, (6) has the same \(k\) in the two descriptions.
Indeed the initial and terminal residues of a group syllable are determined by its projected label and exponent, except for \(u\) at \(0,1\) on the left and \(u'\) at \(0,2\) on the right.
The sign determines the orientation of a nonloop.
Thus the two changes in \(i',j\) in (6) both lie in \(\{0,\pm1\}\) on the left or \(\{0,\pm2\}\) on the right.
Since they are congruent modulo \(M\ge12\), they agree as integers.
This proves exact preservation of cost on all these internal runs, regardless of how many there are.

The remaining output syllables use only \(O(p)\) source syllables.
Indeed in each piece only the two ends of the interval and their immediate neighbors need be set aside, as well as the single letters considered as separate pieces.
For group syllables, (4) bounds the total output cost on these portions by the sum of the contributing input costs plus an absolute constant per source, since each individual vertex letter has \(F\le1\) when in the group factor.
For syllables of the extra letter, use the triangle inequality on the exponents divided by \(M\), with at most one unit of error per source and per output.
No input cost is counted twice.
With \(p\le 2l+1\) this proves (7).
In particular no multiplicative error per crossing is needed.

### Reductions and word algorithms

For a word of length \(N\) in \(a,d\), reduce a based loop from the left vertex using the one edge to visit the right vertex as needed.
Initially use at most \(2N\) crossings.
Inside the path labels keep any transported edge element as a word in the abstract edge basis.
When a pinch is possible, collect all edge blocks and individual letters of the intervening vertex label and express it as a new edge block.
The total length of the edge blocks present increases by at most \(C_0\) times the number of individual letters consumed at this step, by (7).
A consumed individual letter never returns as an individual letter.
Thus at every stage at most \(C_0 N\) abstract letters are needed, always taking reduced words.
Adjacent labels at the same vertex can simply be concatenated as lists of blocks and letters.

If the element represented is \(q\in Q\) there can be no positive edge length at the end of full reduction, since appending \(q^{-1}\) would keep such a path reduced and give the identity.
In the remaining left vertex label apply the retraction to \(Q\).
Each individual letter gives at most one \(Q\)-letter and every edge generator from (5) gives at most one as well.
Hence \(|q|_Q\le(1+C_0)N\), proving the lower bound in (1).

Here are the edge membership tests needed in this reduction.
Each current label expands to a word of length polynomial in \(1+n+N\), since each row of (5) has length \(O(M)\) in its vertex and there are at most \(C_0 N\) edge letters.
Form the projected word by killing \(Q\) and reduce the free product with the extra cyclic factor.
At the first group syllable the incoming residue is determined by the leading extra exponent modulo \(M\).
It specifies a loop or the oriented nonloop, since \(4,3\) are the two directed choices at the nonloop and every other residue carries a single loop.
For a loop check membership in the powers of its specified label.
For \(r,br,cr\) use the candidate exponent \(\chi\).
For a conjugate of \(u\) remove its prescribed conjugator, use \(\psi\) for the resulting power of \(u\) and check equality.
The powers of \(u',v'\) and the primed conjugates work identically.
For a nonloop compare with its prescribed label or inverse.
The terminal residue is now known, giving the next initial residue by adding the intervening exponent modulo \(M\).
Equation (6) recovers each pure exponent, with residue zero at the outer ends, testing exact division there.
A pure input requires just divisibility by \(M\).

Rebuild the candidate edge word and verify its equality with the original vertex element, including the \(Q\)-letters.
This test is necessary by the projected free list check and sufficient by the equality test.
Free product normal forms use the fixed polynomial word algorithm in \(J\) and the \(Q\)-oracle.
All counts and candidate exponents even on unsuccessful parses are bounded polynomially by the explicit lengths, since the conjugators are prescribed words of length \(O(M)\).
Scanning for pinches and reducing the final label therefore takes polynomial time relative to that oracle.
Only finitely many oracle answers determine any given test, even just the answers on the execution for a fixed marking.
This proves continuity and the forward reduction on word problems.
The reverse uses (1) and the explicit generator words.

### Keeping the determinant and generating the group

On a subgroup all Gram moments agree with those in the ambient regular representation by the identity coefficient formula.
Bounded spectral support gives equality of the singular measures, so all assertions about the unchanged matrix follow.

Apply (5) with \(Q=V_*\) of [C561 (2)](Yin_C_A0561_v1.md#statement) for the torsion-free case and with the [unrestricted fixed group there](Yin_C_A0561_v1.md#the-two-universal-groups) for the other case.
Call the resulting groups \(V_0,V_{\rm all}\), respectively.
The fixed input groups are finitely presented and remain embedded.
In either case the infimum for the new group lies between that for the entire class and the identical value on its embedded tester, by C561.
This proves the first equality of (2).
For the coefficient budgets, label the distinct elements in the support of a matrix separately.
For a fixed order \(k\) and integer total cost at most \(H_0\) there are at most \(H_0\) such elements and finitely many possible lists of integer coefficient matrices.
Every substitution, even if names coincide, still satisfies the budget.
Taking the infimum over these lists therefore gives the original bounded-cost infimum.

On the indicated two generators take
\[
             L_0=\begin{pmatrix}1&a+d-2\\0&1\end{pmatrix},
               \qquad R=L_0^*L_0 .
\]
The generators \(a,d\) are distinct and nonidentity, since the nontrivial perfect group \(V\) cannot be cyclic.
Thus \(R\) has support containing \(a,d\), is positive and boundedly invertible, has identity augmentation and has coefficient sum at most \(1+4+4+1+16=26\).
Conjugation by \(\operatorname{diag}(1,-1)\) takes \(L_0\) to \(L_0^{-1}\).
Their full logarithms agree and are opposite by polar decomposition and bounded invertibility.
Hence \(\mathcal P(R)=0\), giving the final equality by addition on direct sums.

For (3) take the given group on a finite marking containing the support, restricting to the generated subgroup if necessary.
Use [C560 (1)](Yin_C_A0560_v1.md#statement) at \(t=2\) on the direct product with its fixed torsion-free group \(\Gamma\).
Embed that product by (5) and append \(R\) in the new group.
The direct sum adds two coordinates, no kernel dimension, no logarithm and at most 26 to the coefficient cost.
This gives exactly (3), including positivity in every unitary representation.
If the original group is finitely presented, keep the full group before taking the product.
The product is then finitely presented and embeds into the corresponding tester of C561 by its construction there, so we may use the same fixed group in (2) and its \(R\).

Finally consider a fixed \(Y\) with infimum minus infinity.
Use a sequence realizing this infimum on the original tester of C561.
That tester times \(\Gamma\) is finitely presented, so choose **one** embedding of the whole product into the corresponding group in (2).
Apply (3) along the sequence there, using the same two generators of \(\Gamma\) from C560 and the same \(a,d\) throughout.
The construction is by a fixed integral word matrix in those names and the original variables since the two-by-two substitution in C560 is fixed.
The error is bounded on this list by the original word coefficient cost.
This proves the asserted uniform reduction with positive generating matrices.

### Scope and comparison

I used the two-column construction of C561, the fixed word of C590 with the selection of C2535, the spectral reduction in C560 and the [public discovery check](Yin_C_A2516_v1.md#argument).
The search on sofic images and sums over syllables on 30 December 2026 UTC was recorded in [C2588](Yin_C_A2588_v1.md#comparison).
Here the position at which a syllable occurs is used to prove (7), in addition to the signed sum estimate.
The change of lists uses no equality of rank closures for the two vertex groups.

## Current assessment

[Selected decision](#decision-reviewed-two-letters)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:34 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform embedding, linear length comparison, polynomial word algorithms, fixed infimum tests and generating support with positivity. |
| argument | [Argument](#argument) | Two free lists, projection recognition, additive crossing estimate, ultraproduct assertion and the fixed positive block. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Original two-list argument and the fixed infimum testers in both group classes. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Selected nonhalting group with the specified word. |
| dependency | [C590](Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | Finite presentation, polynomial word test and infinite-order commutator killed by every sofic image. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms, the coset tree and vertex inclusions. |
| dependency | [C658](Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) | Metric ultraproducts with finite unitary or projective unitary coordinate groups. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Positive identity augmentation substitution and exact constants at two. |
| support | [Rol13](../literature/pdf/Rol13--arxiv-v2.pdf#page=7) | Signed syllable function as a split quasimorphism, with the needed bound shown directly. |
| support | [C2588](Yin_C_A2588_v1.md#decision-reviewed-no-sofic-images) | Earlier use of the signed count with the fixed invisible word. |

### Decision reviewed-two-letters

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:39 |
| status | proved |
| reason | R2569 verifies the row recognitions, the additive estimate with coefficient one on input length, the oracle algorithm and the universal infima. For example its count in (7) permits the absolute constant 144. The fixed groups test infima and need not realize a particular divergent input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform embedding, linear length comparison, polynomial word algorithms, fixed infimum tests and generating support with positivity. |
| argument | [Argument](#argument) | Two free lists, projection recognition, additive crossing estimate, ultraproduct assertion and the fixed positive block. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Original two-list argument and the fixed infimum testers in both group classes. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Selected nonhalting group with the specified word. |
| dependency | [C590](Yin_C_A0590_v1.md#decision-reviewed-finite-presentation-separation) | Finite presentation, polynomial word test and infinite-order commutator killed by every sofic image. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms, the coset tree and vertex inclusions. |
| dependency | [C658](Yin_C_A0658_v1.md#decision-reviewed-finite-unitary) | Metric ultraproducts with finite unitary or projective unitary coordinate groups. |
| dependency | [C560](Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Positive identity augmentation substitution and exact constants at two. |
| support | [Rol13](../literature/pdf/Rol13--arxiv-v2.pdf#page=7) | Signed syllable function as a split quasimorphism, with the needed bound shown directly. |
| support | [C2588](Yin_C_A2588_v1.md#decision-reviewed-no-sofic-images) | Earlier use of the signed count with the fixed invisible word. |
| review | [R2569](../audits/reviews/Yin_R_A2569_v1.md#finding) | Independent check of the full statement and argument, all direct applications and the signed syllable attribution. |
