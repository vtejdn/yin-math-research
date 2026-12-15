---
author: Yin
---

# Independent additive colors and nested inverses without logarithmic growth tests

<a id="statement"></a>
## A full sequence including singular sizes

Use [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc), with any coupling of sizes.
Partition the colors into \(W_1,\ldots,W_g\) and \(V_1,\ldots,V_l\), \(g\ge1\).
Take a scalar output \(F\) formed from the \(V\)'s and complex matrix constants by sums, products, adjoints and [arbitrarily nested Moore–Penrose inverses](Yin_C_F0477_v1.md#statement), including rectangular operations of compatible sizes.
No injectivity is required at a Moore–Penrose node.
Ordinary inverses at injective free nodes may always use exact inversion on success and Moore–Penrose on failure.
Write
\[
        Y_n=\sum_{j=1}^g c_j W_j,\qquad \sum_j |c_j|^2=1,\qquad
        X_n=Y_n+F_n,\qquad x=\sum_j c_j s_j+f,\quad f=F(v)
\]
where \(s,v\) together are free standard semicirculars in a finite tracial algebra with faithful normal tracial state.
The free expression uses the affiliated inverses on the indicated supports.

Use \(F_n=F(V)\), or any measurable modification satisfying
\[
         \frac1n\#\{i:s_i(F_n-F(V))>\epsilon\}\to0\quad
             \text{almost surely for every }\epsilon>0 .              \tag{1}
\]
Require joint independence of \((F_n,\operatorname{diag}Y_n)\) from all the additive strict upper entries at each size.
In particular auxiliary choices using the \(V\)'s, diagonals and independent randomness are allowed.
This covers arbitrary changes on subspaces of dimension \(o(n)\) and changes of vanishing operator norm.
See below for choices of regularized inverses, including arbitrary positive speeds in the injective case.

With \(\mu_n\) the eigenvalue probability counting algebraic multiplicities, \(\mu\) the Brown probability of \(x\), and \(U_\lambda(z)=\int\log|z-y|\,d\lambda(y)\), put
\[
     r_n=\int\log^+|y|\,d(\mu_n-\mu)(y),\qquad
              B_n=\operatorname{diag}Y_n+F_n .
\]
Almost surely on one event through all sizes,
\[
 \begin{split}
     &\mu_n\Rightarrow\mu,\qquad
                U_{\mu_n}-r_n\longrightarrow U_\mu
                   \quad\text{in every }L^p_{\rm loc},\quad 1\le p<\infty,\\
     &\operatorname{dist}\!\left(r_n,
        [0,(n^{-1}J^+(B_n)-\tau\log^+|f|)^+]\right)\to0,\qquad
                          J^+(B_n)=\sum_i\log^+s_i(B_n).
 \end{split}                                                           \tag{2}
\]
There is no growth hypothesis on \(J^+(B_n)\), the diagonal entries or any inverse.
The mean measures converge weakly and each fixed disk norm of the centered error tends to zero in every positive finite moment.
Ordinary potential convergence in any one such norm is equivalent to \(r_n\to0\) in the same mode, for almost sure convergence, convergence in probability and each specified positive finite moment.
In particular \(J^+(B_n)/n\to\tau\log^+|f|\) almost surely suffices for the almost sure conclusion without centering.

