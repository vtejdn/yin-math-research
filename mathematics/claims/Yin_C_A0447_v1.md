---
author: Yin
---

# Rank jumps and failure of recovery for kernel projections

The problem with passing from finitely presented groups to general groups in [A0001](../tasks/Yin_T_A0001_v1.md#contract) is a possible increase of kernel dimension in a marked limit.
We show that this possibility has a separate consequence for [A0003](../tasks/Yin_T_A0003_v3.md#contract).
If a failure of integrality can occur only in such limits, it produces a projection that cannot be recovered even with arbitrary complex constants in a division closure over any overgroup of the same word problem degree.

## Statement

Let \(\mathsf A\) be complex strong Atiyah for every torsion-free discrete group, and \(\mathsf A_{\rm fp}\) the same assertion restricted to finitely presented torsion-free groups.
Use \(\mathsf R\) for complete deletion of the local test in A0003, so that \(D_{\mathbb C}(G)\) equals the actual regular closure for every finitely generated torsion-free group.
Let \(\mathsf C\) mean that each positive integral group-ring matrix \(Y^*Y\) on each such group has kernel dimension computable in that group's word problem.
Here \(Y\) has integral group-ring entries, the matrix trace is unnormalized, and the algorithm can depend on the individual matrix and group.
Then
\[
  \boxed{\quad\mathsf A
        \ \Longleftrightarrow\ (\mathsf A_{\rm fp}\ \text{and}\ \mathsf R)
        \ \Longleftrightarrow\ (\mathsf A_{\rm fp}\ \text{and}\ \mathsf C).\quad} \tag{1}
\]

In fact a failure of \(\mathsf A\) has one of the following consequences, possibly both.

* There is a finite list of word equalities and inequalities, realized by a torsion-free marking, and a positive integral matrix in the marked letters, such that **every** torsion-free realization of that list has nullity strictly between \(1/4\) and \(3/4\).
  In particular there is a finitely presented torsion-free group containing a realization.
* For every oracle \(X\ge_T0'\) there is a finitely generated torsion-free group \(J_X\) with word problem \(B_{J_X}\equiv_T X\) and a positive integral matrix \(T_X\) of nullity \(\eta_X\) such that
  \[
                 X\oplus\eta_X\equiv_T X'.                          \tag{2}
  \]
  The matrix can be given by the same finite expression in the markings for all \(X\).
  Its kernel projection belongs to the actual regular closure but does not belong to matrices over \(D_{\mathbb C}(L)\) for any finitely generated torsion-free overgroup \(L\ge J_X\) with \(B_L\le_T X\).
  In particular complete deletion fails on \(J_X\).

In (2), a real is used via arbitrarily accurate rational approximations.
The decoding uses the join with \(X\).
The second alternative has a further spectral conclusion.
For the trace spectral measure \(\mu_X\) of \(T_X\) there is **no** \(X\)-computable sequence of positive rationals \(r_j\) with
\[
                        \mu_X((0,r_j])\le2^{-j}\quad(j\ge1).
                                                                    \tag{8}
\]
In particular
\[
                     \int_{(0,1]}-\log t\,d\mu_X(t)=\infty .         \tag{9}
\]
Consequently \(\mathsf A_{\rm fp}\) and individual finiteness of the integral in (9) for all positive integral matrices over finitely generated torsion-free groups of word problem degree \(0'\) suffice for \(\mathsf A\).
No uniform lower bound for determinants, even at fixed size, is needed in this implication.
We write \(X'\) for the diagonal halting set relative to \(X\) and \(0'\) for the ordinary halting set.

There is also a continuity conclusion.
Use the space of torsion-free groups on any fixed finite marking, with neighborhoods given by finitely many word tests, allowing redundant generators.
If \(\mathsf A\) fails but \(\mathsf R\) holds, the nullity function of **every fixed complex group-ring matrix** on this space is continuous.
Under \(\mathsf C\) in place of \(\mathsf R\) we get the same conclusion for rational matrices.
In either case, for the indicated coefficients the decreasing moments in (3) below converge uniformly on the whole marked space at fixed matrix.
No modulus uniform in the matrix is asserted.

## Argument

### Word tests and traces

For a fixed matrix \(Y\) on \(d\) marked generators choose an integer \(D>\|Y\|^2\) by using the sum of absolute values of its formal coefficients.
At a torsion-free marking \(Q\), put
\[
                         h_j(Q)=\operatorname{tr}
                         \big((I-Y^*Y/D)^j\big).
                                                                    \tag{3}
\]
They decrease to \(\nu_Q(Y)\) by spectral calculus.
Each depends on a finite set of word tests, so the nullity is upper semicontinuous.
If the markings are uniformly decidable in \(X\) and the coefficients computable in \(X\), their nullities are uniformly upper semicomputable in \(X\).
For integral coefficients one can compute every individual moment exactly by word tests.

Markings can be encoded by binary sequences giving membership in the kernel of the free group map.
Normality and the torsion-free condition are closed conditions given by effectively enumerable forbidden finite patterns, as in [C414](Yin_C_A0414_v1.md#choosing-a-single-low-oracle).
Thus the space is compact.
An effectively closed subset is empty exactly when the corresponding computable tree of prefixes has an empty level.
In particular \(0'\) decides emptiness and can select a marking in every nonempty effectively closed subset by successively extending prefixes.
For finite word tests alone any consistent list is realized in a recursively presented torsion-free group.
Take the universal torsion-free quotient with just the listed equalities as relators.
It maps onto the given realization, so preserves the inequalities.
Use [Chiodo's construction in C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) to embed this group in a finitely presented torsion-free group.
All nullities for the original subgroup are preserved by the right coset decomposition of the regular representation.

### A single matrix for a sequence of nullities

We give a construction needed for both conclusions.
Suppose \(P\) is a finitely generated torsion-free group with a projection \(p\in D_{\mathbb Q}(P)\) of trace \(1/2\).
Suppose \(Q_j\), \(j\ge0\), is any sequence of torsion-free groups on the same number \(d\) of marked generators.
Let \(Y\) be a fixed square complex group-ring matrix on those letters.
There are a finitely generated torsion-free group \(J\) and a positive matrix \(T\) over \(\mathbb CJ\) with
\[
                 \nu_J(T)=n+\frac14\sum_{j\ge0}2^{-j}\nu_{Q_j}(Y)    \tag{4}
\]
for a fixed integer \(n\) specified below.
If the word problems of the sequence and of \(P\) are uniformly decidable in \(X\), then \(B_J\le_T X\).
One can require equality of degrees.
When \(Y\) has rational coefficients \(T\) can be taken to be the Gram matrix of an integral matrix.
The formula for \(T\) in the markings depends on \(Y\), \(d\) and the fixed expression for \(p\), independently of the sequence and the oracle.

#### Making the groups available at prescribed distances

Use the construction of [C413](Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances) with \(Q_j\) assigned to distance \(2j+1\).
We spell out the uniform word problem bound, which matters for (2).
For each \(Q\) with marked elements \(h_1,\ldots,h_d\) form the HNN extension of \(Q*F(a,x)\) sending
\[
             x,\ a^{-i}xa^i\ (1\le i\le d)
                  \quad\text{to}\quad
             a,\ h_i x^{-i}a x^i\ (1\le i\le d)
\]
in order by conjugating by \(y\) on the right, so \(y^{-1}xy=a\).
Projection onto \(F(a,x)\) exhibits both lists as free bases of their subgroups.
The [normal form and word tests](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) work for this finite range just as for two indices.
In the first associated subgroup test that each \(x\)-run is at a prefix \(a\)-exponent in \(\{0,-1,\ldots,-d\}\) and that the total \(a\)-exponent is zero.
In the second interchange \(x,a\) in the projected word and test the recovered lift in the base.
This gives a two-generator group \(V(Q)\) containing \(Q\), torsion-free by the tree fixed-point argument for finite cyclic subgroups.
Each \(h_i\) is a fixed word in \(x,y\), obtained by solving its displayed relation.
Each of \(x,y\) generates an infinite cyclic retract by killing the other one, with the corresponding value for \(a\) and with \(Q\) killed.

Use generators \(c_l\), \(l\in\mathbb Z\).
At each pair \(l<r\) of opposite parities put the relations of \(V(Q_{(r-l-1)/2})\) on \(c_l,c_r\), and impose no other relations.
For each finite interval the two parity lists separately generate free retracts by killing the opposite parity.
On adjoining an endpoint form the amalgam of its incident pair groups over the endpoint generator, then amalgamate this group to the previous interval over the free subgroup of the neighbors.
These are precisely the presentations just described, since the incident groups inject and the neighbor list generates a free retract on both sides.
They are torsion-free by the tree fixed-point argument.
Every membership test in these successive amalgams is decidable with rewriting.
Apply the explicit retraction onto the amalgamated subgroup and test equality to its image within the factor in question.
If equality holds the retraction supplies the word, and otherwise membership fails.
The ordinary amalgam normal form thus solves the word problem by induction, uniformly in the finite interval.

Pass to the union and adjoin the shift \(s\) with \(s^{-1}c_l s=c_{l+1}\).
The resulting group \(B=\langle b,s\rangle\), \(b=c_0\), is torsion-free.
A word with net shift zero uses only one finite interval on moving the shifts to the end, so the preceding word test gives the required bound.
Put \(v=s^{-2}\) and \(y'=s^{-1}bs\).
Then \(b,v^j y'v^{-j}\) give the prescribed marked copy of \(V(Q_j)\).

Substitute the fixed words for \(h_i\) in \(Y\) and apply [the linearization in C413](Yin_C_A0413_v1.md#a-fixed-linear-pencil).
Each multiplication by \(x\) uses the new equation \(x u-w=0\) and each multiplication by \(x^{-1}\) uses \(x w-u=0\) with new output \(w\).
Use the same construction for \(y\).
All added coordinates are recovered from the original kernel vector by a bounded linear construction with bounded coordinate inverse.
Thus for some fixed \(n\) and complex \(n\)-square matrices \(A_0,A_1,A_2\),
\[
             \nu_B(A_0+bA_1+v^j y'v^{-j} A_2)=\nu_{Q_j}(Y).         \tag{5}
\]
The three coefficient matrices are rational when \(Y\) is rational.

#### The two endpoint conditions

Take
\[
                        J_0=(P\wr\mathbb Z)\times B ,
\]
using restricted lamps and shift \(t\), and put \(p_0\) at the origin.
It and its translates are commuting projections with joint trace given by independent fair bits.
Indeed different lamps give tensor factors and a nonzero shift has zero trace.
The algebra generated by these projections, \(t\) and \(\mathcal N(B)\) therefore has the [independent lamp representation of C248 v2](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions).
At site \(k\) write \(s_k\in\{0,1\}\) for the value of \(p_0\), with \(t\) acting by \((t\xi)_k=\xi_{k-1}\).
The other factor acts by its regular representation at every site.
The trace is the expected trace of the diagonal at site zero.

Use four columns of size \(n\) at each site, denoted by \(u_k,w_k,\lambda_k,\mu_k\), with equations
\[
 \begin{split}
       s_k(u_{k+1}-v u_k)&=0,\qquad s_k(w_{k+1}-v w_k)=0,\\
                w_k-y' u_k-s_{k-1}\lambda_k&=0,\\
           (A_0+bA_1)u_k+A_2w_k-s_k\mu_k&=0 .                       \tag{6}
 \end{split}
\]
This is one square matrix over \(D_{\mathbb C}(J_0)\), using \(p_0(t^{-1}-v)\) and \(t p_0 t^{-1}\) for the first differences and preceding bit, respectively.
All its entries are bounded.

Declare edge \(k\) open if \(s_k=1\).
Almost surely the line splits into finite intervals.
An interval from \(i\) to \(i+j\) has \(j\) open edges between the two closed boundary edges.
The first equations propagate \(u,w\) by \(v\).
At the left endpoint the equation on \(w\) requires \(w_i=y'u_i\), and at the right it has become \(w_{i+j}=v^jy'v^{-j}u_{i+j}\).
The final equation at the right therefore gives exactly (5) on \(u_{i+j}\).
All auxiliary entries are determined except the \(n\) entries of \(\lambda_i\) and the \(n\) entries of \(\mu_{i+j}\).
This holds for \(j=0\) too.
The kernel on this block has dimension \(2n+\nu_{Q_j}(Y)\) by the bounded parametrization and its coordinate inverse.
The row and column decomposition includes the zero propagation rows at the closed edges.

An interval with \(j\) open edges begins at a specified site with probability \(2^{-j-2}\).
Summing over the \(j+1\) possible locations of the origin in it adds the diagonal traces to the whole block dimension.
The same measurable projection and stationarity argument as in C248 v2 gives
\[
              \sum_{j\ge0}2^{-j-2}\big(2n+\nu_{Q_j}(Y)\big)
                            =n+\tfrac14\sum_{j\ge0}2^{-j}\nu_{Q_j}(Y).
\]
Use the finite Schur realization of the projection entries with their actual inverses, as in [C248 v2, (7)](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices).
The enlarged matrix over the group ring has precisely this nullity, since the auxiliary diagonal block is invertible in affiliated matrices.
Clear integer denominators if the entries are rational, then take the positive Gram matrix to get \(T\).

All group operations preserve finite generation and torsion-freeness.
The word problem of \(J_0\) has the claimed bound by the finite lamp normal form and the word test above.
To prescribe degree exactly \(X\) take the direct product with [the array group \(L_X\) of C248 v2](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths), using the nonnegative indices of \(X\subseteq\mathbb N_0\).
Its word problem is decidable in \(X\) by the finite array law, and the commutator in (4) there decides membership in \(X\) by a word test because the central generator has infinite order.
The matrix is unchanged on this inclusion.
This proves (4).

#### Extracting the individual values

Suppose \(X\) computes the coefficients of \(Y\) and uniformly decides the marked word problems of the sequence.
If the real in (4) is computable in \(X\), then the whole sequence \(\nu_{Q_j}(Y)\) is **uniformly** computable in \(X\).
Indeed the values are nonnegative, bounded by the fixed input size and uniformly upper semicomputable by (3).
For each \(j\) the weighted sum in (4), including the constant and with the \(j\)-th term omitted, is upper semicomputable uniformly in \(j\) by the geometric tail bound.
Subtract this upper approximation from a lower approximation to the full sum and divide by \(2^{-j-2}\) to get the missing lower approximation.
In particular the sequence is uniformly computable in the join of \(X\) with the real in (4), without any separation between the individual real values.
Conversely the real is computable in \(X'\), since the individual upper approximations, and hence the sum with its known tail bound, are computable from above in \(X\).
One can decide strict upper comparisons of the limiting sum to rational numbers using the jump and bisect.

### Encoding a discontinuity

Suppose there is a marking \(Q\), a sequence \(R_l\) of torsion-free markings and rationals \(a<b\) with
\[
 \begin{gathered}
     R_l\text{ agrees with }Q\text{ on the first }l\text{ word tests},\\
                 \nu_{R_l}(Y)<a<b<\nu_Q(Y) .                       \tag{7}
 \end{gathered}
\]
Use a computable ordering of the words, starting at index one.
Assume that \(X\) computes the coefficients of \(Y\), the word problem of \(P\), and the word problems of \(Q\) and the sequence \(R_l\) uniformly.
Let \(Q_j=Q\) if the \(j\)-th program with oracle \(X\) on input \(j\) never halts, and \(Q_j=R_l\) if it first halts at step \(l\ge1\).
These markings have word problems uniformly decidable in \(X\).
On a word of index \(k\), simulate only \(k\) steps.
If halting has not yet occurred then every possible later choice agrees on this word with \(Q\).

Consequently (4) gives one matrix on one group of degree \(X\).
Its nullity together with \(X\) computes all the individual nullities uniformly.
Comparing to the midpoint of \(a,b\) decides the diagonal halting set by (7).
This proves (2) for this choice of data and oracle.
The jump is not computable in \(X\), by running a program halting just when a proposed decision says it does not halt on its own index.
By [C446, (1)](Yin_C_A0446_v1.md#statement) the projection cannot be recovered in any of the stated overgroups with arbitrary complex coefficients.
It belongs to matrices over the regular closure by [matrix regularity](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
This refutes complete deletion on the constructed group by the [regular-closure criterion](Yin_C_A0131_v1.md#decision-group-algebra-criterion).
In fact at least one entry of the projection gives an affiliated witness for the unrestricted equation outside the division closure.

### From any failure to the two alternatives

Suppose \(\mathsf A\) fails.
There is then a group \(P\) as required for (4) whose word problem is computable in \(0'\).
Indeed [C414, (4)](Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) gives such a group \(F_e\) and an actual projection \(p_e\) of trace \(1/2\) at the first successful index.
Fix this index once under the failure hypothesis.
No effective recognition of the first successful index is needed.
The word problem bound here uses the low selector in that result.

By [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) choose a fixed positive integral square matrix \(Y\) and a torsion-free marking on which \(\nu(Y)=1/2\).
This use of the range theorem allows the initial failure to occur at an arbitrary complex matrix with irrational rank.
Taking \(j\) large in (3) gives a nonempty effectively closed class
\[
            h_j(Q)\le 5/8,\qquad h_k(Q)\ge 1/2\quad(k\ge1).
\]
Choose \(Q\) in it using \(0'\).
In particular \(\nu_Q(Y)\ge1/2\), and on an entire cylinder about \(Q\) we have \(\nu(Y)\le5/8\) by retaining the finitely many tests in \(h_j\).

If the first alternative in the statement fails, every smaller cylinder about \(Q\) within this one contains a torsion-free marking with \(\nu(Y)\le1/4\).
Otherwise that cylinder and \(Y\) would give precisely the forbidden finite pattern.
For each \(l\) prescribe the original cylinder and agreement on the first \(l\) words, and search over \(k\) for a nonempty class with those prescriptions and \(h_k<1/3\).
For a fixed \(k\) the extra condition just selects finitely many allowed patterns, because the moment is rational and computed from a finite list.
Thus \(0'\) decides nonemptiness and chooses a point \(R_l\) on success.
The search terminates because of the marking of nullity at most \(1/4\).
This gives a uniformly \(0'\)-decidable sequence of markings satisfying (7) for \(a=1/3\), \(b=5/12\).
The construction uses no effective approximation from below to their nullities.

These data now work for **every** \(X\ge_T0'\) in the preceding encoding.
Only the prescribed markings and the final auxiliary group for the degree vary with \(X\).
The matrix in (4) can be taken positive integral with the same formal coefficients and words in every case.
This gives the second alternative.

If \(\mathsf A_{\rm fp}\) holds, the first alternative is impossible by the embedding in a finitely presented torsion-free group.
The second refutes \(\mathsf C\) and \(\mathsf R\).
Conversely \(\mathsf A\) implies \(\mathsf A_{\rm fp}\) and \(\mathsf C\) immediately, and implies \(\mathsf R\) by [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion).
This proves (1).

### How much positive spectrum must accumulate at zero

In the second alternative the matrix and its norm bound are fixed by finite integral data.
If (8) held, take a fixed integer \(D>\|T_X\|\) and write \(N\) for the matrix size.
For any \(j\), shrink \(r_j\) to at most \(D/2\).
The difference between \(\operatorname{tr}((I-T_X/D)^k)\) and the nullity is nonnegative and at most
\[
                         2^{-j}+N(1-r_j/D)^k .
\]
This follows by splitting the integral over the strictly positive spectrum at \(r_j\).
Choose \(k\) computably to bound the last term by \(2^{-j}\) and evaluate the moment by the word problem.
This contradicts (2) and proves (8).

More generally, suppose \(w:(0,1]\to[0,\infty)\) is nonincreasing and \(X\) can supply for each integer \(n\ge1\) a positive rational \(t_n\le1\) with \(w(t_n)\ge n\).
Its integral against the measure on \((0,1]\) must be infinite.
Otherwise fix an integer \(C\ge1\) at least this integral.
Then \(r_j=t_{C2^j}\) works in (8).
The choice of this one finite constant needs no uniform computation from the matrix.
Taking \(w=-\log\) and \(t_n=2^{-2n}\) gives (9).
This divergence concerns the strictly positive spectrum.
The individual logarithmic implication is also the argument of [Löh and Uschold, arXiv v4, Lemma 5.5 and Theorem 5.7](../literature/pdf/LU23--arxiv-v4.pdf#page=17) and [Remark 5.9](../literature/pdf/LU23--arxiv-v4.pdf#page=18).
We checked those passages for the distinction between an individual bound and an algorithm finding one.
Here the same direct calculation with (8) applies to the wider family of weights just specified.
It is stronger than merely having no positive lower bound shared by a family of determinants, as illustrated by [C434](Yin_C_A0434_v1.md#statement) where each individual matrix has a summable inverse.
If \(\mathsf A_{\rm fp}\) holds and \(\mathsf A\) fails, the first alternative has already been excluded, so \(X=0'\) in the second gives the claimed obstruction to individual finiteness.

### Continuity when projections can be recovered

Continue to assume failure of \(\mathsf A\), retaining \(P,p\).
If the nullity of a fixed complex matrix is discontinuous at a torsion-free marking, its upper semicontinuity by (3) gives (7) with suitable rational thresholds and a sequence.
Replace a rectangular matrix by its positive Gram matrix to get a square input with the same nullity.
Choose any oracle \(X\) large enough for these countably many data, including the complex coefficients, for example their join with \(0'\).
The argument at (7) now contradicts \(\mathsf R\), or \(\mathsf C\) if the input coefficients are rational.
This proves the continuity assertions.
If the limit is continuous, the open sets on which \(h_j-\nu<\epsilon\) form an increasing cover of the compact marked space for each fixed \(\epsilon>0\).
A finite subcover proves uniform convergence.

### Scope and provenance

The main investigation for Yin on 13 December 2026 UTC developed the simultaneous computation in (4)–(7) to distinguish a failure forced by finite word data from one visible only through a limit.
The key implication here is that complete deletion rules out the second mechanism as the only source of noninteger ranks.
The proof also rules it out if the individual computability assertion \(\mathsf C\) holds.
The assertions do not establish \(\mathsf A_{\rm fp}\), \(\mathsf C\) or \(\mathsf R\).
A finite word pattern forcing noninteger nullity is a mathematical condition on every realization of the pattern.
The proof gives no finite algorithm for verifying that universal lower bound.

## Assessment history

### Decision rank-jumps

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:12 |
| status | open |
| reason | The sequence construction and the resulting universal dichotomy and implications await independent review including the complex trace input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (1), the robust finite pattern or full jump (2), the fixed positive integral matrix, impossibility of recovery, (8)–(9), the implication from individual finiteness and both continuity conclusions. |
| argument | [Proof](#argument) | Whole argument including all word problem bounds, the array and interval matrix, exact trace, coding, diagonal halting set, individual versus uniform computation, the punctured measures and the approximation step. |
| dependency | [Complex trace computation](Yin_C_A0446_v1.md#statement) | Computable trace of any recovered kernel projection with arbitrary complex constants, including in the indicated overgroups. |
| dependency | [Half projection and markings](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Closed classes and word problems, the group and half-trace rational projection of (4) at a successful selected index. |
| dependency | [Range and interval calculations](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Positive integral witness even for a complex failure, independent lamps, array group, interval trace and exact Schur realization. |
| dependency | [Orbit and finite patterns](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Torsion-free quotients, Chiodo embedding, normal forms for the two-word and odd-distance constructions, and linearization including inverse letters. |
| dependency | [Subgroup extension](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of ranks, projections and actual inverses. |
| dependency | [Matrix regularity](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Kernel projections in matrices over the actual regular closure. |
| dependency | [Unrestricted witnesses](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of complete deletion with equality of the two closures and its consequence under strong Atiyah. |
| support | [Positive rational determinants](Yin_C_A0434_v1.md#decision-reviewed-rational-determinants) | The distinction between an individual divergent integral and a family of small positive values. |
| support | [Computability and determinant class](../literature/pdf/LU23--arxiv-v4.pdf#page=17) | Löh and Uschold, arXiv v4, Lemma 5.5, Theorem 5.7 and Remark 5.9 on pp. 17–18 for the known individual logarithmic implication. |

### Decision reviewed-rank-jumps

| Field | Value |
| --- | --- |
| date | 2026-12-13T06:25 |
| status | proved |
| reason | The full independent review verifies the group construction with the lift test in both HNN subgroups, the simultaneous computation of the nullities, the dichotomy, the two implications in (1) and the near-zero estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (1), the robust finite pattern or full jump (2), the fixed positive integral matrix, impossibility of recovery, (8)–(9), the implication from individual finiteness and both continuity conclusions. |
| argument | [Proof](#argument) | Whole argument including all word problem bounds, the array and interval matrix, exact trace, coding, diagonal halting set, individual versus uniform computation, the punctured measures and the approximation step. |
| dependency | [Complex trace computation](Yin_C_A0446_v1.md#statement) | Computable trace of any recovered kernel projection with arbitrary complex constants, including in the indicated overgroups. |
| dependency | [Half projection and markings](Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Closed classes and word problems, the group and half-trace rational projection of (4) at a successful selected index. |
| dependency | [Range and interval calculations](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Positive integral witness even for a complex failure, independent lamps, array group, interval trace and exact Schur realization. |
| dependency | [Orbit and finite patterns](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Torsion-free quotients, Chiodo embedding, normal forms for the two-word and odd-distance constructions, and linearization including inverse letters. |
| dependency | [Subgroup extension](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of ranks, projections and actual inverses. |
| dependency | [Matrix regularity](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Kernel projections in matrices over the actual regular closure. |
| dependency | [Unrestricted witnesses](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of complete deletion with equality of the two closures and its consequence under strong Atiyah. |
| support | [Positive rational determinants](Yin_C_A0434_v1.md#decision-reviewed-rational-determinants) | The distinction between an individual divergent integral and a family of small positive values. |
| support | [Computability and determinant class](../literature/pdf/LU23--arxiv-v4.pdf#page=17) | Löh and Uschold, arXiv v4, Lemma 5.5, Theorem 5.7 and Remark 5.9 on pp. 17–18 for the known individual logarithmic implication. |
| support | [Dini's theorem](../literature/pdf/Feld16.pdf#page=1) | Pointwise decreasing continuous functions with a continuous limit on a compact metric space, proved directly in the last step. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0389_v1.md#rank-jumps) | All statements, assumptions, proofs and inputs, including the individual word algorithms, spectral measures, Dini argument and comparison with determinant class. |

## Current assessment

[Selected decision](#decision-reviewed-rank-jumps)
