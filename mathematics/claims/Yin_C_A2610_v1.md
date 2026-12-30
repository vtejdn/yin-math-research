---
author: Yin
---

# Polynomial logarithms of a Brown law after paying for algebraic atoms

I obtained this result on 30 December 2026 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
[C1565](Yin_C_A1565_v1.md#statement) finds Brown atoms and gives punctured integrals from lower bounds on powers.
[C2294](Yin_C_A2294_v1.md#the-graph-bound-over-the-rationals) counts the heights of generalized eigenvalues.
I combine the two arguments on the trajectory of a possibly unbounded matrix in the rational regular closure.
The cost of its actual logarithmic volume cancels.
This extends the polynomial tests on the continuous part of [C2607](Yin_C_A2607_v1.md#statement) beyond unitaries, without normality or boundedness.

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), meaning nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) for all square matrices over \(\mathbb ZG\).
Use the left regular representation, group trace summed on matrix diagonals, and inherited traces on subspaces.
Let \(T\) be a \(k\)-by-\(k\) matrix over the actual star-regular closure \(R=R_{\mathbb Q}(G)\) of \(\mathbb QG\) in the affiliated algebra, \(k\ge1\).
Write \(\mu_T\) for its Brown measure of mass \(k\).
Let \(H\) be any height in [C676, condition 2](Yin_C_A0676_v1.md#statement).
On affiliated columns put
\[
 V_n x=(x,Tx,\ldots,T^nx),\qquad W_n(E)=V_n E,\qquad
 L_n(E)=\mathcal P(V_n P_E),\qquad b_n(E)=H(W_n(E))-L_n(E)
\]
for a subspace \(E\) over \(R\) with orthogonal projection \(P_E\).
Use the range projections to represent images, and write \(1\) for the full input space.
Then \(b_n(E)\ge H(E)\), and
\[
 \begin{split}
 \beta&=\lim_{n\to\infty}\frac{b_n(1)}n
       =\inf_{n\ge1}\frac{H(W_n(1))}n
                   -\int\log^+|z|\,d\mu_T(z),\\
       &\hspace{20mm}0\le\beta\le H(\operatorname{graph}T)<\infty .
 \end{split}                                                         \tag{1}
\]
Use \(\log^+0=0\).
If \(D_n\) is a positive integer clearing all \(I,T,\ldots,T^n\) to matrices over \(\mathbb ZG\), then \(b_n(1)\le k\log D_n\).
In particular \(\beta=0\) for integral \(T\).

All atoms of \(\mu_T\) are algebraic, and conjugates over the rationals have the same masses.
At every \(\lambda\in\mathbb C\),
\[
                  m_\lambda=\mu_T(\{\lambda\})
                          =\lim_{l\to\infty}\dim_G\ker(T-\lambda I)^l .
                                                                         \tag{2}
\]
The Brown measure is invariant under complex conjugation.
Write \(\nu\) for the remaining measure after removing all atoms.
For an algebraic number \(\lambda\) put \(a_\lambda\) equal to the positive leading coefficient of its primitive irreducible integer polynomial and
\[
            h_f(\lambda)=\frac{\log a_\lambda}{[\mathbb Q(\lambda):\mathbb Q]},
       \qquad A_f=\sum_{\lambda\ {\rm atom}}m_\lambda h_f(\lambda).
\]
Then \(A_f\le\beta\), and every nonzero \(q\in\mathbb Z[z]\) satisfies
\[
        \boxed{\quad\int\log|q(z)|\,d\nu(z)
                              \ge -(\beta-A_f)\deg q.\quad}             \tag{3}
\]
For the full measure, writing \(A_f(S)=\sum_{\lambda\in S}m_\lambda h_f(\lambda)\) for any finite union \(S\) of algebraic orbits containing all roots of \(q\), one has
\[
                  \int_{\mathbb C\setminus S}\log|q(z)|\,d\mu_T(z)
                                 \ge -(\beta-A_f(S))\deg q .           \tag{4}
\]
All these integrals and height sums are finite.
In particular at \(\beta=0\) all atoms are algebraic integers and the continuous part of positive mass, normalized, satisfies the zero-cost tests of [C2609](Yin_C_A2609_v1.md#statement).
The logarithms on the left of (3) and (4) are Brown integrals.
For example \(T=\left(\begin{smallmatrix}0&1/2\\0&0\end{smallmatrix}\right)\) on the trivial group has \(\beta=0\) since all powers have common denominator two, yet \(\mathcal P(T)=-\log2\).

## Argument

### Volume of a row restricted to a trajectory

We work with subspaces on affiliated columns, as in [C837, the algebraic operations](Yin_C_A0837_v1.md#the-algebraic-operations).
Finite sums, intersections, kernels and images over \(R\) give subspaces over \(R\).
The polar isometry identifies initial and final supports.
By [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), all finite matrices over \(R\) have finite positive and negative logarithms off zero, since the sign implies determinant class over \(\mathbb QG\).
Thus the volumes above are finite.
For a map between its supports we use the full logarithm of its absolute value on the initial support.
It is additive on products of isomorphisms of the corresponding affiliated modules in the logarithmic ring by [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), identifying the corners by polar isometries.
For block upper triangular isomorphisms between orthogonal sums that take the first summand onto the first summand, it is the sum of the two diagonal logarithms.
One can first identify corresponding diagonal supports by the polar isometries of the diagonal maps, then use the [triangular determinant formula](../audits/literature/HS07/Yin_U002.md#invariant-corners).
The maps and restrictions to which we apply these rules are over \(R\).

Let \(B\in\mathbb Z[z]\) have degree at most \(n\), let \(K=E\cap\ker B(T)\), and take the integral row \(Q\) of the scalar coefficients of \(B\), padded with zeros and acting blockwise.
The kernel on \(W_n(E)\) is \(W_n(K)\).
From \(E\) to \(W_n(E)\) the column \(V_n\) takes \(K\) onto \(W_n(K)\).
Thus in the orthogonal decompositions at these two summands its lower diagonal block
\[
        E\ominus K\ \longrightarrow\ W_n(E)\ominus W_n(K)
\]
is an isomorphism on affiliated columns with logarithm \(L_n(E)-L_n(K)\).
Composing this block with the restriction of \(Q\) to the indicated orthogonal difference gives \(B(T)|_{E\ominus K}\), since \(Q\) kills \(W_n(K)\).
Both restrictions have the same final support.
It follows that
\[
          \mathcal P(Q P_{W_n(E)})=
                 \mathcal P(B(T)P_E)-L_n(E)+L_n(K).
\]
Apply [C676 (1)](Yin_C_A0676_v1.md#statement) to this row and discard the nonnegative height of its image to obtain
\[
             \mathcal P(B(T)P_E)\ge b_n(K)-b_n(E).                    \tag{5}
\]
With \(B=1\) the image is \(E\), the kernel is zero and keeping the image height gives \(b_n(E)\ge H(E)\).
With a clearing denominator use \(D_nV_n\) on the full domain.
Its height inequality gives \(H(W_n(1))\le k\log D_n+L_n(1)\).

As in [C2607 (1)](Yin_C_A2607_v1.md#trajectories-and-atoms), \(H(W_n(1))\) is subadditive.
The conditions on two consecutive trajectories sharing the intermediate coordinate intersect in the longer trajectory also on affiliated columns.
Use submodularity, nonnegativity and invariance under adding unconstrained coordinates.
Splitting into blocks of any fixed length and a bounded remainder gives convergence after division by \(n\) to the infimum in (1).
For any invariant \(E\) over \(R\),
\[
                \lim_{n\to\infty} L_n(E)/n
                           =\int\log^+|z|\,d\mu_{T|_E}(z).            \tag{6}
\]
Indeed the Gram matrix on \(E\) is the sum of the absolute squares of the powers of \(T|_E\) from zero through \(n\).
Apply [C1505 (5)](Yin_C_A1505_v1.md#statement) in this corner with normalized trace and multiply back by the trace of \(P_E\).
The zero corner is immediate.
Taking \(E=1\) proves (1).

### Punctures and generalized kernels

Write \(Z(f)\) for the roots of a nonzero integer polynomial \(f\).
Take \(d=\deg f\ge1\), \(E_j=\ker f(T)^j\), and use (5) with \(B=f^j,\ E=1,\ n=jd\).
It gives
\[
      \mathcal P(f(T)^j)\ge b_{jd}(E_j)-b_{jd}(1)\ge-b_{jd}(1).
                                                                         \tag{7}
\]
Consequently [C1565 (1)](Yin_C_A1565_v1.md#statement) applies to \(f(T)\), which lies in the logarithmic ring.
Its Brown measure is the pushforward by \(f\), by factorization as in [C1565](Yin_C_A1565_v1.md#atoms-and-primary-spaces).
This gives
\[
 \mu_T(Z(f))=\lim_j\dim_G E_j,\qquad
 \int_{f\ne0}\log|f|\,d\mu_T
            \ge\limsup_j\frac{\mathcal P(f(T)^j)}{j}
            \ge-\beta d.                                               \tag{8}
\]
The powers of the distinct linear factors split the kernel by the polynomial Bézout identities.
Each generalized kernel at a root \(\lambda\) contributes its whole dimension there to \(\mu_T\), by its invariant kernel flag with diagonal \(\lambda\) and [Brown additivity](../audits/literature/HS07/Yin_U002.md#invariant-corners).
Thus each limiting kernel dimension is at most the corresponding mass.
Equality of the sums in (8) gives equality term by term, with fixed positive root multiplicities only passing to subsequences.
This proves (2) for algebraic points.

A transcendental atom is impossible by the same small-value argument as in C1565.
Indeed for an atom of mass \(a>0\) at \(\lambda\) choose a fixed \(h\) with \(a((h+1)/2-1)>k\).
The subdivision of a square containing all evaluations of polynomials of degree at most \(h\) with coefficients in \(\{0,\dots,N\}\), as in [C2609](Yin_C_A2609_v1.md#atoms-and-rank), gives a difference \(f\) with
\[
                  0<|f(\lambda)|\le C_{\lambda,h}N^{1-(h+1)/2}.
\]
The positive logarithm elsewhere is at most \(\log((h+1)N)+h\log^+|z|\).
For large \(N\) the difference is nonconstant, and even with all its zeros discarded the integral in (8) tends to minus infinity along these choices, whereas its lower bound is at least \(-\beta h\).
This contradiction and the kernel dimension upper bound give (2) everywhere.

For every \(l\) the dimension of \(\ker(T-\lambda I)^l\) is constant on the conjugates of an algebraic \(\lambda\).
To see this represent the graph of \(T\) on affiliated columns by \(S v=0,\ x=C_1v,\ Tx=C_2v\) with rational group matrices, by C837.
For \(l\) successive copies impose the equations
\[
        S v_i=0,\quad (C_2-\lambda C_1)v_i=C_1v_{i+1}\quad(i<l),
        \qquad S v_l=0,\quad(C_2-\lambda C_1)v_l=0.
\]
The dimension of the image of \(C_1v_1\) on these solutions is the increase in rank on appending that output row.
This is the desired nullity.
Apply [C476, part 2](Yin_C_A0476_v1.md#statement) to both ranks over the number field.
Now (2) gives the equal masses.
Also \(T\) is real since the rational group ring is real and relative inverses preserve reality.
The singular distributions of \(T-zI\) and \(T-\bar z I\) agree by coordinatewise conjugation.
By uniqueness of the [Brown logarithmic potential](../audits/literature/HS07/Yin_U002.md#hs07-u002), \(\mu_T\) is invariant under conjugation.

### What the kernel retains

Return to (7).
For fixed \(l\) and \(j\ge l\), use (5) with \(E=E_j,\ B=f^l,\ n=jd\).
Its kernel is \(E_l\) on the initial coordinate.
Consequently
\[
 b_{jd}(E_j)\ge b_{jd}(E_l)-\mathcal P(f(T)^l P_{E_j})
                   \ge b_{jd}(E_l)-\mathrm t\log^+|f(T)^l|.          \tag{9}
\]
Here \(\mathrm t\) denotes the summed trace.
Right restriction cannot increase the positive logarithm, since the output Gram matrix is dominated by the unrestricted one and spectral tails respect the positive order.
The last cost is finite and independent of \(j\).

Factor \(f\) into distinct primitive irreducible integer factors \(f_i\) with multiplicities \(s_i\) and a constant.
Write \(u_i\) for the absolute logarithmic height of any root of \(f_i\), namely \(h_f\) at that root plus the mean of \(\log^+|\lambda|\) on its conjugates.
Here \(h_f\) always denotes the leading-coefficient height from the statement, independent of the test polynomial.
The [generalized-kernel argument following C2294 (7)](Yin_C_A2294_v1.md#the-graph-bound-over-the-rationals) gives
\[
    \liminf_n H(W_n(E_l))/n
            \ \ge\ \sum_i u_i\dim_G\ker f_i(T)^{ls_i}.                \tag{10}
\]
To specify the use with unequal exponents, take \(F=\prod_i f_i\), set \(D_0=E_l,\ D_{t+1}=F(T)D_t\), and stop at \(D_{l\max_i s_i}=0\).
The row shifts for \(F\) of C2294 map \(W_{n-t\deg F}(D_t)\) onto \(W_{n-(t+1)\deg F}(D_{t+1})\) for large \(n\), with norm bounded by the coefficient sum of \(F\).
The kernel is the trajectory on \(D_t\cap\ker F(T)\).
Apply C676 (1) at each step and sum.
The total upper cost of the row logarithms is bounded independently of \(n\) since the ranks are at most \(k\) and \(l\) is fixed.
C2294 (7) on these kernels gives the contributions of their simple factors.
On the \(i\)-th primary summand the dimensions lost by the successive maps sum to \(\dim_G\ker f_i(T)^{ls_i}\) by rank-nullity.
The direct decompositions follow from the relatively prime factors on affiliated columns, so (10) holds without orthogonality of the primary summands.

By the invariant kernel flags used above, the Brown measure on \(E_l\) assigns to \(\lambda\in Z(f_i)\) the mass \(\dim_G\ker(T-\lambda I)^{ls_i}\).
The mass is constant on that orbit by the rank calculation.
Thus (6) on \(E_l\) subtracts exactly the archimedean part of (10), leaving
\[
       \liminf_n b_n(E_l)/n
                  \ge\sum_i\sum_{\lambda\in Z(f_i)}
                        h_f(\lambda)\dim_G\ker(T-\lambda I)^{ls_i}.
\]
Using (9) first at fixed \(l\), then taking \(l\to\infty\), gives
\[
                   \liminf_j b_{jd}(E_j)/(jd)\ge A_f(Z(f)).
\]
By (7) and (8) we therefore have
\[
             \int_{f\ne0}\log|f|\,d\mu_T
                             \ge -d\big(\beta-A_f(Z(f))\big).          \tag{11}
\]

To bound the leading-coefficient heights alone it suffices to use (5) for \(B=f^l,\ E=1\) and \(n\ge ld\).
It gives \(b_n(E_l)\le b_n(1)+\mathcal P(f(T)^l)\).
Divide by \(n\) and use first \(n\to\infty\) and then \(l\to\infty\).
This gives \(A_f(Z(f))\le\beta\) and hence \(A_f\le\beta\) by exhaustion.

For (4) take \(F_S\) equal to the product of the primitive irreducible factors for the orbits of \(S\).
As in [C1565](Yin_C_A1565_v1.md#the-decreasing-images), apply (11) to \(f=q^m F_S\) and divide by \(m\).
The domain of integration is always the complement of \(S\).
The fixed integral of \(\log|F_S|\) there is finite by (8), and taking \(m\to\infty\) proves (4).
Empty \(S\) or constant \(q\) in (4) needs only nonnegativity of the constant logarithm.
Finally \(\log|q|\) is absolutely integrable off its zeros by (8) and the finite positive logarithmic moment.
Exhausting the algebraic atom orbits while retaining the roots of \(q\) proves (3).

## Current assessment

[Selected decision](#decision-reviewed-brown-trajectories)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:09 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Trajectory and volume limits (1), the atoms (2), leading-coefficient height costs and logarithmic tests (3)–(4) for arbitrary rational regular matrices. |
| argument | [Argument](#argument) | Restriction to subspaces of one trajectory, lower bounds on powers, the contribution of the generalized kernels and exhaustion in (5)–(11). |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height on rational regular subspaces, restriction inequality (1) and submodularity. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Finiteness of both logarithmic parts off zero in the regular closure. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Calculus of rational regular subspaces and graph presentations for the embedding comparison. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Asymptotic Gram formula (5) on invariant subspaces. |
| dependency | [C1565](Yin_C_A1565_v1.md#decision-reviewed-power-masses) | Part (1), polynomial pushforward, splitting and exhaustion of punctures. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Trajectory estimate (7) for simple factors and its extension by the filtration with their product. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Invariance of the two algebraic ranks in the graph computation. |
| dependency | [C2607](Yin_C_A2607_v1.md#decision-reviewed-trajectory-costs) | Subadditivity by intersecting consecutive trajectories. |
| dependency | [C2609](Yin_C_A2609_v1.md#decision-reviewed-scalar-transfer) | Subdivision argument to exclude transcendental atoms and the continuous test formulation. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity for maps between supports in the logarithmic ring. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | The Brown potential and block triangular logarithms and additivity with inherited traces. |

### Decision reviewed-brown-trajectories

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:13 |
| status | proved |
| reason | I accept the proof after checking R2590. The restriction to the orthogonal difference subtracts the logarithmic volume exactly. Taking the power limit first retains the fixed kernel height without a growing error. The subsequent orbit limit removes just the leading-coefficient cost. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Trajectory and volume limits (1), the atoms (2), leading-coefficient height costs and logarithmic tests (3)–(4) for arbitrary rational regular matrices. |
| argument | [Argument](#argument) | Restriction to subspaces of one trajectory, lower bounds on powers, the contribution of the generalized kernels and exhaustion in (5)–(11). |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Height on rational regular subspaces, restriction inequality (1) and submodularity. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Finiteness of both logarithmic parts off zero in the regular closure. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Calculus of rational regular subspaces and graph presentations for the embedding comparison. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Asymptotic Gram formula (5) on invariant subspaces. |
| dependency | [C1565](Yin_C_A1565_v1.md#decision-reviewed-power-masses) | Part (1), polynomial pushforward, splitting and exhaustion of punctures. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Trajectory estimate (7) for simple factors and its extension by the filtration with their product. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Invariance of the two algebraic ranks in the graph computation. |
| dependency | [C2607](Yin_C_A2607_v1.md#decision-reviewed-trajectory-costs) | Subadditivity by intersecting consecutive trajectories. |
| dependency | [C2609](Yin_C_A2609_v1.md#decision-reviewed-scalar-transfer) | Subdivision argument to exclude transcendental atoms and the continuous test formulation. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity for maps between supports in the logarithmic ring. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | The Brown potential and block triangular logarithms and additivity with inherited traces. |
| review | [R2590](../audits/reviews/Yin_R_A2590_v1.md#finding) | Independent full review of (1)–(11), the affiliated subspace operations, Gram and Brown limits, field embeddings, domination and exhaustion. |
