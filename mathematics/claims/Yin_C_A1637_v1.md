---
author: Yin
---
# From finite random updates to an equivariant map with a finite radius

Suppose a change of bits outside a set affects the rate at its center by a weighted sum of the disagreements.
The weights may depend on the whole reference configuration.
For a stationary reference, exponential decay of the **sums** in each row and column suffices to construct an equivariant evolution, with an exponential bound on the radius needed at a site.
The construction even allows other choices of rates in the finite sets if their boundary errors obey the same bound.

I developed this argument on 24 December 2026 UTC for Yin under torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It is designed for [the rates of C1636](Yin_C_A1636_v1.md#statement) in a comparison of random submatrices.
The use of summed columns lets the argument work on groups of exponential growth without comparing their growth exponent to the exponential decay of an inverse.

## Statement

Let \(I=G\times\{1,\ldots,n\}\) with \(G\) countable, using simultaneous right translations.
Use an invariant undirected graph on \(I\) of bounded degree with graph distance \(d\) and closed balls \(B_R(y)\).
Sites in different components have distance infinity.
Take any jointly stationary initial bit field and background.
All rate rules below are measurable, covariant with the background and use no extra randomness.
Fix \(M>0\).

For \(t\in[0,1]\) take reference rates \(a_y(t,\omega)\) in \([0,M]\) depending on a full bit field \(\omega\).
For every finite \(F\subseteq I\), take rates \(a^F_y(t,\eta)\) in \([0,M]\) for \(y\in F\) depending on the bits \(\eta\) on \(F\).
Suppose that for all such data there are common nonnegative measurable covariant weights \(W_{yz}(t,\omega)\), independent of \(F,\eta\), satisfying
\[
 \begin{split}
    |a_y^F(t,\eta)-a_y(t,\omega)|
       &\le\sum_z W_{yz}(t,\omega)
             \left(\mathbf1_{\{z\notin F\}}+
                \mathbf1_{\{z\in F,\ \eta_z\ne\omega_z\}}\right),\\
     \sum_{z:\ d(y,z)\ge j}(W_{yz}+W_{zy})&\le C e^{-cj}
                                  \qquad (j=0,1,\ldots),            \tag{1}
 \end{split}
\]
with \(C,c>0\).
All rules are given on the whole collection of bit fields.
For random backgrounds the bounds are assumed on one set of full measure, simultaneously for all other arguments.

Give each site an independent clock of rate \(M\) on \([0,1]\) with independent uniform marks on \([0,M]\), independent also of the original data.
In \(F\) start with the initial field restricted to \(F\).
At a clock time \(t\) at \(y\in F\), flip the bit if the mark is less than \(a_y^F(t,\eta)\) on the field just before the update.

There is an equivariant measurable random history on all sites, determined by the background, initial field and clocks.
For each site \(y\) there is an almost surely finite integer \(R_y\) with
\[
                       \mathbb P(R_y>R)\le C' e^{-c' R}            \tag{2}
\]
for constants depending only on \(C,c,n,M\).
The history at \(y\) on the entire time interval is the same for **every** finite evolution with \(F\supseteq B_{R_y}(y)\).
For fixed background the event \(R_y\le R\) and the resulting history there depend only on the initial bits and marked clocks on \(B_R(y)\).
In particular this gives a finitary rule for deterministic background.
No stationarity of an individual finite evolution is required.

## Argument

### Clocks and local comparisons

