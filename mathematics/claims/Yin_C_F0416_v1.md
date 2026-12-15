---
author: Yin
---

# Negative singular logarithms after eliminating a small principal block with unrestricted entries

<a id="statement"></a>
## Preserving independent edges outside the eliminated block

Use \(g\) zero-diagonal [independent Hermitian Wigner arrays](../tasks/Yin_T_F0013_v2.md#input-model) \(X_j\) satisfying (L-off).
Use a fixed compact family of irreducible \(q\)-square tuples \(B_j\) excluding the zero tuple, with \(g,q\) fixed.
Allow auxiliary data independent of the \(X_j\), including the tuple, a set \(T_*\) of \(o(n)\) sites in probability and a site diagonal \(D=\operatorname{diag}_i D_i\) with
\[
              \max_{i\notin T_*}\|D_i\|\le C,\qquad
                 n^{-1}\sum_{i\notin T_*}\|D_i\|^2\to0
                                            \quad\text{in probability}. \tag{1}
\]
Use site order.
There are a deterministic set \(A\) of \(o(n)\) sites and a random set \(T\supset T_*\) of \(o(n)\) sites in probability, chosen using only \(T_*\), its size distribution, the entry laws and the edges touching \(A\), with the following properties.
One may use the same sets for a fixed finite collection of channel dimensions, coefficient families and diagonal terms with the same \(T_*\).
In particular the construction uses no spectral parameter if \(T_*\) is independent of that parameter and the auxiliary bounds are common.

Write \(O=T^c\).
Allow \(I=O\) or delete from \(O\setminus A\) at most a fixed number of sites, with the choice made after revealing the auxiliary data and all edges touching \(A\cup T\), possibly using additional independent randomness.
On \(I\) consider
\[
           L=1+D_{I,I}+\sum_j B_j\otimes (X_j)_{I,I}-K .                 \tag{2}
\]
The square matrix \(K\) is determined by the same revealed data.
No norm bound is imposed on \(K\).
Require both its range and the range of \(K^*\) to lie in
\[
             \mathbb C^q\otimes\sum_j\operatorname{ran}(X_j)_{I,T}.
                                                                         \tag{3}
\]
For instance the Schur complement of the full monic pencil in (2) without \(K\), eliminating an invertible block on \(T\) and restricting to \(I\), has exactly this form.
The hypotheses on revealed quantities may be imposed outside events of probability tending to zero.

Write \(x_j=\log^-s_j(L)\) in decreasing order of the losses, allowing infinity.
Set \(l_q=100(q+1)^2\) for \(q>1\) and \(l_1=2\).
For every \(\epsilon>0\)
\[
          \lim_{H\to\infty}\limsup_n
                 \mathbb P\left\{\frac1n\sum_{j\ge l_q}(x_j-H)^+
                                                >\epsilon\right\}=0.   \tag{4}
\]
All sums stop at the dimension in use.
In particular the normalized sum over indices from \(l_q\) to any deterministic \(o(n)\) tends to zero in probability.

For later use, the construction has a spread consequence independent of any lower bound on singular values.
For every \(a,b>0\) there exists \(\beta>0\) such that with probability tending to one, every unit \(y\) with \(\|Ly\|\le e^{-an}\) has for **each** unit \(u\in\mathbb C^q\) at least \(\beta n\) sites in \(I\setminus A\) satisfying
\[
                      \max_j |\langle B_j^*u,y_i\rangle|
                                                  \ge e^{-bn}.          \tag{5}
\]
The same holds for \(L^*\) with coefficients \(B_j^*\).
Conjugation supplies the corresponding transpose test.
In fact for fixed \(d,r\), with probability tending to one, for **every** set \(J_1\subset I\setminus A\) of at most \(r\) sites and isometry \(Z\) of width \(d\) satisfying \(\|\pi_{I\setminus J_1}L Z\|\le e^{-an}\), each unit Hilbert--Schmidt functional on the site blocks \(Z_i\) has modulus at least \(e^{-bn}\) on at least \(\beta n\) sites of \(I\setminus A\), for a possibly smaller \(\beta>0\).
Again the adjoint is allowed.
These spread statements and the [recurrence](#visibility) below hold simultaneously in the allowed matrices \(K\) even without their measurability restriction, because they only use (3).

<a id="choice"></a>
## Two ranges of the exterior estimate

We first describe the construction at fixed small fractions.
Let \(A\) be the first \(\lfloor\eta n\rfloor\) sites for \(0<\eta<1/2\).
Take a sufficiently small \(0<\theta<\eta/100\) and put \(m=\lfloor\theta n\rfloor\).
On \(|T_*|\le m/2\) start at \(T_*\).
The [common exterior inequality](Yin_C_F0399_v1.md#proof), equation (2) there, has the following version with the output restricted to \(A\).
With probability tending to one we can enlarge \(T_*\) to \(T\) of size at most \(2m\) such that for all \(n\)-row matrices \(Y_j\) of common width, \(J\subset T^c\), \(1\le l\le m,\ l\le |J|\le4l\), and \(F=T\cup J\),
\[
          \sum_j\|\pi_{F^c}Y_j\|_{\rm HS}^2+
          \left\|\pi_{A\setminus F}\sum_j X_jY_j\right\|_{\rm HS}^2
                                                    \ge c_\eta l v^2.   \tag{6}
\]
Here \(v\) is the \(l\)-th largest stacked row norm on \(J\), namely the norm across colors and columns.
The constant \(c_\eta>0\) does not depend on \(\theta\).

We give the changes to the common exterior proof.
For each support \(F\) of size at most \(6m\), test scalar inputs supported there with stacked modulus at least \(1/2\) on at least \(m/10\) sites.
One color supplies modulus at least \(1/(2\sqrt g)\) at \(m/(10g)\) sites.
The independent rows now tested are those of \(A\setminus F\), at least \(\eta n/2\) for large \(n\).
Except for \(o(n)\) deterministic indices, the row estimate [equation (6) for a linear combination](Yin_C_F0398_v1.md#proof) gives small-ball probability at most \(1/20\) in a window of radius \(c_g\sqrt\theta\), taking \(c_g>0\) small enough.
Use the same spare thresholds as in the cited common exterior proof.
The copied-row comparison costs \(\exp(-c\eta n)\) per pattern when half of the tested rows are small.
The number of patterns for each support is at most \(\sum_{b\le 2g|F|}\binom{8n}{b}\), as in [the proof with both triangles](Yin_C_F0398_v1.md#spread).
Together with the support choices this costs \(\exp(O_g(\theta\log(1/\theta))n)\).
Thus at least \(\eta n/5\) tested rows have modulus above a fixed multiple of \(\sqrt\theta\) simultaneously, with probability tending to one, for \(\theta\) sufficiently small depending on \(\eta\).
This proof uses only the edges meeting \(A\).

For arbitrary inputs with these large coordinates in \(F\), exterior input squared norm at most \(c'_\eta m\) contributes leakage of modulus at most \(C_{\eta,g}\sqrt{c'_\eta\theta}\) except on \(\eta n/10\) rows, by [the clipped image estimate](Yin_C_F0399_v1.md#proof).
Thus for \(c'_\eta\) small enough the left side of (6) is at least \(c'_\eta m\) for such scalar inputs.
The Gaussian combination proof of the common exterior inequality now applies without change.
Indeed adjoin disjoint violating sets \(J\) until the first crossing of \(m\) added sites.
The total support has size at most \(6m\), with \(m/4\le\sum l\le5m\).
The combined witness using independent Gaussian columns, one per violation with \(v=1\), has at least \(m/10\) stacked moduli above \(1/2\) within that support with probability bounded below positively, by the exponential estimate in the cited proof.
Its expected exterior squared norm sum with the restricted output is at most \(5c_\eta m\), a contradiction for sufficiently small \(c_\eta\).
The occurrence of the clipped image estimate can use all data in verifying existence.
The inequality **itself** involves only edges meeting \(A\), so choose the first admissible \(T\) in a fixed order, using countable dense tests.
On failure, including an oversized initial set, use \(T=T_*\).

For \(m\le l\le m_0=\lfloor\theta_0 n\rfloor\) we also have (6) with \(A\) replaced by all sites and \(c_\eta\) replaced by an absolute \(c_*>0\) depending only on \(g\).
Here \(\theta_0>0\) is sufficiently small and fixed independently of \(\eta,\theta\).
This estimate holds with probability tending to one for **all** sets \(T\) of size at most \(2m\).
Indeed repeat the scalar test at size \(l\), with support at most \(6l\), threshold \(c_g\sqrt{l/n}\) and output on its full complement.
The concentration estimates are uniform over these \(l\) at fixed \(\theta>0\), by the good row estimate with at least \(l/(10g)\) coefficients of fixed size.
The pattern cost is at most \(\exp(O_g(\theta_0\log(1/\theta_0))n)\) against an exponential with fixed negative exponent, allowing the extra union over \(l\).
Use the clipped image estimate at a fixed fraction to allow arbitrary exterior input as before.
For a single violating matrix test use one Gaussian column common to all colors.
At least \(l\) sites have stacked expected squared modulus at least one after normalization, so the same Gaussian argument gives the scalar test on at least \(l/10\) sites with fixed positive probability.
This proves the second estimate.
It imposes no further condition on the choice procedure.


<a id="visibility"></a>
## Space visible to a new row

Let \(Z\) be an isometry of width \(d\) with \(\|\pi_{I\setminus J_1}L Z\|\le e^{-t}\).
Use decreasing site Hilbert--Schmidt norms \(u_i\) of \(Z\) on \(I\), all at most \(\sqrt q\), and put
\[
        f(l)=\sum_{i>l}u_i^2+d e^{-2t}.
\]
In (6) take the rows of \(Y_j\) on \(I\) to be flattened blocks \(B_j Z_i\), zero on \(O\setminus I\).
By (3) one can use arbitrary values on \(T\) to make their contribution to \(\sum_j X_jY_j\) on \(I\) exactly the flattening of \(-KZ\).
Thus the full output there is \(L Z-(1+D)Z\).
The stacked norms on \(I\) are uniformly comparable with the norms of \(Z_i\), since the joint kernel is trivial by irreducibility and the nonzero tuple hypothesis.
Use the largest \(l\) sites in \(I\) as the test set \(J\).
For \(l\le m\) the restricted output in (6) misses both \(O\setminus I\) and \(J_1\).
For \(m<l\le m_0\) include these two bounded sets in \(J\) and use the second estimate, which permits this enlargement.
We obtain
\[
           l u_l^2\le C_l f(l),\qquad f(l-1)\le(1+C_l/l)f(l),
 \quad C_l=\begin{cases} C_\eta&l\le m,\\ C_*&m<l\le m_0 .\end{cases}  \tag{7}
\]
Here \(C_\eta,C_*\ge1\) are fixed multiples of \(1+c_\eta^{-1},1+c_*^{-1}\) depending on the compact family and the diagonal bound.
This works also for \(L^*\), using \(K^*\).

Let \(\eta\downarrow0\) in a deterministic sequence, taking \(\theta=\theta(\eta)\) small enough that \(\theta(1+c_\eta^{-1})\to0\).
Use these choices in successive deterministic ranges of \(n\), moving sufficiently slowly to have both exterior estimates with probability tending to one, \(\mathbb P\{|T_*|>m/2\}\to0\), \(m\to\infty\) and \(C_\eta\log n=o(n)\).
The second exterior estimate works at any smaller fixed \(\theta_0>0\) as well.
This construction requires no data about the coefficient family or (1) since the fixed multipliers have no effect on these asymptotic requirements.

At \(l_0=\lfloor d/(2q)\rfloor\), \(f(l_0)\ge d/2\).
Iteration or monotonicity gives
\[
 f(m_0)\ge \frac d2
       \exp\{-C\log(eq n/d)-C'_\eta\log^+(4q m/d)\}.                   \tag{8}
\]
Indeed if \(l_0<h\), then \(\sum_{l=l_0+1}^h 1/l\le 1+\log(h/(l_0+1))\), bounded by a fixed multiple of \(\log(4qh/d)\).
Throughout, \(C'_\eta\) is a fixed multiple of \(C_\eta\), which may be increased.

Take \(J_1=\varnothing\).
With \(\gamma=1/(16(q+1))\) there are constants \(C,C'_\eta\) sufficiently large and \(\beta>0\) independent of \(n\) such that for
\[
      t\ge T_n(d)=C\log(eq n/d)+C'_\eta\log^+(4q m/d),                 \tag{9}
\]
every unit \(a_0\in\mathbb C^q\) satisfies
\[
           \#\{i\in I\setminus A:\max_j\|Z_i^*B_j^*a_0\|
                                    \ge e^{-\gamma t}\}\ge\beta n.    \tag{10}
\]
This holds simultaneously over all the indicated choices with probability tending to one.
To see this use the [rectangular test with arbitrary inputs on erased sites](Yin_C_F0411_v1.md#flat) at width one with \(\mathcal L=0\).
Take \(\theta_0\) much smaller than its allowed erasure fraction \(\delta\).
After removing the largest \(m_0\) sites the squared mass \(s^2\) is at least \(d e^{-\gamma t}/2\) by (8)–(9), with largest squared norm at most \(2C_*s^2/m_0\) by (7).
The [Gaussian vector argument](Yin_C_F0399_v1.md#visibility) applies on these sites.
Explicitly, if (10) fails, discard \(A\) and the detected sites, retaining at least \(3s^2/4\) for small \(\beta\).
For a top unit eigenvector \(e\) of \(\sum_j B_j^*a_0a_0^*B_j\) the sum of \(\|e^*Z_i\|^2\) there is at most \(C n e^{-2\gamma t}\), since the dual joint kernel is also trivial.
For a standard complex Gaussian \(g'\) in dimension \(d\), take \(y=Zg'\).
With fixed positive probability the retained squared mass exceeds \(s^2/4\) by the first two moments.
On some such realization the squared residual, sum of squared \(e\)-components and sum of fourth powers of retained site norms are respectively bounded by
\[
                C d e^{-2t},\qquad C n e^{-2\gamma t},\qquad
                                                    C s^4/m_0
\]
by expectation, the Gaussian fourth moment and Markov's inequality.
Discarding also sites of norm above \(H s/\sqrt n\) loses at most \(C n s^2/(m_0 H^2)\) squared mass at at most \(C n^2/(m_0 H^4)\) sites.
Choose \(H\) sufficiently large, keeping at least \(s^2/8\) squared mass and erasing in total at most \(\delta n\) sites including the complement of \(I\).

Divide the entire vector, extended by zero beyond \(I\), by its final retained norm.
On retained sites the cap is \(3H/\sqrt n\), and the diagonal in (1) contributes \(o(1)\) to the residual in probability, uniformly at this cap.
The term from \(-K\) is represented by arbitrary inputs on \(T\), as in (7).
The remaining residual is at most \(C e^{-t+\gamma t/2}\) and the squared mass along \(e\) is at most \(C (n/d)e^{-\gamma t}\).
Both are below the fixed tolerance of the rectangular test by the choice of \(C\) in (9), a contradiction.
This proves (10), hence also (5) by taking \(d=1\) and \(t=\min(a,b)n/2\).

<a id="joint"></a>
## Fixed numbers of columns and sources

For the stronger assertion after (5) take \(d,r\) fixed and use the rectangular test at width \(d\), shrinking \(\theta_0\) if necessary.
Apply (8) to every unit vector in the range of \(Z\) with \(t=an\).
For \(h=\lfloor m_0/2\rfloor\) and any \(H\subset I\setminus J_1\) of size \(h\), \(R=\sum_{i\in I\setminus(H\cup J_1)}Z_i^*Z_i\) has minimum eigenvalue at least \(e^{-o(n)}\), since at most \(m_0\) sites are removed.
Choose \(H\) minimizing \(\det R\), and set \(Y=Z R^{-1/2}\).
Its norm is \(e^{o(n)}\), the residual off \(J_1\) is at most \(e^{-an+o(n)}\), and the retained Gram matrix is the identity.
Apply the second form of (6) to \(Y\) as in (7) at \(l=h\), with test set \(H\cup J_1\cup(O\setminus I)\).
The exterior squared norms sum to \(O(d)\), so some \(j\in H\) has \(\|Y_j\|_{\rm HS}^2\le C d/h\), writing \(Y_i\) now for site blocks.
For any retained \(i\), swapping these sites gives
\[
               1\le\det(1-Y_i^*Y_i+Y_j^*Y_j)
                  \le \exp(\|Y_j\|_{\rm HS}^2-\|Y_i\|_{\rm HS}^2)
\]
by the minimum, as in [the whitening argument](Yin_C_F0411_v1.md#spread).
This gives a fixed cap times \(1/\sqrt n\).
Apply the rectangular test with erasures \(I^c\cup H\cup J_1\) and inputs on \(T\) representing \(-KY\), absorbing (1) by the cap.
Each unit functional thus has fixed positive squared mass on the retained blocks of \(Y\), hence modulus at least a fixed multiple of \(1/\sqrt n\) at a positive fraction of the sites there.
Removing \(A\) and passing back by \(R^{1/2}\) gives the stated assertion.

<a id="deletion"></a>
## Reverse restoration with frozen row terms

Reveal the specified data, including \(I,K\).
The edges within \(I\setminus A\) keep their original independent laws.
Indeed the choice of \(T\) uses only the initial data and edges touching \(A\), after which we reveal edges touching \(T\).
Fix an index \(k\ge l_q\) and take a level
\[
                    t\ge T_n(k/2)+C_0,                               \tag{11}
\]
using (9) also at nonintegral arguments.
Assume \(x_k>t\) on the simultaneous events above.
Following [the principal deletion argument](Yin_C_F0399_v1.md#deletion), take the left and right singular spaces below \(e^{-t}\) in the **original** matrix (2).
Choose a list of length \(h_k=\lfloor k/(4q)\rfloor\) for \(q>1\), or \(h_k=\lfloor k/2\rfloor\) for \(q=1\).
At each step require a unit vector in the left space vanishing on previous sites and having current site norm at least \(c e^{-\gamma t}\).
The vanishing conditions cost at most \(q(h_k-1)\) dimensions.
By (10) for the adjoint and the coefficient norm bound, at least \(\beta n/2\) choices of current site \(i\in I\setminus A\) meet this condition and are good for [linear concentration](Yin_C_F0398_v1.md#proof), for all sufficiently large \(n\).
Only \(o(n)\) deterministic sites are bad and previous sites cannot be detected.

Write \(P\) for the sites remaining in \(I\) after this step, \(Q\) for the right singular projection of \(L_{P,P}\) up to \(e^{-t/2}\).
Applying the left vector to columns in \(P\), and then restricting to the range of \(Q\), gives
\[
                    s_{\min}(Q L_{i,P}^*)\le C e^{-t/2+\gamma t}.      \tag{12}
\]
Here the minimum is on the entire \(q\)-dimensional domain.
Indeed the earlier sites contribute nothing and the principal term has norm at most \(e^{-t/2}\).
Write \(Q L_{i,P}^*=G+T_0\) where \(G\) is the frozen term including \(-K\) and the edges into \(A\), and \(T_0\) uses the independent edges into \(P\setminus A\).
For \(q>1\) set \(Q'=Q-\pi_{\operatorname{ran}G}\), an orthogonal projection.
For \(q=1\) use \(Q'=Q\).

For \(q>1\) take any subspace \(F\subset\operatorname{ran}Q'\) of dimension at most \(q^2\).
For \(q=1\) use only \(F=0\).
Restrict the original right low space to vectors vanishing on all sites selected through the current step and orthogonal on \(P\) to \(F\) and, for \(q>1\), to \(\operatorname{ran}G\).
The total cost is at most \(q h_k+q^2+q\le k/2\) for \(q>1\), and \(h_k\le k/2\) otherwise.
These vectors, restricted to \(P\), are within \(e^{-t/2}\) of their \(Q\)-projections for unit norm, by their residuals.
Their projections still meet the orthogonality requirements.
Thus (10) gives for every unit \(a_0\) at least \(\beta n\) sites \(l\in P\setminus A\) with
\[
          \max_j\|\pi_{F^\perp}Q'(B_j^* a_0\otimes e_l)\|
                                           \ge e^{-\gamma t}/2.        \tag{13}
\]
Indeed test with the unit vector attaining the corresponding coordinate projection in (10) and absorb \(C e^{-t/2}\) by increasing \(C_0\).
This is a condition on the known projection \(Q'\) alone, simultaneously for the indicated \(F,a_0\).
As in the principal deletion proof the tests are measurable by finite-dimensional real quantifier elimination.

For each prescribed list reveal the sites in reverse, starting with the final principal matrix and revealing both directions of each new edge together.
At each step \(Q,G\) are known before revealing the current edges into \(P\setminus A\).
When \(q>1\), (12) implies the same upper bound for the minimum of \(Q'T_0\).
Apply [the exterior power estimate](Yin_C_F0399_v1.md#exterior) with projection \(Q'\) on channels at \(P\), summing only over the sites of \(P\setminus A\).
That proof uses the independent entries just on the summation set and the lower counts there in (13), with the same norm bound on the random part by second moments.
The ratio of the bound in (12) to \((e^{-\gamma t}/2)^q\) tends to zero.
For \(q=1\) apply [Gaussian testing](Yin_C_F0398_v1.md#proof), equation (7) there, to \(G+T_0\).
Of the sites in (13) one color covers a fixed positive fraction.
For an independent standard complex Gaussian vector at the output, inner products with at least half those coefficient vectors have modulus above \(\sqrt v e^{-\gamma t}/2\) except with probability \(2v\).
Conditional on the Gaussian, the contribution of \(G\) is just a translation in the linear bound.
A vector of norm at most \(v e^{-\gamma t}/2\) projects inside the disk of that radius with probability at least \(1-e^{-1}\).
Take \(v=2 C e^{-t/2+2\gamma t}\).
This proves a bound tending to zero also in this case.

Consequently the joint conditional probability of (12) and (13) at a good site is bounded by a deterministic \(p(n,t)\) tending to zero as both arguments tend to infinity.
In particular we may arrange \(p(n,t)\le\beta/4\) for all large \(n\) in (11) by increasing \(C_0\).
No simultaneous input event or choice from an original low space has been conditioned on.
Counting ordered lists gives at most \((n p(n,t))^{h_k}\) in expectation and at least \((\beta n/2)^{h_k}\) on the violation with the simultaneous events.
Thus the probability of that intersection is at most \((2p(n,t)/\beta)^{h_k}\).

Take one deterministic level per index,
\[
                  t_k=T_n(k/2)+C_0+\lambda n/k^2,\qquad \lambda>0 .
\]
For fixed \(k\) the last probability tends to zero and the bounds are summably dominated by \(2^{-h_k}\).
After counting failures of the simultaneous events just once, with probability tending to one \(x_k\le t_k\) for every indicated \(k\).
The terms \(C\log(2eq n/k)+C_0\) have uniformly vanishing normalized excess above large thresholds by integration.
The normalized sum of \(C'_\eta\log^+(8q m/k)\) is \(O_q(C'_\eta m/n)=o(1)\) by construction, and the last normalized sum is \(O(\lambda)\).
Letting \(\lambda\downarrow0\) proves (4).

## Current assessment

[Selected decision](#decision-elimination-reviewed)

## Assessment history

### Decision elimination-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:44 |
| status | open |
| reason | The restricted exterior estimate leaves independent edges for row restoration while controlling the entire ordinary part of a low singular space. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Restricted pencil](#statement) | Joint spread and negative singular logarithms with a frozen correction of unrestricted norm. |
| argument | [Exterior estimates](#choice) | Full proof through reverse restoration. |
| support | [Visibility](#visibility) | Two ranges of the recurrence and a cap on the retained vector. |
| support | [Joint test](#joint) | Several columns with arbitrary sources outside the reserved rows. |
| support | [Restoration](#deletion) | Projection budgets, arbitrary translations and countable tail summation. |
| dependency | [Entry model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments and off-diagonal Lindeberg condition. |
| dependency | [One row](Yin_C_F0398_v1.md#proof) | Linear concentration and Gaussian tests. |
| dependency | [Common rows](Yin_C_F0398_v1.md#spread) | Clipped image bound, hyperplane patterns and row exchange. |
| dependency | [Common exterior proof](Yin_C_F0399_v1.md#proof) | Gaussian combination of several colors with arbitrary column dimension. |
| dependency | [Low space](Yin_C_F0399_v1.md#visibility) | Gaussian witness and clipping outside the largest sites. |
| dependency | [Mixed test](Yin_C_F0399_v1.md#exterior) | Small minimum for a random projected row with adaptive channel. |
| dependency | [Principal lists](Yin_C_F0399_v1.md#deletion) | Simultaneous left and right tests with both edge directions. |
| dependency | [Rectangular comparison](Yin_C_F0411_v1.md#flat) | Arbitrary inputs on the erased sites and a fixed number of columns. |
| dependency | [Whitening](Yin_C_F0411_v1.md#spread) | Minimizing the retained Gram determinant. |

### Decision elimination-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T16:50 |
| status | proved |
| reason | The two exterior tests leave unexposed rows for reverse restoration. Independent inspection verifies the cap, the dimension costs and the summable domination over indices for the probability limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Restricted pencil](#statement) | Joint spread and negative singular logarithms with a frozen correction of unrestricted norm. |
| argument | [Exterior estimates](#choice) | Full proof through reverse restoration. |
| support | [Visibility](#visibility) | Two ranges of the recurrence and a cap on the retained vector. |
| support | [Joint test](#joint) | Several columns with arbitrary sources outside the reserved rows. |
| support | [Restoration](#deletion) | Projection budgets, arbitrary translations and countable tail summation. |
| dependency | [Entry model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments and off-diagonal Lindeberg condition. |
| dependency | [One row](Yin_C_F0398_v1.md#proof) | Linear concentration and Gaussian tests. |
| dependency | [Common rows](Yin_C_F0398_v1.md#spread) | Clipped image bound, hyperplane patterns and row exchange. |
| dependency | [Common exterior proof](Yin_C_F0399_v1.md#proof) | Gaussian combination of several colors with arbitrary column dimension. |
| dependency | [Low space](Yin_C_F0399_v1.md#visibility) | Gaussian witness and clipping outside the largest sites. |
| dependency | [Mixed test](Yin_C_F0399_v1.md#exterior) | Small minimum for a random projected row with adaptive channel. |
| dependency | [Principal lists](Yin_C_F0399_v1.md#deletion) | Simultaneous left and right tests with both edge directions. |
| dependency | [Rectangular comparison](Yin_C_F0411_v1.md#flat) | Arbitrary inputs on the erased sites and a fixed number of columns. |
| dependency | [Whitening](Yin_C_F0411_v1.md#spread) | Minimizing the retained Gram determinant. |
| review | [Independent review](../audits/reviews/Yin_R_F0420_v1.md#finding) | Full construction, simultaneous spread and logarithmic tail bound with frozen corrections. |