At every \(z\in\mathbb C\), \(U_\mu(z)=\tau\log|x-z|\) is finite and the potential is globally 1-Lipschitz.
The bounds \(\mu(\overline D(z,r))\le r\) and \(\tau(\mathbf1_{[0,r]}(|x-z|))\le2r\) hold for all \(r>0\).
For \(\rho=\sum_j c_j^2\) with \(|\rho|<1\), the Brown density is bounded by \(1/(\pi(1-|\rho|^2))\) and the gradient of its potential has Lipschitz constant at most \(1/(1-|\rho|)\).
An arbitrary nonzero scale on the additive term is handled by dividing the whole expression by the scale and transforming the output accordingly.
These conclusions remove the [earlier two growth tests](Yin_C_F0461_v1.md#statement) and include the [rational tiers](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with a separate additive color.

<a id="node"></a>
## Exact criterion at one inverse node

Here convergence in measure of a matrix difference means the pathwise singular test (1), also at any fixed rectangular dimensions in channels.
Within \(F\), let \(Q_n\) be the evaluation of an input to a Moore–Penrose node using the exact Moore–Penrose choices at every preceding step.
Suppose the actual modified input \(P_n\) differs from \(Q_n\) by a term tending to zero in measure almost surely.
Use the singular value decomposition of \(P_n\) with the directions reversed to form an output \(I_n\) by applying a function \(\phi_n\) to the singular values, where
\[
      \phi_n(0)=0,\qquad
             \phi_n(u)\to 1/u\quad\text{uniformly on each compact
                         subinterval of }(0,\infty)
\]
almost surely.
Use measurable choices, allowing random functions.
Then on the probability-one input event the following are equivalent pathwise.

1. \(I_n-Q_n^\dagger\) tends to zero in measure.
2. The singular laws of \(I_n\) converge weakly to the free Moore–Penrose output's singular law.
3. Counting the shorter singular list of length \(n\min(p,q)\) for input channels \(p\)-by-\(q\), for every \(\epsilon>0\)
\[
       \lim_{\delta\downarrow0}\limsup_n n^{-1}
          \#\{i:s_i(P_n)\le\delta,\ |\phi_n(s_i(P_n))|>\epsilon\}=0 .    \tag{3}
\]

For maximal free rank \(\min(p,q)\), (3) is automatic.
It also holds whenever the rank of \(P_n\) divided by \(n\) tends to the free rank, including \(P_n=Q_n\).
In particular at these nodes one may use arbitrary vanishing positive cutoffs \(t_n\), however fast, for either of
\[
       \phi_n(u)=u/(u^2+t_n),\qquad
       \phi_n(u)=\mathbf1_{\{u>t_n\}}/u\quad (u>0).
\]
One can switch with exact Moore–Penrose, requiring the cutoff limits only where used.
The rule can be applied successively, and (3) at each modified inverse, including a subsequent exact inversion of a modified input, suffices for (1).
It is a criterion for that inverse itself.
An outer expression can discard its errors.

<a id="proof"></a>
## Comparison with the exact Moore–Penrose expression

Use the [simultaneous rank and singular laws](Yin_C_F0477_v1.md#arrays).
They apply to \(F(V)\) and also to \(Y_n+F(V)-zI\) for every \(z\).
The free \(f,x\) have finite positive logarithms and the [affiliated Brown identities](Yin_C_F0394_v1.md#proof) apply.
The diagonal of \(Y_n\) tends to zero in measure almost surely by (D-trunc) on the finitely many colors and bounded differences for the independent truncated squares, as in the [diagonal removal argument](Yin_C_F0461_v1.md#proof).

Convergence of a difference in measure is equivalent to a decomposition as a term of rank \(o(n)\) plus a term of vanishing norm.
Indeed cut the singular values at sufficiently slowly decreasing positive thresholds, and conversely use interlacing.
It therefore preserves weak singular comparison by the rank and norm inequalities.
Consequently \(B_n\) has weak singular limit \(|f|\) and \(X_n-zI\) has weak singular limit \(|x-z|\) almost surely, referring to their normalized spectral probabilities.
The assumed independence allows the [unrestricted additive comparison](Yin_C_F0475_v1.md#statement) and its [Brown conclusion](Yin_C_F0475_v1.md#transfer).
They give (2) and all stated moment and scalar criteria.
The [resolvent bounds in the limit](Yin_C_F0476_v1.md#limit) give the potential and mass assertions, including the density and gradient when \(|\rho|<1\).

<a id="test"></a>
## Testing the small singular values of the modified input

Work on a path with the input convergences, so the singular laws of \(Q_n,P_n\) converge weakly to the same prescribed singular law, and \(\operatorname{rank} Q_n/n\to r\), the free rank.
Use shorter lists, dividing counts by \(n\).
This convention removes only a fixed zero contribution from domain singular counts and fixes the total mass to \(\min(p,q)\).
In the reverse direction of the rectangular map the same shorter length applies.
The singular laws of \(Q_n^\dagger\) also have their stated limits.
In particular 1 implies 2.

Suppose 2 holds.
At every positive continuity level \(u\) for the limiting output counts the mass above \(u\) is the limiting input mass on \((0,1/u)\), by polar decomposition.
For any compact interval in \((0,1/u)\) with continuity endpoints for the limiting input, the corresponding singular values of \(P_n\) all contribute above \(u\) eventually.
Exhaust this open interval by such intervals.
The contribution above \(u\) from input values at most \(\delta\), as \(n\to\infty\) then \(\delta\downarrow0\) in upper limit, must therefore vanish.
Taking one such \(u<\epsilon\) proves (3).

For 3 implies 1, use for each fixed \(t>0\)
\[
                       R_t(M)=(M^*M+tI)^{-1}M^* .
\]
Then \(R_t(P_n)-R_t(Q_n)\to0\) in measure.
Indeed it is a block of the difference of the resolvents at \(i\sqrt t\) of the Hermitian doublings with top right blocks \(P_n,Q_n\).
The resolvent identity preserves a small rank error up to a factor two in rank and costs at most \(1/t\) for a norm error, uniformly without a norm bound on either input.

Both \(I_n-R_t(P_n)\) and \(Q_n^\dagger-R_t(Q_n)\) tend to zero in measure in the iterated limit, first in \(n\) then as \(t\downarrow0\).
For precision fix a singular error tolerance and a mass tolerance.
By tightness, inputs above some large \(K\) cost less than the mass tolerance in upper limit.
Below a sufficiently small \(\delta>0\) the outputs of \(I_n\) exceeding half the error tolerance cost arbitrarily little by (3).
This holds also for \(Q_n^\dagger\) since the input positive mass below \(\delta\) tends to zero in that iterated sense by rank convergence and weak convergence.
For any input with convergent rank of the stated value, this gives convergence of the mass at zero and hence this assertion by first taking continuity points \(\delta\downarrow0\).
This proves also the automatic cases of (3), since for maximal free rank weak convergence forces the rank limit.

On the small interval the regularized scalar \(v/(v^2+t)\) needs a further check when \(P_n\) has extra positive singular values.
For each fixed \(t>0\) it is below half the tolerance on a sufficiently small interval about zero.
From there up to \(\delta\), the upper limit of the normalized count is bounded by the limiting input mass of \((0,\delta]\), by weak convergence on a closed interval separated from zero.
This bound is independent of \(t\) and arbitrarily small by choice of \(\delta\).
On \([\delta,K]\) use the two uniform scalar approximations to \(1/v\).
All comparisons within each difference use the same singular directions of its input.
Summing the three differences by the small rank and small norm characterization, first making \(t\) small and fixed, proves 1.

For successive steps, exact expression values have tight singular laws.
This remains true after errors tending to zero in measure.
Sums and adjoints preserve such comparison, and products do as well.
For products cut factors in norm at a large fixed level at arbitrarily small rank cost, and use the norm part of the errors on the bounded factors, as in the singular comparison argument above.
Equivalently split each exact factor into a bounded part and a small relative rank part, and use the same bounded part plus the norm error for its modification.
Thus (3) can be used recursively as claimed.

<a id="example"></a>
## What goes wrong at a free kernel after an inner change

Even scalar constant nodes illustrate the issue.
Use an inner inverse of \(I\), subtract \(I\), then take an outer Moore–Penrose inverse.
The exact expression is zero.
Replacing the first inverse by \(R_t(I)\) changes the input of the last node to \(-t(1+t)^{-1}I\), tending to zero in norm.
Replacing its inverse also by \(R_t\) gives
\[
                 -\frac{1+t}{t+(1+t)^2}\, I\longrightarrow-I.
\]
Thus (3) fails there and the additive conclusion for the intended free target can fail.
Indeed use one real coefficient \(c_1=1\).
The eigenvalues are those of the Hermitian input shifted by the displayed scalar, so the weak limit is the semicircle shifted by \(-1\), by the selfadjoint comparison.
This is different from the intended semicircle.

## Current assessment

[Selected decision](#decision-nodes-reviewed)

## Assessment history

### Decision nodes-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:24 |
| status | open |
| reason | The two singular comparisons hold even with arbitrary nested Moore–Penrose choices in the exact expression. A count on the small singular values detects when a modified inverse still has the same limit in measure. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Additive output](#statement) | Independence, arbitrary inverse heights, weak and potential convergence and regularity. |
| argument | [Transfer](#proof) | Removing ordinary diagonals, arbitrary measure errors and use of the additive theorem. |
| support | [Node criterion](#node) | Three equivalent conditions, automatic cases and recursive use. |
| support | [Small singular values](#test) | Reversed singular directions, fixed regularizer and propagation through products. |
| support | [Nested counterexample](#example) | An inner regularization destroys an exact kernel and the additive limit changes. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and truncated hypotheses. |
| dependency | [Arbitrarily nested Moore–Penrose inverses](Yin_C_F0477_v1.md#statement) | Definition of the nested expressions. |
| dependency | [Earlier two growth tests](Yin_C_F0461_v1.md#statement) | Earlier two logarithmic growth tests. |
| dependency | [Rational tiers](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Independent additive part of the rational problem. |
| dependency | [Simultaneous rank and singular laws](Yin_C_F0477_v1.md#arrays) | Simultaneous rank and singular limits, including Hermitian inputs. |
| dependency | [Affiliated Brown identities](Yin_C_F0394_v1.md#proof) | Free logarithms and Brown probability. |
| dependency | [Diagonal removal argument](Yin_C_F0461_v1.md#proof) | Truncated diagonal estimates and rank plus norm comparison. |
| dependency | [Unrestricted additive comparison](Yin_C_F0475_v1.md#statement) | Common interval and arbitrary heights. |
| dependency | [Brown conclusion](Yin_C_F0475_v1.md#transfer) | Almost-sure weak comparison, centered moments and scalar equivalence. |
| dependency | [Resolvent bounds in the limit](Yin_C_F0476_v1.md#limit) | Lipschitz and density consequences under the shifted singular comparison. |

### Decision nodes-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T23:30 |
| status | proved |
| reason | Independent inspection confirms the transfer for exact expressions and the necessary and sufficient local criterion for a modified inverse. The example tests persistence of a zero in a composition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Additive output](#statement) | Independence, arbitrary inverse heights, weak and potential convergence and regularity. |
| argument | [Transfer](#proof) | Removing ordinary diagonals, arbitrary measure errors and use of the additive theorem. |
| support | [Node criterion](#node) | Three equivalent conditions, automatic cases and recursive use. |
| support | [Small singular values](#test) | Reversed singular directions, fixed regularizer and propagation through products. |
| support | [Nested counterexample](#example) | An inner regularization destroys an exact kernel and the additive limit changes. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, scaling and truncated hypotheses. |
| dependency | [Arbitrarily nested Moore–Penrose inverses](Yin_C_F0477_v1.md#statement) | Definition of the nested expressions. |
| dependency | [Earlier two growth tests](Yin_C_F0461_v1.md#statement) | Earlier two logarithmic growth tests. |
| dependency | [Rational tiers](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Independent additive part of the rational problem. |
| dependency | [Simultaneous rank and singular laws](Yin_C_F0477_v1.md#arrays) | Simultaneous rank and singular limits, including Hermitian inputs. |
| dependency | [Affiliated Brown identities](Yin_C_F0394_v1.md#proof) | Free logarithms and Brown probability. |
| dependency | [Diagonal removal argument](Yin_C_F0461_v1.md#proof) | Truncated diagonal estimates and rank plus norm comparison. |
| dependency | [Unrestricted additive comparison](Yin_C_F0475_v1.md#statement) | Common interval and arbitrary heights. |
| dependency | [Brown conclusion](Yin_C_F0475_v1.md#transfer) | Almost-sure weak comparison, centered moments and scalar equivalence. |
| dependency | [Resolvent bounds in the limit](Yin_C_F0476_v1.md#limit) | Lipschitz and density consequences under the shifted singular comparison. |
| review | [Independent review](../audits/reviews/Yin_R_F0482_v1.md#finding) | The noise hypothesis, both comparisons, centering, node criterion, scaling and example, using the separately reviewed nested expression theorem. |
