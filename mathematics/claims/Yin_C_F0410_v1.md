---
author: Yin
---

# Restoring ordinary sites in a matrix with extra coordinates and an approximate transpose symmetry

<a id="statement"></a>
## Hypotheses at a sequence of principal restrictions

Use increasing singular order and \(J^-(M)=\sum_i\log^-s_i(M)\), allowing infinity.
Throughout, \(q\) and the finite number of colors are fixed, and bounded coefficients have uniform bounds independent of the size and the frozen data under consideration.
At size \(n\), let \(M_0\) be a square matrix with \(n\) ordinary sites of \(q\) channels each and possibly additional coordinates.
For each fixed \(u\ge0\), write \(M_u\) for the principal matrix obtained by deleting the last \(u\) ordinary sites.
It suffices to have these matrices for \(0\le u\le l_n\) with \(l_n\to\infty\), coherently nested.
The order and the number of additional coordinates can be random.
Take events \(\mathcal E_n\), possibly depending on all data.
A convergence assertion **on** these events means the probability of their intersection with the stated violation tends to zero.
No independence is imposed on the events.

Assume the following.

1. On \(\mathcal E_n\), \(n^{-1}\log^+\|M_u\|\to0\) in probability for each fixed \(u\), and
\[
        \lim_{B\to\infty}\sup_{u\ge0}\limsup_n
          \mathbb P\{\mathcal E_n,\ J^-(M_u)>Bn\}=0 .                   \tag{1}
\]
2. For each fixed \(u,d,r\), where \(d\ge1,\ r\ge0\), every sufficiently small fixed \(a>0\), and every \(\tau,\epsilon>0\), there is a fixed \(\beta>0\) such that the following test fails on \(\mathcal E_n\) with limsup probability at most \(\epsilon\).
For all but at most \(\tau n^r\) ordered lists of \(r\) distinct ordinary sites with set \(J\), every isometry \(Z\) of width \(d\) into the input satisfying
\[
                   \|\pi_{J^c}M_u Z\|\le e^{-2an}
\]
obeys
\[
           \#\{i\text{ ordinary outside }J:
                     |\operatorname{Tr}(C^*Z_i)|\ge e^{-an}\}
                     \ge\beta n\qquad
                  (C\in M_{q,d}(\mathbb C),\ \|C\|_{\rm HS}=1).         \tag{2}
\]
Require this also for \(M_u^*\).
The restriction \(\pi_{J^c}\) keeps all additional coordinates, and \(Z_i\) is the ordinary block of \(q\) rows.
For \(r=0\) use the single empty list.
3. For fixed \(u\ge0\) and \(h\in\{1,2,2q\}\), we have a conditioning under which \(M=M_{u+h}\) is fixed and the following bordered matrix uses independent fresh entries:
\[
       \widehat M=\begin{pmatrix}
                      M&C^0+C\\ R^0+R&D
                   \end{pmatrix},\qquad
        R_{ai}=\sum_j w_{aji}B_j,\qquad
        C_{ia}=\sum_j\bar w_{aji}B_j.                                  \tag{3}
\]
Here \(1\le a\le h\).
The formulas apply at a common set of ordinary old sites missing \(o(n)\) sites.
Elsewhere, including the additional coordinates, the random parts \(R,C\) are zero.
The set, offsets \(R^0,C^0\), new block \(D\) and finitely many bounded \(q\)-square coefficients \(B_j\) are fixed in the conditioning, with
\[
               \sum_j B_j^* B_j\succeq c I_q,\qquad
               \sum_j B_j B_j^*\succeq c I_q
\]
for a fixed \(c>0\).
The offsets and \(D\) have norm at most \(e^{o(n)}\).
The fresh entries are conditionally centered with second absolute moment \(1/n\) and
\[
         n\mathbb E\big[|w_{aji}|^2\mathbf1_{\{|w_{aji}|>\eta_n\}}
                                 \mid\text{frozen data}\big]=o(1)       \tag{4}
\]
uniformly, with \(\eta_n\downarrow0,\ \eta_n\ge n^{-1/4}\).
It suffices that these frozen bounds and laws hold on sets of frozen data missing \(o(1)\) probability on \(\mathcal E_n\), with deterministic error bounds there.
For a fixed \(c_0>0\), on \(\mathcal E_n\) outside probability \(o(1)\),
\[
                           \|M_u-\widehat M\|\le e^{-c_0 n}             \tag{5}
\]
in the indicated ordering.
One may use a different conditioning for each \(u,h\).
All laws for (3) are taken **before** restricting to \(\mathcal E_n\).

