---
author: Yin
---

# Exact low rank after a scalar shift of the transpose defect

<a id="statement"></a>
## From random rank to deterministic entry tests

Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and arbitrary coupling over the sizes, for [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The assertions apply along deterministic subsequences and after any common deterministic diagonal unitary conjugation of the letters at each size.
Write \(W_j\) for the resulting letters.
Fix signs \(\sigma_j\in\{1,-1\}\) and put
\[
 X_j=\sigma_j W_j^{\mathsf T}-W_j,\qquad
           r_j=\min_{u\in\mathbb R}
                         \operatorname{rank}(X_j-u I_n).
\]
The following conditions are equivalent.

1. For each letter, \(r_j/n\to0\) in probability.
2. There are deterministic real \(t_j=t_{j,n}\to0\), zero for \(\sigma_j=1\), such that
\[
        F_j=X_j-(\sigma_j-1)t_j I_n,\qquad
                     \operatorname{rank} F_j=o(n)                    \tag{1}
\]
   almost surely in every coupling.
3. For such deterministic shifts, choose deterministic medians \(C_{j,il}\) of the entries of \(F_j\) on their real or purely imaginary lines at \(i\le l\), with Hermitian reflection below the diagonal.
   There exist deterministic \(T_*\subset[n]\) such that
\[
     |T_*|+\sum_j\operatorname{rank} C_j+
           \sum_j\sum_{i\le l,\ i,l\notin T_*}
                          \Pr\{F_{j,il}\ne C_{j,il}\}=o(n).          \tag{2}
\]
   Any fixed median choices work in the implication from 2.

Thus the shift in the first test need not be known before sampling.
All three conditions permit every \(F_j\) to have large operator norm.
For instance independent letters with positive sign on real symmetric entries and negative sign on imaginary alternating entries shifted by \(t_j I_n\) have \(F_j=0\).
Changing the laws on all edges touching a deterministic set of \(o(n)\) sites preserves the condition whenever the array assumptions are retained.
The [two repeated Jordan blocks](Yin_C_F0689_v1.md#realization) give one application with nonzero shift and identically singular denominators on odd sizes.

Here is additional information that we will use for condition 3.
Let \(P_*\) be the endpoints outside \(T_*\) of all failures of equality counted in (2), including singletons at the diagonal.
Then \(|P_*|=o(n)\) almost surely in every coupling.
On the complement of \(T_*\), \(F_j-C_j\) is supported on \(P_*\times P_*\).
On every \(O\subseteq T_*^c\),
\[
        \operatorname{ran} F_{j,O,O}
             \ \subseteq\ \pi_O(\operatorname{ran} C_j+\mathbb C^{P_*}).
                                                                        \tag{3}
\]
The deterministic ranks and the endpoint count suffice to [retain two products of independent marks with exactly signed differences](#cuts).

<a id="argument"></a>
<a id="shift"></a>
## Fixing the shift

Take one letter and suppress its index.
The matrix \(X\) is Hermitian.
Let \(u(W)\) be its lower median eigenvalue in increasing order.
On \(G=\{r\le n/8\}\) it is the unique eigenvalue of multiplicity at least \(7n/8\), and \(\operatorname{rank}(X-u(W)I)=r\).
Any two arrays on \(G\) giving distinct median values have
\[
                      \operatorname{rank}(X-X')\ge n-2n/8
\]
by subtracting their scalar parts and using subadditivity of rank.
Organize the independent data into \(n\) groups, the upper rows including the diagonals.
Changing a group costs rank at most two, by support on a row and a column.
Thus two such arrays must differ on at least \(3n/8\) groups.

Let \(a\) be a deterministic median of the real random variable \(u(W)\).
For large \(n\), each of the sets \(G\cap\{u(W)\le a\}\) and \(G\cap\{u(W)\ge a\}\) has probability at least \(1/3\).
For either set \(B\), the distance to \(B\) in number of differing groups is one-Lipschitz per group and zero on \(B\).
Use the entire finite-dimensional space of Hermitian inputs in this definition, with the given deterministic transformation.
The sets and the distance tests have real polynomial descriptions with quantifiers, for instance by a unitary diagonalization with ordered eigenvalues and by counting changed groups.
They are measurable by [real quantifier elimination](Yin_C_F0583_v1.md#convention).
The two tails of the distance \(D\) about its expectation are bounded separately at deviation \(u>0\) by \(\exp(-2u^2/n)\).
Indeed expose the groups in turn.
Each conditional difference of the expectations is centered in an interval of length at most one by the Lipschitz bound and independence.
The log moment generating function of such a difference, conditionally, has second derivative at most \(1/4\) by the variance in a length-one interval under exponential tilting.
Integrating twice, multiplying conditional bounds and optimizing exponential Markov proves the two tails.
Thus \(\mathbb E D=O(\sqrt n)\) since \(D=0\) with probability at least \(1/3\).
In particular \(\Pr(D\ge3n/8)\le e^{-c n}\).
Apply the result from the first set to \(G\cap\{u(W)>a\}\) and from the second to \(G\cap\{u(W)<a\}\).
It follows that \(\operatorname{rank}(X-a I)/n\to0\) in probability.
For positive sign one can use \(a=0\), since \(X^{\mathsf T}=-X\) then forces a nonzero eigenvalue to have multiplicity at most \(n/2\).

Always \(a\to0\) for the choices just made.
Replace the diagonal of \(X\) by zero where \(|W_{ii}|>1\), giving \(X'\).
This changes rank by \(o(n)\) in probability by (D-trunc).
Moreover \(n^{-1}\operatorname{Tr} X'\to0\) in probability by Cauchy–Schwarz and (D-trunc), and \(n^{-1}\|X'\|_{\rm HS}^2\) is tight by the second moments and truncation.
All but \(o(n)\) eigenvalues in probability are equal to \(a\).
The remaining ones contribute \(o(1)\) to the normalized trace in probability, again by Cauchy–Schwarz.
This proves the assertion for \(a\).
For negative sign set \(t=-a/2\).
The rank at the deterministic shift has expectation \(o(n)\) by boundedness after normalization.
The row concentration argument above with individual bound two gives summable tails at each positive fixed fraction.
This proves 2 simultaneously for all the letters.

<a id="median"></a>
## Testing equality rather than a fixed positive threshold

For 2 implies 3, use the [finite-size estimates (5) for entry differences and medians](Yin_C_F0676_v1.md#finite) one letter at a time.
Use the shifted Hermitian letter \(W-tI_n\), the same sign, scalar noise coefficient one and zero scalar drift.
In this use the drift comparison vanishes for every admissible pair of channel changes, so \(J_n(s)\) there is exactly \(n^{-1}\nu_s(C)\) and \(J_n^F(s)=n^{-1}\nu_s(F)\), with \(\nu_s\) counting singular values above \(s\).
The finite estimates allow any deterministic gauge and diagonal laws.
The scalar coefficient meets their upper and lower bounds.

With an independent entry copy write
\[
 p_{il}=\Pr\{F_{il}\ne F'_{il}\},\qquad
         m_n(0)=\frac1n\min_B
                   \left(|B|+\sum_{i\le l,\ i,l\notin B}p_{il}\right).
\]
If \(m_n(0)+\operatorname{rank}(C)/n\) were bounded below by \(2\epsilon>0\) along a subsequence, take deterministic \(s_n>0\) sufficiently small there that \(m_n(s_n)+J_n(s_n)\ge\epsilon\).
Such choices exist by convergence of the finitely many entry counts and rank tests as \(s\downarrow0\) at each size.
The second finite estimate gives \(\operatorname{rank} F\ge c_\epsilon n\) with probability tending to one.
This contradicts 2.
Consequently both terms tend to zero.
For an entry with any median on its line, the failure probability is at most \(2p_{il}\), by comparison with an independent copy on the opposite closed side of the median.
Taking the union of minimizing \(B\)'s over the fixed letters gives (2).

Conversely the sum of the failure indicators in (2) is a sum of independent Bernoulli variables of total mean \(o(n)\).
Its exponential moment at one is at most \(\exp((e-1)\sum p)\) with \(p\) now ranging over the individual failure probabilities.
Exponential Markov and Borel–Cantelli give \(o(n)\) failures almost surely.
Each contributes at most two endpoints.
The stated support and (3) follow, and the rank on the full square is at most \(\operatorname{rank} C_j+2|T_*|+|P_*|\).
This proves 3 implies 2, and 2 immediately implies 1.

<a id="cuts"></a>
## Independent changes with the exact signs

For the [ordinary preparation with additional output spaces](Yin_C_F0419_v1.md#statement), use \(T_*\) within the initial omission, \(P_*\) as an additional set of coordinates, and include the ranges of all the \(C_j\) and their conjugates in the deterministic part of the output space.
An endpoint in any deterministic initial interval is detected by the diagonal data and the edges meeting that interval.
The bound on the number of endpoints can be imposed with a deterministic sublinear upper schedule and summable failures, by the exponential estimate above or by sufficiently late starts at each fixed tolerance.
Thus these choices allow the [summable ordinary construction](Yin_C_F0545_v1.md#sites).
Use also the spans of both orientations of the omitted columns and the prescribed independent Gaussian lists, if required.
For a fixed support size limit, exclude from the available sites outside the reserved interval those having large projection onto this translation space.
Indeed for a site projection norm threshold \(\gamma>0\) the count removed is at most the dimension divided by \(\gamma^2\), by trace.
Taking \(\gamma\) sufficiently small gives projection norm at most \(1/2\) on each allowed support, by Cauchy–Schwarz.
Arbitrarily many fixed requirements can be included along sufficiently slow finite stages.

Fix one marked color.
Use the [independent pair representation and the cut bounds](Yin_C_F0441_v1.md#statement) for that letter alone, with mark probability \(p_n=b_n/n,\ b_n\to\infty,\ b_n\le\log n\).
Use complete records independently over the edges.
One may do this on an extension of any given array by sampling the remaining records conditionally on the actual entries.
The usual exposure of the ordinary construction uses the diagonal data and entries touching the reserved interval to choose \(T\), then the records touching \(T\).
The endpoint information on the initial interval only uses the same exposed edges.
The other letters can be exposed in full for this cut.

Discard from the eligible positions outside \(T_*\) in the marked color each pair at which either candidate would fail the prescribed median equality.
For this test include the deterministic phases of the original site conjugation in the candidate coordinates.
The expected number of these discarded pairs is at most
\[
        \frac{1}{\min(p_n,1-p_n)}
                     \sum_{i<l,\ i,l\notin T_*}
                                  \Pr\{F_{j,il}\ne C_{j,il}\}
                                    =o(n^2/b_n).
\]
Indeed given the two candidates and eligibility the original law chooses a failing candidate with at least the indicated minimal probability on this event.
The number discarded is \(o(n^2)\) with probability tending to one.
It is also \(o(n^2)\) almost surely by independence of the full edge records and the same exponential moment bound.
On the remaining eligible positions the increment \(d_{il}\) in the marked letter satisfies
\[
                    \bar d_{il}=\sigma_j d_{il},\qquad
                   1/(3n)\le |d_{il}|\le 2n^2 .                       \tag{4}
\]
Indeed subtraction cancels the shared median, even when it is nonzero.
The modulus bounds are those of the original representation.

Expose the remaining candidate and eligibility data and the other marks except those still eligible for use.
The full \(P_*\) can now be found before exposing any of these last marks.
Ineligible positions and discarded candidates have been resolved, and either state at a retained position passes the equality test.
Thus the enlarged space in (3), the translations and the available-site list are fixed at this stage.
There is no conditioning on success of any estimate for those marks.
This order leaves product marks, since only data exposed before each selection decide the next indices.
Equivalently fix the exposed records at the initial interval first, then the omitted records, then each remaining candidate and every discarded mark.
On this section the unchanged coordinates are product Bernoulli variables.

Consequently [the two disjoint cuts](Yin_C_F0633_v1.md#primary) for primary and secondary changes still have at least \(n/5\) available centers with at least \(n/20\) eligible neighbors and degree between \(b_n/50\) and \(2b_n\), with probability tending to one.
Indeed use two pairs of nearly equal quarter intervals intersected with the available set.
For either cut, if \(n/100\) or more remaining centers have fewer than \(n/20\) eligible neighbors, the original lower bound \(0.4|I||J|\) on the cut from these centers to the available leaf interval contradicts the deletion of only \(o(n^2)\) eligible edges.
Use a fixed cut fraction below \(1/100\).
Given the exterior and these lists, the retained degrees are binomial with means between \(b_n/20\) and \(b_n\).
The probability of missing the degree interval is \(o(1)\) per such center by the variance bound.
Markov's inequality controls their fraction, or one may use the stronger independent row bounds in the cut proof.
The upper incidence bound for the marked edges on any small set of leaves is inherited by deletion.
It can be imposed as a test on the actual sample before passing to a positive section.
This gives the exposure and exact directions without asserting a conditional cut bound after selection by the inverse values.

Finally let \(E\) be any conjugation-invariant site space containing the axes on \(T_*\cup P_*\) and the deterministic ranges above.
Write \(B\) for a real isometry onto \(E^\perp\).
Then
\[
     \big(B^*(W_j-t_j I_n)B\big)^{\mathsf T}
              =\sigma_j B^*(W_j-t_j I_n)B .
\]
This follows by compressing (3) and using the reality of \(B\).
The original letters are kept on the full sample, including the exceptional entries.

## Current assessment

[Selected decision](#decision-shifted-rank-reviewed)

## Assessment history

### Decision shifted-rank-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:55 |
| status | open |
| reason | A deterministic median of the selected eigenvalue and the finite entry tests would reduce a random rank condition to signed changes and known exceptional ranges. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Low rank after a scalar shift](#statement) | Equivalence of the random and deterministic tests, endpoint and range conclusions and the two products of changes. |
| argument | [Proof](#argument) | Whole argument from the median eigenvalue to the exact compressed signs. |
| support | [Shift](#shift) | Deterministic choice and convergence to zero. |
| support | [Small thresholds](#median) | Passing from finite concentration estimates to equality. |
| support | [Retained positions](#cuts) | Independent marks, exposure, degree bounds and common site compressions. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array conventions and triangular independence. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role in the Moore–Penrose comparison. |
| dependency | [two repeated Jordan blocks](Yin_C_F0689_v1.md#realization) | Example on odd sizes with nonzero shift and singular denominator. |
| dependency | [real quantifier elimination](Yin_C_F0583_v1.md#convention) | Measurability of distances in number of differing groups. |
| dependency | [finite-size estimates (5) for entry differences and medians](Yin_C_F0676_v1.md#finite) | Second implication of (5) at an arbitrarily small deterministic threshold on one shifted letter. |
| dependency | [ordinary preparation with additional output spaces](Yin_C_F0419_v1.md#statement) | Endpoint measurability and allowed subspaces in the preparation. |
| dependency | [summable ordinary construction](Yin_C_F0545_v1.md#sites) | Ordinary sites with slowly growing deterministic stages. |
| dependency | [independent pair representation and the cut bounds](Yin_C_F0441_v1.md#statement) | Candidates, common intensity, degree and upper incidence bounds. |
| dependency | [the two disjoint cuts](Yin_C_F0633_v1.md#primary) | Exposure of the two nearly equal cuts and conditional degrees. |

### Decision shifted-rank-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T06:02 |
| status | proved |
| reason | The independent review checks the deterministic scalar selected by concentration, the zero-threshold use of the finite estimates and the order of the candidate disclosures. This gives both the rank equivalence and the signed changes under the stated coupling convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Low rank after a scalar shift](#statement) | Equivalence of the random and deterministic tests, endpoint and range conclusions and the two products of changes. |
| argument | [Proof](#argument) | Whole argument from the median eigenvalue to the exact compressed signs. |
| support | [Shift](#shift) | Deterministic choice and convergence to zero. |
| support | [Small thresholds](#median) | Passing from finite concentration estimates to equality. |
| support | [Retained positions](#cuts) | Independent marks, exposure, degree bounds and common site compressions. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Array conventions and triangular independence. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role in the Moore–Penrose comparison. |
| dependency | [two repeated Jordan blocks](Yin_C_F0689_v1.md#realization) | Example on odd sizes with nonzero shift and singular denominator. |
| dependency | [real quantifier elimination](Yin_C_F0583_v1.md#convention) | Measurability of distances in number of differing groups. |
| dependency | [finite-size estimates (5) for entry differences and medians](Yin_C_F0676_v1.md#finite) | Second implication of (5) at an arbitrarily small deterministic threshold on one shifted letter. |
| dependency | [ordinary preparation with additional output spaces](Yin_C_F0419_v1.md#statement) | Endpoint measurability and allowed subspaces in the preparation. |
| dependency | [summable ordinary construction](Yin_C_F0545_v1.md#sites) | Ordinary sites with slowly growing deterministic stages. |
| dependency | [independent pair representation and the cut bounds](Yin_C_F0441_v1.md#statement) | Candidates, common intensity, degree and upper incidence bounds. |
| dependency | [the two disjoint cuts](Yin_C_F0633_v1.md#primary) | Exposure of the two nearly equal cuts and conditional degrees. |
| review | [Independent review](../audits/reviews/Yin_R_F0701_v1.md#finding) | Independent review of scalar shift selection, the entry criterion and the two products of changes. |
