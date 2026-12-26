---
author: Yin
---

# Common perturbations for repeated simple factors

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) I obtain the [determinant comparison](Yin_C_F0627_v1.md#comparison) with the **same** low-rank perturbation in every copy of a simple type.
The [obstruction to separate tests](Yin_C_F0627_v1.md#repetition) makes the distinction important.
The new small factor is the norm of a polynomial in auxiliary inverse matrices.
Equal variables are substituted **before** taking the norm, so all cancellations between copies are retained.
There is a [joint maximum](#statement) using only the original sample, and also a [successive version](#successive) with one independent Gaussian product per type.

<a id="statement"></a>
## One inverse test for each type of diagonal action

Use the [arrays, free model, realization and completed matrix](Yin_C_F0627_v1.md#comparison) from the separate-factor comparison.
In particular all strict upper entries in the independent Hermitian arrays are centered with second absolute moment \(1/n\), with (L-off), (D-trunc) and any coupling across sizes.
The fixed affine blocks give
\[
 R=D-CQ^\dagger B,\qquad
 M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
 N_z=\begin{pmatrix}D-z&C\pi_{K^\perp}\\
                \pi_{L^\perp}B&Q+F_0\end{pmatrix}
\]
with \(K=\ker Q,\ L=\ker Q^*\) and \(F_0\) a level-independent partial isometry with initial space \(K\) and final space \(L\).
The orders of \(D,Q\) are \(m,q\), and \(p=m+q\).
At free standard semicirculars \(s\) in a finite von Neumann algebra with faithful normal tracial state, assume \(Q(s)\) injective and write \(\mu\) for the Brown probability of \(D(s)-C(s)Q(s)^{-1}B(s)\) with normalized channel trace and affiliated inverse.
Write \(U_\mu\) for its ordinary logarithmic potential.

Use the [fixed algebraic flag](Yin_C_F0592_v1.md#assembly) \(U M_z V\) with \(b\) strict diagonal blocks over one finite extension of \(\mathbb C(z)\).
Change diagonal bases so that equivalent tuples are identical and all tuples equivalent to complex constants are constant.
Here equivalence uses separate input and output basis changes over the field.
Use \(a\in\mathcal A\) for the **nonconstant** equivalence classes and \(m_a,p_a\) for the multiplicity and single-copy order of class \(a\).
The copies need not be consecutive in the flag.
The upper off-diagonal blocks are unrestricted.

Take the [ordinary sites](Yin_C_F0502_v1.md#ordinary) \(O=T^c\).
Choose level-independent spaces as in the earlier comparison, with the same choices in every copy of a class.
Thus \(E\subset\mathbb C^n\) contains \(\mathbb C^T\) and all physical channel images of \(K,L\).
The prescribed input and output spaces \(X_a,Y_a\) in one copy have the same dimension \(u_a\) and contain \(E^{p_a}\).
Allow measurable dependence on the original sample, with
\[
     u=p\dim E+\sum_a m_a u_a=o(n),\qquad
     h=\sum_a m_a\lceil400p_a^2\log n\rceil,\qquad
     10(b+1)(u+h+1)\le r_a=o(n)                                      \tag{1}
\]
eventually almost surely, using integer widths.
Use common orthonormal coordinates on the complementary spaces within each class, of dimension \(N_a=p_a n-u_a\).
Let \(\iota,\kappa\) embed their direct sums over all copies in the full input and output, respectively.
For matrices \(F_a\) of orders \(N_a\), set
\[
  \mathcal D(F)=\bigoplus_a I_{m_a}\otimes F_a,\quad
  A_0=U N_z V,\qquad Z=\iota^* A_0^{-1}\kappa .
\]
The copy order in the embeddings agrees with the direct sum.
Put
\[
     K_{\mathbf r}(Z)=\max_{\substack{\|F_a\|\le1\\
                              \operatorname{rank}F_a\le r_a\ \forall a}}
                    |\det(I+\mathcal D(F)Z)| .
\]
This is at least one.
With real scalars \(c_n\) common to all disks and sheets, we have
\[
          \frac{\log|\det(R-z)|+\log K_{\mathbf r}(Z)}{n}-c_n
                           \longrightarrow m U_\mu(z) .              \tag{2}
\]
Convergence is almost sure in every finite \(L^v_{\rm loc}\), \(v\ge1\), in planar area taking maximum absolute error over sheets.
As in the [centered kernel argument](Yin_C_F0510_v1.md#centering), weak convergence of the eigenvalue probabilities of \(R\) to \(\mu\) on such paths is equivalent to vanishing local \(L^1\) oscillation of the normalized log maximum after subtraction of its unit disk mean on one sheet selection.
The empty list gives \(K_{\mathbf r}=1\).

We also prove the [comparison by successive class additions](#successive), the [uniform Gaussian estimate](#random) and the [realization of the common directions](#actions) for a suitable choice of the flag.
In the [example with two copies](#example) the logarithm of the joint test divided by \(n\) tends to zero locally in every finite power.

<a id="argument"></a>
<a id="polynomial"></a>
## Combining the small minors before estimating them

Use [the exceptional axes and balance argument](Yin_C_F0627_v1.md#balance).
In each copy the free square, from \(X_a^\perp\) to \(Y_a^\perp\), of the corresponding diagonal block of \(A_0\) is the same matrix \(D_a^0\).
Indeed \(U(N_z-M_z)V\) vanishes after compression to the physical complement of \(E\) on both sides.
Set
\[
     B_0=A_0-\kappa\mathcal D(D^0)\iota^*,\qquad
     P(Y)=\det(B_0+\kappa\mathcal D(Y)\iota^*).
\]
Here \(Y=(Y^{(a)})_a\) denotes variable matrices, separate from the prescribed spaces \(Y_a\).
For invertible \(Y^{(a)}\) there is an identity
\[
       P(Y)=\prod_a(\det Y^{(a)})^{m_a}\,
                       G\big(((Y^{(a)})^{-1})_a\big),\qquad
                       \deg G\le d=2bu .                              \tag{3}
\]
More precisely \(G(W)\) is a linear combination of products of at most \(m_a\) minors of \(W^{(a)}\) per type, with the **sum** of the minor orders over all types at most \(d\).
The coefficients have expression degree \(O(d)\) over the fixed algebraic extension as functions of the level.

To see this expand in the minors of the added matrix in the fixed adapted coordinates.
The complementary minor of \(B_0\) contains all prescribed axes and all constant blocks and retains equal counts of free input and output axes **per copy**.
Each nonzero permutation term of that minor uses at most \(2u\) entries meeting the prescribed axes or the constant copies of \(E\).
All downward steps in the flag meet these axes, and balance allows at most \(2u(b-1)\) upward steps.
Every other entry is on a constant diagonal block outside the exceptional axes, so the level degree is \(O(d)\) and at most \(d\) free rows are retained.
Replace the complementary-size minor of each \(Y^{(a)}\) by its determinant times the signed complementary minor of its inverse, using [Jacobi's identity](Yin_C_F0506_v1.md#inverse).
This gives (3) including the signs inherited from the expansion.
In particular the degree along **any rank-one line** in \(W^{(a)}\) is at most \(m_a\).
The same rank-one degree bound holds for \(P\) in \(Y^{(a)}\).

Use
\[
                  B_*=\max_{\|W^{(a)}\|\le1\ \forall a}|G(W)|.
\]
The polynomial is nonzero at every regular evaluation where \(\det A_0\ne0\).
Otherwise (3) gives \(P=0\) by density, contradicting \(P(D^0)=\det A_0\), even if some \(D_a^0\) is singular.
The supremum is a norm on the finite-dimensional polynomial space because the product of balls has interior.
The [algebraic norm estimate](Yin_C_F0506_v1.md#statement) gives real \(b_n\) common to all disks and sheets with
\[
                            n^{-1}\log B_*=b_n+o(1) .                 \tag{4}
\]
The norms are the ones in (2).
The norm \(B_*\) is invariant under common two-sided unitary changes of the free coordinates in each class, since these rotate the inverse variables and introduce at most a phase from the determinants.
The polynomial plays a role analogous to that of the [signed small minors](Yin_C_F0425_v1.md#statement) in the [skew perturbation comparison](Yin_C_F0544_v1.md#statement), now with all the cancellations encoded by (3).
No parity condition is used here.

<a id="upper"></a>
## Comparing the maximum with the ordinary products

At a regular point use common singular bases so \(D_a^0=\operatorname{diag}(\sigma_{aj})\) in decreasing singular order.
Set aside the last \(l_a=u_a+\lceil400 p_a^2\log n\rceil\) axes in the common coordinates of each type, in every copy.
Call the other indices high and set
\[
                    \Sigma=\prod_{a,j\ {\rm high}}\sigma_{aj}^{m_a}.
\]
Use [the ordinary product estimates](Yin_C_F0627_v1.md#ordinary).
Almost surely off vanishing area on regular compact sets, \(\Sigma>0\), sums of any \(o(n)\) positive singular logarithms are \(o(n)\), and sums of any \(o(n)\) negative singular logarithms on the high indices are \(o(n)\), uniformly on the retained sets.
Also \(n^{-1}\log\Sigma\) tends in area measure to \(\sum_a m_a p_a l(M_a(s))\), with \(M_a\) the single-copy pencil and \(l\) the normalized free log determinant.
The repeated bases involve only the same single-copy estimates.
I claim on these sets that
\[
   \log\max_{\|F_a\|\le1,\ \operatorname{rank} F_a\le r_a}
              |P(D^0+F)|=\log B_*+\log\Sigma+o(n).                   \tag{5}
\]

For the upper bound write the singular values of \(D_a^0+F_a\) as \(\beta_{aj}\) in decreasing order.
In their singular bases insert variable diagonal entries into \(G\).
All coefficients have modulus at most \(B_*\) by integration on the unit circles.
The number of possible monomials is at most \(\binom{\sum_a N_a+d}{d}=\exp(o(n))\).
By (3) each term of \(P\) is bounded by
\[
            B_*\prod_{a,j}\beta_{aj}^{m_a-\alpha_{aj}},
            \qquad 0\le\alpha_{aj}\le m_a,\quad \sum_{a,j}\alpha_{aj}\le d .
\]
This holds at zero singular values by the polynomial identity, using \(0^0=1\).
For the first \(r_a\) indices use \(\beta_{aj}\le1+\sigma_{aj}\).
For \(j>r_a\), use \(\beta_{aj}\le\sigma_{a,j-r_a}\) by restricting to the kernel of \(F_a\) in the variational principle.
All the latter indices are high since \(r_a\ge l_a\).
The first products cost \(\exp(o(n))\) and the remaining products omit only \(O(d+\sum_a r_a)\) factors of \(\Sigma\) with multiplicity bounded in terms of \(p\).
The two logarithmic tail estimates give the upper bound.

<a id="lower"></a>
## Attaining the norm after the cancellations

For a polynomial \(f\) of total degree \(v=o(n)\) in \(N=O(n)\) scalar variables,
\[
               |f(\mathbf 1)|\le
          \sum_{j=0}^{\min(v,N)}2^j\binom Nj
                           \max_{|J|\le v}|f(\mathbf 1_J)| .           \tag{6}
\]
Indeed on the Boolean cube replace each positive power by the first power.
Each coefficient on a set \(I\) is the alternating sum over the subsets of \(I\) of the corresponding evaluations, by inclusion-exclusion.
Sum the coefficients to obtain (6).
The prefactor is \(\exp(o(n))\).

Take a maximizing \(W\) for \(B_*\).
Multiply both sides of each \(W^{(a)}\) by the same variable diagonal matrix, with one variable per paired index in that type.
Evaluating \(G\) on this tuple gives a polynomial of degree at most \(2d\).
By (6) there are contractions \(W_0^{(a)}\) supported on squares of at most \(2d\) indices **in total** with
\[
                       |G(W_0)|\ge B_*\exp(-o(n)).
\]
Include all set-aside indices as well in this support, now denoted by \(S_1\).
On each remaining axis add \((1-x_{aj})\sigma_{aj}^{-1}\) to the diagonal of \(W_0^{(a)}\).
The polynomial evaluating \(G\) has degree at most \(d\) in the \(x_{aj}\).
At all ones its value is \(G(W_0)\), so (6) permits keeping \(x_{aj}=1\) on at most \(d\) more indices and setting all others to zero with another factor \(\exp(-o(n))\).
Adjoin the extra indices to \(S_1\) to obtain \(S\).
We have
\[
     |S|\le3d+\sum_a l_a\le\min_a r_a,\qquad
     \left|G\left(W_0+\operatorname{diag}_{S^c}(\sigma_{aj}^{-1})\right)\right|
                               \ge B_*\exp(-o(n)).                    \tag{7}
\]
The empty type list needs no argument.
This second application of (6) has no cost depending on the sizes of the inserted reciprocals.

On \(S\) replace the restricted \(W_0\) by \(I+t(W_0-I)\), leaving the outside diagonal in (7) unchanged.
The resulting scalar polynomial has degree at most \(d\) in \(t\), and (7) is its value at one.
For some \(|t|=1/4\) its modulus is at least the right side of (7) divided by \((d+1)4^d\), by bounding each coefficient on that circle.
The restricted matrices have singular values between \(1/2\) and \(3/2\).
Invert the resulting tuple, calling it \(Y\).
Outside \(S\) it agrees with \(D^0\), and on \(S\) its singular values are between \(2/3\) and \(2\).
Thus (3) and the upper tail bound on the omitted \(\sigma_{aj}\) yield
\[
                            |P(Y)|\ge B_*\Sigma\exp(-o(n)).
\]

The matrices \(F_a=Y^{(a)}-D_a^0\) have the required ranks but possibly large norms.
For later use, if a polynomial in a matrix has degree at most \(m_0\) on every rank-one line, its value at a matrix \(F\) of rank \(r\) is bounded in modulus by
\[
           (m_0+1)^r\prod_{j=1}^r\max(1,s_j^\downarrow(F))^{m_0}
                  \max_{\|F'\|\le1,\ \operatorname{rank}F'\le r}
                                            |f(F')| ,                 \tag{8}
\]
where \(f\) denotes the polynomial.
Use singular bases of \(F\), vary the \(r\) singular entries separately and bound the coefficients on their unit circles.
Here apply (8) to \(P(D^0+F)\), one type at a time with \(m_0=m_a\).
On the support of \(F_a\) its singular values are at most two plus the corresponding singular values of the restricted \(D_a^0\), by the variational principle.
The product cost is \(\exp(o(n))\) by the positive logarithmic tail estimate.
This proves (5).

<a id="joint"></a>
## The joint potential comparison

The maximum on the left of (5) equals \(|\det A_0|K_{\mathbf r}(Z)\) by the determinant identity for rectangular factors.
Consequently (4), (5) and the ordinary products give (2) in area measure by [the same free identity and subtraction](Yin_C_F0627_v1.md#assembly), with
\[
              c_n=b_n+q\,l(Q(s))-\sum_{i\ {\rm constant}}p_i l(M_i(s))
                              -\frac1n\log|\det(Q+F_0)| .
\]
The constant sum counts copies in the chosen bases.
The maximum in (5) is a norm of a vector of algebraic expressions of degree \(O(n)\) in the level.
Indeed use the finite-dimensional space of restrictions of the determinant polynomials to the indicated compact set of perturbations with its supremum norm.
The vector is nonzero over the field by taking perturbation zero.
This also permits scales and dimensions depending on the sample but fixed across levels.
By [the exponential estimate](Yin_C_F0506_v1.md#statement) for that norm, \(\log|\det A_0|\) and \(\log|\det(R-z)|\), the normalized logarithms have the required centered bounds.
Use [the fixed exponent criterion](Yin_C_F0506_v1.md#limit) and a countable regular compact exhaustion to obtain all the local powers in (2).
The comparison uses no Gaussian variables so far.

<a id="example"></a>
### The large terms in the repeated-factor example

For comparison, when there is just one copy in one class, put \(J_r(Z)=\sum_{j=1}^r\log^+s_j^\downarrow(Z)\), with decreasing singular order and \(\log^+0=0\).
Then \(J_r(Z)\le\log K_r(Z)\le J_r(Z)+r\log 2\).
For the lower bound take \(F\) mapping the leading left singular vectors back to the corresponding right singular vectors, through the first \(r\) values above one.
For the upper bound expand the determinant on the range of \(F\) of dimension at most \(r\).
Each exterior power there has norm bounded by \(e^{J_r(Z)}\), since \(F\) is a contraction.
The sum of their dimensions is at most \(2^r\).

Now take the [three-line example](Yin_C_F0627_v1.md#repetition) with two identical active copies, in the coordinates of \(\widehat M_z,\widehat N_z\) there.
Use any common \(X,Y\) as in (1) on the almost sure tail where the described kernels hold.
The active inverse before compression is
\[
        I_2\otimes H(z)-u_t v_t\otimes H(z)\pi_S W_4 H(z),
                            \qquad H(z)=(A-z)^{-1},
\]
by [the shifted triangular formula](Yin_C_F0627_v1.md#all-flags).
A change in the two-dimensional copy index starting with \(u_t\) makes the second summand strictly upper and commutes with the common perturbation.
Consequently, in coordinates on the complementary spaces and with \(H_1(z)=\pi_{X^\perp}H(z)|_{Y^\perp}\),
\[
        \det\big(I+(I_2\otimes F)Z\big)=\det(I+F H_1(z))^2 .
\]
For nonreal \(z\) this gives
\[
                 0\le \log K_r(Z)
                          \le 2r\log(1+|\operatorname{Im} z|^{-1}),
\]
since \(A\) is Hermitian and the perturbation has rank at most \(r\) per copy.
The right side divided by \(n\) tends to zero in every finite local power by one-dimensional logarithmic integrability.
The determinant test therefore eliminates the entire spike contribution even though the separate inverse tests can have order \(\sqrt n\) singular logarithms above \(n\) each.

<a id="successive"></a>
## A single Gaussian product per class

Fix an order on the classes and choose all spaces, widths and coordinates before adding the independent Gaussians.
Starting from \(A_0\), at step \(a\) let \(A_{<a}\) be the current matrix and let \(\iota_a,\kappa_a\) denote the parts of the two embeddings for **all** copies of class \(a\).
Use
\[
   Z_a=\iota_a^* A_{<a}^{-1}\kappa_a,\qquad
   A_{\le a}=A_{<a}+\kappa_a(I_{m_a}\otimes S_a T_a^*)\iota_a^* ,
\]
where \(S_a,T_a\) are independent \(N_a\)-by-\(r_a\) matrices with independent centered circular complex Gaussian entries of absolute second moment \(1/n\).
Conditionally on the original data at each size the prescribed Gaussian laws are independent across classes, with the dimensions determined before the draws.
Earlier additions are included when defining \(Z_a\), and the class compression includes its off-diagonal inverse blocks between copies.
The partial determinants are nonzero over the field almost surely by the zero perturbation test.
Define
\[
   K^{(a)}_{r_a}(Z_a)=
          \max_{\|F\|\le1,\ \operatorname{rank}F\le r_a}
               \left|\det\big(I+(I_{m_a}\otimes F)Z_a\big)\right|.
\]
I obtain
\[
              \frac1n\left(\log K_{\mathbf r}(Z)
                             -\sum_a \log K^{(a)}_{r_a}(Z_a)\right)
                                 \longrightarrow0                    \tag{9}
\]
almost surely in the same local norms, on the extension by these Gaussians.
This gives (2) with the sum of the class tests and the same centering.
The proof needs an error uniform for \(r_a=o(n)\), since a loss of order \(r_a\log n\) could be too large.

<a id="random"></a>
## Sampling a polynomial in products of minors

Let \(f(F)\) be a linear combination of products of at most \(m_a\) minors of \(F_a\) per type, with arbitrary minor orders and coefficients.
Take \(1\le r_a\le\min(n,N_a)\), \(N_a\le pn\), and set
\[
   K=\max_{\|F_a\|\le1,\ \operatorname{rank}F_a\le r_a}|f(F)|>0,
   \qquad
   \Lambda=\sum_a r_a\log(e n/r_a),\qquad
   Q_0=f((S_aT_a^*)_a).
\]
Here \(K\) denotes a scalar maximum only within this estimate.
For a constant depending only on the fixed channel bounds I claim
\[
          \big|\log |Q_0|-\log K\big|\le C(\Lambda+\log n)             \tag{10}
\]
except with probability \(O(n^{-12})\).
The upper bound follows from (8) and the [Gaussian norm estimate](Yin_C_F0627_v1.md#gaussian).
The lower bound uses two facts.

<a id="evaluation"></a>
### The cost of evaluating at a maximizing tuple

We have
\[
                           K\le e^{C\Lambda}\|Q_0\|_2 ,                \tag{11}
\]
where the norm is in the Gaussian probability space.
Take maximizing matrices \(U_a D_a V_a^*\) with \(U_a,V_a\) isometries of width \(r_a\) and \(D_a\) diagonal contractions, padding with zero singular entries.
Given the square matrices \(H_a=U_a^* S_a,\ J_a=V_a^* T_a\), conditional expectation of \(Q_0\) leaves
\[
                g(H,\bar J)=f((U_a H_a J_a^* V_a^*)_a).
\]
Indeed all remaining coordinates are independent centered circular Gaussians and the expression is holomorphic in entries of the \(S_a,\overline{T_a}\) after those unitary changes.
Every term of positive degree in an omitted coordinate integrates to zero.
Consequently \(\|g\|_2\le\|Q_0\|_2\).

By Cauchy–Binet the polynomial \(g\) belongs to the space \(\mathcal V\) spanned by products of at most \(m_a\) minors of each square matrix \(H_a,\bar J_a\).
The dimension satisfies
\[
              D_{\mathcal V}\le\prod_a (4^{r_a})^{2m_a}
\]
by counting the choices of two subsets for each minor, including the empty determinant.
The space and its Gaussian \(L^2\) norm are invariant under separate left and right unitary transformations of each square matrix, by Cauchy–Binet and circular Gaussian invariance.
If \(g_1,\ldots,g_{D_{\mathcal V}}\) is any orthonormal basis, the function
\[
                             k(W)=\sum_j|g_j(W)|^2
\]
is therefore constant on each of these orbits, since the transformed basis is orthonormal.
Its expectation at a Gaussian tuple \(W\) is \(D_{\mathcal V}\).
The norm is nondegenerate on polynomials by full Gaussian support.

Choose one tuple \(W\) with \(k(W)\le4D_{\mathcal V}\), all its square matrices of norm at most a fixed constant and their product of determinant moduli at least \(e^{-C\Lambda}\).
Indeed the first failure has probability at most \(1/4\).
The norm failures total less than \(1/4\) for large \(n\), and the [square Gaussian negative moment](Yin_C_F0627_v1.md#gaussian)
\[
               \mathbb E|\det W_a|^{-\alpha}
                           \le C_\alpha^{r_a}(n^{r_a}/r_a!)^{\alpha/2}
                  \qquad (0<\alpha<1)
\]
for any one matrix of order \(r_a\) gives the product bound with failure below \(1/4\) by independence and Markov.
Thus, writing \(s_j\) for the combined list of all singular values at this tuple,
\[
              \prod_j\max(1,s_j^{-1})
                     =\frac{\prod_j\max(1,s_j)}{\prod_j s_j}
                                              \le e^{C'\Lambda}.
\]
On the full orbit of \(W\), Cauchy–Schwarz bounds \(|g|\) by \(2\sqrt{D_{\mathcal V}}\|g\|_2\).
In particular this holds on diagonal matrices with the prescribed singular values in any fixed order and arbitrary complex phases.
View \(g\) on diagonal arguments as a polynomial in the diagonal entries.
The degree per entry is at most the corresponding \(m_a\).
Circle integration on those radii bounds each coefficient by the orbit bound times the corresponding product of inverse radii to those powers.
There are at most \(\prod_a(m_a+1)^{2r_a}\) coefficients.
At \(H_a=D_a,\ \bar J_a=I\) this gives \(K\le e^{C''\Lambda}\|g\|_2\), proving (11).
In particular the estimate does not charge the smallest singular value to every direction.

<a id="moments"></a>
### Negative moments with bounded degree per column

Let \(h\) be a nonzero holomorphic polynomial in a vector of independent standard circular Gaussians, with values in a finite-dimensional Hilbert space and total degree at most a fixed \(M\ge1\).
For \(0<\alpha<1/M\),
\[
                  \mathbb E\|h\|^{-\alpha}
                             \le C_{M,\alpha}\|h\|_2^{-\alpha} .       \tag{12}
\]
For the comparison between positive moments, write \(h(z)=\sum_\nu c_\nu z^\nu\) in multi-index notation.
By polar integration and independence \(\|h\|_2^2=\sum_\nu\nu!\,\|c_\nu\|^2\).
Apply the same identity to \(h\otimes h\).
For each \(\nu\),
\[
 \nu!\left\|\sum_{\gamma+\delta=\nu}c_\gamma\otimes c_\delta\right\|^2
 \le 2^{|\nu|}\sum_{\gamma+\delta=\nu}
                  \gamma!\delta!\,\|c_\gamma\|^2\|c_\delta\|^2
\]
by Cauchy–Schwarz and \(\sum_{\gamma+\delta=\nu}\nu!/(\gamma!\delta!)=2^{|\nu|}\).
Thus \(\mathbb E\|h\|^4\le4^M\|h\|_2^4\).
The event \(\|h\|^2\ge\|h\|_2^2/2\) has probability at least \(1/(4\cdot4^M)\), by Cauchy–Schwarz on its contribution to the mean square.
In particular \(\mathbb E\|h\|^{1/M}\ge c_M\|h\|_2^{1/M}\).
Apply [Carbery–Wright, Theorem 8 at \(q=1\)](../audits/literature/CW01/Yin_U001.md#theorem-eight-q-one) to the real Gaussian coordinates with complex Hilbert target, of degree at most \(M\).
This gives \(\mathbb P(\|h\|\le v\|h\|_2)\le C_M v^{1/M}\) for \(0<v\le1\).
Integration gives (12), also for a scalar rescaling of the Gaussian input.

Apply (12) to \(Q_0\) one Gaussian column at a time in the \(S_a,\overline{T_a}\), taking \(M=\max_a m_a\).
The degree in each column is at most \(m_a\), since varying it changes \(S_aT_a^*\) by rank at most one.
After each integration the norm on the right is the norm of a polynomial in the remaining columns with values in the Hilbert space of polynomials in the integrated columns with their Gaussian \(L^2\) norm.
Only finite-dimensional subspaces occur, and (12) is uniform in their dimensions.
Zero conditional polynomials are allowed using the infinite bound at zero.
After all \(2\sum_a r_a\) integrations we get
\[
                   \mathbb E |Q_0|^{-\alpha}
                      \le C_{M,\alpha}^{2\sum_a r_a}\|Q_0\|_2^{-\alpha}
                      \le e^{C\Lambda} K^{-\alpha}.
\]
Markov's inequality proves the lower half of (10).

<a id="telescoping"></a>
## The comparison for successive additions

Condition first on the original data at each fixed regular level.
Use (10) with \(f(F)=P(D^0+F)\), which has the required product-of-minors expansion by expanding the determinant with base matrix \(A_0\).
Then at each step condition on the original data and all earlier additions, and use (10) for the determinant ratio
\[
       \frac{\det A_{\le a}}{\det A_{<a}}
                =\det\big(I+(I_{m_a}\otimes S_aT_a^*) Z_a\big).
\]
Its polynomial in the common perturbation also has the required form, by expansion into principal minors followed by Cauchy–Binet for the product with \(Z_a\).
The two logarithmic estimates for the final determinant have errors \(O(\Lambda+\log n)=o(n)\).
Subtract them after summing the logarithms of the ratios to obtain (9) in area measure almost surely.
In detail, integrate the uniform failure probabilities over a bounded disk and all sheets, then use Markov with area threshold \(n^{-2}\) and summability.
The finite exceptional sets of singular levels do not affect that calculation.
For random widths restrict the probability estimate to \(1\le r_a\le\min(n,N_a)\), which holds eventually on the paths in use.
Each log maximum divided by \(n\) has the centered exponential bounds by the [same compact-set norm argument](#joint), now with the earlier additions as fixed matrices in the flag coordinates.
The [fixed exponent criterion](Yin_C_F0506_v1.md#limit) gives (9) in all the stated norms.

<a id="actions"></a>
## Realizing the common directions by simultaneous channel actions

There is a choice of the flag for which the common directions above belong to the span obtained by putting an original noise coefficient between simultaneous output and input actions.
This matters because [the observation calculation](Yin_C_F0623_v1.md#active) uses precisely such actions.
Here is an algebraic verification, including nonsplit triangular extensions.
It makes no probability estimate for the resulting observations.

Use the unbordered pencil of [the middle equations](Yin_C_F0623_v1.md#statement), reordered as
\[
        H=\begin{pmatrix} Q^*&-P_0&0\\
                          0&M_z&-J_0\\
                          0&0&Q^*
          \end{pmatrix}\qquad\text{on }(u',c,r'),
\]
where \(P_0\) extracts the denominator inputs and \(J_0\) inserts its outputs.
Here \(Q^*\) takes adjoints of the fixed coefficients in selfadjoint letters.
First triangularize these three diagonal pencils separately over the fixed extension, using identical diagonal tuples within each equivalence class.
The outer strict factors are constant tuples and are distinct in type from all classes in \(\mathcal A\).
Continue to write \(H_j\) for the current coefficients, including the drift \(H_0\).
Use one substitution \(P=\sum_j H_j\otimes U_j\) of order \(a_0\), \(U_0=I\), invertible over the field by the [generic substitution argument](Yin_C_F0418_v6.md#generic).
One may take the initial substitution Hermitian so both copies of \(Q^*\) are invertible there.

Form the input and output algebras generated respectively by
\[
            P^{-1}(H_j\otimes E'),\qquad (H_j\otimes E')P^{-1}
\]
for every auxiliary matrix unit \(E'\) and every \(j\).
They contain \(I\otimes E'\) by summing with \(U_jE'\) and \(E'U_j\), respectively.
Thus each has the form of a channel algebra tensored with the full auxiliary matrix algebra, by multiplying on both sides by auxiliary matrix units to isolate any entry.
The same factorization holds for the two-sided ideals generated by the terms with \(j>0\).
Denote the two channel algebras by \(\mathcal R,\mathcal L\), respectively.
Under a further change \(H_j\mapsto U H_j V\) they change to \(V^{-1}\mathcal R V,\ U\mathcal L U^{-1}\).

On the diagonal blocks the channel algebras map onto all tuples of matrices acting identically within each type.
Indeed the [amplified irreducibility test](Yin_C_F0424_v1.md#flag) applies to each input action.
An isomorphism of two such actions commutes with all \(I\otimes E'\) and hence is \(C\otimes I\).
Multiplying this isomorphism by the target substitution on the left and the inverse source substitution on the right gives an output isomorphism carrying every \(H_j\otimes E'\) on the source to the target coefficient composed with \(C\otimes I\).
It also commutes with all \(I\otimes E'\), by testing on the coefficient images, which jointly span.
This is exactly two-sided equivalence of the strict tuples.
The output actions are conjugate to the input actions by the substitution, so have the same classification.
Use [simultaneous density](Yin_C_F0490_v1.md#density) on one representative per type over the algebraic closure, then linear elimination on a finite list of words to descend to the field, as in [the single-factor calculation](Yin_C_F0623_v1.md#active).
Equivalence over the closure also descends since the intertwining equations are linear and the determinant conditions are nonvanishing of polynomials over an infinite field.
The indicated ideals still map onto arbitrary diagonal actions on the types in \(\mathcal A\), zero elsewhere if desired.
Indeed each such type has a nonzero noise generator, and matrix units on its left and right span the whole simple matrix algebra there.

<a id="units"></a>
### Choosing bases on the repeated copies

For either channel algebra, the following construction gives all the pure common matrix units in a new upper triangular basis, with identity diagonal blocks in the change.
Work in the noise ideal.
First lift diagonal scalars, choosing a distinct nonzero number for every pair \((a,i)\) of a selected type and a single channel coordinate within it, repeated in all copies, and zero on the remaining types.
Call the lift \(T\).
Use polynomials of \(T\) giving the projections \(P_{ai}\) onto these generalized eigenspaces.
Explicitly one takes value one modulo \((x-\lambda_{ai})^D\), zero modulo each other such power including \(x^D\), where \(D\) is the order of the channel matrices.
The coprime powers admit these congruences by Bézout's identity, and their product annihilates \(T\) by triangularity.
Thus the projections are mutually annihilating idempotents in the ideal, with diagonal the indicated coordinate selectors.
Use \(I-\sum P_{ai}\) for the other coordinates.
Apply the appropriate idempotent to each old coordinate vector to obtain an upper triangular basis with identity diagonal blocks, in which those idempotents are the pure selectors.

Within one selected type suppress \(a\).
Using surjectivity and the selectors, take \(A_i=P_i A_i P_1\) and \(B_i=P_1 B_i P_i\) lifting the common units \(E_{i1},E_{1i}\), with \(A_1=B_1=P_1\).
On the respective coordinate spaces these are upper triangular matrices in the copy index with unit diagonal.
Thus \(B_i A_i\) is invertible in the \(P_1\) corner by a finite geometric sum.
Replacing \(B_i\) by \((B_i A_i)^{-1} B_i\) gives \(B_i A_i=P_1\) and \(A_i B_i=P_i\), the latter by equal dimensions.
Use the images under \(A_i\) of the coordinate-one basis as the new coordinate-\(i\) basis.
Now \(A_i B_j\) is the pure unit \(E_{ij}\) simultaneously on all copies, zero on all other blocks.
All these changes have identity diagonal blocks.
The units belong to every power of the noise ideal, since one can insert arbitrarily many copies of the idempotent \(P_1\) in their product.
Hence in the amplified algebra they admit expressions with arbitrarily many noise letters, as required for [the successive noise quotients](Yin_C_F0623_v1.md#active).

Do this for inputs and outputs separately.
Choose for each selected type one noise coefficient \(H_{j_*}\) with a nonzero diagonal-block entry \(c_*\) in row \(x\), column \(y\).
Between the corresponding common output and input selectors this coefficient is an upper triangular matrix \(C_*\) on the copies with diagonal \(c_*\).
Make the additional input change \(c_* C_*^{-1}\) on copy indices, identical at every channel coordinate of this type.
It is upper triangular in the full flag order even for nonconsecutive copies.
It commutes with the common units, preserves the diagonal blocks and replaces that selected matrix by \(c_* I_{m_a}\).
The changes for the different types have disjoint supports.
Consequently for any single-copy coordinate pair \(i,j\),
\[
            E^{\rm out}_{ix} H_{j_*} E^{\rm in}_{yj}
                        = c_*\, E^{\rm common}_{ij},                  \tag{13}
\]
where the right side is the common map from input to output on this type only.
For a row \(w^{\mathsf T}\) and column \(v\) in the changed coordinates this reads \(c_*\sum_{\gamma=1}^{m_a} w_{\gamma i}v_{\gamma j}\) after evaluation on both sides.
The transpose of the output algebra is the input algebra for the transposed pencil using the transposed substitution, by transposing the displayed generators.
This accounts for the two orientations in the observation calculation.
This explicitly removes any strictly upper triangular entries between the selected copies for the indicated pairing.
No independent action on just one copy is claimed.

<a id="middle"></a>
### Effect on the middle inverse

The upper triangular changes of \(H\) induce two changes \(U_M,V_M\) on its middle diagonal pencil.
Use these for the flag of \(M_z\) in (2).
The common perturbation \(\kappa\mathcal D(F)\iota^*\) is a sum of the maps on the right of (13) tensored with physical matrices that kill \(E\) and have range in \(E^\perp\), by the common embeddings.
Apply it to the changed middle square of \(H\) and pull it back to the original equations.
Because all changes respect the three-block upper triangular form, the added terms use only \(c,r'\) and occur only in the first two equations.
All contributions from \(r'\) vanish since the last equation gives \(r'\in L\) and every physical component of \(L\) belongs to \(E\).
The changes to the first equation are in \(K^\perp\), since their physical components lie in \(E^\perp\), so they do not alter solvability for \(u'\).
The change in the middle equation is exactly
\[
                      \Delta=U_M^{-1}\kappa\mathcal D(F)\iota^* V_M^{-1}.
\]
This kills \(P_0^*K\) and has image perpendicular to \(J_0 L\).
For a source \(f\) only in the middle, the resulting conditions on \(c\) are
\[
      P_0c\perp K,\qquad
      \pi_{(J_0L)^\perp}(M_z+\Delta)c=\pi_{(J_0L)^\perp}f .
\]
On these complementary subspaces the operator is precisely the corresponding block of \(N_z+\Delta\).
The remaining block maps \(P_0^*K\) unitarily onto \(J_0 L\) by \(F_0\) in their denominator coordinates.
Whenever the completed matrix is invertible the middle solution map is therefore
\[
                     (N_z+\Delta)^{-1}-P_0^* F_0^* J_0^* .
\]
The last term vanishes after the prescribed compression in the changed coordinates.
This also applies to the partial additions in (9).
Additional direct summands made solely of copies of \(Q,Q^*\) in [the projection equations](Yin_C_F0623_v1.md#certificates) may be left separate, since the nonconstant selectors are zero there.

Equation (13) identifies the algebraic directions for joint observations.
It does not estimate the maximum of the resulting determinant ratios under resampling, nor make a sample-dependent prescribed space independent of exposed rows.
The remaining question in (2) is the oscillation of the common test on the actual arrays.

## Current assessment

[Selected decision](#decision-common-reviewed)

## Assessment history

### Decision common-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:38 |
| status | open |
| reason | The common perturbation comparison, Gaussian estimate and algebraic realization await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint maximum](#statement) | Comparison (2), successive form (9), Gaussian estimate (10), realization (13) and elimination of the spike in the two-copy example. |
| argument | [Common variables](#argument) | Expansion with the same perturbation on all copies, upper and lower bounds, random trials and algebraic realization. |
| support | [Successive tests](#successive) | One Gaussian product per class under the prescribed conditional laws. |
| support | [Gaussian bound](#random) | Uniform in all products of the indicated bounded numbers of minors. |
| support | [Channel actions](#actions) | Basis choice on the lifted pencil and relation to the middle solution. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized spectral evaluation on singular samples. |
| dependency | [arrays, free model, realization and completed matrix](Yin_C_F0627_v1.md#comparison) | Realization, free model, completed denominator and prescribed spaces. |
| dependency | [three-line example](Yin_C_F0627_v1.md#repetition) | The repeated-factor array and the uncentered obstruction. |
| dependency | [fixed algebraic flag](Yin_C_F0592_v1.md#assembly) | Existence and free identity of the strict flag. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | The omitted set for the array estimates. |
| dependency | [centered kernel argument](Yin_C_F0510_v1.md#centering) | Equivalence between weak convergence and vanishing oscillation. |
| dependency | [the exceptional axes and balance argument](Yin_C_F0627_v1.md#balance) | Balance count for triangular extensions and constant blocks. |
| dependency | [Jacobi's identity](Yin_C_F0506_v1.md#inverse) | Signed complementary minors for the inverse. |
| dependency | [the exponential estimate](Yin_C_F0506_v1.md#statement) | Exponential control for norms of vectors of bounded expression degree. |
| dependency | [signed small minors](Yin_C_F0425_v1.md#statement) | Comparison with cancellations in signed minors. |
| dependency | [skew perturbation comparison](Yin_C_F0544_v1.md#statement) | Comparison with the alternating perturbation problem. |
| dependency | [the ordinary product estimates](Yin_C_F0627_v1.md#ordinary) | Tail estimates and convergence in area for the retained singular products. |
| dependency | [the same free identity and subtraction](Yin_C_F0627_v1.md#assembly) | Normalization including the two basis changes. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Extension to all finite local powers. |
| dependency | [the shifted triangular formula](Yin_C_F0627_v1.md#all-flags) | The nilpotent factor and the active inverse on each residue class. |
| dependency | [square Gaussian negative moment](Yin_C_F0627_v1.md#gaussian) | Gaussian operator norm and the negative moment bound for square Gaussian determinants. |
| dependency | [Carbery–Wright, Theorem 8 at \(q=1\)](../audits/literature/CW01/Yin_U001.md#theorem-eight-q-one) | Theorem 8 at q equal to one, printed page 13, with complex Hilbert target, dimension-free for each fixed degree. |
| dependency | [the successive noise quotients](Yin_C_F0623_v1.md#active) | Selector actions, many noise factors and extension to a nonsplit triangular pencil. |
| dependency | [the middle equations](Yin_C_F0623_v1.md#statement) | The three groups of physical equations and the middle source. |
| dependency | [generic substitution argument](Yin_C_F0418_v6.md#generic) | Common substitution invertible on the underlying pencils. |
| dependency | [amplified irreducibility test](Yin_C_F0424_v1.md#flag) | Strict expansion and irreducibility of the amplified actions. |
| dependency | [simultaneous density](Yin_C_F0490_v1.md#density) | Simultaneous density on different simple actions. |
| dependency | [the projection equations](Yin_C_F0623_v1.md#certificates) | The additional constant blocks in the projection system. |

### Decision common-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T15:49 |
| status | proved |
| reason | The norm after identifying the variables has the same centered comparison by two support restrictions and interpolation on rank-one lines. The isolated review checked the two logarithmic bounds, the conditional Gaussian estimate and the algebraic realization, including the pullback across nonsplit extensions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Joint maximum](#statement) | Comparison (2), successive form (9), Gaussian estimate (10), realization (13) and elimination of the spike in the two-copy example. |
| argument | [Common variables](#argument) | Expansion with the same perturbation on all copies, upper and lower bounds, random trials and algebraic realization. |
| support | [Successive tests](#successive) | One Gaussian product per class under the prescribed conditional laws. |
| support | [Gaussian bound](#random) | Uniform in all products of the indicated bounded numbers of minors. |
| support | [Channel actions](#actions) | Basis choice on the lifted pencil and relation to the middle solution. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized spectral evaluation on singular samples. |
| dependency | [arrays, free model, realization and completed matrix](Yin_C_F0627_v1.md#comparison) | Realization, free model, completed denominator and prescribed spaces. |
| dependency | [three-line example](Yin_C_F0627_v1.md#repetition) | The repeated-factor array and the uncentered obstruction. |
| dependency | [fixed algebraic flag](Yin_C_F0592_v1.md#assembly) | Existence and free identity of the strict flag. |
| dependency | [ordinary sites](Yin_C_F0502_v1.md#ordinary) | The omitted set for the array estimates. |
| dependency | [centered kernel argument](Yin_C_F0510_v1.md#centering) | Equivalence between weak convergence and vanishing oscillation. |
| dependency | [the exceptional axes and balance argument](Yin_C_F0627_v1.md#balance) | Balance count for triangular extensions and constant blocks. |
| dependency | [Jacobi's identity](Yin_C_F0506_v1.md#inverse) | Signed complementary minors for the inverse. |
| dependency | [the exponential estimate](Yin_C_F0506_v1.md#statement) | Exponential control for norms of vectors of bounded expression degree. |
| dependency | [signed small minors](Yin_C_F0425_v1.md#statement) | Comparison with cancellations in signed minors. |
| dependency | [skew perturbation comparison](Yin_C_F0544_v1.md#statement) | Comparison with the alternating perturbation problem. |
| dependency | [the ordinary product estimates](Yin_C_F0627_v1.md#ordinary) | Tail estimates and convergence in area for the retained singular products. |
| dependency | [the same free identity and subtraction](Yin_C_F0627_v1.md#assembly) | Normalization including the two basis changes. |
| dependency | [fixed exponent criterion](Yin_C_F0506_v1.md#limit) | Extension to all finite local powers. |
| dependency | [the shifted triangular formula](Yin_C_F0627_v1.md#all-flags) | The nilpotent factor and the active inverse on each residue class. |
| dependency | [square Gaussian negative moment](Yin_C_F0627_v1.md#gaussian) | Gaussian operator norm and the negative moment bound for square Gaussian determinants. |
| dependency | [Carbery–Wright, Theorem 8 at \(q=1\)](../audits/literature/CW01/Yin_U001.md#theorem-eight-q-one) | Theorem 8 at q equal to one, printed page 13, with complex Hilbert target, dimension-free for each fixed degree. |
| dependency | [the successive noise quotients](Yin_C_F0623_v1.md#active) | Selector actions, many noise factors and extension to a nonsplit triangular pencil. |
| dependency | [the middle equations](Yin_C_F0623_v1.md#statement) | The three groups of physical equations and the middle source. |
| dependency | [generic substitution argument](Yin_C_F0418_v6.md#generic) | Common substitution invertible on the underlying pencils. |
| dependency | [amplified irreducibility test](Yin_C_F0424_v1.md#flag) | Strict expansion and irreducibility of the amplified actions. |
| dependency | [simultaneous density](Yin_C_F0490_v1.md#density) | Simultaneous density on different simple actions. |
| dependency | [the projection equations](Yin_C_F0623_v1.md#certificates) | The additional constant blocks in the projection system. |
| review | [Independent review](../audits/reviews/Yin_R_F0632_v1.md#finding) | Independent review of common perturbations on equivalent factors, successive Gaussian additions and simultaneous channel actions. |
