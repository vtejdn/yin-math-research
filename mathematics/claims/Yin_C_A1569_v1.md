---
author: Yin
---
# Balancing the diagonal of a projection and counting common coordinates

For a projection whose coordinate ranks are integers, every scalar diagonal allowed by those ranks can be approached by changing basis separately at the coordinates.
The approximating diagonal blocks converge in trace norm even when some injective coordinate restrictions with dense range have no finite logarithm.
This gives a bound for an intersection after different unitary translations, with no integrality hypothesis on the intersection.

I obtained the argument on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It arose from a delegated researcher's calculation of how many distinct shifts can connect two spaces of columns in a list related to [C1371](Yin_C_A1371_v1.md#statement).

## Statement

Let \(M\subseteq A\) be finite von Neumann algebras with the same unit and a faithful normal tracial state \(\tau\) on \(A\).
Use the summed trace \(\mathrm t\) on matrices and write \(r\) for range dimension.
All images of subspaces are closed after taking the image.
Take \(P=P^2=P^*\in M_N(M)\).
For \(S\subseteq [N]\) write \(\pi_S\) for coordinate restriction, put \(P_S\) equal to the projection onto the image of \(P\) under this restriction, and suppose
\[
           r_S=r(\pi_S P)\in\mathbb Z\quad(S\subseteq[N]).
\]
Write \(p=r_{[N]}\), and \([Z]\) for the range projection of \(Z\).

### Diagonal changes

Take real numbers \(c_i\).
There are bounded invertible diagonal matrices \(W\) over \(M\) with
\[
       [WP]_{ii}\longrightarrow c_i I \quad(1\le i\le N)
                       \quad\text{in } L^2(M)
                                                               \tag{1}
\]
along a sequence if and only if
\[
          c_i\ge0,\qquad \sum_i c_i=p,\qquad
                   \sum_{i\in S} c_i\le r_S\quad(S\subseteq[N]).
                                                               \tag{2}
\]
The diagonal entries of \(W\) can be taken positive.
No uniform condition number is asserted.

### Common coordinates

Let \(D=\operatorname{diag}(u_i)\) where \(u_i\in A\) are unitaries normalizing \(M\) and
\[
              \tau(a u_i b u_j^*)=0
                  \qquad(a,b\in M,\ i\ne j).
\]
Take any projection \(Q\in M_N(M)\) and any projection \(K\in M_N(A)\) with \(K\le P\wedge DQD^*\).
Then
\[
                     \sum_{i=1}^N r(\pi_{\{i\}} K)
                            \le p\,\mathrm t(Q).                 \tag{3}
\]
Only the first projection \(P\) needs integer coordinate ranks.
The bound is sharp with \(A\) the group von Neumann algebra of the integers and \(M=\mathbb C\), for all positive integers \(p,\mathrm t(Q)\) with \(N=p\,\mathrm t(Q)\).

## Argument

### Coordinate bases

