---
author: Yin
---

# Almost full exponential precision from the marked graph on a small disk

<a id="statement"></a>
## An additive error in the exponent

Use the [labeled star changes](Yin_C_F0438_v1.md#statement) with all graph conventions, order of choices, labels, source sets, numbers of tests and permitted lost tests as there.
Write \(b=\log n\) and take a deterministic real threshold
\[
                         n/b^3\le t\le n b^2,\qquad g=n/b^{16}.
\]
In place of \(\alpha\) and the two precision bounds use
\[
  \begin{array}{ll}
        \text{input bound in (2)}  & e^{-t},\\
        \text{output bound in (3)} & e^{-t+g}.
  \end{array}                                                         \tag{1}
\]
The conclusions there hold with this change, uniformly over such thresholds in the sense of any one sequence fixed before the random marks.
All other constants can be chosen independently of the sequence.

<a id="analytic"></a>
## One test gives two columns on the entire disk

In this application take \(\delta=\chi=1/50,\ \zeta=1/200\) in the graph result, with fixed \(0<u<1,\ 0<\eta<u/100\).
Use its \(\varepsilon,\lambda\), decreasing \(\varepsilon\) if needed to have \(\varepsilon<\min(u,\eta)/1000\).
Fix \(\gamma>0\), let \(D\) be a disk, \(D^+\) its concentric enlargement by the factor \(n^\gamma\), and use as parameter space a measurable subset \(\Omega\subset D\) of relative area at least \(0.9\), with its normalized area.
For each test suppose the vectors in the graph implication are the rows on \(V_0\) of
\[
               P(z) C(z),\quad
     \sup_{D^+}\|P\|\le e^l,\qquad
     \|C(z)\|,\|C(z)^{-1}\|\le e^l\quad(z\in\Omega)
\]
with \(P\) holomorphic of size \(n\)-by-two, \(C\) measurable of size two-by-two and \(l\ge0\).
Allow distinct matrices and parameter sets for the tests.

Assume all prerequisites of the graph implication on a configuration with its certificate, including the bounds on rows and directions on \(G_z\), with a chosen set \(S\) of \(\lfloor un\rfloor\) sources and (1).
For at least one test there are \(E\supset[n]\setminus V_0,\ |E|\le4\eta n\) and a fixed subspace \(V\) of dimension at most \(n^{1/10}\) such that
\[
        \sup_D \|(1-\pi_{\mathbb C^E+V})P\|
             \le \exp\{-t+C_*(g+l+t/\log n)\} .                        \tag{2}
\]
The constants in this proof may depend on the fixed parameters.
The result concerns the [precision needed for projected losses](../ledger/Yin_L_F0080_v9.md#precision) in [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## Two lengths of iteration on the first graph

In the [choice of moves and the graph split](Yin_C_F0438_v1.md#moves) the losses are counts of missing moves and tests.
There is no use of the numerical threshold.
Take the same choices through the [selection of the internal graph on the sources](Yin_C_F0438_v1.md#graph), including the degree and small-set bounds and the transverse pair condition.
Put \(n'=\lfloor un\rfloor\), \(H_0=\lceil10\log\log n'\rceil\) and
\[
              \sigma=g/(100 H_0),\qquad
              H_1=\lceil 2t/\sigma\rceil.
\]
Here \(H_1\le b^{20}\) for all large \(n\).
Projection onto the source line gives the two directed relations of the [recovery theorem](Yin_C_F0429_v1.md#statement) with error at most \(\xi=e^{-t}/c\), where \(c>0\) is the lower norm constant on the good sites.
The norm bounds, offset bounds and reciprocal wedge bounds in the retained graph cost fixed powers of \(n\).

Use the [intersection formulas](Yin_C_F0429_v1.md#formulas) with the new \(\xi,\sigma\), so a weak arrow has multiplier of modulus below \(e^{-\sigma}\).
Write \(Q=n^{C'}\) for a sufficiently large polynomial controlling one step.

* With [many weak arrows](Yin_C_F0429_v1.md#many), run \(H_1\) operations.
  The argument uses a fixed lower bound on the number of weak incoming pairs after starting from all but a small fraction of the vertices at any step.
  Its extension therefore applies at every new step, irrespective of the preceding omissions.
  The bound after \(j\) operations is
\[
                    (4Q^2)^j(e^{-j\sigma}+\xi).
\]
  All intermediate estimates are valid since \(H_1\log Q=o(\sigma)\).
  At the end the error is at most \(e^{-t+g/10}\).
  This branch uses no selected root vectors.
* With [few weak arrows](Yin_C_F0429_v1.md#few), retain the length \(H_0\) for paths in the graph of pairs strong in both directions.
  The same at most \(n'/(\log n')^2\) roots suffice.
  The bound after \(j\le H_0\) edges is \((2Qe^\sigma)^j\xi\).
  Since \(H_0\sigma=g/100\) and \(g=o(t)\), the bound and \(\xi\) meet the required \(Q^{-1}e^{-\sigma}\) input test with room to spare.
  Even after the common extension the error is at most \(e^{-t+g/10}\).

Use the additional two-line intersection from computed sources to the other retained sites as in the selection of the internal graph.
This gives error at most \(e^{-t+g/5}\) with at most \(6\lambda n\) sites of \(V_0\) missed.
All these estimates are at one sample of the chosen test.

<a id="count"></a>
## Counting with a higher degree in just one branch

Use the [sampling and validation proof](Yin_C_F0438_v1.md#count) with the output threshold of (1) when choosing the \(O(\log n)\) parameters.
Fix the first graph.
The common pool, the source set and the common signed lists for first graph edges still cost at most \(\exp(O(n\log n))\) choices in total.
As in the [formula count](Yin_C_F0429_v1.md#count), each sample uses only \(\exp(O(n))\) discrete choices of graph, formulas and sites.
In the long iteration the weak bits and the availability of transverse pairs are recorded once at each vertex.
Together with fixed tie breaking they determine all the repeated choices.
The rational degrees grow by a bounded factor per step, including each extension.

After fixing those discrete data count the signs separately for each sample.
Use as passing criterion on computed vectors a strictly larger threshold than \(e^{-t+g/2}\) and strictly smaller than \(2e^{-t+g/2}\), common within a sample and avoiding ties there.
The error \(e^{-t+g/5}\) times any fixed polynomial is negligible relative to the first of these thresholds, even allowing all candidate offsets, since \(K\) is fixed.
Thus a true wedge bounded by \(e^{-t}\) on computed sites passes, and a pass implies a true wedge bounded by \(e^{-t+g}\).
Square the moduli, clear denominators and include nonvanishing tests for all required denominators, as in the cited count.
There are polynomially many tests per sample and the threshold is one more real variable.
Use the [strict sign estimate](Yin_C_F0409_v2.md#signs) bounding the count by \((2+2\sum_i\deg f_i)^a\) for \(a\) variables.

For short paths the total degree is at most a fixed power of \(n\) and the variable count is \(O(n/b^2+n^\delta)\), including the pool.
For long iterations the log of the total degree plus two is \(O(b^{20})\) and the only vector variables are at pool sites, so there are \(O(1+n^\delta)\) real variables.
Both counts of sign patterns are bounded by \(\exp(O(n))\) per sample.
This separation matters since the larger degree could be too expensive if used with the root variables.
The same open tests and rational enumeration as in the formula count give the required measurable records.
Their total count after taking the product over samples and including all discrete choices is at most \(\exp(O(n\log n))\).
The [second graph bound](Yin_C_F0430_v1.md#validation) costs \(\exp(-c' b_n n\log n)\) for a list too small on a cut to contain the required number of second graph edges.
It applies unchanged before conditioning on success, since only the first graph and fixed candidate data have been used to enumerate the records.
The counts of lost moves and missed endpoints, the selection of one of the tests and the final restriction to a failing subset in the labeled star proof use only the two implications for a pass and these record and probability bounds.
They give (1) with the original exceptions and quantifiers.

<a id="transfer"></a>
## From a fixed area fraction to the whole small disk

Here is the quantitative analytic estimate used below.
If \(f\) is holomorphic with modulus at most \(e^A\) on \(D^+\) and at most \(e^B\) on a measurable fraction \(\omega>0\) of \(D\), \(A\ge B\), then
\[
                  \log\sup_D|f|
             \le B+C_{\gamma,\omega}(1+(A-B)/\log n).                  \tag{3}
\]
In particular the additive error is \(o(n)\) for \(A-B=o(n\log n)\) and a fixed positive lower bound on \(\omega\).

Indeed rescale \(D\) to the unit disk and use the Taylor polynomial through order
\[
                         j=\left\lceil 2(A-B+1)/(\gamma\log n)\right\rceil .
\]
Cauchy estimates on radius \(n^\gamma/2\) give error at most \(e^B\) on the unit disk eventually, by the geometric series.
For a nonzero polynomial of degree at most \(j\), the area mean of the deficit of its log modulus from the log supremum is at most \(Cj\).
This follows by factoring, since for each factor \(z-\lambda\) the disk mean of \(\log|z-\lambda|\) is at least \(\log(1+|\lambda|)-C\) by polar integration on bounded sets and the triangle inequality at infinity.
The deficit on the given fraction is at least the log of the polynomial supremum minus \(B+\log2\).
This proves (3) by adding back the error, also immediate for the zero polynomial.

<a id="compression"></a>
## The common subspace

Use the test output by (1).
At a parameter \(z_0\in\Omega\) meeting the good row tests, choose two disjoint sets inside \(S\) of size at least \(\eta n\) using the [separated projections](Yin_C_F0431_v1.md#panels).
Indeed within \(S\) fewer than a tenth of the sites miss the two norm bounds and fewer than a hundredth of those \(|S|\) sites can violate each wedge threshold among the good sites.
All cross wedges at that point have modulus at least a fixed positive constant.
For every target set of size at least \(\eta n\) each of these two source sets supplies at least \(n^{2-\chi}\) admissible ordered pairs.
Thus the [pair covering](Yin_C_F0431_v1.md#proof) gives at most \(\eta^{-1}n^{2\chi}\) groups with two anchors each, missing fewer than \(3\eta n\) sites in \(V_0\).
Take all unused sites as \(E\) and the direct sum of the [group coefficient spans](Yin_C_F0431_v1.md#division) as \(V\).
These have the required sizes by \(n-|V_0|\le\varepsilon n\) and \(\delta+2\chi<1/10\).

For every used pair \(i\to j\) take the indicated candidate with constants \(a_{ijp}\) on the pool \(U\), and form
\[
             f_{ij}=P_i\wedge\left(P_j-\sum_{p\in U}a_{ijp}P_p\right).
\]
Its log modulus on \(D^+\) is at most \(2l+O(\log n)\) by the polynomial bounds on all weights and reciprocals.
On at least \(0.8\) of \(D\) it is at most \(-t+g+2l\), by the determinant of the change of basis.
Thus (3) gives
\[
                       \log\sup_D |f_{ij}|
                                  \le -t+O(g+l+t/\log n).              \tag{4}
\]
For two anchors \(i,k\) the determinant \(d_{ik}=P_i\wedge P_k\) has log modulus at most \(2l\) on \(D^+\) and at least \(-2l-O(1)\) at \(z_0\).
By (3) it is at least \(-C(l+1)\) off a set of relative area less than \(1/4\) in \(D\), for sufficiently large fixed \(C\).
Otherwise apply (3) with \(A=2l,\ B=-C(l+1)\) and \(\omega=1/4\).

For any unit vector perpendicular to the group span take the row \(w\) obtained by contracting the group rows of \(P\) with this vector by the Hermitian inner product in the site index.
The two wedges \(P_i\wedge w,\ P_k\wedge w\) satisfy (4) after multiplication of the bounds on the moduli by \(\sqrt n\), since the pool terms cancel.
On the good set for \(d_{ik}\), division in the two-by-two system bounds each component of \(w\) by
\[
                             \exp\{-t+O(g+l+t/\log n)\}.
\]
Each is bounded by \(e^l\) on \(D^+\).
Applying (3) once more gives the same form of bound on all of \(D\), using the original upper bound directly when stronger.
Duality and summation over groups cost only polynomial factors, which proves (2).

## Current assessment

[Selected decision](#decision-precision-reviewed)

## Assessment history

### Decision precision-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:14 |
| status | open |
| reason | Long iteration without roots and short propagation from roots have separate sign counts. A larger disk permits a Taylor estimate with small additive loss. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Graph precision](#statement) | The labeled certificate with one deterministic threshold and a small additive loss. |
| argument | [Iterations](#proof) | Proof from the two recovery lengths through the application to analytic columns. |
| support | [Two columns](#analytic) | A common small subspace on the original disk. |
| support | [Counting](#count) | Different degrees and numbers of variables for each branch. |
| support | [Taylor estimate](#transfer) | From a fixed area fraction to a uniform bound. |
| support | [Projection](#compression) | Two anchors per group and denominator estimates. |
| dependency | [Labeled star changes](Yin_C_F0438_v1.md#statement) | Previous certificate, graph assumptions, constants and probability quantifiers. |
| dependency | [Precision needed for projected losses](../ledger/Yin_L_F0080_v9.md#precision) | Proposed precision improvement. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine planar application. |
| dependency | [Choice of moves and the graph split](Yin_C_F0438_v1.md#moves) | Pool, split, label choices and subset argument. |
| dependency | [Selection of the internal graph on the sources](Yin_C_F0438_v1.md#graph) | Interior graph, transverse pairs and extension to the other sites. |
| dependency | [Recovery theorem](Yin_C_F0429_v1.md#statement) | Deterministic graph hypotheses and allowed formulas. |
| dependency | [Intersection formulas](Yin_C_F0429_v1.md#formulas) | Three intersection and propagation estimates. |
| dependency | [Many weak arrows](Yin_C_F0429_v1.md#many) | Iteration with many small multipliers. |
| dependency | [Few weak arrows](Yin_C_F0429_v1.md#few) | Short paths from selected roots. |
| dependency | [Sampling and validation proof](Yin_C_F0438_v1.md#count) | Sampling, loss counts and final choice of a single test. |
| dependency | [Formula count](Yin_C_F0429_v1.md#count) | Discrete encoding, rational degrees and measurable strict decisions. |
| dependency | [Strict sign estimate](Yin_C_F0409_v2.md#signs) | Bound (2) on the number of strict patterns. |
| dependency | [Second graph bound](Yin_C_F0430_v1.md#validation) | Conditional probability on the unused edges before success. |
| dependency | [Separated projections](Yin_C_F0431_v1.md#panels) | Separation on the chosen source set. |
| dependency | [Pair covering](Yin_C_F0431_v1.md#proof) | Covering by two incoming anchors. |
| dependency | [Group coefficient spans](Yin_C_F0431_v1.md#division) | Group subspaces and projection against the pool coefficients. |

### Decision precision-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:19 |
| status | proved |
| reason | The review confirms both recovery lengths, separate counts, the disk estimate and the conditional implication for a threshold sequence fixed before marking. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Graph precision](#statement) | The labeled certificate with one deterministic threshold and a small additive loss. |
| argument | [Iterations](#proof) | Proof from the two recovery lengths through the application to analytic columns. |
| support | [Two columns](#analytic) | A common small subspace on the original disk. |
| support | [Counting](#count) | Different degrees and numbers of variables for each branch. |
| support | [Taylor estimate](#transfer) | From a fixed area fraction to a uniform bound. |
| support | [Projection](#compression) | Two anchors per group and denominator estimates. |
| dependency | [Labeled star changes](Yin_C_F0438_v1.md#statement) | Previous certificate, graph assumptions, constants and probability quantifiers. |
| dependency | [Precision needed for projected losses](../ledger/Yin_L_F0080_v9.md#precision) | Proposed precision improvement. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Affine planar application. |
| dependency | [Choice of moves and the graph split](Yin_C_F0438_v1.md#moves) | Pool, split, label choices and subset argument. |
| dependency | [Selection of the internal graph on the sources](Yin_C_F0438_v1.md#graph) | Interior graph, transverse pairs and extension to the other sites. |
| dependency | [Recovery theorem](Yin_C_F0429_v1.md#statement) | Deterministic graph hypotheses and allowed formulas. |
| dependency | [Intersection formulas](Yin_C_F0429_v1.md#formulas) | Three intersection and propagation estimates. |
| dependency | [Many weak arrows](Yin_C_F0429_v1.md#many) | Iteration with many small multipliers. |
| dependency | [Few weak arrows](Yin_C_F0429_v1.md#few) | Short paths from selected roots. |
| dependency | [Sampling and validation proof](Yin_C_F0438_v1.md#count) | Sampling, loss counts and final choice of a single test. |
| dependency | [Formula count](Yin_C_F0429_v1.md#count) | Discrete encoding, rational degrees and measurable strict decisions. |
| dependency | [Strict sign estimate](Yin_C_F0409_v2.md#signs) | Bound (2) on the number of strict patterns. |
| dependency | [Second graph bound](Yin_C_F0430_v1.md#validation) | Conditional probability on the unused edges before success. |
| dependency | [Separated projections](Yin_C_F0431_v1.md#panels) | Separation on the chosen source set. |
| dependency | [Pair covering](Yin_C_F0431_v1.md#proof) | Covering by two incoming anchors. |
| dependency | [Group coefficient spans](Yin_C_F0431_v1.md#division) | Group subspaces and projection against the pool coefficients. |
| review | [Independent review](../audits/reviews/Yin_R_F0453_v1.md#finding) | Graph and analytic bounds with the exact threshold quantifier, sign costs and use of two restricted source sets. |