Then for every \(b>0\) and fixed \(u\),
\[
             \mathbb P\{\mathcal E_n,\ s_2(M_u)\le e^{-bn}\}\to0 .       \tag{6}
\]
The same conclusion holds for \(s_1(M_u)\) on intersecting the event with either of
\[
 \begin{array}{ll}
      \|M_u-M_u^{\mathsf T}\|\le e^{-bn},\\
      \|M_u+M_u^{\mathsf T}\|\le e^{-bn}
                      &\text{and the dimension of }M_u\text{ is even}.
 \end{array}                                                            \tag{7}
\]
A different fixed positive exponent in (7) is allowed by decreasing \(b\).
In particular a transpose symmetry can be tested on the same event as the small value.

<a id="linear"></a>
## A linear test before any singular gap is known

We describe the use of (2) in conditional probability.
If a bad event within \(\mathcal E_n\) has probability bounded below by \(p>0\) along a subsequence, impose the frozen hypotheses and any fixed required norm bounds with exponents tending to zero sufficiently slowly.
For the spread tests, enumerate sufficiently small positive rational \(a,\tau\) for each \(d,r\), choosing a \(\beta\) in each case with summable limsup failure budgets totaling less than \(p/8\).
At large sizes impose a sufficiently slowly increasing finite initial list, with probability cost below \(p/4\) on \(\mathcal E_n\).
Consequently one can select deterministic frozen data with conditional probability of the bad event bounded below positively, satisfying all the indicated old tests eventually.
This is the [countable selection argument](Yin_C_F0406_v1.md#selection).
Smaller positive rational exponents and tolerances suffice for a given real pair by both threshold directions in (2).
Any required test on a frozen matrix can be imposed this way when its failure within the proposed bad event is negligible.
Estimates on the fresh entries are then made using their full conditional law.

Use (3) for one restoration.
Let \(Y,W\) be old right and left singular frames of width \(k\) for the first \(k\) singular values, with \(1\le k\le K\) for fixed \(K\), choosing measurably.
Fix \(v,\xi>0\).
On \(\mathcal E_n\), whenever \(s_k(M)\le e^{-vn}\), with probability tending to one the two observations
\[
                   W^*(C^0+C),\qquad (R^0+R)Y                           \tag{8}
\]
have their \(\min(k,q)\)-th **largest** singular values at least \(e^{-\xi n}\), simultaneously for the indicated \(k\).
Also the norms of the full border are bounded by \(e^{o(n)}\) in this probability sense, by the offset bounds and the bounded conditional expected squared Hilbert--Schmidt norms of the random parts.

Indeed select frozen data at a putative failure and fix \(k\) by finiteness.
The old frames satisfy (2) at every sufficiently small exponent with no sources.
Use the [linear basis construction](Yin_C_F0405_v1.md#linear) and [disjoint basis determinant](Yin_C_F0405_v1.md#reduction) with \(m=\min(k,q)\).
For the row observation take the first \(m\) frame columns and first \(m\) new coordinates, and use the corresponding choice for the column observation.
For example \(q m\) distinct probes can realize any \(q\)-by-\(m\) row observation by linear combination with inverse cost \(e^{O(a n)}\) on a fixed positive fraction of lists.
For each unit functional on this output one of the coefficient pullbacks has norm bounded below by the joint kernel bounds, so (2) supplies a positive fraction for each successive basis choice.
Omitting \(o(n)\) ordinary sites preserves the conclusion.
Taking \(m\) disjoint bases each realizing the first \(m\) coordinate columns of the identity gives mixed determinant coefficient \(m!\) on these combinations.
Expanding, one coefficient on \(m\) distinct sites has modulus at least \(e^{-C a n}\).
A fixed positive fraction of the ordered \(m\)-tuples work, since each has at most a fixed multiple of \(n^{qm^2-m}\) extensions to the longer lists.
Offsets do not change these degree \(m\) coefficients.
The [one-orientation sign estimate](Yin_C_F0405_v1.md#signs) thus gives the determinant lower bound \(e^{-(C+1)a n}\) with probability tending to one.
That estimate counts positions using (4), so the omission of \(o(n)\) sites and any additional fixed columns cause no change.
The column test uses just conjugates.
Use the norm bound and take \(a\) sufficiently small for \(\xi\).
This contradicts conditional failure and proves the assertions.

<a id="threshold"></a>
## A common threshold for a finite number of restorations

We first prove (6) at index \(q+1\).
Decrease \(b\) so \(0<b<c_0/2\) and fix the target prefix \(u\).
For any error budget \(\epsilon>0\), use (1) to take \(B\) such that the initial loss test \(J^-(M_{u+L})\le Bn\) costs at most \(\epsilon\) in limsup on \(\mathcal E_n\), for **any fixed** \(L\).
Now take \(L>2B/(bq)+2\).
Choose \(B'\ge B\) large enough that every one of the \(L+1\) matrices has \(J^-\le B'n\) except at additional limsup cost at most \(\epsilon\).

Independently take \(t\) uniform in \([b/2,3b/4]\).
For a sufficiently small fixed \(0<\delta<b/8\), with additional failure probability at most \(\epsilon\), no \(n^{-1}\log^-s_i\) of any of these matrices belongs to \([t-\delta,t+\delta]\) on the preceding tests.
Indeed at most \(4B'/b\) values per matrix can exceed \(b/4\), and each removes length at most \(2\delta\).
Use \(k\) for the old count above \(t\), so \(k\le4B'/b\) at every step and \(k\le2B/b\) initially.
Use (8) at \(v=b/2,\ \xi=\delta/10\) for all possible positive counts, and the norm and approximation tests for each of the fixed steps, with additional cost \(o(1)\).
No conditioning on the cut or on the test results is needed for (8).

The next count is at most \(|k-q|\).
To see this, let \((x,y)\) be an input in the new low singular space, \(y\in\mathbb C^q\).
Put \(P=W^*(C^0+C)\), \(Q=(R^0+R)Y\), including empty frames when \(k=0\).
Impose \(y\perp\ker P\) and \(Y^*x\perp\ker Q\), at total dimension cost
\((q-k)^++(k-q)^+\).
If a unit input remains, its residual under (3) is at most \(2e^{-(t+\delta)n}\) by (5) and the gap at \(t\).
Project the upper equation onto \(W\), using \(\|W^*M\|\le e^{-(t+\delta)n}\), to get
\[
           \|y\|\le 3e^{-(t+\delta-\xi)n},\qquad
           \|(1-YY^*)x\|\le e^{-(2\delta-\xi)n+o(n)} .
\]
The first bound holds also when \(y=0\) is imposed, and the second uses the remaining old inverse bound \(e^{(t-\delta)n}\).
The last equation now gives \(\|QY^*x\|\le e^{-(2\delta-\xi)n+o(n)}\), since \(t>\delta\).
By (8) and the restriction on \(Y^*x\), this contradicts unit norm.
The count drops by \(q\) while at least \(q\) and thereafter stays at most \(q\).
Thus the final count is at most \(q\).
An event \(s_{q+1}(M_u)\le e^{-bn}\) violates this for every such \(t\).
Let \(\epsilon\downarrow0\) to prove the assertion at this index.

<a id="pair"></a>
## Pairing in the presence of fixed offsets

For \(h=2r\) with \(r=q\) or \(1\), suppose now that the deterministic old data satisfy
\[
                 s_k(M)\le e^{-a_0 n},\qquad
                    1/s_{k+1}(M)\le e^{o(n)},\qquad
                 \|M\|\le e^{o(n)}
\]
with \(a_0>0,\ 0\le k\le r+1\), omitting the first inequality if \(k=0\).
Assume the selected spread tests (2) for these data.
Then the \(s_2\) conclusion of the [pair estimate](Yin_C_F0407_v1.md#statement) holds for (3) at every fixed positive exponent, as does its \(s_1\) conclusion for \(k=0\).
We verify the changes to that proof, including the identities needed below at \(k=1\).

The [reduction and top coefficients](Yin_C_F0407_v1.md#experiment) use both offsets inside the full row and column before eliminating.
The shears and reduced block have norm \(e^{o(n)}\) with probability tending to one, since the old complementary inverse \(G\) has this bound and the actual borders satisfy the norm estimate used for (8).
For the minor retaining all \(m=hq\) new indices on each side and \(k-1\) old ones, two exponentially small singular values still force an exponentially small determinant when \(k\ge1\).
For an assertion at the first index retain all \(k\) old ones.
Every term of degree \(2m\) uses the random parts of every new row and column.
Thus putting the offsets and \(D\) to zero leaves these coefficients unchanged.
Terms using the old small singular diagonal are exponentially small in each such coefficient by the gap.
Consequently on a subsequence of positive conditional failure probability the distinct-label coefficients in equation (5) of that proof must be exponentially small in probe probability, exactly as there.
The probes use a uniform permitted old site, uniform color and the weighted direction of a difference as in [the sign test](Yin_C_F0405_v1.md#signs).
There are \(n-o(n)\) permitted sites with (4), so the thinning, matching count and polynomial sign estimate in the cited experiment retain their bounds.

For the [two witness tests](Yin_C_F0407_v1.md#witnesses), only ordinary sites are used.
The basis argument for (8) applies to the linear observations.
For \(l\) groups of forced columns at a second new site use disjoint groups giving \(C_*\) of width \(lq\), with \(W^* C_*=0\) and least singular value bounded below.
Indeed retain one probe per color per group, adjust on a separate linear basis, compensating the phases, and use the joint kernel lower bound on the unaltered probes.
The columns are supported on this ordinary list and the successful lists have a fixed positive lower fraction for any fixed positive exponent cost.
Thus one can require (2) on the list, choosing its exceptional fraction after that lower fraction.
Since \(M G C_*=C_*\), the polar frame of \(G C_*\) has forcing there and the inverse Gram square root has subexponential norm.
The first-site row bases for this frame realize the ordered-return test, as in that proof.
No use is made of the size of the additional coordinate space.

These are precisely the inputs to the [field selection](Yin_C_F0407_v1.md#field), [polarization](Yin_C_F0407_v1.md#polarization) and [rank proof](Yin_C_F0407_v1.md#rank).
The algebra is unchanged since all observations and ordered returns have the same fixed dimensions.
In particular the two projections of each eventual observation space and of each joint return space are onto.
The rank increases up to \(k-1\) with at most \(k-1\) pairs, and an invertible joint pair in each position suffices at \(k=0\).
This proves the conditional claims.
At \(k=1\), failure for the first index with one pair forces equation (11) of the rank proof.

If (6) fails, take \(r=q\) and use the deterministic selection before (8), now with \(s_{q+1}(M_{u+2q})\ge e^{-o(n)}\) imposed by the threshold result.
Pass to a subsequence along which the first \(q+1\) normalized negative logs of the frozen old matrix converge in \([0,\infty]\).
Their strictly positive limits give the gap above for \(k\le q\).
The failure transfers to (3) at a smaller exponent by (5), contradicting the conditional result.
This proves (6) at every fixed prefix.

<a id="symmetry"></a>
## When a symmetry holds on the event being excluded

For the second line of (7), replace \(M_u\) by its skew part, at cost at most \(e^{-bn}\) in norm.
In even dimension its first two singular values coincide by [skew pairing](Yin_C_F0406_v2.md#exact).
Thus (6) at any smaller exponent excludes this event together with \(s_1(M_u)\le e^{-bn}\).

For the first line take \(h=2\) and suppose the joint failure probability stays bounded below.
Select frozen data as in the preceding argument, now imposing (6) on \(M=M_{u+2}\).
For some \(v>0\) the actual border (3) satisfies
\[
             s_1(\widehat M)\le e^{-vn},\qquad
             \|\widehat M-\widehat M^{\mathsf T}\|\le e^{-vn}           \tag{9}
\]
with conditional probability at least a fixed \(p>0\), by (5).
The old count is \(k\le1\).
The case \(k=0\) is excluded by the pair result.
Replace the old matrix in (3) by its symmetric part at norm cost at most \(e^{-vn}\), since the old difference is frozen.
This preserves the gap at \(k=1\) at a smaller fixed exponent by the singular perturbation bound.
For (2) on this symmetric old part, use the old tests at half the requested exponent for \(2a<v\).
The first bound of (9) holds with a smaller exponent and the cross symmetry bound on its original event is unchanged.

Use the [symmetric singular data](Yin_C_F0406_v2.md#exact) of this old part, so \(W\) is a unit scalar multiple of \(\bar Y\) and \(G=G^{\mathsf T}\).
Each of the two sites will have
\[
              \|C(u')-R(u')^{\mathsf T}\|\le e^{-vn/2}                 \tag{10}
\]
with probability tending to one for a **single probe** \(u'\) in the pair proof.
The blocks here contain only the random-direction probe, without offsets.
To see this, at one new site \(a\) let \(p_i\) be the probability that the discrepancy in its cross block at old site \(i\), including the offsets, exceeds \(e^{-vn}\).
The tests at different permitted \(i\) use independent variables.
Thus \(\prod_i(1-p_i)\ge p\) by (9) and \(\sum_i p_i\le-\log p\).
Replace just color \(j\) at \(i\) by an independent copy.
With probability at least \(1-2p_i\), subtraction gives
\[
              \|\bar\Delta B_j-\Delta B_j^{\mathsf T}\|\le2e^{-vn}.
\]
On the probe cutoff \(|\Delta|\ge1/n\) this suffices for (10).
The weight is at most \(4\eta_n^2\) and the normalizing second moment is \((2+o(1))/n\) uniformly by (4) and [the cutoff calculation](Yin_C_F0405_v1.md#signs).
Averaging gives failure probability \(O(\eta_n^2\sum_i p_i)=o(1)\).
In particular we do not assume the conditional law is supported on matrices with a symmetry.

Impose (10) for the finitely many labels at each stage of the field selection, possible since all fixed witness probabilities have positive lower bounds and the sizes are chosen after fixing the tests.
Then in the field
\[
              Q_a=\omega P_a^{\mathsf T},\qquad
                         K_{ba}(v',u')=K_{ab}(u',v')^{\mathsf T}
\]
for the linear observations and ordered returns of the pair proof, with one common unit scalar sequence \(\omega\) adjoined together with its inverse.
Indeed all errors have strictly negative exponential rate bounded away from zero by (10) and \(\|G\|\le e^{o(n)}\), and hence vanish in the quotient.
The identities extend by linearity to the spaces in that proof.
Equation (11) of [the rank argument](Yin_C_F0407_v1.md#rank) at \(k=1\) now has both graph matrices equal to \(\omega I_q\) by the onto projections.
It requires the reverse return to be **minus** the transpose throughout the joint space.
The displayed plus sign contradicts this over a field of characteristic zero because the first return runs over all matrices.
This proves the remaining assertion.

## Current assessment

[Selected decision](#decision-restoration-reviewed)

## Assessment history

### Decision restoration-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:52 |
| status | open |
| reason | A common random threshold would bound the count before the pair tests. The symmetry test uses a positive probability event for the actual border. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Nested matrices](#statement) | Additional coordinates, conditional borders with offsets, approximate symmetries and designated events. |
| argument | [Observations](#linear) | Selection of frozen data and full possible rank on every bounded old frame. |
| support | [Threshold](#threshold) | A common cut and count reduction with a gap at a finite number of restrictions. |
| support | [Pairs](#pair) | Top coefficients, forced solutions and transfer of the two-index test with the actual offsets. |
| support | [Symmetry](#symmetry) | Even skew case and a weighted probe test conditional on frozen data in the symmetric case. |
| dependency | [Selection](Yin_C_F0406_v1.md#selection) | Imposition of countably many tests at arbitrarily small probability cost. |
| dependency | [Linear bases](Yin_C_F0405_v1.md#linear) | Joint kernel bounds, determinant coefficients and disjoint lists. |
| dependency | [Sign test](Yin_C_F0405_v1.md#signs) | One orientation, copying, thinning and the weighted direction law. |
| dependency | [Border elimination](Yin_C_F0405_v1.md#reduction) | Old complementary inverse and separate linear observations. |
| dependency | [Pair proof](Yin_C_F0407_v1.md#experiment) | Leading coefficients and probability argument, including its use of the Meka, Nguyen and Vu estimate. |
| dependency | [Witnesses](Yin_C_F0407_v1.md#witnesses) | Ordered returns and forced frames. |
| dependency | [Field](Yin_C_F0407_v1.md#field) | Exponential quotient, projections, polarization and the rank proof through its equation (11). |
| dependency | [Exact forms](Yin_C_F0406_v2.md#exact) | Even skew pairing, symmetric singular data and the transpose of the complementary inverse. |

### Decision restoration-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:01 |
| status | proved |
| reason | A common threshold first bounds the count by the channel dimension. Paired restorations then rule out a single direction under the stated transpose tests. Independent review confirms the conditioning and the fixed uniform coefficient convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Nested matrices](#statement) | Additional coordinates, conditional borders with offsets, approximate symmetries and designated events. |
| argument | [Observations](#linear) | Selection of frozen data and full possible rank on every bounded old frame. |
| support | [Threshold](#threshold) | A common cut and count reduction with a gap at a finite number of restrictions. |
| support | [Pairs](#pair) | Top coefficients, forced solutions and transfer of the two-index test with the actual offsets. |
| support | [Symmetry](#symmetry) | Even skew case and a weighted probe test conditional on frozen data in the symmetric case. |
| dependency | [Selection](Yin_C_F0406_v1.md#selection) | Imposition of countably many tests at arbitrarily small probability cost. |
| dependency | [Linear bases](Yin_C_F0405_v1.md#linear) | Joint kernel bounds, determinant coefficients and disjoint lists. |
| dependency | [Sign test](Yin_C_F0405_v1.md#signs) | One orientation, copying, thinning and the weighted direction law. |
| dependency | [Border elimination](Yin_C_F0405_v1.md#reduction) | Old complementary inverse and separate linear observations. |
| dependency | [Pair proof](Yin_C_F0407_v1.md#experiment) | Leading coefficients and probability argument, including its use of the Meka, Nguyen and Vu estimate. |
| dependency | [Witnesses](Yin_C_F0407_v1.md#witnesses) | Ordered returns and forced frames. |
| dependency | [Field](Yin_C_F0407_v1.md#field) | Exponential quotient, projections, polarization and the rank proof through its equation (11). |
| dependency | [Exact forms](Yin_C_F0406_v2.md#exact) | Even skew pairing, symmetric singular data and the transpose of the complementary inverse. |
| review | [Independent review](../audits/reviews/Yin_R_F0414_v1.md#finding) | All three assertions with additional coordinates and offsets, including the threshold, the paired coefficient tests and the weighted probe implication. |
