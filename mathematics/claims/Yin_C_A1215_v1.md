---
author: Yin
---
# A uniform inverse square logarithmic bound for matrices on periodic lamps

On a line of free abelian lamps or on any of its periodic quotients with the height still infinite, the trace of the positive singular values below \(e^{-t}\) is \(O((1+t)^{-2})\) for every fixed complex group-ring matrix.
We obtain a further exponential factor for finite periods, and a rate for approximation of the logarithmic determinant.
The estimates also apply with a fixed free abelian direct factor.

A delegated researcher for Yin developed this project deduction on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C1208](Yin_C_A1208_v1.md#statement) gives determinant convergence and uniform integrability of the first negative logarithmic moment.
Here we control the smallest positive singular value in a random finite matrix, then cut the circle repeatedly.
A cut can affect a bounded number of singular values at a threshold.
We charge this cost only on intervals where some singular value reaches the threshold.
For comparison, [Kotowski and Virág, Theorem 1.1](../literature/pdf/KV17--arxiv.pdf#page=2) give an inverse square logarithmic asymptotic for a scalar random hopping operator with independent identically distributed edge weights, and [Section 4.3](../literature/pdf/KV17--arxiv.pdf#page=29) discusses lamplighters.
The argument below uses the [rational product analysis of C1207](Yin_C_A1207_v1.md#argument) for systems of arbitrary finite size.

## Statement

### Singular measures and averages

Fix integers \(a\ge1,\ b\ge0\), let \(I_n=\mathbb Z/n\mathbb Z\) and \(I_\infty=\mathbb Z\), and use
\[
 G_s=\left(\mathbb Z^b\oplus\bigoplus_{i\in I_s}\mathbb Z^a\right)
                                  \rtimes\langle u\rangle .
\]
The infinite cyclic generator \(u\) translates each lamp from \(i\) to \(i+1\) and fixes \(\mathbb Z^b\).
For a fixed finite rectangular matrix \(M\) over \(\mathbb CG_\infty\), use \(M_s\) for its images by identifying lamp positions in \(I_s\), including \(M_\infty=M\).
Write \(\sigma_s\) for the singular measure of left convolution with the canonical trace summed on the input diagonal.
For any of the measures used below put
\[
 \begin{split}
   F_\sigma(t)&=\sigma((0,e^{-t}]),\qquad t\ge0,\\
   D_p(\sigma)&=\int_{(0,1]}|\log x|^p\,d\sigma(x),\qquad p>0,\\
   \mathcal P(\sigma)&=\int_{(0,\infty)}\log x\,d\sigma(x).
 \end{split}
\]
Use \(F_s=F_{\sigma_s}\).
Positive constants denoted by \(C,c\) may change and depend on the fixed matrix including its coefficients and the groups' parameters.
Subscripts indicate further dependence.

Use the [finite Haar matrices of C1208](Yin_C_A1208_v1.md#haar-coordinates-on-a-circle-of-lamps).
At level \(n\), take mutually independent Haar variables \(x_0,\ldots,x_{n-1}\in\mathbb T^a,\ y\in\mathbb T^b,\ z\in\mathbb T\).
In the matrix \(\mathscr M_n\) each fixed coordinate acts by its value in \(y\), and the \(h\)-th generator of the lamp at \(i\) acts by the diagonal with entries \(x_{i+j,h}\), \(0\le j<n\), read modulo \(n\).
The shift has superdiagonal ones and entry \(z\) in the lower left corner, acting by \(z\) for \(n=1\).
Give each singular value mass \(1/n\) in the random measure \(\widehat\sigma_n\), counting input multiplicities.
Then \(\mathbb E\widehat\sigma_n=\sigma_n\).
For a fixed \(y\), let \(\sigma_s^y\) be the group singular measure for the matrix obtained by evaluating the fixed coordinates at \(y\), now with \(b=0\).
Thus \(\sigma_n^y=\mathbb E_{x,z}\widehat\sigma_n\) and \(\mathbb E_y\sigma_s^y=\sigma_s\), also for \(s=\infty\) in the last identity.
Indeed the formula on the line follows by Fourier integration of the fixed coordinates on Gram moments and polynomial approximation.
These measures are measurable in their parameters, first on continuous tests and then on Borel sets by bounded monotone approximation.
All logarithmic integrals below omit the kernel.

### Uniform bounds and approximation

For \(t\ge0\), with \(t^2/\infty=0\), one has
\[
 \begin{split}
     F_s(t)&\le \frac{C}{(1+t)^2}
                  \exp\big(-c\min(t^2/s,t)\big),\\
     \sup_{v>0}\left|\sigma_n((0,v])-\sigma_\infty((0,v])\right|
         &\le C/n .
 \end{split}                                                         \tag{1}
\]
The second bound holds also for \(\sigma_n^y,\sigma_\infty^y\), with a constant uniform in \(y\).
Consequently the negative logarithm has uniformly integrable powers of all orders \(0<p<2\), and
\[
 \begin{split}
 |\mathcal P(\sigma_n)-\mathcal P(\sigma_\infty)|&\le C n^{-1/2},\\
 |D_p(\sigma_n)-D_p(\sigma_\infty)|&\le C_p n^{p/2-1}\quad(0<p<2),\\
 D_2(\sigma_n)&\le C\log(2n),\\
 D_p(\sigma_n)&\le C_p n^{p/2-1}\quad(p>2).
 \end{split}                                                         \tag{2}
\]

### Random finite matrices

Let \(L_n\) be the positive part of minus the logarithm of the smallest positive singular value of \(\mathscr M_n\), using zero if there is no such value.
Then
\[
                 \Pr(L_n\ge t)\le C\exp\big(-c\min(t^2/n,t)\big)
                         \quad(t\ge0).                                \tag{3}
\]
For \(1\le q<\infty\), taking norms over **all** the random variables,
\[
 \begin{split}
 \|\mathcal P(\widehat\sigma_n)-\mathcal P(\sigma_\infty^y)\|_{L^q}
      &\le C_q n^{-1/2},\\
 \|D_p(\widehat\sigma_n)-D_p(\sigma_\infty^y)\|_{L^q}
      &\le C_{p,q} n^{-\min(1/2,1-p/2)}\quad(0<p<2).
 \end{split}                                                         \tag{4}
\]
For each indicated test the differences tend to zero almost surely under any coupling across \(n\), using the \(y\) of each level in its comparison.
For \(b=0\) the targets are the deterministic integrals on \(\sigma_\infty\).
For \(b>0\) one may for instance keep one \(y\) at all levels, in which case the limits use that \(y\).
Averaging these conditional measures gives the group measure in (1)–(2).

## Argument

### Rational rules and fixed parameters

We first prove the estimate for an invertible rational matrix rule with fixed parameters.
Write \(A\) for a \(d\)-square rational matrix in \(y\) and a finite interval of lamp coordinates, with determinant nonzero as a rational function.
After translating the starting index write
\[
             A_j=A(y,x_j,\ldots,x_{j+r}).
\]
We may enlarge \(r\) to have \(r\ge1\).
On the line all lamps are independent Haar points, and around a circle of length \(n>r\) they are read periodically.
We use products \(P_I\) in increasing order of indices from left to right on intervals or oriented arcs \(I\) of successive positions.
Include the empty product.
For the estimates of C1207 we transpose, so the latest factor acts on the left.
Take the rules
\[
        Q=\textstyle\bigwedge^k A^{\mathsf T}\quad(1\le k\le d),
 \qquad
        \lambda_k(y)=\inf_{j\ge1}\frac1j
            \mathbb E_x\log\|\textstyle\bigwedge^k P_{[0,j)}\| ,
 \qquad
        \lambda(y)=\max_{0\le k\le d}\lambda_k(y)
\]
with \(\lambda_0=0\), using the line for the expectations.
At almost every \(y\) these are finite by [C1207 (2)–(3)](Yin_C_A1207_v1.md#concentration-of-the-logarithms).
The rates are measurable by the expectation formulas.
Transpose preserves singular values and eigenvalues.

We detail the finite algebraic data needed from C1207.
First take one value \(y_*\) algebraically independent over a countable subfield \(K\) of \(\mathbb C\) containing the coefficients of the rules, using an empty tuple when \(b=0\).
Such choices have full Haar measure by nonvanishing almost everywhere of nonzero polynomials, as in C1207 (3).
Over this value use states \(\xi_j=(x_j,\ldots,x_{j+r-1})\).
For each \(Q\), [C1207 (8)–(11)](Yin_C_A1207_v1.md#spans-with-prescribed-endpoints) and the [decomposition of a simple quotient there](Yin_C_A1207_v1.md#a-simple-quotient-with-maximal-growth) give the following data.

* There is an invertible rational change of basis \(S(\xi)\), including a constant adapted basis, in which
  \[
                 T_j=S(\xi_{j+1})^{-1}Q_j S(\xi_j)
  \]
  is block upper triangular with invertible diagonal actions \(T_E\).
* Within each diagonal block \(E\) there is a direct sum of \(l\) coordinate spaces \(U_i\), \(i\) modulo \(l\), carried isomorphically to the next by each step.
  The integer \(l\) may depend on \(E\).
* For a fixed \(m>r\) divisible by \(l\), the \(m\)-step products on \(U_i\), with initial and final states prescribed and the \(m-r\) interior letters allowed to vary, span \(\operatorname{End}(U_i)\) for almost every pair of states.
  We may choose \(m\) separately for each \(E\).

Indeed in C1207 take the maximal invariant flag for the algebra generated by \(\mathcal B,J,J^{-1}\) and use **all** its simple quotients.
The construction of the direct sum \(J^i U'\) there precedes the use of the strict bend to rule out \(l>1\).
Each \(U_i\) is simple for \(\mathcal B\).
By [Burnside's theorem as used in C1207 (13)](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces), \(\mathcal B\) acts on it as the full matrix algebra.
We use Lemma 5.3 of CKMYZ26 v2 at precisely this finite-dimensional complex scope.
The prescribed endpoint span \(\mathcal B J^m\) in C1207 (11) gives the third property for any sufficiently large multiple of \(l\), since \(J^m\) preserves the summand.
In the one-dimensional case we can also use the trivial change of basis and any \(m>r\).

We need the costs of these data as \(y\) varies.
The triangular and cyclic block conditions are rational identities in the letters.
After multiplying a prescribed endpoint product by a common scalar Laurent denominator, vectorize the matrix coefficients of the resulting polynomial in the interior letters.
The span assertion is witnessed by a maximal square minor of the resulting coefficient array, nonzero as a Laurent polynomial in the endpoint states.
Indeed a linear functional annihilating almost all interior evaluations annihilates all coefficients, by C1207 (3).
Thus the required conditions on \(S\) and the products use only finitely many identities and nonvanishing tests on coefficients.

Adjoin the finitely many constants used in these data to \(K(y_*)\).
Take a maximal algebraically independent sublist \(w\) of the adjoined constants over \(K(y_*)\).
Then \(K'=K(w)\) is countable, \(y_*\) is algebraically independent over \(K'\), and the enlarged field is finite algebraic over \(K'(y_*)\).
For any \(y\) algebraically independent over \(K'\), the substitution \(y_*\mapsto y\) extends to an embedding of this field into \(\mathbb C\), by choosing roots for successive algebraic generators.
All the identities and nonzero coefficients just specified are preserved.
The coordinate spaces in the transported basis are given their ordinary Euclidean norm.
We require no preservation of conjugation by the embedding.

For each of the finitely many nonzero constants \(a_*\) to be estimated in the enlarged field take an equation
\[
          \sum_{j=0}^D p_j(y_*)a_*^j=0,\qquad
                    p_0p_D\ne0,\quad p_j\in K'[y].
\]
The transported constant \(a_y\) satisfies \(C^{-1}|p_0(y)|\le |a_y|\le C/|p_D(y)|\).
For \(|a_y|\le1\) use the constant term and for \(|a_y|\ge1\) the leading term, with all polynomial coefficients bounded on the torus.
Consequently we can use a common measurable function
\[
                Y(y)=1+\sum_{p\in\mathcal L}\big|\log |p(y)|\big|,
                        \qquad \|Y\|_{L^q_y}\le Cq\quad(q\ge1),         \tag{5}
\]
for a finite list \(\mathcal L\) of nonzero polynomials, using C1207 (3).
For \(b=0\) take \(Y=1\), adjusting the constants.
Use the estimate on the coefficients of the Laurent numerators and denominators of \(S,S^{-1},Q,Q^{-1},T,T^{-1}\), on the finitely many fixed length products needed below and on the chosen minors.
The log of the largest coefficient norm of each nonzero polynomial vector in these calculations is bounded in absolute value by \(CY(y)\).
Thus by C1207 (3) the \(L^q\) norm in the letters of its log norm is at most \(C(Y(y)+q)\), also for rational vectors by clearing denominators.
In particular \(|\lambda_k(y)|\le CY(y)\) by the single-step direct and inverse bounds.
The same reasoning applies to restrictions between cyclic summands, with inverses given by the corresponding inverse blocks.

All conditional estimates will hold for every such \(y\) with the same \(C\) and \(Y\) for every choice of embedding.
We use these bases only to prove inequalities at fixed \(y\).
The quantities integrated over \(y\) are the original matrix tests or rates, so no measurable choice of embeddings or bases is needed.

### An additive estimate on a cyclic summand

Work conditionally on such a \(y\).
Fix a summand \(U_i\) and its length \(m\) above.
Let \(R(\xi,\eta,w')\) denote the product on that summand over \(m\) steps from state \(\xi\) to state \(\eta\) with interior letters \(w'\).
For independent endpoint states there is a function \(H\) with
\[
  \mathbb E_{\xi,\eta} H(\xi,\eta)\le CY(y),\qquad
  \mathbb E_{w'}\log|\operatorname{Tr}(R(\xi,\eta,w')P)|
       \ge\log\|P\|-H(\xi,\eta)                                     \tag{6}
\]
for almost every \((\xi,\eta)\) and every nonzero \(P\in\operatorname{End}(U_i)\).
Here \(\operatorname{Tr}\) is the ordinary matrix trace.
Indeed the coefficient map in \(w'\) after clearing denominators is injective on \(P\) by nondegeneracy of the trace pairing.
As in [C1207 (14)](Yin_C_A1207_v1.md#closing-the-product), the adjugate formula using the chosen minor \(h(\xi,\eta)\) shows that the largest coefficient modulus is at least
\[
                  e^{-CY(y)}|h(\xi,\eta)|\,\|P\| .
\]
The bound on the other entries of the coefficient map follows from (5), since the degree and number of coefficients are fixed.
The common denominator has supremum at most \(e^{CY(y)}\).
Apply C1207 (3) in the interior letters to integrate the lower tail.
This gives (6) with \(H=CY(y)+|\log|h||\), increasing constants as needed, and the same estimate in the endpoint letters proves the mean bound.

For lengths \(j\) divisible by \(l\) let \(a_j\) be the mean log norm on \(U_i\) of the product on the line beginning at zero.
It maps \(U_i\) into itself.
Take two such products \(P_1,P_2\) of lengths \(j,k\), separated by \(m\) steps.
The final state of the first and the initial state of the second are independent, and the interior letters of the intervening product \(R\) are independent of all the letters of \(P_1,P_2\).
For fixed products and endpoints,
\[
  \mathbb E_{w'}\log\|P_2 R P_1\|
           \ge\log\|P_1\|+\log\|P_2\|-H(\xi,\eta).
\]
To see this take a unit vector maximizing \(\|P_1 v\|\) and a unit vector maximizing \(\|P_2^*v'\|\).
The matrix coefficient of the product between them uses (6) with \(P=P_1 v(v')^*P_2\), of norm \(\|P_1\|\|P_2\|\).
Integration and subadditivity now give
\[
                  a_j+a_k-CY(y)\le a_{j+k+m}\le a_{j+k}+a_m .
\]
Since \(|a_m|\le CY(y)\), this gives a lower bound for \(a_{j+k}\) with a fixed additive cost \(CY(y)\).
Iterate for multiples of \(j\) and use the subadditive limit \(\gamma_i\) per original step along multiples of \(l\).
We obtain
\[
                       j\gamma_i\le a_j\le j\gamma_i+CY(y).           \tag{7}
\]
In each \(E\) the rates \(\gamma_i\) are equal.
Shifting a long product by one step conjugates the source and target restrictions by the removed first and added last step, using the inverse of the first step on the right.
The mean log norms on consecutive summands therefore differ by \(O(Y(y))\) by stationarity and (5).
Write \(\gamma_E\) for the common rate.
Also \(|\gamma_E|\le CY(y)\), and a remainder of fewer than \(l\) steps changes the bound in (7) by \(O(Y(y))\).
The full rate of \(Q\) is \(\lambda_k(y)=\max_E\gamma_E\), by [C1207 (6)](Yin_C_A1207_v1.md#norm-growth) on the triangular flag and within each diagonal block sampled at stride \(l\).
Indeed the endpoint gauges change the mean log norm by at most \(CY(y)\).

### Maxima over intervals

For a fixed interval of length \(L\ge1\) on the line, the log norm of the restricted product starting in a given summand has centered \(L^q\) norm at most
\[
                             C(\sqrt{qL}+q)\qquad(q\ge1).              \tag{8}
\]
This follows from [C1207 (4)–(5)](Yin_C_A1207_v1.md#concentration-of-the-logarithms).
In this application the product can end in a different summand.
It is a fixed block of a product of the rational rule \(T\), with nonzero entries as a vector.
On clearing one denominator per step, the exponents possible in each separate lamp coordinate lie in a bounded integer interval because each letter enters at most \(r+1\) steps.
The concentration constants for the centered logarithms therefore do not depend on the values of the coefficients or on \(y\).
Optimizing the exponential bound for deviations \(v>0\) gives \(C\exp(-c\min(v^2/L,v))\), whose tail integration gives (8).
For instance use the sum of the Gaussian and exponential tails and the next even integer moment.
For the maximum of \(h\) such absolute deviations one can replace \(q\) in (8) by \(q+\log(2h)\), by taking that larger moment and summing the powers.

For each diagonal block \(E\) consider the positive excess of the log norm over \(L\gamma_E\).
By (7)–(8) and the maximum over the fixed number of summands, on any list of \(h\) intervals of lengths at most \(L\), the maximum excess has conditional \(L^q\) norm at most
\[
         CY(y)+C\big(\sqrt{L(q+\log(2h))}+q+\log(2h)\big).             \tag{9}
\]
Here the summands are orthogonal in the transported coordinates and their images land in distinct summands.
We bound the maximum over **all** subintervals of \([0,N)\).
For \(q\ge\log(2N)\) use (9) with \(h\le (N+1)^2\) directly.
For \(1\le q<\log(2N)\) partition each interval into maximal aligned dyadic subintervals of integer lengths.
There are at most two of each length, since a parent not contained in the interval has to meet a boundary.
The positive excess is subadditive on adjacent intervals.
Thus by (9) and the triangle inequality the conditional \(L^q\) norm of the maximum is at most
\[
 CY(y)\log(2N)+C\!\!\!\sum_{L=1,2,4,\ldots,\ L\le N}\!\!\!
        \big(\sqrt{L(q+\log(2N/L))}+q+\log(2N/L)\big).                \tag{10}
\]
The sum of the square roots is \(O(\sqrt{qN})\), by geometric summation from the largest scale.
The remaining terms are \(O(\log^2(2N))\) for this range of \(q\).
The \(L^q_y\) norm of the entire numerical upper bound in (10) is \(O(\sqrt{qN})\) by (5), since \(\log^2(2N)=O(\sqrt N)\).
In the first range of \(q\) the corresponding norm of the bound is \(O(\sqrt{qN}+q)\).

Pass now to a full product of \(T\).
In the block expansion each path uses at most the number of diagonal blocks in diagonal intervals and fewer than that many off-diagonal steps, as in C1207 (6).
There are at most \(C(N+1)^C\) paths.
Use \(\gamma_E\le\lambda_k(y)\) on each diagonal interval, charge \(|\lambda_k(y)|\) for each skipped step, and take positive log norms of the full single steps for off-diagonal factors.
To return to \(Q\) include the endpoint gauge and inverse.
The conditional \(L^q\) norm of the maximum of these single-step and gauge costs is at most \(C(Y(y)+q+\log(2N))\) by (5) and the same larger moment argument.
The count of paths adds at most \(C\log(2N)\).
Consequently the maximum over all intervals of the positive excess for \(Q\) over length times \(\lambda_k(y)\) has \(L^q\) norm over the original letters and \(y\) at most \(C(\sqrt{qN}+q)\).

On a circle of length \(n>2r\) every arc is the union, in order, of at most two intervals in \([0,n-r)\) and at most \(r\) further single steps.
The first \(n-r\) steps have the line law, and the further steps have the original one-step law.
By subadditivity, the same bound holds on all oriented arcs of length at most \(n\), allowing any starting point.
For \(g(P)=\log\max_{0\le k\le d}\|\bigwedge^k P\|\) this proves
\[
    \left\|\max_I \big(g(P_I)-|I|\lambda(y)\big)_+\right\|_{L^q}
                        \le C(\sqrt{qn}+q).                          \tag{11}
\]

### The determinant on the circle

Write \(P_n^\circ=A_0\cdots A_{n-1}\) for the periodic product and \(B_n\) for the finite matrix of \(I_d-Au\).
Take \(n\) sufficiently large for all the fixed lengths used below.
By [C1208 (4)](Yin_C_A1208_v1.md#determinants-of-the-first-order-systems),
\[
 \det B_n=\det(I_d-zP_n^\circ),\qquad
 \mathbb E_z \log|\det B_n|=
      \max_{0\le k\le d}\log\rho(\textstyle\bigwedge^k P_n^\circ),
\]
where \(\rho\) denotes spectral radius.
The finite matrix is invertible almost surely since this determinant polynomial in \(z\) has constant term one.
We show that
\[
                         \mathbb E_{x,z}\log|\det B_n|
                                      \ge n\lambda(y)-CY(y).          \tag{12}
\]
For \(\lambda(y)=0\) use the term \(k=0\).
If \(d\) maximizes \(\lambda_k(y)\), the determinant of the product gives the assertion since each single step has its original law.
Otherwise take the first maximizing \(k\), with \(0<k<d\).
There is a strict bend
\(\lambda_{k-1}+\lambda_{k+1}<2\lambda_k\), by the strict inequality on the left of the first maximizer.

Choose a maximizing diagonal block \(E\) for this \(Q\).
It must have \(l=1\).
Indeed if \(l>1\), on lengths divisible by \(l\) wedge maximizing unit vectors in two different summands.
Their images are orthogonal on the quotient.
By (7) the resulting lower bound for the mean log norm on the second exterior power of \(E\) is \(2j\lambda_k\) at length \(j\).
This exterior action is a diagonal compression of the second exterior power in the triangular basis.
The endpoint changes of basis cost \(O(Y(y))\) also on that exterior power.
Yet the two largest singular values of the original \(Q\)-product have product equal to the product of the exterior norms of orders \(k-1,k+1\) for the original \(A\)-product.
The growth rate of the second exterior power of \(Q\) is therefore \(\lambda_{k-1}+\lambda_{k+1}\), a contradiction.

For this \(E\) the estimate (6) applies to the whole quotient.
Reserve its last \(m\) steps on the circle for the prescribed endpoint product \(R\).
The first \(n-m\) steps on \(E\) have product \(P\) with the line law, the states at the two ends are independent for \(n-m\ge r\), and the \(m-r\) interior letters of the closing segment are independent of those steps.
The cyclic change of basis is a similarity.
Thus \(\rho(\bigwedge^k P_n^\circ)\ge|\operatorname{Tr}(RP)|/\dim E\) by triangularity and transposition.
Apply (6) and \(\mathbb E_x\log\|P\|\ge(n-m)\lambda_k(y)\) from (7).
This proves (12), since all possible block choices belong to a fixed finite list.

The centered conditional log modulus of \(\det B_n\) has \(L^q_{x,z}\) norm at most \(C(\sqrt{qn}+q)\).
Indeed clear the common denominator of each \(A_j\) in the \(d\) rows at position \(j\).
The determinant numerator and denominator have bounded exponent sets per lamp coordinate and per \(z\), with \(an+1\) coordinates.
Apply C1207 (4) to both as in (8).
By (5) and (12) we obtain
\[
              \left\|\big(n\lambda(y)-\log|\det B_n|\big)_+\right\|_{L^q}
                             \le C(\sqrt{qn}+q).                     \tag{13}
\]

### The smallest positive singular value

For a block of \(B_n^{-1}\) from position \(j\) to \(i\), take \(C_1\) to be the product from \(i\) up to but excluding \(j\), with the wrap phase in its step when crossed.
Let \(C_2\) be the complementary product with the same convention.
If \(i=j\), use \(C_1=I_d\) and a full circuit for \(C_2\).
Solving \(v_k-A_k v_{k+1}=b_k\) with the wrap phase and only \(b_j\) nonzero gives the inverse block \((I-C_1C_2)^{-1}C_1\).
It is the upper right block of the inverse of
\[
           I_{2d}-J,\qquad J=\begin{pmatrix}0&C_1\\ C_2&0\end{pmatrix}.
\]
The determinant of \(I_{2d}-J\) is \(\det B_n\) by cyclic permutation of the product.
The norm of the adjugate is the product of the largest \(2d-1\) singular values.
Each decreasing singular value of \(I_{2d}-J\) is at most one plus the corresponding singular value of \(J\), by the subspace characterization.
The latter singular list is the union of the two product lists.
Thus the adjugate norm is at most \(2^{2d}\exp(g(C_1)+g(C_2))\).
The wrap phases have modulus one.
Take \(n\) times the largest inverse block norm to bound the full norm.
Since the two arcs have total length \(n\), (11) and (13) give
\[
                   \|\log^+\|B_n^{-1}\|\|_{L^q}
                             \le C(\sqrt{qn}+q).                     \tag{14}
\]

We apply the [matrix reduction of C1208](Yin_C_A1208_v1.md#reduction-of-arbitrary-matrices) to the original \(M\).
Here are the details of the estimates under the reduction.
It uses one fixed finite list of skew Laurent polynomial calculations over the field of rational functions in \(y\) and the lamp variables on the line.
The same calculations hold almost surely in all large finite models, since the finite sets of lamp sites needed at each step remain distinct around the circle.
The diagonal evaluations and the cyclic shift satisfy the skew multiplication rule, also for rational coefficients away from the zero sets of the denominators at the finitely many positions.
A fixed nonzero rational coefficient and its inverse act diagonally.
The positive log norms of these diagonal matrices have \(L^q\) norm at most \(C(\log(2n)+q)\), by C1207 (3) on each individual position, now using all coordinates including \(y\), and the larger moment bound for the maximum.
Fixed sums and products with the shift have the same upper estimate for their positive log norms, by the norm inequalities.
This covers the shears and their inverses, and permutations cost zero.

The reduction gives a diagonal matrix with nonzero skew Laurent pivots followed by zeros.
Each nonzero pivot is, up to a shift, \(\sum_{j=0}^d c_j u^j\) with \(c_0c_d\ne0\).
For \(d>0\) the companion rule in C1208 has first row \(-c_0^{-1}(c_1,\ldots,c_d)\) and subdiagonal ones.
It is an invertible rational matrix rule.
Eliminating the unit triangular part of \(I_d-Au\) by shears gives the scalar pivot times \(c_0^{-1}\) on the left and identity blocks, so (14) bounds the positive log norm of the inverse pivot by the same \(L^q\) estimate.
For \(d=0\) use the coefficient estimate.
Thus all nonzero pivots are invertible almost surely and their inverse norms are controlled.
The diagonal matrix admits a right inverse on its image, zero on the complementary block, with this same bound on the positive log norm.
Transport it by the invertible row and column transformations to a map \(R\) satisfying \(\mathscr M_n R\mathscr M_n=\mathscr M_n\).
For each vector in the image the least norm solution is no larger in norm than the solution supplied by \(R\).
Hence \(L_n\le\log^+\|R\|\), using zero for the positive log part at zero.
This handles kernels without any assumption of a lower bound on a nonzero singular value.

For the finitely many remaining \(n\) the rank equals its largest nonzero minor order almost surely.
If the order is positive, the product of the positive singular values dominates the absolute value of a fixed nonzero minor of that order.
All singular values have a common bound by the sum of absolute coefficients of \(M\).
Thus C1207 (3) applied to the minor gives an \(O(q)\) bound for \(\|L_n\|_{L^q}\) at each such \(n\).
The zero matrix has \(L_n=0\).
We conclude
\[
                         \|L_n\|_{L^q}\le C(\sqrt{qn}+q)
                                   \quad(q\ge1)
\]
for all \(n\).
Taking \(q=c\min(t^2/n,t)\) for small enough \(c\) when this is at least one, Markov's inequality gives (3).
A constant handles the other thresholds.

### Cutting a period

In a finite model let \(Z_n(t)=n F_{\widehat\sigma_n}(t)\), an integer count.
Cut the circle into two consecutive nonempty pieces.
On each piece take its own periodic matrix for the same original \(M\), keeping the corresponding letters and the same \(y\), and using a fresh independent Haar phase.
Up to simultaneous ordering of block positions, the difference between the original matrix and the direct sum of the two new matrices has rank bounded by a constant depending only on the template.
Indeed each monomial uses finitely many lamps at bounded offsets from its row and sends that row to a column at a fixed offset.
Rows further from the cuts than all those offsets are unchanged, and the number of remaining rows is bounded even when a short piece is affected in its entirety.
The argument also gives a bound \(Ck\) for splitting into \(k\) pieces.

A perturbation of rank \(R\) changes the number of singular values in \([0,v]\) by at most \(R\) for any \(v\ge0\), by intersecting the small singular subspace with the kernel of the difference and then reversing the comparison.
Subtract the count at zero, at cost at most another \(R\).
These estimates require no independence.
For a period \(kn\) split into \(k\) periods of length \(n\), take conditional expectations at fixed \(y\) and divide by \(kn\).
The difference between the two conditional masses on \((0,v]\) is at most \(C/n\).
Let \(k\) tend to infinity.
By [C1208](Yin_C_A1208_v1.md#statement) for \(M(y)\), the zero masses stabilize and the singular laws converge weakly, the latter also following from the Gram moments.
This gives the second inequality of (1) at all continuity points of the conditional limiting law and then at every \(v>0\) by right continuity.
Averaging proves its unconditional version.

For the first inequality repeatedly split into pieces of lengths \(\lfloor n/2\rfloor,\lceil n/2\rceil\), down to length one.
Take independent fresh phases throughout this tree.
Write \(Z_v\) for the count at a node \(v\) and
\[
            R_v= Z_v-\sum_{\text{children }w\text{ of }v} Z_w .
\]
Then \(|R_v|\le C\) by the rank bound and by the fixed input size at a leaf.
The difference vanishes unless at least one count at \(v\) or its children is positive.
A positive count implies that the corresponding \(L\) is at least \(t\).
At depth \(j\) put \(m=n/2^j\), stopping at \(\lceil\log_2 n\rceil\).
There are at most \(n/m\) nodes, their lengths are at most \(2m\), and the last \(m\) lies in \((1/2,1]\).
By (3), for any fixed \(1\le q<\infty\),
\[
             \|R_v\|_{L^q}\le C_q\exp(-c_q\min(t^2/m,t)).
\]
Telescoping \(Z_n(t)=\sum_v R_v\) and taking the triangle inequality gives
\[
    \|F_{\widehat\sigma_n}(t)\|_{L^q}
           \le C_q\sum_m m^{-1}\exp(-c_q\min(t^2/m,t)).               \tag{15}
\]
For \(t\ge1\) and \(\theta>0\) we will use
\[
 \sum_m m^{-\theta} e^{-c\min(t^2/m,t)}
       \le C_{\theta,c}\,(1+t)^{-2\theta}
                                      e^{-(c/2)\min(t^2/n,t)} .       \tag{16}
\]
Extract the displayed exponential using half of each exponent.
For \(m\le t\) the remaining exponential is \(e^{-ct/2}\) and the powers sum to a bounded constant.
For \(m>t\), substitute \(w=t^2/m\), bounding the sum by \(t^{-2\theta}\) times a sum of \(w^\theta e^{-cw/2}\) on a doubling sequence.
This last sum is uniformly bounded by geometric summation below one and exponential decay above one.
For \(0\le t<1\) the estimate also holds by increasing the constant.
Equations (15)–(16) with \(q=1\) prove the first bound of (1) at finite levels.
The comparison with the limiting measure gives it there too.

### Conditional fluctuations

In fact at each \(t\ge0\) we have
\[
 \|F_{\widehat\sigma_n}(t)-F_{\sigma_n^y}(t)\|_{L^q}
    \le \frac{C_q}{\sqrt n(1+t)}
                    \exp\big(-c_q\min(t^2/n,t)\big).                 \tag{17}
\]
At a given depth the \(R_v\) are independent conditionally on \(y\), since their letters and phases are disjoint.
For \(q\) an even integer at least two, center by the conditional means and expand the \(q\)-th moment of their sum.
A term with an index used only once vanishes by conditional independence.
The remaining terms number at most \(C_q(n/m)^{q/2}\), since each distinct node must occur at least twice.
By Hölder's inequality and conditional Jensen, each integrated term is bounded in absolute value by \((2\max_v\|R_v\|_{L^q})^q\), with the maximum at this depth.
After taking the root, summing over depths and dividing by \(n\), use (16) with \(\theta=1/2\).
This gives (17) for even \(q\) and hence for all the indicated \(q\).
The new phases only serve the proof, and (17) concerns the original matrix.
For counts of singular values above an arbitrary positive threshold the same argument gives the bound \(C_q/\sqrt n\) without the factors depending on \(t\), since the cut discrepancies are bounded.

### Integration and limits

For any of the measures,
\[
                     D_p(\sigma)=p\int_0^\infty t^{p-1} F_\sigma(t)\,dt .
                                                                    \tag{18}
\]
Using (1), the integral above a threshold \(T\ge1\) is \(O_p(T^{p-2})\) for \(0<p<2\), as is \(T^p F_s(T)\).
This proves uniform integrability on the positive spectrum.
For the comparison in (2) integrate the \(C/n\) error through \(\sqrt n\) and use the inverse square bound on the remaining tail.
For the positive logarithm all singular values lie below some common \(B>1\).
Integrate the counts on \((v,\infty)\) against \(dv/v\) for \(1\le v\le B\), using the second bound of (1) at \(B\) and \(v\).
This gives an error \(O(1/n)\), proving the determinant estimate with the case \(p=1\).
For \(p\ge2\) integrate (1) through \(\sqrt n\), then use
\[
           \int_{\sqrt n}^{\infty}
                     t^{p-3} e^{-c\min(t^2/n,t)}\,dt
                             \le C_{p,c}\, n^{p/2-1}
\]
by scaling on \([\sqrt n,n]\) and exponential decay afterwards.
This proves (2).

The \(L^q\) norm in \(y\) of each conditional spectral tail satisfies the same bound as (15)–(16) by Jensen's inequality, with constants depending on \(q\).
For the conditional law on the line use the pointwise comparison in (1) and Fatou's lemma.
Thus exactly the same integrations using the triangle inequality in \(L^q_y\) give the rates in the first two lines of (2) for the differences between the conditional integrals at \(n\) and at infinity.
It remains to compare a sample with its conditional mean.
For \(0<p<1\), integrate (17) in (18), keeping only the factor \((1+t)^{-1}\) and \(C_q/\sqrt n\).
For \(1<p<2\), integration with the exponential factor gives
\[
   \frac{C_{p,q}}{\sqrt n}\int_0^\infty
        \frac{t^{p-1}}{1+t}\exp(-c_q\min(t^2/n,t))\,dt
                 \le C'_{p,q} n^{p/2-1}.
\]
The positive logarithm has centered conditional fluctuation \(O_q(n^{-1/2})\) in \(L^q\) by the last count estimate following (17).

At \(p=1\) use the [maximal minor concentration argument of C1208](Yin_C_A1208_v1.md#uniform-integrability-and-finite-matrices) for the logarithmic determinant at fixed \(y\).
The conditional generic rank may depend on \(y\).
For every rank the vector of the minors of that order has exponents in each individual lamp coordinate and the wrap phase in a common bounded interval, since each single coordinate affects only a bounded number of rows.
This bound uses only \(M\), and for rank zero the vector has one entry \(1\).
Its log norm divided by \(n\) gives \(\mathcal P(\widehat\sigma_n)\) almost surely conditionally on \(y\).
By C1207 (4) in \(an+1\) variables the conditional \(L^q\) norm of the difference from \(\mathcal P(\sigma_n^y)\) is at most \(C_q n^{-1/2}\), uniformly in \(y\).
Subtracting from the positive logarithm gives the same estimate for \(D_1\).
This proves (4).
For each test the rates and arbitrarily large \(q\) give summable probabilities of any fixed positive deviation by Markov's inequality, proving almost sure convergence of the differences under any coupling.

## Current assessment

[Selected decision](#decision-reviewed-lamp-rates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:32 |
| status | open |
| reason | This proposal derives quantitative bounds for the singular measures and the random matrices. The parameter estimates, product bounds and cutting argument require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) for all fixed rectangular complex matrices with arbitrary fixed abelian direct factor, including the distinction between averaged and conditional targets. |
| argument | [Argument](#argument) | Transport of the algebraic data, prescribed endpoint estimates, maximal interval bounds, cyclic inverse, reduction, repeated cuts, conditional fluctuations and integration. |
| dependency | [C1207](Yin_C_A1207_v1.md#decision-reviewed-cyclic-products) | Estimates (3)–(6), the rational change of basis and prescribed endpoint spans (8)–(11), the cyclic decomposition of each simple quotient and the argument of (14)–(15). |
| dependency | [CKMYZ26](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | Lemma 5.3 for the action on a simple summand of the normalized algebra. |
| dependency | [C1208](Yin_C_A1208_v1.md#decision-reviewed-lamp-approximation) | Haar finite models, cyclic determinant (4), fixed skew Laurent calculations and companion reduction, kernel mass convergence and the bounded single-coordinate exponents of the maximal minors. |
| support | [KV17](../literature/pdf/KV17--arxiv.pdf#page=2) | Theorem 1.1 and Section 4.3 for comparison with the scalar inverse square logarithmic asymptotic. |

### Decision reviewed-lamp-rates

| Field | Value |
| --- | --- |
| date | 2026-12-22T03:44 |
| status | proved |
| reason | I accept the fixed-parameter comparison, closing and inverse bounds, and the dyadic cuts recovering the inverse square tail. The probabilistic limits with fixed coordinates use the actual value at each level, while the group statements average over those coordinates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4) for all fixed rectangular complex matrices with arbitrary fixed abelian direct factor, including the distinction between averaged and conditional targets. |
| argument | [Argument](#argument) | Transport of the algebraic data, prescribed endpoint estimates, maximal interval bounds, cyclic inverse, reduction, repeated cuts, conditional fluctuations and integration. |
| dependency | [C1207](Yin_C_A1207_v1.md#decision-reviewed-cyclic-products) | Estimates (3)–(6), the rational change of basis and prescribed endpoint spans (8)–(11), the cyclic decomposition of each simple quotient and the argument of (14)–(15). |
| dependency | [CKMYZ26](../audits/literature/CKMYZ26/Yin_U001.md#v2-support-spectrum-interfaces) | Lemma 5.3 for the action on a simple summand of the normalized algebra. |
| dependency | [C1208](Yin_C_A1208_v1.md#decision-reviewed-lamp-approximation) | Haar finite models, cyclic determinant (4), fixed skew Laurent calculations and companion reduction, kernel mass convergence and the bounded single-coordinate exponents of the maximal minors. |
| support | [KV17](../literature/pdf/KV17--arxiv.pdf#page=2) | Theorem 1.1 and Section 4.3 for comparison with the scalar inverse square logarithmic asymptotic. |
| review | [R1166](../audits/reviews/Yin_R_A1166_v1.md#finding) | Full statement and proof, including algebraic transport, exponents, arbitrary kernels, deterministic and probabilistic rates and external source scope. |
