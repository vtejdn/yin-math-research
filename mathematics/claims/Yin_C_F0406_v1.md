---
author: Yin
---

# Brown limits in probability for Wigner matrix polynomials with two real directions at one site

<a id="statement"></a>
## Removing all but a fixed number of singular values

Use the [independent arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and assume for each color
\[
                N^{-1}\sum_{a=1}^N\log(1+|W_{j,aa}^{(N)}|)
                          \longrightarrow0\quad\text{in probability}.    \tag{1}
\]
This implies (D-trunc) by domination of the truncated averages and their boundedness.
Use the [R1 notation and realization](Yin_C_F0394_v4.md#statement)
\[
   R=D-CQ^{-1}B,\qquad L_w=\begin{pmatrix}D-wI&C\\B&Q\end{pmatrix},
            \qquad T_N=R(W^{(N)}),\qquad T=R(s),
\]
with \(Q\) invertible on every finite Hermitian tuple.
This includes every fixed matrix polynomial.
Write \(b\) for the size of \(L_w\) in channels.
Use increasing singular order, \(J^-(Y)=\sum_i\log^-s_i(Y)\), and take the [monic diagonal blocks](Yin_C_F0394_v4.md#compression) of \(L_w(0)^{-1}L_w\) for almost every \(w\).
For a block of size \(q\) write
\[
                  M=I+\sum_j B_j(w)\otimes W_j^{(N)} .
\]
All coefficients in a block are deterministic functions of \(w\).

For any fixed \(H>0\), finite disk \(D_\rho=\{|w|<\rho\}\) and fixed Borel set \(E\) in the disk with a fixed block pattern, each such block satisfies
\[
       \frac1N\sum_{q<i\le\lceil H\log N\rceil}\log^-s_i(M)
                       \longrightarrow0                                  \tag{2}
\]
in probability over the inputs and an independent uniform level in \(E\) when it has positive area.
The integral over \(E\) tends to zero in probability on each of the compact coefficient sets described below.
In particular the general R1 criterion in probability for the output can use a **constant** number of singular values.
More precisely, writing \(\mu_N,\mu\) for the empirical and Brown probabilities of \(T_N,T\) with normalized traces, the following are equivalent.

1. \(\mu_N\Rightarrow\mu\) in probability.
2. \(U_{\mu_N}\rightarrow U_\mu\) in probability in every finite \(L^p(D_\rho)\), \(p\ge1\), where \(U_\nu(w)=\int\log|y-w|\,d\nu(y)\).
3. For \(K_b=b(2b+2)2^b\) and every such disk,
\[
     \int_{D_\rho}\frac1N\sum_{i=1}^{K_b}\log^-s_i(T_N-wI)\,d^2w
                                \longrightarrow0
                                  \quad\text{in probability}.             \tag{3}
\]
Use only large sizes for the fixed initial indices.
No covariance restriction is imposed in these statements.

<a id="star"></a>
## A single site suffices

Assume in addition that one can choose a deterministic site \(a_N\) in each dimension such that for each color of the realization, at all but \(o(N)\) of the other sites \(i\),
\[
 \begin{split}
   N\mathbb E|W_{j,a_N i}^{(N)}|^2
         \mathbf1_{\{|W_{j,a_N i}^{(N)}|>\eta_N\}}&=o(1),\\
                      N|\mathbb E[(W_{j,a_N i}^{(N)})^2]|&\le1-c           \tag{4}
 \end{split}
\]
uniformly, for some \(\eta_N\downarrow0\) and fixed \(c>0\).
We may increase \(\eta_N\) to be at least \(N^{-1/4}\).
All the laws may be atomic.
For instance, (4) follows from (L-off) if the second inequality holds outside \(o(N^2)\) edges in each color.
It also allows one row of independent uniform fourth roots of unity divided by \(\sqrt N\) with all remaining strict upper entries on real lines.

Then **all three assertions hold**, and the mean empirical measures converge weakly.
For a given R1 realization one can restrict the second inequality of (4) to a subset of colors whose block coefficients have trivial common kernel on both sides in every nonconstant block for almost every \(w\).
The subset can be chosen separately for each block among colors meeting this inequality.
In fact (2) now holds starting at \(i=1\) for each block.

Under the additional assumption of bounded average raw diagonal second moments for every color, every positive finite power of the norm difference in assertion 2 tends to zero in expectation.
For a growth bound \(\|R(X)\|\le C(1+\max_j\|X_j\|)^k\) on finite Hermitian tuples, \(k>0\), continuous tests of growth \(O(1+|y|^r)\) converge in mean absolute error for \(0<kr\le2\).
One may use the degree for a nonconstant polynomial.
These expectation upgrades require only assertion 1 in place of (4).

For a general affine realization with \(Q(s)\) injective, assume the diagonal moment condition and (4) for all its colors.
Then at
\[
                         R_t=D-C(Q^*Q+tI)^{-1}Q^*B
\]
there is a deterministic integer sequence \(J(N)\uparrow\infty\) such that for every deterministic integer sequence \(j(N)\rightarrow\infty\) with \(1\le j(N)\le J(N)\), \(t=1/j(N)\) gives the weak and local potential limits in probability and the potential expectation conclusions above with target the Brown measure of the affiliated \(R(s)\).
All continuous tests of growth \(O((1+\log^+|y|)^r)\), \(0<r<\infty\), converge in mean absolute error.
These statements neither require nor guarantee exact finite invertibility of this general denominator.

<a id="prefix"></a>
## Principal submatrices and the random level

We work along subsequences on which (1) holds almost surely.
Every subsequence has a further such subsequence, sufficient for conclusions in probability.
The pathwise arguments for R1 then apply on those sizes.
If full sequences are needed, fill omitted sizes with centered normalized signs and zero diagonals.
Take \(w\) uniform on a positive-area Borel set \(E\) as in the [compact exhaustion](Yin_C_F0394_v4.md#compression), independent of all the data.
We can impose fixed lower bounds on the two joint singular margins of any designated subset of colors by further countable exhaustion.
All probability conclusions about random levels then follow on arbitrary Borel parts of the disk by discarding arbitrarily small area.
Constant identity blocks require no estimates.

In any deterministic site order use the prefixes of size \(n=N-u\) for each of a bounded number of fixed integers \(u\ge0\).
The data may be permuted by simultaneous conjugation without changing any full-size singular value.
For each prefix normalize its inputs by multiplying by \(\sqrt{N/n}\) and the coefficients by \(\sqrt{n/N}\).
This preserves the matrix \(M\) on the prefix and gives exactly the [array model](../tasks/Yin_T_F0013_v2.md#input-model) of size \(n\) under the same conditions.
Indeed at any fixed cutoff the new off-diagonal average is bounded by a factor tending to one times the full average at half that cutoff, and the diagonal bound follows by comparison.
The compact families of strict monic coefficients may be enlarged by scalings in \([1/2,1]\).
All compression estimates using the characteristic polynomial are taken with the **original** scaling, on physical subspaces of \(\mathbb C^N\) contained in the prefix.
Write \(M\) also for the prefix block.

For almost every path,
\[
 \begin{split}
   \sup_{N\ {\rm large}}\|J^-(M)/n\|_{L^2(E)}&<\infty,\qquad
                         \sup_{w\in E}\log^+\|M\|=o(n),\\
   \lim_{\theta\downarrow0}\limsup_N\,
     \sup_{\dim V\le4\theta n}\int_E J^-(M_V)/n\,d^2w&=0,               \tag{5}
 \end{split}
\]
where \(V\) is independent of the level in the sense that it is chosen once from the physical data for all \(w\).
The first two claims follow from (6) and (8) of the [R1 bounds](Yin_C_F0394_v4.md#compression) using the full prefix as physical space, the last from (8) on smaller spaces.
The norm of every individual diagonal block at a newly added site also has log positive part \(o(n)\), uniformly on \(E\), by (1).
The bounds in (5) imply that \(J^-(M)/n\) is tight in joint probability and that for the common compression \(U\) from [the strict block estimate](Yin_C_F0399_v1.md#statement),
\[
        \lim_{\theta\downarrow0}\limsup_N
               \mathbb P\{s_1(M_U)<e^{-a n}\}=0\qquad(a>0),           \tag{6}
\]
with the empty minimum interpreted as infinity.
Indeed apply Markov in the level, truncating the resulting bounds at one, then reverse Fatou and bounded convergence along a countable sequence of fractions.
The same holds with \(J^-(M_U)>an\) as the event.

<a id="trim"></a>
## Short lists for a strict block

Let \(L=100(b+1)^2\), \(h_n=\lceil H\log N\rceil\), \(x_j=\log^-s_j(M)\).
We prove on each prefix
\[
                     n^{-1}\sum_{L\le j\le h_n}x_j
                                     \longrightarrow0
                               \quad\text{in probability}.              \tag{7}
\]
Follow the [short-list proof](Yin_C_F0401_v1.md#proof), replacing the tests by those for \(q\) channels.
Write \(k_Y(t)=\#\{s_i(Y)\le e^{-t}\}\).
Fix small \(\theta>0\).
On the common input and rectangular events used for [visibility](Yin_C_F0399_v1.md#visibility), consider
\[
              k_M(t)\ge j,\qquad 4k_{M_U}(\alpha t)<j,\qquad
                       L\le j\le h_n,\qquad t\ge \epsilon n/(2 j^2)     \tag{8}
\]
with fixed \(\epsilon>0\).
The constant \(\alpha\) there is independent of \(\theta\).
For all large sizes \(t\) exceeds its threshold for every subspace of dimension at least \(j/2\).
Thus (8) forces the channel visibility alternative there on each such subspace of either low singular space.

In the [principal-site deletion](Yin_C_F0399_v1.md#deletion) use lists of length \(d=\lfloor j/(4q)\rfloor\).
Restricting on the left through the previous sites costs at most \(qd\) dimensions and on the right through the current site with the extra projection costs at most \(qd+q^2\le j/2\).
Thus the same proof supplies at least \((\beta n/2)^d\) lists passing (11) and (13) there at each step.
Given the current principal matrix, those two tests have probability tending to zero uniformly on the indicated levels and tuples by the [exterior product estimate](Yin_C_F0399_v1.md#exterior).
Indeed that estimate permits any fixed positive probability tolerance and the radius divided by \(b_t^q\) tends uniformly to zero.
Here \(\beta\) is fixed once \(\theta\) is fixed.
Restoring in reverse order and dividing expected counts by the required count, we obtain probability at most \(p_n^d\), \(p_n\to0\), for (8) on the stated events at each deterministic \(t\) after integrating in the independent level.
The exponentially small input and rectangular failures can be discarded once.

On \(J^-(M)\le Bn\), if \(x_j>\epsilon n/j^2\), the largest dyadic \(t\le x_j\) lies between \(\epsilon n/(2j^2)\) and \(Bn/j\).
The sum of probabilities just obtained over all such possibilities is bounded by
\[
             C_{B,\epsilon}\sum_{j=L}^{h_n}(1+\log j)
                              p_n^{\lfloor j/(4q)\rfloor}=o(1).
\]
Off these failures \(x_j\) is at most \(2/\alpha\) times the \(\lceil j/4\rceil\)-th largest negative log of the compression.
For the other indices use the bound \(\epsilon n/j^2\).
The normalized sum in (7) is at most \(O(\epsilon)+(8/\alpha)J^-(M_U)/n\).
Use (5) and (6), then let \(B\) tend to infinity and \(\epsilon\) to zero.
This proves (7).

<a id="selection"></a>
## Conditioning before one restoration

Call a site good if its entries satisfy the first line of (4) for all colors off \(o(N)\) sites with common bounds.
We can select \(N-o(N)\) good sites by (L-off).
Indeed choose \(\eta_N\downarrow0\) so slowly that each average at \(\eta_N\) tends to zero.
Markov first over entries and then over rows gives the two uniform bounds tending to zero for the tail expectations and for the exceptional row fractions.
The same argument on the exceptional pairs in the second line proves the assertion about \(o(N^2)\) exceptions following (4).
For a designated site as in (4) enlarge the common cutoff if needed.
On adding a good site to a prefix of size \(n=N-O(1)\), its old edges scaled as above satisfy (4) of the [one-site estimate](Yin_C_F0405_v1.md#statement), taking a larger cutoff if necessary.
Conjugation from the deterministic permutation preserves these conditions and the modulus of the pseudovariance.

For a sequence \(Y\) of prefix matrices use the property
\[
             \mathcal P_i(Y):\qquad
                         n^{-1}\log^-s_i(Y)\longrightarrow0
                                     \quad\text{in probability}.
\]
For consecutive prefixes \(M,\widehat M\) with a good new site, we claim
\[
    \mathcal P_{i+q}(M)\ \Longrightarrow\ \mathcal P_i(\widehat M)
        \quad\begin{cases}
           i\ge q+1 &\text{always},\\
           i\ge1   &\text{under the second line of (4) at this site
                             on the designated colors}.
             \end{cases}                                               \tag{9}
\]
Here \(i\) is any fixed positive integer.
The probability includes \(w\).

Suppose the implication fails, so on a subsequence for some \(a',p>0\), the probability of \(s_i(\widehat M)\le e^{-a'n}\) is at least \(p\).
Freeze \(M,w\) and the diagonal of the new site.
The conditional probability is at least \(p/2\) on a set of probability at least \(p/2\), and the edges to be added still have their independent laws.
We show that we may choose a deterministic sequence of these frozen data for which the [joint spread hypotheses](Yin_C_F0405_v1.md#statement) in (2) there hold, as well as the two norm bounds and \(n^{-1}\log^-s_{i+q}(M)\to0\).

Enumerate the tests \(d\ge1,\ r\ge0,\ a,\tau>0\) with rational tolerances \(a,\tau\).
For test number \(l\) choose a fixed sufficiently small \(\theta_l\) so that the limsup probability of failing either norm or compressed lower bound in (1) of [joint spread](Yin_C_F0404_v1.md#statement) is below \(p2^{-l-5}\), by (5) and (6).
The failure of its conditional implication for a fixed \(w\) has exponentially small probability, uniformly on \(E\).
Integration thus gives a fixed \(\beta_l>0\) for which test \(l\), covering both adjoints, fails with probability at most \(p2^{-l-4}\) eventually.
Every finite initial list consequently costs less than \(p/8\) in probability for large enough \(n\).
Impose also bounds \(1/j\) on the two log positive norms divided by \(n\) and on \(n^{-1}\log^-s_{i+q}(M)\) when imposing the first \(j\) tests.
Their failure probability tends to zero at each fixed \(j\).
Choosing \(j\) increasing sufficiently slowly gives the desired deterministic sequence, always with conditional probability at least \(p/2\).
Smaller positive rational \(a,\tau\) suffice for each real pair by both threshold directions in the spread implication.

Pass to a further subsequence on which \(n^{-1}\log^-s_l(M)\) has a limit in \([0,\infty]\) for every \(1\le l\le i+q\).
There are \(k<i+q\) strictly positive limits.
Thus (1) of the one-site estimate holds for some \(a_0>0\), also if \(k=0\).
The coefficient bounds come from the compact sets.
When \(k\ge q\) the estimate gives \(s_{1+k-q}(\widehat M)>e^{-a'n}\) with conditional probability tending to one, contradicting \(1+k-q\le i\) and our choice.
For \(k<q\) in the second case of (9) it gives the contradiction at \(s_1\).

For \(k<q\) in the first case of (9), at most \(q-k\) exceptional singular directions remain after the restoration.
For \(k=0\) this follows at once by [eliminating the old block](Yin_C_F0405_v1.md#reduction).
For \(1\le k<q\), use the first \(k\) new coordinates and the \(k\) old exceptional coordinates in (7) of that proof.
With \(P:\mathbb C^q\to\mathbb C^k\) the coordinate projection, the off-diagonal blocks of this minor are \(W^*C P^*,P RY\), in the notation there.
The [disjoint basis argument](Yin_C_F0405_v1.md#linear) gives \(k\) disjoint choices each realizing \(P^*\) for \(RY\), and separately \(P\) for \(W^* C\), using \(qk\) sites per basis with coefficients bounded by \(e^{O(an)}\) at an arbitrarily small fixed \(a>0\).
The mixed coefficient is \(k!\) in each determinant after substitution.
Counting extensions of an ordered \(k\)-tuple to a list of \(qk^2\) sites costs at most \(O(n^{qk^2-k})\), so a fixed positive fraction of the tuples gives a coefficient of size at least \(e^{-C a n}\) in each respective determinant.
The [single orientation test](Yin_C_F0405_v1.md#signs) at degree \(k\) gives both determinant lower bounds \(e^{-(C+1)a n}\) with probability tending to one, with no covariance assumption.
The determinant of the \(2k\)-square minor is their signed product up to \(e^{-a_0 n+o(n)}\) on the same norm events as in the elimination proof.
Choosing \(2(C+1)a<\min(a',a_0)/2\) and using the subexponential bounds on the remaining norms and shears gives \(2k\) controlled directions out of \(k+q\).
In particular \(s_{q-k+1}(\widehat M)>e^{-a'n}\) with probability tending to one.
This contradicts the chosen lower probability for \(i\ge q+1\) and proves (9).

Arrange \(L+1\) good sites last, ending with the designated site if present.
From (7), \(\mathcal P_L\) holds at every one of these prefixes and immediately before them.
Iterate the first implication of (9) starting sufficiently far back to reach \(\mathcal P_{q+1}\) at the full size and at the penultimate prefix.
Indeed starting with \(i=q+1\) at either target, add \(q\) to the index at each backward step until the index is at least \(L\).
Only \(L\) steps can be needed, and \(\mathcal P_L\) implies the property at every larger index.
In the presence of (4), a final application of the second implication with \(i=1\) gives \(\mathcal P_1\) at the full size.
Together with (7) these statements prove (2) with the respective initial indices.
The normalized sums are bounded by \(J^-(M)/n\).
For any fixed tolerance the area where they exceed the tolerance tends to zero in probability by integration and Markov.
Cauchy--Schwarz and the tight \(L^2\) bound (5) yield the asserted integrated convergence on \(E\).

<a id="limits"></a>
## Passing to the output

Use (10) of the [triangular inverse estimate](Yin_C_F0394_v4.md#transfer) with \(B_*=(2b+2)2^b\).
For indices beyond \(K_b=bB_*\) through the logarithmic cutoff there, sum the block bounds starting at \(i=b+1\).
For every nonconstant diagonal inverse this costs \(o(N)\) after integration on \(E\), in probability by (2) with fixed sufficiently large \(H\).
The positive logs of affine upper blocks have the same bound by (6) of [the input comparison](Yin_C_F0394_v4.md#proof).
Under (4) the summation may start at \(i=1\), giving the whole required initial list.
Discarding small area outside the compact sets costs arbitrarily little in probability by (7) of [the disk estimate](Yin_C_F0394_v4.md#compression) for the output itself.

The almost-sure equivalence there for the logarithmic list applies to probability limits by subsequence extraction.
In detail, from any subsequence take a further one with (1) almost surely for which the given convergence and the just-proved integrated errors hold almost surely, using integer disks and integer norm exponents when required.
The singular convergence, tail estimates and [two directions of the logarithmic criterion](Yin_C_F0394_v4.md#limits) on this subsequence give the other conclusions almost surely, and hence the original assertions in probability.
Bounded continuous tests then give mean weak convergence.
Under the diagonal moment condition the same [positive-tail argument](Yin_C_F0394_v4.md#limits) bounds the expected tails of the \(2/k\) powers and every moment of the positive log integral.
Only the weak convergence step there is changed to convergence in probability, sufficient by bounded truncation and uniform integrability for the stated expectation conclusions.

For \(Q(s)\) injective apply the [Tikhonov realization and free limits](Yin_C_F0394_v3.md#tikhonov) to \(R_t\).
At each fixed \(t=1/j\) the denominator is in R1 and (4) applies.
Use the finite list there of weak distances, integer local norm errors with their first \(j\) powers, and absolute errors in the first \(j\) positive log moments, relative to the matching free target.
Choose increasing sizes \(N_j\) beyond which all their expectations are at most \(1/j\).
The weak distance can be bounded by one.
Take \(J(N)=\max\{j:N_j\le N\}\) at large sizes.
For each allowed deterministic choice the free limits, the triangle inequality and higher integer powers give the local norm conclusions.
The weak distance tends to zero in probability, and higher log powers bound the tails needed for convergence of the stated tests in mean absolute error by truncation.
No summability of probabilities is used in this selection.

## Current assessment

[Selected decision](#decision-one-site-reviewed)

## Assessment history

### Decision one-site-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T14:57 |
| status | open |
| reason | Short lists allow a bounded number of restorations. After reaching the channel count, two real directions at one final site permit the full last determinant test. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fixed list](#statement) | General block bound and output equivalences in probability. |
| statement | [One site](#star) | Covariance hypothesis, R1 conclusions, expectation upgrades and slow regularization for injective free denominators. |
| argument | [Prefixes](#prefix) | Complete proof from the level and normalization through the expectation modes. |
| support | [Lists](#trim) | Short lists, cost of channel constraints and integrated compression. |
| support | [Conditioning](#selection) | Existence of a deterministic tested sequence, both forms of (9), partial off-diagonal minor and induction. |
| support | [Output](#limits) | Inverse comparison, probability criterion, moments and slow scales. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and Lindeberg hypotheses. |
| dependency | [R1](Yin_C_F0394_v4.md#statement) | Operator model and logarithmic list criterion. |
| dependency | [Input comparison](Yin_C_F0394_v4.md#proof) | Upper log tails and singular convergence. |
| dependency | [Disk estimate](Yin_C_F0394_v4.md#compression) | Composition flags, compact sets, positive and negative log bounds, uniformity over physical subspaces. |
| dependency | [Triangular paths](Yin_C_F0394_v4.md#transfer) | Singular comparison by groups and constants. |
| dependency | [Output limits](Yin_C_F0394_v4.md#limits) | Equivalence on subsequences and expected upper tails under the diagonal moment condition. |
| dependency | [Tikhonov formula](Yin_C_F0394_v3.md#tikhonov) | Universally defined realization, free continuity and the finite error lists. |
| dependency | [Compression](Yin_C_F0399_v1.md#statement) | Common input space and compact parameters. |
| dependency | [Visibility](Yin_C_F0399_v1.md#visibility) | Uniform subspace alternatives on both sides of a block. |
| dependency | [Exterior product](Yin_C_F0399_v1.md#exterior) | Any fixed conditional probability tolerance. |
| dependency | [Principal deletion](Yin_C_F0399_v1.md#deletion) | Conditional projection tests and counting. |
| dependency | [Short lists](Yin_C_F0401_v1.md#proof) | Dyadic integration and removal of the global cutoff. |
| dependency | [Forced solutions](Yin_C_F0404_v1.md#statement) | Joint spread for the deterministic selection at all countably many tests. |
| dependency | [Restoration](Yin_C_F0405_v1.md#statement) | Both rank regimes, residual assumptions and paired variables. |
| dependency | [Sign test](Yin_C_F0405_v1.md#signs) | Partial minor, degree \(k\) in a single orientation. |
| dependency | [Bases](Yin_C_F0405_v1.md#linear) | Disjoint basis choices and positive fractions. |
| dependency | [Elimination](Yin_C_F0405_v1.md#reduction) | Transfer of the partial minor through the shears. |

### Decision one-site-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T15:03 |
| status | proved |
| reason | One good site with two real directions handles the remaining channels after the short lists and boundedly many ordinary restorations. The reviewed selection uses integer regularization indices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fixed list](#statement) | General block bound and output equivalences in probability. |
| statement | [One site](#star) | Covariance hypothesis, R1 conclusions, expectation upgrades and slow regularization for injective free denominators. |
| argument | [Prefixes](#prefix) | Complete proof from the level and normalization through the expectation modes. |
| support | [Lists](#trim) | Short lists, cost of channel constraints and integrated compression. |
| support | [Conditioning](#selection) | Existence of a deterministic tested sequence, both forms of (9), partial off-diagonal minor and induction. |
| support | [Output](#limits) | Inverse comparison, probability criterion, moments and slow scales. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence and Lindeberg hypotheses. |
| dependency | [R1](Yin_C_F0394_v4.md#statement) | Operator model and logarithmic list criterion. |
| dependency | [Input comparison](Yin_C_F0394_v4.md#proof) | Upper log tails and singular convergence. |
| dependency | [Disk estimate](Yin_C_F0394_v4.md#compression) | Composition flags, compact sets, positive and negative log bounds, uniformity over physical subspaces. |
| dependency | [Triangular paths](Yin_C_F0394_v4.md#transfer) | Singular comparison by groups and constants. |
| dependency | [Output limits](Yin_C_F0394_v4.md#limits) | Equivalence on subsequences and expected upper tails under the diagonal moment condition. |
| dependency | [Tikhonov formula](Yin_C_F0394_v3.md#tikhonov) | Universally defined realization, free continuity and the finite error lists. |
| dependency | [Compression](Yin_C_F0399_v1.md#statement) | Common input space and compact parameters. |
| dependency | [Visibility](Yin_C_F0399_v1.md#visibility) | Uniform subspace alternatives on both sides of a block. |
| dependency | [Exterior product](Yin_C_F0399_v1.md#exterior) | Any fixed conditional probability tolerance. |
| dependency | [Principal deletion](Yin_C_F0399_v1.md#deletion) | Conditional projection tests and counting. |
| dependency | [Short lists](Yin_C_F0401_v1.md#proof) | Dyadic integration and removal of the global cutoff. |
| dependency | [Forced solutions](Yin_C_F0404_v1.md#statement) | Joint spread for the deterministic selection at all countably many tests. |
| dependency | [Restoration](Yin_C_F0405_v1.md#statement) | Both rank regimes, residual assumptions and paired variables. |
| dependency | [Sign test](Yin_C_F0405_v1.md#signs) | Partial minor, degree \(k\) in a single orientation. |
| dependency | [Bases](Yin_C_F0405_v1.md#linear) | Disjoint basis choices and positive fractions. |
| dependency | [Elimination](Yin_C_F0405_v1.md#reduction) | Transfer of the partial minor through the shears. |
| review | [Independent review](../audits/reviews/Yin_R_F0410_v1.md#finding) | Full probability criterion, partial minors, covariance condition, expectation modes and deterministic integer scales. |
