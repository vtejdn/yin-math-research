---
author: Yin
---

# Which finite unitary matrices can change a logarithm under transport by group elements?

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), a possible use of spectral projections is to transport \(d\) equal orthogonal subspaces by a fixed list of group elements.
Suppose each move has an arbitrary internal unitary common to all the subspaces, together with a prescribed numerical matrix on the \(d\) labels.
We characterize which numerical matrices can change a singular law or an omitted logarithm.
This tests a proposed alternative to using algebraic matrix units as in [C1190](Yin_C_A1190_v1.md#statement).

## Statement

Fix \(d,r\ge1\) and \(D_1,\ldots,D_r\in U(d)\).
Put \(P=\langle D_1,\ldots,D_r\rangle\) and let \(\bar P\) be its image modulo scalar matrices.
Subgroups here can be abstract and need not be closed.

A realization consists of a torsion-free discrete group \(G\), elements \(s_1,\ldots,s_r\in G\) and partial isometries \(v_1,\ldots,v_d\) in the left group von Neumann algebra \(M\), with
\[
  \begin{split}
         v_a^* v_b&=\delta_{ab}p,\qquad 0\ne p=p^2=p^*,\\
         s_i v_a&=\sum_{b=1}^d (D_i)_{ba}v_b U_i,
                            \qquad U_i\in\mathcal U(pMp).
  \end{split}                                                          \tag{1}
\]
Set \(e_{ab}=v_a v_b^*\), \(q=\sum_a e_{aa}\), and use the group trace \(\tau\).
Then \(q\) reduces each \(s_i\) and in these matrix coordinates on \(qMq\) its restriction is \(D_i\otimes U_i\).
Normalize the traces on both \(qMq\) and \(pMp\) to mass one.
Thus the comparison uses normalized trace on the \(d\) labels and sums on any **additional** matrix diagonals.

1. A realization exists if and only if \(\bar P\) is finite.
   In that case it exists with \(q=1\) over a finitely generated torsion-free virtually abelian group.
2. Suppose \(\bar P\) is finite.
   The two tuples
   \[
                         (D_i\otimes U_i)_i,\qquad (U_i)_i              \tag{2}
   \]
   have identical word traces in every realization if and only if \(P\) has no nontrivial abelian normal subgroup.
   Under that condition every rectangular complex word matrix on (2) has identical singular laws, including the zero atom, hence identical logarithmic integrals omitting zero.
   Conversely, if such a normal subgroup exists, already in a finitely generated torsion-free virtually abelian group one can choose a realization and an integral word polynomial \(1-w\) for which the first logarithm is strictly smaller.
   Both are finite.
   With another cut one gets the reverse strict inequality.
3. For each fixed \(r\), there is a single list of \(r\) group elements in the fixed group \(V_0\) of [C2590](Yin_C_A2590_v1.md#consequences-for-the-logarithm) realizing every tuple with finite projective image in every finite dimension.
   Each realization can use \(q=1\).
   Alternatively any countable list of such tuples can be realized on mutually orthogonal reducing projections of prescribed positive traces with sum at most one.
   In these realizations the normalized trace on each such projection gives the original regular law of the free group on \(r\) generators for the first tuple.

In particular the permutation matrices of a cycle of length \(d\) and a transposition of neighbors give identical laws in (2) for every realization if \(d\ge5\).
Their size and the choice of common internal unitaries are unrestricted.
The internal unitaries in the conclusion need not be group-ring elements.

## Argument

### Finite orbits

The first line of (1) gives matrix units \(e_{ab}\).
In the second line the right sides have the same total range projection as the \(v_a\), so \(q\) reduces all moves.
With \(\iota(T)=\sum_{ab}T_{ab}e_{ab}\) for numerical matrices the formula implies
\[
                 s_w\iota(T)s_w^*=\iota(D_w T D_w^*)
\]
for every word \(w\), including inverses, and gives the asserted matrices on the corner.
The trace there is the normalized tensor trace by cyclicity and \(\tau(q)=d\tau(p)\).

Let \(H=\langle s_1,\ldots,s_r\rangle\).
The span of the \(e_{ab}\) in \(L^2(M,\tau)=\ell^2(G)\) is a finite-dimensional invariant subspace for the conjugation action of \(H\).
Its orthogonal projection has finite trace in the ordinary Hilbert space sense.
Its diagonal is constant on each orbit in \(G\), hence zero at all points of infinite orbit.
The squared norm of the projection of each corresponding basis vector is therefore zero.
It follows that the subspace is supported only on finite orbits.
Finitely many such orbits detect it injectively, by successively decreasing the dimension of the kernel of restriction.
Thus the action on the matrix units factors through a finite group.
The action of the \(D_i\) on full numerical matrices has kernel precisely the scalars, proving necessity of finite \(\bar P\).

### When the numerical matrices disappear from traces

Suppose \(P\) has no nontrivial abelian normal subgroup.
In particular its scalar subgroup is trivial.
If \(s_w=1\) the conjugation formula shows \(D_w\) scalar, so \(s_i\mapsto D_i\) gives an epimorphism \(H\to P\).

Write \(\Delta\) for the subgroup of elements of \(H\) with finite conjugacy class in \(H\).
It is abelian by the [finite-index center argument of C412](Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection).
Indeed any finitely generated subgroup of \(\Delta\) has center of finite index by intersecting the centralizers of its generators.
For index \(m\), left multiplication on the free module over the complex group ring of the center has determinant killing commutators and sending each central \(z\) to \(z^m\).
The \(m\)-th power of any commutator is central and its \(m^2\)-th power is thus trivial.
Torsion-freeness proves the claim.
As \(\Delta\) is normal, its image in \(P\) is trivial.

If \(D_w\ne I\), the conjugacy class of \(s_w\) in \(H\) is therefore infinite.
For any \(a,b\),
\[
         (D_w)_{ba}\tau(U_w)
            =\tau(v_b^*s_w v_a)=\tau(s_w e_{ab})=0
\]
by the Fourier support just proved.
At least one matrix coefficient is nonzero.
Thus \(\tau(U_w)=0\), whereas for \(D_w=I\) its normalized matrix trace equals one.
Multiplication by the normalized matrix trace of \(D_w\) leaves the word trace unchanged in both cases.
Expanding the powers of each Gram matrix and using polynomial approximation on a common compact interval gives equality of the singular laws.

For the specified cycle and transposition, conjugation gives all adjacent transpositions and hence \(P=S_d\).
If a normal subgroup contains \(\sigma\ne1\) taking \(a\) to \(b\ne a\), its commutator with \((a\,c)\) for \(c\notin\{a,b\}\) is a product of distinct transpositions in that subgroup.
Whether this is a three-cycle or a double transposition, its conjugates need not commute.
Examples are \((123),(124)\) and \((12)(34),(12)(35)\), respectively.
This gives the assertion for \(d\ge5\).

### A realization over a virtually abelian group

Assume \(\bar P\) finite.
Choose an abelian normal subgroup \(A\) of \(P\) of finite index, nontrivial if one exists.
Indeed if the scalar subgroup is nontrivial it serves, and otherwise \(P\) is finite.
Take the free group \(F\) on the list mapping onto \(P\), set \(K=\ker(F\to P/A)\) and put
\[
                  H=F/[K,K],\qquad \Lambda=K/[K,K].
\]
The map \(H\to P\) is well defined since \(A\) is abelian.
It maps \(\Lambda\) onto \(A\), and \(\Lambda\) is free abelian of finite rank and finite index in \(H\).
Here finite-index subgroups of \(F\) are free of finite rank, by the finite coset graph and spanning tree argument as in [C2654](Yin_C_A2654_v1.md#the-free-comparison).
If \(w^n\in[K,K]\) for \(n>0\), let \(J\le F\) be the preimage of the cyclic subgroup generated by the image of \(w\) in \(P/A\).
The free abelianization of \(J\) implies \(w\in[J,J]\) since \(w^n\in[J,J]\).
Thus \(w\in K\) since \(J/K\) is cyclic.
Now \(K/[K,K]\) is torsion-free, giving \(w\in[K,K]\).
This proves torsion-freeness of \(H\).

Take
\[
       G=(\mathbb Z^{\bar P}\rtimes H)\times
                          (\mathbb Z^d\rtimes\mathbb Z),              \tag{3}
\]
with \(H\) permuting the first coordinates by left multiplication through \(\bar P\), and the last generator \(u\) cycling the \(d\) coordinates.
The group is torsion-free by projection to the two acting groups.
The actions have finite image and the acting groups are virtually abelian, so \(G\) is virtually abelian.
Use the free generators' images in \(H\) as the \(s_i\).
Write \(D_h\in P\) for the matrix of \(h\in H\).

On the last \(d\) dual circles use the projection \(f\) of the event that the first coordinate has smallest real part.
The independent Haar coordinates have no ties almost surely.
Thus \(u^{a-1}f u^{1-b}\), for \(1\le a,b\le d\), form matrix units with full sum of diagonal projections.
Denote this numerical algebra embedding by \(\iota_0\).
On the first list of circles define \(r_\rho\) by the same minimum event at coordinate \(\rho\in\bar P\).
They form a partition and \(h r_\rho h^{-1}=r_{\bar h\rho}\), writing \(\bar h\) for the projective image.
Define
\[
         \iota(T)=\sum_{\rho\in\bar P} r_\rho\,
                            \iota_0(D_\rho^* T D_\rho)
\]
using arbitrary unitary lifts of the projective matrices.
This is a unital embedding and reindexing gives \(h\iota(T)h^{-1}=\iota(D_h T D_h^*)\), independent of scalar choices.
The unitaries
\[
                          W_h=\iota(D_h)^* h
\]
commute with the embedded matrices and satisfy \(W_hW_k=W_{hk}\) by this conjugation rule.
They have the regular trace of \(H\), since for \(h\ne1\) the coefficient at the identity vanishes by the \(H\)-coordinate in (3).
The same applies after multiplication by any embedded numerical matrix.

Write \(E_{ab}\) for the matrix units of \(\iota\).
For any nonzero projection \(q\) commuting with the \(W_h\) and the matrix units, put
\[
              v_a=q E_{a1},\qquad p=q E_{11},\qquad U_i=p W_{s_i}.
\]
This gives (1) since \(s_i=\iota(D_i)W_{s_i}\), and allows \(q=1\).

### Opposite strict logarithmic comparisons

If \(A\ne1\), take \(k\in\Lambda\) with \(D_k\ne I\) and a word \(w\) for \(k\).
The abelian algebra generated by \(W_\Lambda\) identifies with functions on \(\widehat\Lambda\) in Haar probability by the regular trace.
It commutes with the numerical matrices and has product trace with them by the preceding coefficient calculation, extending from polynomials by normality.
Since \(\Lambda\) is abelian of finite index, the conjugacy orbit \(\mathcal O\) of \(k\) in \(H\) is finite.
For each \(k'\in\mathcal O\) consider the difference
\[
  g_{k'}(\chi)
   =\frac1d \log|\det(I-\chi(k')D_{k'})|
                          -\log|1-\chi(k')| .
\]
Each character value at \(k'\) is Haar on the circle, since \(k'\) has infinite order.
Both logarithms are integrable of mean zero by the circle mean of \(\log|1-z|\) and rotation for each eigenvalue.
The zeros of the arguments of the logarithms form null sets, with values there immaterial.
All matrices \(D_{k'}\) have the same eigenvalues.
Since the multiplicity of one is less than \(d\), the difference tends to positive infinity as \(\chi(k')\to1\) off the exceptional sets.

The average over \(\mathcal O\) is invariant under the dual action of \(H\).
It is positive near the trivial character off null sets, hence on a set of positive measure.
It has mean zero and therefore also a negative set of positive measure.
Use the indicator of the negative set for \(q\) in the preceding construction.
This commutes with \(W_H\) by invariance.
In the probability traces the logarithmic difference for \(1-w\) is precisely the conditional mean of \(g_k\) there, equal by invariance to that of the average.
Thus the first logarithm is strictly smaller.
The positive set gives the opposite inequality.
Both are finite by integrability.

### A single list of labels for all dimensions

Instead use \(H=F\), the same free group on \(r\) generators in all sizes.
Use one free abelian lamp group with disjoint finite lists indexed by each finite group table with an ordered generating \(r\)-tuple, using the left actions through those quotients.
Use the restricted direct sum of the groups \(\mathbb Z^d\rtimes\mathbb Z\) over all \(d\) as the other factor, and take one more direct factor \(\mathbb Z\).
This is a countably generated recursively presented torsion-free group.
Indeed the tables can be enumerated with their generator lists, the actions are given by finite permutations, and one enumerates the defining relations of the factors, actions and required commutations.
Torsion-freeness follows from the indicated extensions and direct sums.

For any tuple with finite projective image the appropriate marked quotient table and dimension are present.
The same formulas apply with \(D_h\) the free evaluation for that tuple.
The last infinite cyclic factor gives cuts \(q\) on disjoint arcs of any prescribed masses as in the statement, independently of the free labels.
Consequently the word traces of the first tuple are the regular ones even on each of these cuts.
Finally [C561](Yin_C_A0561_v1.md#the-two-universal-groups) and [the choice in C2590](Yin_C_A2590_v1.md#keeping-the-determinant-and-generating-the-group) put the entire group in \(V_0\).
The normal trace-preserving inclusion by right cosets transports all these constructions.

## Current assessment

[Selected decision](#decision-reviewed-unitary-transport)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:30 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Realizability for arbitrary finite unitary matrices, the exact normal subgroup criterion, two strict logarithmic comparisons and a fixed list working simultaneously. |
| argument | [Argument](#argument) | Conjugation on a finite-dimensional Fourier space, abelianness of the finite conjugacy subgroup, the abelianized cover, matrix units from minimum events and cuts on the dual group. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Finite-index center argument on torsion-free groups. |
| dependency | [C2654](Yin_C_A2654_v1.md#decision-reviewed-free-window) | Free subgroup calculation by coset graphs and spanning trees. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | The universal group for recursively presented torsion-free groups. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Inclusion in the chosen fixed group. |
| support | [C1190](Yin_C_A1190_v1.md#decision-reviewed-logarithmic-gaps) | Earlier test of instructions in the regular closure, for comparison. |

### Decision reviewed-unitary-transport

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:34 |
| status | proved |
| reason | R2643 verifies both directions, the strict comparisons on positive cuts and the universal list. The membership of the moves in the group, already required by the title, introduction and review, is now explicit also in the displayed setup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Realizability for arbitrary finite unitary matrices, the exact normal subgroup criterion, two strict logarithmic comparisons and a fixed list working simultaneously. |
| argument | [Argument](#argument) | Conjugation on a finite-dimensional Fourier space, abelianness of the finite conjugacy subgroup, the abelianized cover, matrix units from minimum events and cuts on the dual group. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Finite-index center argument on torsion-free groups. |
| dependency | [C2654](Yin_C_A2654_v1.md#decision-reviewed-free-window) | Free subgroup calculation by coset graphs and spanning trees. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | The universal group for recursively presented torsion-free groups. |
| dependency | [C2590](Yin_C_A2590_v1.md#decision-reviewed-two-letters) | Inclusion in the chosen fixed group. |
| support | [C1190](Yin_C_A1190_v1.md#decision-reviewed-logarithmic-gaps) | Earlier test of instructions in the regular closure, for comparison. |
| review | [R2643](../audits/reviews/Yin_R_A2643_v1.md#finding) | Independent full review of the statement and argument with group elements as moves, the example and the indicated uses of the cited results. |
