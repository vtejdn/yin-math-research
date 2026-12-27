---
author: Yin
---

# Diagonal corrections with a bounded number of values

<a id="statement"></a>
## Allowing the sites to be classified after sampling

In [the singular problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) with the same conventions on deterministic diagonal unitary conjugations and subsequences as in [the scalar rank test](Yin_C_F0697_v1.md#statement).
Put \(X_j=\sigma_j W_j^{\mathsf T}-W_j\).
For a fixed integer \(h\ge1\) suppose
\[
  \min_{\sigma\in\{1,-1\}^g}\max_{1\le j\le g}
     \frac1n
     \min_{\substack{D\ {\rm real\ diagonal}\\
                         \#\{D_{ii}:1\le i\le n\}\le h}}
                                  \operatorname{rank}(X_j-D)
                   \longrightarrow0\quad\text{in probability}.       \tag{1}
\]
The inner choices may be arbitrary functions of the full sample, and the number of distinct diagonal entries is counted separately for each letter.
A prescribed choice of signs may also be used instead of the first minimum.

There are deterministic sign lists for the sizes with the same convergence.
Use them in \(X_j\).
For \(i<l\) choose a deterministic median \(M_{j,il}\) for the corresponding entry of \(X_j\) on its real or purely imaginary line, with Hermitian reflection below the diagonal.
There are deterministic sets \(T_*\subset[n]\) with
\[
      |T_*|+\sum_j \sum_{i<l,\ i,l\notin T_*}
                       \Pr\{X_{j,il}\ne M_{j,il}\}=o(n).              \tag{2}
\]
Form \(\widehat X_j\) with these median entries off the diagonal and the **actual** diagonal of \(X_j\).
We can choose a partition \(r:[n]\to\{1,\ldots,h^g\}\) and real numbers \(t_{a,j}\) for classes \(a\), zero for positive signs, such that
\[
      C_j=\widehat X_j-(\sigma_j-1)
                           \operatorname{diag}_i t_{r(i),j},\qquad
                   \max_j\operatorname{rank}C_j=o(n).                \tag{3}
\]
The choices use only diagonal data and deterministic quantities.
The last bound holds almost surely in every coupling.
Every class of positive lower proportion has \(t_{a,j}\to0\) almost surely for each letter, and the same holds along any subsequence on which the proportion has a positive lower bound.
This assertion is simultaneous in such choices of subsequence on one event.
Conversely (2) and (3), with at most \(h\) distinct shifts for each letter, imply (1).

In particular, when studying statements in probability about the one-size laws under (1), we can use the following reduction.
Condition on the diagonal data.
After passing to subsequences as specified [below](#reduction), there are fixed signs, a fixed finite collection of classes of positive lower proportions, and \(t_{a,j}\to0\) on all of them.
The other sites can be put in the deterministic omissions for the conditional problem, assigning them to a retained class at a rank cost \(o(n)\) to preserve the bound on the number of values.
The error \(X_j-(\sigma_j-1)\operatorname{diag}_i t_{r(i),j}\) has the same [range property and exact changes](Yin_C_F0697_v1.md#cuts) as in the scalar problem.
The compressed diagonal shifts are now linear combinations of the compressions of the real class projections.

<a id="argument"></a>
<a id="off"></a>
## A rectangular test missing the entire diagonal

Each normalized minimum in (1) changes by at most \(2/n\) on changing a single upper row group.
The rank condition at any fixed threshold has a finite description by polynomial equalities and inequalities with real quantifiers, using a finite list of partitions, so the minima are measurable by [real quantifier elimination](Yin_C_F0583_v1.md#convention).
Apply [row concentration](Yin_C_F0697_v1.md#shift) to each letter and each sign.
Uniformly over the finite lists the differences from the corresponding expectations tend to zero in probability.
Hence a deterministic list minimizing the maximum of the individual expectations has that maximum tending to zero.
At positive sign the diagonal can be dropped at a factor of two in rank.
Indeed \(2X_j=(X_j-D)-(X_j-D)^{\mathsf T}\).

For a fixed letter let \(X'\) be an independent copy of \(X=X_j\) and set
\[
       m_n=\min_B\left(|B|+\sum_{i<l,\ i,l\notin B}
                                      \Pr\{X_{il}\ne X'_{il}\}\right).
\]
We show \(m_n=o(n)\).
For clarity we adapt [the matching outside small deletions](Yin_C_F0676_v1.md#matching) at zero threshold.
If \(m_n\ge\epsilon n\) along a subsequence, draw two independent entry copies at each strict upper position.
With probability at least \(1-e^{-c n}\) the differing pairs have a matching of size at least \(\gamma n\) for some sufficiently small fixed \(\gamma>0\).
Indeed the endpoints of a smaller maximal matching would give a set \(B\) of at most \(2\gamma n\) vertices outside which no pair differs.
For fixed \(B\) this costs at most \(e^{-(\epsilon-2\gamma)n}\) by independence and the definition of \(m_n\).
The number of possible sets has logarithm at most \(O(\gamma\log(1/\gamma))n+o(n)\).

Choose between the two copies by independent fair bits, taking the reflected entry at the same time.
Fix the copies, choose the matching from them and freeze every bit outside that matching.
Form a square with the first endpoints as rows and the second endpoints as columns, in matching order.
The two site sets are disjoint.
Changing any entry of the diagonal correction leaves this square unchanged, even if the correction is chosen after all the bits.
The bits left open change only its diagonal entries and have distinct choices.

If this square has rank \(k\le\beta n\), some \(k\)-row and \(k\)-column minor is invertible, including the empty pivot at rank zero.
The pivot indices and the bits meeting those rows and columns determine every other diagonal bit.
Indeed the Schur complement of an invertible pivot of full rank is zero.
Thus the fraction of bit choices giving rank at most \(\beta n\) is at most
\[
                         2^{-\gamma n}
                    \sum_{k\le\beta n}\binom nk^2 2^{2k} .
\]
This is exponentially small for \(\beta>0\) sufficiently small.
It contradicts the selected rank condition, which implies small rank on the disjoint square.
This proves the claim without any restriction on the size or number of possible diagonal corrections in this step.
Each mismatch probability against a median is at most twice the corresponding copy-difference probability by the closed half-lines at the median.
Taking the union of minimizing sets over the fixed letters gives (2).

<a id="choice"></a>
## Using the actual diagonal for the partition

Outside \(T_*\) let \(P_*\) consist of all endpoints of the failed off-diagonal equalities in (2).
It has size \(o(n)\) almost surely in every coupling with a deterministic sublinear upper schedule, by the exponential moment bound for independent indicators in [the median argument](Yin_C_F0697_v1.md#median).
Hence \(\operatorname{rank}(X_j-\widehat X_j)\le2|T_*|+|P_*|\).
The minimum rank for \(\widehat X_j\), divided by \(n\), therefore tends to zero in probability, taking the zero diagonal correction at positive signs.
Its expectation tends to zero by boundedness.
This minimum is now a function only of independent diagonal entries, with change at most one in the unnormalized rank per entry.
The same exponential row bound gives \(o(n)\) almost surely for the minimum rank, with no restriction on the coupling over the sizes.

For negative signs minimize the rank over partitions with at most \(h\) labels and real values on their diagonal blocks.
These are finite choices of the labels and a nonempty closed set of parameters attaining the best rank on any minimizing partition, by the vanishing of the appropriate minors.
Use the first minimizing partition in a fixed order and take a vector of least Euclidean norm among the minimizing values.
The set with that norm is compact, so one may break ties by successive minimum coordinates.
These selections are measurable by the same real quantifier elimination, including the comparison of norms and the finite partition choices.
Write the selected values as \((\sigma_j-1)t_{a,j}\) for each letter.
Use zero shifts at positive signs, and combine the partitions by their lists of labels.
This proves (3), with at most \(h\) distinct shifts for each letter.
It also proves the converse, since the rank difference between \(X_j\) and its median version is \(o(n)\) in every coupling by (2).

To see why the shifts on large classes vanish, we give a pathwise estimate simultaneous over site subsets.
Set to zero in \(X_j\) all entries from strict upper variables of the letter with modulus above one and their reflections, and all diagonal entries from diagonal variables with modulus above one.
Call the result \(X_j^0\).
The number of strict upper deletions is \(o(n)\) almost surely, since their expected count is \(o(n)\) by (L-off) at cutoff one for the scaled entries, and the same exponential indicator bound applies.
The diagonal count is \(o(n)\) almost surely by (D-trunc).
Moreover on one event
\[
        \|X_j^0\|_{\rm HS}^2=O(n),\qquad \sum_i |(X_j^0)_{ii}|=o(n).
\]
For the first bound the independent truncated squared moduli of the upper entries are bounded by one and have sum of expectations \(O(n)\).
Their exponential moment at one is at most \(\exp((e-1)\sum_i \mathbb E Y_i)\) for these variables \(Y_i\), by convexity on \([0,1]\).
This gives a summable upper bound for exceeding a sufficiently large multiple of \(n\).
The truncated diagonal sum of squares is \(o(n)\) by the same argument at each fixed positive fraction of \(n\).
Use Cauchy–Schwarz for the diagonal moduli and the factor two in passing to \(X_j^0\).

On any class \(B_a\) with \(|B_a|\ge\delta n\), (3) and the preceding rank errors show that all but \(o(n)\) eigenvalues of the principal block of \(X_j^0\) equal the chosen real correction there.
This is a Hermitian block.
The other eigenvalues have absolute sum \(o(n)\) by the Hilbert–Schmidt bound.
The trace is \(o(n)\) on every such block.
Dividing by \(|B_a|-o(n)\) proves vanishing of the correction, hence of the shifts, for each fixed \(\delta>0\).
Taking a countable sequence \(\delta\downarrow0\) proves the stated pathwise assertion.

<a id="reduction"></a>
## Conditional arrays and the exact changes

Consider a proposed convergence in probability of statistics of the single-size samples, with the same marginal law in any coupling.
For the conditional argument use independence across sizes without changing any of those marginal laws.
Almost surely in the sequence of diagonal data, (3) and the large-class assertions hold.
They are conditions only on that data and deterministic quantities.
Also the empirical average of the truncated squared diagonal entries tends to zero for each letter by the preceding concentration argument.
The conditional arrays with this fixed diagonal sequence thus satisfy (D-trunc), and their upper laws and (L-off) are unchanged by independence.

From any deterministic subsequence for these conditional laws, take a further subsequence with fixed signs and converging class proportions.
There are finitely many classes.
Omit all classes of zero limiting proportion in the deterministic initial set for this conditional problem.
Reassign those sites to any retained class for (3), modifying the matrices \(C_j\) by diagonal matrices of rank \(o(n)\).
At least one class is retained.
All the class shifts now tend to zero uniformly over the finitely many retained classes.
The reassignment has no effect on the off-diagonal tests or the original matrices.

The deterministic \(C_j\)'s for these conditional laws and \(P_*\) satisfy the same range property as in (3) of the scalar test.
Indeed the residual minus \(C_j\) on the complement of the initial omissions is supported on \(P_*\times P_*\).
Two candidate values both passing each off-diagonal median test give exactly signed differences because the corrections have no entries there.
The argument for [the retained cuts](Yin_C_F0697_v1.md#cuts) applies verbatim using (2) to count the discarded pairs, and the same exposure of endpoint, Gaussian and omitted data.
No condition determined by an inverse or by a realized degree is imposed on the surviving product law at this step.
For any real isometry \(B\) with \(B^*e_i=0\) on all initial omissions and failure endpoints and \(B^*C_j=0\) for each \(j\),
\[
  \left(B^* (W_j-\sum_a t_{a,j}\Pi_a) B\right)^{\mathsf T}
                    =\sigma_j B^* (W_j-\sum_a t_{a,j}\Pi_a) B ,
\]
where \(\Pi_a\) is the site projection onto class \(a\).
The compressed \(\Pi_a\)'s are real symmetric contractions and need not be projections.

If the desired conditional convergence holds along such a further subsequence of every subsequence for each of the indicated diagonal paths, it holds along the whole sequence of its conditional probabilities.
This is a pointwise subsequence argument on fixed diagonal data and needs no measurable choice of subsequences.
Apply dominated convergence to those probabilities to return to the original one-size laws.
This gives no automatic almost sure conclusion for the statistics under arbitrary coupling.

## Current assessment

[Selected decision](#decision-finite-diagonals-reviewed)

## Assessment history

### Decision finite-diagonals-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:23 |
| status | open |
| reason | A disjoint matching test avoids every possible diagonal correction, allowing labels to be chosen using only the actual diagonals. The conditional reduction is pending independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Diagonal corrections](#statement) | Reduction of the adaptive finite-label test, including deterministic signs and conditional changes on all surviving classes. |
| argument | [Proof](#argument) | Whole argument from the disjoint square to conditioning and convergence of one-size probabilities. |
| support | [Labels](#choice) | Replacing sample labels by diagonal-data choices, with almost sure vanishing on large classes. |
| support | [Conditional laws](#reduction) | Shifted compression, products of marks and subsequences for a fixed diagonal path. |
| support | [the singular problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the full-sequence Moore–Penrose convention. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry moments, independence and coupling. |
| dependency | [the scalar rank test](Yin_C_F0697_v1.md#statement) | Fixed-scalar comparison and gauge convention. |
| dependency | [the retained cuts](Yin_C_F0697_v1.md#cuts) | Order of preparation, median tests and independent changes. |
| dependency | [real quantifier elimination](Yin_C_F0583_v1.md#convention) | Measurable rank minimization and choice of least-norm labels. |
| dependency | [row concentration](Yin_C_F0697_v1.md#shift) | Concentration under changes on a whole row group. |
| dependency | [the matching outside small deletions](Yin_C_F0676_v1.md#matching) | Matching using independent entry pairs and the restriction to different endpoints. |
| dependency | [the median argument](Yin_C_F0697_v1.md#median) | Mismatch probability and summable bounds on endpoint counts. |

### Decision finite-diagonals-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:28 |
| status | proved |
| reason | The independent review verifies the disjoint square, measurable label choices and conditional transfer. The compression now states the reviewed orthogonality convention explicitly, and the discarded classes use a retained value as in the proof so the value count is preserved. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Diagonal corrections](#statement) | Reduction of the adaptive finite-label test, including deterministic signs and conditional changes on all surviving classes. |
| argument | [Proof](#argument) | Whole argument from the disjoint square to conditioning and convergence of one-size probabilities. |
| support | [Labels](#choice) | Replacing sample labels by diagonal-data choices, with almost sure vanishing on large classes. |
| support | [Conditional laws](#reduction) | Shifted compression, products of marks and subsequences for a fixed diagonal path. |
| support | [the singular problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for the full-sequence Moore–Penrose convention. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry moments, independence and coupling. |
| dependency | [the scalar rank test](Yin_C_F0697_v1.md#statement) | Fixed-scalar comparison and gauge convention. |
| dependency | [the retained cuts](Yin_C_F0697_v1.md#cuts) | Order of preparation, median tests and independent changes. |
| dependency | [real quantifier elimination](Yin_C_F0583_v1.md#convention) | Measurable rank minimization and choice of least-norm labels. |
| dependency | [row concentration](Yin_C_F0697_v1.md#shift) | Concentration under changes on a whole row group. |
| dependency | [the matching outside small deletions](Yin_C_F0676_v1.md#matching) | Matching using independent entry pairs and the restriction to different endpoints. |
| dependency | [the median argument](Yin_C_F0697_v1.md#median) | Mismatch probability and summable bounds on endpoint counts. |
| review | [Independent review](../audits/reviews/Yin_R_F0705_v1.md#finding) | Independent review of adaptive finite diagonal corrections and the conditional exposure of signed changes. |
