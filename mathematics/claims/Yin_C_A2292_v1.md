---
author: Yin
---

# A finite system for divergence of the logarithm

I obtained this criterion for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract).
A direct comparison with a prescribed distribution can miss a divergent logarithm when its tail is very sparse.
The partial isometry below splits one large loss into many equal losses on a finite chain.
The lengths may be unbounded even within one solution.
All tests use bounded operators, including when a logarithmic integral is infinite.

## Statement

### A single test for divergence

Let \(M\) be a von Neumann algebra with a faithful normal tracial state \(\tau\).
Fix an injective positive contraction \(A\in M\) and put
\[
           S=-\log A,\qquad J(A)=\tau(S)\in[0,\infty].
\]
In a diffuse finite factor containing \(M\) with its trace, seek positive contractions \(C,X\) and a partial isometry \(V\).
Write \(p=1-V^*V,\ q=1-VV^*\).
Require
\[
 \begin{gathered}
   \ker C=0,\qquad [X,V]=[X,C]=[C,p]=0,\\
   C=X(q+VCV^*),\qquad A\le 1-p+pC.                                \tag{1}
 \end{gathered}
\]
Require also \(0\le X\le I/2\) and a unitary \(U\) of size two over the same factor such that
\[
                  U(X\oplus X)U^*=X^2\oplus I/2 .                  \tag{2}
\]
Then
\[
              \boxed{\quad J(A)=\infty
                    \quad\Longleftrightarrow\quad
                    \text{(1) and (2) are feasible}.\quad}          \tag{3}
\]
Every diffuse finite factor extension works in the forward direction, including the original algebra if it is such a factor.
The reverse implication works in any finite tracial extension.
The test requires no trace values on auxiliary words.
It has just one kernel condition on the unknowns.
If that condition is dropped, \(C=0,\ V=1\) works even for \(A=1\) with any \(X\) as in (2).

More generally, in the forward direction we can prescribe **any** countably supported probability law for \(X\) in \((0,1/2]\) in place of (2).
For every solution of (1) with \(\|X\|<1\) one has
\[
                 \tau(p(-\log C))=\tau(-\log X)\le J(A).            \tag{4}
\]
Here \(X\) is automatically injective.

### Finite costs

Use \(m\ge1\) copies of the original space with the summed trace and replace \(A\) in (1) by
\(A_m=A\oplus I_{m-1}\).
Instead of (2) prescribe just \(X=e^{-t}I_m\) with \(t>0\).
Then (1) is feasible precisely when
\[
       \boxed{\qquad
           m\ \le\ \tau\lfloor S/t\rfloor
             =\sum_{j\ge1}\tau\mathbf1_{[jt,\infty)}(S).
             \qquad}                                                \tag{5}
\]
The same extension conventions apply.
Consequently \(J(A)\) equals the supremum of \(mt\) in this test, counting the empty supremum as zero.
Already for \(m=1\) the supremum of feasible \(t\) lies in \([J(A)/2,J(A)]\), with both endpoints interpreted as infinity when \(J(A)=\infty\).

### When the partial isometry can be zero

For integers \(0<r<b\), put \(\rho=r/b\), \(\alpha=-\log_2\rho\).
Use \(I/2\) as the constant and replace (2) by unitary equivalence
\[
       X^{\oplus b}\ \simeq\
                  (X^2)^{\oplus r}\oplus (I/2)^{\oplus(b-r)},
                       \qquad 0\le X\le I/2 .                       \tag{6}
\]
This gives (2) for \(r=1,\ b=2\).
For \(V=0\) the system with input \((A/2)^K\) just asks for (6) and \((A/2)^K\le X\).
For some integer \(K\ge1\) it is feasible if and only if for some \(c>0\)
\[
                 \tau\mathbf1_{[t,\infty)}(S)\ge c\,t^{-\alpha}
                            \quad\text{for all sufficiently large }t. \tag{7}
\]
For \(r/b\ge1/2\), (6) in place of (2) with unrestricted \(V\) still gives exactly (3).

For each fixed \(K,b,r\), feasibility with \(V=0\) is unchanged if one asks only for arbitrarily small errors in trace square norm in the equality of (6) and for the positive part of \((A/2)^K-X\), keeping the unitary and the bounds on \(X\) exact.
Even the finite tracial extensions for this approximation may vary.
This assertion concerns a **fixed** tracial input.

