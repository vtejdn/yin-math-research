---
author: Yin
---

# Determinant comparison with coupled channel coefficients

<a id="statement"></a>
<a id="scope"></a>
## A comparison before rank reduction

The [repeated unit obstruction](Yin_C_F0689_v1.md#statement) for [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) motivates testing the deterministic [comparison in inverse variables](Yin_C_F0666_v1.md#clip) with a whole algebra of channel coefficients.
We prove the comparison under boundedness of the products, the involutions and the representations.
The inverse of the channel representation on its image may be arbitrarily large.

Let \(N=N_n=n-o(n)\) be even.
Let \(B_n\) be unital associative complex algebras with chosen Euclidean coordinates of dimensions \(m_n\le m\), with \(m\) fixed.
Assume the coordinates of the identity and the structure constants of multiplication are uniformly bounded.
Let \(\rho_n:B_n\to M_p(\mathbb C)\) be uniformly bounded representations of fixed order \(p\).
They preserve the unit, which also follows from (1) below if representations are allowed to be nonunital.
Let \(\sharp_n\) be uniformly bounded complex linear anti-involutions of \(B_n\).
Initially require that the representations
\[
             \psi_n(x)=\rho_n(x)\oplus\rho_n(\sharp_n x)^{\mathsf T}
\]
be faithful.
Only \(\rho_n\) will occur in the determinant.
On \(B_n\otimes M_N(\mathbb C)\) use
\[
  \widehat X_n=(\rho_n\otimes{\rm id})X,\qquad
  X^{\natural_n}=(\sharp_n\otimes{\mathsf T})X,\qquad
  \mathcal S_n=\{X:X^{\natural_n}=\tau X\},\qquad \tau\in\{1,-1\}.
\]
Thus \(\natural_n\) reverses products and is complex linear.
In the given coordinate basis \(X=\sum_{a=1}^{m_n} e_a\otimes X_a\) put
\[
         |X|=\max_a\|X_a\|,\qquad q(X)=\max_a\operatorname{rank}X_a ,
\]
where the norms on matrices are operator norms.
These are the coefficient norm and the rank used throughout.

Let \(Y^0\in\mathcal S_n\).
Write \(\sigma_1\ge\cdots\ge\sigma_{pN}\) for the singular values of \(\widehat{Y^0}_n\).
For \(0\le\ell=\ell_n=o(n)\) set
\[
                       \Sigma=\prod_{j=1}^{pN-\ell}\sigma_j>0 .
\]
Require the following two tail assumptions.

* For each coefficient of \(Y^0\), the sum of the positive logarithms of any \(o(n)\) largest singular values is \(o(n)\), uniformly over the coefficients.
  Use \(\log^+0=0\).
* On the retained indices \(1\le j\le pN-\ell\), the sum of the positive logarithms and the sum of the negative logarithms on any \(o(n)\) indices are \(o(n)\).
  The last \(\ell\) singular values may include zeros.

Let \(P,G\) be complex polynomials in the entries of the coefficient matrices with
\[
           P(X)=\det(\widehat X_n)\,G(X^{-1})
                        \quad\text{for units }X,\qquad P(Y^0)\ne0.    \tag{1}
\]
Assume \(\deg G\le d=d_n=o(n)\) and that \(z\mapsto P(X+zH)\) has degree at most \(C q(H)\) for \(X,H\in\mathcal S_n\), with fixed \(C\).
A bound on all coefficient lines as in [the complementary minor calculation](Yin_C_F0628_v1.md#polynomial) thus suffices.

Put
\[
  B_*=\max_{\substack{W\in\mathcal S_n\\ |W|\le1}} |G(W)|,\qquad
  M_n(r)=\max_{\substack{F\in\mathcal S_n\\ |F|\le1,\ q(F)\le r}}
                                                   |P(Y^0+F)|.
\]
There is a sequence \(r_n^*=o(n)\) such that for every \(r_n=o(n)\) with \(r_n\ge r_n^*\),
\[
                 \log M_n(r_n)=\log\Sigma+\log B_*+o(n).              \tag{2}
\]
The upper bound holds for every \(r_n=o(n)\).
All statements are deterministic.
For families of data with uniform hypotheses one can take uniform errors and a common sufficient sequence of ranks.
The comparison uses unrestricted ranks in the norm of \(G\).
It also holds for arbitrary unital \(\rho_n\) under [the quotient condition](#quotient) below.
It does not include a reduction of the ranks for \(P\) to a fixed number, or any estimates for random pencils.

<a id="example"></a>
## Two coalescing Jordan blocks

For a test of the hypotheses take \(r,s\ge1\) fixed and \(0<\delta_n\to0\).
Use
\[
      A_n=\mathbb C[t]/(t^r(t-\delta_n)^s),\qquad
      \pi_n(t)=J_r\oplus(\delta_n I_s+J_s),
\]
with \(J_k\) the nilpotent Jordan block of order \(k\).
The representation is faithful since the two coprime powers are the respective minimal polynomials.
In the basis of powers through degree \(r+s-1\) all structure constants are bounded by reduction using the monic relation.
The images of the basis are bounded, whereas \(t^{\max(r,s)}\) has coefficient norm one and image \(O(\delta_n)\).
At the limit the represented operator kills a nonzero ideal in \(\mathbb C[t]/(t^{r+s})\).

Take \(B_n=A_n\oplus A_n^{\rm op}\) with the two factors exchanged by \(\sharp_n\), identifying their underlying vector spaces.
Use the block representation \(\pi_n\) on the first factor and the transpose of \(\pi_n\) on the second.
For example let \(\delta_n=e^{-n^2}\), let \(E_{ij}\) denote site matrix units and put
\[
  X=1\otimes(I_N-E_{11})+
                   e^{\sqrt n}t^{\max(r,s)}\otimes E_{22},\qquad
  Y^0=(X,\tau X^{\mathsf T_{\rm site}}).
\]
Here the second component is in the opposite factor, with ordinary transpose on the sites.
The large additional coefficient has logarithmic cost \(\sqrt n\), while its represented norm tends to zero.
With \(p=2(r+s)\) the last \(p\) singular values are zero and the others tend uniformly to one.
For (1) take as \(P\) the principal minor of \(\widehat X_n\) deleting the first site in every channel, using \(X\) now as the whole variable.
Use as \(G(W)\) the complementary principal minor of \(\widehat W_n\) on those \(p\) coordinates.
Then [Jacobi's identity](Yin_C_F0506_v1.md#inverse) gives (1), the line degree bound follows by the represented rank, and \(P(Y^0)\ne0\) for large \(n\).
In this example even on the retained sites a bound for the represented norm alone would miss the large coefficient.
The proof will first remove large singular directions in the coefficient matrices and then repair small singular values using the quotient of a limiting algebra.

<a id="argument"></a>
## Norms, ranks and the logarithmic tails

The projection
\[
                        \Pi_n X=(X+\tau X^{\natural_n})/2
\]
is bounded in coefficient norm uniformly in \(n\), since a matrix transpose preserves operator norm.
Uniformly in the site order,
\[
 \begin{aligned}
   |XH|&\le C_0|X||H|,\qquad
          q(XH)\le C_0\min(q(X),q(H)),\\
   |\Pi_n X|&\le C_0|X|,\qquad q(\Pi_n X)\le C_0 q(X),\\
   \|\widehat X_n\|&\le C_0|X|,\qquad
                      \operatorname{rank}\widehat X_n\le C_0 q(X).
 \end{aligned}                                                       \tag{3}
\]
Indeed use the fixed bounds on the number, coefficients and ranks of terms in each matrix expression.
For instance every component of \(XH\) is a sum of at most \(m^2\) multiples of \(X_a H_b\).
We take \(C_0\ge1\).
The same estimates with fixed constants apply to fixed linear maps on the coefficient spaces, also to maps between the latter and spaces of fixed-order matrices with site blocks.
For such a matrix of blocks, small rank of the whole matrix gives the same rank bound on each block by restriction and projection.

Inversion preserves \(\mathcal S_n\) on units since \((X^{-1})^{\natural_n}=(X^{\natural_n})^{-1}\) and \(\tau^{-1}=\tau\).
The space contains units \(1_{B_n}\otimes I_N\) for the positive sign and \(1_{B_n}\) tensored with a direct sum of invertible two-dimensional skew symmetric blocks for the negative sign.
The anti-involution fixes the unit by surjectivity.
Thus units are dense in \(\mathcal S_n\), since on every line in such a unit direction the determinant of left multiplication is a nonzero polynomial.
Here and below a right inverse in the finite-dimensional algebra is automatically a two-sided inverse by surjectivity of left multiplication.
If \(\rho_n(1_{B_n})\ne I_p\), its proper range would contain every represented column at the channel level, making all the represented determinants zero.
Equation (1) and density on \(\mathcal S_n\) would then give \(P(Y^0)=0\), proving the unit assertion.
If \(B_*=0\), scaling on every line makes \(G\) identically zero on \(\mathcal S_n\).
By (1) and density this would contradict \(P(Y^0)\ne0\).
Thus the logarithms in (2) are defined.

We will use
\[
           |f(z)|\le \max(1,|z|/R)^h
                              \max_{|w|=R}|f(w)|                      \tag{4}
\]
for a polynomial of degree at most \(h\) and \(R>0\), by the maximum modulus principle applied inside the circle and to the reversed polynomial outside it.
The bound may be iterated with the other variables fixed, using each separate degree.

For any \(T=T_n\to\infty\), let \(k_+\) count all singular values of all \(Y_a^0\) above \(T\).
For a fixed constant \(C_1>0\) let \(k_-(C_1)\) count all singular values of \(\widehat{Y^0}_n\) below \(C_1/T\).
Then
\[
    k_+\log T=o(n),\qquad (k_-(C_1)-\ell)_+\log T=o(n),\qquad
       \sum_{a,j:\,s_j(Y_a^0)>T}\log s_j(Y_a^0)=o(n) .                \tag{5}
\]
Indeed each relevant count on the controlled indices is \(o(n)\).
Otherwise a fixed positive fraction of their logarithms has magnitude tending uniformly to infinity and one can select \(\lceil n/\log T\rceil=o(n)\) of them with sum of absolute values at least \(n/2\).
Apply the hypotheses to the resulting sublinear counts, using \(\log(T/C_1)\ge(\log T)/2\) for large \(n\).
We use decreasing singular values \(s_j\) throughout.

Here is the determinant comparison used after a repair.
Suppose
\[
     q(X-Y^0)\le k,\qquad
     \|\widehat X_n\|,\ \|(\widehat X_n)^{-1}\|\le C T^C,\qquad
                      (k+\ell)\log T=o(n).
\]
Then
\[
                     \log|\det\widehat X_n|=\log\Sigma+o(n).          \tag{6}
\]
In fact use \(u\ge\ell\) bounding the represented rank of the difference with \(u\log T=o(n)\), by (3).
For \(j>u\), \(s_j(\widehat X_n)\le\sigma_{j-u}\) by restriction to the kernel of the difference.
For \(j\le pN-\ell-u\), \(s_j(\widehat X_n)\ge\sigma_{j+u}\) by the reverse comparison.
In the upper bound pay \(O(u\log T)\) on the first \(u\) terms, then omit at most \(u\) controlled logarithms of \(\Sigma\).
In the lower bound pay \(O((u+\ell)\log T)\) at the end and omit the first \(u\) controlled logarithms.
The retained tail hypothesis proves (6).
No estimate of a negative logarithm on the omitted list enters.

<a id="limit"></a>
## The matrix quotient of a limiting algebra

Pass along any subsequence to one on which the coordinate dimension is fixed, say \(m'\), and all structure constants, unit coordinates, matrices of the anti-involution and representation entries on the basis converge.
Use \(B,\sharp,\rho\) for their limits on \(\mathbb C^{m'}\).
The identities of an associative unital algebra, a linear anti-involution and a unital representation pass to the limit.
Let \(\eta_n\to0\) bound the coordinate discrepancies in all four data.
The limiting representation \(\psi(x)=\rho(x)\oplus\rho(\sharp x)^{\mathsf T}\) can have a kernel.

Choose a flag of invariant subspaces in \(\mathbb C^{2p}\) for \(\psi\) with simple successive quotients.
Choose one matrix realization of each distinct simple module on this list, identifying repeated copies by fixed basis changes.
Write \(\pi\) for the map to these diagonal actions, one copy per type.
Then
\[
                  \pi:B\longrightarrow S=\bigoplus_b M_{p_b}(\mathbb C)
\]
is onto.
Indeed endomorphisms of a simple complex module here are scalar by subtracting an eigenvalue and using the kernel, and there are no nonzero maps between distinct simple modules.
Apply [the simultaneous finite interpolation argument](Yin_C_F0490_v1.md#density) to a basis of each module to prescribe all the column images independently.
The changes of basis on \(\mathbb C^{2p}\) are fixed at the limit.

Put \(J=\ker\pi\).
For each \(x\) in the fixed coordinate space use the characteristic polynomial of \(\psi_n(x)\).
Evaluated at \(x\) in \(B_n\) with its own unit and multiplication it is zero, by faithfulness and the characteristic polynomial identity.
Taking the limit gives
\[
                       \chi_{\psi(x)}(x)=0\quad\text{in } B .
\]
For \(x\in J\) the matrix \(\psi(x)\) is strictly upper block triangular, so \(x^{2p}=0\).
In particular \(1-x\) is a unit for all \(x\in J\).

For completeness \(J\) is nilpotent by the [minimal generating list argument](Yin_C_A0999_v1.md#obtaining-a-summand-from-one-quotient), a form of [Nakayama's lemma](../audits/literature/Web16/readme.md#yin).
The powers stabilize to a left ideal \(L\) with \(JL=L\).
If \(L\ne0\), take a shortest list \(u_1,\ldots,u_k\) generating \(L\) as a left module.
Writing \(u_k\) as a sum of \(J\)-multiples of elements of \(L\) gives \(u_k=\sum_i x_i u_i\) with \(x_i\in J\), since \(J\) is two-sided.
Invert \(1-x_k\) to eliminate the last generator, a contradiction.
Thus \(J^h=0\) for some \(h\le m+1\).
In particular \(J\otimes M_N\) has zero \(h\)-th power for every \(N\).
Every nilpotent ideal of \(B\) maps to zero in \(S\), since a nonzero ideal in a full matrix algebra is the whole algebra by the matrix units.
It follows that \(\sharp J=J\).
Hence there is an induced anti-involution on \(S\).
In particular every simple module of the **limit algebra** occurs in the limiting representation's flag.
Indeed \(J\) kills each simple module, since an image equal to the full module would persist through all powers of \(J\).
The central idempotents of \(S\) select one matrix factor on that module, and its matrix units identify the simple module with the usual column module.
Different types before taking the limit can coalesce, as in the Jordan example.

Fix a linear section \(j:S\to B\) of \(\pi\).
All maps are extended to the site matrices coefficientwise.
Use the maximum operator norm of the matrix summands of \(S\otimes M_N\).
For \(X\) in the limit algebra with \(|X|\le C T\) and \(\pi(X)\) invertible with inverse norm at most \(C T\), we have
\[
                  X\text{ invertible},\qquad
                              |X^{-1}|\le C' T^{2h-1}.                \tag{7}
\]
Indeed \(R=j(\pi(X)^{-1})\) has norm at most \(C' T\), and \(XR=1+U\) with \(U\in J\otimes M_N,\ |U|\le C'T^2\).
Use \(R\sum_{k=0}^{h-1}(-U)^k\) for the right inverse.
All constants here are independent of \(N\).

If \(Z\) in the \(n\)-th algebra differs in coordinates from this \(X\) by at most \(C\eta_n T\) and
\[
                              \eta_n T^{2h}\longrightarrow0 ,
\]
then \(Z\) too is invertible, with \(|Z^{-1}|\le C'' T^{2h-1}\).
In fact set \(V=X^{-1}\) in the common coordinates.
Using actual multiplication and unit, the error \(|ZV-1_{B_n}\otimes I_N|\) is at most \(C''\eta_n T^{2h}\).
The product error from the changed structure constants is at most \(C\eta_n |X||V|\) by summing the fixed number of matrix products, and the changed unit costs \(O(\eta_n)\).
Apply the convergent geometric series to the error with the product bound (3), then multiply \(V\) on the right by the resulting inverse.
This proves the stability of (7) for all site orders.

<a id="clip"></a>
## Repairing the small singular values

Continue on the convergent subsequence, with \(T\to\infty\) so slowly that
\[
           \eta_n T^{2h}\to0,\qquad
                   (1+\ell+d)\log T=o(n).
\]
Finitely many further sublinear counts can be included with \(\ell,d\) in the second condition.
Suppose \(Z\in\mathcal S_n\) satisfies
\[
        |Z|\le C T,\qquad q(Z-Y^0)\le k,\qquad k\log T=o(n).          \tag{8}
\]
There exists \(L\in\mathcal S_n\) with
\[
 \begin{aligned}
    &|L|\le C'/T,\qquad q(L)\log T=o(n),\\
    &Z+wL\text{ invertible},\qquad |(Z+wL)^{-1}|\le C' T^{2h-1}
                                                     \quad(|w|=1),\\
    &\log|\det(\widehat{Z+wL}_n)|=\log\Sigma+o(n)
                                                     \quad(|w|=1).
 \end{aligned}                                                       \tag{9}
\]
The bounds are uniform over (8) with fixed \(C\) and a common rank allowance \(k\).
The perturbation is linear in one scalar \(w\) on the whole circle.
We will need this also when \(P(Z)\ne0\) but \(\widehat Z_n\) is singular.

Let \(\Pi\) be the analogue of \(\Pi_n\) for the limit anti-involution and set \(Z_*=\Pi Z\).
Then
\[
     |Z_*-Z|\le C'\eta_n T,\qquad
   \|(\rho\otimes{\rm id})Z_*-\widehat Z_n\|\le C'\eta_n T=o(1/T).
\]
Use \(Z_*\) only in the limiting calculation.
It need not be a low-rank perturbation of \(Z\).

For every fixed \(C_2>0\), the number of singular values below \(C_2/T\) of each matrix block of \(\pi(Z_*)\), multiplied by \(\log T\), is \(o(n)\).
First compare the full represented matrices.
By (3), a rank \(O(k)\) difference from \(\widehat{Y^0}_n\) and then a norm change \(o(1/T)\) bound the small count for \((\rho\otimes{\rm id})Z_*\) by
\[
                            O(k)+k_-(C_2+1).
\]
Use (5) and \(\ell\log T=o(n)\).
For the flag we need the corresponding count for \((\psi\otimes{\rm id})Z_*\).
Since \(Z_*\) has sign \(\tau\) in the limit,
\[
   (\psi\otimes{\rm id})Z_*=
   ((\rho\otimes{\rm id})Z_*)\oplus
                 \tau ((\rho\otimes{\rm id}) Z_*)^{\mathsf T}.
\]
Indeed applying the channel anti-involution to \(Z_*\) equals \(\tau\) times transposing its sites.
The second component now has the very same singular values as the first, so the count just doubles.
The fixed similarity giving the limiting flag changes the threshold by at most a fixed factor.
In block upper triangular form the number for any diagonal block is bounded by the number for the whole matrix at the same threshold.
Indeed if the block has a small right singular subspace of dimension \(a\), take this subspace together with all earlier input blocks.
Intersect with the kernel of the projections of the image onto the earlier output blocks.
At least \(a\) dimensions remain.
On these directions the only possible output is the small image in the given block, whose norm is at most the threshold times the full input norm, with strict inequality for each nonzero direction at a strict threshold.
The variational characterization gives the claim.

We now describe the transpose constraint on \(S\).
The anti-involution permutes the minimal nonzero central idempotents, giving singletons and pairs of equal matrix sizes.
Its map between corresponding factors is \(C\mapsto H C^{\mathsf T}H^{-1}\) for a fixed invertible \(H\).
Indeed composition with ordinary transpose gives a matrix automorphism, so use [the matrix-unit proof of conjugacy](Yin_C_F0489_v1.md#cycles).
On a fixed factor squaring gives \(H^{\mathsf T}=\epsilon H\), \(\epsilon=\pm1\), since \(H H^{-\mathsf T}\) commutes with every matrix.
Here and below repeat \(H\) on all sites.
In a pair the second matrix of a tuple of sign \(\tau\) is \(\tau H C^{\mathsf T}H^{-1}\) for the first matrix \(C\), with transpose now on channels and sites together.
On a fixed factor satisfying \(H C^{\mathsf T}H^{-1}=\tau C\), the matrix \(H^{-1}C\) has transpose sign \(\epsilon\tau\).

For each pair use ordinary singular bases on the first member of \(\pi(Z_*)\).
For a singleton use [the symmetric or alternating unitary congruence](Yin_C_F0651_v1.md#coordinates) on \(H^{-1}C\).
The alternating order is even by the choice of \(N\).
For each singular parameter below \(2/T\) add \(4w/T\) times its unit block, retaining the bases and leaving the other parameters fixed.
On a pair set the other change by the transpose relation.
On a singleton multiply back on the left by \(H\).
The maps are complex linear in the change so there is a single increment \(D\) in the sign-\(\tau\) subspace of \(S\otimes M_N\) such that
\[
            \|D\|\le C'/T,\qquad
              \|(\pi(Z_*)+wD)^{-1}\|\le C'T \quad (|w|=1).
\]
In fact the affected parameters have modulus at least \(2/T\) throughout that circle.
A paired slot changes ranks on both factors, and an alternating block uses two singular coordinates.
These costs are covered by the preceding count at a fixed enlarged threshold, including the fixed left multiplication by \(H^{-1}\).
Thus the rank of every full matrix component of \(D\) times \(\log T\) is \(o(n)\).

In the original coordinates put
\[
              L_*=\Pi j(D),\qquad L=\Pi_n L_* .
\]
Then \(\pi(L_*)=D\) since the limit symmetry descends to \(S\).
By (3) and its fixed-map version, both \(L_*,L\) have coefficient norm at most \(C'/T\) and coefficient ranks whose products with \(\log T\) are \(o(n)\).
Also \(|L-L_*|\le C'\eta_n/T\).
Apply (7) to \(Z_*+w L_*\), then its stability assertion to \(Z+wL\).
This gives the first two lines of (9).
The represented norm and inverse norm are therefore bounded by \(C'T^{2h-1}\), using (3) and the representation property.
The rank bound needed in (6) holds for the **actual** difference \(Z+wL-Y^0\) by (8) and the bound on \(q(L)\).
Equation (6) proves the last line of (9).

<a id="high"></a>
## Removing large coefficients at logarithmic cost

For each coefficient of \(Y^0\) take the ordinary singular value decomposition and remove the summands with singular value greater than \(T\).
Denote the remaining tuple by \(U\).
Write
\[
              Y^0=\Pi_n U+\sum_{j=1}^{k_+} s_j D_j,\qquad
          D_j=\Pi_n(e_{a_j}\otimes u_j v_j^*) .                       \tag{10}
\]
Here \(s_j>T\) are the removed singular values with their unit singular vectors in the affected coefficient.
By (3) each \(D_j\) has bounded coefficient rank.
Moreover
\[
          \left|\sum_j z_j D_j\right|\le C_0
                                      \qquad(|z_j|\le1).
\]
Before projection the two singular vector systems within each coefficient are orthonormal, giving norm at most one independently of the number of summands.
Replacing the \(s_j\) by arbitrary \(z_j\) in the unit disks changes each coefficient by rank at most \(C_0 k_+\).
For values of \(P\) on such sums with any fixed additional term in \(\mathcal S_n\), successively applying (4) in those scalar variables costs at most
\[
                          \prod_{j=1}^{k_+}s_j^{C C_0}=e^{o(n)}
\]
by the rank degree hypothesis and (5).
This is a coefficientwise use of the [singular parameter comparison](Yin_C_F0628_v1.md#lower), with the projection applied after placing the singular parameters in the separate coefficients.

<a id="upper"></a>
## The upper bound

Fix any \(r=o(n)\) and require also \(r\log T=o(n)\).
For every perturbation \(F\) allowed in the definition of \(M_n(r)\), (10) bounds \(|P(Y^0+F)|\) by \(e^{o(n)}\) times the maximum of \(|P(Z)|\) at
\[
                       Z=\Pi_n U+\sum_j z_jD_j+F,\qquad |z_j|=1.
\]
Every such \(Z\) satisfies (8) with \(k=C_0 k_++r\).
Apply (9) separately at each \(Z\).
For every point on the resulting circle the inverse belongs to \(\mathcal S_n\) and has norm at most \(C'T^{2h-1}\).
By (4) on the line through that inverse,
\[
                 |G((Z+wL)^{-1})|
                       \le (C'T^{2h-1})^d B_*
                       \le e^{o(n)}B_* ,
\]
enlarging \(C'\) to at least one.
Equations (1) and (9) bound \(|P(Z+wL)|\) by \(\Sigma B_* e^{o(n)}\).
The bound at the center follows from (4).
All estimates were uniform in \(F\) and the circle parameters, proving the upper bound along this subsequence.

<a id="lower"></a>
## Attainment by changing the inverse

Start with \(Z=\Pi_n U\) in (10), so (8) holds by (5).
Take \(X_0=Z+L\) from (9), \(W_0=X_0^{-1}\), and put \(F_0=X_0-Y^0\).
We have
\[
  |X_0|\le C T,\qquad |W_0|\le C T^{2h-1},\qquad
  q(F_0)\log T=o(n),\qquad
             \log|\det\widehat{X_0}_n|=\log\Sigma+o(n).              \tag{11}
\]
All three elements \(X_0,W_0,F_0\) satisfy the actual transpose sign, including when \(\tau=-1\).

Take a maximizer \(W_*\) in \(B_*\).
For \(V=W_*-W_0\) and a vector of scalar variables \(x\) on the \(N\) sites define \(V(x)\) by replacing each \(V_a\) with
\[
                          \operatorname{diag}(x)V_a\operatorname{diag}(x).
\]
Using the same variables on every coefficient preserves the actual sign because transpose commutes with the two-sided mask and the coefficient anti-involution is linear.
The polynomial \(G(W_0+V(x))\) has degree at most \(2d\) and modulus \(B_*\) at all ones.
By the [Boolean support inequality (6)](Yin_C_F0628_v1.md#lower) a mask with at most \(2d\) nonzero entries, each one, gives \(V'\) with
\[
          |G(W_0+V')|\ge e^{-o(n)}B_*,\qquad
              |V'|\le 1+|W_0|,\quad q(V')\le 2d .
\]
The cost is at most \(\sum_{j\le2d}2^j\binom Nj=e^{o(n)}\).
This use of the mask permits arbitrary cancellations in the polynomial coefficients.

Take \(R=T^{-(2h+3)}\).
By (4) there is a \(\lambda\) on \(|\lambda|=R\) with
\[
               |G(W_0+\lambda V')|
                    \ge R^d e^{-o(n)} B_*\ge e^{-o(n)} B_* .
\]
The last bound uses \(d\log T=o(n)\).
In the actual algebra \(|\lambda X_0 V'|\le C T^{-3}\) by (3) and (11).
Thus \(W=W_0+\lambda V'\) is invertible by the geometric series and
\[
      X=W^{-1}=(1+\lambda X_0 V')^{-1} X_0,\qquad
      |X|\le C'T,\qquad F_1=X-X_0=-\lambda X_0 V' X .
\]
Consequently \(|F_1|\le C'T^{-2}\) and \(q(F_1)\le C'd\).
The inverse \(X\) has the prescribed symmetry, so \(F_1\) does too.
The represented matrix \(\lambda\widehat{X_0 V'}_n\) has norm below \(1/2\) eventually and rank \(O(d)\).
Only \(O(d)\) eigenvalues counted with multiplicity can be nonzero, hence adding identity gives a determinant of log modulus \(O(d)\).
Using (11) in the formula for \(X\) therefore gives
\[
                        |P(X)|\ge\Sigma B_*e^{-o(n)} .                \tag{12}
\]
This adapts [the change of the inverse on a subspace](Yin_C_F0666_v1.md#lower) without any comparison of the inverse coefficient norm to the inverse of the channel representation.

It remains to put \(F=X-Y^0=F_0+F_1\) in the unit ball.
We have \(q(F)\log T=o(n)\) by the preceding estimates.
Moreover
\[
                       \sum_{a,j}\log^+s_j(F_a)=o(n) .
\]
Indeed only the first \(q(F)\) singular values per coefficient need to be counted.
They satisfy \(s_j(F_a)\le s_j(Y_a^0)+C'T\) by the norm bound on \(X\).
The additional logarithmic cost is \(O(q(F)\log T)\) per coefficient and the original terms are controlled by the coefficient tail hypothesis.

Take the singular value decompositions of the coefficients of \(F\).
As in (10) project their sum by \(\Pi_n\), which at the original parameters gives exactly \(F\).
Replace the singular parameters greater than one by phases, leaving the other parameters fixed.
The resulting increments \(F'\) have \(|F'|\le C_0\) and \(q(F')\le C_0 q(F)\), by orthogonality before the projection and (3).
The separate degrees in the replaced parameters are bounded by \(C C_0\).
By (4) and the last logarithmic estimate,
\[
                 |P(X)|\le e^{o(n)}
                            \max_{F'} |P(Y^0+F')| .
\]
One final use of (4) in a common scalar multiplying \(F'\), from radius \(1/C_0\) to one, costs at most \(C_0^{C C_0 q(F)}=e^{o(n)}\).
All resulting perturbations belong to \(\mathcal S_n\), with norm at most one and rank at most \(\lceil C_0 q(F)\rceil=o(n)\) per coefficient.
Together with (12) this proves the required lower bound at some sublinear rank along the convergent subsequence.

<a id="uniform"></a>
## Choosing a common rank

We conclude by removing the subsequence choices.
The upper bound holds for every prescribed \(r_n=o(n)\) since any sequence violating it by a fixed positive multiple of \(n\) admits the convergent subsequence used above, with \(T\) also chosen for that rank.
For the lower bound fix \(\gamma>0\).
For all sufficiently large \(n\),
\[
                \log M_n(\lfloor\gamma n\rfloor)
                        \ge \log\Sigma+\log B_*-\gamma n .
\]
Otherwise along a violating subsequence the preceding argument gives a further subsequence attaining the bound with \(o(n)\) loss at ranks \(o(n)\).
Monotonicity then contradicts the violation.
Take \(\gamma\) decreasing to zero in sufficiently late steps, giving \(r_n^*=\lfloor\gamma n\rfloor=o(n)\).
The same monotonicity and the upper bound give (2) for every sublinear choice above it.
For uniform families one can select a violating member at each size in either contradiction argument.
Uniform tail assumptions and the uniform bounds on the finite data are retained on that selection, so one obtains the same assertions with a common rank schedule.

The rank comparisons throughout use differences in the actual coefficient spaces.
Passing to the limiting multiplication and projecting onto its symmetry serve only to choose the low-rank directions and to estimate inverses.
The center in (1) remains \(Y^0\).

<a id="quotient"></a>
## Coefficients invisible in both orientations

The assertion (2), its upper bound and the uniform conclusion continue to hold if the faithfulness assumption on \(\psi_n\) is replaced by the following condition.
Require that both polynomials \(P,G\) factor through the linear map \(\psi_n\otimes{\rm id}\) on coefficient matrices.
For example they may be polynomials in the entries of \(\widehat X_n\) alone.
In this assertion take \(\rho_n\) unital.

Indeed \(K_n=\ker\psi_n\) is a two-sided ideal preserved by \(\sharp_n\).
Use the quotient \(B_n/K_n\) with the Euclidean quotient norm and an orthonormal basis.
The quotient map \(q_n\) and its linear section by orthogonal lifts have norm one.
Thus the quotient coordinates of the unit, multiplication, anti-involution and induced representation are uniformly bounded, by lifting arguments and projecting back.
The combined representation is now faithful.
Use bars on the induced objects, continuing to use \(\rho_n\) itself for computing the represented determinant before taking the quotient.
As on the original space, \(\Pi_n\) projects onto the required sign and has a uniform bound on coefficient norms and ranks.
To lift any quotient coefficient tuple of the prescribed sign, take the componentwise section and then apply \(\Pi_n\).
The result maps to the given tuple since \(q_n\) intertwines the anti-involutions, and has coefficient norm and rank bounded by fixed multiples of those in the quotient.
Projection to the quotient satisfies the corresponding bounds too.
For these assertions choose a common constant \(C_3\ge1\).

The two polynomials descend to polynomials \(\bar P,\bar G\) by evaluating on the linear section.
In particular \(\deg\bar G\le d\).
Lifting both a base and a direction with the required sign shows that the rank degree hypothesis descends with constant \(C C_3\).
For a unit \(\bar X\) in the quotient tensor algebra, choose any lift \(X\).
The elements \(X+t1\) are units outside a finite set of \(t\), by left multiplication, and their inverses project to \((\bar X+t1)^{-1}\).
Apply (1) at these lifts and let \(t\to0\).
The quotient inverses converge by continuity at the unit and all other terms are polynomial in the projected arguments.
This gives (1) throughout the quotient unit set.
The represented matrix at the projected center equals the original one, so \(\Sigma\) and the second tail condition agree.
For the first tail condition, each new coefficient is a sum of at most \(m\) old ones with bounded weights.
Its \(j\)-th singular value is bounded by a fixed constant times the largest \(\lceil j/m\rceil\)-th singular value among the old coefficients, by approximating the latter at ranks less than \(\lceil j/m\rceil\).
The sum of positive logarithms over any sublinear number of leading terms remains \(o(n)\).

Finally projection and lifting, with (4) on scalar lines, give
\[
 C_3^{-d}\bar B_*\le B_*\le C_3^d\bar B_*,\qquad
 M_n(r)\le C_3^{C'\! r}\bar M_n(\lceil C_3 r\rceil),\qquad
 \bar M_n(r)\le C_3^{C'\! r} M_n(\lceil C_3 r\rceil)
\]
for a fixed \(C'\).
For the two centered maxima only the increment is scaled.
In the last inequality the lift of the increment is added to the original center, which has the correct image.
Use the quotient upper bound at every sublinear rank and lift the quotient lower bound at its sufficient rank.
The additional costs in the logarithms are \(o(n)\), also for uniform families.
This proves the claim.

## Current assessment

[Selected decision](#decision-varying-algebra-reviewed)

## Assessment history

### Decision varying-algebra-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:16 |
| status | open |
| reason | An inverse test using the quotient of the limiting algebra and corrections in the actual coefficients is proposed. The argument includes the two orientations and the case of invisible coefficients. Independent examination is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Determinant comparison](#statement) | Both bounds, common sufficient rank and uniform form, including the quotient condition. |
| argument | [Proof](#argument) | Whole argument over the fixed coordinate spaces and subsequences. |
| support | [Example](#example) | Coalescing Jordan blocks with an unbounded coefficient hidden in bounded represented data. |
| support | [Limiting algebra](#limit) | Nilpotent ideal, full collection of simple modules and inverse estimates. |
| support | [Small singular values](#clip) | Rank and uniformity of the correction throughout the circle. |
| support | [Quotient](#quotient) | Dropping joint faithfulness for visible polynomials, with proof. |
| support | [repeated unit obstruction](Yin_C_F0689_v1.md#statement) | Motivation from repeated copies, with no deduction from the example. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role in the singular evaluation problem. |
| dependency | [comparison in inverse variables](Yin_C_F0666_v1.md#clip) | Inverse-variable approach and target comparison, extended here. |
| dependency | [the complementary minor calculation](Yin_C_F0628_v1.md#polynomial) | Example of a sufficient rank degree assumption. |
| dependency | [Jacobi's identity](Yin_C_F0506_v1.md#inverse) | Principal complementary minor formula for the example. |
| dependency | [the simultaneous finite interpolation argument](Yin_C_F0490_v1.md#density) | Simultaneous density on the distinct simple diagonal actions. |
| dependency | [minimal generating list argument](Yin_C_A0999_v1.md#obtaining-a-summand-from-one-quotient) | Elimination of the last generator in a shortest list. |
| support | [Nakayama's lemma](../audits/literature/Web16/readme.md#yin) | Provenance of the elementary elimination step at the indicated scope, also proved directly here. |
| dependency | [the matrix-unit proof of conjugacy](Yin_C_F0489_v1.md#cycles) | Conjugacy of automorphisms of a full complex matrix algebra. |
| dependency | [the symmetric or alternating unitary congruence](Yin_C_F0651_v1.md#coordinates) | Unitary congruence with symmetric or alternating sign on one full matrix factor. |
| dependency | [Boolean support inequality (6)](Yin_C_F0628_v1.md#lower) | Cost and support size of the common Boolean mask. |
| dependency | [the change of the inverse on a subspace](Yin_C_F0666_v1.md#lower) | Low rank change first applied to the inverse with the signed restriction. |

### Decision varying-algebra-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:33 |
| status | proved |
| reason | The independent review verifies the use of both representations to detect all limiting simple actions, the repair in the matrix quotient and the rank estimates in the actual coefficients. The determinant still uses the original representation. Both bounds and the stated quotient extension follow. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Determinant comparison](#statement) | Both bounds, common sufficient rank and uniform form, including the quotient condition. |
| argument | [Proof](#argument) | Whole argument over the fixed coordinate spaces and subsequences. |
| support | [Example](#example) | Coalescing Jordan blocks with an unbounded coefficient hidden in bounded represented data. |
| support | [Limiting algebra](#limit) | Nilpotent ideal, full collection of simple modules and inverse estimates. |
| support | [Small singular values](#clip) | Rank and uniformity of the correction throughout the circle. |
| support | [Quotient](#quotient) | Dropping joint faithfulness for visible polynomials, with proof. |
| support | [repeated unit obstruction](Yin_C_F0689_v1.md#statement) | Motivation from repeated copies, with no deduction from the example. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role in the singular evaluation problem. |
| dependency | [comparison in inverse variables](Yin_C_F0666_v1.md#clip) | Inverse-variable approach and target comparison, extended here. |
| dependency | [the complementary minor calculation](Yin_C_F0628_v1.md#polynomial) | Example of a sufficient rank degree assumption. |
| dependency | [Jacobi's identity](Yin_C_F0506_v1.md#inverse) | Principal complementary minor formula for the example. |
| dependency | [the simultaneous finite interpolation argument](Yin_C_F0490_v1.md#density) | Simultaneous density on the distinct simple diagonal actions. |
| dependency | [minimal generating list argument](Yin_C_A0999_v1.md#obtaining-a-summand-from-one-quotient) | Elimination of the last generator in a shortest list. |
| support | [Nakayama's lemma](../audits/literature/Web16/readme.md#yin) | Provenance of the elementary elimination step at the indicated scope, also proved directly here. |
| dependency | [the matrix-unit proof of conjugacy](Yin_C_F0489_v1.md#cycles) | Conjugacy of automorphisms of a full complex matrix algebra. |
| dependency | [the symmetric or alternating unitary congruence](Yin_C_F0651_v1.md#coordinates) | Unitary congruence with symmetric or alternating sign on one full matrix factor. |
| dependency | [Boolean support inequality (6)](Yin_C_F0628_v1.md#lower) | Cost and support size of the common Boolean mask. |
| dependency | [the change of the inverse on a subspace](Yin_C_F0666_v1.md#lower) | Low rank change first applied to the inverse with the signed restriction. |
| review | [Independent review](../audits/reviews/Yin_R_F0696_v1.md#finding) | Independent review of the determinant comparison in varying channel algebras and its quotient form. |
