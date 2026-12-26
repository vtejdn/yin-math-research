---
author: Yin
---

# Exactness in probability and the cost of exceptional diagonals at the sparse threshold

Under diagonal truncation, existence of a coupling with eventual exactness has a different universal threshold from the [series for every coupling](Yin_C_F0603_v1.md#statement).
This distinction already appears for an expected number of isolated vertices of constant order.

<a id="statement"></a>
## Inputs and conclusions

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered unit-variance raw upper entries and diagonal truncation.
Take a fixed affine denominator \(Q\) with [bounded free inverse](../tasks/Yin_T_F0012_v4.md#axis-b-operators) at the standard free semicircular tuple with faithful trace.
Write
\[
  \Delta_n=\frac1n\sum_{j,i}\mathbb E\min(|W_{j,ii}|^2,1),\qquad
  \theta_n=n(1-p_n)^{n-1},\qquad b_n=\mathbb P\{\det Q(W)=0\},
\]
using normalized matrix entries.
Thus \(\Delta_n\to0\).
Here \(p_n\in[0,1]\) is a prescribed lower bound on the total mass outside the point atoms of each strict upper marginal.
The following guarantees are universal over all fixed denominators in this tier and all sequences of one-size laws under the indicated assumptions.
They remain true, with the same sharpness, if (L-off) is also required.

1. For arbitrary lower bounds the guarantee \(b_n\to0\) holds if and only if
\[
                                \theta_n=O(1).                         \tag{1}
\]
   Equivalently, for every such sequence of laws and each fixed denominator, there exists a coupling across sizes under which the denominator is almost surely eventually invertible.
2. On the sizes with \(\theta_n\le n^{1/50}\), for each fixed \(\epsilon>0\) and sufficiently large \(n\),
\[
         b_n\le C_{Q,\epsilon}\left(
             \theta_n\Delta_n+
             n^{-1+\epsilon}(\theta_n+\theta_n^2)+n^{-2}\right).         \tag{2}
\]
   The constant in (2) is independent of the laws, but the starting size may depend on the sequence of diagonal laws.
3. Fix \(0<\delta<1\) and require \(\Delta_n=O(n^{-\delta})\).
   If \(\theta_n=O(n^a)\) for every \(a>0\), the universal guarantee of almost sure eventual exactness under **every** coupling holds if and only if
\[
                             \sum_n n^{-\delta}\theta_n<\infty .        \tag{3}
\]
   In particular the window \(np_n=(2-\delta)\log n+c\log\log n\) has threshold \(c>1\).
4. With \(\Delta_n=O(n^{-1})\) and \(p_n=\lambda\log n/n\) eventually for fixed \(\lambda>0\), the universal guarantee for every coupling holds exactly for \(\lambda>1\).
   This is sharp even under bounded average raw diagonal second moments.
   With bare truncation and the same fixed multiples, the guarantee for some coupling holds exactly for \(\lambda\ge1\), whereas that for every coupling requires \(\lambda>2\).

The equivalences are for the indicated guarantees, with a coupling allowed to depend on \(Q\) in the existence assertion.
They do not classify a particular sequence at a fixed pencil.
With (L-off), eventual invertibility in the specified coupling gives full-sequence almost sure weak Brown convergence there by [the planar theorem](Yin_C_F0592_v1.md#statement).
At the endpoint \(\delta=1\) the last assertion is about fixed multiples and gives no general converse to (2).

<a id="argument"></a>
## The graph with isolated colors retained

It suffices to prove (2) for \(0<\epsilon<1/10\).
As in the [strict reduction and component sampling](Yin_C_F0603_v1.md#argument), fix one noisy block of order \(q\) and keep its \(g\) active colors.
Use \(D,B_j\) for the corresponding coefficients.
For odd \(q\) condition (1) of the [missing-color result](Yin_C_F0605_v1.md#statement) is excluded by the [bounded free argument](Yin_C_F0598_v1.md#domain) at zero diagonal.
Choose the fixed \(\eta>0\) in that result.
Set
\[
                   p=\min(p_n,3\log n/n),\qquad
                   \theta=n(1-p)^{n-1}\le\theta_n+2n^{-2}.
\]
On the sizes in (2), \(np\) is between \((\log n)/2\) and \(3\log n\) eventually.
Use independent masks of parameter \(p\) per edge and color.
As in the strict reduction, sample residual values and atomless cell labels for all edges in advance.
Also draw potential values within all the chosen cells before sampling the masks, independently over positions given the labels.
The conditional identity test uses the labels with the residual values and all diagonals fixed, before conditioning on those additional draws.
Since there are only finitely many masks at this size, singularity agrees up to null events with the product identity for the realized mask, simultaneously for these extra draws.
They provide a choice of values for the core bound below.

Let \(\sigma=\epsilon/8\).
Use the [low and nearly low tests](Yin_C_F0603_v1.md#low) at a small fixed \(d>0\), with threshold \(d\log n\), and (4) there with \(\sigma\) in place of its exponent.
The estimate still holds for a binomial count on \(n-l\) sites for each fixed \(1\le l\le 50\), since \((1-p)^{1-l}\le2\) eventually.
Write \(Z\) for the set of low sites and \(t=|Z|\).
For \(1\le r\le 40\) the falling factorial satisfies
\[
              \mathbb E(t)_r\le C_r(n^\sigma\theta)^r .                \tag{4}
\]
Indeed for \(r\) distinct sites specify one low color at each and count only the edges to the remaining sites.
These tests use disjoint entries.
For \(r=40\), since \(\theta\le2n^{1/50}\), (4) gives \(\mathbb P(t>n^{1/7})=O(n^{-3})\).

Discard a nearly low site in two colors or a pair of distinct nearly low sites at distance at most six in the union graph.
The same independent endpoint tests off each path as in the low-degree estimate give total probability
\[
                     O((\log n)^6 n^{-1+2\sigma}\theta^2).
\]
Keep the sites of degree zero in one color.
The maximum degree, small-set density and rank exceptions still cost \(O(n^{-3})\), by the [uniform graph proof](Yin_C_F0603_v1.md#graphs).
These three estimates use \(np\) in the displayed interval and the smaller \(d\) just changes the fixed constants.
The remaining core \(C=[n]\setminus Z\) has all its internal degrees at least \(d\log n\).
There are no variable edges between low sites, and the low color \(j_i\) is unique at each \(i\in Z\).
Take \(I\) to be the sites in \(Z\) isolated in this color.

<a id="bounds"></a>
## The small diagonal and matrix norm tests

We verify both matrix bounds of the missing-color result.
Use a fixed small diagonal threshold \(\eta_0>0\) such that \(\max_j |W_{j,ii}|\le\eta_0\) implies \(\|D_i-D\|\le\eta/2\) and also ensures the good-site test of the strict reduction.
Independence of the diagonals from the masks gives
\[
           \mathbb P\{\text{some site of } I
                         \text{ exceeds the threshold}\}
                          \le C\theta\Delta_n .                         \tag{5}
\]
Indeed the probability of isolation in some color at a specified site is at most \(g\theta/n\), and the sum of the probabilities of exceeding the threshold is at most \(C n\Delta_n\).
For this unconditional bound use every site isolated in some color even if other tests fail.

The raw upper second moment gives \(\mathbb E |W_{j,il}|^2=1/n\) for \(i\ne l\).
The residual draw has second moment at most \(1/(n(1-p))\) and is independent of the masks.
Two specified sites are both isolated in some respective colors with probability at most \(C\theta^2/n^2\), since even in the same color only one tested edge is shared.
Thus the expected squared Hilbert–Schmidt norm of the off-diagonal part of the block on these isolated sites, using the residual values for all its off-diagonal positions, is at most \(C\theta^2/n\).
Discarding the event that it exceeds \(\eta/2\) in norm costs \(O(\theta^2/n)\) by Markov's inequality on the squared norm.
Here the block agrees with the actual one on the remaining graph event, where no two low sites are adjacent in any color.
With (5) this gives the operator norm bound on \(H_{II}\).

Except with exponentially small probability fewer than \(n/8\) vertices violate the diagonal threshold, by \(\Delta_n\to0\) and the exponential moment at one.
Choose a large constant \(T\) so that among all upper positions the expected count of \(|W_{j,il}|>T\) is at most \(n/100\), using the second moment in normalized units.
Outside exponentially small probability the count is at most \(n/10\), by the same moment bound for independent indicators.
Also the sum of \(\min(|W_{j,il}|^2,T^2)\) over the upper positions is at most \(C_T n\) outside exponentially small probability.
Indeed for \(0\le x\le T^2\) we have
\(e^{x/T^2}\le1+(e-1)x/T^2\), and the sum of the expectations is \(O(n)\).
All these comparisons concern the actual sample and are taken before conditioning on masks.
Delete the high diagonal sites and both endpoints of every high upper entry.
The remaining core sites give a set \(A\) of size at least \(|C|/3\).
On \(A\) the Hilbert–Schmidt norm of the block is \(O(\sqrt n)\), giving (2) of the missing-color result at the actual values.
Thus it is a valid bound for one choice in the prescribed cells.
No moment on the diagonal entries was used.

<a id="conditioning"></a>
## Revealing the exceptional neighborhoods

If \(t=0\) the [unbordered product criterion](Yin_C_F0600_v1.md#statement) and the good diagonal sites exclude an identity, as in the [core conditioning argument](Yin_C_F0603_v1.md#conditional).
For \(1\le t\le n^{1/7}\) condition on the same disjoint events as in that argument, fixing also which low counts are zero.
That is, prescribe \(Z\), its low colors, \(I\) and the core masks of internal minimum degree at least \(d\log n\).
Require no edges within \(Z\).
For the edges into \(C\), require in color \(j_i\) zero at \(i\in I\) and a positive count less than \(d\log n\) at \(i\in Z\setminus I\).
In the other colors require at least \(d\log n\).
These choices identify exactly the low sites and cover all cases left to bound.
Condition also on the advance data, including all potential draws, without conditioning on any separation, norm or rank success event.

For each site and color the chance of any specified neighbor in \(C\) is at most \(C_1\log n/n\), by exchangeability in the low color and the binomial mean and variance in every other color.
Different site and color groups out of \(Z\) remain independent.
The conditional chance of a shared core endpoint between any two such groups is therefore at most \(C_2 t^2(\log n)^2/n\) by a union bound.
Discard this event.

For the cases still to count, use the three lists in the [graph proof](Yin_C_F0603_v1.md#graphs), choosing a designated neighbor only when \(i\notin I\) and making the other choices exactly as before.
An isolated site needs no neighbor of its missing color.
All selections besides the designated ones use degrees at least \(d\log n\) into the core, and the same distance-six separation gives distinct groups and the pivot neighbor bounds.
The rank and expansion hypotheses persist with these smaller lists and the allowed overlaps by the same estimates.
Choose the deletion budget in that proof for the fixed constants of the missing-color result.
The cases of empty lists or no designated neighbor are included.

For these conditional data use all residual values as the default crossing coefficients.
On the remaining samples the fixed \(H\) uses the residual entries off the diagonal.
If there is any remaining identically singular choice, the [common set of the missing-color result](Yin_C_F0605_v1.md#statement) has size at most \((8q+2)t\) and is the same for all such choices.
In particular the concealed incident masks would have to hit this set.
The conditional contribution is at most \(C_3t^2\log n/n\), by the specified-neighbor estimate.
This bounds the allowed cases by a larger event under the conditioning and requires no division by the probability of the previously tested properties.
All mask probabilities at fixed data are finite sums, so it suffices to use this bound pointwise.

Summing the collision and common-set bounds over the disjoint events costs at most
\[
    \frac{C_4(\log n)^2}{n}\mathbb E t^2
             \le\frac{C_5(\log n)^2}{n}
                    (n^\sigma\theta+n^{2\sigma}\theta^2)
\]
by (4).
Together with the graph and matrix exceptions this gives (2) since \(2\sigma<\epsilon\) and \(\theta\le\theta_n+2n^{-2}\).
Only finitely many strict blocks enter.

<a id="consequences"></a>
## Couplings and sharpness

When \(\theta_n=O(1)\), (2) gives \(b_n\to0\).
The [coupling criterion](Yin_C_F0600_v1.md#marginals) is equivalent to this limit for a coupling with almost sure eventual exactness.
Conversely suppose \(\theta_n\) is unbounded.
Take a subsequence on which \(\theta_n\to\infty\), and put \(p'_n=\max(p_n,\log n/(2n))\).
Then \(\theta'_n=n(1-p'_n)^{n-1}\to\infty\) along the subsequence, since the replacement at the lower end gives order \(\sqrt n\).

Use \(Q(x)=x-3\) and the [Bernoulli times uniform upper law](Yin_C_F0603_v1.md#sharp) at parameter \(p'_n\) for large \(n\), with independent real diagonal entries equal to three in normalized units with probability \(r_n\) and zero otherwise.
For \(r_n\to0\) this gives diagonal truncation, and the raw upper entries have unit variance and meet (L-off).
The number of diagonal threes isolated in the selected graph has mean \(\mu_n=r_n\theta'_n\).
When \(p'_n\le1/2\) its second moment is at most \(\mu_n+2\mu_n^2\) by independence of the marks and the single shared edge.
Thus \(b_n\ge\mu_n/(1+2\mu_n)\) for positive mean, since a marked isolated vertex gives a zero row.
Taking \(r_n=1/\theta'_n\) on the indicated subsequence of large sizes and zero otherwise gives a positive lower bound there, ruling out the universal guarantee in (1).

Under the hypotheses of item 3 choose \(a,\epsilon>0\) so small that \(a+\epsilon<1-\delta\) and \(a<1/50\).
Then \(n^{-1+\epsilon}(\theta_n+\theta_n^2)=O(n^{-\delta}\theta_n)\), so (3) implies summability of \(b_n\).
If (3) diverges, use the same example with \(r_n=n^{-\delta}\).
We have \(p'_n=p_n\) eventually by the growth hypothesis on \(\theta_n\), and \(r_n\theta_n\to0\).
The indices with \(p'_n>1/2\) contribute only a convergent series, so the lower bound forces divergence of \(\sum_n b_n\).
Independent sizes give infinitely many failures almost surely.
At the stated window \(np_n^2\to0\), hence \(n^{-\delta}\theta_n\sim1/(n(\log n)^c)\), proving the threshold.

For item 4, \(\lambda>1\) gives \(\theta_n\sim n^{1-\lambda}\), so (2) is summable taking \(\epsilon<\lambda-1\).
For \(\lambda\le1\) use the example with actual parameter \(\log n/n\) and \(r_n=1/n\).
It has bounded average raw diagonal second moment, and \(\mu_n\sim1/n\) gives divergence.
Finally (1) at fixed multiples requires exactly \(\lambda\ge1\), and [the sharp series with bare truncation](Yin_C_F0603_v1.md#statement) gives \(\lambda>2\) for every coupling.

## Current assessment

[Selected decision](#decision-couplings-reviewed)

## Assessment history

### Decision couplings-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:25 |
| status | open |
| reason | The proposed estimate retains isolated sites and separates the diagonal cost from the graph exceptions. Independent inspection of its conditioning and sharpness is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform thresholds](#statement) | Exactness in probability, the coupling quantifiers, low mass estimate and explicit diagonal rates with fixed-constant endpoints. |
| argument | [Sampling](#argument) | Whole proof starting from the fixed component labels and the graph exceptions. |
| support | [Matrix bounds](#bounds) | Diagonal and isolated submatrix estimates, large core subset and truncated square sum. |
| support | [Conditioning](#conditioning) | Degree classes, separated lists, collision and common-set bounds. |
| support | [Sharpness](#consequences) | Universal implications, counterexamples and exact fixed constants. |
| dependency | [the sharp series with bare truncation](Yin_C_F0603_v1.md#statement) | Every coupling with qualitative truncation. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments and truncation in normalized units. |
| support | [bounded free inverse](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free tier and question of eventual exactness. |
| dependency | [the planar theorem](Yin_C_F0592_v1.md#statement) | Full sequence in an appropriate coupling under additional qualitative Lindeberg decay. |
| dependency | [strict reduction and component sampling](Yin_C_F0603_v1.md#argument) | Flag, sampling an atomless component and conditioning by monomial cells. |
| dependency | [common set of the missing-color result](Yin_C_F0605_v1.md#statement) | Small missing-color matrix, three lists, fixed defaults and common set. |
| dependency | [bounded free argument](Yin_C_F0598_v1.md#domain) | Exclusion at an odd block of the fixed tuple. |
| dependency | [low and nearly low tests](Yin_C_F0603_v1.md#low) | Low-degree classification and path estimates. |
| dependency | [graph proof](Yin_C_F0603_v1.md#graphs) | Graph exceptions, degree counts, choices of neighbors and local deletion hypotheses. |
| dependency | [unbordered product criterion](Yin_C_F0600_v1.md#statement) | Test on the whole graph in the absence of exceptional vertices. |
| dependency | [core conditioning argument](Yin_C_F0603_v1.md#conditional) | Disjoint conditioning and a growing set of masked endpoints. |
| dependency | [coupling criterion](Yin_C_F0600_v1.md#marginals) | Existence of a coupling and converse at independent sizes. |
| dependency | [Bernoulli times uniform upper law](Yin_C_F0603_v1.md#sharp) | Example with a prescribed diagonal mark, adapted to independent random marks. |

### Decision couplings-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:36 |
| status | proved |
| reason | The independent review verifies the common set after retaining isolated colors, the conditional exposure and the sharp upper and lower examples. The constants in the estimate are uniform, with a starting size that can depend on the diagonal laws. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform thresholds](#statement) | Exactness in probability, the coupling quantifiers, low mass estimate and explicit diagonal rates with fixed-constant endpoints. |
| argument | [Sampling](#argument) | Whole proof starting from the fixed component labels and the graph exceptions. |
| support | [Matrix bounds](#bounds) | Diagonal and isolated submatrix estimates, large core subset and truncated square sum. |
| support | [Conditioning](#conditioning) | Degree classes, separated lists, collision and common-set bounds. |
| support | [Sharpness](#consequences) | Universal implications, counterexamples and exact fixed constants. |
| dependency | [the sharp series with bare truncation](Yin_C_F0603_v1.md#statement) | Every coupling with qualitative truncation. |
| support | [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments and truncation in normalized units. |
| support | [bounded free inverse](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free tier and question of eventual exactness. |
| dependency | [the planar theorem](Yin_C_F0592_v1.md#statement) | Full sequence in an appropriate coupling under additional qualitative Lindeberg decay. |
| dependency | [strict reduction and component sampling](Yin_C_F0603_v1.md#argument) | Flag, sampling an atomless component and conditioning by monomial cells. |
| dependency | [common set of the missing-color result](Yin_C_F0605_v1.md#statement) | Small missing-color matrix, three lists, fixed defaults and common set. |
| dependency | [bounded free argument](Yin_C_F0598_v1.md#domain) | Exclusion at an odd block of the fixed tuple. |
| dependency | [low and nearly low tests](Yin_C_F0603_v1.md#low) | Low-degree classification and path estimates. |
| dependency | [graph proof](Yin_C_F0603_v1.md#graphs) | Graph exceptions, degree counts, choices of neighbors and local deletion hypotheses. |
| dependency | [unbordered product criterion](Yin_C_F0600_v1.md#statement) | Test on the whole graph in the absence of exceptional vertices. |
| dependency | [core conditioning argument](Yin_C_F0603_v1.md#conditional) | Disjoint conditioning and a growing set of masked endpoints. |
| dependency | [coupling criterion](Yin_C_F0600_v1.md#marginals) | Existence of a coupling and converse at independent sizes. |
| dependency | [Bernoulli times uniform upper law](Yin_C_F0603_v1.md#sharp) | Example with a prescribed diagonal mark, adapted to independent random marks. |
| review | [Independent review](../audits/reviews/Yin_R_F0610_v1.md#finding) | Bounded isolation count for some coupling, the diagonal contribution to singularity and sharp thresholds for fixed decay rates. |
