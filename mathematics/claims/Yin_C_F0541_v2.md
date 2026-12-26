---
author: Yin
---

# Comparing matrix responses at two sites when the noise rank is greater than one

<a id="statement"></a>
## Two tests for the ordered changes

Fix \(r\ge2\), write \(E=M_r(\mathbb C)\), and let \(x\) vary over a fixed-dimensional complex coordinate space.
We use sequences indexed by \(n\), allowing subsequences.
Write \(e^{o(n)}\) in upper bounds for factors with positive log \(o(n)\).
All such bounds are uniform over any indices under consideration.
Use Hilbert–Schmidt norms on \(E\) and Euclidean norms on vectors and coefficient lists.
In fixed dimensions we may use the equivalent operator norms.
A linear map onto \(E\) is called surjective with the indicated cost if it has a linear right inverse of norm at most that cost.

The following two facts concern the [first remaining singular directions](Yin_C_F0540_v1.md#ordinary) in the [planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

1. Suppose \(F,G,U,V\) are linear maps to \(E\), of norms at most \(e^{o(n)}\), with \(F,G\) surjective at cost \(e^{o(n)}\).
   Let \(t\ge an\) for fixed \(a>0\), with no upper bound, and \(0<\delta<a/10\).
   Suppose
\[
           \|G(x)U(x)+V(x)F(x)\|\le e^{-t+o(n)}
                                                    \quad(\|x\|\le1).
                                                                         \tag{1}
\]
   Then either
\[
                         \|U|_{\ker F}\|\le e^{-t/2+\delta n}           \tag{2}
\]
   or, for all sufficiently large indices where (2) fails,
\[
                 G=B F C+O(e^{-2\delta n+o(n)})                       \tag{3}
\]
   for invertible \(B,C\in E\) with both norms and both inverse norms at most \(e^{o(n)}\).
   The error in (3) is a norm bound on linear maps.
   Transposition in (1) gives the analogous conclusion for \(V^{\mathsf T}\) on the kernel of \(G^{\mathsf T}\).
   The [coordinate test below](#coordinates) detects (3) at exponential accuracy without a choice of \(B,C\) in advance.

2. In the [second-site experiment](#experiment) below, for a family of a base and five changes of the same star, the left and right response forms cannot satisfy relations (3) at a common positive fraction of sites, even allowing separate matrices on each side at each member and site.
   The precise deterministic conclusion uses two tests of [polynomial site visibility](Yin_C_F0539_v1.md#statement).
   In particular the prohibited relation has **no transpose on \(F\)**.
   The claim gives no such exclusion for \(B F^{\mathsf T} C\).

<a id="argument"></a>
## A large value on the kernel must be invertible

Suppose (2) fails and take a unit \(v\in\ker F\) with \(D=U(v)\) of norm \(u>e^{-t/2+\delta n}\).
Set \(H=G(v)\), \(Z=V(v)\).
Substitution and polarization give
\[
       \|H D\|\le e^{-t+o(n)},\qquad
          G(y)D+Z F(y)=-H U(y)+O(e^{-t+o(n)})\qquad(\|y\|\le1).
\]
The least singular value of \(H\) is at most \(e^{-t+o(n)}/u\) by the first inequality.
Choose a unit row \(b\) nearly annihilating \(H\) at this bound.
Then
\[
        \|bG(y)D+bZ F(y)\|\le e^{-t+o(n)}/u
\]
on the unit ball, since \(u\le e^{o(n)}\).
The right inverse for \(G\) allows \(bG(y)\) to be any unit row at cost \(e^{o(n)}\), so
\[
                u\le e^{o(n)}\|bZ\|+e^{-t+o(n)}/u .
\]
For a unit column \(w\) minimizing \(\|Dw\|\), apply the row inequality to \(w\).
The right inverse for \(F\) allows \(F(y)w\) to be any unit column at cost \(e^{o(n)}\).
It follows that
\[
        \|bZ\|\le e^{o(n)}s_{\min}(D)+e^{-t+o(n)}/u .
\]
As \(e^{-t}/u^2<e^{-2\delta n}\), this proves \(s_{\min}(D)\ge u e^{-o(n)}\).
Hence \(\|H\|\le e^{-t+o(n)}/u\), and multiplying the polarized equation on the right by \(D^{-1}\) gives (3) with \(B=-Z/u,\ C=uD^{-1}\).
The second factor and its inverse are bounded by \(e^{o(n)}\).
By the right inverse for \(F\), the map \(X\mapsto BXC\) has norm at most \(e^{o(n)}\), so \(B\) does too.
Composing (3) with a right inverse for \(G\) gives a right inverse for \(X\mapsto BXC\) of norm \(e^{o(n)}\) by a Neumann series.
This also gives the inverse bound for \(B\).

A useful input to (1) consists of upper bounds \(e^{-t+o(n)}\) just on the corners \(x_0=1,\ x_i\in\{0,1\}\) for \(i>0\).
Delete at most \(4r^3\) positive coordinates, retaining \(x_0\).
Then (1) holds on the remaining coordinate space, without any scaling of \(t\).
Indeed each entry is a quadratic of symmetric rank at most \(4r\).
Double differences give the mixed coefficients between distinct positive indices.
If more than \(4r\) positive diagonals were larger than \(C_r e^{-t+o(n)}\), with a sufficiently large constant multiplying the common corner bound, a principal submatrix of order \(4r+1\) would be invertible by diagonal dominance.
Discard the large diagonals for all \(r^2\) entries.
Single differences now give the remaining coefficients with \(x_0\), and the all-zero positive corner gives the last one.
This is the matrix version of the [corner argument](Yin_C_F0473_v1.md#proof).

<a id="coordinates"></a>
## Comparing two-sided multiplications by finitely many rational expressions

Take linear forms \(F\) on \(m\ge r^2\) labeled coordinates.
Assume its first \(r^2\) value matrices \(F_p=F(e_p)\) are a basis of \(E\) of norm and inverse basis norm at most \(e^{o(n)}\), \(F_1^{-1}\) exists with norm at most \(e^{o(n)}\), and all values are bounded by \(e^{o(n)}\).
Use the same assumptions for \(G\).
Write \(Z_p=F_1^{-1}F_p\).
For \(I(F)\) record the coordinates of every \(Z_p\) and every \(Z_p Z_q\) for \(p,q\le r^2\) in the basis \(Z_1,\ldots,Z_{r^2}\), including the individual \(Z_p\) also for \(p>r^2\).
Use a fixed order in defining these rational expressions.
They are unchanged by \(F\mapsto BFC\) with arbitrary invertible factors, since the \(Z_p\) are conjugated by \(C\).
At the indicated bounds all numerators and reciprocal denominators in the determinant formulas cost at most \(e^{o(n)}\).
If \(G=BFC+O(e^{-cn+o(n)})\) for fixed \(c>0\) with the bounds on the factors in (3), then \(\|I(F)-I(G)\|\le e^{-cn+o(n)}\) by subtraction of the rational expressions.

Conversely, this last bound gives \(G=BFC+O(e^{-cn+o(n)})\) with the same subexponential conditioning.
To see this, write \(Z'_p\) for the corresponding normalized matrices for \(G\).
Map the first basis to the second by \(T:E\to E\).
Both \(T,T^{-1}\) have norm at most \(e^{o(n)}\), \(T(I_r)=I_r\), and the recorded data give
\[
   T(Z_p)=Z'_p+O(e^{-cn+o(n)})\quad(1\le p\le m),\qquad
   T(A)T(B')=T(AB')+O(e^{-cn+o(n)})
\]
for unit matrices \(A,B'\), by expanding in the basis.
Choose a unit \(v\) with \(\|T(E_{11})v\|\ge e^{-o(n)}\) for the standard matrix units.
Let \(S\) have columns \(T(E_{a1})v\).
Then \(T(E_{1b})S e_a=\delta_{ab}T(E_{11})v+O(e^{-cn+o(n)})\), proving \(\|S^{-1}\|\le e^{o(n)}\) by testing a largest component of any unit coefficient column.
Similarly \(T(E_{ab})S=S E_{ab}+O(e^{-cn+o(n)})\).
Thus \(Z'_p=S Z_p S^{-1}+O(e^{-cn+o(n)})\), and \(B=G_1 S F_1^{-1},\ C=S^{-1}\) work.
This test also works for any fixed ordered subset of the coordinates satisfying the same hypotheses.

<a id="experiment"></a>
## Five changes at another site

Here are the hypotheses and precise assertion of the second test.
Use \(x\in\mathbb C^m\) with \(m\ge21 r^2\).
Work on complex spaces of size \(N=O(n)\) with at most \(n\) marked coordinate groups of size \(r\), using \(\iota_i,\pi_i\) for their insertion and restriction.
Take one such group \(k\) and invertible matrices
\[
                  D_s=D_0+\iota_k U_s+V_s\pi_k\qquad(1\le s\le5)
\]
of size \(N\).
Let \(c(x),b(x)\) be common linear forms of sizes \(N\)-by-\(r\) and \(r\)-by-\(N\) respectively, and write
\[
       f^s=-D_s^{-1}c,\qquad g^s=-bD_s^{-1},\qquad
              F_i^s=\pi_i f^s,\qquad G_i^s=g^s\iota_i
                                          \qquad(0\le s\le5).
\]
Assume all \(f^s,g^s,U_s,V_s\) have norm at most \(e^{o(n)}\), and \(X_s=F_k^s\) is surjective at cost \(e^{o(n)}\) for \(1\le s\le5\).
No bound on any \(D_s^{-1}\) is required.
For a family of \(N\)-by-\(b_0\) columns \(Y\) we will test the entries of the \(r\)-by-\(b_0\) blocks \(\pi_iY\).
Use the following two hypotheses with a fixed small fraction \(\eta>0\).

* Flatten the \(mr\) columns of \(f^0\) in the coordinate basis of \(x\), using the \(r\) columns at each coordinate.
  For every unit homogeneous polynomial of degree \(r^2\) in the block entries of this matrix the value has modulus at least \(e^{-o(n)}\) except on fewer than \(\eta n\) sites.
* There is a fixed integer \(d_r>0\) with
\[
           \binom{5r^2+d_r-1}{d_r}>
                 \binom{2r^2+10+2d_r-1}{2d_r}.                        \tag{4}
\]
  Use any such integer, which exists by \(5r^2>2r^2+10\).
  Require the same polynomial test with degree \(d_r\) on the \(6r\) columns of
\[
              D_0^{-1}[\ \iota_k\ \ V_1\ \ V_2\ \ V_3\ \ V_4\ \ V_5\ ].
\]
Use coefficient norm one, and in each test require one common subexponential lower bound, allowing the exceptional sites to vary with the polynomial.

Then for every fixed \(c_0>0\) there cannot be at least \(3\eta n\) sites at each of which **all six members** admit
\[
                    G_i^s=B_i^s F_i^s C_i^s+O(e^{-c_0 n+o(n)})         \tag{5}
\]
as linear maps, with invertible factors whose norms and inverse norms are at most \(e^{o(n)}\).
The assertion is eventual along any sequence with the indicated bounds.

<a id="agreement"></a>
## Comparing the six maps on a common subspace

Suppose (5) holds on such sets along a subsequence.
The inverse identities give
\[
 \begin{split}
      f^s-f^0&=-D_0^{-1}\iota_k U_s f^s-D_0^{-1}V_s X_s,\\
      g^s-g^0&=-G_k^s U_s D_0^{-1}-g^s V_s\pi_k D_0^{-1}.
 \end{split}                                                           \tag{6}
\]
Use the common kernel in \(x\) of the twenty matrix forms
\[
                U_s f^s,\ X_s,\ G_k^s,\ g^s V_s\qquad (1\le s\le5).
\]
Its dimension is at least \(r^2\).
On it both families are unchanged.
Fix \(r^2\) orthonormal directions in this kernel.
The determinant testing that \(F_i^0\) on those directions gives a basis of \(E\) is a homogeneous polynomial of degree \(r^2\) in the first tested block.
Its coefficient norm is bounded below by a fixed positive number.
Indeed the directions can be sent to the matrix units by a linear map of bounded norm, at which the determinant has modulus one.
Outside fewer than \(\eta n\) exceptional sites we thus get a basis with inverse norm at most \(e^{o(n)}\), using also the upper bounds.

At each remaining site under (5), the six maps \(A\mapsto B_i^s A C_i^s\) agree up to \(e^{-c_0 n+o(n)}\) on this basis and hence in operator norm.
Consequently we can use just \(B_i=B_i^0,C_i=C_i^0\) for the differences:
\[
      B_i(F_i^s-F_i^0)
             =(G_i^s-G_i^0)C_i^{-1}+O(e^{-c_0 n+o(n)}).               \tag{7}
\]
Only the accuracy on bounded response forms has been used.

<a id="dimension"></a>
## A low-dimensional constraint with no inverse norm loss

Let \(\mathcal H\) be the space of linear maps from \(\mathbb C^m\) into \(\mathbb C^r\) with the coefficient norm.
For each \(s\) the columns on the right of (7), before the error, lie in a fixed subspace \(\mathcal L_s\subset\mathcal H\) of dimension at most \(2r\).
Indeed they are combinations of the columns of \(G_k^s,g^s V_s\) by (6).
Let \(P_s\) project off \(\mathcal L_s\), acting on each column.

Abbreviate
\[
     H_i=\pi_i D_0^{-1}\iota_k,\quad W_i^s=\pi_i D_0^{-1}V_s,\quad
                       R_s=U_s f^s .
\]
Then \(\Delta_i^s=F_i^s-F_i^0=-H_i R_s-W_i^s X_s\).
Choose a right inverse \(J_s:E\to\mathbb C^m\) to \(X_s\) of norm at most \(e^{o(n)}\).
For a matrix form \(Z\) write \(\mathcal E_s(Z)=Z(J_s(I_r))\).
This operation commutes with left multiplication, and \(\mathcal E_s(X_s)=I_r\).
Put
\[
         T_s=\mathcal E_s(R_s),\qquad
         M_i^s=\mathcal E_s(\Delta_i^s)=-W_i^s-H_iT_s,\qquad
                    R'_s=R_s-T_s X_s .
\]
Thus
\[
             \Delta_i^s=M_i^s X_s-H_i R'_s,\qquad
             \|M_i^s\|\le e^{o(n)} .                                   \tag{8}
\]
In particular the bound follows from the response difference, even when the two terms defining \(M_i^s\) separately have no usable upper bound.

Consider the linear operator
\[
             \mathcal A_s:E\longrightarrow\mathcal H^r,\qquad
                               Y\longmapsto P_s(Y X_s).
\]
All but its last two singular values in decreasing order are at least \(e^{-o(n)}\).
To prove this take three Hilbert–Schmidt orthonormal matrices \(Y_1,Y_2,Y_3\) and consider the \(3r\) columns of \(Y_a X_s\) together.
The minimum stretch of this column list in \(\mathcal H\) is at least \(e^{-o(n)}\).
Indeed for coefficient columns \(v_a\in\mathbb C^r\) we have
\[
      \sum_{i,j=1}^r\Big\|\sum_{a=1}^3 Y_a E_{ij}v_a\Big\|^2
                                                =\sum_{a=1}^3\|v_a\|^2 ,
\]
and one can realize \(E_{ij}\) by \(J_s(E_{ij})\) at the stipulated cost.
Projection off a space of dimension at most \(2r\) cannot send all these columns close to zero beyond that scale, since some unit combination already has zero projection onto \(\mathcal L_s\).
Use the last three right singular vectors for the three \(Y_a\) to obtain the assertion.

Projecting (7) and using (8) gives
\[
        \mathcal A_s(B_i M_i^s)
                      =P_s((B_i H_i)R'_s)+O(e^{-c_0 n+o(n)}).
\]
Invert \(\mathcal A_s\) on the first \(r^2-2\) singular directions, extending that inverse by zero on the perpendicular output space.
This costs \(e^{o(n)}\).
It follows that \((B_i M_i^s)_{s=1}^5\) is within \(e^{-c_0 n+o(n)}\) of a fixed linear subspace \(\mathcal E\subset E^5\) of dimension at most \(r^2+10\).
The common parameter \(B_iH_i\) costs at most \(r^2\) dimensions and each of the five remaining pairs of singular coordinates costs two.
No bound on the common parameter is involved.

There is a homogeneous polynomial \(p\) of degree \(d_r\), of coefficient norm one, vanishing on
\[
                 \{(B Y_s)_{s=1}^5:B\in E,\ (Y_s)_s\in\mathcal E\}.
\]
Indeed substitution maps degree-\(d_r\) forms in \(5r^2\) variables to degree-\(2d_r\) forms in at most \(2r^2+10\) variables, and (4) gives a nontrivial kernel.
Taking \(B=B_i^{-1}\) and approximating as above gives
\[
                             |p((M_i^s)_s)|\le e^{-c_0 n+o(n)} .
\]
The two arguments in this approximation have norm at most \(e^{o(n)}\) by (8), so the fixed degree and coefficient normalization justify this error.
By (8) the expression is a single homogeneous polynomial of degree \(d_r\) in the second tested block.
Its coefficient norm is at least one, since setting \(H_i=0\) gives \(p((-W_i^s)_s)\) in independent formal coordinates.
This contradicts the second polynomial test outside a further \(\eta n\) sites, proving the assertion.
The strict dimension comparison \(5r^2>2r^2+10\) is where rank one is excluded.

<a id="use"></a>
## Obtaining the polynomial hypotheses from sparse forces

Here is one way to verify the two tests when \(D_0\) is a principal deletion of the [ordinary matrix](Yin_C_F0523_v1.md#statement), deleting the first \(r\) channels of a site \(j\) in the indicated set of available sites.
Use the remaining first \(r\) channels at other sites for \(\iota_i,\pi_i\).
Suppose the flattened \(c\) and the matrix \([\,\iota_k\ V_1\ \cdots\ V_5\,]\) each have minimum stretch at least \(e^{-o(n)}\) and are supported on boundedly many available sites different from \(j\).
Use the [force bound (1)](Yin_C_F0523_v1.md#statement) and [polynomial site estimate](Yin_C_F0539_v1.md#statement) with sufficient widths, degrees and source counts, at the evaluation being tested.
The two matrices of solution columns, padded with zero on the deleted coordinates, have residual supported on just the forcing sites and \(j\).
Any unit combination has residual at least \(e^{-o(n)}\) from the specified forces on the undeleted coordinates.
The force bound gives minimum stretch at least \(e^{-o(n)}\) for the solution columns.
For a matrix \(Y\) of these padded columns write \(Y=Z(Y^*Y)^{1/2}\) with \(Z\) isometric.
After substituting the right factor into any normalized homogeneous polynomial of the stated degree on the selected rows, the coefficient norm is at least \(e^{-o(n)}\), by the norm of the inverse substitution in fixed dimension.
Apply the polynomial observation to \(Z\) with zero residual outside the sources.
This gives the tests even for the unbounded inverse columns, without requiring the forward substitution to have small norm.
For the first test alone in the transpose orientation require that the flattened \(b^{\mathsf T}\) has the same source support condition and the same minimum stretch bound as the flattened \(c\).
The resulting first solution matrix is \(-D_0^{-\mathsf T}b^{\mathsf T}\), obtained by applying the preceding argument just to that force list.
For the second test in the transpose orientation require separately that
\[
             [\ \iota_k\ \ U_1^{\mathsf T}\ \ \cdots\ \ U_5^{\mathsf T}\ ]
\]
satisfies the same support and minimum stretch conditions.
Indeed \(D_s^{\mathsf T}-D_0^{\mathsf T}=U_s^{\mathsf T}\pi_k+\iota_k V_s^{\mathsf T}\), so these are the new column forces.
The same proof uses the transposed ordinary operator with the conjugated correction range, residual supported on those sites and \(j\), and the force bound in that orientation.
In the special case \(U_s=V_s^*\) this second force list is the entrywise conjugate of the original one, since coordinate insertions are real, and hence automatically has the same support and singular values.
The first transpose test uses no such relation.
This specifies both force lists in place of the last sentence of the [earlier application](Yin_C_F0541_v1.md#use), whose hypotheses on \(b\) alone do not control the second list.

## Current assessment

[Selected decision](#decision-lists-reviewed)

## Assessment history

### Decision lists-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:29 |
| status | open |
| reason | This version specifies each transpose force list independently. Its two deterministic response tests are unchanged. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two tests](#statement) | Half precision on the kernel or two-sided multiplication, and the second-site exclusion. |
| argument | [Kernel test](#argument) | Polarization and singular bounds, including the reduction from corners. |
| support | [Coordinates](#coordinates) | Rational invariants, approximate multiplication and subexponential conditioning. |
| support | [Experiment](#experiment) | Exact second-site hypotheses and asserted obstruction. |
| support | [Agreement](#agreement) | Restricting to common unchanged directions. |
| support | [Dimension](#dimension) | Column spaces, bounded differences and the homogeneous polynomial contradiction. |
| support | [Forces](#use) | Passing the two polynomial tests from ordinary matrices. |
| support | [Planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the tests. |
| support | [Remaining indices](Yin_C_F0540_v1.md#ordinary) | Context of the rank threshold. |
| support | [Corner calculation](Yin_C_F0473_v1.md#proof) | Scalar antecedent of the matrix corner estimate. |
| dependency | [Bound on the forces](Yin_C_F0523_v1.md#statement) | All channels over boundedly many available sites. |
| dependency | [Polynomial observations](Yin_C_F0539_v1.md#statement) | Fixed widths, degrees and residual supports. |

### Decision lists-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:33 |
| status | proved |
| reason | The new independent review verifies the whole version including the separate transpose inputs. Each force test requires its own support and minimum stretch bound. The common-site threshold is three times the exceptional fraction of each test. The additional surjectivity hypothesis in a full transposed experiment remains necessary as an input to that experiment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two tests](#statement) | Half precision on the kernel or two-sided multiplication, and the second-site exclusion. |
| argument | [Kernel test](#argument) | Polarization and singular bounds, including the reduction from corners. |
| support | [Coordinates](#coordinates) | Rational invariants, approximate multiplication and subexponential conditioning. |
| support | [Experiment](#experiment) | Exact second-site hypotheses and asserted obstruction. |
| support | [Agreement](#agreement) | Restricting to common unchanged directions. |
| support | [Dimension](#dimension) | Column spaces, bounded differences and the homogeneous polynomial contradiction. |
| support | [Forces](#use) | Passing the two polynomial tests from ordinary matrices. |
| support | [Planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the tests. |
| support | [Remaining indices](Yin_C_F0540_v1.md#ordinary) | Context of the rank threshold. |
| support | [Corner calculation](Yin_C_F0473_v1.md#proof) | Scalar antecedent of the matrix corner estimate. |
| dependency | [Bound on the forces](Yin_C_F0523_v1.md#statement) | All channels over boundedly many available sites. |
| dependency | [Polynomial observations](Yin_C_F0539_v1.md#statement) | Fixed widths, degrees and residual supports. |
| review | [Independent review](../audits/reviews/Yin_R_F0544_v2.md#finding) | Fresh check of the full statement, both arguments, and all four force-list uses. |
