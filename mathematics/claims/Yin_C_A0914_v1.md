---
author: Yin
---

# Implementing a cocycle with control of its singular tails

An upper triangular representation records a derivation between two unitary representations.
The invariant metric for this representation splits the extension.
We can use different metrics at different scales and assemble a single implementer with controlled moments, including orders below one.

## Statement

### Two representations

Let \(M\) be a von Neumann algebra with a faithful normal tracial state \(\tau\), write \(U=L^0(M)\), and let \(\pi,\rho:\Gamma\to\mathcal U(M)\) be unitary representations of any group.
Suppose \(b:\Gamma\to U\) satisfies
\[
           b(gh)=\pi(g)b(h)+b(g)\rho(h).
\]
Use \(N_x(s)=\tau(1_{(s,\infty)}(|x|))\).
The following conditions are equivalent.

1. For a single \(T\in U\),
   \[
                         b(g)=\pi(g)T-T\rho(g)\quad(g\in\Gamma).    \tag{1}
   \]
2. \(\lim_{s\to\infty}\sup_g N_{b(g)}(s)=0\).
3. For the linear extension \(b:\mathbb C\Gamma\to U\), the images of the unit ball for the full group \(C^*\)-norm are bounded in measure.

In 3 one may replace that norm by any algebra norm on \(\mathbb C\Gamma\) dominating both representation norms for which the group elements are uniformly bounded.
When \(\Gamma\) is countable one may also replace 2 by
\[
               \lim_{s\to\infty}\liminf_{n\to\infty}
                              \mathbb E N_{b(w_n)}(s)=0             \tag{2}
\]
for any one symmetric probability whose support generates \(\Gamma\), with \(w_n\) the product of \(n\) independent letters of this law.
If it holds for one such law, it holds for all of them.

### A mean and an implementer

Under these equivalent conditions there is one mean \(m\) on the bounded functions on \(\Gamma\) with the following property.
Set \(\eta(s)=m_g N_{b(g)}(s)\).
For every \(s_0>0\) one can choose a **single** solution \(T\) of (1) with
\[
                   N_T(128s)\le144\eta(s)\qquad(s\ge s_0).         \tag{3}
\]
The mean need not be invariant, and the solution in (3) may depend on the lower cutoff.

For every fixed \(0<p<\infty\), if \(K=\sup_g\tau(|b(g)|^p)<\infty\), one can thus choose a solution with
\[
                        \tau(|T|^p)\le145\cdot128^p K.              \tag{4}
\]
If all \(b(g)\) are bounded in operator norm by \(K_\infty<\infty\), a bounded solution exists with norm at most \(16 K_\infty\).
Conversely an implementer of finite moment of any of these orders gives a uniform bound of that order on the cocycle.
There is no assumption of amenability or finite generation.

### A norm test for derivations

