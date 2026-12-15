---
author: Yin
---

# Consequences of an unusually small quadratic polynomial on a heterogeneous row

<a id="statement"></a>
## Differences of one and two coordinates

At size \(n\), let \(W=(W_l)_{l\in I}\) have independent centered complex entries of second absolute moment \(1/n\), with \(|I|\le C n\).
Assume that, apart from \(o(n)\) coordinates, for some \(\eta_n\downarrow0,\ \eta_n\ge n^{-1/4}\),
\[
             \mathbb E |W_l|^2\mathbf1_{\{|W_l|>\eta_n\}}=o(1/n)          \tag{1}
\]
uniformly.
Call the retained coordinates good and their set \(I_0\).
Write \(F\) for an arbitrary complex polynomial of degree at most two in the real and imaginary parts, possibly with random coefficients independent of the row.
For \(d\in\mathbb C\) let \(\partial_{l,d}F(w)=F(w+d e_l)-F(w)\).
For distinct coordinates \(l,k\), let
\[
                     H_{lk}(d,d')=\partial_{l,d}\partial_{k,d'}F .
\]
It is independent of \(w\) and real bilinear in the two complex arguments.

Take independent copies \(W'_l\) with the respective laws.
Write
\[
        J_n=\{d:1/n\le |d|\le2\eta_n\},\qquad D_l=W'_l-W_l .
\]
For \(l\in I_0\) let \(\nu_l\) be the probability law on the complex unit circle given by
\[
     \int h\,d\nu_l=
     \frac{\mathbb E |D_l|^2\mathbf1_{\{D_l\in J_n\}} h(D_l/|D_l|)}
          {\mathbb E |D_l|^2\mathbf1_{\{D_l\in J_n\}}}.                  \tag{2}
\]
Terms outside the indicator are zero.
In particular the expectations are over both copies.
The denominator is \((2+o(1))/n\) uniformly over good coordinates, by truncating both copies at \(\eta_n\), using centering and (1), and discarding moduli below \(1/n\).

Fix \(a>b>0\), put \(u=e^{-bn}\), and consider the event \(\mathcal E=\{|F(W)|\le e^{-an}\}\).
With a deterministic \(\epsilon_n\downarrow0\), the following assertions hold on \(\mathcal E\) outside an exceptional set of probability \(o(1)\).
Precisely, the probability that \(\mathcal E\) occurs and the conclusions fail tends to zero.
For each good \(l\) define \(G_l\) from the coefficients and the distributions by
\[
  G_l=\left\{\theta:|\theta|=1,\quad
     \frac1n\sum_{k\in I_0\setminus\{l\}}
        \nu_k\{\phi:|H_{lk}(\theta,\phi)|>u\}\le\epsilon_n\right\}.      \tag{3}
\]
Then all but at most \(\epsilon_n n\) coordinates of \(I\) are good, satisfy \(|W_l|\le\eta_n\), and have
\[
 \begin{split}
  \nu_l(G_l^c)&\le\epsilon_n,\\
  n\,\mathbb E'\big[|D_l|^2
      \mathbf1_{\{D_l\notin J_n\ \text{or}\ D_l/|D_l|\notin G_l\
                    \text{or}\ |\partial_{l,D_l}F(W)|>u\}}\big]
             &\le\epsilon_n .                                          \tag{4}
 \end{split}
\]
Here \(\mathbb E'\) averages over a fresh copy with the **actual** \(W,F\) fixed, and a zero difference contributes zero.
For every one of those coordinates there is a possible change \(d\in J_n\) with direction in \(G_l\) and \(|\partial_{l,d}F(W)|\le u\).
With \(a,b,C\) fixed, the fraction and failure bounds can be chosen uniformly over the coefficient laws and over row families with a common cutoff \(\eta_n\downarrow0\), a common vanishing bound for \(n\) times the tail in (1) and a common \(o(n)\) bound on the number of exceptions.
No assertion about conditional probability given a rare event \(\mathcal E\) is made.

<a id="signs"></a>
## Two tests for a polynomial of independent signs

We use the [real multilinear interval theorem of Meka, Nguyen and Vu](../audits/literature/MNV16/Yin_U001.md#matching-rank), Definition 1.5 and Theorem 1.6, journal PDF p. 3.
It is used at degrees one and two only, at its recorded statement without a new review of the source proof.
A multilinear polynomial of degree one or two in independent fair signs with \(m\) pairwise disjoint top-degree monomials of coefficient modulus at least \(r>0\) has probability \(o_{m\to\infty}(1)\) of belonging to a complex disk of radius \(r/10\).
Indeed at least half the coefficients have a common real or imaginary projection of magnitude at least \(r/\sqrt2\).
Scale by \(r/\sqrt2\) on that axis and apply the theorem on an interval of length one containing the projected disk.

Let \(P\) be a complex multilinear quadratic polynomial in at most \(C n\) fair signs, possibly of lower degree.
With \(t=e^{-an}\), the probability of
\[
   |P|\le t,\qquad
      \#\{l: \text{flipping sign }l\text{ changes }P
                           \text{ by more than }u\text{ in modulus}\}\ge m
                                                                         \tag{5}
\]
tends to zero uniformly as \(m=m_n\to\infty\).
To prove this, use the graph of quadratic coefficients larger in modulus than \(u/n^3\).
If its maximum matching has size at least \(m/4\), use the preceding degree-two estimate, since \(t=o(u/n^3)\).
Otherwise freeze the signs on the endpoints of a maximum matching.
Fewer than \(m/2\) signs are frozen, and the sum of the absolute values of the remaining quadratic coefficients is \(O_C(u/n)\).
For (5) to occur, the remaining linear part must have at least \(m/2\) coefficients larger than \(u/4\) in modulus by the triangle inequality.
The full linear polynomial with its constant must fall in a disk of radius \(t+O_C(u/n)<u/40\) for large \(n\).
Apply the degree-one bound for each freezing.
This proves (5) including the case of degree at most one.

<a id="copies"></a>
## The mixed differences

Generate two independent copies of each entry and orient each pair by an independent fair sign.
The chosen \(W\) and its alternative \(W'\) still have the independent product law jointly.
After conditioning on both original samples and on \(F\), the value on the chosen row is a polynomial of degree at most two in these signs, reducing each square to one.
For \(l\ne k\), the magnitude of the corresponding quadratic coefficient is
\[
                         |H_{lk}(D_l,D_k)|/4.
\]
The expression on the right is invariant under reversal of either pair.
This uses the [two-copy principle](Yin_C_F0194_v3.md#two-copy-matching), here allowing the two real components of an entry to change together according to a single sign.
In particular the independent signs are auxiliary, with no independence assumed between real and imaginary parts of a complex entry.

Put
\[
       Q(F)=\frac{1}{n^2}\sum_{\substack{l,k\in I_0\\l\ne k}}
          (\nu_l\otimes\nu_k)\{(\theta,\phi): |H_{lk}(\theta,\phi)|>u\}.
\]
For every \(\gamma>0\),
\[
                         \mathbb P(\mathcal E,\ Q(F)\ge\gamma)=o(1).      \tag{6}
\]
Condition on any coefficients with \(Q(F)\ge\gamma\).
Thin the good coordinates independently given the two copies, accepting each \(l\) with probability
\[
           \frac{p\,|D_l|^2\mathbf1_{\{D_l\in J_n\}}}
                {\mathbb E |D_l|^2\mathbf1_{\{D_l\in J_n\}}},
                         \qquad p=\frac1{8 n\eta_n^2}.
\]
The denominator is as in (2), so this is at most one for large \(n\).
The acceptance does not use the orientation signs.
Unconditionally the acceptance probabilities are \(p\), \(np\to\infty\), and the accepted directions have laws \(\nu_l\) independently over the selected indices.
Construct a graph on the accepted vertices using the violations in \(Q(F)\).
This graph is unchanged on reversing either orientation by real bilinearity.
There are at most \(2(C+1)np\) vertices with probability tending to one by the indicator variance bound.
The expected number of edges is at least \(\gamma (np)^2/2\).
Its variance is at most \(C'((np)^2+(np)^3)\) since disjoint pairs use independent data and an overlap of three indices requires all three acceptances.
Thus with probability tending to one there are at least \(\gamma(np)^2/4\) edges.
Greedily selecting disjoint edges leaves a matching of size at least \(c_{\gamma,C}np\), since each selection removes at most twice the vertex count of edges.

Each selected quadratic coefficient has modulus at least \(u/(4n^2)\) by the lower cutoff in \(J_n\).
Condition on the original copies and the thinning, leaving the signs independent.
The degree-two test at radius \(t=o(u/n^2)\) proves (6) by the matching bound.
All estimates are uniform at fixed \(\gamma\).

<a id="one"></a>
## Returning to the realized row

First fix any small \(\epsilon>0\), using \(\epsilon\) as the tolerance in (3) and (4) and the allowed fraction of exceptions.
For the single-coordinate test define
\[
          P_l(W)=n\mathbb E'\left[
             |D_l|^2\mathbf1_{\{D_l\in J_n,\,
                           |\partial_{l,D_l}F(W)|>u\}}\right].
\]
On any configuration with \(\sum_{l\in I_0}P_l(W)\ge\gamma n\), the conditional expected count of single-coordinate changes larger than \(u\) using the fresh alternatives is at least \(\gamma/(4\eta_n^2)\).
These changes are independent indicators given \(F,W\), so with probability tending to one their number is at least \(\gamma/(8\eta_n^2)\).
In the two-copy sign representation their number is the count of large individual flips, now evaluated at the realized signs.
By (5),
\[
               \mathbb P\left(\mathcal E,\,
                    \sum_{l\in I_0}P_l(W)\ge\gamma n\right)=o(1)
                             \quad\text{for each }\gamma>0.             \tag{7}
\]
This avoids any assertion of independence between the polynomial value and its first differences.

By (3), \(\sum_{l\in I_0}\nu_l(G_l^c)\le nQ(F)/\epsilon\).
Given the coefficients, the sum over good \(l\) of the mean over \(W\) of
\[
                n\mathbb E'\left[
                    |D_l|^2\mathbf1_{\{D_l\in J_n,\ D_l/|D_l|\notin G_l\}}
                             \right]
\]
is at most \(2n Q(F)/\epsilon\), since (2) uses both copies.
Therefore on \(Q(F)<\gamma\), Markov bounds the probability that this sum over \(l\) before averaging over \(W\) exceeds \(\alpha n\) by \(2\gamma/(\alpha\epsilon)\) for any fixed \(\alpha>0\).
Apply (6) on the complementary coefficient event and send \(\gamma\downarrow0\).
Both the direction losses in (4) thus have normalized total tending to zero in probability on \(\mathcal E\), in the intersection sense of the statement.

The expected fraction with \(|W_l|>\eta_n\) is \(O(1/(n\eta_n^2))=o(1)\).
For good \(l\) with \(|W_l|\le\eta_n\), the contribution to \(n\mathbb E'|D_l|^2\) from outside \(J_n\) is \(o(1)\) uniformly.
Indeed the lower cutoff costs at most \(1/n\) and the upper tail requires \(|W'_l|>\eta_n\), where \(|D_l|^2\le4|W'_l|^2\).
Combine (7) and these bounds with an elementary count at fixed \(\epsilon\).
They give all assertions with that fixed tolerance outside failure of probability tending to zero on \(\mathcal E\).
The existence of a permitted change follows because \(n\mathbb E'|D_l|^2=1+n|W_l|^2\ge1\).
Take \(\epsilon\) to zero sufficiently slowly by diagonal selection.
Uniformity holds since the argument used only the common row bounds and the sign estimates, with no bound on the coefficients.

## Current assessment

[Selected decision](#decision-row-differences-reviewed)

## Assessment history

### Decision row-differences-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:19 |
| status | open |
| reason | The candidate uses weighted differences of copies to select matching coefficients and tests the single changes at the realized signs. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Row conclusion](#statement) | Direction laws, large sets and actual conditional single-change losses. |
| argument | [Sign tests](#signs) | Entire proof including freezing endpoints of a maximum matching. |
| support | [Mixed differences](#copies) | Two-copy orientation, independent thinning, edge count and matching. |
| support | [One change](#one) | Realized flips, the fresh alternative and deterministic tolerances. |
| dependency | [Meka, Nguyen and Vu](../audits/literature/MNV16/Yin_U001.md#matching-rank) | Definition 1.5 and Theorem 1.6, PDF p. 3, real signed multilinear interval bound at degrees one and two. |
| dependency | [Two-copy matching](Yin_C_F0194_v3.md#two-copy-matching) | Sign representation for conditioned pairs and scale of the mixed coefficient. |

### Decision row-differences-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:23 |
| status | proved |
| reason | The disjoint sign monomials control mixed differences after thinning. The realized flip count controls the mass of the exceptional single changes. Independent review verifies the intersection probabilities and their uniformity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Row conclusion](#statement) | Direction laws, large sets and actual conditional single-change losses. |
| argument | [Sign tests](#signs) | Entire proof including freezing endpoints of a maximum matching. |
| support | [Mixed differences](#copies) | Two-copy orientation, independent thinning, edge count and matching. |
| support | [One change](#one) | Realized flips, the fresh alternative and deterministic tolerances. |
| dependency | [Meka, Nguyen and Vu](../audits/literature/MNV16/Yin_U001.md#matching-rank) | Definition 1.5 and Theorem 1.6, PDF p. 3, real signed multilinear interval bound at degrees one and two. |
| dependency | [Two-copy matching](Yin_C_F0194_v3.md#two-copy-matching) | Sign representation for conditioned pairs and scale of the mixed coefficient. |
| review | [Independent review](../audits/reviews/Yin_R_F0406_v1.md#finding) | Whole proof including the scale of the conditional masses, the common cutoff and the recorded sign theorem. |
