---
author: Yin
---

# Independent marks testing the directions of the variances

<a id="statement"></a>
## Two candidates per active pair

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), centered normalized strict upper entries of second moment \(1/n\), and fixed active complex coefficients in
\[
                  X=\sum_{\beta=1}^g c_\beta W_\beta,\qquad
                               \sum |c_\beta|^2=1.
\]
Write \(X^\circ\) for the zero-diagonal part.
For phases \(|p_i|=1\), \(P=\operatorname{diag}(p_i)\), define
\[
          \mathcal E_n(p)=\frac1n\mathbb E\|
                      (X^\circ)^{\mathsf T}P+P X^\circ\|_{\rm HS}^2 .   \tag{1}
\]
This is evaluated as a deterministic function at each \(p\).
In particular the expectation always uses the original laws.

There is a representation preserving the input distribution in which unordered pairs have independent data.
One can first reveal the candidate data and an eligible graph, and then on its edges take independent marks with a common probability \(b_n/n\), where \(b_n\to\infty,\ b_n\le\log n\).
An eligible edge has two fixed candidate values for **one** active color.
Use the second precisely when marked, keeping every other color fixed.
For an edge from \(i\) to \(l\) let \(d_{il}\) be the difference in \(X_{il}\) from an absent to a present mark.
Thus
\[
       d_{il}=c_\beta D,\qquad d_{li}=c_\beta\overline D,\qquad
                          1/(3n)\le |D|\le 2n^2                        \tag{2}
\]
for the chosen color and orientation.
All diagonal variables have their given laws independently of these data.

For any fixed \(0<\lambda<1/10\), outside probability exponentially small in \(n\), the graph has the following properties with counts for ordered edges, even when the sets overlap.

* All cuts \(I,J\) of sizes at least \(\lambda n\) have at least \(0.4|I||J|\) eligible edges and at least \(0.3 b_n |I||J|/n\) marked edges.
* There are at most \(4b_n n\) ordered marked edges.
  Every set of at most \(\lambda n\) sites is incident to at most \(6\lambda b_n n\) ordered marked edges, counting both orientations.
* For some fixed \(c_\lambda>0\), simultaneously for all phases,
\[
 \mathcal E_n(p)\ge\lambda\quad\Longrightarrow\quad
 \#\left\{(i,l)\ {\rm marked}:
    |p_i d_{il}+p_l d_{li}|\ge c_\lambda |d_{il}|\right\}
                                              \ge c_\lambda b_n n.     \tag{3}
\]

The eligible cut estimate concerns candidate data.
The other conclusions concern the full sample.
The representation is for the [first-index question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), where the geometry of the actual marks matters in the [cancellation test](Yin_C_F0440_v1.md#statement).

<a id="ratios"></a>
## From ratios on marked edges to a deterministic phase

Fix deterministic minimizers \(q^{(n)}\) of (1), which exist by continuity on the compact torus.
Consider any sequence of configurations meeting the preceding conclusions eventually for every fixed positive rational \(\lambda<1/10\).
This condition holds almost surely under each coupling of the represented samples.
Along this sequence or any subsequence let \(R_i\ne0\) be arbitrary complex numbers, possibly depending on the configuration.
Suppose
\[
                 \left|1+\frac{R_l d_{li}}{R_i d_{il}}\right|=o(1)
\]
uniformly except for \(o(b_n n)\) ordered marked edges.
One can ignore \(o(n)\) sites with no such ratios by assigning arbitrary nonzero values there.
Then
\[
              \mathcal E_n(q^{(n)})\to0,\qquad
          |\mu_n R_i-q^{(n)}_i|=o(1)
                    \quad\text{off }o(n)\text{ sites}                 \tag{4}
\]
for some common nonzero scalar \(\mu_n\).
One can take \(|\mu_n|\) equal to the reciprocal of a median of \(|R_i|\).

<a id="sampling"></a>
## Sampling a difference with its squared weight

The [independent candidate construction](Yin_C_F0433_v1.md#inputs) is modified to favor directions of significant variance.
Choose a deterministic \(u_n\downarrow0\) sufficiently slowly so that uniformly outside \(o(n^2)\) unordered pairs for every color, for a normalized upper entry \(Y\) with independent copy \(Y'\),
\[
              n\mathbb E |Y|^2\mathbf1_{\{|Y|>u_n\}}=o(1),\qquad
        L=\mathbb E |Y-Y'|^2 \mathbf1_{\{1/n\le|Y-Y'|\le 2u_n\}}
                                    =(2+o(1))/n .                       \tag{5}
\]
This follows by averaging (L-off) and taking a slow sequence of cutoffs.
Indeed the difference has second moment \(2/n\).
Its upper tail beyond \(2u_n\) costs \(o(1/n)\) by splitting on which copy is larger, and the lower cutoff costs at most \(1/n^2\).

On each retained pair choose one color uniformly independently, and for that color use the following law.
Let \((U,V)\) have the joint law of the two copies multiplied by
\[
              |Y-Y'|^2\mathbf1_{\{1/n\le|Y-Y'|\le 2u_n\}}/L .
