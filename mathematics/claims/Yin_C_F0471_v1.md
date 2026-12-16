---
author: Yin
---

# Ordered alternatives on marked stars with labels depending on a parameter

<a id="statement"></a>
## Conditional comparisons and a simultaneous graph conclusion

Use the [labeled graph implication](Yin_C_F0438_v1.md#statement), including its [marked edge conventions](Yin_C_F0430_v1.md#statement).
In particular the allowed undirected graph on \(V_0\subset[n]\) has the ordered cut lower bound \(0.4|I||J|\) for both sizes at least \(\lambda n\), and allowed edges have independent marks with common probability \(b_n/n\), \(b_n\to\infty,\ b_n\le\log n\).
Keep \(u,\eta,\delta,\chi,\zeta\) in the stated ranges, and the same order of choices of the constants \(\varepsilon,\lambda,m_0\) and the list length \(K\).
Thus \(|V_0|\ge(1-\varepsilon)n\), and one may require failure less than \(n^{-B}\) for any fixed \(B>0\) by choosing \(K\) accordingly.

Let \(\mathcal F\) be any event on the marked configurations.
The following comparison data are given for each star \(i\) on the members of \(\mathcal F\) agreeing off that star, separately for each such class.
Give each member \(x\) a real score \(h_i(x)\).
For comparisons \(h_i(y)\ge h_i(x)\), specify a relation of permitted ordered pairs \((x,y)\), always permitting equality \(x=y\).
On an auxiliary probability space for the class, give each member a measurable random label in a fixed finite alphabet of size at most \(M\).
Assume
\[
  \mathbb P_{\rm label}\{\text{labels of }x,y\text{ coincide}\}
        \le e_n\quad
      \text{if } h_i(y)\ge h_i(x)\text{ and }(x,y)\text{ is not permitted},       \tag{1}
\]
where \(e_n\to0\) is uniform.
A deterministic label and a requirement of equality of labels in addition to the order are included, with \(e_n=0\).
The auxiliary randomness only describes a condition on a fixed relation.

For all sufficiently large \(n\), outside probability less than \(n^{-B}\) in the original mark space, each \(x\in\mathcal F\) has the certificate of the labeled implication with these changes.

1. The two alternatives \(y\) of every supplied move both belong to the class of \(x\), have \(h_i(y)\ge h_i(x)\), and are permitted from \(x\).
   The distinguished difference and at most \(K\) additional signed differences in a common pool of size at most \(n^\delta\) are unchanged.
2. Write \(b=\log n\).
   Keep the fixed polynomial bounds on weights and reciprocal weights and all the constant norm and direction hypotheses on \(G_z\), but allow the all-site vector bound \(e^{2b^3}\).
   Replace the input and output wedge bounds (2) and (3) of that result by
\[
                 e^{-t},\qquad e^{-t+g},\qquad
                         t\ge n/b^3,\quad g=n/b^{16}.                 \tag{2}
\]
   This holds simultaneously for every such scalar \(t\), even one chosen from the member.
3. Take any \(\lfloor un\rfloor\) sources \(S\subset V_0\), any \(m\ge m_0\) tests, and at most 24 lost tests per move, with one fixed set of losses for all parameter values at that move.
   For all supplied moves from \(S\) on tests retained there, require the input wedge bound almost everywhere when the two endpoints belong to \(G_z\).
   One test then works for all cuts \(I\times J\) with \(I\subset S,\ J\subset V_0,\ |I|,|J|\ge\eta n\).
   At least \(n^{2-\chi}\) ordered allowed edges per such cut have a candidate list meeting the output wedge bound on measure at least \(1-\zeta\), separately for each edge.

The probability estimate is uniform for the given sequences \(e_n,b_n\) and fixed constants.
Finite Borel applications can use the same restricted certificate convention as in the labeled implication.
This addresses the [ordering proposal](../ledger/Yin_L_F0080_v11.md#ordered) for [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="proof"></a>
## Two diffuse laws with ordered comparisons

Use the constants \(\lambda,\rho,\varepsilon,m_0\) of the [move construction and split](Yin_C_F0438_v1.md#moves).
First assume the event has mass at least \(n^{-B}\) and seek one certificate.
For any law \(P\) on a class or any subset thereof and \(0<\alpha<1\), call \(x\) deficient if
\[
       P\{y:h_i(y)\ge h_i(x),\ (x,y)\text{ permitted}\}<\alpha .
\]
Its probability satisfies
\[
                P\{x\text{ deficient}\}\le 2M\alpha+e_n/\alpha .        \tag{3}
\]
Indeed for fixed auxiliary labels the members for which the mass with the same label and weakly higher score is below \(2\alpha\) have total mass at most \(2M\alpha\), by ordering within each label including all ties.
Otherwise deficiency requires at least \(\alpha\) mass of nonpermitted members with weakly higher scores and the same label.
By (1) the integral of that nonpermitted matching mass over \(x\) and the auxiliary randomness is at most \(e_n\).
This proves (3) by Markov's inequality.

Apply the [uniform injection and common pool argument](Yin_C_F0430_v1.md#moves), using the successful injections in the event itself, without imposing any label constraint.
Its degree exceptions, successful fraction, cell sizes and discarded positions are unchanged.
In a cell let \(P\) be the uniform law, and \(P_j\) that law conditional on the value \(j\) of the specified free coordinate.
Each injection gives a member in a single class since the rest of the row and the other edges are fixed.
The laws can be pushed forward to members in (3), even when several orderings give the same member.
For \(0<\gamma<\delta/16\) as in that argument take
\[
                        \alpha_n=\max(e_n^{1/3},n^{-\gamma}).
\]
Use (3) first under \(P\), then under each \(P_j\) averaged over the marginal of \(j\).
The actual injection is uniform in its cell before the extra tests.
Thus at each free position the extra conditional discarded probability is \(o(1)\), uniformly.
As in the cited proof the bound \(4b_n n\) on the total number of ordered marks is visible on the fiber.
The expected extra losses on those fibers given the event are \(o(b_n n)\), so with conditional probability tending to one they cost at most \(\rho b_n n/8\).
Use the cited proof with loss tolerance \(\rho/2\) before this extra discard to keep the total below \(\rho b_n n\).

At every retained position the actual \(j\) has marginal at least \(n^{-1-\gamma}\).
In each of \(P,P_j\) restrict to permitted weakly higher members from the actual one, retaining at least \(\alpha_n\) mass.
In \(P\) also forbid \(j\) at all free positions, losing at most \(k n^{-(1-\gamma)}=o(\alpha_n)\) of the original cell law for the fixed group length \(k\).
No common fixed position uses \(j\).
After normalization each projection onto \(r\ge1\) remaining free coordinates in either law has atom bounds
\[
          2\alpha_n^{-1} n^{-(1-3\gamma)r}
                           \le 2 n^{-(1-4\gamma)r}.
\]
Here the exponent \(1-3\gamma\) before restriction uses the lower marginal at \(j\) and the cell bound on \(r+1\) coordinates for \(P_j\).
The same trial pools of density \(n^{-1+\delta/2}\) therefore work since \(4\gamma<\delta/2\).
This supplies the two alternatives with \(K=2k\), which we fix before splitting the marks.

<a id="graph"></a>
## Counting all choices of precision at once

Use the same split and [first graph estimates](Yin_C_F0438_v1.md#graph) with a sufficiently large fixed \(D\).
The count of missing moves in the first graph is at most \(2\rho Dn\) with conditional split probability at least \(1/2\) for each successful member.
As there one test loses at most \(\rho Dn,\rho b_n n\) directed moves in the two graphs respectively, once the two total edge bounds hold.
The first graph properties have failure \(o(n^{-B})\) before conditioning.
The nets use only constant bounds on good sites.

At each sample of the selected test make exactly the deletions of that argument, including both orientations when either is missing or lost inside the source set.
On the retained part of \(S\) the hypotheses for [regular graph recovery](Yin_C_F0470_v1.md#statement) hold with
\[
 n'=\lfloor un\rfloor,\quad D'=uD,\quad\lambda'=2\lambda/u,\quad
                       a=\beta=1/2 .
\]
In detail, the remaining cut lower bound \(0.3D|I||J|/n\) suffices for sizes at least \(\lambda'n'\), and the degree, small set and vertex counts are those of the cited first graph estimates.
The transverse lower bound \(c^2/4\) there applies to the retained edges and to a pair in each required neighbor set.
The projection residual is at most \(c^{-1}e^{-t}\).
The offsets are bounded by \(K n^{2C}e^{2b^3}\) using the exponent \(C\) of the weight bounds.
The multipliers are bounded by \(c^{-1}(1+K n^{2C})e^{2b^3}\).
Thus one fixed \(A\) in regular graph recovery handles the residuals, all sizes and the polynomially many candidate labels per ordered pair.
There are at most \(2n^\delta\le(n')^{1/2}\) complex pool coordinates.
For large \(n\) the input precision \(t\) is in range and the exponent loss there is at most \(g\).

The recovered sources number at least \(n'-6\lambda n\) after all omissions, including the at most \(\lambda'n'\) extra ones in regular graph recovery.
Extend by incoming moves from these sources as in the first graph estimates.
At most \(\lambda n\) additional retained targets can have fewer than \(10^{-5}D'\) usable neighbors, by the cut estimate from the recovered sources and the \(3\rho Dn\) bound on missing or lost directed moves.
All the other retained targets have the two required transverse incoming directions.
There are at most \((4D)^2\) choices of incoming pairs at each retained target with the first graph edge lists fixed.
The extension part of regular graph recovery thus gives (2) in the sense of its pass records, omitting at most \(6\lambda n\) sites of \(V_0\) per sample in total.

Use the [sampling and validation argument](Yin_C_F0438_v1.md#count).
For a proposed test and its particular \(t\), choose \(s=\lceil L_0\log n\rceil\) samples with \(L_0\) sufficiently large so that meeting the output bound on at least \((1-\zeta/2)s\) samples assures measure at least \(1-\zeta\), simultaneously on all candidate pairs and lists.
This existence step uses only the polynomial number of candidates at that fixed threshold.
For the unconditional count, the first graph lists cost at most \((2n+1)^{4K Dn}\) once, and the choices of subgraphs and used sites cost \(\exp(O_D(n))\) per sample.
With the records above this gives \(\exp(O(n\log n))\) possibilities over all samples, including every precision.
List the ordered edges having a common candidate passing on computed endpoints on at least \((1-\zeta/2)s\) samples.
Conditional on the first graph, the chance of at least \(\eta^2 b_n n/8\) second graph edges from a list of size below \(n^{2-\chi}\) in a specified cut is at most \(\exp(-c_{\eta,\chi} b_n n\log n)\), using the list restricted to the cut.
This beats all record, pool and cut choices.
The marginal second graph estimates have failure \(o(n^{-B})\) as there.
The lower bound \(\eta^2 b_n n/4\) on each such cut from the sources loses at most \(2\rho b_n n\) edges for missing moves or lost tests and \(60\lambda b_n n/\zeta\) for endpoints computed too infrequently.
This proves the required count by the input implication and validation.

All unconditional failures together have probability \(o(n^{-B})\).
Consequently one can indeed choose a successful member and split inside the event.
The same argument works in every subset of mass at least \(n^{-B}\) by restricting the orders, labels and relations.
A certificate there works in the larger event, so the set without certificates has mass below \(n^{-B}\).
For Borel data one can use the measurable enumeration of the regular records and the finite graph, choice and integration tests of the validation argument.
In particular for a prescribed finite family of Borel applications one may impose only those implications for each candidate move system, keeping the same failure bound.

<a id="columns"></a>
## A polynomial consequence

For \(\delta=\chi=1/50,\ \zeta=1/200\) decrease \(\varepsilon\) if necessary below \(\min(\eta,u)/1000\).
Assume the certificate and hypotheses of the implication at (2), using for each test the [annulus law](Yin_C_F0469_v1.md#statement) with fixed enlargement exponent \(\gamma'>0\), restricted and normalized on a set of its measure at least \(0.9\).
Allow separate disks \(D\) and sets per test.
Take the vectors to be rows of \(P(z)C(z)\) on \(V_0\), where \(P\) is an \(n\)-by-two polynomial matrix of degree \(O(n)\) and
\[
   \sup_{n^{\gamma'}D}\|P\|\le e^l,\quad
   \|C(z)\|,\|C(z)^{-1}\|\le e^l
\]
with \(l\ge0\), using the last two bounds on the parameter set and at one point \(z_*\in D\) per test where the good row hypotheses also hold.
For one test there exist \(E\supset[n]\setminus V_0,\ |E|\le4\eta n\) and a fixed space \(V\) of dimension at most \(n^{1/10}\) with
\[
         \sup_D\|(1-\pi_{\mathbb C^E+V})P\|
                            \le \exp\{-t+2g+C_* l\}.                  \tag{4}
\]
Indeed apply [separation of the projections](Yin_C_F0431_v1.md#panels) at \(z_*\) inside \(S\) for the selected test.
The missing and exceptional counts there are at most \(\varepsilon n\) each, below \(0.01|S|\), so two sets of size at least \(|S|/5\) have cross wedges bounded below by a fixed positive constant.
Apply [polynomial column recovery](Yin_C_F0469_v1.md#columns) with these sets, the pool, measure lower bound \(1/2\) in the unrestricted annulus law, and input exponent \(t-g\) before changing coordinates.
The exponent loss for the coordinates is \(O(l+1)\), and the remaining \(O(n^{1-c'}+\log n)\) loss for fixed \(c'>0\) is \(o(g)\).
The dimension bound follows from \(\delta+2\chi=3/50\).

## Current assessment

[Selected decision](#decision-ordered-reviewed)

## Assessment history

### Decision ordered-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:54 |
| status | open |
| reason | Ranking compatible alternatives in two conditional laws preserves their diffuse bounds, and one graph count covers all thresholds. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered moves](#statement) | Classwise hypotheses, thresholds, tests and exceptional mass. |
| argument | [Rank estimate](#proof) | The two laws of injections and construction of the alternatives. |
| support | [Graph validation](#graph) | All thresholds in one family of records and the split and subset arguments. |
| support | [Polynomial consequence](#columns) | Central anchors and compression using annulus tests. |
| dependency | [Labeled graph implication](Yin_C_F0438_v1.md#statement) | Original graph conclusion and order of choices. |
| dependency | [Marked edge conventions](Yin_C_F0430_v1.md#statement) | Edge weights, lists, offsets and cut sizes. |
| dependency | [Ordering proposal](../ledger/Yin_L_F0080_v11.md#ordered) | Exploratory formulation only. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Convergence problem. |
| dependency | [Move construction and split](Yin_C_F0438_v1.md#moves) | Choice of tolerances, split and selection of a test. |
| dependency | [Uniform injection and common pool argument](Yin_C_F0430_v1.md#moves) | Cell decomposition, atom estimates and trial pools. |
| dependency | [First graph estimates](Yin_C_F0438_v1.md#graph) | First graph properties, internal parameters and incoming edges. |
| dependency | [Regular graph recovery](Yin_C_F0470_v1.md#statement) | Uniform records including arbitrary precision and extra targets. |
| dependency | [Sampling and validation argument](Yin_C_F0438_v1.md#count) | Counts, conditional second graph probability, missed endpoints and sampling. |
| dependency | [Annulus law](Yin_C_F0469_v1.md#statement) | Test probability and enlarged disks. |
| dependency | [Separation of the projections](Yin_C_F0431_v1.md#panels) | Two subsets separated uniformly at the central point. |
| dependency | [Polynomial column recovery](Yin_C_F0469_v1.md#columns) | Numerator estimates on the disk and fixed subspace. |

### Decision ordered-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:58 |
| status | proved |
| reason | Ranking in both laws leaves enough mass, and a uniform graph count is available before the threshold is selected. The independent inspection confirms the exceptional mass and the implication for polynomial tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered moves](#statement) | Classwise hypotheses, thresholds, tests and exceptional mass. |
| argument | [Rank estimate](#proof) | The two laws of injections and construction of the alternatives. |
| support | [Graph validation](#graph) | All thresholds in one family of records and the split and subset arguments. |
| support | [Polynomial consequence](#columns) | Central anchors and compression using annulus tests. |
| dependency | [Labeled graph implication](Yin_C_F0438_v1.md#statement) | Original graph conclusion and order of choices. |
| dependency | [Marked edge conventions](Yin_C_F0430_v1.md#statement) | Edge weights, lists, offsets and cut sizes. |
| dependency | [Ordering proposal](../ledger/Yin_L_F0080_v11.md#ordered) | Exploratory formulation only. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Convergence problem. |
| dependency | [Move construction and split](Yin_C_F0438_v1.md#moves) | Choice of tolerances, split and selection of a test. |
| dependency | [Uniform injection and common pool argument](Yin_C_F0430_v1.md#moves) | Cell decomposition, atom estimates and trial pools. |
| dependency | [First graph estimates](Yin_C_F0438_v1.md#graph) | First graph properties, internal parameters and incoming edges. |
| dependency | [Regular graph recovery](Yin_C_F0470_v1.md#statement) | Uniform records including arbitrary precision and extra targets. |
| dependency | [Sampling and validation argument](Yin_C_F0438_v1.md#count) | Counts, conditional second graph probability, missed endpoints and sampling. |
| dependency | [Annulus law](Yin_C_F0469_v1.md#statement) | Test probability and enlarged disks. |
| dependency | [Separation of the projections](Yin_C_F0431_v1.md#panels) | Two subsets separated uniformly at the central point. |
| dependency | [Polynomial column recovery](Yin_C_F0469_v1.md#columns) | Numerator estimates on the disk and fixed subspace. |
| review | [Independent review](../audits/reviews/Yin_R_F0475_v1.md#finding) | Ordered alternatives, common pool, graph uniformity, validation and the polynomial consequence with central anchors. |
