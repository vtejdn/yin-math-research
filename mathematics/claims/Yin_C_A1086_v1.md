---
author: Yin
---

# Computing spectral limits from approximate generation of exact solutions

On 21 December 2026 UTC the main researcher for Yin applied the dimension of a visible solution space in [C1076](Yin_C_A1076_v1.md#statement) to [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0009](../tasks/Yin_T_A0009_v2.md#contract).
The recursive system has extra columns so that at the next step it still records the entire image of the preceding equation.
This allows the kernel to be generated up to arbitrarily small dimension loss.
For an individual system one can also keep the loss and compare it with a jump of nullity.

## Statement

Let \(G\) be a finitely generated discrete group, \(h\) a central element of infinite order and \(Q=G/\langle h\rangle\).
Use the [central decomposition and notation of C1080](Yin_C_A1080_v1.md#statement).
On the fixed space \(\ell^2(Q)\) the fiber at \(t\) has \(h=e^{it}\), tracial von Neumann algebra \(M_t\), affiliated algebra \(U_t=L^0(M_t)\) and trace \(\mathrm t_t\) at the identity, summed on matrix diagonals.
Choose a section as there, using its differentiable choice when \(h\) is undistorted.
For \(X\in M_{m,n}(\mathbb CG)\) write \(X_t\) for the fiber operator, \(\mu_t\) for the measure of \(|X_t|\), \(\nu(t)=\mu_t(\{0\})\), \(f(a)=\limsup_{t\rightarrow a,\ t\ne a}\nu(t)\), and \(b_X(s)\) for the group trace of \(\mathbf1_{(0,s]}(|X|)\).
At a fixed \(a\) use \(\theta=t-a\), \(d=|\theta|\) locally and take limits through \(t\ne a\).

Write \(A_a=\mathbb CG/(h-e^{ia})\) and \(B_a\) for its universal localization at all square matrices invertible over \(U_a\).
Its image is the division closure \(D_a\) of \(A_a\) in \(U_a\).
Set \(K_a=\ker(B_a\rightarrow D_a)\) and let \(E_a\) be the rank closure of the \(*\)-regular closure of \(A_a\) in \(U_a\).
Use \(\bar T\) for evaluation at \(a\), \(r\) for rank there and \(\nu_a(T)\) for the number of columns of \(T\) minus \(r(\bar T)\).

### A condition on solutions

For a ring \(H\) mapping to \(U_a\) consider the following condition.
For every rectangular \(T\) over \(H\) and every \(\epsilon>0\) there is a matrix \(Y\) with finitely many columns over \(H\) such that
\[
                TY=0,\qquad r(\bar Y)>\nu_a(T)-\epsilon .          \tag{1}
\]
Assume (1) for any one of the following choices.

* \(H=A_a\).
* \(H=B_a\).
* \(H=B_a/K_a^2\) if \(h\) is undistorted, meaning \(|j|\le C|h^j|\) for word length.

The third condition is equivalent to (1) for \(D_a\) together with the following test.
For any finite list \(q_i\in K_a/K_a^2\) and \(\epsilon>0\), there is a finite row \(b\) over \(D_a\) of rank greater than \(1-\epsilon\) with \(q_i b=0\) for all \(i\).
In particular the hypotheses of [C1080 for higher orders](Yin_C_A1080_v1.md#higher-orders) suffice.
If \(Q\) is amenable, the first choice always works, including for distorted \(h\).

### Consequences at all orders

For each integer \(k\ge0\), the graph projections of [C1083](Yin_C_A1083_v1.md#statement) satisfy
\[
           \mathcal G(X_t/\theta^k)\longrightarrow
                   \Pi_k=\mathcal G(P_k,Q_k,B_k)
                         \quad\text{strongly}.                      \tag{2}
\]
Here \(P_k,Q_k,B_k\) have entries in \(E_a\), with \(P_0=1_n,\ Q_0=1_m,\ B_0=X_a\).
The graph on \(P_k\) has output \(B_k=Q_k B_k P_k\) and arbitrary vertical part in \(1-Q_k\).
We have
\[
       P_{k+1}=P_k-\operatorname{rp} B_k,\qquad
       Q_{k+1}=Q_k-\operatorname{lp} B_k ,                         \tag{3}
\]
where \(\operatorname{rp},\operatorname{lp}\) denote the initial and range supports.
On \([0,\infty]\) the measures of \(|X_t|/d^k\) converge weakly to
\[
      \mathrm t_a(P_k \mathbf1_{(\cdot)}(|B_k|) P_k)
                    +(n-\mathrm t_a(P_k))\delta_\infty .
\]
If \(d^{k+1}=o(s(t))\) and \(s(t)=o(d^k)\) with \(s(t)>0\), then
\[
                 \mathbf1_{[0,s(t)]}(|X_t|)
                      \longrightarrow P_{k+1}\quad\text{strongly}.
\]
Thus (3)–(5) of [C1080](Yin_C_A1080_v1.md#higher-orders) hold with \(m_k(a)=\mathrm t_a(P_{k+1})\) and projections over \(E_a\).
With the solution hypothesis at every character, the two group criteria there hold with \(E_a\) in place of \(D_a\) in the fiber rank hypotheses and conclusions.
In particular, suppose the elements of finite conjugacy class are exactly \(\langle h\rangle\) and the nilpotence indices in the group regular closure are bounded.
Then equality of the group division and regular closures follows if for each square \(X\) there is an \(\alpha>0\) with \(\liminf_{s\downarrow0} b_X(s)/s^\alpha<\infty\).

If \(Q\) is amenable, there is more at each \(a\).
The punctured limit of \(\nu(t)\) exists and equals the group nullity \(c\), and \(\mathrm t_a(P_{k+1})\downarrow c\) as \(k\) increases.
The actual kernel projections converge strongly to \(\bigwedge_k P_k\).
Here no power estimate is needed.

### An individual finite system

For this part no condition (1) is required.
Use the universal localization \(S\) of \(\mathbb CG\) at square matrices invertible over \(U_a\) at \(a\), write \(I\) for the kernel of evaluation \(S\rightarrow D_a\) and put
\[
                        u=(h-e^{ia})/(i e^{ia}).
\]
Fix \(k\ge1\) and take finite matrices \(L,W\) over \(S\) with the same number of columns satisfying
\[
                    XL=u^k W                                      \tag{4}
\]
exactly, or modulo \(I^{k+1}\) if \(h\) is undistorted.
Set
\[
 R=r\binom{\bar L}{\bar W},\qquad e=n-R,\qquad
                   p=R-r(\bar W).
\]
Then \(e\ge0\), and for every \(\delta>0\)
\[
    f(a)\le p+e,\qquad
    \liminf_{t\rightarrow a}\mu_t([0,\delta d^k])\ge p.            \tag{5}
\]
In particular suppose \(\nu(t)\le y\) almost everywhere immediately to one side of \(a\).
If \(p>y\), or just \(e<f(a)-y\), then
\[
                   \lim_{s\downarrow0} b_X(s)/s^{1/k}=\infty.       \tag{6}
\]
When \(y=0\) it suffices to find one column in (4) with \(\bar L\ne0,\ \bar W=0\).
For a matrix with the two nullities zero and one in [C1080, (7)](Yin_C_A1080_v1.md#consequences-for-the-group), a power estimate of exponent \(\alpha>0\) therefore rules out such a column at the indicated boundary, for every \(k\) with \(k\alpha\ge1\).

## Argument

### Making the equations more accurate

By [C1080](Yin_C_A1080_v1.md#the-algebra-at-one-character), \(S/uS=B_a\) and \(I/uS=K_a\).
The parameter is central, since commuting with a matrix implies commuting with its formal inverse.
Condition (1) for \(B_a/K_a^2\) implies it for \(D_a\) by lifting a matrix before finding the columns.
Applying it to a column of elements \(q_i\) gives the row test.
Conversely lift a matrix of solutions over \(D_a\) to \(B_a/K_a^2\).
The entries of its residual belong to \(K_a/K_a^2\).
Apply the row test to all entries together, and multiply the lifted columns on the right by a block diagonal matrix with a lift of this row in each block.
This gives exact solutions and loses at most the number of original columns times the rank deficit of the row.
That deficit can be chosen arbitrarily small after the number of columns is known.
A matrix \(T\) over \(D_a\) with \(TYT=T\) has all its kernel generated over \(U_a\) by \(1-YT\).
Thus the alternatives in C1080 imply one of the conditions here.

If (1) holds over \(B_a/K_a^2\), it holds over \(B_a/K_a^N\) for all \(N\ge2\).
Indeed lift to \(B_a\), suppress the subscript of the ideal and start with \(TY\) over \(K^2\).
If \(TY\) is over \(K^j\), \(j\ge2\), write it as \(VZ\) with \(V\) over \(K^{j-1}\) and \(Z\) over \(K\), using one intermediate index per summand in the entries.
Apply (1) modulo \(K^2\) to \(Z\), whose evaluation is zero.
We get \(Y'\) with \(ZY'\) over \(K^2\) and rank at \(a\) arbitrarily close to the number of columns of \(Y\).
Replacing \(Y\) by \(YY'\) raises \(j\) by one at arbitrarily small cost in rank.
The number of steps is finite.

### The part of a graph forced by a pair

Evaluate entries of \(S\) by relative inverses as in [C1083, (11)–(13)](Yin_C_A1083_v1.md#passing-between-measure-and-strong-convergence).
For each finite matrix \(V\) this gives \(V_t\leadsto\bar V\), meaning uniform approximation in measure near and at \(a\) by uniformly bounded families continuous there in the strong operator topology with their adjoints.
Relations over \(S\) incur only errors of rank tending to zero, unchanged by nonzero scalar multipliers.
In the undistorted case each factor over \(I\) is \(O_{\mathrm{meas}}(d)\) by [C1080](Yin_C_A1080_v1.md#estimates-for-nearby-rational-evaluations).
Since \(u_t=\theta+O(d^2)\), either version of (4) yields
\[
                     \theta^{-k} X_t L_t-W_t=o_{\mathrm{meas}}(1).
\]
Here we used boundedness in measure of \(W_t\) and the product and sum estimates of C1083.

Fix \(\lambda>0\).
Put \(\Gamma_t=\mathcal G(X_t/(\lambda\theta^k))\) and \(T_t=\binom{L_t}{W_t/\lambda}\).
Then \((1-\Gamma_t)T_t=o_{\mathrm{meas}}(1)\), by subtracting the pair with second block \(X_t L_t/(\lambda\theta^k)\).
For \(\eta>0\) the contraction
\[
             J_t=T_t(\eta+T_t^* T_t)^{-1}T_t^*
\]
converges strongly to \(J_a\), being the lower right graph block for \(T_t/\sqrt\eta\).
The factor following \(T_t\) has norm at most \(1/(2\sqrt\eta)\).
Thus \((1-\Gamma_t)J_t\) tends to zero in measure and strongly, by uniform boundedness and the basis vector estimate in C1083.
As \(\eta\downarrow0\), \(J_a\) increases to the range projection \(\pi_\lambda\) of \(\binom{\bar L}{\bar W/\lambda}\).
Hence \(\Gamma_t\xi\rightarrow\xi\) on this whole range.

Every weak operator cluster point of \(\Gamma_t\) is a positive contraction dominating \(\pi_\lambda\).
Its sum of diagonal vector states at the identity equals \(n\), since the graph is the range of an injective column with \(n\) inputs.
This gives \(R\le n\).
The same reasoning applies to the join of any family of such range projections.
If the join has trace \(n\), all the cluster points equal that projection.
Indeed the excess is positive with zero diagonal sum at the identity, and also at each group basis vector since these give the same states on each fiber.
This forces the excess to vanish.
Weak convergence to a projection gives strong convergence for projections.

### What the missing dimension can change

For a single pair, write \(g_\lambda\) for the trace of the upper left block of \(\pi_\lambda\).
With \(A_t(\lambda)=(1+X_t^*X_t/(\lambda^2 d^{2k}))^{-1}\), the preceding comparison gives
\[
       g_\lambda\le\liminf_{t\rightarrow a}\mathrm t_t(A_t(\lambda))
       \le\limsup_{t\rightarrow a}\mathrm t_t(A_t(\lambda))
       \le g_\lambda+e.                                          \tag{7}
\]
We have \(g_\lambda\downarrow p\) as \(\lambda\downarrow0\).
To see this, project the closed space for \(\pi_1\) to its first coordinate and take the closure of that image, with projection \(P\).
Let \(1-Q'\) be the projection onto its vertical subspace in the second coordinate.
Removing the vertical subspace leaves the graph of a closed operator into the range of \(Q'\), densely defined on the range of \(P\).
The graph is invariant under the commutant unitaries, so its zero extension to \(1-P\) is an affiliated operator \(B\).
Then \(\pi_\lambda=\mathcal G(P,Q',B/\lambda)\).
The upper left block decreases to the projection onto the horizontal subspace.
Its trace is \(R-r(\bar W)\) by taking the second coordinate on the original space, as in [C1076](Yin_C_A1076_v1.md#dimension-and-the-upper-estimate).

Now \(\nu(t)\le\mathrm t_t(A_t(\lambda))\), while
\[
        \mathrm t_t(A_t(\lambda))\le\mu_t([0,\delta d^k])
                                      +n(\lambda/\delta)^2 .
\]
Letting \(\lambda\downarrow0\) gives (5).
In the one-sided case a gap \(p-y>0\) leaves positive mass at least \((p-y)/2\) in \((0,\delta d^k]\) for almost every sufficiently close \(t\) on that side.
[Integration as in C1080](Yin_C_A1080_v1.md#integrating-a-one-sided-estimate) gives (6).
The condition on \(e\) implies \(p>y\) by (5).
A single column with the stated properties has \(p>0\).
For the two-level example one chooses an endpoint of a complementary interval of the closed support of the measure on the level one, as in that same integration argument.
There \(f(a)\ge1\) and \(y=0\).
If \(k\alpha\ge1\), (6) contradicts the power estimate.

### Keeping the image in the next system

Fix a target order \(k\ge1\).
In the first case of (1) use \(\mathbb CG\) throughout, with exact identities.
For the second use \(S\) with exact identities.
For the third use \(S\) modulo \(I^N\), with any fixed \(N\ge k+1\).
In the three cases reduction modulo \(u\) gives \(A_a,B_a,B_a/K_a^N\), respectively.
Condition (1) holds over that reduction by the hypotheses and the first part of the proof.

Start with \(L_0=1_n,\ W_0=X\).
At step \(j\) use (1) for the reduction of \(W_j\).
Lift the resulting columns to \(Y_j\) with \(W_jY_j=u Z_j\) in the working ring.
Put
\[
           L_{j+1}=[L_jY_j,\ uL_j],\qquad
           W_{j+1}=[Z_j,\ W_j].                                  \tag{8}
\]
Then \(XL_j=u^j W_j\) throughout.
Write \(R_j=r\binom{\bar L_j}{\bar W_j}\) and \(e_j=\nu_a(W_j)-r(\bar Y_j)\).
The triangular rank inequality and the rank of the image of the kernel of \(\bar W_j\) under \(\bar L_j\) give
\[
 \begin{aligned}
 R_{j+1}&\ge r(\bar L_j\bar Y_j)+r(\bar W_j)\\
        &\ge R_j-e_j .
 \end{aligned}                                                    \tag{9}
\]
Indeed the image of \(\bar Y_j\) has codimension \(e_j\) in that kernel over \(U_a\), so the image under \(\bar L_j\) loses at most \(e_j\) in dimension.
These calculations are on affiliated columns, as in [C1076](Yin_C_A1076_v1.md#dimension-and-the-upper-estimate).
Since \(R_0=n\), the loss \(e\) in (5) for the final pair is at most \(\sum_{j<k}e_j\).
This last estimate also applies to a single sequence of lifts in (8) without (1).

For each \(k\) take the join of all range projections of \(\binom{\bar L}{\bar W}\) from (4) using the indicated working ring.
The join is dominated by every weak cluster point for \(\lambda=1\) and has trace at least \(n\), since all the \(e_j\) can be taken arbitrarily small.
This proves (2) with that join as \(\Pi_k\), also for every higher precision \(N\) in the third case.
At \(k=0\) the assertion follows from strong convergence of the uniformly bounded \(X_t\) and their adjoints.

The projection \(\Pi_k\) has entries in \(E_a\).
Indeed each finite join is the range projection of a matrix over \(D_a\), contained in the regular closure, and the increasing finite joins approach their supremum in rank by normality.
Here the matrix regularity and rank continuity of relative inversion in [C417](Yin_C_A0417_v1.md#operations-and-limits) use only the ambient finite tracial algebra and its regular subring, so apply equally to the twisted algebra.
Decompose \(\Pi_k\) into \(\mathcal G(P_k,Q_k,B_k)\) by the closed space construction following (7).
For the blocks \(C=(\Pi_k)_{11},\,D'=(\Pi_k)_{21}\), we have \(P_k=\operatorname{lp} C\), \(B_k=D'C^\dagger\) by the graph block formulas with relative inverse \(C^\dagger\).
The vertical projection \(1-Q_k\) is the kernel projection of \(1_m-(\Pi_k)_{22}\), since \(\Pi_k\) is an orthogonal projection.
These formulas put all three matrices over \(E_a\).

### Consecutive orders

Use exact equations or the same precision \(N\ge k+2\) for two consecutive orders \(k,k+1\).
This includes order zero, where \((1_n,X)\) generates the entire graph and all pairs evaluate into it.
Any pair \((L,W)\) of order \(k+1\) gives \((L,uW)\) of order \(k\).
Hence \(P_{k+1}\) is dominated by the horizontal subspace of \(\Pi_k\).
In the other direction, (8) gives
\[
 \begin{aligned}
   \mathrm t_a(P_{k+1})&\ge r(\bar L_k\bar Y_k)
                  \ge R_k-r(\bar W_k)-e_k,\\
   r(\bar W_k)&\le n-
                  \mathrm t_a(P_k-\operatorname{rp} B_k).
 \end{aligned}
\]
The second inequality uses the dimension of the second coordinate image of \(\Pi_k\).
Let all the losses tend to zero.
This proves equality of the horizontal projections in (3).
The complementary graphs with the coordinates exchanged and one sign changed are those for \(X^*\).
Applying the horizontal assertion to \(X^*\) gives the other formula.

The measure limit follows by continuous functional calculus on the upper left blocks, as in [C1083](Yin_C_A1083_v1.md#recovering-the-critical-spectra-and-the-limiting-kernels).
For the intermediate thresholds use the spectral projections with thresholds \(L d^{k+1}\) and \(\delta d^k\) at continuity points of the respective limits.
Let \(L\) increase to infinity and \(\delta\) decrease to zero.
By (3) both bounds give \(P_{k+1}\), proving the asserted strong convergence.
In particular \(f(a)\le \mathrm t_a(P_{k+1})\le\liminf_{t\rightarrow a}\mu_t([0,\delta d^k])\) for any \(\delta>0\).
The integration and [group deductions of C1080](Yin_C_A1080_v1.md#from-the-estimates-to-rational-kernel-projections) now apply verbatim to these projections.
Those deductions require the ranks of the resulting idempotents, the two spectral inequalities and, for the second criterion, the two-level matrix provided there.
If \(E_a\) is a division ring, its matrix ranks are integral by elimination.

### Finite sets in an amenable quotient

Use amenability in the Følner sense.
For a matrix \(T\) over \(A_a\) of size \(m\) by \(n\), choose a finite set \(S_0\subseteq Q\) containing its support and the identity.
Take a nonempty finite set \(F\subset Q\), put \(F^+=S_0 F\) and \(F^-=\bigcap_{s\in S_0}sF\).
The restrictions to \(F\) of vectors in \(\ker\bar T\) have complex dimension at least \(|F|\nu_a(T)\), by compressing the kernel projection to \(F\) and bounding its trace by its rank.
These restrictions, extended by zero, satisfy the equations on \(F^-\), and have no output off \(F^+\).
Imposing the remaining equations costs at most \(m|F^+\setminus F^-|\) in dimension.
Identify a basis of the resulting solution space with columns over the twisted group algebra by acting on \(\delta_1\).
The equations are exact by faithfulness on that vector.
The range projection of these columns has compression trace at least the number of basis vectors on \(F\), and that trace equals \(|F|\) times its fiber rank.
This proves (1) on choosing \(F\) with boundary ratio sufficiently small.

Now choose \(S_0\) containing the image of the support of \(X\) and the identity.
Let \(X_{F,t}\) act from the \(n\) coordinates on \(F\) to the \(m\) coordinates on \(F^+\), by restricting inputs.
For every \(s>0\) compare the graph of \(X_{F,t}/s\) with that of \(X_t/s\).
The first graph is contained in the second and supported on these finite coordinate sets.
The compression of the full graph projection to the two sets has usual trace at most \(n|F|+m(|F^+|-|F|)\), since the trace per site summed on both blocks is \(n\).
The finite graph projection has usual trace \(n|F|\).
The nonnegative difference on the upper left blocks therefore gives
\[
  0\le \mathrm t_t((1+s^{-2}X_t^*X_t)^{-1})
       -\frac{\operatorname{Tr}((1+s^{-2}X_{F,t}^*X_{F,t})^{-1})}{|F|}
     \le m\frac{|F^+|-|F|}{|F|}=:\beta_F .                        \tag{10}
\]
Sending \(s\downarrow0\) gives the same comparison of nullities.

The finite matrix has Laurent polynomial entries in \(e^{it}\), so its normalized nullity is a constant \(c_F\) outside finitely many characters by the maximal minors.
Along a Følner sequence \(\beta_F\rightarrow0\), hence \(\nu(t)\) is a common value \(c=\lim c_F\) off a countable union of finite sets.
The same comparison, first for fixed \(F\) and then along the sequence, gives \(\lim_{t\rightarrow a,\ t\ne a}\nu(t)=c\) at every \(a\).
For fixed \(F,a\) every positive singular value sufficiently near \(a\) through \(t\ne a\) is bounded below by \(c' d^l\) for some \(c'>0\) and nonnegative integer \(l\).
Indeed use the order of vanishing of one nonzero maximal minor and a uniform norm bound for the other singular values, with the zero matrix case vacuous.
For \(k>l\) take \(s=d^k\) in (10) and pass to the limit.
The upper left graph trace at order \(k\) is at most \(c_F+\beta_F\), and dominates \(\mathrm t_a(P_{k+1})\), itself at least \(c\).
Let \(F\) run along the sequence to obtain the asserted decrease to \(c\).
Finally every weak cluster point of the actual kernel projections lies under each \(P_{k+1}\) by the intermediate thresholds.
Equality with their meet follows from the limiting trace \(c\) on every group basis vector, giving strong convergence as before.

## Current assessment

[Selected decision](#decision-reviewed-rectangular-lifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:43 |
| status | open |
| reason | The rectangular recursion, one-pair bounds and all-order limits including the amenable case await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Solution hypotheses, graph and spectral limits, group criteria, amenable quotients and individual systems. |
| argument | [Argument](#argument) | Lifting powers, ranges of pairs, estimates with a deficit, the rectangular recursion, adjacent orders and finite compressions. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Dimensions of coordinate images, triangular estimates and the rank of the image of a kernel on affiliated columns. |
| dependency | [C1080](Yin_C_A1080_v1.md#decision-reviewed-central-scales) | Fiber conventions, local algebra and estimates on the evaluation ideal, integration, two-level matrices and group deductions. |
| dependency | [C1083](Yin_C_A1083_v1.md#decision-reviewed-critical-graphs) | Graphs, measure approximation across fibers and consequences of strong convergence for spectral measures and intermediate projections. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Matrix regularity and rank continuity of relative inverses in the rank closure, using only the argument for a finite tracial algebra. |
| dependency | [AP18](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Spectral calculus, affiliated operators and matrix amplification in a finite tracial von Neumann algebra. |

### Decision reviewed-rectangular-lifts

| Field | Value |
| --- | --- |
| date | 2026-12-21T12:52 |
| status | proved |
| reason | The recursion needs only generation of the specified kernels up to arbitrarily small dimension loss. A single pair gives the stated two inequalities even without that condition. Finite compressions give uniform control in the amenable case. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Solution hypotheses, graph and spectral limits, group criteria, amenable quotients and individual systems. |
| argument | [Argument](#argument) | Lifting powers, ranges of pairs, estimates with a deficit, the rectangular recursion, adjacent orders and finite compressions. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Dimensions of coordinate images, triangular estimates and the rank of the image of a kernel on affiliated columns. |
| dependency | [C1080](Yin_C_A1080_v1.md#decision-reviewed-central-scales) | Fiber conventions, local algebra and estimates on the evaluation ideal, integration, two-level matrices and group deductions. |
| dependency | [C1083](Yin_C_A1083_v1.md#decision-reviewed-critical-graphs) | Graphs, measure approximation across fibers and consequences of strong convergence for spectral measures and intermediate projections. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Matrix regularity and rank continuity of relative inverses in the rank closure, using only the argument for a finite tracial algebra. |
| dependency | [AP18](../audits/literature/Miy26/Yin_U004.md#miy26-u004) | Spectral calculus, affiliated operators and matrix amplification in a finite tracial von Neumann algebra. |
| review | [R1044](../audits/reviews/Yin_R_A1044_v1.md#finding) | The three choices of ring, loss estimate, higher order limits, group deductions and punctured limit for an amenable quotient. |
