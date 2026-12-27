---
author: Yin
---

# A rectangular estimate with a growing number of channel coordinates

<a id="statement"></a>
## Inputs with a bounded largest row

For the [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider the following real systems.
The intended application is to simultaneous observations on more than a fixed number of levels as in [the count of failed pairs](Yin_C_F0725_v1.md#incidences).
We prove the estimate directly.

Put
\[
  \ell=\log n,\qquad v=\log\ell,\qquad
      0<s=s_n\le \ell,\qquad
      s^2/(\ell v)\longrightarrow\infty,\qquad
      \varepsilon=e^{-s/10},\qquad \rho=\sqrt{v/\ell}.
\]
All assertions are for sufficiently large sizes.
Use a fixed number \(g\) of real site matrices \(X_j\) with zero diagonals.
On \(i<l\) write
\[
       X_{j,il}=\xi_{il,j}/\sqrt n,\qquad X_{j,li}=\sigma_j X_{j,il},
                              \qquad \sigma_j\in\{1,-1\}.
\]
The real vectors \(\xi_{il}\) are independent at different pairs, centered, with
\[
       c I\preceq\mathbb E \xi_{il}\xi_{il}^{\mathsf T}\preceq C I,\qquad
                        \|\xi_{il}\|\le C\sqrt n e^{-s/2} .             \tag{1}
\]
The signs can depend on size.
Only the within-size laws are needed.

For \(I\subseteq[n]\) let \(m=|I|\), and take \(Y\in\mathbb R^{m\times p}\) with rows \(y_i^{\mathsf T}\), \(i\in I\).
For \(p\)-square real matrices \(D,B_1,\ldots,B_g\) write
\[
                  L_I(Y)=YD^{\mathsf T}
                    +\sum_j X_{j,I,I}Y B_j^{\mathsf T}.
\]
For \(E\subseteq\mathbb R^p\) of dimension \(k\) let \(U_E\) have orthonormal columns spanning \(E\) and put
\[
                       M_E=[DU_E,\ B_1U_E,\ldots,B_gU_E].
\]
Write \(s_i\) for decreasing singular values, appending zeros when necessary.
All constants in bounds below are fixed before the size, with \(C_0\ge1\) arbitrary.
Require
\[
 \|D\|,\ \|B_j\|\le\ell^{C_0},\qquad
       \|Y\|_{\rm F}=1,\qquad
                    \max_i\|y_i\|\le\ell^{C_0}/\sqrt n .              \tag{2}
\]
The unmarked matrix norm is the operator norm.
For an output subspace \(Z\subseteq\mathbb R^I\) write \(Z^p\) for matrices with each column in \(Z\).

The following hold simultaneously in the matrices, subspaces and inputs indicated, almost surely eventually under any coupling.

1. Take \(p\le C_0\ell/s\), \(m\ge n-C_0\rho n\) and a prescribed \(Z\) of dimension at most \(C_0\rho n\).
   The rows of \(Y\) belong to a subspace \(E_0\subseteq\mathbb R^p\) on which
   \[
        s_{k+1}(M_E)\ge\ell^{-C_0}
                     \quad(0\ne E\subseteq E_0,\ k=\dim E).           \tag{3}
   \]
   Then
   \[
                        \operatorname{dist}_{\rm F}(L_I(Y),Z^p)
                                             >\varepsilon .           \tag{4}
   \]
   For each fixed \(I\) use up to \(\exp(C_0n)\) prescribed choices of \(Z\), jointly independent of the pairs inside \(I\).
   This permits dependence on all pairs incident to the complement, selecting \(I\) after seeing the array, and selecting a member of its menu.
   Neither \(E_0\) nor the numerical channel matrices require a prescribed menu.
2. Take \(I=[n]\), \(Z=0\), \(p\le C_0\) and require just
   \[
                    s_k(M_E)\ge\ell^{-C_0}
                        \quad(0\ne E\subseteq\mathbb R^p,\ k=\dim E).  \tag{5}
   \]
   Then (4) holds if at least \(\lceil\rho n\rceil\) specified rows of \(Y\) vanish, simultaneously for every choice of such rows.

In particular under (5) at fixed order,
\[
                 \dim_{\mathbb R}\ker L_{[n]}
                             \le (p+1)\lceil\rho n\rceil              \tag{6}
\]
almost surely eventually, uniformly in the stated channel matrices.
This conclusion has no row bound on the kernel.
Realification allows the use of (6) also on complex pencils with the real scalar site matrices.
There is no assertion of a least singular value under (5) alone.

<a id="argument"></a>
<a id="fourier"></a>
## A probability estimate for a fixed input

First, \(\|X_j\|\le\ell^2\) almost surely eventually.
Indeed for \(a=\lceil\ell\rceil\) expand the trace of \((X_j^{\mathsf T}X_j)^a\).
An edge occurring just once gives zero expectation.
For each remaining pattern with \(e\) different edges, the absolute expectation of each product is at most \((C/n)^e\), using (1) and the eventual bound one for the entries.
The walk is connected and has at most \(e+1\) vertices.
The pattern count is at most \((2a)^{2a}\).
Thus the expected trace is at most \(n(C' a)^{2a}\), giving the assertion by Markov's inequality and summation.
Keep this norm test separately from the probabilities below.

For a **fixed** \(I,p,Y,D,B_j\) satisfying (2) put
\[
 S=\left(\sum_j B_jY^{\mathsf T}YB_j^{\mathsf T}\right)^{1/2},\qquad
        J(A)=\sum_i\log^+(s_i(A)/\varepsilon)
\]
with zero contribution for singular value zero.
For every fixed center \(T_0\) we claim
\[
 \Pr\{\|L_I(Y)-T_0\|_{\rm F}\le 4\varepsilon\}
                  \le \exp\{-mJ(S)+O(mp+p^2s)\}.                      \tag{7}
\]
The estimate is uniform for \(n/2\le m\le n,\ p\le C_0\ell/s\).
It does not use (3) or (5).

Here is a smoothing detail suitable for a growing dimension.
For \(t\in\mathbb R\) use
\[
                  f(t)=\int_1^2\left(\frac{\sin(at)}{at}\right)^2 da,
                              \qquad f(0)=1.
\]
It is the characteristic function of a probability with bounded density on \([-4,4]\), by using the sum of two independent uniform variables on \([-a,a]\) at each \(a\).
Also \(f(t)\ge c'/(1+t^2)\).
For \(|t|\ge2\) this follows by integrating the squared sine and using \(a\le2\).
On the compact interval it follows by continuity and positivity.
On the event in (7) the product of \(f\) over all entries of \(\sqrt n(L_I(Y)-T_0)/\varepsilon\) is at least \(\exp(-C'(mp+n))\).

Integrate this product and take absolute values of the joint characteristic function.
Write \(T\) for the matrix of frequencies with rows \(t_i^{\mathsf T}\), each entry in \([-4,4]\).
The coefficient on \(\xi_{il,j}\) in the exponent is
\[
          \varepsilon^{-1}(t_i^{\mathsf T} B_j y_l
                                   +\sigma_j t_l^{\mathsf T}B_j y_i)
                    \quad(i<l,\ i,l\in I).
\]
Its vector in \(j\) times the norm bound in (1) is \(O(\ell^{C'}e^{-s/2}/\varepsilon)=o(1)\).
The squared modulus of a characteristic function at one pair is the expected cosine of the corresponding difference of two independent copies.
Using \(1-\cos t\ge c't^2\) at these arguments and the covariance in (1), the integrand in modulus apart from the bounded density is at most
\[
 \exp(-c'\mathcal Q(T)/\varepsilon^2),\qquad
 \mathcal Q(T)=\sum_j\sum_{i<l,\ i,l\in I}
              (t_i^{\mathsf T}B_j y_l+\sigma_j t_l^{\mathsf T}B_j y_i)^2 .
\]
This accounts for both orders of each pair before using independence.

For one \(j\) put \(A=T B_j Y^{\mathsf T}\).
The corresponding contribution to \(\mathcal Q\) is
\[
        \|A\|_{\rm F}^2+\sigma_j\operatorname{Tr}(A^2)
                                  -(1+\sigma_j)\sum_i A_{ii}^2 .
\]
On \(Y^{\mathsf T}T=0\) we have \(A^2=0\).
The diagonal term costs at most \(2\ell^{4C_0}\|T\|_{\rm F}^2/n\).
The subspace in question has codimension at most \(p^2\).
There we have
\[
    \mathcal Q(T)\ge\|TS\|_{\rm F}^2-o(\varepsilon^2)\|T\|_{\rm F}^2 ,
\]
since \(s\le\ell\).
To integrate, multiply the integrand by \(\exp(-\|T\|_{\rm F}^2)\) at cost at most \(\exp(16mp)\) on the frequency box, then integrate over the full space.
The resulting Gaussian integral is \(\pi^{mp/2}\) times the reciprocal square root of the determinant of the form
\[
                    \|T\|_{\rm F}^2+c'\mathcal Q(T)/\varepsilon^2 .
\]
Its eigenvalues are at least one.
On the indicated subspace it dominates the restriction of \(\tfrac12\|T\|_{\rm F}^2+c'\|TS\|_{\rm F}^2/\varepsilon^2\).
By the min-max principle this costs at most the largest \(p^2\) eigenvalues of the latter form in a lower bound for the determinant.
Their logarithms are \(O(s)\) since \(\|S\|\le C\ell^{C_0}\) and \(v=o(s)\).
The latter determinant on the full space has logarithm at least \(2mJ(S)-O(mp)\), using the \(m\) copies of the eigenvalues on one row.
This proves (7).

<a id="comparison"></a>
## Comparing the two sums of logarithms

Use \(a=1\) for (3) and \(a=0\) for (5).
Put \(Y_0=P_{Z^\perp}Y\), with orthogonal projection in site coordinates.
Suppose (4) fails on the norm test.
Then for every \(w\in\mathbb R^p\),
\[
          \|Y_0D^{\mathsf T} w\|
                  \le\varepsilon\|w\|+\ell^2\sqrt g\,\|S w\| .          \tag{8}
\]
Indeed project the equation onto \(Z^\perp\), apply it to \(w\), and use Cauchy–Schwarz on the \(g\) terms.
We use just (8) as a deterministic restriction when taking nets.

Take the top \(k\) right singular vectors of \(Y_0\) with \(s_k(Y_0)>0\) and let \(E\) be their span.
They lie in \(E_0\) in the first case since all rows of \(Y_0\) do.
On every \(w\),
\[
 \begin{split}
 s_k(Y_0)^2\|M_E^{\mathsf T}w\|^2
  &\le \|Y_0D^{\mathsf T}w\|^2+\sum_j\|Y_0B_j^{\mathsf T}w\|^2\\
  &\le C'\ell^4\big(\|S w\|^2+\varepsilon^2\|w\|^2\big).
 \end{split}
\]
The singular value hypotheses and the min-max principle imply
\[
             s_{k+a}(S)+\varepsilon\ge
                          c'\ell^{-C_0-2}s_k(Y_0).
\]
In particular the sum of the contributions to \(J(S)\) at indices \(a+1,\ldots,p\) dominates \(J(Y_0)-O(pv)\).
This comparison charges only \(O(v)\) at each index, even for arbitrarily small nonzero singular values.

In both cases
\[
                            \|S\|\ge\ell^{-C_1}                       \tag{9}
\]
for a fixed \(C_1\).
In the first case apply (3) on each nonzero row line of \(Y\).
Since \(DU_E\) has at most one column on this line, the Frobenius norm of the concatenation of the \(B_j U_E\) is at least \(\ell^{-C_0}\) by rank-one approximation.
Thus \(\operatorname{Tr} S^2\ge\ell^{-2C_0}\).
In the second case (5) on the row lines gives
\[
             \|YD^{\mathsf T}\|_{\rm F}^2+\operatorname{Tr}S^2
                                       \ge\ell^{-2C_0}.
\]
Here \(Y_0=Y\), so summing (8) squared over a basis gives (9) also in this case.
Consequently
\[
      J(S)\ge J(Y_0)+a\,s/10-O(pv),\qquad
      J(S)\ge s/10-O(v).                                               \tag{10}
\]

<a id="nets"></a>
## Nets using the singular values of the input

Fix \(I,p\) and one prescribed \(Z\), conditioning only on that choice from the independent data.
In the second case fix \(b=\lceil\rho n\rceil\) zero rows, and in the first set \(b=0\).
Let \(z=\dim Z\), so \(bz=0\).
For a norm-test witness the orthogonal projection \(T_0\) of \(L_I(Y)\) onto \(Z^p\) has Frobenius norm at most \(\ell^{C_2}\) with a fixed \(C_2\).
Use cells of diameter at most \(\varepsilon\ell^{-C_3}\) in the Frobenius norm for \(T_0,Y,D,B_j\), with \(C_3\) sufficiently large depending only on the fixed bounds.
On the norm test, varying all data within such a cell increases the error in the original equation by at most \(2\varepsilon\).
Use one representative in each occupied cell subject only to the deterministic conditions, including (8), the projection target bound and its membership in \(Z^p\), without imposing the original random equation or the norm test.
The existence of a suitable \(E_0\) in the first case can be included as a deterministic condition.
The probability (7) for each representative bounds the probability of a norm-test witness in that cell.

For precision, bin every positive singular value of \(Y_0\) above \(\varepsilon\) using dyadic intervals starting at \(\varepsilon\) and keep the interval \([0,\varepsilon]\) as one bin.
With upper endpoints \(u_i\) put \(J_*=\sum_i\log(u_i/\varepsilon)\).
Then \(J(Y_0)\le J_*\le J(Y_0)+p\log 2\).
There are at most \((C's)^p\) bin choices.
For fixed bins we claim that the logarithm of the number of cells is at most
\[
          (m-b-z)J_*+O(mp v+zp s+p^2s).                               \tag{11}
\]
Indeed, use the right orthogonal matrix of a singular value decomposition and the \(p\) columns of \(Y_0\) in that basis.
The latter belong to a fixed space of dimension \(m-b-z\) and have norms at most \(u_i\).
The space is \(Z^\perp\) in the first case and the space with the indicated zero rows in the second.
Cover each of these columns by balls at radius \(\varepsilon\ell^{-C_4}\).
The volume bound obtained by packing disjoint balls of half this radius gives the first term of (11) and \(O(mp v)\) more.
Take \(C_4\) sufficiently large to absorb factors \(\sqrt p\), conversion from radii to diameters, and the multiplication by the right orthogonal matrix.
The latter matrix and the channel matrices cost \(O(p^2s)\) by the same Euclidean covering bound on spaces of dimension \(O(p^2)\).
The component \(P_ZY\) and \(T_0\) cost \(O(zps)\).
Selecting representatives within these cells therefore gives (11).
The probability estimates are conditional for each fixed subspace, with bounds independent of it.
All events can be taken measurable by finite-dimensional matrix inequalities and existence of real coordinates, including orthonormal bases for the tested subspaces and projections.

Use (7), (10) and (11).
In case 1 we have \(z=O(\rho n)\), \(p v=o(s)\) and \(\rho p=o(1)\).
The logarithm of the union bound for fixed bins is at most
\[
           -m s/10+O(mp v+\rho np s+p^2s) \le -n s/20
\]
eventually.
In case 2 the input term costs at most \((n-b)J(S)+O(nv)\).
Thus the logarithm is at most
\[
                 -b(s/10-O(v))+O(nv+p^2s)\le -\rho ns/20
\]
eventually, since \(\rho s/v\to\infty\).
All bin choices, channel orders, site subsets and permitted menus are absorbed, with summable remaining probability.
The norm test holds almost surely eventually.
This proves (4) in both cases.

<a id="nullity"></a>
## Passing to an entire kernel at fixed order

If (6) fails, imposing the \(b\) zero rows leaves a kernel subspace of dimension \(r>b\).
In an orthonormal basis of this subspace use independent standard real Gaussian coordinates.
Their squared norm is at least \(r/2\) with probability tending to one by its variance \(2r\).
Every original scalar coordinate has variance at most one by orthogonal projection, so the maximum of their moduli is at most \(3\sqrt{\ell}\) with probability tending to one by the Gaussian tail and a union bound.
After normalization there thus exists a kernel vector of Frobenius norm one with row norms at most
\[
            3\sqrt{2p\ell/r} \le \ell/\sqrt n
\]
eventually since \(p\) is fixed and \(r\ge\rho n\).
It would satisfy (2) and violate the second conclusion.
This proves (6).
In a complex pencil use the real and imaginary parts as the \(p\) real coordinates and check (5) on **real** subspaces.
For example if some fixed-order real auxiliary matrices \(U_j\) with norms bounded by \(\ell^{C'}\) give an invertible substitution
\[
                  D\otimes I+\sum_j B_j\otimes U_j
\]
with inverse norm at most \(\ell^{C'}\), (5) follows with an increased \(C_0\).
Indeed if \(s_k(M_E)\) is small, approximate all its columns by projection onto \(k-1\) output dimensions.
On \(E\) amplified by the auxiliary space the projected substitution has a kernel by dimension.
On a unit kernel vector the original substitution then has norm at most \((1+\sum_j\|U_j\|)s_k(M_E)\).
The inverse bound gives the claimed lower threshold.

## Current assessment

[Selected decision](#decision-growing-square-reviewed)

## Assessment history

### Decision growing-square-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:50 |
| status | open |
| reason | The proposed proof estimates a full sample by Fourier integration on the two orders of each pair and counts the singular values of the projected input before choosing nets. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Quantitative rectangular estimate](#statement) | Simultaneous lower bounds for inputs with small row norms, including growing orders, and the fixed order nullity conclusion. |
| argument | [Fixed-input estimate](#argument) | Characteristic functions with symmetric or skew symmetric reflections, singular value comparison and covering. |
| support | [Two sums of logarithms](#comparison) | Counting the drift on the projected columns and gaining at least one singular value in the first case. |
| support | [Uniformity](#nets) | All numerical channel choices and prescribed translations, with the dimension and rate costs. |
| support | [Kernel dimension](#nullity) | Fixed-order consequence and sufficient amplified test on real subspaces. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Input context for the affine realizations on singular samples. |
| support | [the count of failed pairs](Yin_C_F0725_v1.md#incidences) | Application motivating the variable order regime, with no mathematical input used. |

### Decision growing-square-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:56 |
| status | proved |
| reason | The independent review verifies the fixed-input probability, both uniform covering estimates, the dimension bounds and the application to entire kernels. The prescribed output spaces in the first estimate must be independent of the interior pairs at fixed sites, and the singular value tests use real subspaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Quantitative rectangular estimate](#statement) | Simultaneous lower bounds for inputs with small row norms, including growing orders, and the fixed order nullity conclusion. |
| argument | [Fixed-input estimate](#argument) | Characteristic functions with symmetric or skew symmetric reflections, singular value comparison and covering. |
| support | [Two sums of logarithms](#comparison) | Counting the drift on the projected columns and gaining at least one singular value in the first case. |
| support | [Uniformity](#nets) | All numerical channel choices and prescribed translations, with the dimension and rate costs. |
| support | [Kernel dimension](#nullity) | Fixed-order consequence and sufficient amplified test on real subspaces. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Input context for the affine realizations on singular samples. |
| support | [the count of failed pairs](Yin_C_F0725_v1.md#incidences) | Application motivating the variable order regime, with no mathematical input used. |
| review | [Independent review](../audits/reviews/Yin_R_F0737_v1.md#finding) | Independent review of the growing-order rectangular estimate, the fixed-order nullity bound and the amplified test. |
