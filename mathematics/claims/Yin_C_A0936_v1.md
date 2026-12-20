---
author: Yin
---

# The differential of a rank-one boundary on all translation orbits

A single finite-rank commutator tuple gives a divergence identity on every right translation orbit of pairs of sites.
We evaluate the equations on the same pair of Gaussian fields.
The resulting row of operators has an exact rank in a torsion-free group, determined by the two cyclic dimensions.
If these dimensions add to one, the row is invertible between its input support and the entire output.
For a group with torsion the precise possible loss in this last case is the reciprocal of a finite subgroup order.

## Statement

### Two Gaussian fields

Let \(G\) be a countable discrete group and \(\lambda_g,\rho_g\) be left and right multiplication by \(g\) on the group basis of \(H=\ell^2(G)\).
Thus \(\rho_g\delta_h=\delta_{hg}\).
Use \(M=\mathcal N(G)\) with group trace \(\tau\).
A vector \(a\in H\) defines the square-integrable affiliated convolution operator \(L_a\) with entries \(a(hk^{-1})\).
Use the finite tracial algebra \(\mathcal Q\) of covariant fields in [C935](Yin_C_A0935_v1.md#a-random-row-of-operators) over two independent families of standard circular complex Gaussians \(\xi,\eta\).
In particular its trace is the expected identity diagonal.
Use summed matrix traces.
For \(a,b\in H\) set
\[
       X(a)_h=\sum_k a(hk^{-1})\xi_k,\qquad
       Y(b)_h=\sum_k b(hk^{-1})\eta_k .
\]
Write \(M_w\) for multiplication on the sites by the sampled field \(w\).
The complex linear map determined by
\[
       \mathcal D(a\otimes b)
              =\big(M_{Y(b)}L_a,\ M_{X(a)}L_b\big)                 \tag{1}
\]
extends to the Hilbert tensor product \(H\otimes_2 H\) with values in square-integrable rows of size \(1\)-by-\(2\) over \(\mathcal Q\).
Either entry alone is an isometry.
For \(w\) in that tensor product,
\[
       \mathcal D((\lambda_g\otimes\lambda_g)w)=\lambda_g\mathcal D(w).
                                                                      \tag{2}
\]
For a simple tensor the row differentiates the sitewise product \(X(a)Y(b)\) in the two independent input lists.

Assume \(a,b\ne0\).
Let \(A,B\) be their closed right translation spans, with projections \(P,Q\) in \(M\).
Assume bilinear orthogonality, that is,
\[
             \sum_h u(h)v(h)=0\quad(u\in A,\ v\in B).
\]
Thus \(P\) and \(\overline Q\) are orthogonal, where the bar denotes conjugation of the matrix entries in the group basis.
Set \(r=\tau(P)+\tau(Q)\le1\), and \(F=\mathcal D(a\otimes b)\).

1. If \(G\) is torsion-free, then
   \[
             \operatorname{rk} F=r,\qquad
             s_r(F)=s_r(L_a)\oplus s_r(L_b)=:E.                    \tag{3}
   \]
   The same conclusion holds on any group if the closed span of the pointwise products \(A\cdot B\) is the entire \(H\).
2. On any group, when \(r=1\), put \(J=\langle g:P(g,e)\ne0\rangle\).
   Then
   \[
          \operatorname{rk} F=\dim_G(A\cdot B)=1-1/|J| .            \tag{4}
   \]
   Here \(1/|J|=0\) for infinite \(J\).
   For infinite \(J\), \(F F^\dagger=I,\ F^\dagger F=E\).
   The relative inverse is taken in the affiliated algebra, with no bound on its norm.

### Finite-rank boundaries

Let \(S\) be a finite marking and let \(\zeta,\gamma\in H\) be nonzero.
Write \(|\zeta\rangle\langle\gamma|\) for the operator with matrix \(\zeta(h)\overline{\gamma(k)}\).
Set
\[
          a(h)=\zeta(h^{-1}),\qquad b(h)=\overline{\gamma(h^{-1})}.
\]
The following conditions are equivalent.

- There are finite-rank operators \(T_s\) with
  \[
               \sum_{s\in S}[\rho_s,T_s]=
                              |\zeta\rangle\langle\gamma|.           \tag{5}
  \]
- For some \(w_s\in H\otimes_{\mathbb C}H\), the **algebraic** tensor product, one has
  \[
                F=\sum_{s\in S}(\lambda_{s^{-1}}-I)\mathcal D(w_s).
                                                                      \tag{6}
  \]
  The minimum number of simple summands in each corresponding \(w_s\) is exactly the ordinary rank of \(T_s\).

In either case \(A,B\) satisfy the stated bilinear orthogonality.
Thus (3) and (4) apply under their respective hypotheses.
In particular, when \(G\) is torsion-free and the two left cyclic subspaces of \(\zeta,\gamma\) are orthogonal and together span \(H\), (5) is equivalent to the following constrained equation:
\[
    \sum_{s\in S}(\lambda_{s^{-1}}-I) Z_s=I,\qquad
     Z_s\in L^0(\mathcal Q),\qquad
     Z_s F\in\mathcal D(H\otimes_{\mathbb C} H).                    \tag{7}
\]
One can and must take each \(Z_s\) invariant under separate scalar phase rotations of \(\xi\) and \(\eta\).
The condition on \(Z_s F\) requires a finite sum of paired entries of the form (1).
Dropping this condition would allow any affiliated right inverse of an ordinary divergence row.

For a fixed finitely generated torsion-free group, a failure of complex strong Atiyah would supply (7) for some such complementary pair by [C157](Yin_C_A0157_v1.md#statement).
Conversely such a solution would give a rank-one boundary.
We do not exclude (7) here.

## Argument

### The two isometries

The convolution operator is the element of \(L^2(M)\) with identity column \(a\).
Indeed approximate \(a\) in square norm by finite group coefficients.
The tracial square norm agrees with the norm of the identity column, and the formula for the entries follows at every fixed row and column.
The range support is \(P\) because its columns are the right translates of \(a\).
Equivalently a projection in \(M\) fixes \(L_a\) on the left exactly when it fixes \(a\).
The analogous assertions hold for \(b\).

With \(x=X(a),\ y=Y(b)\), both site variances are constant, respectively \(\|a\|_2^2,\|b\|_2^2\).
The entries in (1) are square integrable in the tracial norm, even though each displayed product has two square-integrable factors.
Indeed the identity column of the first is \((y_h a(h))_h\), with expected squared norm given by
\[
                       \mathbb E\sum_h |y_h a(h)|^2
                                    =\|b\|_2^2\|a\|_2^2 .
\]
One may first use bounded truncations of the diagonal multiplier and then take square mean limits of the columns.
The limit represents the affiliated product by continuity in measure, as in [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices).
The second column calculation interchanges \(a,b\) and the two noises.
For a second pair \(a',b'\), the inner product in either entry is the product of the two vector inner products, by the covariances at one site.
This proves both isometries by linearity and completion.
Left translating a vector by \(g\) translates its sampled field by \(g\) on the sites and multiplies its convolution operator on the left by \(\lambda_g\).
The diagonal multiplier therefore changes by conjugation by \(\lambda_g\), proving (2).
For finitely supported increments of the two coordinate lists the ordinary derivative of the product at each site gives (1).

### The kernel restriction from the product calculation

Consider
\[
           F_0=(M_y P,\ M_x Q),\quad T=\operatorname{lp} F_0,\quad
           K=(P\oplus Q)\wedge\pi_{\ker F_0}.
\]
Since \(F=F_0\operatorname{diag}(L_a,L_b)\) and the latter diagonal maps onto \(P\oplus Q\) on affiliated columns, \(F\) has output support \(T\) and rank \(r-{\rm tr}(K)\).
It has right support at most \(E\), which has trace \(r\).

We detail the application of [C935](Yin_C_A0935_v1.md#rotating-an-independent-copy) to the present samples.
In place of Gaussian columns \(P\delta_j,Q\delta_j\) producing the **fields**, we now have \(L_a\delta_j,L_b\delta_j\), which span dense subspaces of \(A,B\).
The two projections acting on the **directions** of \(F_0\) are still \(P,Q\).
The square mean calculation of [the random row](Yin_C_A0935_v1.md#a-random-row-of-operators) uses the constant variances above and shows \(T_\omega\le L\), the projection onto \(A\cdot B\).
All column and row identities for \(F_0\) have a bounded projection on the right, exactly as there.

Use the same cut \(K_\epsilon\) on sites with \(|x_h|^2+|y_h|^2\ge\epsilon^2\) in both input components.
For a column \((u,v)\) of the cut kernel we obtain for almost every sample
\[
                (u,v)=(x h,-y h)\in A\oplus B,\quad h\in\ell^2(G),
                 \qquad
             u (L_b\delta_j),\ v(L_a\delta_j)\in\operatorname{im} T_\omega
                                                \quad(j\in G).     \tag{8}
\]
Indeed the independent rotation gives the vanishing of the block from this kernel to the cokernel for the primed row, since \(F_0\) depends linearly on the two Gaussian fields.
Conditioning against the primed coordinates now gives the last two products in (8).
Pointwise multiplication by a fixed square summable vector is bounded, so the two inclusions extend by density to \(u B,v A\).
As in [the finite block argument](Yin_C_A0935_v1.md#a-random-block-is-a-deterministic-constraint), \(M_h\) then preserves the closed span of the sample columns of \(F_0\).
Each nonzero level \(S\) of \(h\) is finite and \(1_S\) commutes with \(T_\omega\).
Almost surely it also commutes with \(L\).
In fact the test with a fixed finite set against the Gaussian columns now gives
\[
                    1_S\big((P\delta_j)(L_b\delta_k)\big)\in A\cdot B
\]
for all \(j,k\) on passing from a positive probability to a deterministic assertion, and this still suffices by density.
Taking \(\epsilon=1/n,\ n\ge2\) exhausts the trace of \(K\).

### The effect of orthogonality

The bilinear orthogonality gives a further conclusion even when \(L=I\).
For a sample column \(y(P\delta_j)\) of \(F_0\),
\[
                \sum_g h(g)y_g (P\delta_j)(g)
                       =-\sum_g v(g)(P\delta_j)(g)=0 ,
\]
and the column \(x(Q\delta_j)\) gives zero by the same pairing with \(u\).
All pairings are absolutely convergent by Cauchy–Schwarz.
Hence \(\bar h\) is orthogonal to the range of \(T_\omega\).
For a nonempty nonzero level \(S\) of \(h\) it follows that \(1_S\), as a vector, is also orthogonal to that range, by the commutation just proved.
For each fixed finite \(S\) of positive probability of this orthogonality, the scalar Gaussian variables
\[
                        \sum_{g\in S} y_g(P\delta_j)(g)
\]
must all vanish almost surely, by absence of an atom at zero unless the variance is zero.
Testing against all conjugate \(\eta_k\) and using density gives
\[
                             1_S\perp A\cdot B .
\]
As there are only countably many finite sets, this conclusion holds almost surely for every level selected by (8).
It is impossible if \(L=I\).
If \(L\ne I\) in a torsion-free group, the subgroup generated by its nonzero identity column entries is infinite, since a nonzero scalar projection would equal \(I\).
The finite levels reducing \(L\) must then be empty by [C935](Yin_C_A0935_v1.md#coordinate-blocks).
In both cases \(h=0\) for all columns under every indicated cut.
Thus \(K=0\), and the right support of \(F\) equals \(E\) by trace.
This proves (3).

When \(r=1\), one has \(\bar Q=I-P\).
Writing \(p_g=P(g,e)\), formula (1) of C935 for the positive operator before taking support becomes
\[
           \tau(P) I-\sum_g |p_g|^2\lambda_g
              =\tfrac12\sum_g |p_g|^2
                            (I-\lambda_g)^*(I-\lambda_g).
\]
Here \(\sum_g |p_g|^2=\tau(P)\), \(|p_g|=|p_{g^{-1}}|\), and both sums converge in norm.
The kernel consists precisely of the vectors constant on \(J k\) for every \(k\).
If \(J\) is infinite then \(L=I\), already treated.
If it is finite then \(|J|\ge2\) by the nonzero complementary inputs.
The projection \(L\) is the identity minus the projection onto the constant lines on these cosets.
In particular its identity column generates \(J\).
The cut vectors in (8) lie on each such coset in the span of the restriction of \((x,-y)\), since the levels of \(h\) reduce \(L\).
The [line count of C935](Yin_C_A0935_v1.md#a-random-block-is-a-deterministic-constraint) gives \({\rm tr}(K)\le1/|J|\).
The opposite inequality follows from \(T\le L\).
This proves (4).

### The same tuple on every orbit

Let \(\mathcal I\delta_h=\delta_{h^{-1}}\), extended complex linearly.
For a finite-rank operator \(V\) the matrix of \(\mathcal I V\mathcal I\), read as a function of its row and column indices, is an algebraic tensor \(w(V)\in H\otimes_{\mathbb C}H\).
This identifies the operator rank with tensor length by writing a rank factorization and, conversely, interpreting products as outer products.
The inverse in the indices gives \(\mathcal I\rho_s\mathcal I=\lambda_{s^{-1}}\).
Thus
\[
        w(\rho_s V\rho_s^{-1})
                        =(\lambda_{s^{-1}}\otimes\lambda_{s^{-1}})w(V).
\]
Since \([\rho_s,T_s]=\rho_s(T_s\rho_s)\rho_s^{-1}-T_s\rho_s\), take \(w_s=w(T_s\rho_s)\).
This gives (6) by (2), and the converse by injectivity, putting \(T_s=w^{-1}(w_s)\rho_s^{-1}\).
In both directions the tensors are finite sums.

Testing (5) against each left translation by the ordinary operator trace gives zero, by cyclicity and the commuting left and right regular actions.
Hence the two left cyclic subspaces are orthogonal, as in [C157](Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking).
Inverting indices and conjugating the second vector gives exactly the bilinear orthogonality of \(A,B\).
Joint spanning gives \(r=1\).

Under these two conditions and torsion-freeness, \(F F^\dagger=I\).
To pass from (6) to (7), we must ensure \(\mathcal D(w_s)E=\mathcal D(w_s)\).
This need not be assumed for the initial tuple.
On \(H=L^2(M)\) let \(R_a,R_b\) in this paragraph mean right multiplication by \(s_r(L_a),s_r(L_b)\), respectively.
They commute with all the left translations.
Before applying \(\mathcal D\), project every \(w_s\) by \(R_a\otimes R_b\).
The tensor equation is preserved because \(a\otimes b\) is fixed, and algebraic tensors remain algebraic.
For each new simple tensor the two convolution operators in (1) have right supports dominated by the respective diagonal blocks of \(E\), so the new rows \(D_s\) satisfy \(D_s E=D_s\).
Taking \(Z_s=D_s F^\dagger\) proves (7).
Conversely multiply (7) by \(F\) on the right to obtain (6).
Under separate phase rotations each paired row is multiplied on the right by the same two-by-two diagonal scalar unitary, with the phases in reverse order.
For a solution to (7), \(Z_s=(Z_s F) F^\dagger\).
The inverse transforms by the adjoint unitary on the left, so \(Z_s\) is invariant.
These identities use only the [affiliated operations and support inverses](Yin_C_A0837_v1.md#systems-on-affiliated-columns).

Finally, if complex strong Atiyah fails, the [division-ring criterion and complementary construction in C157](Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) give a nontrivial projection in the regular closure and (5) with orthogonal complementary cyclic subspaces on the fixed marking.
In the reverse direction (7) supplies (5), which excludes a division ring by the same criterion.
The rank calculation adds information about this boundary, but does not show that the finite tensors in (6) are impossible.

## Current assessment

[Selected decision](#decision-reviewed-boundary-differential)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:43 |
| status | open |
| reason | Use a single pair of stationary Gaussian fields on every translation orbit and test whether bilinear orthogonality forces an exact differential rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both isometries, the exact ranks for orthogonal and complementary pairs, all finite-tensor and boundary equivalences with the indicated supports and phases, and the conditional consequence of strong Atiyah failure. |
| argument | [Argument](#argument) | Convolution directions with arbitrary square summable columns, independent rotation and common cuts, orthogonality on each finite level, the weighted group Laplacian, inversion of both indices and projection of the two tensor factors. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Covariant row argument, deterministic finite sets, diagonal compression, finite subgroup trace and the cut. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support inverses on affiliated columns, dimensions and products. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Truncation and continuity of products in measure. |
| dependency | [C157](Yin_C_A0157_v1.md#decision-rank-one-separation) | Rank-one boundary and orthogonality, construction at a nontrivial regular projection and the exact division-ring criterion. |

### Decision reviewed-boundary-differential

| Field | Value |
| --- | --- |
| date | 2026-12-20T11:49 |
| status | proved |
| reason | The finite level of a kernel multiplier both reduces the product subspace and has zero pairing with it. This rules out every nonzero level in the torsion-free case. The paired tensor maps retain the full finite-rank condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both isometries, the exact ranks for orthogonal and complementary pairs, all finite-tensor and boundary equivalences with the indicated supports and phases, and the conditional consequence of strong Atiyah failure. |
| argument | [Argument](#argument) | Convolution directions with arbitrary square summable columns, independent rotation and common cuts, orthogonality on each finite level, the weighted group Laplacian, inversion of both indices and projection of the two tensor factors. |
| dependency | [C935](Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Covariant row argument, deterministic finite sets, diagonal compression, finite subgroup trace and the cut. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support inverses on affiliated columns, dimensions and products. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Truncation and continuity of products in measure. |
| dependency | [C157](Yin_C_A0157_v1.md#decision-rank-one-separation) | Rank-one boundary and orthogonality, construction at a nontrivial regular projection and the exact division-ring criterion. |
| support | [LL18 v3](../literature/pdf/LL18--arxiv-v3.pdf#page=9) | The division closure convention of Definition 2.2 and Theorem 2.3(3) as used by C157, with the reversed names in the prose on p. 9 identified in R894. |
| review | [R894](../audits/reviews/Yin_R_A0894_v1.md#finding) | Complete proof with general Gaussian columns, complementary rank, finite-tensor descent in both directions and the fixed-marking criterion. |
