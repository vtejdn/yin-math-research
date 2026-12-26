---
author: Yin
---

# Preparing first-coordinate observations for a general complex upper law

<a id="statement"></a>
## A scalar pencil and the error on its coefficient matrices

Use the [scalar observation setting](Yin_C_F0549_v1.md#statement) for \(X\), a zero-diagonal Hermitian triangular array with independent centered strict uppers of second absolute moment \(1/n\) under (L-off), with any coupling between sizes.
Use its independent data, independent space \(\mathcal E_0\) of dimension \(o(n)\) almost surely, initial interval \(A_0\) and initial omitted sites \(T_0\).
Let \(D_1,\ldots,D_p\) be independent of \(X\) jointly with the independent data, with almost surely tight singular laws as there.
They need not be mutually independent.
Use a fixed list of scalar functions \(b_\nu\), \(b_1=1\), and set
\[
  U=X+\sum_{\nu=1}^p b_\nu D_\nu,\quad
      U+U^{\mathsf T}=\sum_\nu b_\nu F_\nu,\quad
      F_\nu=D_\nu+D_\nu^{\mathsf T}
                     +\mathbf1_{\nu=1}(X+X^{\mathsf T}).
\]
The assertions work simultaneously on each patch of bounded coefficients, with no regularity needed.
For any deterministic \(r_n=o(n)\) of nonnegative integers let
\[
                     \epsilon=\max_\nu s_{r_n+1}^\downarrow(F_\nu)       \tag{1}
\]
in decreasing order with zero padding.
There is no sign condition and no restriction on the size of \(\epsilon\).

There is an enlargement \(A,T\) of \(A_0,T_0\) with the same size and exposure conclusions as in the scalar observation setting.
There is also a subspace \(\mathcal W\subseteq\mathbb C^n\) of dimension \(o(n)\) almost surely containing
\[
   \mathcal E_0+\mathbb C^T+X\mathbb C^T+\bar X\mathbb C^T+
                    \sum_\nu(D_\nu\mathbb C^T+D_\nu^{\mathsf T}\mathbb C^T)
                           +\sum_j H_j\mathbb C^T .                    \tag{2}
\]
Here \(\mathbb C^T\) is the site space extended by zero and the fixed number of optional matrices \(H_j\) are additional independent specifications as there, with no norm requirement.
The space can use the full sample.
The following hold almost surely eventually at any fixed coefficient bound.

* For any fixed \(k\) and \(\eta>0\), for every unit vector \(v\) supported on \(T^c\) and at most \(k\) sites \(J\) outside \(A\), writing \(b=\log n\),
\[
  \operatorname{dist}(Uv,\mathcal W+\mathbb C^J)\le e^{-b^4}
          \quad\Longrightarrow\quad
                    \#\{i:|v_i|\le e^{-b^3}\}<\eta n .                 \tag{3}
\]
  This applies also to \(U^{\mathsf T}\).
* For any \(v\) supported on \(T^c\),
\[
              \operatorname{dist}((U+U^{\mathsf T})v,\mathcal W)
                                              \le C n\epsilon\|v\|.    \tag{4}
\]
* In the [candidate representation](Yin_C_F0441_v1.md#statement) on \(X\) one may keep an eligible subgraph with the same two lower cut estimates and two upper count estimates in the first two bullets there, with exponentially small failure for each fixed fraction.
  It can be specified by the candidates without reading their marks.
  For a deterministic \(u_n\ge0\), with \(\mathbb P(\epsilon<u_n)\le n^{-4}\), every retained edge satisfies
\[
                           |d_{il}+d_{li}|\le4u_n .                    \tag{5}
\]
  Here \(d_{il},d_{li}\) are the two directed increments on the edge.
  The remaining marks on retained edges outside \(A\cup T\) still have the independent product law after the indicated exposure and the revelation of all candidates and the other marks.

The purpose is to allow a [scalar Schur equation](Yin_C_F0550_v1.md#argument) in the [unmodified planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) with both transpose directions and the actual sample error.
Neither the large entries of the matrices nor the values on the removed sites have to satisfy an inverse height bound.

<a id="argument"></a>
## A deterministic cutoff and exceptional endpoints

Take \(u_n\) to be the least \(u\ge0\) with \(\mathbb P(\epsilon\le u)\ge n^{-4}\) for \(n\ge2\).
Use the [independent matching proof](Yin_C_F0545_v1.md#argument) on the off-diagonal entries of \(X+X^{\mathsf T}\).
We spell out the change, since the entries of the \(D_\nu\) need not be independent.
For two independent versions of \(X\) let \(p_{il}\) be the probability that the corresponding symmetric entries differ by more than \(2u_n\) in modulus.
Then
\[
             \min_I\left(|I|+\sum_{i<l,\ i,l\notin I}p_{il}\right)
                                                               =o(n).  \tag{6}
\]
Otherwise a matching of size at least \(c n\) of such differences exists on a subsequence outside exponentially small probability, by the vertex-cover union bound in that proof.
On switching independent fair choices on the matching, hold the independent data fixed, and use independent fair choices elsewhere too.
The original unconditional law is preserved.
Two successful assignments at error at most \(u_n\) with the same data off the matching give two rank-\(r_n\) approximations to \(F_1\).
The difference of their actual matrices has one disjoint pair of entries larger than \(2u_n\) for each changed bit, since \(D_1+D_1^{\mathsf T}\) cancels.
Thus at most \(2r_n\) bits can differ.
The Hamming ball bound is exponentially small, contrary to the threshold probability.
This proves (6).

Fix a deterministic minimizing \(I\) and deterministic symmetric off-diagonal centers \(c_{il}\) outside \(I\) with
\[
                    \mathbb P(|X_{il}+X_{li}-c_{il}|>2u_n)\le p_{il}
\]
by averaging.
Let \(P\) consist of all endpoints of failing edges off \(I\).
It has size at most a deterministic \(p_n=o(n)\) outside probability \(O(n^{-B})\) for each fixed \(B\), by independent indicators and the exponential Markov bound at each fixed fraction, decreasing the fraction slowly.
Also \(P\cap A\) is known once entries touching \(A\) have been read.
Keep only eligible edges outside \(I\) on which both candidates pass the center test.
This gives (5) and the graph count bounds by the [center thinning argument](Yin_C_F0545_v1.md#centers).
Indeed either candidate has conditional mass at least \(b_n/n\) at large sizes and (6) bounds the expected number of removed edges off \(I\) by \(o(n^2)\).
The tests are independent across edges and retain the original eligibility margin in all fixed positive cuts up to \(o(n^2)\) in expectation.
The choice of this graph makes no use of the event \(\epsilon\ge u_n\).

Let \(F_\nu^0\) be the matrices obtained by zeroing all rows and columns touching \(I\) and replacing the part from \(X+X^{\mathsf T}\) in \(F_1\) on the remaining sites by the centers, with zero diagonal for that part.
These are independent specifications.
Take the span \(\mathcal L\) of \(\mathcal E_0\) and the first \(r_n+p_n\) left singular directions for each \(F_\nu^0\), and include the conjugates of all these spaces.
It has dimension \(o(n)\) almost surely.
On \(|P|\le p_n,\ u_n\le\epsilon\),
\[
                       s_{r_n+p_n+1}^\downarrow(F_\nu^0)
                                                      \le\epsilon+2nu_n .
\]
In fact the compressed \(F_\nu\) differs from \(F_\nu^0\) by a matrix on \(P\times P\) and an error of norm at most \(2nu_n\), since all entries of the latter have modulus at most \(2u_n\).
Consequently (4) holds if \(T\) contains \(I\) and the indicated space (2) is enlarged by \(\mathcal L+\mathbb C^P\).
Take this sum for \(\mathcal W\), adjoining also the conjugate translation matrices so that \(\mathcal W\) is conjugation invariant.
The bound only uses the action on vectors zero on \(T\), so columns touching \(I\) pose no problem.

<a id="sites"></a>
## Allowing conjugate columns in the scalar enlargement

We specify the required extension of the [scalar enlargement proof](Yin_C_F0549_v1.md#argument).
Its independent translation matrices now include the \(D_\nu,D_\nu^{\mathsf T}\), the optional matrices and their conjugates.
Add also their transposes if needed to close the list of coefficient matrices under transpose and conjugation.
Include large left singular directions of the bounded-combination matrices and their conjugates at the fixed cutoff in that proof for the auxiliary tests there.
Use \(T_0\cup I\) for the initial omitted set.
Relative to the scalar proof the new terms are \(\bar X\mathbb C^T\) and \(\mathbb C^P\).
The coordinate term in the first range will only use \(P\cap A\).

We verify (5) with (6) of that proof for this enlarged translation space.
Fix the first fraction \(\sigma\), then a sufficiently small independent dimension fraction \(\omega\) and support fraction \(\theta\) there, and take \(m=\lfloor\theta n\rfloor\).
Use the [directional copied-row estimate (6)](Yin_C_F0419_v1.md#direction) for one color and the identity multiplier.
In the notation of that estimate write \(\pi_{il}\) for the weighted difference direction on good pairs.
On a support \(F\) of size at most \(6m\), test outputs on \(A\setminus F\) of the form
\[
           h_i+\sum_{l\in F}(a_l X_{il}+b_l'\bar X_{il})
\]
with \(h\) in the independent translation space and the images on \(F\) of all fixed translation matrices.
This additional space is known before revealing this rectangle for each prescribed \(F\).
Its complex dimension is at most \(\omega n+6p_0m\) with \(p_0\) the total number of matrices, after applying the independent dimension test.
For the copied-row count one has at most \(24m+2\omega n+12p_0m\) real parameters.
The proof of that estimate therefore applies by decreasing \(\omega,\theta\) for fixed \(\sigma\) and the desired positive energy fraction.
Specifically if at least \(\alpha\sigma n\) good rows have
\[
         e_i=\sum_{l\in F\ {\rm good\ for}\ i}
                   \int\min(1,|a_l v+b_l'\bar v|^2)\,d\pi_{il}(v)
                                                         \ge\alpha m ,
\]
then at least \(\alpha\sigma n/4\) have output modulus above \(c_\alpha\sqrt{m/n}\).
For this uniform assertion the small disk estimate is (5) of that proof, unchanged by translations.
Choose the number of copies first, then the parameter dimension allowance and support fraction small enough for all pattern and support counts, giving exponentially small failure as in that proof.
The independent dimension allowance is an upper bound only.
No conditioning on \(P\) enters these tests.

Suppose successive violations have been selected as in the [combination of exterior witnesses](Yin_C_F0549_v1.md#argument).
After absorbing the \(X\)-inputs on the then current \(T\) and normalizing at the order statistic, multiply each witness and all its translations by its own independent uniform unit phase.
In the truncated sum on the final \(F\), at least \(m/4\) sites have in their own witness an ordinary coefficient of modulus at least one.
For such a site the conjugate coefficient in that witness is zero because the site was outside the then current \(T\).
Thus for every fixed unit direction \(v\), in the sum \(a_l v+b_l'\bar v\) the term for that witness has modulus at least one, independent in phase of the others.
Conditioning on the other phases, the modulus of the sum is at least \(1/2\) with probability at least \(2/3\).
For a good output row all but \(o(n)\) positions are good, so integrating gives \(\mathbb E e_i\ge c m\) for an absolute \(c>0\) at large sizes.
Since \(e_i\le6m\) and at least \(\sigma n/2\) good rows are available, a fixed small \(\alpha>0\) gives the energy premise above with probability bounded below by an absolute positive constant.
For instance use the expectation of the sum of the energies and its upper bound.

As in that combination proof, the expected squared norm of the exterior inputs and outputs on their final complements is bounded by \(5c' m\) for a violation constant \(c'\) in the proposed exterior test.
By Markov take this constant sufficiently small to realize both small norms together with the energy premise.
The conjugate inputs and all additional column inputs are supported on \(F\).
Restoring the exterior ordinary inputs by [uniform leakage](Yin_C_F0399_v1.md#proof) loses at most \(\alpha\sigma n/16\) of the detected rows and less than half the detection threshold on the others if \(c'\) is sufficiently small.
Coordinate translations on \(P\) affect at most another \(\alpha\sigma n/16\) rows on the size test.
This contradicts the small exterior output.
Thus the stronger exterior test holds.
Use the first admissible enlargement, with the original initial set as fallback, exactly as there.
Only the entries meeting \(A\) and independent specifications are needed, including for the coordinate translations on \(P\).

<a id="visibility"></a>
## Visibility and filtration

The [recurrence, cap and frozen tests](Yin_C_F0549_v1.md#visibility) now give (3).
In detail the recurrence uses only the stronger exterior estimate just proved with the bounded parts of the coefficient matrices.
In the final approximate frozen test (8) there, enumerate a superset for the coordinate translations by allowing every set \(P'\) of size at most \(p_n\), hence costing \(\exp(o(n))\) choices.
Use \(P'=P\) on the good event.
The space \(\bar X\mathbb C^T\) is known once the entries meeting the frozen set containing \(T\) have been exposed.
These two terms add at most \(p_n+|T|\) to the dimension.
Take the fixed fractions sufficiently small also for this change in the dimension bound there and increase the fixed list exponent by one.
There is no conditioning of fresh entries on membership in \(P\).
All other constants and mesh choices in the frozen argument are available at these fixed fractions.
For the transpose use conjugation and the same result with the adjoint coefficient matrices, included in the list.
The projection tests and the envelope of translations are then unchanged.

Use the [deterministic stages](Yin_C_F0549_v1.md#choices) for the given coupling, taking the first interval large enough to contain \(A_0\), and the starting size sufficiently late for the independent dimension, initial size and endpoint bounds.
Both \(I\) and \(P\) have the required size estimates by (6) and its consequence.
The first Borel–Cantelli lemma gives the claimed almost-sure bounds.
For the final mark statement first expose the independent data and the entries meeting \(A\), fixing \(T\).
Then expose entries meeting \(T\).
The choice of \(T\) has used \(P\cap A\) only.
On each remaining edge the whole candidate experiment still has its original law, independently over edges.
The retained status depends only on the candidate data.
Exposing these and the unused marks therefore leaves exactly the stated product law.
The successful tests involving \(\epsilon,P\) are not part of this conditioning.

## Current assessment

[Selected decision](#decision-enlargement-reviewed)

## Assessment history

### Decision enlargement-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:22 |
| status | open |
| reason | The second erasure and common threshold extend the scalar observation to complex positions. The treatment of the conjugate range, coordinate translations and remaining marks awaits independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous preparation](#statement) | Both observations, error and mark scales, additional translations and exposure. |
| argument | [Cutoff](#argument) | Cancellation of the independent matrices, exceptional endpoints and simultaneous coefficient error. |
| support | [Sites](#sites) | Combining witnesses, earlier conjugate inputs and independent dimensions. |
| support | [Visibility](#visibility) | Frozen constraints, deterministic stages and remaining product laws. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array question. |
| support | [Scalar equations](Yin_C_F0550_v1.md#argument) | Intended application. |
| dependency | [Independent coefficients](Yin_C_F0549_v1.md#statement) | Array, tightness and initial size conventions. |
| dependency | [Candidate representation](Yin_C_F0441_v1.md#statement) | Directed increments and graph counts. |
| dependency | [Matching](Yin_C_F0545_v1.md#argument) | Vertex covers, switches and a single deterministic threshold. |
| dependency | [Center test](Yin_C_F0545_v1.md#centers) | Endpoint count, eligibility margin and mark thinning. |
| dependency | [Scalar enlargement](Yin_C_F0549_v1.md#argument) | Exterior test strengthened by (6), normalized combination and site choice. |
| dependency | [Directions](Yin_C_F0419_v1.md#direction) | Weighted small-ball estimate and copied-row comparison. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform trimmed control. |
| dependency | [Cap and frozen test](Yin_C_F0549_v1.md#visibility) | Recurrence, cap and additional translation dimensions. |
| dependency | [Stage choices](Yin_C_F0549_v1.md#choices) | Size and probability schedule. |

### Decision enlargement-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T05:28 |
| status | proved |
| reason | The independent review verifies the deterministic cutoff, joint visibility with both output ranges, and the product law before the tests of the realized error and exceptional endpoints. This permits complex directions at the actual numerical scale. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Simultaneous preparation](#statement) | Both observations, error and mark scales, additional translations and exposure. |
| argument | [Cutoff](#argument) | Cancellation of the independent matrices, exceptional endpoints and simultaneous coefficient error. |
| support | [Sites](#sites) | Combining witnesses, earlier conjugate inputs and independent dimensions. |
| support | [Visibility](#visibility) | Frozen constraints, deterministic stages and remaining product laws. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Original array question. |
| support | [Scalar equations](Yin_C_F0550_v1.md#argument) | Intended application. |
| dependency | [Independent coefficients](Yin_C_F0549_v1.md#statement) | Array, tightness and initial size conventions. |
| dependency | [Candidate representation](Yin_C_F0441_v1.md#statement) | Directed increments and graph counts. |
| dependency | [Matching](Yin_C_F0545_v1.md#argument) | Vertex covers, switches and a single deterministic threshold. |
| dependency | [Center test](Yin_C_F0545_v1.md#centers) | Endpoint count, eligibility margin and mark thinning. |
| dependency | [Scalar enlargement](Yin_C_F0549_v1.md#argument) | Exterior test strengthened by (6), normalized combination and site choice. |
| dependency | [Directions](Yin_C_F0419_v1.md#direction) | Weighted small-ball estimate and copied-row comparison. |
| dependency | [Leakage](Yin_C_F0399_v1.md#proof) | Uniform trimmed control. |
| dependency | [Cap and frozen test](Yin_C_F0549_v1.md#visibility) | Recurrence, cap and additional translation dimensions. |
| dependency | [Stage choices](Yin_C_F0549_v1.md#choices) | Size and probability schedule. |
| review | [Independent review](../audits/reviews/Yin_R_F0558_v1.md#finding) | Independent review of the two-output scalar enlargement and candidate graph for general complex entries. |