Let \(D\) be a unital complex subalgebra norm dense in a unital \(C^*\)-algebra \(A\), let \(\pi,\rho:A\to M\) be unital star homomorphisms, and let \(b:D\to U\) be complex linear with \(b(xy)=\pi(x)b(y)+b(x)\rho(y)\).
Then
\[
  b\text{ is continuous from norm to measure}
     \quad\Longleftrightarrow\quad
  b(x)=\pi(x)T-T\rho(x)\quad(x\in D)
                   \text{ for some }T\in U.                        \tag{5}
\]
No involution on \(D\) or compatibility with an involution for \(b\) is required.
For comparison, [Ber, Chilin and Sukochev](../audits/literature/BCS14/readme.md#yin) deal with continuous derivations on an entire algebra of locally measurable operators.

## Argument

### Splitting an upper triangular representation

For \(s>0\) use the matrix algebra with normalized trace \(\tau_2\) and denote its tails by \(N^{(2)}\).
Put
\[
             L_s(g)=
             \begin{pmatrix}\pi(g)& b(g)/s\\0&\rho(g)\end{pmatrix}.
\]
It is a group representation in the affiliated units by the given identity, with \(b(e)=0\).
Removing the diagonal changes an operator by norm one and the off-diagonal has the original tail at scale \(s\) times half the mass.
In particular for \(t>1\)
\[
 \tfrac12 N_{b(g)}(s(t+1))\le N^{(2)}_{L_s(g)}(t)
           \le\tfrac12 N_{b(g)}(s(t-1)).
                                                                    \tag{6}
\]
These estimates hold also for \(L_s(g)^{-1}\), since \(b(g^{-1})=-\pi(g)^*b(g)\rho(g)^*\).
We use the [sum, product and rank bounds](Yin_C_A0766_v1.md#families-of-affiliated-matrices) for singular tails throughout.

Under condition 2, [C894](Yin_C_A0894_v1.md#decision-reviewed-stationary-metric) gives a positive affiliated unit \(H_s\) with \(L_s(g)^*H_s L_s(g)=H_s\).
Write \(H_s=S^* S\) with \(S=H_s^{1/2}\).
Let \(i_1,i_2\) denote the two column inclusions and \(h=i_1^*H_s i_1,\ k=i_1^* H_s i_2\).
In the polar decomposition \(S i_1=V h^{1/2}\) the partial isometry satisfies \(V^*V=I\) since \(S\) is invertible in the affiliated algebra.
Thus \(h\) is an affiliated unit.
The upper left and upper right entries of invariance give
\[
       \pi(g)^* h\pi(g)=h,\qquad
       \pi(g)^*\big(h b(g)/s+k\rho(g)\big)=k.
\]
It follows that \(T_s=s h^{-1}k\) solves (1).
The identity
\[
              T_s/s=i_1^* S^{-1} V V^* S i_2                       \tag{7}
\]
follows from \(S^{-1}V=i_1 h^{-1/2}\) and \(k=h^{1/2} V^*S i_2\).

Conversely (1) gives condition 3 in each stated norm by the two contraction bounds, using \(N_{b(x)}(2r)\le2 N_T(r)\) on that unit ball.
Condition 3 gives condition 2 by uniform boundedness of the group elements and scaling.
The equivalence with (2) follows from (6) at \(s=1\) and [C895](Yin_C_A0895_v1.md#a-single-walk) applied to the image group with the pushed-forward probability.
Existence of an invariant metric is equivalent to unitarizability via its square root, and yields (1) by the same upper entries.

For (5) continuity is equivalent to boundedness in measure of the image of the norm unit ball by scaling.
If it holds, the triangular map with \(s=1\) on \(D\) is a continuous unital homomorphism from norm to measure, since \(b(I)=0\).
By [C896](Yin_C_A0896_v1.md#two-completions) it extends to \(A\) and is similar by an affiliated unit to a star homomorphism.
Its two diagonal entries stay \(\pi,\rho\) and the lower left stays zero by continuity of corner compression.
The squared modulus of the similarity is invariant for the images of the unitaries of \(A\).
The upper entry argument supplies a single \(T\) on those unitaries and hence by linearity on their complex span, which is \(A\) by writing each self-adjoint contraction as the real part of a unitary.
Restriction to \(D\) proves the forward direction.
The converse follows from the same contraction bounds as before.

### One mean at every scale

Choose \(H_s\) to be the [normalized invariant metric of C873](Yin_C_A0873_v1.md#a-normalized-invariant-metric).
There is a mean \(m\), independent of \(s\), for which
\[
          m_g\big(I+H_s^{-1/2} L_s(g)^* L_s(g) H_s^{-1/2}\big)^{-1}
                  = I/2
                              \qquad(s>0).                          \tag{8}
\]
Indeed for any finite list of scales apply C873 and C894 in the finite direct sum of the corresponding algebras with equal trace weights, to the joint image group of \(\Gamma\).
It is bounded in measure by (6).
In each component the metric is invariant and satisfies the closed convex hull normalization, hence is the prescribed \(H_s\) by uniqueness.
The joint normalization supplies a single mean by taking a weak-star cluster point of finite convex combinations indexed by the original group as in [C873](Yin_C_A0873_v1.md#means-and-orbits).
Each equation is weak-star closed on the compact space of means by pairing with normal functionals.
The finite intersection property proves (8).

By [C895 (4)](Yin_C_A0895_v1.md#centers-for-tight-averages) for the mean in (8),
\[
         N^{(2)}_{S^{\pm1}}(4)
           = N^{(2)}_{H_s^{\pm1}}(16)
           \le 4m_g N^{(2)}_{L_s(g)^{\pm1}}(2)\le2\eta(s).
\]
For the negative sign the singular laws of the inverse and of its adjoint coincide by polar decomposition.
Cut \(S,S^{-1}\) separately at norm four in (7).
The norm of the resulting product is at most \(16\).
By telescoping, its difference from \(T_s/s\) has rank at most the sum of the two discarded ranks in **summed** trace, twice their normalized sum.
Thus
\[
                         N_{T_s}(16s)\le8\eta(s).                  \tag{9}
\]
In particular taking \(s=K_\infty>0\) gives the bounded assertion.
When \(K_\infty=0\) take zero.

### Joining the solutions

Consider the scales \(2^l s_0\), \(l=0,1,\ldots\).
For each interval \((2^{-j-1},2^{-j}]\), \(j\ge0\), attained by the values of \(\eta\) on this grid, retain the first scale with value there.
Also retain the first zero if there is one.
In increasing order denote the retained scales by \(r_i\) starting at \(i=0\), their values by \(e_i\), and the solutions from (9) by \(T_i'\).
Consecutive retained scales at least double.
Monotonicity and the geometric sum give \(\sum_{l\ge i}e_l\le4 e_i\), including a possible final zero.

Each difference \(T_{i+1}'-T_i'\) intertwines \(\rho\) with \(\pi\).
Cut it by its absolute value at \(16(r_i+r_{i+1})\) and write it as \(A_i+B_i\), where
\[
         \|A_i\|\le16(r_i+r_{i+1}),\qquad
         \operatorname{rk} B_i\le8(e_i+e_{i+1}).
\]
The rank bound follows from (9) and the sum inequality.
Both terms still intertwine, since the absolute value commutes with the right representation.
By the rank bound and [completeness in measure](../audits/literature/FK86/Yin_U001.md#measure-topology-interface),
\[
                            T=T_0'+\sum_i B_i
\]
is defined and solves (1).
For a retained index \(i\) we have
\(T-T_i'=-\sum_{l<i}A_l+\sum_{l\ge i}B_l\).
The first sum has norm at most \(48 r_i\) by growth of the scales.
The second has rank at most \(64 e_i\), since the join of all its output supports has at most that trace and contains the range of the limit.
Thus \(N_T(64 r_i)\le72 e_i\).
For each \(s\ge s_0\) take a grid point in \([s,2s)\) and its retained representative \(r_i\).
Then \(r_i<2s\) and \(e_i\le2\eta(s)\), giving (3).

For \(K<\infty\) the equivalence applies by the moment bound.
On every finite interval the integral of the decreasing function \(t\mapsto\eta(t^{1/p})\) is bounded by \(K\).
Indeed each lower sum is the mean of finite sums of tails for the individual \(g\), bounded by their full integrals.
This avoids interchanging a mean with an infinite integral.
For \(K>0\) take \(s_0^p=K\).
Integrating (3) and using the bound by one at smaller scales gives (4).
When \(K=0\) take zero.
The converse follows by integration of \(N_{b(g)}(2s)\le2N_T(s)\), with the ordinary triangle inequality for the bounded case.

## Current assessment

[Selected decision](#decision-reviewed-cocycle-splitting)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:21 |
| status | open |
| reason | Verify the triangular splitting, the single mean for the whole family of metrics and the simultaneous estimates above a cutoff. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary two unitary representations and affiliated cocycles, the countable walk test, all positive moment orders and continuous derivations between two star homomorphisms on a dense domain. |
| argument | [Argument](#argument) | Polar decomposition of a metric column, finite direct sums, resolvent tails with normalized trace, addition of cut intertwining differences, integration by finite lower sums and extension from a dense domain. |
| dependency | [C894](Yin_C_A0894_v1.md#decision-reviewed-stationary-metric) | Invariant metric for groups bounded in measure, including arbitrary groups. |
| dependency | [C873](Yin_C_A0873_v1.md#decision-reviewed-intrinsic-unitarization) | Uniqueness with the convex hull normalization, passage to a mean and application in finite direct sums. |
| dependency | [C895](Yin_C_A0895_v1.md#decision-reviewed-walk-test) | Single symmetric walk and averaged tail estimate for an arbitrary mean satisfying the center equation with tight inputs. |
| dependency | [C896](Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) | Extension and simultaneous conjugation of the triangular algebra homomorphism in the norm case. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and summation of tail losses with both trace conventions. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness of the affiliated algebra and continuous operations in measure. |
| support | [BCS14](../audits/literature/BCS14/readme.md#yin) | Comparison only with the full locally measurable algebra and its natural bimodule. |

### Decision reviewed-cocycle-splitting

| Field | Value |
| --- | --- |
| date | 2026-12-20T09:27 |
| status | proved |
| reason | The invariant metric column gives both the implementer and the required scale estimate. The same mean works for all scales by the normalization in finite direct sums. The rank cuts of intertwining differences give a single solution above a chosen cutoff. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arbitrary two unitary representations and affiliated cocycles, the countable walk test, all positive moment orders and continuous derivations between two star homomorphisms on a dense domain. |
| argument | [Argument](#argument) | Polar decomposition of a metric column, finite direct sums, resolvent tails with normalized trace, addition of cut intertwining differences, integration by finite lower sums and extension from a dense domain. |
| dependency | [C894](Yin_C_A0894_v1.md#decision-reviewed-stationary-metric) | Invariant metric for groups bounded in measure, including arbitrary groups. |
| dependency | [C873](Yin_C_A0873_v1.md#decision-reviewed-intrinsic-unitarization) | Uniqueness with the convex hull normalization, passage to a mean and application in finite direct sums. |
| dependency | [C895](Yin_C_A0895_v1.md#decision-reviewed-walk-test) | Single symmetric walk and averaged tail estimate for an arbitrary mean satisfying the center equation with tight inputs. |
| dependency | [C896](Yin_C_A0896_v1.md#decision-reviewed-continuous-maps) | Extension and simultaneous conjugation of the triangular algebra homomorphism in the norm case. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and summation of tail losses with both trace conventions. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Completeness of the affiliated algebra and continuous operations in measure. |
| support | [BCS14](../audits/literature/BCS14/readme.md#yin) | Comparison only with the full locally measurable algebra and its natural bimodule. |
| review | [R871](../audits/reviews/Yin_R_A0871_v1.md#finding) | Independent review of both representations, arbitrary groups, the symmetric walk, dense domains, both trace normalizations, the common mean and the integration argument. |
