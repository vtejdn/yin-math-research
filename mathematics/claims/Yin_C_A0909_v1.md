---
author: Yin
---

# A single sequence selecting the normal part of a group trace

The comparison of two factorial measures in [C897](Yin_C_A0897_v1.md#statement) permits the polynomials to depend on both measures.
For the comparison with the regular law, we can choose a sequence in the rational group ring before seeing the competing representation.
The only hypothesis on that representation concerns the subgroup of finite conjugacy classes.

## Statement

### Positive contractions

Let \(G\) be a torsion-free group with a fixed generating list \(s_1,\ldots,s_d\), \(d\ge1\).
Use the symmetric word length \(|g|\), and denote by \(\Delta\) the subgroup of elements with finite conjugacy class.
Write \(\tau_G\) for the regular trace and use
\[
  T(a)=\tfrac12 a+\frac1{4d}\sum_{j=1}^d
                          (s_j a s_j^{-1}+s_j^{-1}a s_j)
\]
on \(\mathbb Q G\).
For \(n\ge1\) set
\[
 \begin{split}
       B_n&=\sum_{g\notin\Delta,\ |g|\le n}(4d)^{-|g|}
                                    T^n(g)^* T^n(g),\\
       k_n&=\lfloor n^{1/4}\rfloor,\qquad P_n=(I-B_n)^{k_n}.
 \end{split}                                                       \tag{1}
\]
The sum uses each indicated group element once.
These are mathematical choices on the given group.
No algorithm for deciding membership in \(\Delta\) from a presentation is assumed.

In any unitary representation \(B_n,P_n\) are positive contractions.
The support of \(P_n\) has word length at most \(6nk_n\), and
\[
      \|I-P_n\|_{2,\tau_G}^2\le\tau_G(I-P_n)
                         \le k_n(1+n/(16d))^{-1/2}.                 \tag{2}
\]
For every tracial state \(\sigma\) on \(\mathbb C G\) whose restriction to \(\Delta\) has spectral measure absolutely continuous with respect to Haar probability on \(\widehat\Delta\), one has in its tracial representation
\[
        P_n\longrightarrow q\text{ in }L^2(\sigma),\qquad
        \lim_n\sigma\log(I+(I-P_n)^2)
                          =(1-\tau(q))\log 2 .                      \tag{3}
\]
Here \(q\) is the largest central projection on which the cut trace extends to a normal functional on \(\mathcal N(G)\), and \(\tau\) denotes the trace of the tracial representation.
The hypothesis on \(\Delta\) is automatic for ICC groups.
If \(\sigma\) restricts to the regular trace on \(\Delta\), the last number in (3) is \(d_1(\tau_G,\sigma)\log 2\) by [C908](Yin_C_A0908_v1.md#two-contributions).

### Without inverse letters

If in addition each generator has spectral probability of bounded density relative to circle Haar measure at the target, the limit of \(P_n\) in measure is realized also by a sequence of ordinary polynomials in the listed generators alone, with coefficients in \(\mathbb Q+i\mathbb Q\).
This second sequence again depends only on the marked group.
There is no uniform bound required on the densities over different states.
In particular on the group and the four generators of [C834](Yin_C_A0834_v1.md#statement) the same polynomials converge to the identity at the regular law and to zero at **all** the faithful competing states constructed in C834, for every choice of their two complexity parameters.
The word bound and the logarithmic assertion refer to the contractions in (1).

## Argument

### Decay on an infinite conjugacy class

There are at most \((2d)^r\) group elements of length \(r\).
The weights over the list in (1) sum to at most \(\sum_{r\ge1}2^{-r}=1\).
Each average \(T^n(g)\) is contractive in every unitary representation and has length at most \(|g|+2n\).
This proves positivity, the contraction bounds and the support estimate.

For the return rate compare [Morris and Peres, Theorem 2](../audits/literature/MP05/readme.md#yin), which applies to a lazy walk with infinite stationary measure.
We give the elementary estimate with constants here.
In the regular tracial Hilbert space, \(f_n=T^n(g)\) is a nonnegative vector of total mass one on the conjugacy class of \(g\).
The averaging operator is a positive self-adjoint contraction on this Hilbert space, since it is half the identity plus half a self-adjoint contraction.
For \(c_n=\|f_n\|_2^2\) and \(\mathcal E_n=\langle f_n,(I-T)f_n\rangle\),
\[
         c_n-c_{n+1}\ge\mathcal E_n
                    =\frac1{8d}\sum_{s=s_j^{\pm1}}
                              \|\operatorname{Ad}s(f_n)-f_n\|_2^2
\]
where the sum includes repetitions.

The conjugacy graph is connected, and it is infinite when \(g\notin\Delta\).
Follow a simple path from a vertex where \(f_n\) is maximal to one outside the finite support of \(f_n\).
Telescope the squares along the path and apply Cauchy–Schwarz.
The sum of squared differences is at most \(8d\mathcal E_n\), since each directed move along the path is counted in the displayed energy.
The sum of the squares of the neighboring sums is at most \(4c_n\), since a vertex occurs at most twice as an endpoint.
As \(\max f_n\ge c_n\), this gives
\[
             c_n^4\le(\max f_n)^4\le32d\,c_n\mathcal E_n .
\]
Thus \(c_{n+1}\le c_n(1-c_n^2/(32d))\).
Taking reciprocal squares gives \(c_{n+1}^{-2}\ge c_n^{-2}+1/(16d)\).
Since \(c_0=1\), every term of the average defining \(\tau_G(B_n)\) before weighting is at most \((1+n/(16d))^{-1/2}\).
Use \(I-(I-B_n)^{k_n}\le k_n B_n\) to obtain (2).

### Convergence on the two central cuts

In a tracial representation \(u\) with generated von Neumann algebra \(M\), the same average acts on \(L^2(M,\tau)\) as a positive self-adjoint contraction.
Its powers converge strongly on that space to the projection onto its fixed vectors by scalar spectral calculus.
For a group element the limit of its averages is bounded by one in operator norm, since the unit ball is closed in \(L^2\) by weak-star compactness and pairing with bounded densities.
The energy identity makes this limit invariant under each conjugation, hence central.
Its pairings with central elements are unchanged throughout, so the limit is \(E_{Z(M)}(u_g)\).
Consequently
\[
          B_n(u)\to
          B=\sum_{g\notin\Delta}(4d)^{-|g|}
                                |E_{Z(M)}(u_g)|^2
                        \quad\text{in } L^2.
\]
Use the contraction bounds for products and the summable bound on the weights for the infinite sum.
Its kernel is the central projection \(q\) of [C908](Yin_C_A0908_v1.md#two-contributions).
The restriction hypothesis identifies it with the largest normal cut.

On \(q\), (2) implies convergence of \(P_n\) to \(q\) after cutting.
Indeed its squared error on this summand is the value of a normal tracial functional on the regular positive contraction \((I-P_n)^2\).
Use [uniform absolute continuity on positive contractions](Yin_C_A0896_v1.md#a-normal-representation-controls-every-matrix-size), with normalization if the functional is nonzero.
On \(I-q\), for each fixed integer \(r\ge1\) and \(k_n\ge r\) one has
\[
       \tau((I-q)P_n^2)
                   \le\tau((I-q)(I-B_n)^{2r})
                   \longrightarrow \tau((I-q)(I-B)^{2r}).
\]
The right hand limit decreases to zero as \(r\to\infty\) by the kernel identity.
This proves the first assertion of (3).
Continuous functional calculus in trace follows by uniform polynomial approximation on the common bounded interval and telescoping products in \(L^2\).
It gives the logarithmic identity, which at the limit integrates the projection \(I-q\).
If the full restriction is regular then the measure of the cut in C908 is dominated by Haar, giving the last interpretation.

### Replacing the inverse letters

Choose a fixed expansion of \(P_n\) as a finite sum of words in the generators and their inverses, with rational coefficients.
For a tuple of unitaries the norm error caused by replacing each inverse by a matrix or operator within distance \(\eta\le1\) in norm is at most \(C_n\eta\).
One can take \(C_n\) to be the sum over that expansion of the absolute coefficient times the word length times two to the word length, by telescoping.
Let \(D_n\) be the total number of inverse occurrences in the expansion, counted without coefficients.
Choose \(0<\eta_n<2^{-n}/(1+C_n+D_n)\).
By [C881](Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) take a rational complex polynomial \(f_n(z)\) with
\[
               m_{\mathbb T}\{|f_n(z)-\bar z|>\eta_n\}<\eta_n .
\]
All choices so far are independent of the target representation.

Substitute \(f_n(s_j)\) for every \(s_j^{-1}\).
In a target law with marginal densities bounded by \(M_0\), first modify these substitutions to agree with the exact inverse on each respective exceptional spectral set.
This costs rank at most \(M_0\eta_n\) per occurrence and brings the operator norm error below or equal to \(\eta_n\).
Thus the final polynomial differs from \(P_n\) by a term of norm at most \(C_n\eta_n\) and a term of rank at most \(D_n M_0\eta_n\), by the product and sum rank bounds.
Both errors tend to zero in measure.
For C834 every generator has Haar law on both sides and the restriction to \(T=\Delta\) is regular.
The two cuts are \(I\) and zero respectively by [C908](Yin_C_A0908_v1.md#distinct-extreme-ranks-and-the-test-amalgam).
This proves the simultaneous assertion.

## Current assessment

[Selected decision](#decision-reviewed-regular-sequence)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:49 |
| status | open |
| reason | Check whether a fixed sequence can extract the maximal normal cut without any rate of convergence in the other tracial representations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed marked torsion-free group, explicit length and regular error, simultaneous tracial limits under absolute continuity on the finite conjugacy subgroup and elimination of inverse letters under bounded density. |
| argument | [Argument](#argument) | Path estimate on every infinite conjugacy class, fixed-vector projection, two central cuts, and rank and norm control for the same scalar polynomial approximants. |
| dependency | [C908](Yin_C_A0908_v1.md#statement) | Maximal normal cut, value at a regular restriction, and the two projections for the fixed amalgam. |
| dependency | [C896](Yin_C_A0896_v1.md#a-normal-representation-controls-every-matrix-size) | Absolute continuity of the normal cut on bounded positives. |
| dependency | [C881](Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) | Rational polynomial approximants for the adjoint on the circle. |
| dependency | [C834](Yin_C_A0834_v1.md#simultaneous-alternatives) | Marginal Haar laws and the lattice restriction of the competing states. |
| support | [MP05](../audits/literature/MP05/readme.md#yin) | General conductance comparison for the rate on an infinite graph. |

### Decision reviewed-regular-sequence

| Field | Value |
| --- | --- |
| date | 2026-12-20T08:56 |
| status | proved |
| reason | A uniform bound on the regular return probabilities controls the growing powers on a normally extending cut. Fixed powers suffice on its complement. Finite-word errors separate into an operator norm bound and a small rank bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Fixed marked torsion-free group, explicit length and regular error, simultaneous tracial limits under absolute continuity on the finite conjugacy subgroup and elimination of inverse letters under bounded density. |
| argument | [Argument](#argument) | Path estimate on every infinite conjugacy class, fixed-vector projection, two central cuts, and rank and norm control for the same scalar polynomial approximants. |
| dependency | [C908](Yin_C_A0908_v1.md#statement) | Maximal normal cut, value at a regular restriction, and the two projections for the fixed amalgam. |
| dependency | [C896](Yin_C_A0896_v1.md#a-normal-representation-controls-every-matrix-size) | Absolute continuity of the normal cut on bounded positives. |
| dependency | [C881](Yin_C_A0881_v1.md#polynomial-density-for-an-arbitrary-scalar-law) | Rational polynomial approximants for the adjoint on the circle. |
| dependency | [C834](Yin_C_A0834_v1.md#simultaneous-alternatives) | Marginal Haar laws and the lattice restriction of the competing states. |
| support | [MP05](../audits/literature/MP05/readme.md#yin) | General conductance comparison for the rate on an infinite graph. |
| review | [R866](../audits/reviews/Yin_R_A0866_v1.md#finding) | Independent verification of the full statement, each fixed law in the indicated class, the quantitative regular bound, lack of a uniform assertion over competitors and the two polynomial versions. |
