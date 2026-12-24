---
author: Yin
---
# Single site rates for a perturbation of a determinantal kernel on a finite block

Changing a positive contraction in the direction \(vv^*\) differentiates the law of its random set.
This derivative can be realized by adding one point at a time inside the support of \(v\).
The construction below controls how the rates change when some exterior observations are modified or omitted.
A single inverse at the original configuration bounds all these changes, and the squared entries used in the bound have bounded column sums.

I developed these estimates for Yin on 24 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The aim is to couple the [optimal submatrices of different dimensions](Yin_C_A1635_v1.md#statement).
The finite stochastic comparison is [Lyons and Thom, Theorem 2.1](../audits/literature/LT16/readme.md#unaudited-discovery-overview).
I include its argument from the [exterior power method of Lyons](../audits/literature/Lyo03/readme.md#unaudited-discovery-overview) and a simultaneous dilation.

## Statement

Let \(I\) be a countable set, \(B\subset I\) a nonempty finite block, \(v\) supported in \(B\) with \(\|v\|\le M\), and \(K\) an operator on \(\ell^2(I)\) with
\[
                   \delta\,1\le K\le(1-\delta)1,\qquad
                             0<\delta<1/2 .
\]
Here \(1\) denotes the identity.
Write \(\mu_K\) for the [determinantal law](Yin_C_A1631_v1.md#finite-probabilities).
Identify a configuration \(\omega\) with its set of ones, use \(N(\omega)\) for the diagonal projection on its zeros and put
\[
                          G(\omega)=(K-N(\omega))^{-1}.
\]
For a subset \(J\), use \(P_J\) for its coordinate projection and subscripts for blocks of operators.

For either \(\sigma=+1\) or \(\sigma=-1\) there are bounded measurable nonnegative rates \(a_y(\omega)\), \(y\in B\).
They vanish unless the bit can be changed in direction \(\sigma\).
They are covariant under relabeling of all the data and satisfy, for bounded functions \(f\) of finitely many bits,
\[
 \begin{split}
   \left.\frac{d}{dt}\right|_{t=0}
           \mu_{K+t\sigma vv^*}(f)
       &=\int\sum_{y\in B}a_y(\omega)
             (f(\omega\mathbin{\triangle}\{y\})-f(\omega))\,d\mu_K(\omega),\\
                   \int a_y\,d\mu_K&=|v_y|^2 .                      \tag{1}
 \end{split}
\]
It suffices also to use (1) on finite sets, including with a block and direction restricted to the given finite set.
An empty restricted block contributes no rates.

Let \(B\subseteq F\subseteq I\).
Compute the same rates \(a_y^F(\eta)\) using \(K_{FF}\) and a configuration \(\eta\) on \(F\).
For
\[
 D=(I\setminus F)\cup\{z\in F\setminus B:\omega_z\ne\eta_z\}
\]
one has
\[
 \boxed{\quad
 |a_y(\omega)-a_y^F(\eta)|
     \le C\left(\mathbf1_{\{\omega_B\ne\eta_B\}}+
               \sum_{b\in B}\sum_{z\in D}|G(\omega)_{zb}|^2\right) .\quad}   \tag{2}
\]
Here \(C\) and the rate bounds depend only on \(\delta,M,|B|\).
Every row and column of \(G(\omega)\) has squared norm at most \(\delta^{-2}\).
In (2) no supremum of individual entries over other configurations is needed.

## Argument

### Finite domination

First recall the finite comparison for positive contractions \(L_1\le L_2\) on a finite set.
The probability of each increasing event under \(\mu_{L_1}\) is at most its probability under \(\mu_{L_2}\).
Indeed the map with three successive components
\[
               \sqrt{L_1},\quad\sqrt{L_2-L_1},\quad\sqrt{1-L_2}
\]
is an isometry into three copies of the space.
The projections onto the first and onto the first two copies compress to \(L_1,L_2\).
Extend the images of the coordinate vectors to a common orthonormal basis.
In this basis the inclusion determinants on the initial coordinates give the required two laws by restriction.

Thus it suffices to prove the comparison for nested projection ranges, adding one orthogonal unit vector \(u\) at a time.
A projection of rank \(j\) samples \(j\) sites almost surely, since inclusions of size \(j+1\) have probability zero and the expected size is \(j\).
Its probabilities on \(j\)-sets are the squared absolute coordinates of the unit exterior product \(\xi\) of an orthonormal basis of the range.
Indeed those coordinates are the determinants of the restricted basis matrices, and the inclusion determinants are the corresponding Gram determinants.
Use the usual orthonormal basis of increasing coordinate wedges, with the unit scalar in degree zero.

For an increasing event let \(D\) project onto the span of the corresponding coordinate wedges over all degrees.
Exterior multiplication \(U\) by \(u\) has norm at most one, as seen using an orthonormal basis starting with \(u\).
It carries the range of \(D\) into itself by the increasing property.
Since \(\|U\xi\|=\|\xi\|=1\), also \(U^*U\xi=\xi\).
This gives
\[
          \|D\xi\|^2=\langle UD\xi,DU\xi\rangle
                   \le\|D\xi\|\|DU\xi\|
\]
and proves the comparison after squaring the resulting norm inequality.

### Choosing a flow on the finite cube

On the block \(B\) take a kernel \(L\) with the displayed spectral margins.
Let \(p\) be the vector of all its pattern probabilities and \(q\) its derivative in direction \(vv^*\).
These are polynomials in the real and imaginary parts of the entries of \(L,v\) by the finite determinant formula.
By the preceding comparison the sum of \(q\) over each increasing event is nonnegative.
Its sum over all patterns is zero.

Index the directed edges of the cube by \((S,y)\) with \(S\subseteq B\), \(y\in B\setminus S\), directed from \(S\) to \(S\cup\{y\}\).
Let \(A\) be the matrix whose edge column is the point mass at its end minus that at its start.
There exists a nonnegative vector \(w\) on edges with \(Aw=q\).
In fact the image cone of nonnegative vectors is closed since the pairing of \(Aw\) with the cardinality function equals the sum of the entries of \(w\).
If \(q\) were outside the cone, separation from its nearest point would give a function nonnegative on all edge columns with negative pairing against \(q\).
Such a function is increasing and is a constant plus a nonnegative sum of indicators of increasing events, a contradiction.

Among these \(w\) take the one of minimum Euclidean norm.
It exists, is unique by strict convexity and respects permutations.
The selection is Lipschitz in \(q\) on the cone.
To see continuity take \(q_i\to q\).
The minimizers \(w_i\) are bounded by the cardinality pairing.
If a subsequence tends to \(w\), then \(Aw=q\) and \(w\ge0\).
For any competitor \(z\) at \(q\) and any \(0<\alpha<1\), \(w_i+\alpha(z-w)\) is feasible at \(q_i\) eventually along this subsequence.
Indeed on the support of \(w\) its limit is strictly positive and off that support the added entries are nonnegative.
Minimality followed by the two limits gives \(\|w\|\le\|z\|\), proving continuity.

On each possible positive support the selected vector is the minimum norm linear solution on that support, since one can perturb in either direction in the restricted kernel of \(A\).
It therefore agrees with one of finitely many fixed linear maps, each extended to the whole target space by orthogonal projection onto its domain.
On a segment any two of these linear expressions coincide everywhere, at one point or nowhere.
Continuity gives the Lipschitz bound on the segment by the largest of the finitely many norms, splitting at the isolated coincidences.
The cone is convex, so this proves the assertion.

For \(\sigma=+1\) use the rate \(w_{S,y}/p_S\) at \(S\) for the edge \((S,y)\).
For \(\sigma=-1\) use \(w_{S,y}/p_{S\cup\{y\}}\) at \(S\cup\{y\}\) for its reversal.
Use zero for ineligible changes.
These choices give the derivative \(\sigma q\).
The mass of edges changing \(y\) is \(|v_y|^2\), by testing the derivative \(q\) on the \(y\)-bit.
Every pattern has probability at least \(\delta^{|B|}\) by the [finite predictor bound in C1631](Yin_C_A1631_v1.md#a-conditional-probability-with-strictly-positive-regularization) with \(r=1-2\delta\), applied after writing \(L=\delta\,1+rL_0\) for a positive contraction \(L_0\).
Consequently the rates are uniformly bounded and, for each fixed pattern, uniformly Lipschitz in the kernel and vector on the stated bounded sets.

### Conditioning and its bounds

After observing a pattern on \(J\subseteq I\) with complement \(U\), take the conditional kernel
\[
          L=K_{UU}-K_{UJ}(K_{JJ}-N_{JJ})^{-1}K_{JU}.               \tag{3}
\]
Indeed this is the [Schur complement in C1634 (2)](Yin_C_A1634_v1.md#conditional-kernels-and-a-rank-estimate).
For any compression the corresponding inverse exists with norm at most \(\delta^{-1}\), since multiplication of \(K-N\) on the right by \(1-2N\) gives
\[
                  \tfrac12\,1+(K-\tfrac12\,1)(1-2N).
\]
The same calculation gives \(\|K-N\|\le1-\delta\).
As finite observed sets increase to \(J\), their inverses extended by zero converge strongly to the indicated inverse extended by zero, by the uniformly convergent geometric series.
Thus (3) gives the limiting kernel for any pattern.
For finite \(B\subseteq U\) the finite conditional probabilities converge to the corresponding pattern probabilities of \(L_{BB}\).
These are versions of conditional probabilities given the full observations, by convergence of conditional expectations along the exhaustion as in [C1631](Yin_C_A1631_v1.md#a-conditional-probability-with-strictly-positive-regularization).

The margins \(\delta\,1\le L\le(1-\delta)1\) are preserved.
For any unit vector in the unobserved space compress the original kernel to its span together with the observed space, and use the one-bit conditional bound at that vector after a finite list of observations.
The scalar entry of (3) there is precisely this conditional probability in the compressed problem.
Take the limit to obtain the margins.
Successive conditionings on disjoint sets agree with conditioning on their union by block elimination with these bounded inverses.

Define the rates in (1) using the finite cube construction on \(B\) with the kernel from (3) after observing \(I\setminus B\).
The strong limits and finite formulas give joint measurability in the data, and the construction is unchanged by relabeling.
The marginal law outside \(B\) is unchanged in the perturbation \(K+t\sigma vv^*\).
For all sufficiently small \(|t|\) the perturbed kernel still has positive margins, and the conditional kernel in (3) changes by exactly \(t\sigma vv^*\).
Thus one may differentiate the finite conditional pattern probabilities under the fixed exterior law.
Indeed they are polynomials in the changed block with uniformly bounded derivatives near zero.
The finite cube identities now give (1).

### Comparing with omitted and changed observations

For (2) suppose the data agree on \(B\), since otherwise boundedness suffices.
First condition on the common observations outside \(B\cup D\), obtaining a kernel \(L\) on \(B\cup D\).
The same first conditioning in \(F\) simply restricts this kernel to \(B\cup(D\cap F)\), by (3).
The two final kernels on \(B\) are obtained by conditioning on \(D\) with \(\omega\), or on \(D\cap F\) with \(\eta\), respectively.
Each differs from \(L_{BB}\) by at most
\[
                         \delta^{-1}\|L_{DB}\|^2
\]
in operator norm by (3).

By block inversion, the compression of \(G(\omega)\) to \(B\cup D\) is
\((L-N(\omega)_{B\cup D,B\cup D})^{-1}\).
In particular, writing \(N=N(\omega)\),
\[
              L_{DB}=-(L_{DD}-N_{DD})G(\omega)_{DB}
                                              (G(\omega)_{BB})^{-1}.
\]
The first factor has norm at most one.
The last inverse is the final conditional kernel on \(B\) minus \(N_{BB}\), also of norm at most one.
Hence
\[
               \|L_{DB}\|^2\le\|G(\omega)_{DB}\|^2
                      \le\sum_{b\in B}\sum_{z\in D}|G(\omega)_{zb}|^2 .
\]
The Lipschitz bound on the finite rates gives (2).
The asserted row and column estimates follow from the full inverse norm.

## Current assessment

[Selected decision](#decision-reviewed-single-site-rates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:01 |
| status | open |
| reason | The flow selection and the one-sided estimate for omitted and modified exterior bits await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rates realizing each signed finite block rank one derivative, their conditional means on a block and uniform comparison using one inverse at the original pattern. |
| argument | [Argument](#argument) | Derive finite domination by exterior multiplication, choose a Lipschitz nonnegative flow by norm minimization and control the two conditional kernels by a common Schur complement. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite laws, strictly positive predictors and conditional expectations along an exhaustion. |
| dependency | [C1634](Yin_C_A1634_v1.md#decision-reviewed-entropy-rigidity) | Conditional determinant formula by block elimination. |
| support | [Lyons](../audits/literature/Lyo03/readme.md#yin) | Exterior power comparison proved locally. |
| support | [Lyons and Thom](../audits/literature/LT16/readme.md#yin) | Attribution of finite stochastic domination for positive contractions. |

### Decision reviewed-single-site-rates

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:08 |
| status | proved |
| reason | I accept the argument after checking finite domination, the Lipschitz selection and the inverse estimate with arbitrary missing observations against the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rates realizing each signed finite block rank one derivative, their conditional means on a block and uniform comparison using one inverse at the original pattern. |
| argument | [Argument](#argument) | Derive finite domination by exterior multiplication, choose a Lipschitz nonnegative flow by norm minimization and control the two conditional kernels by a common Schur complement. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite laws, strictly positive predictors and conditional expectations along an exhaustion. |
| dependency | [C1634](Yin_C_A1634_v1.md#decision-reviewed-entropy-rigidity) | Conditional determinant formula by block elimination. |
| support | [Lyons](../audits/literature/Lyo03/readme.md#yin) | Exterior power comparison proved locally. |
| support | [Lyons and Thom](../audits/literature/LT16/readme.md#yin) | Attribution of finite stochastic domination for positive contractions. |
| review | [R1596](../audits/reviews/Yin_R_A1596_v1.md#finding) | Independent review of both derivatives, all finite and infinite conditioning steps, the bound with one reference and the cited interfaces. |