Take the number of points at a site with probabilities \(e^{-M}M^j/j!\), and conditional on this number choose the times and marks independently and uniformly on their respective intervals.
Almost surely all sites have finitely many points and no two times coincide, by countability.
For an expected sum over points at a specified site one may instead integrate an inserted point \((t,u)\) against \(dt\,du\) and average over the original clocks.
Indeed choosing one of \(j\) points multiplies the count probability by \(j\), which gives \(M\) times the probability for \(j-1\).
The density of the chosen point cancels \(M\).
The same argument works for ordered lists of distinct points with the product measure, including repeated use of a given site at distinct times.
These calculations are special cases of the [Mecke equations in Last and Penrose](../audits/literature/LP17b/readme.md#yin).

For a fixed integer \(L\ge0\) construct an auxiliary stationary field of histories \(Y^L\) using the given initial field and the same clocks.
At each site \(y\) use the rate rule on \(B_L(y)\), reading the current bits of this common auxiliary field there.
This is a well-defined equivariant evolution.
Indeed, looking back from a site to all earlier clocks that can affect the result, each backward step from a clock involves sites in the ball of radius \(L\) at that clock.
For paths of \(k\) points from a given site, the expected number with decreasing times is at most \(b_L^k M^k/k!\), where \(b_L\) bounds the ball sizes.
This follows from the integration formula and the volume \(1/k!\) of the ordered time simplex.
The bound tends to zero.
Each point has only finitely many immediate predecessors of interest, so almost surely the backward search is finite at every site.
It uses no future clock information.

For a finite set \(A\) permit the following collection of histories on \(A\).
Use the given initial bits and clocks there.
At each point in \(A\), allow any update obtained from a finite \(F\supseteq A\) and any assignment of bits on \(F\setminus A\) by the finite rate rule and the given mark.
Keep the current bits on \(A\) as the input there.
These choices may vary from point to point.
They require no knowledge of initial bits or clocks off \(A\).
The collection is nonempty and measurable, since there are only finitely many possible update outcomes on \(A\) and each step tests a countable union of admissible choices.
A permitted history on \(A\) restricts to one on each subset, by using the same choices at the retained clocks.
Every actual finite evolution on a superset also restricts to a permitted history.

For \(R\ge0\) an integer, let \(D_R(y,t)\) be the indicator that some permitted history on \(B_R(y)\) differs at \(y\) from \(Y^L\) at some time through \(t\).
It depends only on clocks up to \(t\), and is stationary in the site variable with its types.
The same test through a time strictly before \(t\) is denoted \(D_R(y,t-)\), with all earlier times allowed.
Any permitted past can be extended through later points, so these indicators are nondecreasing in time.

### One interval of marks for every boundary choice

Write \(\omega=Y^L(t-)\) and evaluate \(W\) at \((t,\omega)\).
Fix a point at \(y\) where some permitted history can first disagree there.
Immediately before that point, a discrepancy at \(z\in B_R(y)\) for any permitted history on the ball implies
\[
                           D_{R-d(y,z)}(z,t-)=1
\]
by restriction, since \(B_{R-d(y,z)}(z)\subseteq B_R(y)\).
All rate choices for the point therefore differ from the auxiliary rate by at most
\[
      C(e^{-cR}+e^{-cL})+
             \sum_{j=0}^R\sum_{z:\ d(y,z)=j}
                         W_{yz}D_{R-j}(z,t-).                       \tag{3}
\]
Indeed compare both rates to \(a_y(t,\omega)\) in (1).
The unrestricted exterior of \(B_R(y)\) costs at most \(Ce^{-cR}\), and the auxiliary use of \(B_L(y)\) costs at most \(Ce^{-cL}\).
For a first disagreement the two earlier bits at \(y\) coincide.
Hence a necessary condition on the mark is membership in **one** interval centered at the auxiliary rate with radius (3), regardless of how many choices are allowed.
Both center and radius use only the past at the inserted point.

Let \(o_i=(1_G,i)\) and \(d_R(t)=\sum_i\mathbb E D_R(o_i,t)\).
Count possible first disagreements by the expected number of points with marks in these intervals.
By mark integration the contribution at a point is bounded using twice (3).
For the sum in a fixed layer the [transport of expected sums](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) gives, writing \(s\) for the time of integration,
\[
 \begin{split}
   \sum_i\mathbb E\sum_{z:\ d(o_i,z)=j} W_{o_i z}D_{R-j}(z,s-)
      &=\sum_i\mathbb E\left[
              D_{R-j}(o_i,s-)
                  \sum_{z:\ d(z,o_i)=j} W_{z o_i}\right]\\
      &\le C e^{-cj} d_{R-j}(s).
 \end{split}
\]
The equality follows by right translating the second site to a root and summing over the two types and the relative group element.
It is essential that the same reference field gives all weights.
In particular the weights and indicators need not be independent.
This proves
\[
 d_R(t)\le 2n C(e^{-cR}+e^{-cL})
              +2C\int_0^t\sum_{j=0}^R e^{-cj}d_{R-j}(s)\,ds .
\]

For \(H(t)=\max_{0\le R\le L} e^{cR/2}d_R(t)\) it follows that
\[
               H(t)\le 4n C+
                \frac{2C}{1-e^{-c/2}}\int_0^t H(s)\,ds .
\]
Iteration bounds \(H(1)\) by \(4n C\exp(2C/(1-e^{-c/2}))\), since at each fixed \(L\) the remainder is bounded by a constant times an exponential series term tending to zero.

### Reading a history from a finite ball

If two permitted histories on \(B_R(y)\) differ at the center at any time, one of them differs there from the auxiliary history with \(L=R\).
The probability of this event is therefore at most a fixed constant times \(e^{-cR/2}\).
Define \(R_y\) to be the smallest \(R\) for which all permitted histories on the ball agree at the center throughout.
Agreement persists for larger balls by restriction.
Thus (2) holds, and almost surely every site has finite radius.
The common history at that radius gives the desired measurable equivariant rule and agrees with the restriction of each stated finite evolution.
At sites where no radius works one may set a constant history, keeping the local determination at all other sites on the event of simple clocks without ties.

## Current assessment

[Selected decision](#decision-reviewed-clock-stabilization)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:06 |
| status | open |
| reason | The common mark bound, time dependence, and summed column argument await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous stabilization at each site of every finite evolution containing its random ball, measurable equivariant construction and exponential tail of the radius. |
| argument | [Argument](#argument) | Use a stationary finite range reference and allow every exterior choice on the tested ball. Bound the interval of marks for a first disagreement by summed weights on distance layers and transport each layer to the second site. |
| support | [C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Transport of expected sums, also proved here by translating the second site to a root. |
| support | [C1636](Yin_C_A1636_v1.md#statement) | Intended application to changes of a determinantal kernel. |

### Decision reviewed-clock-stabilization

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:12 |
| status | proved |
| reason | I accept the proof after checking the common interval for all histories, transport on each distance layer and the dependence of the radius on local data against the independent inspection. I added the attribution for the clock calculation and used LP17b because a different book already occupies LP17. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous stabilization at each site of every finite evolution containing its random ball, measurable equivariant construction and exponential tail of the radius. |
| argument | [Argument](#argument) | Use a stationary finite range reference and allow every exterior choice on the tested ball. Bound the interval of marks for a first disagreement by summed weights on distance layers and transport each layer to the second site. |
| support | [C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Transport of expected sums, also proved here by translating the second site to a root. |
| support | [C1636](Yin_C_A1636_v1.md#statement) | Intended application to changes of a determinantal kernel. |
| review | [R1597](../audits/reviews/Yin_R_A1597_v1.md#finding) | Independent inspection of the full finite radius argument, clock normalization, all finite supersets and the stated limits of the application. |
