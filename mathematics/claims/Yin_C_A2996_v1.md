---
author: Yin
---

# Removing cross terms by spreading their ratios with short inverse words

On 2 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I considered when one can discard a family of cross terms without moving the support off a subgroup in one step.
The counting argument of [C2981 v2](Yin_C_A2981_v2.md#normalizing-the-retained-sum-on-a-large-projection) can stop at the first ratio across the prescribed partition.
This gives a quantitative comparison with no assumption on stabilizers or word returns.

## Statement

### Two cuts and a distribution on words

Let \(\Gamma=\langle a,b\rangle\) act by automorphisms on a discrete group \(G\).
Take
\[
  B=\sum_{i=1}^m B_i g_i,\qquad
  B_i\in M_{k,w}(\mathcal N(G)),\qquad g_i\in G,\qquad P=BB^* ,
\]
where the tuple of \(B_i\) has finite orbit of size \(b_0\).
Suppose \(P\le I_k\) and for all vectors in \(\ell^2(G)^k\)
\[
      \langle P\xi,\xi\rangle
       \le e^d\sqrt{\langle(aP)\xi,\xi\rangle
                             \langle(bP)\xi,\xi\rangle},\qquad d\ge0 .
\]
Use any partition \(\Pi\) of the \(m\) positions into \(r\ge2\) nonempty parts.
For any partition \(\mathcal C\) put
\[
    B_C=\sum_{i\in C} B_i g_i,\qquad
            P_{\mathcal C}=\sum_{C\in\mathcal C} B_C B_C^* .
\]
Write \(\tau=\mathrm t/k\), the regular matrix trace with divisor \(k\) in all sizes, and put \(p_Y(t)=\tau\mathbf1_{[0,e^{-t}]}(Y)\).
The cut includes zero and \(P_\Pi\) need not be a contraction.

For a probability distribution \(\mu\) on inverse words of length at most \(n\), allowing the empty word, set
\[
 \theta(\mu)=\max_{\substack{i,j\text{ in different parts of }\Pi\\ y\in G}}
           \Pr_{g\sim\mu}\{g(g_i g_j^{-1})=y\}.
\]
For \(s>0\) use the [quantity \(N(s)\) of C2981 v2](Yin_C_A2981_v2.md#bound-in-terms-of-the-size-of-a-set-of-images) with **all** ratios \(g_i g_j^{-1}\), \(i\ne j\).
Thus \(N(s)\) is the largest of 1 and all positive integers \(v\) admitting distinct images \(y_l\) of a single such ratio and phases \(|z_l|=1\) with
\[
  Z=v^{-1}\sum_{l=1}^v z_l y_l,\qquad
  \tau_G\mathbf1_{(\delta,\infty)}(|Z|)\ge s,\qquad
                                        \delta=1/(4m^2).
\]
Here \(\tau_G\) is the group trace.
Finiteness follows from \(\tau_G(|Z|^2)=1/v\).

For \(s,t\ge0\), assume
\[
               2^{-n}t\ge s+2d+\log(4m).
\]
Then with \(h=m-r+1,\ \kappa=k/(32m^4w)\) we have
\[
    p=p_P(t)>2p_{P_\Pi}(s)
       \quad\Longrightarrow\quad
         1\le b_0\theta(\mu)\big(m^2 N(\kappa p)\big)^h .              \tag{1}
\]
Only the last step uses \(\theta(\mu)\).
In particular no control of the probabilities for ratios within the same part is required.

### Consequences for logarithmic tails

Assume in addition that all the averages just used satisfy
\[
         \tau_G\mathbf1_{(\delta,\infty)}(|Z|)
                        \le C\exp(-c v^\epsilon),\qquad C,c,\epsilon>0 .
\]
For the same \(s,t,n,\mu\) as in (1), we obtain, with constants \(A,\alpha>0\) depending only on \(m,r,k,w,b_0,C,c,\epsilon\),
\[
 p_P(t)\le 2p_{P_\Pi}(s)
              + A\exp\big(-\alpha\,\theta(\mu)^{-\epsilon/h}\big).     \tag{2}
\]
The following rates for distributions \(\mu_n\) available for all large \(n\) suffice.

* If \(\theta(\mu_n)\le C_0 e^{-c_0 n}\) with \(C_0,c_0>0\), a stretched exponential tail \(p_{P_\Pi}(t)\le C_1\exp(-c_1 t^\gamma)\) for \(t\ge1\), with \(C_1,c_1,\gamma>0\), gives such a tail for \(P\).
* If \(\theta(\mu_n)\le C_0 n^{-\lambda}\) with \(\lambda>h/\epsilon\), then for every \(q>0\) for which \(P_\Pi\) is injective with finite \(q\)-th moment of \(\log^-\), the same holds for \(P\) at every order \(0<q'<q\).
  In particular all positive orders transfer together.

These statements are uniform at the specified data and rates, including \(d\), the starting length, the moment orders and the given upper bound on the moment in use.
Neither requires the inverse letters to generate \(\Gamma\) as a monoid.

## Argument

### A lower bound while the selected pairs stay within the partition

Assume the premise of (1) and write \(Q=\mathbf1_{[0,e^{-t}]}(P)\).
The [inverse step of C2983](Yin_C_A2983_v1.md#passing-the-spectral-cuts) gives for every word \(g\) in the distribution
\[
           Q(gP)Q\le\exp(2d-2^{-n}t) Q\le \frac{e^{-s}}{4m} Q .        \tag{3}
\]
Indeed the form at the next inverse step on any unit vector is at most \(e^d\) times the square root of the current form.
Apply this from the initial cut on the same vector.

Begin with the singleton partition.
At a step we have a set of words with a common coefficient tuple \((gB_i)_i\) and a partition \(\mathcal C\) refining \(\Pi\).
The words in this set agree on the images of every ratio inside each block of \(\mathcal C\).
For \(i_C\in C\) fixed write
\[
    D_C=\sum_{i\in C}(g B_i)\,g(g_i g_{i_C}^{-1}),\qquad
             Y=\sum_C D_C D_C^*=gP_{\mathcal C}.
\]
Both \(D_C\) and \(Y\) are independent of the word within this set.
The operator Cauchy–Schwarz inequality for each sum of blocks in a part gives
\[
                         gP_\Pi\le mY .                              \tag{4}
\]
No subgroup realization of the partition is needed.

In the \(Q\)-corner take \(Q'\) to be the spectral projection of \(QYQ\) on \([e^{-s}/m,\infty)\).
Its complement in \(Q\) has trace at most \(p_{P_\Pi}(s)\).
Indeed on every unit vector in the complement the form of \(gP_\Pi\) is strictly less than \(e^{-s}\) by (4).
Projection to its lower cut at \(e^{-s}\) is injective there, and polar decomposition gives the trace bound since the action preserves the trace.
Thus \(p'=\tau Q'>p/2\).

Let \(R\) be the inverse square root of \(QYQ\) on \(Q'\), zero elsewhere.
By the [normalization of C2981 v2](Yin_C_A2981_v2.md#normalizing-the-retained-sum-on-a-large-projection),
\[
   R^2\le m e^s Q,\qquad V_C=D_C^*R,\qquad
      \sum_C V_C^* V_C=Q',\qquad \|V_C\|\le1 .
\]
These operators are still constant on the set of words.
By (3),
\[
                     \tau(R(gP)R)\le p/4<p'/2 .
\]
On inserting \(gB=\sum_C D_C\,g(g_{i_C})\), the diagonal contributes \(p'\).
Some ordered pair of distinct blocks therefore has
\[
       x=g_{i_C}g_{i_{C'}}^{-1},\qquad y=g x,\qquad
          |\tau(V_C^* y V_{C'})|\ge p'/(2m^2).                        \tag{5}
\]

### Stopping at a pair in different parts

Fix the ordered pair.
There are at most \(N(\kappa p)\) images giving (5).
In fact for any nonempty collection of distinct such images align the phases and form \(Z\) as in the statement.
Since \(\|V_C\|_2^2=\tau(V_C^*V_C)\le p'\), the argument in [C2984](Yin_C_A2984_v1.md#counting-without-splitting-finite-orbits) gives
\[
 \frac{\sqrt{p'}}{2m^2}\le\|ZV_{C'}\|_2
   \le \delta\sqrt{p'}+
               \big((w/k)\tau_G\mathbf1_{(\delta,\infty)}(|Z|)\big)^{1/2}.
\]
The two terms on the right use respectively the low singular cut and \(\|Z\|,\|V_{C'}\|\le1\) on the high cut.
This forces the scalar mass to be at least \(kp'/(16m^4w)>\kappa p\), proving the claim about the number of images.

Cover the words at this step by their choices of ordered pair and image.
For a pair in different parts of \(\Pi\), stop on its piece.
The mass of this piece under the **original** distribution is at most \(\theta(\mu)\).
For a pair within one part, merge the two blocks and continue.
The new internal ratios have constant images on the piece since they are products of old internal ratios and the selected one or its inverse.
Thus each such merger preserves the conditions needed for (4)–(5).

There can be at most \(m-r\) internal mergers and then one last choice across the partition.
The initial split into coefficient tuples costs at most \(b_0\) pieces.
Each subsequent step costs at most \(m^2 N(\kappa p)\) choices.
Consequently the total number of terminal pieces is at most \(b_0(m^2 N(\kappa p))^h\), covering mass one.
This proves (1).

### Converting the bounds

For \(0<p\le1\) we have
\[
 N(\kappa p)\le A_1(1+\log(1/p))^{1/\epsilon}
\]
by solving the assumed orbit estimate for \(v\) and increasing \(A_1\) to include 1.
Substitution in (1) gives (2) when \(p>2p_{P_\Pi}(s)\), and otherwise (2) holds directly.

Take \(0<\rho<1\), \(n=\lfloor\rho\log_2 t\rfloor\) and \(s=t^{1-\rho}/2\) for large \(t\).
Then \(2^{-n}t\ge t^{1-\rho}\) suffices for (1).
In the exponential case take \(\rho=1/2\).
The two summands in (2) decay at stretched exponential rates in \(t\).
In the power case the second is at most \(A\exp(-c_2(\log t)^{\lambda\epsilon/h})\) for some \(c_2>0\).
It decays faster than any power of \(1/t\).
Choose \(\rho\) small enough that \(q'<(1-\rho)q\).
The first summand is \(O(t^{-(1-\rho)q})\) by the moment bound.
Thus the cut tends to zero and integrating against \(q't^{q'-1}\) gives the desired moment, using the bound 1 for the original cut on the bounded initial interval.

## Current assessment

[Selected decision](#decision-reviewed-across-parts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:25 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A two-cut inequality using a distribution on inverse words for arbitrary partitions, with stretched exponential tails or moment transfer at the given rates. |
| argument | [Argument](#argument) | Track identical translated internal ratios, normalize on a corner using the prescribed coarser partition and stop at the first ratio across it. Count the resulting pieces under the original distribution. |
| dependency | [C2981 v2](Yin_C_A2981_v2.md#decision-reviewed-inverse-mass) | Orbit size test and normalization on a large projection. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Propagation on a common subspace for inverse words. |
| dependency | [C2984](Yin_C_A2984_v1.md#decision-reviewed-exact-stabilizers) | Counting the large correlations at each pair after normalization. |

### Decision reviewed-across-parts

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:30 |
| status | proved |
| reason | The coarser partition gives a uniform lower cut for every refinement on more than half of the tested projection. Counting image choices and charging each final piece under the original distribution gives both rates with the strict order restriction in the power case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A two-cut inequality using a distribution on inverse words for arbitrary partitions, with stretched exponential tails or moment transfer at the given rates. |
| argument | [Argument](#argument) | Track identical translated internal ratios, normalize on a corner using the prescribed coarser partition and stop at the first ratio across it. Count the resulting pieces under the original distribution. |
| dependency | [C2981 v2](Yin_C_A2981_v2.md#decision-reviewed-inverse-mass) | Orbit size test and normalization on a large projection. |
| dependency | [C2983](Yin_C_A2983_v1.md#decision-reviewed-inverse-word) | Propagation on a common subspace for inverse words. |
| dependency | [C2984](Yin_C_A2984_v1.md#decision-reviewed-exact-stabilizers) | Counting the large correlations at each pair after normalization. |
| review | [R2989](../audits/reviews/Yin_R_A2989_v1.md#finding) | Independent check of the arbitrary partitions, matrix sizes, probability bound, both tail consequences and the applicability of the cited estimates. |
