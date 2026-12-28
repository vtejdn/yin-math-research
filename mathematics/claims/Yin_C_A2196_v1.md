---
author: Yin
---

# No effective rate for the decay of rank losses under failure of integrality

I obtained this project deduction for Yin on 28 December 2026 UTC on [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The [summability estimate of C2195](Yin_C_A2195_v1.md#powers) gives \(n d_n\to0\) along positive powers.
An effective rate for **each** matrix would already imply integral rank.
One can prescribe very late values of \(n\) at little cost by arranging that a specified string of \(k\) independent bits occurs exactly once every \(2^k\) steps.

## Statement

### Two scopes

Use the [two scopes of C2174](Yin_C_A2174_v1.md#two-scopes).

| Integrality question for complex group-ring matrices | Base groups \(J\) to test |
| --- | --- |
| All finitely presented torsion-free groups | The universal finitely presented torsion-free \(U\) there |
| All torsion-free groups | All finitely generated torsion-free groups |

Over \(J\times F(v,x,y)\), with \(F\) free on the indicated generators, use a fixed rectangular integral matrix.
Allow \(x,y\) just once each and at most two occurrences of \(v^{\pm1}\) in total.
One can require each occurrence to have coefficient \(1\) or \(-1\) in its own position with no other terms in that entry and at most three signed terms per row and per column.
For \(n\in\mathbb Z\) let \(d_n\) be the increase in regular nullity after imposing just
\[
                        [y,v^n x v^{-n}]=1
\]
on the free factor.
Use the group trace summed on the input coordinates.

In either row the following statements are equivalent.

1. The indicated integrality assertion holds.
2. On each test \((n d_n)_{n\ge1}\) has a computable rate of convergence to zero, allowed to use the ordinary halting set \(0'\).
   Thus there exists a total \(0'\)-computable function \(m(k)\) such that \(n\ge\max(1,m(k))\) implies \(n d_n\le 2^{-k}\).
3. On each test there is a positive rational sequence \(w(n)\to\infty\), computable **without** an oracle, for which \(n w(n)d_n\) is bounded on \(n\ge1\).
4. On each test \(d_n=0\) for all sufficiently large positive \(n\).

The equivalence also holds if the only positive indices tested in 2–4 are \(N_j=2^{j+2}\), \(j\ge0\).
For 3 on this subsequence it suffices to define \(w\) on the subsequence.
The second row also tests complete deletion in A0003 by [C2090](Yin_C_A2090_v1.md#statement).
These equivalences do not decide integrality.

### A prescription under failure

If integrality fails in a row, take any subset \(D\subseteq\mathbb N_0^2\) with at most one \(j\) for each \(l\) such that \((l,j)\in D\).
In the first row assume its complement is computably enumerable.
There is one such matrix with
\[
                \boxed{\quad
                 N_j d_{N_j}=\tfrac12\sum_{l:(l,j)\in D}2^{-l-2},
                      \qquad d_n=0\quad(n\notin\{N_j:j\ge0\}).\quad}  \tag{1}
\]
In particular \(\sum_{n\ge1} n d_n\le1/4\) on these examples.

In the first row under failure a **single** test has all the following properties simultaneously.

* There is no \(0'\)-computable rate even on the subsequence \(N_j\).
  For every positive rational \(w(n)\to\infty\) with a \(0'\)-computable rate of divergence, the values \(N_j w(N_j)d_{N_j}\) are unbounded.
* The set of \(j\) such that \(d_{N_j}=0\) is \(\Pi^0_2\)-complete for computable many-one reductions, hence not enumerable in \(0'\).
  No \(0'\)-computable strictly positive rational lower bound on the positive \(d_{N_j}\), even depending on \(j\), works with only finitely many exceptions.

In the second row, for **any** prescribed positive numbers \(\epsilon_n\to0\) one can make \(N_j d_{N_j}/\epsilon_{N_j}\) unbounded.
A single test also suffices to defeat all weights with a \(0'\)-computable rate of divergence.
The group of the second row can depend on the prescription.

## Argument

### Fixed algebraic resources

Under failure use [C2189, attaining the bound](Yin_C_A2189_v1.md#attaining-the-bound).
There is a finitely generated torsion-free group with a projection \(b\) of trace \(1/2\) in the rational-coefficient regular closure, and after adjoining a free generator \(s\) one has \(V=(1-b)sb\) of rank \(1/2\) with square zero.
The group can be recursively presented in the first row.
Here the regular closure means the actual \(*\)-regular closure in the affiliated ring.
All its elements use only finitely many rational operations, adjoints and relative inverses.
The two projections \(b,1-b\) are the initial and final projections of \(V\), so
\[
                  H=V+V^\dagger,\qquad H^2=1,\quad HbH=1-b
\]
with \(V^\dagger\) the relative inverse.
We will use copies of this group and a separate independent copy of \(V\) in the last step.

We recall two operations and specify their realization since both parameters of \(D\) will be read inside a **fixed** matrix.

* Given a sequence of cyclic groups with one generator each, one may evaluate these marks as one fixed word on \(a,u^j c u^{-j}\) for \(j\ge0\) in a single finitely generated torsion-free group.
  This is [C447, the pair construction](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances).
  For an array indexed by \(l,j\) the [two shifts in C2174](Yin_C_A2174_v1.md#two-decisions-at-one-interval-length) give the marks by a fixed word on \(u^l a u^{-l},z^j c z^{-j}\).
  Apply this to marks generating infinite cyclic groups for \((l,j)\in D\) and trivial groups otherwise.
  These presentations are uniformly recursive in the first row by adding the trivializing relation when a pair is enumerated in the complement.
* Copies of independent bits are realized on the direct sum of lamp groups with the product trace, using \(b\) in each.
  Permutations of the indices can be realized by a free group of shifts acting on that direct sum in a semidirect product.
  A nonzero power of a free generator has zero trace against the lamp algebra, even for an action with finite orbits.
  Use an infinite orbit for a shift \(S\) reading consecutive independent observations and write \(e_i=S^{-i}e S^i\) for observation \(e\) at \(i\).
  The convention can always be arranged by the direction of the shift.

All finite sums, products and relative inverses are taken in the resulting affiliated algebras.
Embedding a subgroup preserves these operations and traces by right coset decomposition.

### Two uses of the next marked site

For a nontrivial marker \(e\) on independent sites let
\[
             M=S(1-e),\qquad W=e(1-M)^{-1} S e .
\]
This is the [next marker calculation of C1916](Yin_C_A1916_v1.md#reading-one-value).
On a cylinder with a marker at zero and the next marker at \(h>0\), \(W\) acts by \(S^h\).
Indeed the inverse is a finite geometric sum on each prescribed length before a marker.
More explicitly, on each projection \(q\) killed by \(M^h\), the identity
\((1-M)\sum_{i<h}M^i q=q\) puts it in the range support.
Such projections exhaust the identity by independence.
Hence \(1-M\) has full rank and is an affiliated unit.
The starting and ending cylinders for the first return each partition \(e\) almost surely, since the preceding marker is unique as well.
Thus \(W\) is unitary in that corner.

If \(u\) is a group element in an independent factor, replace \(S\) by \(S u\) to obtain \(W_u\).
On the same cylinders the return has factor \(u^h\), so \(W^*W_u\) reads \(u^h\) in the initial corner.
Use \(u^{-1}\) as a correction to read \(u^{h-1}\).
We may use \(u\) even if other elements of its factor do not commute with it.
The output is a sum on the orthogonal initial cylinders and can be extended by the identity off \(e\).
This gives a finite expression in the regular closure for a variable power.

For the other use, take two independent bit streams with the same shift \(S\), each indexed by \(\mathbb Z\).
At site zero let \(e\) be the projection of disagreement and \(e_+\le e\) that of the ordered outcome \((1,0)\).
The projection onto the event that the **first** disagreement at indices \(i\ge0\) is of type \(+\) is in the regular closure.
Indeed \(W^* e_+ W\) equals \(e\) times the event for the first disagreement at \(i\ge1\).
Let \(H\) act on the first bit at zero as above.
It interchanges \(e\) and \(1-e\) by conjugation and commutes with the later bits.
Consequently
\[
                            e_+ + H W^* e_+ W H                       \tag{2}
\]
is the desired projection.
The calculation is an affiliated identity, verified on the partition by the later first disagreement, so \(H\) need not be a bounded unitary.
The probability is \(1/2\), and interchanging the streams sends (2) to its complement because ties forever have probability zero.

### A permutation with exactly one return in each period

For each \(i\ge0\), take \(2^i\) independent pairs of entire streams, numbered \(a=0,\ldots,2^i-1\).
Use the same lamp group at every bit.
Let \(b_i\) be (2) for the pair at \(a=0\).
Use a permutation \(t\) advancing \(a\) at each level, with the two streams interchanged exactly at wraparound.
It fixes the stream coordinate.
In particular on the abelian algebra of the bits
\[
         t^{2^i} b_i t^{-2^i}=1-b_i,\qquad
                  t^{2^{i+1}} b_i t^{-2^{i+1}}=b_i .                 \tag{3}
\]
All translates here commute since (2) is an event in the original bits.

We spell out the finite marking.
Add negative levels \(i<0\) with just one pair of streams each and with \(t\) fixing them.
Use a shift \(S\) of the stream coordinate on every pair and a shift \(A\) along the distinguished pairs \(a=0\), fixing the other pairs.
Use \(A\) in the direction giving \(A^{-i} b_0 A^i=b_i\).
Take the semidirect product with the **free** group on \(S,A,t\) acting by these permutations.
The two lamps at level, pair and stream coordinate zero generate all lamp groups under these shifts, meaning that finite markings of these two copies suffice.
All index actions are computable.
Thus finite generation and torsion-freeness hold by construction, and recursive presentation holds when the lamp group is recursively presented.
Indeed enumerate the relations of the shifted lamp groups, equality of names at the same index and commutations at distinct indices.
The \(b_i\) form independent bits including at negative levels.

Write
\[
                     E_j=b_0(1-b_1)\cdots(1-b_j)b_{j+1}
                             \qquad(j\ge0).
\]
Its trace is \(1/N_j\).
It is periodic under \(t\) with period \(N_j\), and its first \(N_j\) translates are **pairwise orthogonal and sum to one**.
To see this take a difference \(0<h<N_j\), and let \(i\) be the exponent of two in \(h\).
Then \(i\le j+1\), and (3) flips the prescribed bit at \(i\).
The product of the two cylinders is zero.
Their translates therefore partition by the trace count.
No finite-order group element is required.

### Selecting periods

On an independent sequence of fair bits with its own shift let \(F_l\) specify a marker, \(l\) nonmarkers and a marker, starting at zero.
It has trace \(2^{-l-2}\).
Work also with the independent marked group for \(D\).
In the product of the two initial marker corners use the variable power operation above for \(l\) and \(j\), with the latter read by \(A\) on the \(b_i\).
Thus the fixed word in the two conjugates for the array acts on \(F_l E_j\) by its prescribed mark.
The two powers use the same group of marks.
Their order in the word is retained since each is diagonal on the two cylinder partitions.
The support of this word minus the identity, cut by the initial markers, gives the projection
\[
                              p=\sum_{(l,j)\in D} F_l E_j              \tag{4}
\]
in the rational-coefficient regular closure.
Indeed the difference is zero for a trivial mark and injective for an infinite cyclic generator, by the bilateral shift on its cosets.
Support is computed by relative inverse.
The displayed sum describes the value of the finite expression.

On a sector \(F_l\) with selected \(j\), \(p\) now has first return time \(N_j\) under \(t\) by (3), and on all other sectors it is zero.
Here the other sectors include the complement of the initial marker on the independent sequence.
They and the \(F_l\) commute with \(t,p\).
These choices give a finitely generated torsion-free base group \(J\), including the separate copy for \(V\), recursively presented in the first row.
In that row embed the whole base in \(U\) by [C2174](Yin_C_A2174_v1.md#two-scopes).
We can compute before embedding throughout.

### Two occurrences of the conjugating letter

In each product with the external letters let
\[
        U_v=1-p+p(1-tv(1-p))^{-1}tvp,\qquad
                             X'=U_v x U_v^{-1}.
\]
The right summand of \(U_v\) is the same return operation, now with deterministic periods on the active sectors.
There the inverse exists by the finite geometric sum since a full period visits \(p\).
On the inactive part it is the inverse of \(1-tv\), which is injective on the whole group by infinite order of \(tv\), and the reducing sector commutes with it.
Thus the inverse exists in the affiliated ring, using the exhaustive partition as before.
In all groups \(v\) has infinite order by projection onto its exponent.
The operator \(U_v\) is unitary.
It is the identity off \(p\), and on \(F_l E_j\) for a selected pair it is \((tv)^{N_j}\), preserving that sector.
Consequently \(X'\) is \(v^{N_j}xv^{-N_j}\) there since the external letters commute with the base.
It is \(x\) on \(1-p\).

Use [C2189 (3)](Yin_C_A2189_v1.md#the-amenable-scalar-question) with \(pV\) for the square-zero element and \(X',y\) as the letters.
Explicitly with \(a=(pV)^*,\ b'=pVV^*\) the four equations are
\[
        h=a\xi+b'\zeta,\qquad l'=a\xi+b'\eta,\qquad
                 X'h=a\eta+b'\rho,\qquad yl'=a\zeta+b'\rho.
\]
Both letters commute with the coefficients.
As in [the two packed equations](Yin_C_A2189_v1.md#two-packed-equations), the common kernel contribution is \(4(1-\operatorname{rk}(pV))\).
Indeed the four inputs mapped by \(a\) to its range have that total freedom in their lifts, with the other inputs determined.
Separating the two orthogonal output supports of \(a,b'\) leaves exactly a free choice of \(a\xi\) in the initial space of \(pV\) subject to
\[
                              (X'y-yX')a\xi=0.
\]
In the original free group the commutator difference is injective on every selected sector.
After imposing the relation at \(n\), it vanishes there if \(n=N_j\) and remains injective otherwise.
Indeed conjugate the pair by \(v^{-n}\), obtaining \(v^{N_j-n}xv^{n-N_j}\) and \(v^{-n}yv^n\).
The quotient second factor is the free product of \(\langle v\rangle\) with the free abelian pair \(x,v^{-n}yv^n\).
For \(N_j\ne n\) the commutator is a nonidentity element of infinite order by the reduced form, and the difference is injective by coset decomposition.
Thus each matching sector adds exactly \(\tau(F_l E_j)/2\) by the independent rank of \(V\), proving (1) at this level.

It remains to count occurrences after passing to an integral matrix.
To evaluate \(U_v\) on an input \(u\), introduce \(r,w\) with
\[
          r=pu+(1-p)w,\qquad w=tv r,\qquad
                     \text{output}=(1-p)u+p w .
\]
This gives the stated expression since \((1-tv(1-p))w=tvp u\).
The solution is unique in affiliated columns.
Use the same equations interchanging input and output to evaluate \(U_v^{-1}\).
Thus one multiplication by \(X'\) uses just two occurrences of \(v\) and one of \(x\), all in separate equations after separating the multiplication by \(t\).
There is just one \(y\).
For every remaining regular coefficient use [the graph equations of C2189](Yin_C_A2189_v1.md#two-packed-equations).
Their auxiliary fibers at zero contribute fixed nullities over the base, common to all groups.
More explicitly, after projection onto the original variables each application of a regular coefficient has exactly its specified graph, and its fiber over zero is independent of all the values in the other gates.
Thus the dimension added in the augmented kernel is the sum of those fiber dimensions.
All operations involving the external letters have already been separated and have unique lifts, including the inverse application of \(U_v\).
Clear rational denominators in base rows and use the same sparsification by copies and partial sums as in C2189, keeping each external letter in its own position.
The differences of nullities are unchanged.

### No effective improvement

Index the partial oracle programs on the nonnegative integers by \(e\).
Use any computable bijective pairing with computable inverse, and split the choices into even and odd indices.
At \(l=2\langle e,r\rangle\) with \(r\ge0\), consider program \(e\) on input \(l+4\) with oracle \(0'\).
If it halts with nonnegative integer output \(m\), we want a unique even \(j\) with \(j\ge l\) and \(N_j\ge m\).
If there is no such computation we want no \(j\).

Encode a proposed finite deterministic transcript including the first halting times for all positive answers from \(0'\).
Check the transcript, the stated first times and the output directly.
The remaining condition on the finitely many negative answers is that those machines never halt.
This is a universal computable condition by testing all finite times.
For every terminating computation with the required output there is exactly one correct transcript using canonical encodings, stopping at the first halt.
Put the pair in \(D\) at the even index \(j=2\langle l,\langle m,\text{transcript}\rangle\rangle\) for such a transcript, using a standard pairing at least as large as either argument.
Thus the complement of the graph is enumerable and each \(l\) gives at most one \(j\).
Every proposed total \(0'\)-computable rate is contradicted infinitely often since
\[
                   N_j\ge m,\qquad
                   N_jd_{N_j}\ge2^{-l-3}>2^{-(l+4)} .
\]
This construction also defeats a rate stated in the subsequence index, as \(j\ge m\).
A bounded \(N_j w(N_j)d_{N_j}\) with a \(0'\)-computable rate of divergence of \(w(N_j)\) would give such a rate by hard-coding an integer upper bound.
For an ordinary computable sequence tending to infinity the halting oracle can find a rate of divergence.
Indeed the existence beyond any proposed cutoff of a term below a given integer is enumerable.
This proves the assertion about weights, without requiring monotonicity of the ordinary computable weight.

For odd indices use \(l=2\langle e,h\rangle+1,\ j=2e+1\), putting \((l,j)\) in \(D\) precisely if \(h\) never appears in the computably enumerable set of index \(e\).
This gives a single allowed \(D\) together with the even construction.
Then \(d_{N_{2e+1}}=0\) exactly when the set enumerated is all of \(\mathbb N_0\).
The full zero predicate is \(\Pi^0_2\) by (1), and completeness and nonenumerability relative to \(0'\) follow by [the quantifier argument of C2174](Yin_C_A2174_v1.md#the-two-recognition-obstructions).
In this example (1) gives computable decreasing rational upper approximations for \(d_{N_j}\), by deleting enumerated pairs with a geometric tail estimate.
A \(0'\)-computable positive lower bound for nonzero terms would allow enumeration of zeros in \(0'\) by waiting for a strict crossing below the bound.
Finitely many exceptions could be repaired by hard-coding smaller positive rational bounds there.

In the second row one can use this same prescription, since (1) requires no effectiveness condition there.
For arbitrary \(\epsilon_n\to0\) positive, choose successively strictly increasing \(j_l\) with \(\epsilon_{N_{j_l}}<2^{-2l-4}\), and use just the pairs \((l,j_l)\).
This gives the unbounded ratios.

Finally, under integrality, the initial and quotient groups have integral ranks in the indicated scope.
They are products with a free group or with \(\mathbb Z*\mathbb Z^2\), preserving torsion-freeness and finite presentation where needed.
By [C2195 (1)](Yin_C_A2195_v1.md#conjugates-of-a-free-factor) the integer differences are in \([0,1/2]\), hence all zero.
This proves 2–4.
Under failure our single test with the even and odd prescription violates all three, proving the equivalences.

## Current assessment

[Selected decision](#decision-reviewed-ineffective-decay)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T12:47 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two scopes, exact prescription, absence of effective rates, weights, zero sets and lower bounds. |
| argument | [Argument](#argument) | Orientation of bit pairs, exact periods, table selection, conjugation with two gates and the two computability arguments. |
| dependency | [C2195](Yin_C_A2195_v1.md#decision-reviewed-summed-losses) | Decay and absolute bound for the conjugates. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Square-zero element under failure, two packed equations and passage through relative inverses. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | One-parameter marking construction. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Two-parameter marking, embeddings, sparse equations and quantifier argument. |
| dependency | [C1916](Yin_C_A1916_v1.md#decision-reviewed-return-alphabet) | Realization of a shift to the next marker. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence for A0003. |

### Decision reviewed-ineffective-decay

| Field | Value |
| --- | --- |
| date | 2026-12-28T12:50 |
| status | proved |
| reason | The orientation uses only one bounded event even where its formula uses an unbounded relative inverse. The orthogonal periods produce the prescribed loss, and the even and odd transcript tests coexist. I accept the reviewed equivalences and the restrictions on the weights. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two scopes, exact prescription, absence of effective rates, weights, zero sets and lower bounds. |
| argument | [Argument](#argument) | Orientation of bit pairs, exact periods, table selection, conjugation with two gates and the two computability arguments. |
| dependency | [C2195](Yin_C_A2195_v1.md#decision-reviewed-summed-losses) | Decay and absolute bound for the conjugates. |
| dependency | [C2189](Yin_C_A2189_v1.md#decision-reviewed-two-letters) | Square-zero element under failure, two packed equations and passage through relative inverses. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | One-parameter marking construction. |
| dependency | [C2174](Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Two-parameter marking, embeddings, sparse equations and quantifier argument. |
| dependency | [C1916](Yin_C_A1916_v1.md#decision-reviewed-return-alphabet) | Realization of a shift to the next marker. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence for A0003. |
| review | [R2161](../audits/reviews/Yin_R_A2161_v1.md#finding) | Both scopes, all prescriptions, the rate and zero predicates, the proof and the six declared dependencies at their uses. |
