---
author: Yin
---

# Signed sums of products of translated resolvents at different scales on the wreath product

On 1 January 2027 UTC along [S110](../strategies/Yin_S_A0110.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I tested the cancellation left open by [C2867](Yin_C_A2867_v1.md#statement).
A single product cannot be replaced by an arbitrary sum of products in its elementary inequality on real triples.
Here I use both left and right translates of the actual inverse and take absolute values only after summing the products.
Even several earlier scales can be tested simultaneously against a common later one.

## Statement

### A lower bound after summation

Use \(G=\mathbb Z\wr\mathbb Z\), with lamps \(x_i=U^i x_0U^{-i}\) and shift \(U\).
Write
\[
 T=1-(1-x_0)U,\qquad
 Q_t=(I+tTT^*)^{-1},\quad q_t(g)=[Q_t]_g,\quad p_t=\tau Q_t ,
\]
using left convolution, group coefficients and the canonical probability trace.
Here \(G\) is torsion-free, \(T\) is injective with logarithmic determinant zero, and
\[
                        p_t\sim\frac{\pi^2}{6(\log t)^2}.                \tag{1}
\]
Use the three signed group elements \(u_1=1,u_2=-x_0^{-1},u_3=-U\), so \(\sum_i u_i=-UT^*\).
For \(g\in G\) define the real matrix
\[
                M_t(g)_{ij}=\tau(Q_t u_i^*g u_j).
\]
Thus an entry with unsigned arguments is the coefficient at the indicated group element, since \(Q_t\) is real and selfadjoint.
Write \(W\) for the real three by three matrices with all row and column sums zero.

Take finitely many real bilinear forms \(B_\nu\) on pairs of three by three matrices.
With \(s\le s_\nu\le t\), put
\[
 h(g)=\sum_\nu B_\nu(M_{s_\nu}(g),M_t(g)),\qquad
 P(X)=\sum_\nu B_\nu(X,X)\quad(X\in W).
\]
Use the supremum norms over unit balls for the Euclidean norms of the inputs.
For absolute \(c,C>0\) and all sufficiently large \(s\),
\[
 \boxed{\quad
   \sum_{g\in G}|h(g)|\ \ge\
        p_t\left(c\|P\|-\frac{C}{\log s}\sum_\nu\|B_\nu\|\right).
       \quad}                                                        \tag{2}
\]
Only shifts \(0,1,-1\) are needed on the left.
If \(s_\nu=t\) throughout, the error factor \(1/\log s\) can be replaced by \(1/\sqrt{t p_t}\).
In this case when \(P=0\) the entire sum of absolute values is \(O(\sqrt{p_t/t}\sum_\nu\|B_\nu\|)\).
In general Cauchy–Schwarz gives an upper bound \(9\sqrt{p_s p_t}\sum_\nu\|B_\nu\|\).

For fixed forms with \(P\ne0\) and \(\log t/\log s\) bounded, the cost is therefore comparable to the later trace.
This includes the variation of sums of products in the following sense.
Let \(m_t(g)\) be the first row of \(M_t(g)\), and let
\[
                 H(g)=\sum_\nu b_\nu(m_{s_\nu}(g),m_t(g))
\]
for fixed bilinear forms on pairs of rows.
If \(\sum_\nu b_\nu(x,x)\) is nonzero as a polynomial on \(x_1+x_2+x_3=0\), then for \(a_1=1,a_2=x_0^{-1},a_3=U\),
\[
                 \sum_g |H(a_1^{-1}g)-H(a_2^{-1}g)|\gtrsim p_t           \tag{3}
\]
for all sufficiently large \(s\), without an upper restriction on \(t\).
The constants here may depend on the forms.

### An alternating product

Let \(d_t(g)\) be the determinant on the first two rows and columns of \(M_t(g)\).
Even the signed total satisfies
\[
       \sum_g d_t(g)
          =\tfrac12\|Q_t^{1/2}(u_2-u_2^*)Q_t^{1/2}\|_2^2
          \asymp p_t .                                                \tag{4}
\]
All nine minors with the row and column pairs taken in cyclic order agree up to \(O(\sqrt{p_t/t})\) in \(\ell^1(G)\).
The identity in (4) and this comparison of minors hold for any real positive contraction \(Q\) in a group von Neumann algebra and any three signed group elements with \(u_1=1\), replacing the error by \(O(\|Q\|_2\|(\sum_i u_i)Q\|_2)\).
The lower comparison with \(p_t\) uses the wreath example.

The different-scale estimate leaves open cancellations when the total quadratic polynomial on \(W\) vanishes.
It gives no positive lower bound of order \(p_t\) for the difference between two copies of the same product at differing earlier scales.
It does not settle either lower-bound question of A0006 v2.

## Argument

### Restriction to four coefficients

The injectivity and logarithmic determinant are [C1849 (1)](Yin_C_A1849_v1.md#statement) at drift zero.
Use [C2170 v2 (4)](Yin_C_A2170_v2.md#statement) with \(c=t-1\).
Its profile is \(1/t+(1-1/t)p_t\), giving (1).

The \(\ell^2\) norm of each row sum or column sum is \(\|(\sum_i u_i)Q_t\|_2\) by traciality and reality.
For the wreath input this is at most \(1/(2\sqrt t)\), by maximizing \(x/(1+tx^2)\).
Each entry has norm \(\|Q_t\|_2\le\sqrt{p_t}\).
Complete the first two rows and columns at their two by two intersection to a matrix in \(W\), denoted by \(\widetilde M_t\).
Every correction is a fixed linear combination of the sums just estimated.
Cauchy–Schwarz now proves the stated upper bounds, the single-scale reduction to \(W\), and the comparison of the minors, since the cyclic minors of a matrix in \(W\) coincide by multilinearity.
For the signed identity write \(u=u_2\).
Summing products of real coefficients pairs the corresponding operators by their tracial inner product, so
\[
   \sum_g d_t(g)=\tau(Q_t u Q_t u^*)-\tau(Q_t u Q_t u)
       =\tfrac12\|Q_t^{1/2}(u-u^*)Q_t^{1/2}\|_2^2.
\]
These steps with the actual norm of the sums give the general assertions.

Use coordinates \(a,b,c,d\) on \(W\) in which the first two rows and columns intersect in
\(\left(\begin{smallmatrix}a&-b\\-c&d\end{smallmatrix}\right)\).
For \(\widetilde M_t(g)\) these are
\[
             q_t(g),\ q_t(gx_0^{-1}),\ q_t(x_0g),\ q_t(x_0g x_0^{-1}).   \tag{5}
\]
We will use sums with fixed shift and some lamp exponents fixed, taken before absolute values.
At equal scales a finite set of such sums will detect every quadratic polynomial on \(W\).
First we prove the estimate permitting the earlier scales to be replaced by the last one in each of these tests.

### Boundary values for the same lamps at two parameters

Use the lamp Fourier representation and the energy in [C2548 (6)](Yin_C_A2548_v1.md#uniform-separation-for-all-words).
On \(U^n a\) with \(a\) a lamp word the basis function is \(e_n\) times the character for \(a\).
Write \(\xi_j\) for the value on \(x_{-j}\) and \(z_j=|1-\xi_j|^2\).
The \(\xi_j\) are independent and uniform on the unit circle.
For \(v\in\ell^2(\mathbb Z)\) the inverse of the fiber of \(Q_t\) has form
\[
           \sum_i|v_i|^2+t\sum_i |v_{i-1}-(1-\bar\xi_i)v_i|^2 .
\]
With \(v_0\) fixed, minimizing on the strictly negative coordinates gives cost \(L_t z_0|v_0|^2\) including bond zero.
The minimal cost on the positive side, including \(|v_0|^2\) and starting at bond one, is \(A_t|v_0|^2\).
The minima exist by completing the square on each closed coordinate space, since the form dominates the squared norm.
The variables \(L_t,A_t\) are independent, use respectively the negative and positive lamps, and are nondecreasing in \(t\).
They are measurable, for instance by taking the infimum over countable dense sets of trial coordinates.

On extending a half-line by one new lamp, the updates are
\[
      L\longmapsto\frac{1+zL}{1+(1+zL)/t},\qquad
      A\longmapsto1+\frac{A/z}{1+(A/z)/t}.                            \tag{6}
\]
Indeed on the left one minimizes \((1+zL)|v|^2+t|v-w|^2\) in \(v\), and on the right \(A|v|^2+t|w-(1-\bar\xi)v|^2\).
The factor \(z_0\) for the last bond on the left has been separated out.
The values have stationary laws for their respective updates, jointly at all parameters, by shifting the lamp sequence.
Let \(A'_t\) denote the right value before adding lamp one, independent of \(L_t,\xi_0,\xi_1\).
The zero and first entries of the column at zero are
\[
 F_t=(Q_t)_{00}=\frac1{A_t+L_tz_0},\qquad
 J_t=(Q_t)_{10}=\frac{1-\xi_1}{A'_t+(1+L_tz_0)(z_1+A'_t/t)} .           \tag{7}
\]
Indeed the minimizing \(v_1\) at given \(v_0\) is \(t(1-\xi_1)v_0/(A'_t+t z_1)\), and \(v_0=F_t\) for this column.
All fiber entries are bounded by one.

For either update write \(Y_t=L_t\) or \(A_t\), with fresh \(Z=z\) or \(1/z\) respectively.
The values are at least \(1/2\) for \(t\ge1\).
The variable \(\log Z\) is centered with positive variance and finite fourth moment, since \(z=4\sin^2(\theta/2)\) for uniform angle \(\theta\).
For centering, the averages of \(\log|\sin\theta|\) and \(\log|\cos\theta|\) agree and doubling the angle shows that both equal \(-\log 2\).
For \(0<\alpha<1/2\), we have \(1<\mathbb E Z^{-\alpha}<\infty\) by strict convexity and the linear vanishing of the sine at zero.

For a fixed sufficiently large \(K\), set \(b_t(Y)=\Pr(Y_t\le K)\).
For \(\alpha=1/8,1/4\) one has
\[
       \mathbb E Y_t^{-\alpha}\asymp b_t(Y),\qquad
       b_t(L)b_t(A)\asymp p_t.                                        \tag{8}
\]
In fact the updated value is at most \(1+ZY_t\).
For \(Y_t=y>K\) the conditional expectation of its power \(-\alpha\) is at least \(y^{-\alpha}\mathbb E(Z+1/y)^{-\alpha}\), exceeding \(y^{-\alpha}\) by a fixed factor for \(K\) large.
Stationarity therefore bounds the total expectation by a constant times its contribution from \(Y_t\le K\), proving the first comparison.
For the second, \(p_t=\mathbb E F_t\), and \(F_t\ge1/(5K)\) on the two bounded events.
For the upper bound use \(F_t\le C (A_t L_t z_0)^{-1/4}\) and independence.

### The two parameters on the same half-line

We claim that for \(t\ge s\) large and \(\alpha=1/4\),
\[
             \mathbb E [(1-Y_s/Y_t)Y_t^{-\alpha}]
                        \ \le\ C b_t(Y)/\log s .                     \tag{9}
\]
To see this put \(X=Y_s\le Y=Y_t,\ d=1-X/Y,\ D=\log(Y/X)\).
Use indices for successive updates driven by the same \(Z_{i+1}\) and start in the joint stationary law.
Both updates at parameter \(s\) lie between \((1+ZX)/(1+(1+ZX)/s)\) and \(1+ZX\).
Consequently
\[
       D_{i+1}\le D_i-\frac{d_i}{1+Z_{i+1}Y_i}
                                  +\frac{1+Z_{i+1}Y_i}{s}.           \tag{10}
\]
Indeed the decrease for the two affine updates is
\(\log((1+ZX)/(X/Y+ZX))\ge d/(1+ZX)\).

First bound \(\mathbb E[d\,\mathbf1_{\{Y\le K\}}]\).
We use a finite count with weights
\[
          w_i=d_i\mathbf1_{\{Y_i\le K,\ Z_{i+1}\le4\}} .
\]
When \(w_i>0\), \(Y_{i+1}\le K'=1+4K\).
Let \(N\) be large.
For \(1\le j\le N+1\), let \(E_{i,j}\) require the partial sums of \(\log Z\) from \(i+2\) up to \(i+j\) to have absolute value at most \(B\sqrt N\), with \(B\) a large fixed constant.
The empty condition always holds.
Starting at \(i+1\) with \(Y_{i+1}\le K'\), we have
\[
   \mathbb E\left[\sum_{j=1}^N \mathbf1_{E_{i,j}}Y_{i+j}^{-\alpha}
                      \ \middle|\ \text{history through }i+1\right]
                                     \ge c\sqrt N.                    \tag{11}
\]

Here are the details.
The sum \(S\) of the \(N\) future log increments has second moment \(N\sigma^2\), \(\sigma^2>0\), and fourth moment \(O(N^2)\) by independence and centering.
Thus \(\mathbb E S_-=\mathbb E|S|/2\gtrsim\sqrt N\) by Hölder.
The chance of an exit from the indicated interval is at most \(\sigma^2/B^2\), by splitting at the first exit and using that the conditional second moment of the final sum dominates the squared partial sum there.
Cauchy–Schwarz then gives \(\mathbb E[S_-\mathbf1_{E_{i,N+1}}]\gtrsim\sqrt N\) for \(B\) large.
Taking logs of \(Y_{k+1}\le 1+Z_{k+1}Y_k\) and using \(Y_{i+N+1}\ge1/2\) gives
\[
   \sum_{j=1}^N\log(1+1/(Z_{i+j+1}Y_{i+j}))
                                       \ge S_- -\log(2K').
\]
Multiply by \(\mathbf1_{E_{i,N+1}}\) and enlarge each indicator on the left to \(\mathbf1_{E_{i,j}}\).
The next \(Z\) is now independent of the prefix and \(\log(1+u)\le C_\alpha u^\alpha\).
This gives (11).

Choose \(N=\lfloor(\log s/(8B))^2\rfloor\).
For a common final site \(n\ge N\),
\[
                \sum_{j=1}^N w_{n-j}\mathbf1_{E_{n-j,j}}\le C_K .     \tag{12}
\]
If there is a positive term, take the earliest of its starting sites \(i=n-j\).
Then \(D_i\le\log(2K)\).
From \(i+1\) through \(n\), iterating the affine upper bounds gives
\(1+Z_{k+1}Y_k\le(K'+N)e^{2B\sqrt N}\) for \(i+1\le k<n\), since each consecutive product of the multipliers uses a difference of two partial sums.
For the initial step the bound is \(K'\).
Thus all positive errors in (10) together are bounded by \(N(K'+N)e^{2B\sqrt N}/s=O(1)\).
Every weight in (12) contributes a decrease of at least its value divided by \(1+4K\), proving (12) since \(D_n\ge0\).
Multiply (12) by \(Y_n^{-\alpha}\) and take expectations.
Stationarity identifies the left expectation with \(\mathbb E[w_0\sum_{j=1}^N\mathbf1_{E_{0,j}}Y_j^{-\alpha}]\).
By (11), independence of \(Z_1\) from the starting values, and (8),
\[
                  \mathbb E[d\,\mathbf1_{\{Y\le K\}}]
                            \lesssim b_t(Y)/\sqrt N.                 \tag{13}
\]

To pass to (9), consider the conditional expectation of the next \(dY^{-\alpha}\) when \(K<Y\le\sqrt t\).
It can only decrease if \(X\) is updated with the larger parameter \(t\).
For this simultaneous update with parameter \(t\), the next \(d\) equals
\[
 d\frac{ZY}{(1+ZY)(1+(1+ZX)/t)}
 \quad\text{or}\quad
 d\frac{ZY}{(1+(1+1/t)ZY)(1+ZX/t)}
\]
for the left or right recursion respectively.
The next negative power is at least \(Y^{-\alpha}(Z+1/Y)^{-\alpha}\).
Restrict \(Z\) to a compact interval in \((0,\infty)\) on which the integral of \(Z^{-\alpha}\) against its law exceeds one.
On this interval the factors multiplying \(d\) tend uniformly to one as \(K,t\) increase in the indicated range.
Enlarging the fixed \(K\) in all estimates if necessary, the conditional expectation is therefore at least \((1+\eta)dY^{-\alpha}\) for some \(\eta>0\).
By stationarity the entire expectation is bounded by a constant times the contributions of \(Y\le K\) and \(Y>\sqrt t\).
The first is covered by (13) and the latter is at most \(t^{-\alpha/2}\), absorbed in (9) by (1) and (8).
This proves (9).

### Replacing a scale inside the signed tests

For \(F_t\) use \(A=A_t,L=L_t\), and for \(J_t\) use \(A=A'_t,L=L_t\), with the corresponding earlier values in each case.
Both moduli are at most
\[
                         C(AL)^{-1/4}z_0^{-1/4}.                     \tag{14}
\]
For \(J_t\) use \(\sqrt{z_1}/(A+(1+Lz_0)z_1)\le1/(2\sqrt{A(1+Lz_0)})\).
The differences from the corresponding earlier entries at \(s\) are at most
\[
       C\left(d_A+d_L+\min\{1,(1+L)/s\}\right),                     \tag{15}
\]
where \(d_A,d_L\) are the respective relative differences \(1-Y_s/Y_t\).
Indeed the change of each denominator in (7) divided by the later denominator is bounded by \(C(d_A+d_L+(1+L)/s)\), by expanding the terms and using the lower bound \(A\) there.
Multiply by the modulus of the earlier entry and use the bound one on both entries.
The expectation of (14) is \(O(p_t)\), and the expectation of the product of (14) and (15) is \(O(p_t/\log s)\).
For the first two terms of (15) this follows by (8), (9) and independence.
For the last use \(L^{-1/4}\min\{1,(1+L)/s\}\le C s^{-1/8}L^{-1/8}\) and (8).

At shift zero we sum over all lamps except \(x_0\), fixing its exponent.
At shift one we sum over all lamps except \(x_{-1}\) and \(x_0\), fixing both exponents or just that of \(x_{-1}\).
Also use the tests obtained by inversion \(g\mapsto g^{-1}\), which transposes both real matrices.
In each test the sums pair coefficients of products by the usual Fourier inner product in the remaining lamps, taking the specified Fourier coefficients first.
More explicitly, for two real coefficient arrays the sum of their pointwise products on the specified slice is the integral of one partial Fourier transform times the conjugate of the other.
For the entries (5) these partial transforms are obtained from \(F_t\) or \(J_t\) by multiplying by endpoint characters and extracting the fixed exponents.
The bounds (14) and (15) still give the stated product estimate for such pairings, since (15) is independent of the endpoint variables being integrated out and (14) is integrable in them.

In forming these tests we may replace both matrices by their completions in \(W\).
An error in the later matrix costs \(O(\|B_\nu\|/\sqrt t)\) by Cauchy–Schwarz.
An error in the earlier matrix has fiber entries bounded by \(C/\sqrt{s_\nu}\), since it consists of translates of entries of \((\sum_i u_i)Q_{s_\nu}\) and its adjoint, with the same operator norm estimate in every fiber.
This bound persists upon taking Fourier coefficients at the fixed lamps.
Paired with (14) it costs \(O(\|B_\nu\|p_t/\sqrt{s_\nu})\).
Thus in **each** of the signed tests, \(h\) can be replaced by \(P(\widetilde M_t)\) at cost
\[
                         O\left(\frac{p_t}{\log s}\sum_\nu\|B_\nu\|\right).   \tag{16}
\]
At equal scales use just the single-scale \(\ell^2\) estimates above.

### Detection of the polynomial

We show that the maximum of the absolute signed tests just described on \(P(\widetilde M_t)\), using only finitely many of the fixed exponents, is at least \(c p_t\|P\|\).
Equivalently it suffices to exclude a sequence \(t\to\infty\) of unit polynomials for which each of these tests is \(o(p_t)\).
Indeed otherwise we could use successively longer finite initial lists and ratios tending to zero.
Pass to a convergent subsequence of polynomials.
The \(\ell^2\) entry estimates bound each test by \(C p_t\) times the polynomial norm, so the limiting unit polynomial \(P\) still has all tests \(o(p_t)\).
Use the four coordinates in (5).

At shift zero the coefficients of \(F_t\) in \(\xi_0\) are
\[
        f_k=D r^{|k|},\qquad D=(A_t(A_t+4L_t))^{-1/2},\qquad
                  r+r^{-1}=2+A_t/L_t,\quad 0<r<1 ,
\]
by summing two geometric series.
Thus at \(k\ge1\) the test is
\[
                 \mathbb E[D^2r^{2(k-1)} P(r,1,r^2,r)].
\]
If \(P(r,1,r^2,r)\) is a nonzero polynomial in \(r\), multiply it by a polynomial in \(r^2\) so the product has constant sign on \([0,1]\).
One can use the factors \(r^2-r_0^2\) for the sign changes \(r_0\) in \((0,1)\).
This gives a fixed finite linear combination of the tests.
Its absolute value is at least a constant times \(p_t\).
Indeed restrict \(A_t\) and the left value just before the last update of \(L_t\) to \([1/2,K]\).
By (8) and independence this event has probability comparable to \(p_t\).
The fresh \(z_{-1}\) on \([1,2]\) varies \(L_t\), hence \(r\), continuously and strictly monotonically, and \(D\) stays positive.
The conditional integral of the absolute product with \(D^2\) on this interval is bounded below by compactness, including \(1/t=0\), since the lamp law charges every open subinterval and the polynomial has finitely many zeros.
This contradicts the small tests.

It follows by equating the five coefficients that on \(a=d\) the polynomial is a multiple of \(a^2-bc\).
At \(k=0\) the test of that multiple is its coefficient times \(\mathbb E[D^2(1-r^2)]\), bounded away from zero in units of \(p_t\) by (8).
Consequently
\[
                P=(a-d)(\alpha a+\beta b+\gamma c+\delta d).
\]

At shift one let \(j,k\) be the exponents at \(x_{-1},x_0\).
Write \(f_j\) for the coefficient of \(J_t\) in \(\xi_1\) with the other variables still present.
The denominator in (7) is even in this angle.
Hence \(f_j=-f_{1-j}\).
The values \(f_j\) are real and \(f_0>0\), by integrating \(1-\Re\xi_1\) over the positive denominator.
The function \(f_0\) is even in the angle of \(\xi_0\).
Its coefficients \(a_0,a_1\) at zero and one satisfy \(a_0\pm a_1>0\), by integrating against \(1\pm\Re\xi_0\).
Both are bounded below in the sense \(a_0\pm a_1\ge c_K\) when \(L_t,A'_t\le K\), by (7).

The four entries at \(j,k\) use the exponents \((j,k),(j,k-1),(j+1,k),(j+1,k-1)\) since \(x_0 U=U x_{-1}\).
For \(j=0\), \(k=0,1\), this gives \((a,b,-a,-b)\) with \((a,b)=(a_0,a_1),(a_1,a_0)\), respectively, before integrating in the remaining lamps.
The sum of the two tests is
\[
             (\alpha-\gamma+\beta-\delta)\mathbb E[(a_0+a_1)^2],
\]
and their difference is
\[
             (\alpha-\gamma-\beta+\delta)\mathbb E[a_0^2-a_1^2].
\]
Both expectation factors are at least \(c p_t\) by (8).
Thus \(\alpha=\gamma,\ \beta=\delta\).
The transposed tests give \(\alpha=\beta,\ \gamma=\delta\).

For the remaining polynomial \((a-d)(a+b+c+d)\), take \(j=1\) and sum over all \(k\).
By the Fourier pairing in \(\xi_0\) the answer is
\[
                 \mathbb E[(1+\Re\xi_0)(f_1^2-f_2^2)] .
\]
Indeed the two entries with exponent \(k-1\) introduce a common unit character into the two Fourier transforms, and the real cross terms cancel.
The reciprocal denominator of \(J_t\) in \(\xi_1\) has coefficients \(D' (r')^{|j|}\) with \(D'>0,\ 0<r'<1\), by the same geometric series as at shift zero.
Hence \(f_1=-D'(1-r')\) and \(f_2=r'f_1\).
The expression is nonnegative and its expectation is at least \(c p_t\) by restricting \(L_t,A'_t\le K,\ \Re\xi_0\ge0\), using compactness as before.
This excludes the last nonzero multiple and proves detection.
Each signed test is bounded in absolute value by the sum of the absolute values on the indicated shifts.
Combining with (16) gives (2).

To obtain (3), take the difference between the bilinear forms on the first and second rows.
The two signs in each product cancel, and on \(W\) we may prescribe the first row to be any zero-sum row and the second to be zero.
Thus the diagonal restriction is nonzero as required.

### Signed total of the minor

In the fiber the diagonal of \((u_2-u_2^*)/(2i)\) has entries \(\Im\xi_j\).
The trace identity in (4) consequently gives
\[
           \sum_g d_t(g)
             =2\,\mathbb E\sum_{j\in\mathbb Z}
                     \Im\xi_0\,\Im\xi_j\, |(Q_t)_{j0}|^2
             =2\,\mathbb E[(\Im\xi_0)^2 F_t^2] .                     \tag{17}
\]
Indeed the absolute squares of the fiber entries depend only on the \(z_i\).
This follows by changing the phase of each successive basis vector starting from zero in both directions so all off-diagonal entries of the inverse are real with prescribed sign.
The sum of absolute values inside the expectation is at most \((Q_t^2)_{00}\), with expectation at most \(p_t\).
For \(j\ne0\) conjugating \(\xi_j\) changes the sign, proving the second equality.
Restrict to \(L_t,A_t\le K\) and \(|\Im\xi_0|\ge1/2\) in (17) to obtain the lower bound by (8).
This proves (4).

### Scope of the search

The starting point was the single product in C2867 and the half-line argument in C2548.
I searched the local mathematics and source materials for critical affine recursions, then used the public repository discovery check of 1 January 2027 UTC and searched for two-parameter Green function products for random hopping models and coupled critical affine recursions.
I found no estimate there for these signed lamp coefficient sums.
The finite weighted count above uses only the actual updates in (6) and does not invoke a recurrence theorem for an unbounded affine process.

## Current assessment

[Selected decision](#decision-reviewed-wreath-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T08:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Signed tests on three shifts for products at several earlier scales and one later scale, their variation, the signed total of an alternating minor and the general identity. |
| argument | [Argument](#argument) | Half-line updates, weighted visits for two parameters, replacement in the Fourier pairings, detection of the quadratic polynomial and the signed trace calculation. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Injectivity and logarithmic determinant at drift zero. |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | The trace asymptotic from (4). |
| dependency | [C2548](Yin_C_A2548_v1.md#decision-reviewed-wreath-separation) | The wreath Fourier convention and energy (6). |
| support | [C2867](Yin_C_A2867_v1.md#decision-reviewed-mixed-differences) | The single-product obstruction and the remaining question about simultaneous cancellation. |

### Decision reviewed-wreath-products

| Field | Value |
| --- | --- |
| date | 2027-01-01T08:34 |
| status | proved |
| reason | The review checks the uniform comparison of the two half-lines, the signed tests on three shifts and the general identity for the minor. The later trace is forced when the combined quadratic polynomial is nonzero. Cancellation at different scales with zero polynomial remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Signed tests on three shifts for products at several earlier scales and one later scale, their variation, the signed total of an alternating minor and the general identity. |
| argument | [Argument](#argument) | Half-line updates, weighted visits for two parameters, replacement in the Fourier pairings, detection of the quadratic polynomial and the signed trace calculation. |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | Injectivity and logarithmic determinant at drift zero. |
| dependency | [C2170 v2](Yin_C_A2170_v2.md#decision-reviewed-markov-wreath-profiles) | The trace asymptotic from (4). |
| dependency | [C2548](Yin_C_A2548_v1.md#decision-reviewed-wreath-separation) | The wreath Fourier convention and energy (6). |
| support | [C2867](Yin_C_A2867_v1.md#decision-reviewed-mixed-differences) | The single-product obstruction and the remaining question about simultaneous cancellation. |
| review | [R2884](../audits/reviews/Yin_R_A2884_v1.md#finding) | Independent review of the entire statement and argument, including scale uniformity, the signed test norms, the four upstream applications and the limits of the example. |