We give the short greedy argument for the [matroid basis polytope of Edmonds, p. 132, (39)–(44)](https://doi.org/10.1007/BF01584082).
Necessity of (2) follows by compressing the projection \([WP]\) to \(S\), since that compression is a positive contraction of rank \(r_S\).
For sufficiency let \(I\) run over the sets of size \(p\) with \(r_I=p\).
Every vector satisfying (2) is in the convex hull of their indicator vectors.
Indeed, for any real linear functional, order the coordinates by decreasing coefficient.
Keep a coordinate when adjoining it to the prefix increases rank.
The increase is zero or one and cannot increase on passing to a larger preceding set, since it is the rank at that coordinate on the subspace killed by the preceding coordinates.
Thus the retained set has rank and size \(p\) and saturates every prefix bound.
Summation by parts using the equal total gives the convex hull assertion by separation.

### A lower bound with sublinear error

For bounded invertible \(W=\operatorname{diag}(W_i)\) put
\[
        F(W)=\tfrac12\mathrm t_P\log(PW^*WP|_P)
                        -\sum_i c_i\,\tau\log|W_i| ,
\]
where the trace in a corner is restricted without renormalization.
For \(\|W\|,\|W^{-1}\|\le e^T\) we have
\[
                          F(W)\ge-o(T)\qquad(T\to\infty)         \tag{4}
\]
uniformly for the given \(P\).
For \(p=0\) the assertion and (1) hold directly.
It suffices by the convex hull description to prove (4) for one indicator, with a bound uniform over the finitely many choices of \(I\).
Write \(C=\pi_I|_{\operatorname{im}P}\), a contraction with zero kernel and dense image in the \(p\) coordinates.
Let \(B\) be the positive square root of the restriction of \(W^*W\) to \(I\).
Then on \(P\)
\[
                 2 PW^*WP\ \ge\ C^* B^2 C+ e^{-2T} I_P.
\]
Use monotonicity of trace log and polar decomposition to move the latter logarithm to the target of \(C\).
There its argument is
\[
              B(CC^*+e^{-2T} B^{-2}) B
                          \ \ge\ B(CC^*+e^{-4T} I)B .
\]
Consequently
\[
               2F(W)\ \ge\ -p\log2+\mathrm t\log(CC^*+e^{-4T}I).
\]
The last term divided by \(T\) tends to zero by bounded convergence at positive spectral points and the absence of a kernel.
This estimate uses only additivity of logarithmic volume on bounded invertibles, a case of [Haagerup and Schultz, Proposition 2.5](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
For completeness, along bounded positive invertible differentiable paths \(J\), the derivative of \(\mathrm t\log J\) is \(\mathrm t(J^{-1}J')\) by local power series about a scalar and cyclicity.
Applying this formula to \(B(t)ZB(t)\) with positive invertible \(Z\) and a positive invertible path from the identity to \(B\) gives the volume identity used here.
It gives additivity for arbitrary bounded invertibles by polar decomposition.

### Descent

For a bounded self-adjoint diagonal \(H=\operatorname{diag}(H_i)\) over \(M\), differentiate along \(W(t)=e^{tH}W\).
Put \(R(t)=[W(t)P]\).
The same derivative gives
\[
        F'(t)=\mathrm t(HR(t))-\sum_i c_i\tau(H_i),\qquad
        F''(t)=2\mathrm t(R(t)H(1-R(t))HR(t))\le2\mathrm t(H^2).
\]
Indeed \(R(t)=Y(Y^*Y|_P)^{-1}Y^*\) with \(Y=W(t)P\), so its derivative is \((1-R)HR+RH(1-R)\).
Starting at the identity, at each step take \(H_i=c_i I-R(0)_{ii}\) and replace \(W\) by \(e^{H/2}W\).
The value decreases by at least \(\mathrm t(H^2)/4\).
As \(\|H\|\le1\), after \(m\) steps we may use \(T=m/2\) in (4).
Hence the mean of the squared errors tends to zero.
Taking a subsequence proves (1), and removing the diagonal unitary in each polar decomposition preserves the errors.

### An intersection after translation

Put \(a_i=r(\pi_{\{i\}}K)\).
Suppose some \(a_i>0\).
Within their positive support choose \(S\) maximizing
\[
                          L=\frac{\sum_{i\in S}a_i}{r_S}.
\]
All nonempty subsets under consideration have positive rank.
The numbers \(c_i=a_i/L\) on \(S\) satisfy (2) for \(P_S\) by maximality.
For a change \(W\) on \(S\) from (1), put
\[
          R=[W P_S],\qquad V=[(D_S^*W D_S) Q_S],
\]
where \(D_S\) is the restricted diagonal and \(Q_S\) is the image projection as for \(P_S\).
Both projections have entries in \(M\).
The projection onto the image of \(W\pi_S K\) lies under \(R\) and \(D_S V D_S^*\).
It has trace at least \(a_*=\max_{i\in S}a_i\), since each coordinate map is changed by a unit.
Thus
\[
 \begin{split}
       a_* &\le \mathrm t(R D_S V D_S^*)
            =\sum_{i\in S}\tau(R_{ii}u_i V_{ii}u_i^*)\\
            &\le \frac{a_*}{L}\,\mathrm t(Q)+o(1).
 \end{split}
\]
The first bound uses compression to \(R\), the equality uses orthogonality and the last bound follows from (1) against positive contractions with \(\mathrm t(V)\le\mathrm t(Q)\).
Dividing by \(a_*\) and passing to the limit gives \(L\le\mathrm t(Q)\).
Using the entire positive support in the defining comparison for \(L\) gives (3).

For sharpness let \(q=\mathrm t(Q)\) be a positive integer and index by \(1\le i\le p,1\le j\le q\).
Take the scalar spaces constant along each row and each column respectively.
For the bilateral shift \(u\) put \(D_{ij,ij}=u^{qi-j}\), all powers distinct.
The column with entries \(u^{qi}\) lies in the first space after amplification and is \(D\) times the column with entries \(u^j\) in the second.
Its image has full rank in every coordinate, as required.

## Current assessment

[Selected decision](#decision-reviewed-common-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:02 |
| status | open |
| reason | The balancing argument with possibly infinite coordinate losses and the intersection bound await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (1)–(2) and the sharp coordinate rank estimate (3). |
| argument | [Argument](#argument) | Coordinate selection, sublinear error, descent and trace comparison. |

### Decision reviewed-common-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-24T04:18 |
| status | proved |
| reason | I accept the sublinear loss on coordinate bases and the sharp intersection inequality. I clarified the opening description of dense images and credited the two standard calculations. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence (1)–(2) and the sharp coordinate rank estimate (3). |
| argument | [Argument](#argument) | Coordinate selection, sublinear error, descent and trace comparison. |
| review | [R1529](../audits/reviews/Yin_R_A1529_v1.md#finding) | Independent check of both directions of balancing, the logarithmic comparison, all intersections and sharpness. |
