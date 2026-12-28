---
author: Yin
---

# Injectivity on a single conjugation orbit and positive nullities with no computable lower bound

On 28 December 2026 UTC I developed this project deduction for Yin on [S3](../strategies/Yin_S_A0003.md#next-discriminating-step-and-decision-conditions) and [S13](../strategies/Yin_S_A0013.md#route).
A delegated search on finite presentations suggested studying the recognition of fractional nullities by word tests.
The issue here is whether a word problem oracle suffices to recognize injectivity even on one orbit.
The [moving power in C1603](Yin_C_A1603_v1.md#two-scopes) gives geometric decay in the event of failure.
A moving conjugate allows prescribed positions to be absent in an infinite sum.
I use the [endpoint contractions of C1396](Yin_C_A1396_v1.md#two-atoms-with-almost-all-the-mass), so the construction works in the finitely presented case without a computable initial fractional rank or a half projection in a division closure.

## Statement

### Two scopes

Use left convolution and the group trace summed on matrix diagonals for nullity \(\nu\).
Fix a finitely presented torsion-free \(U\) containing all countably generated recursively presented torsion-free groups as in [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
Take either row of the table.

| Integrality scope | Groups \(J\) to test |
| --- | --- |
| [A0004](../tasks/Yin_T_A0004_v2.md#contract), all finitely presented torsion-free groups | Just \(U\) |
| [A0001](../tasks/Yin_T_A0001_v1.md#contract), all torsion-free groups | All finitely generated torsion-free groups |

In each \(J\) take elements \(s,x\) freely generating a free group of rank two.
Consider a fixed square integral group-ring matrix \(B\), a fixed position \((i,j)\) empty in \(B\), and the sequence
\[
           B_e=B-E_{ij}s^e x s^{-e},\qquad e\in\mathbb N_0 .           \tag{1}
\]
Require at most three signed terms per row and per column, including the moving term and counting multiplicity.
Write \(B_J\) for the word problem of \(J\) in a fixed finite marking, distinguished by its group subscript.

The following are equivalent.

1. All finite complex group-ring matrices have integral regular rank in the indicated scope.
2. On each orbit (1), the set of indices of injective matrices is computably enumerable relative to \(B_J\).
3. On each such orbit there is a total function \(e\mapsto c_e\in\mathbb Q_{>0}\), computable relative to \(B_J\), such that \(\nu(B_e)>0\) implies \(\nu(B_e)\ge c_e\).

The algorithms may depend on the entire choice of orbit.
In the second row these conditions are also equivalent to complete deletion of the local test in [A0003](../tasks/Yin_T_A0003_v3.md#contract), by [C2090](Yin_C_A2090_v1.md#statement).

### The possible sequences under failure

If integrality fails in the chosen scope, there are constants
\[
       1/3<\theta<1/2,\qquad 0<\gamma\le1,\qquad
       a=\frac{2\gamma\theta^2}{1-\theta}<1
\]
with the following property.
For a table \(E\subseteq\mathbb N_0\times\mathbb N_0\times\{1,2\}\) put \(d_{en}=\#\{l\in\{1,2\}:(e,n,l)\notin E\}\).
In the first row require \(E\) computably enumerable.
In the second row allow any \(E\).
Then there is a single orbit (1) with
\[
                 \boxed{\quad \nu(B_e)=\gamma\sum_{n\ge0}
                                d_{en}\theta^{n+2}.\quad}             \tag{2}
\]
The shape and the bound on terms can be fixed independently of \(E\).
The group in the second row may depend on the table.
For that row, if \(X\) is any oracle deciding the table and the word problems of fixed auxiliary groups specified below, one can take \(B_J\le_T X\).

In the first row **one orbit** has nullities dense in \([0,a]\) and its injectivity set is \(\Pi^0_2\)-complete under computable many-one reductions.
This set is not enumerable even relative to the ordinary halting set \(0'\).
On that orbit every positive rational candidate lower bound computable in \(0'\) fails at infinitely many positive nullities.
In the second row **any sequence** in \([0,a]\) can be realized exactly.

## Argument

### Recognition from a lower bound

Under integrality remove the moving row and let \(P\) be the kernel projection of the remaining rows.
Restoring the row costs zero or one in dimension.
It costs zero exactly when
\[
                   e_i^* B P=s^e x s^{-e}e_j^*P .
\]
Two different conjugates have injective difference since their quotient has infinite order.
Thus equality at two indices forces \(e_j^*P=0\) and equality everywhere, as in the [moving-power calculation](Yin_C_A1603_v1.md#at-most-one-exception).
The injectivity set is finite or cofinite.
Also \(c_e=1\) works.

For any \(J\), condition 3 implies condition 2.
Choose an integer \(D\) larger than the square of the total absolute coefficient bound.
The numbers
\[
         \operatorname{Tr}_J (I-B_e^*B_e/D)^m
\]
are rational and computable in \(B_J\) uniformly in \(m,e\), and decrease to \(\nu(B_e)\) by the spectral theorem.
An index can be enumerated as soon as one of these numbers is less than \(c_e\).
It remains to construct (2) and the negative instances of condition 2.

### Two decisions at one interval length

Use [C2013 (1)](Yin_C_A2013_v1.md#statement) with modulus two.
It gives a finitely presented torsion-free \(D_0\) and a two by two integral matrix \(S\) of nullity one whose augmentation is the identity.
Take two copies of \(S\) in a block sum \(Y\) on the marked direct product \(D_0\times D_0\).
At \((e,n)\) kill the generators of factor \(l\) exactly for the triples in \(E\).
The resulting marked group \(Q_{en}\) is still torsion-free and
\[
                            \nu(Y(Q_{en}))=d_{en}.
\]
Thus an enumerated relation can **remove** a unit of nullity, even though the same formal matrix is used everywhere.
In the first row the presentations are uniformly recursive in the sense of computably enumerable relators.
No decision on whether the extra relations will arrive is needed.

We require all these matrices in the same group.
Use the [two-generator presentation of C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) for each marked group \(Q\) with the fixed list length.
Its group \(V(Q)\) contains \(Q\), recovers its marks by fixed words in the two generators and retracts onto either cyclic generator by killing the other.
Indeed the two lists identified by its stable letter project to free bases of their images in the free group on \(a,x\) there.
These retractions, and the word tests for the two associated subgroups, are unchanged for trivial marks.

Take two sets of generators \(x_r,y_t\) indexed by \(r,t\in\mathbb Z^2\).
On every pair \(x_r,y_t\) prescribe \(V(Q_{en})\) when
\[
                           r-t=(e,-n),\qquad e,n\ge0 .
\]
Use the same construction with all marks trivial for the other differences.
Impose no further relations.
As in [the amalgam argument of C413](Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances), each list alone generates a free retract and every prescribed pair embeds.
In detail, for finite lists adjoin a new vertex by amalgamating its incident pair groups along that vertex's infinite cyclic group.
The opposite vertices in this amalgam generate a free retract, by killing the new vertex.
Amalgamate with the previous group over that free list.
The presentation is exactly the required union and the normal form gives embeddings and torsion-freeness.
Isolated vertices just give free factors.
Passing to the union proves the assertion for the two infinite lists.

Adjoin translations of the indices by the two coordinate directions in a semidirect product with \(\mathbb Z^2\), using \(s,v\) respectively.
This group \(L\) is generated by \(s,v,x=x_0,y=y_0\) and torsion-free by projection to the shifts.
The elements \(s,x\) freely generate, since a word of total \(s\)-exponent zero reduces to a word in the free basis \(x_{(e,0)}\) with \(e\in\mathbb Z\), as in the usual basis of the kernel of the exponent map on a free pair.
The presentations stay recursive for enumerable \(E\) by listing pair relations and replacing each vertex by its translate.
Given the table and the word problem of \(D_0\), the word problem of \(L\) is decidable.
Move shifts to the end and use the finite-list amalgams, where membership and rewriting in the amalgamated subgroups use the explicit retractions and the word tests in [C447](Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances).

Writing \(x(e)=s^e x s^{-e}\), we have now realized the desired marks by fixed words in \(x(e),v^n y v^{-n}\).
As in [C413](Yin_C_A0413_v1.md#a-fixed-linear-pencil), introduce one variable for each successive multiplication in a word.
For a multiplication by an inverse put the forward letter on the new variable in the defining equation.
The extra unknowns are uniquely determined and the kernel dimension is unchanged.
We obtain fixed integral coefficient matrices of one square size and
\[
      M_{en}=A_0+x(e)A_1+v^nyv^{-n}A_2,\qquad
                          \nu(M_{en})=d_{en}.                        \tag{3}
\]

### Summing the nullities without a prescribed half projection

Under failure in the chosen row use [the two atoms of C1396](Yin_C_A1396_v1.md#two-atoms-with-almost-all-the-mass) with trivial central group, as in [C1603](Yin_C_A1603_v1.md#fixing-every-other-entry).
They give a positive contraction \(f\) over a finitely generated torsion-free group \(K\), by rational operations over \(\mathbb Q K\) using only actual affiliated inverses, with probabilities \(\theta\) at zero and at one.
Choose \(1/3<\theta<1/2\) once.
In the first row \(K\) is recursively presented.
In the second row the word problems of \(K,D_0\) are the fixed auxiliary oracles needed in the statement.

Work over \(L\times(K\wr\mathbb Z)\).
Use the [interval system of C1396](Yin_C_A1396_v1.md#an-injective-interval-system), now retaining all kernels from (3).
At sites \(i\in\mathbb Z\) the translated copies of \(f\) have commuting independent spectral variables \(s_i\) by the product trace.
Use the direction of the shift giving the following outputs at edge \(i\) on two columns of the size in (3).
\[
\begin{split}
 &s_i(\xi_{i+1}-v\xi_i)
      +(1-s_i)((A_0+x(e)A_1)\xi_i+A_2\zeta_i),\\
 &s_i(\zeta_{i+1}-v\zeta_i)
      +(1-s_i)(\zeta_{i+1}-y\xi_{i+1}),\\
 &s_i(1-s_i)(\xi_i,\zeta_i,\xi_{i+1},\zeta_{i+1}).
\end{split}
\]
These are the fibers of a fixed rectangular system of bounded rational expressions with parameter \(x(e)\).
Edges with \(s_i=1\) give finite intervals almost surely since \(\theta<1\).
An interior value \(0<s_i<1\) kills both adjacent columns, hence also the intervals they belong to.
On an interval \([i,i+n]\) with both boundary values zero, the left test and propagation give
\[
                  \xi_{i+l}=v^{l-n}a,\qquad
                  \zeta_{i+l}=v^l y v^{-n}a\quad (0\le l\le n).
\]
The right test is \(M_{en}a=0\).
This exhausts the kernel, since a zero edge imposes one equation on each of its two sides independently.

The lift divided by \(\sqrt{2(n+1)}\) is an isometry.
Thus at each of the \(n+1\) possible positions of the origin in such an interval the diagonal trace of the kernel projection there is \(d_{en}/(n+1)\), by conjugation invariance of the group trace.
Each position occurs with probability \(\theta^{n+2}\).
The trace is the expected trace at the origin by the regular shift representation, as in [C1093](Yin_C_A1093_v1.md#intervals-with-prescribed-markings).
Consequently the nullity of the whole system is \(\sum_n\theta^{n+2}d_{en}\).

### Keeping just one occurrence of the variable

We give the reduction explicitly since ordinary linearization can repeat the moving element.
First write the rectangular system with auxiliary variables over the rational group ring by recording each operation.
For a sum or product use the two systems in parallel or in succession.
At an inverse gate prescribe the previous output and solve for the previous input.
This gives a unique affiliated solution for the auxiliary variables at each input, since only actual inverses were used.
Thus the auxiliary block is an affiliated unit, so elimination preserves nullity.
This is the [linear system argument of C1603](Yin_C_A1603_v1.md#fixing-every-other-entry).
In particular, put all occurrences of \(x(e)\) in separate equations
\[
                         u_l=x(e)z_l,\qquad 1\le l\le r .
\]
All remaining equations are fixed.
The number \(r\ge1\) is independent of \(E\).
A redundant copy with zero input is harmless if needed.

Use a separate direct factor \(K^r\rtimes\langle g\rangle\) with the infinite cyclic generator rotating the \(r\) copies.
Let \(f_i=g^if_0g^{-i}\) be the copy at site \(i\) modulo \(r\).
Require every original and auxiliary coordinate \(w\) of the system above to satisfy
\[
             (1-f_0)w=0,\qquad f_i w=0\quad(1\le i<r).
\]
These equations are fixed and use no spectral projections as instructions.
Their common projection \(P\) has trace \(\gamma=\theta^r\).
The \(g^{l-1}P g^{1-l}\) for \(1\le l\le r\) are pairwise orthogonal since the marked site is different.
On these constrained inputs the \(r\) equations are equivalent to
\[
        h=\sum_{l=1}^r g^{l-1} z_l,\qquad
                   \sum_{l=1}^r g^{l-1}u_l-x(e)h=0,                 \tag{4}
\]
with a new uniquely determined \(h\) outside the list of constrained variables.
Indeed \(x(e)\) commutes with the separate factor, and the difference in the second equation splits over the orthogonal translates.
Before adding \(h\) the kernel is the old kernel restricted by the common projection on the separate factor.
Its dimension is the product of the old dimension and \(\gamma\).
The graph of the bounded sum defining \(h\) preserves this dimension.
These constraints are a finite use of [the markers of C1396](Yin_C_A1396_v1.md#a-marker-from-positive-contractions).

Realize the fixed \(f_i\) by fresh auxiliary systems as before, without further constraints on the new variables.
Clear denominators in the fixed rows.
We have a rectangular integral matrix \(Z_e\) with just one moving term, in its first row after reordering, and (2) as its nullity.
Let \(N\) be its number of columns and \(b\) its number of rows.
Over a free product with \(N\) fresh cyclic groups multiply on the left by the \(N\)-by-\(b\) matrix with rows
\[
                         (1,w_l,\ldots,w_l^{b-1}),
                           \qquad 1\le l\le N .
\]
This preserves nullity for all \(e\).
Indeed the closed image of \(Z_e\) is the kernel of the complement of its range projection and has dimension at most \(N\).
Successively intersect this space with the kernels of the new rows.
At each step [C248 v2 (8)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) subtracts one from the dimension down to zero, since the current projection is over the group before the fresh letter.
Thus the multiplier is injective on the closed image.
The same free letters work for every \(e\).

Subtracting the first resulting row from every other one leaves the moving term only in the first row.
To obtain the required sparsity, expand fixed integral coefficients into signed copies, give each occurrence its own variable with a chain of equality rows linking the copies, and compute partial sums in further variables until each row has at most three terms.
Use a separate copy for the moving occurrence even if fixed terms originally shared its position.
This leaves its position empty in the fixed matrix.
All added variables are uniquely determined with one equation per variable, as in [C1603](Yin_C_A1603_v1.md#fixing-every-other-entry).
An occurrence column is used in at most two equality rows and once in a sum, and each partial sum is used at most twice.
The output is square and has the form (1).

The finitely many group operations after constructing \(L\) preserve torsion-freeness by projection to shifts, direct products and free product normal form.
They preserve finite generation and recursive presentations where asserted, since the lamp relations are enumerated by sites and shifts.
They preserve the given oracle upper bound since the shifts can be collected and finite lamp lists and reduced free products tested with the input word problems.
In the first row embed the resulting group into \(U\).
Right coset decomposition preserves every kernel trace simultaneously.
All elements used then have fixed word representatives, with no uniform embedding algorithm required.

### The two recognition obstructions

Every number in \([0,a]\) has an expansion as on the right of (2).
After division by \(\gamma\theta^2\), the interval is \(I=[0,2/(1-\theta)]\).
The three intervals \(d+\theta I\), \(d=0,1,2\), cover \(I\) because \(2\theta/(1-\theta)>1\).
Choosing successive digits leaves bounded remainders and hence gives the expansion.
This proves the unrestricted realization assertion, and finite digit strings followed by zeros already give a dense subset.

For the first row take a uniform enumeration \(E_e\) of all computably enumerable subsets of \(\mathbb N_0\times\{1,2\}\) by program indices.
This includes the cofinite tables realizing every finite digit string.
By (2) injectivity means precisely that \(E_e\) is the whole set.
This is a \(\Pi^0_2\) condition since each pair must occur by some finite stage.
Every predicate \(\forall n\,\exists t\, R(i,n,t)\) with computable \(R\) reduces to it by writing a program listing both tags at \(n\) upon finding such a \(t\).
The program index is computable from \(i\).

For clarity the complement of the halting problem relative to \(0'\) is such a predicate.
A finite halting transcript gives a proposed witness including halting times for its affirmative oracle answers.
Correctness of the negative answers is the universal test that no corresponding machine halts within any finite time.
Thus relative halting has the opposite quantifier order.
Its complement cannot be enumerable in \(0'\), since relative halting itself is enumerable there and a decision would contradict diagonalization.
The word problem of \(U\) is decidable in \(0'\) by enumeration of proofs of relations.
It follows that condition 2 fails.
Even finitely many exceptions to a proposed \(0'\)-computable lower bound could be repaired by hard-coding smaller positive rational bounds at those indices and would contradict the moment argument.

For the second row choose \(X\) deciding the two fixed auxiliary word problems.
Let \(E_e\) include both tags at \(n\) exactly when the \(e\)-th machine with oracle \(X\) on its own index has not halted within \(n\) steps.
This table is decidable in \(X\).
Injectivity is precisely nonhalting relative to \(X\), hence is not enumerable in \(X\) and a fortiori not in \(B_J\le_T X\).
This completes both equivalences.

The conclusion concerns exact recognition at zero.
It gives no undecidability assertion with a promised positive gap, nor a decision of either integrality question.

## Current assessment

[Selected decision](#decision-reviewed-injectivity-orbit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:44 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both scopes of the orbit criterion, table realization (2), density, complexity, positive lower bounds and the unrestricted realization of sequences. |
| argument | [Argument](#argument) | Word tests, two-dimensional array, interval kernels, packing into one varying entry, free row reduction and the two oracle obstructions. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | A two by two matrix of nullity one with identity augmentation on a finitely presented torsion-free group. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair presentation at fixed marking size, its word tests and retractions. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Pair amalgams, fixed linear pencils and universal finitely presented torsion-free group. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Endpoint masses arbitrarily close to one half by actual rational operations, recursive scope, interval tests and marker patterns. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Summing the origin trace over the positions in one finite interval. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Use of the two-atom construction in both scopes, actual linear systems, sparseness and the single-row comparison. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Intersecting a closed image with successive free rows by (8). |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the unrestricted assertion with universal deletion. |

### Decision reviewed-injectivity-orbit

| Field | Value |
| --- | --- |
| date | 2026-12-28T08:47 |
| status | proved |
| reason | Both orbit equivalences and the conditional coding follow, including failure of every oracle-computable lower bound in the specified cases. No integrality assertion is decided. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both scopes of the orbit criterion, table realization (2), density, complexity, positive lower bounds and the unrestricted realization of sequences. |
| argument | [Argument](#argument) | Word tests, two-dimensional array, interval kernels, packing into one varying entry, free row reduction and the two oracle obstructions. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | A two by two matrix of nullity one with identity augmentation on a finitely presented torsion-free group. |
| dependency | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Pair presentation at fixed marking size, its word tests and retractions. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Pair amalgams, fixed linear pencils and universal finitely presented torsion-free group. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Endpoint masses arbitrarily close to one half by actual rational operations, recursive scope, interval tests and marker patterns. |
| dependency | [C1093](Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Summing the origin trace over the positions in one finite interval. |
| dependency | [C1603](Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Use of the two-atom construction in both scopes, actual linear systems, sparseness and the single-row comparison. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Intersecting a closed image with successive free rows by (8). |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Equivalence of the unrestricted assertion with universal deletion. |
| review | [R2139](../audits/reviews/Yin_R_A2139_v1.md#finding) | Independent check of both scopes and the table construction through the single moving term, trace weights, group operations and recognition obstructions. |
