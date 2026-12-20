---
author: Yin
---

# Deterministic sampling of the common spectral metric

One can test all coordinates of a finite commuting family on the fixed sequence of parameter vectors \((1,n,\ldots,n^{d-1})\).
The limit is independent of the spacing or accumulation of the parameters.
We prove the stronger description by linear subspaces and a sharp sum estimate for the exceptional directions.

## Statement

### Sublevel sets and convergence

Let \(X=(X_1,\ldots,X_d)\) be a commuting tuple of bounded elements in a von Neumann algebra with a faithful normal tracial state.
For every linear subspace \(L\subseteq\mathbb C^d\), denote by \(v_L\) the cost of the tuple of \(X_c=\sum_j c_j X_j\) taken over a basis of \(L\), in the sense of [C862](Yin_C_A0862_v1.md#a-single-direction).
This is independent of the basis since commuting bounded normal operators are jointly normal.
Here \(v_{\{0\}}=1,\ v_{\mathbb C^d}=v(X)\) and \(v_{\mathbb C c}=v(X_c)\).

For every finite real \(r\), the sublevel set
\[
                        \{c:v(X_c)\le r\}                           \tag{1}
\]
is a **finite** union of complex linear subspaces, possibly empty.
If \(c_n\in L\) eventually avoids every proper linear subspace of \(L\), in the sense of finitely many visits to each such subspace, then
\[
                         v(X_{c_n})\longrightarrow v_L.             \tag{2}
\]
The limit can be infinite.
For \(L=\mathbb C^d\) one may use \(c_n=(1,t_n,\ldots,t_n^{d-1})\) for any sequence of distinct complex numbers \(t_n\).

When \(v_L<\infty\), the normalized positive metrics \(G_c\) for the individual combinations and \(G_L\) for the family of a basis satisfy
\[
    \max_{\epsilon=\pm1}\|G_c^\epsilon-G_L^\epsilon\|_1
             \ \le\ 2\sqrt{\left(\frac{v_L+v(X_c)}2\right)^2-v(X_c)^2}
                         \qquad(c\in L).                             \tag{3}
\]
In particular along (2) both the metrics and their inverses converge in trace norm.

### A sharp bound on simultaneous losses

Assume \(v=v(X)<\infty\) and for the normalized common metric \(G\) assume \(Z=G-G^{-1}\in L^2\).
Let \(c_1,\ldots,c_k\) be a list in \(\mathbb C^d\) such that at most \(b\) entries, with multiplicity, lie in any one proper linear hyperplane.
Then
\[
             \sum_{i=1}^k (v-v(X_{c_i}))
                          \le \frac{b}{8}\,\|Z\|_2^2.                \tag{4}
\]
The factor \(1/8\) is optimal, already for \(d=2\) and a single nonzero direction in two-by-two matrices.
For distinct parameters on the curve in (2) one may take \(b=d-1\).
Thus the sum over all such parameters, defined as a supremum of finite subsums, has the same bound.

## Argument

### Projections in the normal realization

Suppose first there is a positive affiliated unit \(P\) taking the tuple to a commuting bounded normal tuple \(N\) by \(N_j=P X_j P^{-1}\).
We do not assume any integrability of \(P\).
Let \(\Phi,\Phi_c\) be the trace-preserving conditional expectations onto the commutants in \(\mathcal M\) of the whole normal tuple and of \(N_c\), respectively.
On \(L^2(\mathcal M)\) these are orthogonal projections by [AP18, Theorem 9.1.2](../literature/pdf/AP18.pdf#page=146).

Use the joint spectral projections of left and right multiplication by \(N\), with variables \(z,w\) as in [C862](Yin_C_A0862_v1.md#the-exceptional-commutants).
The projection for \(z=w\) is \(\Phi\), and the one for \(c\cdot(z-w)=0\) is \(\Phi_c\).
Indeed the latter subspace consists of the \(L^2\) elements commuting with \(N_c\).
By the affiliated commutant assertion of [C860](Yin_C_A0860_v1.md#consequences-at-all-matrix-levels), they commute with the orthogonal spectral measure.
The bounded polar truncations therefore lie in the bounded commutant and approximate the element in \(L^2\).
For the former subspace apply this to every coordinate with the same truncations.
The reverse inclusions follow from closedness of the kernels.
No countable family of vectors detecting all the spectral projections is needed here.

Each off-diagonal pair \((z,w)\) contributes to the difference projection \(\Phi_c-\Phi\) exactly on one hyperplane of directions.
Thus for a list as in (4),
\[
                \sum_i \|(\Phi_{c_i}-\Phi)Y\|_2^2
                                    \le b\|Y\|_2^2                    \tag{5}
\]
for every \(Y\in L^2\), by integration against its scalar spectral measure.
For a sequence avoiding every proper subspace of \(\mathbb C^d\) eventually, dominated convergence gives
\[
                     \Phi_{c_n}Y\longrightarrow\Phi Y
                     \quad\text{in } L^2 .                           \tag{6}
\]

### Recovering the cost even at infinity

We first prove (2) for the whole space and \(d\ge1\).
The upper bound follows from \(v(X_c)\le v(X)\).
If the lower limit is finite, take a subsequence of finite costs converging to that lower limit.
Its directions span the whole space, since they cannot visit any one proper subspace infinitely often.
A basis from them gives the auxiliary realization \(P\) by the [bounded orbit construction of C862](Yin_C_A0862_v1.md#passing-to-an-auxiliary-normal-tuple).
The construction and the following argument do not assume the joint cost finite.

For every fixed integer \(m\ge1\) set
\[
       D_m=P^2\wedge m,\qquad F_m=P^{-2}\wedge m,\qquad
       b_m(\Psi)=\tau\left(\left|\Psi(D_m)^{1/2}\Psi(F_m)^{1/2}\right|\right).
\]
Scalar truncation is used in each positive operator.
By (6) the two bounded positive arguments of the square roots converge in \(L^2\) with uniform norm bound \(m\).
Uniform polynomial approximation on \([0,m]\), followed by telescoping the powers, gives the same \(L^2\) convergence after the square roots.
The products converge in \(L^1\) by trace Hölder.
Thus \(b_m(\Phi_{c_n})\to b_m(\Phi)\).
By [C864, (2)](Yin_C_A0864_v1.md#the-cost-from-any-auxiliary-normal-realization), for every \(m\),
\[
                b_m(\Phi)=\lim_n b_m(\Phi_{c_n})
                                  \le\liminf_n v(X_{c_n})
\]
along the chosen subsequence.
Letting \(m\) tend to infinity gives the reverse inequality needed for (2).
If the lower limit was infinite, the upper bound had already forced equality.
Apply this argument to any basis tuple of a nonzero \(L\), using its basis isomorphism to preserve linear subspaces.
For the zero subspace the result is immediate.
A nonzero functional on the indicated polynomial curve is a nonzero polynomial in \(t\), which verifies the sampling assertion.

For (3) the common positive similarity is also admissible in each direction.
Both metrics therefore satisfy the conditions for the same one-coordinate representation by reflections in [C864](Yin_C_A0864_v1.md#common-similarities-and-mixed-words).
Apply the stability inequality of [C863, (2)](Yin_C_A0863_v1.md#attainment-and-stability) to that representation, whose optimal cost is \(v(X_c)\).
At \(L=\{0\}\) both metrics are the identity.

### Finitely many subspaces at a fixed level

Consider the intersection of (1) with \(L\).
If \(v_L\le r\), the intersection is all of \(L\).
If \(v_L>r\) and \(\dim L=l>0\), this intersection must lie in a finite union of proper linear subspaces of \(L\).
Otherwise begin with a nonzero member of the intersection.
At each step choose another member avoiding the spans of every selection of at most \(l-1\) earlier vectors, including the zero span.
There are only finitely many such subspaces at each step.
The resulting sequence has every \(l\) entries linearly independent and so visits every proper subspace only finitely often.
This contradicts (2).
Intersecting in turn with the finitely many covering subspaces proves (1) by induction on dimension, starting with the zero space.

### Trace loss and quadratic bound

Use \(P=G^{1/2}\).
The full cost is attained in [C864, (4)](Yin_C_A0864_v1.md#reduction-to-a-positive-variable-in-the-commutant) at \(H=I\).
Testing \(H=e^{tY}\) with \(Y=Y^*\) bounded in the common commutant gives the minimum at \(t=0\) of
\[
                       \tfrac12\tau(G e^{tY}+G^{-1}e^{-tY}).
\]
Differentiation in norm of the exponentials, paired with the integrable metrics, shows that \(\tau(ZY)=0\).
Thus \(\Phi Z=0\) by density.

For a fixed direction take \(S=G_c^{1/2}\), \(H=|S P^{-1}|^2\) in the affiliated commutant of \(N_c\), and put \(T=2(I+H)^{-1}-I\).
Then \(T=T^*\) is a contraction in the bounded commutant, with zero spectral projections at both endpoints.
Use
\[
       H=I-2T+2A,\qquad H^{-1}=I+2T+2B,\qquad
       A=T^2(I+T)^{-1},\quad B=T^2(I-T)^{-1}.
\]
Write \(q(C,D)=\|C^{1/2}D^{1/2}\|_2^2\) as in C864 (5).
For a positive \(L^1\) weight \(C\), \(q(C,f(T))\) for \(f\ge0\) integrates \(f\) against the scalar measure \(U\mapsto\tau(C 1_U(T))\).
This follows from (5) there by monotone approximation.
Hence (4) there, evaluated at this directional optimizer, gives
\[
             v-v(X_c)=\tau(ZT)-q(G,A)-q(G^{-1},B).                   \tag{7}
\]
In particular both terms subtracted are finite, since the linear terms are finite and each directional squared norm is finite.
The factorization in the affiliated algebra and trace Hölder give
\[
 \begin{split}
   q(G,A)+q(G^{-1},B)
        &\ge 2\|(A^{1/2}G^{1/2})(G^{-1/2}B^{1/2})\|_1 \\
        &=2\tau(T^2(I-T^2)^{-1/2})\ \ge\ 2\|T\|_2^2 .
 \end{split}
\]
Here the adjoint of the product defining the first squared norm has the same norm.
Therefore
\[
              v-v(X_c)
                \le \|\Phi_c Z\|_2\|T\|_2-2\|T\|_2^2
                \le \tfrac18\|(\Phi_c-\Phi)Z\|_2^2 .
\]
Summing by (5) proves (4).

### Sharpness

In normalized two-by-two matrices use \(G=\exp(a(e_{12}+e_{21}))\) for real \(a>0\), \(P=G^{1/2}\) and \(X=(P^{-1}e_{11}P,0)\).
The two nonzero spectral idempotents of the first coordinate, for the sets consisting of one eigenvalue each, have ordinary trace norm
\[
     \|P^{-1}e_j\|\,\|P e_j\|
                =\sqrt{(G^{-1})_{jj}G_{jj}}=\cosh a
                   \qquad(j=1,2)
\]
for the standard column vectors \(e_j\).
Hence the cost is \(\cosh a\) by C859 and C860, also the common cost since the second element is zero.
The similarity \(P\) attains it with equal squared norms, so this is indeed the normalized metric \(G\).
In direction \((0,1)\) the cost is one, \(b=1\) is admissible and \(\|Z\|_2^2=4\sinh^2 a\).
The ratio \((\cosh a-1)/(4\sinh^2 a)\) tends to \(1/8\) at zero.

## Current assessment

[Selected decision](#decision-reviewed-directional-sampling)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:54 |
| status | open |
| reason | Check the deterministic sequences, finite unions of subspaces at every threshold, convergence of both optimal metrics, and the sharp constant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All commuting bounded tuples, arbitrary subspaces, finite and infinite cost, and summability under a square integrable difference of metrics. |
| argument | [Argument](#argument) | Off-diagonal projection count, truncated fidelity, induction, normalized metric stability, and the two positive remainders. |
| dependency | [C864](Yin_C_A0864_v1.md#decision-reviewed-family-integration) | Integral cost from any auxiliary normal realization, paired positive weights and metric interpretation by involutions. |
| dependency | [C863](Yin_C_A0863_v1.md#decision-reviewed-trace-duality) | Quantitative stability for two normalized feasible metrics. |
| dependency | [C862](Yin_C_A0862_v1.md#decision-reviewed-common-direction) | Construction of the auxiliary positive unit from finite costs in a basis and the direction inequality. |
| dependency | [C860](Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Affiliated commutant of a normal operator, single-operator cost and uniqueness. |
| dependency | [C859](Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Minimum from the trace norm sum of a finite spectral decomposition. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 on conditional expectations as orthogonal projections in the tracial Hilbert space. |

### Decision reviewed-directional-sampling

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:58 |
| status | proved |
| reason | The commutant projection count gives convergence at every truncation, so finite sublevels decompose into finitely many subspaces. The two positive remainders give the sharp sum estimate under the additional second-moment hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All commuting bounded tuples, arbitrary subspaces, finite and infinite cost, and summability under a square integrable difference of metrics. |
| argument | [Argument](#argument) | Off-diagonal projection count, truncated fidelity, induction, normalized metric stability, and the two positive remainders. |
| dependency | [C864](Yin_C_A0864_v1.md#decision-reviewed-family-integration) | Integral cost from any auxiliary normal realization, paired positive weights and metric interpretation by involutions. |
| dependency | [C863](Yin_C_A0863_v1.md#decision-reviewed-trace-duality) | Quantitative stability for two normalized feasible metrics. |
| dependency | [C862](Yin_C_A0862_v1.md#decision-reviewed-common-direction) | Construction of the auxiliary positive unit from finite costs in a basis and the direction inequality. |
| dependency | [C860](Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Affiliated commutant of a normal operator, single-operator cost and uniqueness. |
| dependency | [C859](Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Minimum from the trace norm sum of a finite spectral decomposition. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 on conditional expectations as orthogonal projections in the tracial Hilbert space. |
| review | [R821](../audits/reviews/Yin_R_A0821_v1.md#finding) | Independent check of convergence including infinite costs, metric stability, finite decomposition, projected losses and the sharp constant. |