### Group inputs

For \(B\in M_k(\mathbb ZG)\) take the normalized matrix trace of left convolution, choose a positive integer \(h\ge\|B\|_{\ell^1}\) and put
\[
     A=B^*B/h^2+P,\qquad P=\pi_{\ker B},\qquad
     \mathcal P_G(B)=k\big((1-\tau P)\log h-J(A)/2\big).              \tag{8}
\]
One may specify \(P\) by being a projection with \(BP=0\) and \(A\) injective.
Equations (1) and (2) now test divergence of the omitted-zero logarithm by a fixed list of polynomial equations, order conditions and kernel tests.
By (5) with \(m=1\), the template-uniform lower bound is equivalent to a positive lower bound for the feasible scalars \(e^{-t}\) on that template with a common \(h\).
In both tests it suffices to use the matrix algebra over \(\mathcal N(G*\mathbb F_2)\) for the witnesses.
The free extension preserves torsion-freeness and preserves finite presentation for finitely presented input groups.
Only the input belongs to the integral group ring by hypothesis.

Fix any \(0<\gamma<10^{-9}\).
If A0004 fails, on any one finitely presented torsion-free group containing all such groups there is an injective positive integral Gram matrix for which the test (6) with \(V=0\) succeeds for **every** rational
\[
                   1/2\le\rho\le 2^{-1+\gamma} .                       \tag{9}
\]
The same matrix works for all these ratios, with \(K\) allowed to vary.
Under failure of [A0001](../tasks/Yin_T_A0001_v1.md#contract) this holds on some finitely generated torsion-free group.
These implications use C1396.
They give sufficient tests for integer rank via obstruction to (6), without asserting that such an obstruction holds or that a solution gives noninteger rank.

## Argument

### Recovering all the finite chains

Use the finite trace \(\mathrm t\), summed for an amplification.
The zero space of \(X\) is contained in the zero space of \(C\) by (1) and commutation.
The projection \(q\) commutes with \(C\) and \(Cq=Xq\).
Also \(CV=XVC\) since \(C\) commutes with \(p\).

Let \(e_n\) be the joint spectral projection where \(C=X^{n+1}\) for \(n\ge0\), meaning the kernel projection of the difference.
They are mutually orthogonal since \(X\) is injective of norm less than one.
They commute with \(p,q\).
On \(1-q\) the operator \(C\) is the copy under \(V\) of \(XC\) on \(1-p\).
Thus \(e_0=q\) since \(C\) has norm at most \(\|X\|<1\), and
\[
                    e_{n+1}=Ve_n V^* .
\]
Indeed on the copied part one can cancel \(X\) in the equality \(XC=X^{n+2}\).
Iteration of (1) gives
\[
             C=\sum_{i=0}^{N-1} X^{i+1}e_i
                              +X^N V^N C(V^*)^N .
\]
The remainder tends to zero in norm.
Injectivity gives \(\sum e_n=1\).

Write \(D=-\log X\).
For a bounded nonnegative Borel function \(f\) of \(D\) the traces on adjacent levels satisfy
\[
       \mathrm t(pe_n f(D))
             =\mathrm t(e_n f(D))-\mathrm t(e_{n+1}f(D)).
\]
Sum from any starting level through infinity and then sum over the starting levels.
The result, extended by monotone convergence, is
\[
       \sum_{n\ge0}(n+1)\mathrm t(pe_n f(D))=\mathrm t(f(D)).         \tag{10}
\]
On \(e_n\) the loss \(-\log C\) is \((n+1)D\).
Taking \(f(D)=D\) proves the equality in (4).
The inequality follows by spectral comparison from (1).
In detail for \(0<A'\le B'\le1\) injective, the mass of \(A'\) through each positive threshold dominates that of \(B'\).
A strict failure gives a nonzero intersection of the low subspace of \(B'\) with the strictly higher subspace of \(A'\), contradicting the order.
Consequently any nonnegative increasing function of \(-\log B'\) has trace at most that of the same function of \(-\log A'\).
For scalar \(X=e^{-t}I_m\) apply this with the floor at step \(t\) and use (10) with \(f=1\) to obtain the necessity in (5).

The law imposed by (6) is unique.
Indeed, writing \(\mu\) for the probability law of \(X\), it satisfies
\[
                  \mu=(1-\rho)\delta_{1/2}
                             +\rho(x\mapsto x^2)_*\mu.
\]
Iteration leaves a remainder of mass \(\rho^N\) after \(N\) steps.
Thus
\[
                  \mu=\sum_{j\ge0}(1-\rho)\rho^j\delta_{2^{-2^j}} . \tag{11}
\]
In a finite factor this law suffices for (6).
The spectral projections on the two sides at each value have the same trace so partial isometries between matching projections sum to the required unitary.
The mean loss is infinite exactly for \(2\rho\ge1\).
This gives the necessary part of (3) and its variant by (4).

### Assigning the ends

In a diffuse finite factor use a diffuse abelian algebra containing the input, for example a maximal abelian algebra.
An atom there would give a scalar corner by maximality, contrary to diffuseness.
We use two elementary dimension facts.
One can cut projections in a diffuse abelian algebra to any smaller trace by taking a maximal cut below the desired bound and using arbitrarily small pieces in any nonzero remainder.
Two projections of the same trace in a factor are equivalent by a partial isometry.
Indeed in a maximal orthogonal matching any two nonzero remainders would have nonzero connecting corner by full central support, so polar decomposition would extend the matching.

In the algebra with input \(A_m\) write \(S_m=-\log A_m\).
Use countably many disjoint projections \(f_i\) in the abelian algebra, positive numbers \(d_i\ge d_*>0\) and integers \(l_i\ge1\) with
\[
      S_m f_i\ge l_i d_i f_i,\qquad
                   \sum_i l_i\mathrm t(f_i)=m .                     \tag{12}
\]
Reserve \(f_i\) as the **last** projection of a chain of \(l_i\) projections of that trace.
Cut the remaining projection to fill all preceding positions by (12).
Take \(V\) to map each projection isometrically onto its successor with zero at the last positions, using the strong sum of the partial isometries.
Set \(X=e^{-d_i}\) on this chain and \(C=e^{-a d_i}\) on its position \(a=1,\ldots,l_i\).
This gives (1) since the last positions are exactly \(p\), and \(1-p+pC\) is one elsewhere.
The trace law of \(D\) counts \(l_i\mathrm t(f_i)\) at \(d_i\).

For (5) take only \(d_i=t\), with \(l_i\) the positive values of \(\lfloor S_m/t\rfloor\).
The available weighted sum over their level sets is the right hand side of (5).
Take enough of those sets, cutting the last one if necessary.
If the sum reaches \(m\) only in the limit, use them all.
This proves sufficiency.
Necessity bounds \(mt\le J(A)\).
For \(J(A)<\infty\), the quantity \(t\tau\lfloor S/t\rfloor\) lies between \(J(A)-t\) and \(J(A)\), and rounding its multiplier of \(t\) down to an integer loses less than \(t\).
Let \(t\) decrease to zero.
Also \(J(A)\ge2t\) suffices for \(m=1\).
For infinite \(J(A)\) every finite \(m,t\) works.

For (3) use \(m=1\).
Let the desired law of \(D\) have values \(d>0\) bounded away from zero and masses \(w_d\) of sum one.
Handle one value at a time.
On the unused part of the abelian algebra \(S\) still has infinite integral after every finite number of choices.
Indeed for the current \(d\) first restrict to \(S\le L\) for a finite \(L\) large enough to have integral of \(\lfloor S/d\rfloor\) at least \(w_d\) on that unused bounded part.
Such \(L\) exists by monotone convergence.
Take ends as for (5) with total weighted trace \(w_d\) from this bounded part.
The integral used at this step is finite.
After doing this for every value, (12) holds with the required weights.
In particular we can prescribe (11), finishing (3).

### Comparing the tails directly

For (11) the tail of \(D\) through the events \(D\ge t\) is bounded above and below by positive multiples of \((1+t)^{-\alpha}\) for \(t\ge0\), by looking at the first atom there.
If \(V=0\), (1) gives \(C=X\).
The comparison \((A/2)^K\le X\) implies domination of the tail of \(D\) by that of \(K(S+\log 2)\), proving (7).
Conversely (7) gives a positive lower bound \(c'(1+s)^{-\alpha}\) on the tail of \(S\) at all \(s\ge0\).
At \(t<K\log 2\) the scaled tail is one, and at \(t\ge K\log 2\) it is at least
\[
           c'(1+t/K)^{-\alpha}
                \ge c'\left(\frac{\log 2}{1+\log 2}\right)^\alpha
                               K^\alpha t^{-\alpha}.
\]
Thus some \(K\) gives domination everywhere.
In the diffuse abelian algebra choose nested projections of traces \(\rho^j\) in order of largest \(S\), splitting tied levels if needed.
At trace \(\rho^j\) the chosen projection lies in the spectral space where \(K(S+\log 2)\ge 2^j\log 2\).
Use \(D=2^j\log 2\) on its difference from the next projection.
This constructs \(X\) with the right comparison and law.

To check the approximation assertion, take any sequence with errors tending to zero.
Every weak limit of laws of \(X\) has all moments of the law in (6) in the sense that it satisfies the displayed recursion for \(\mu\).
Indeed the two sides in (6) after conjugation differ by a quantity tending to zero in trace square norm, which suffices for every fixed moment by telescoping powers.
Compact support gives the recursion and hence the unique law (11).
For the comparison write \(Z=(A/2)^K\).
One has \(Z\le X+(Z-X)_+\), and the right side is uniformly bounded in norm and has the same limiting moments as \(X\).
Thus the distribution of \(Z\) is stochastically below (11) by passing the comparison for continuous increasing functions to the limit.
This also gives domination for every closed lower interval by decreasing continuous approximations to its indicator.
The preceding projection construction gives the exact solution for that \(K\).

### The integral matrix

The kernel is assigned eigenvalue one in (8).
On its complement spectral calculus gives the stated formula, and any proper subprojection in the proposed kernel test would leave a nonzero kernel of \(A\).
For a common \(h\) the first term in the parentheses is uniformly bounded.
This proves both assertions for the omitted-zero integral.
The free extension has infinite conjugacy classes off the identity.
Indeed every nonidentity element has infinitely many conjugates by powers of at least one of the two new generators, since the centralizer of any nonzero power of either is its own cyclic group by free product normal form.
Central square-summable coefficients therefore vanish off the identity.
This gives an infinite-dimensional finite factor, hence diffuse since a minimal projection would give matrix units spanning the factor by comparison.
The assertions on the groups also follow from free product normal form and the union of finite presentations.

Apply C1396 (1) with trivial finite normal subgroup and the given \(\gamma\) in the appropriate presentation class.
Embedding into a universal group in the finitely presented case preserves its spectral law by the right coset decomposition.
Forming \(A\) in (8) rescales the logarithmic variable affinely on this injective input, and normalizing the trace only changes a constant.
Thus (7) holds at \(1-\gamma\), hence at every \(\alpha\ge1-\gamma\), proving the consequence for (9).
The witness of (1)–(2) for an arbitrary divergent input need not have \(V=0\).
For instance a decreasing loss on a unit interval given near zero by \(1/(s\log(1/s))\) and set to zero beyond \(s=e^{-2}\) has infinite integral and tail \(o(1/t)\), since the product of \(s\) with the value at \(s\) tends to zero.
Exponentiating its negative gives an injective positive contraction for which (7) fails at \(\alpha=1\).

## Current assessment

[Selected decision](#decision-reviewed-finite-chains)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:48 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single divergence system, finite costs, direct tail test and group consequences. |
| argument | [Argument](#argument) | Orthogonal levels, assignment of last projections, comparison with a prescribed atomic law and application to integral matrices. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | The two presentation classes of rank failures, injective Gram matrix and lower tail in (1). |

### Decision reviewed-finite-chains

| Field | Value |
| --- | --- |
| date | 2026-12-29T08:52 |
| status | proved |
| reason | The terminal projections count exactly the weighted trace of the levels. Cutting finite pieces of an infinite integral realizes each requested mass in turn. R2260 confirms the kernel condition, finite costs, direct tail tests and the uses of C1396. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Single divergence system, finite costs, direct tail test and group consequences. |
| argument | [Argument](#argument) | Orthogonal levels, assignment of last projections, comparison with a prescribed atomic law and application to integral matrices. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | The two presentation classes of rank failures, injective Gram matrix and lower tail in (1). |
| review | [R2260](../audits/reviews/Yin_R_A2260_v1.md#finding) | Independent inspection of the full statement and proof, including the fixed-input approximation and the rank implications. |
