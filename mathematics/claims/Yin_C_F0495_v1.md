---
author: Yin
---

# Recovering a pencil vector from one scalar observation on any positive fraction

<a id="statement"></a>
## Common axes and selectable observations

Use a [strictly expanding tuple over an algebraic curve](Yin_C_F0493_v1.md#statement) of size \(q\) with active noise, with notation \(A_j,F,p,C_j,b\) there.
Thus \(C_j\) uses \(q\) identical copies of \(A_j\) and \(b\) observes their trace.
Take [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) \(W_j\) under (L-off) and (D-trunc), with any coupling across sizes.
For any omitted sites \(T_*\subseteq[n]\), write \(O=T_*^c\), and put
\[
 \begin{split}
       M(\omega)&= I_O\otimes C_0(\omega)+
                       \sum_{j=1}^g W_{j,O,O}\otimes C_j(\omega),\\
       \mathcal J&=\sum_j\operatorname{ran} W_{j,O,T_*}
                                             \subseteq\mathbb C^O .
 \end{split}
\]
Here and below two site subscripts specify a submatrix.
Use sheet points \(\omega\) over any fixed compact set off a fixed finite exceptional set of base points.
No exceptional points depend on the arrays.
This permits [ordinary equations with corrections](Yin_C_F0416_v1.md#statement) of arbitrary size in the indicated range.

Fix \(0<\eta<1\) and \(\alpha>0\).
The finite set can depend on \(\eta\).
For every sufficiently small fixed \(\theta>0\) there are \(\delta>0\) and \(C<\infty\) such that almost surely eventually the following holds simultaneously for every \(T_*\) with \(|T_*|\le\delta n\).

There is **one** set \(S\supseteq T_*\), of size at most \(2\theta n\).
For every \(J\subseteq O\) with \(|J|\ge\eta n\) and every subspace \(U\subseteq\mathbb C^J\) there is a subspace \(U'\subseteq(\mathbb C^p)^O\), independent of \(\omega\), with
\[
                        \dim U'\le C n^\alpha\dim U,                   \tag{1}
\]
such that for every \(x\in(\mathbb C^p)^O\), writing \(w_i=b x_i\),
\[
 \operatorname{dist}\big(x,(\mathbb C^p)^{S\cap O}+U'\big)
 \le e^{C(\log n)^2}\left(
    \operatorname{dist}(M(\omega)x,\mathcal J\otimes\mathbb C^p)
                 +\operatorname{dist}(w|_J,U)\right) .                 \tag{2}
\]
Spaces on subsets are extended by zero when necessary.
The set \(S\) can also contain any prescribed initial set of at most \(\lfloor\theta n\rfloor/2\) sites including \(T_*\) and the sites where any diagonal entry has modulus above one, if such an initial set is specified.
All these choices may use the whole sample.
There is no size bound on \(x\) or the coefficients producing the correction in \(\mathcal J\otimes\mathbb C^p\).

For example, take any number of \(q\)-channel vectors \(y_a\) satisfying the original single-copy equations up to the indicated range and errors \(\epsilon_a\).
Given arbitrary scalars \(c_{la}\), use \(\sum_a c_{la} y_a\) as copy \(l\).
The second observation in (2) is then of the single scalar array
\[
                      w_i=\sum_{a,l} c_{la}(y_{a,i})_l .
\]
The first distance is at most \(\sum_{l,a}|c_{la}|\epsilon_a\).
Thus (2) controls all these vector combinations at once, even with coefficients depending on the level and vectors.
Taking \(U=0\) shows that a combination with substantial mass outside \(S\) and sufficiently small errors must give a detectable scalar on all but fewer than \(\eta n\) ordinary sites, with the loss in (2) and the factor \(\sqrt n\) for a uniform pointwise threshold.
For many families one can add their spaces \(U'\), paying the coordinate space on \(S\) only once.

This is a partial-observation variant of [adaptive channel recovery](Yin_C_F0490_v1.md#statement) for one pencil, with more specific correction ranges.
It addresses the [almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) and develops the [proposal to eliminate moving exceptional sites](../ledger/Yin_L_F0080_v14.md#target).
It does not require a lower bound for the least singular value.

<a id="omissions"></a>
## Keeping the omitted columns as free variables

Choose \(0<\rho<\min(\eta/3,1/4)\) and use the [fixed maps and identities (1)](Yin_C_F0493_v1.md#statement) for this \(\rho\).
Use their regular compact sets, also removing the finitely many base points needed so that the joint noise map \(u\mapsto(C_j(\omega)u)_j\) is uniformly bounded below, by [strict expansion and duality](Yin_C_F0424_v1.md#pairs).
Keep only a subset of the observation sites of size \(\lceil\rho n\rceil\), restricting \(U\) as well.
Use \(J,U\) for these restrictions in the proof.

We first extend the [two-type test (1)–(3)](Yin_C_F0494_v1.md#statement).
For \(i\in O\) use inputs \(v_i\) as in that test and observe \(T v_i\) on \(J\), where \(T\) denotes the fixed linear map.
Omit the outputs on \(T_*\), and on \(O\) take
\[
 P_{s(i)}\left(D v_i+\sum_j\sum_{l\in O}W_{j,il} B_j v_l
                          +\sum_j\sum_{l\in T_*} W_{j,il} f_{j,l}\right)
\]
as first output, with arbitrary extra variables \(f_{j,l}\in H\).
Denote the total map by \(A\).
For every fixed \(\theta>0\), if \(\delta\) is sufficiently small, outside exponentially small failure, for every allowed \(T_*,J\) there exist \(R\subseteq O,\ |R|\le\theta n\) and \(L_J\) of norm at most \(n^2\) such that
\[
                         v_{O\setminus R}=L_J A(v,f) .                 \tag{3}
\]
No assertion is made on recovering \(f\).

Here are the details of the extension.
Run the [cap reduction](Yin_C_F0494_v1.md#cap) on the ordinary sites with count \(\theta n/8\), taking the top \(\lfloor\delta_1 n\rfloor\) sites \(F_0\) there.
Use the [rectangle estimate](Yin_C_F0428_v1.md#rows) with the additional \(g|T_*|\dim H\) variables supported on \(T_*\), normalized by the same factor as the columns on \(F_0\).
It still uses the count on \(F_0\) only and tests rows in \(J\setminus F_0\).
The choices of the three disjoint sets of columns and rows \(T_*,F_0,I\) cost at most \(4^n\) and the exponent 10 suffices.
Take \(\delta_1\) sufficiently small, then \(\delta\le\delta_1\) small enough for the dimension requirement.
Contributions outside \(F_0\cup T_*\) use the same leakage estimate.
This supplies a cap after normalization off \(F_0\cup T_*\).

In the [projection argument](Yin_C_F0494_v1.md#ranks), declare \(T_*\) to be of type zero for the budget on \(n\) sites.
Use \(F=F_0\cup T_*\), so no capped site or new column comes from \(T_*\).
The missing rows are projected away on \(F\).
Include the old images of all the free columns from \(T_*\) in the spaces removed, at cost at most \(g\delta n\dim H\), using their zero-diagonal matrices since the missing rows are removed.
These images are frozen with the old data.
There is space for this term in the \(\zeta n/2\) budget for the second and third items by decreasing \(\delta_1,\delta,\tau\) before the cap is determined.
The annihilation of the two types of planes may still use the entire old matrix, including the fictitious type zero columns on \(T_*\).
Thus the drift identity and the lower covariance estimate persist.
The [row comparison](Yin_C_F0494_v1.md#cross) is unchanged, with the extra factor at most \(2^n\) for \(T_*\) covered by exponent 12.
The [Gaussian proof for the inverse](Yin_C_F0494_v1.md#inverse) uses the resulting spread exclusion on ordinary sites, counting only the \(v\) blocks of the inverse and kernel projection of \(A\).
The rank of \(A\) is still \(O(n)\).
This proves (3).

<a id="lift"></a>
## Recovery up to an exceptional set depending on the observed sites

For \(i\in J\) take \(v_i=Y(\omega)x_i\), and for other ordinary sites take \(v_i=\pi_{V_0}Y(\omega)x_i\).
The noise images on each input are unchanged by the latter projection.
The omitted drift there is removed by \(P_0\).
The first output with \(f=0\) is therefore the sitewise projection of \(Z(\omega)M(\omega)x\), with \(Z\) acting separately on the channel vectors.
Use \(f\) to subtract the image of the nearest vector in \(\mathcal J\otimes\mathbb C^p\) before those projections.
The second output is \((u(\omega) w_i)_{i\in J}\).
Thus, writing \(\epsilon\) for the sum of the two distances on the right of (2) before restricting the observations,
\[
        \operatorname{dist}\left(A(v,f),\,0\oplus(U\otimes L)\right)
                                                        \le C\epsilon .
\]
Here \(L\) is the fixed target of \(T\).
Apply (3).
On all recovered coordinates apply \(\pi_{V_0}\) and then the same uniformly bounded left inverse of \(\pi_{V_0}Y(\omega)\).
To obtain a common space over the parameters, take the span of the images of \(L_J(0\oplus(U\otimes L))\) under all constant channel maps \(V\to\mathbb C^p\), applied identically at each recovered site.
Only a fixed number of basis maps are needed.
This gives a space \(V'\) of dimension at most \(C\dim U\) with
\[
                    \operatorname{dist}\big(x,(\mathbb C^p)^R+V'\big)
                                                       \le C n^2\epsilon.
                                                                         \tag{4}
\]
In particular \(R\) can be fixed before the point, vector and discrepancies are known.

<a id="exterior"></a>
## A common set with an arbitrary fixed reduction factor

Fix an integer \(a\ge2\), to be taken large, then take \(\theta\) small depending on \(a\) and the fixed sizes.
Write \(m=\lfloor\theta n\rfloor\).
We need the following version of the [common exterior estimate](Yin_C_F0399_v1.md#proof).
With exponentially small failure, for each initial set of size at most \(m/2\) there is \(S\) containing it, of size at most \(2m\), such that for every \(E\subseteq S^c,\ 1\le l\le m,\ l\le |E|\le a l\), writing \(F_1=S\cup E\), we have
\[
      \|H_{F_1} Z\|_{\rm HS}^2\ge c l\,u_l(Z;E)^2,\qquad
      H_{F_1} z=\sum_j W_{j,F_1^c,F_1} z_j .                            \tag{5}
\]
Here \(z\) has \(g\) scalar components per site on \(F_1\), \(Z\) is any matrix of such columns, and \(u_l\) is the \(l\)-th largest site block Hilbert–Schmidt norm on \(E\).
The constant \(c\) may depend on \(a,\theta\).

Indeed first consider every support \(F_1\) of size at most \((a+2)m\).
For all \(z\) having at least \(m/(4a)\) sites of norm at least \(1/2\), we have \(\|H_{F_1}z\|^2\ge c' n\) for some \(c'>0\).
Use the rectangle estimate above on \(\lfloor n/8\rfloor\) exterior rows at exponent 10 with arbitrary scalar inputs \(z_j/\sqrt n\) on the support.
The dimension is at most \(g(a+2)m\), sufficiently small for this test.
Use count \(\theta n/(8a)\) and threshold \(1/(2\sqrt g)\) before the \(1/\sqrt n\) scaling.
Sum over the possible supports and rows.

Start at the given initial set and enlarge it by violating \(E\)'s in (5), normalizing each witness to \(u_l=1\).
At the first time the number of added sites reaches \(m\) the final support has size at most \((a+2)m\) and
\(m/a\le\sum l\le(a+1)m\).
Sum the zero-extended witness matrices applied to independent standard complex Gaussian column vectors, one per witness.
On at least \(m/a\) distinct added sites the expected squared norm is at least one.
Each has norm at least \(1/2\) with probability at least \(9/32\) by the second moment bound used for (3).
Taking just \(\lceil m/a\rceil\) such sites, the probability of at least \(m/(4a)\) successes is bounded below by a positive absolute constant by expectation.
Yet outside the final support the expected squared norm of the output is at most \(c\sum l\), since dropping rows can only lower the norms and the Gaussian vectors are independent.
For \(c\) small enough this contradicts the preceding uniform estimate.
Thus the enlargement stops before adding \(m\) sites and proves (5).

Use as initial set \(T_*\) together with all large diagonal sites, or the prescribed initial set.
The former fits eventually almost surely by (D-trunc) and concentration for \(\delta<\theta/4\).
We also have \(\|W_{j,S^c,S^c}\|\le n^3\) eventually almost surely, since each zero-diagonal part has expected squared Hilbert–Schmidt norm \(n-1\), so the probabilities for exceeding \(n^2\) in norm are summable.

<a id="iteration"></a>
## Reducing the additional exceptions

Fix this \(S\) independently of \(J,U\).
Start with \(E=R\setminus S\) and \(V'\) as in (4).
At any stage suppose
\[
       \operatorname{dist}(x,(\mathbb C^p)^{(S\cap O)\cup E}+V')
                                    \le \epsilon',\qquad
                                    \epsilon'\ge\epsilon .
\]
If \(E\ne\varnothing\) take \(l=\lceil |E|/a\rceil\) and \(F_1=S\cup E\).
Write \(H_1=H_{F_1},\ P=H_1^\dagger,\ Q_1=\pi_{\ker H_1}\).
As in the [exterior inverse construction](Yin_C_F0434_v1.md#inverse), apply (5) to \([P,tQ_1]\).
Since \(H_1 P\) is an orthogonal projection, the squared norm on the left is at most \(n\).
Taking \(t\) sufficiently large, outside a fixed \(E'\subset E\) of size less than \(l\), the site blocks on \(E\) of \(Q_1\) vanish and those of \(P\) have Hilbert–Schmidt norm at most \(\sqrt{n/(c l)}\).
Thus on \(E\setminus E'\) the restriction of \(P H_1 z\) gives exactly that of \(z\), with restricted inverse norm at most \(n/\sqrt c\).
This holds also tensored with \(I_p\).

Let \(V'_0\) be the restriction of \(V'\) to \(F_1^c\).
On ordinary sites in \(F_1\) take \(z_{j,i}=C_j(\omega)x_i\).
On \(T_*\) choose \(z_{j,i}\) so the corresponding outputs subtract a nearest correction for \(M(\omega)x\) in (2).
The equation on \(F_1^c\) shows
\[
     \operatorname{dist}\big((H_1\otimes I_p)z,\,W\big)
                  \le C(1+n^3)\epsilon',\qquad
     W=\sum_{j=0}^g\sum_{u,v=1}^p
                       (X_j\otimes e_{uv})V'_0 ,
\]
where \(X_0=I_{F_1^c},\ X_j=W_{j,F_1^c,F_1^c}\) for \(j>0\) and \(e_{uv}\) are the channel matrix units.
Indeed the remaining part of the equation is a sum with these matrices applied to \(x|_{F_1^c}\), within \(\epsilon'\) of \(V'_0\).

Apply the restricted \(P\otimes I_p\) to \(W\), then take the span of images by constant maps from \((\mathbb C^p)^g\) to \(\mathbb C^p\) acting identically on every site in \(E\setminus E'\).
These include a uniformly bounded left inverse at each \(\omega\) of the combined \(C_j(\omega)\), \(j>0\).
Use the resulting subspace plus \(V'_0\), both extended by zero, in place of \(V'\).
This replaces \(E\) by \(E'\) at cost at most \(C(1+n)^4\) in precision and
\[
                           C_0=1+g(g+1)p^4
\]
in dimension.
The dimension factor is independent of \(a\).
The set size decreases by at least a factor of \(a\), so at most \(1+\log_a n\) steps suffice.
Choose \(a\) with \(\log_a C_0\le\alpha\) before fixing \(\theta\).
Using (4) for the initial dimension and precision proves (1) and (2).
All probability failures used at the fixed choices are summable, completing the almost-sure assertion.

## Current assessment

[Selected decision](#decision-recovery-reviewed)

## Assessment history

### Decision recovery-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:09 |
| status | open |
| reason | The two-type estimate with extra columns gives an exceptional set for each observation, then an exterior inverse reduces it while keeping common axes. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Partial scalar observations](#statement) | Simultaneous control on all sheets, with arbitrarily small dimension exponent. |
| argument | [Admissible corrections](#omissions) | Proof beginning with the extension to free omitted columns. |
| support | [Linear recovery](#lift) | Parameter-independent space for each observation set. |
| support | [Common axes](#exterior) | Arbitrary fixed factor in the supported exterior estimate. |
| support | [Successive inverse restrictions](#iteration) | Dimension and precision bookkeeping. |
| dependency | [Strictly expanding tuple over an algebraic curve](Yin_C_F0493_v1.md#statement) | Algebraic equations and weighted gain. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization and array hypotheses. |
| dependency | [Ordinary equations with corrections](Yin_C_F0416_v1.md#statement) | Application to the indicated range only. |
| dependency | [Adaptive channel recovery](Yin_C_F0490_v1.md#statement) | Related full observation result only. |
| dependency | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application only. |
| dependency | [Proposal to eliminate moving exceptional sites](../ledger/Yin_L_F0080_v14.md#target) | Motivation for common axes only. |
| dependency | [Strict expansion and duality](Yin_C_F0424_v1.md#pairs) | Uniform joint noise injectivity. |
| dependency | [Two-type test (1)–(3)](Yin_C_F0494_v1.md#statement) | Baseline two-type statement. |
| dependency | [Cap reduction](Yin_C_F0494_v1.md#cap) | Count off free columns. |
| dependency | [Rectangle estimate](Yin_C_F0428_v1.md#rows) | Simultaneous row tests for two uses. |
| dependency | [Projection argument](Yin_C_F0494_v1.md#ranks) | Dimension budget with extra columns. |
| dependency | [Row comparison](Yin_C_F0494_v1.md#cross) | Error exponents in the joint estimate. |
| dependency | [Gaussian proof for the inverse](Yin_C_F0494_v1.md#inverse) | Gaussian extraction of inverse rows. |
| dependency | [Common exterior estimate](Yin_C_F0399_v1.md#proof) | Exterior enlargement method. |
| dependency | [Exterior inverse construction](Yin_C_F0434_v1.md#inverse) | Reduction by the restricted inverse. |

### Decision recovery-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:15 |
| status | proved |
| reason | Free omitted columns preserve the projection surplus. The supported exterior estimate permits arbitrarily large fixed reduction factors and therefore arbitrarily small dimension exponents. Independent inspection verified both steps. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Partial scalar observations](#statement) | Simultaneous control on all sheets, with arbitrarily small dimension exponent. |
| argument | [Admissible corrections](#omissions) | Proof beginning with the extension to free omitted columns. |
| support | [Linear recovery](#lift) | Parameter-independent space for each observation set. |
| support | [Common axes](#exterior) | Arbitrary fixed factor in the supported exterior estimate. |
| support | [Successive inverse restrictions](#iteration) | Dimension and precision bookkeeping. |
| dependency | [Strictly expanding tuple over an algebraic curve](Yin_C_F0493_v1.md#statement) | Algebraic equations and weighted gain. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization and array hypotheses. |
| dependency | [Ordinary equations with corrections](Yin_C_F0416_v1.md#statement) | Application to the indicated range only. |
| dependency | [Adaptive channel recovery](Yin_C_F0490_v1.md#statement) | Related full observation result only. |
| dependency | [Almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application only. |
| dependency | [Proposal to eliminate moving exceptional sites](../ledger/Yin_L_F0080_v14.md#target) | Motivation for common axes only. |
| dependency | [Strict expansion and duality](Yin_C_F0424_v1.md#pairs) | Uniform joint noise injectivity. |
| dependency | [Two-type test (1)–(3)](Yin_C_F0494_v1.md#statement) | Baseline two-type statement. |
| dependency | [Cap reduction](Yin_C_F0494_v1.md#cap) | Count off free columns. |
| dependency | [Rectangle estimate](Yin_C_F0428_v1.md#rows) | Simultaneous row tests for two uses. |
| dependency | [Projection argument](Yin_C_F0494_v1.md#ranks) | Dimension budget with extra columns. |
| dependency | [Row comparison](Yin_C_F0494_v1.md#cross) | Error exponents in the joint estimate. |
| dependency | [Gaussian proof for the inverse](Yin_C_F0494_v1.md#inverse) | Gaussian extraction of inverse rows. |
| dependency | [Common exterior estimate](Yin_C_F0399_v1.md#proof) | Exterior enlargement method. |
| dependency | [Exterior inverse construction](Yin_C_F0434_v1.md#inverse) | Reduction by the restricted inverse. |
| review | [Independent review](../audits/reviews/Yin_R_F0499_v1.md#finding) | Full partial observation theorem, including sample-dependent omissions and the common enlargement. |