\]
Choose an endpoint with a fair coin for the candidate \(Y^1\), of law \(\mu^1\).
Writing \(\mu\) for the original law, one has \(\mu^1\le 4u_n^2\mu/L\).
Thus we can take common \(b_n\to\infty,\ b_n\le\log n\), with \(p_n=b_n/n\le L/(4u_n^2)\) at all such positions and colors, and write
\[
                        \mu=(1-p_n)\mu^0+p_n\mu^1 .
\]
Take \(Y^0\) independently of the pair and the coin, of law \(\mu^0\).
Use the two choices according to an independent mark of probability \(p_n\).
Take all other colors independently with their original laws.
Even conditional on the color selected, the resulting original entries at the pair have the required independent product law.
Use no candidates on the discarded positions and sample them as originally.

Require for eligibility \(|Y^0|,|Y^1|\le n^2\) and \(|D|=|Y^1-Y^0|\ge1/(3n)\).
Reveal the marks on the ineligible pairs together with the candidates and the remaining fixed data.
Only eligible marks enter any count.
Each retained position has eligibility probability at least \(0.49\) for large \(n\).
Indeed \(\mu^1\) charges a disk of radius \(1/(3n)\) by at most one half since both endpoints cannot be there.
The upper cutoffs cost \(o(1)\) by the displayed domination and \(\mu^0\le 2\mu\).
Both cut estimates and the total and incident counts now follow from the exponential bounds on independent indicators with weights at most two, as in the [graph estimates](Yin_C_F0430_v1.md#graphs).
For each fixed cut the \(o(n^2)\) discarded positions and diagonal are negligible.
The exponents for the cut estimates are of order at least \(c_\lambda' n^2\) and \(c_\lambda' b_n n\), respectively, against \(4^n\) choices.
For the incident bound the mean ordered count is at most \(2\lambda b_n n\), and the same estimates give the stated uniform bound.

<a id="directions"></a>
## Retaining any fixed amount of phase discrepancy

For a fixed pair \(i<l\) and phases define \(T(x)=p_i x+p_l\bar x\).
For a retained position and color, if \(n\mathbb E|T(Y)|^2\ge\delta>0\), then with fixed positive probability depending only on \(\delta\) the edge is eligible and \(|T(D)|\ge c_\delta|D|\), conditional just on selecting this color.
Indeed by (5),
\[
             \mathbb E\frac{|T(U-V)|^2}{|U-V|^2}
                          =n\mathbb E|T(Y)|^2+o(1).
\]
Here centering gives \(2\mathbb E|T(Y)|^2\) before cutting the difference moment, and \(|T(x)|\le2|x|\) bounds the error uniformly in the phases.
Since the ratio is at most four, the event \(|T(U-V)|\ge c_1|U-V|\) has probability at least \(c_1>0\) for a sufficiently small constant depending on \(\delta\).

Also \(\mathbb P\{|U-V|<c_2/\sqrt n\}\le c_2^2/(nL)\).
For \(C\ge1\),
\[
            \mathbb P\{\min(|U|,|V|)> C/\sqrt n\}
                                      \le \frac{4}{nLC^2}.
\]
For this last bound use \(|Y-Y'|^2\le 2|Y|^2+2|Y'|^2\), independence and Markov for the other copy.
Moreover \(\mathbb P\{|Y^0|>C/\sqrt n\}\le2/C^2\).
Choose \(c_2\) small and \(C\) large so the favorable event for \(T(U-V)\) still has probability at least \(c_1/2\) after excluding these events.
Both possible differences with \(Y^0\) then have modulus at most \((1+2C/c_2)|U-V|\).
At least one has \(T\)-image of modulus at least \(c_1|U-V|/2\).
That endpoint meets the eligibility cutoffs for large \(n\), since its difference has modulus at least \(c_1 c_2/(4\sqrt n)\) and the endpoints themselves are bounded by \(C/\sqrt n+2u_n\).
The fair endpoint choice proves the assertion.

For fixed \(p\), independence and centering give
\[
     \mathcal E_n(p)=\frac{2}{n^2}\sum_{i<l}\sum_\beta |c_\beta|^2
         n\mathbb E|p_i W_{\beta,il}+p_l\overline{W_{\beta,il}}|^2 .
\]
Every term after the color average is at most four.
If \(\mathcal E_n(p)\ge\lambda/2\), at least a fixed positive fraction of pairs are retained and have one color with \(n\mathbb E|T(Y)|^2\ge\lambda/4\).
The uniform selection of a color and the preceding single-pair test give a fixed lower probability for favorable eligible data on each such pair.
Including the independent marks gives a count at least \(c b_n n\) of marked edges satisfying the relative test at a fixed positive threshold, with failure at most \(\exp(-c b_n n)\) after reducing \(c>0\).
Use a fixed fine net of the circle independently at each site.
There are \(\exp(O_\lambda(n))\) net choices.
The energy changes by at most \(8\max_i|p_i-p_i'|\) by the displayed formula and the second moments.
The tested relative discrepancy on an edge changes by at most \(2\max_i|p_i-p_i'|\) by (2).
Choose the net size before \(n\) to retain the half-energy test and half the resulting positive relative threshold.
The union bound proves (3).

<a id="comparison"></a>
## Agreement with a minimizer

Let \(m_n\) be the median in the ratio statement.
The incident bound permits the exceptional sites there.
The two orientations have equal weight modulus, so \(|R_l|/|R_i|=1+o(1)\) on the remaining marked edges.
For any fixed \(\delta>0\) the set \(|R_i|>(1+\delta)m_n\) has size \(o(n)\), by the cut to the set \(|R_l|\le m_n\).
Otherwise a fixed positive fraction of \(b_n n\) edges would fail the ratio test.
The lower tail follows similarly by reversing sets.
Thus \(|R_i|/m_n=1+o(1)\) off \(o(n)\) sites, by taking tolerances slowly to zero.

For \(p_i=R_i/|R_i|\) the discrepancy in (3) divided by \(|d_{il}|\) tends to zero except for \(o(b_n n)\) marked edges.
It follows that \(\mathcal E_n(p)\to0\), hence \(\mathcal E_n(q^{(n)})\to0\).
Write \(q=q^{(n)},\ h_i=q_i/p_i\).
For any pair and one color the difference
\[
     q_i Y+q_l\bar Y-h_i(p_i Y+p_l\bar Y)=(h_l-h_i)p_l\bar Y
\]
has expected squared modulus \(|h_l-h_i|^2/n\) when the phases are held fixed.
Summing in the deterministic energy formula gives
\[
                n^{-2}\sum_{i,l}|h_l-h_i|^2
                            \le 2\mathcal E_n(p)+2\mathcal E_n(q).
\]
Some \(h_i\) is within \(o(1)\) of the others outside \(o(n)\) sites, by averaging and Markov.
Take \(\mu_n=h_i/m_n\) to obtain (4).
This calculation uses no independence of the proposed ratios from the realized data.

## Current assessment

[Selected decision](#decision-directions-reviewed)

## Assessment history

### Decision directions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:31 |
| status | open |
| reason | Sampling a squared difference and choosing one endpoint preserves the tested directions while leaving independent marks. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Directional marks](#statement) | Representation, cut estimates and uniform energy test. |
| argument | [Candidate construction](#sampling) | Full proof starting with the conditional laws, the graph and marked counts. |
| support | [From ratios to phases](#ratios) | Pathwise statement also on subsequences. |
| support | [A uniform direction test](#directions) | Energy transfer and nets over all phases. |
| support | [Normalization of ratios](#comparison) | Cut and second moment argument with a deterministic minimizer. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input moments and independent triangles. |
| dependency | [First-index question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope. |
| support | [Cancellation test](Yin_C_F0440_v1.md#statement) | Application to marked positions. |
| dependency | [Independent candidate construction](Yin_C_F0433_v1.md#inputs) | Original construction with unweighted separation and common mark probability. |
| dependency | [Graph estimates](Yin_C_F0430_v1.md#graphs) | Weighted indicator bounds on ordered cuts and incident counts. |

### Decision directions-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:35 |
| status | proved |
| reason | The squared weight retains every fixed amount of directional variance, while the endpoint choice leaves independent marks. Independent inspection verifies the uniform phase test and comparison with a deterministic minimizer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Directional marks](#statement) | Representation, cut estimates and uniform energy test. |
| argument | [Candidate construction](#sampling) | Full proof starting with the conditional laws, the graph and marked counts. |
| support | [From ratios to phases](#ratios) | Pathwise statement also on subsequences. |
| support | [A uniform direction test](#directions) | Energy transfer and nets over all phases. |
| support | [Normalization of ratios](#comparison) | Cut and second moment argument with a deterministic minimizer. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input moments and independent triangles. |
| dependency | [First-index question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope. |
| support | [Cancellation test](Yin_C_F0440_v1.md#statement) | Application to marked positions. |
| dependency | [Independent candidate construction](Yin_C_F0433_v1.md#inputs) | Original construction with unweighted separation and common mark probability. |
| dependency | [Graph estimates](Yin_C_F0430_v1.md#graphs) | Weighted indicator bounds on ordered cuts and incident counts. |
| review | [Independent review](../audits/reviews/Yin_R_F0445_v1.md#finding) | The representation and the pathwise implication from cancellation on all but a vanishing proportion of the marks. |
