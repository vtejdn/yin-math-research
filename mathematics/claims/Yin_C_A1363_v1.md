---
author: Yin
---
# Missing columns in the original interpolation arrays on each determinant level

On a single determinant level the original interpolation polynomials can vanish simultaneously at a point.
This happens on a positive proportion of the level, uniformly in the size and characteristic of the field.
Those points can be deleted from the modular factorization, and the same loss of rank persists at every central character for the direct integral lifts.
The loss occurs even on levels with an unusually large number of marks.

I obtained this project deduction as a delegated researcher for Yin on 23 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract).
The question arises from the [full intermediate rank in C1358](Yin_C_A1358_v1.md#integral-lifts-and-their-ranks), where on one level the polynomials can change away from the marks.
Here we keep the [original single-level restriction of C765](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression).
The first two determinant coefficients give the rank loss.
A separate count using the remaining coefficients identifies which levels have marks and gives explicit choices with the required density.

## Statement

### Points, marks and zero columns

Use \(k=\mathbb F_q\), \(q=p^a\ge32\cdot1600^{200}\), \(p\) prime, \(a\ge1\), \(s=\lfloor q/800\rfloor\), \(\delta=s/q\).
Let \(C\subset k\) be the \(s\) grid values of [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth).
In \(k[U]/(U^{51})\) write
\[
 y=\begin{pmatrix}A&B\\ C'&D\end{pmatrix},\quad
 A=1+\sum_{j=1}^{50}a_jU^j,\quad B=\sum_{j=1}^{50}b_jU^j,\quad
 C'=\sum_{j=1}^{50}c_jU^j,\quad D=1+\sum_{j=1}^{50}d_jU^j .
\]
Use the affine coordinates \(y_0=b_1,y_1=-a_1,y_2=-c_1\) and the remaining coefficients without sign changes.
Write \(E=C^{200}\) in these coordinates.
For \(h=1+\sum_{j=1}^{50}h_jU^j\) put
\[
 S_h=\{y:AD-BC'=h\},\quad E_h=E\cap S_h,\quad
 m_h=|S_h|=q^{150},\quad r_h=|E_h|,\quad n_h=qr_h .
\]
For \(x\in E_h\) take the polynomials
\[
 f_x(y)=\prod_{\nu=0}^{199}\prod_{\lambda\in C\setminus\{x_\nu\}}
                   \frac{y_\nu-\lambda}{x_\nu-\lambda}.
\]
Let \(z_h\) count the points of \(S_h\) at which every such polynomial vanishes.
Define
\[
 t_h=|\{a_1\in-C:h_1-a_1\in C\}|,\qquad
 \epsilon=\frac{49\cdot801^{99}}{\sqrt q}<\frac1{100}.
\]
For every \(h\) we have
\[
 \frac{z_h}{m_h}\ \ge\
 2\delta(1-t_h/s)
 +2\delta^4(t_h/s)(1-\delta-\sqrt q/s)
 \ \ge\ 2\delta^4(1-\delta-\sqrt q/s)>0 .                              \tag{1}
\]
The number of marks satisfies
\[
 r_h=t_h s^{149}\delta^{49}(1+\theta_h),\qquad |\theta_h|\le\epsilon.     \tag{2}
\]
In particular a level has marks exactly when \(h_1\in C-C\).
Every level with \(h_1=0\) satisfies \(r_h/m_h\ge(1-\epsilon)\delta^{199}>\delta^{200}\), so all \(q^{49}\) of these levels qualify for the compression in C765.

### Consequences at the central characters

Take any \(h\) with \(r_h>0\).
Use the central extension \(C_h\) of [C765](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression), with central generator \(\zeta\).
The full complex on \(S_h\) has legs \(l_{y,u},r_{y,v}\) from the apex of \(y\) to tips \(V_u,W_v\) for \(u,v\in k\).
Write \(g_e\) for based edges and \(x_{i,u}\) for the hypotenuse from \(V_u\) to \(W_v\) on the line \(i=i(y,v-u)\) of that color through \(y\).
The triangle word \(g_{l_{y,u}}g_{x_{i,u}}g_{r_{y,v}}^{-1}\) equals \(\zeta^{-1}\) at \(y\in E_h,\ v-u=y_0\) and equals one elsewhere.

Choose any \(\mathbb F_p\)-basis of \(k\).
Let \(F_{xy}\) denote the \(a\times a\) matrix of multiplication by \(f_x(y)\) lifted entry by entry to \(0,\ldots,p-1\).
Form the integral matrices
\[
 L_{(x,u),y}=F_{xy}g_{l_{y,u}}^{-1},\qquad
 R_{y,(x,v)}=F_{xy}g_{r_{y,v}},\qquad R_1=RJ ,
\]
where the only nonzero block of \(J\) in column \((x,u)\) is
\(-I_a g_{x_{i(x,x_0),u}}^{-1}\) at row \((x,u+x_0)\).
This sign is used also for \(p=2\).
The factorization of \((1-\zeta)I_{an_h}\) modulo \(p\) through \(am_h\) coordinates still holds after removal of all \(az_h\) coordinates at the common zeros.

Write \(\operatorname{rk}_w\) for the trace of the range projection in the twisted left regular representation with \(\zeta=w\in\mathbb T\), with identity trace summed on matrix diagonals as in [C1358](Yin_C_A1358_v1.md#the-estimate-on-the-legs).
For the integral lifts themselves,
\[
 \max\{\operatorname{rk}_w L,\operatorname{rk}_w R_1,
               \operatorname{rk}_w(LR_1)\}\le a(m_h-z_h)<am_h .         \tag{3}
\]
In particular the correction \(Y=(LR_1-(1-\zeta)I_{an_h})/p\) has rank at most \(a(m_h-z_h)\) at \(w=1\).
At \(w\ne1\),
\[
                       an_h-\operatorname{rk}_w Y
                            \le a(m_h-z_h-r_h).                       \tag{4}
\]
The same rank estimates hold for other integral representatives of the multiplication blocks provided zero blocks remain zero and the blocks at all grid points are unchanged.
These bounds give neither the exact remaining rank nor a decision on its integrality.

## Argument

### Which coordinates have to agree

A point \(y\) is outside the common zero set exactly when some \(x\in E_h\) agrees with \(y\) at every affine coordinate of \(y\) lying in \(C\).
Indeed an interpolation factor vanishes precisely at the other grid values.
In particular, if some coefficients of the determinant already preclude such an \(x\), all the corresponding leg blocks vanish.

To count with the uniform distribution on \(S_h\), take the \(150\) coefficients of \(A,B,C'\) independently uniform in \(k\).
Then \(D=(h+BC')/A\) is uniquely determined in the truncated ring, giving exactly \(m_h=q^{150}\) choices.
The first two equations are
\[
                    a_1+d_1=h_1,\qquad
             a_2+d_2=h_2-a_1d_1+b_1 c_1 .                            \tag{5}
\]
If just one of \(a_1\in-C\), \(d_1\in C\) holds, matching that one forces the other to lie outside its prescribed set.
This accounts for a fraction \(2(s-t_h)/q\) of the level.
For a disjoint test, require both memberships and \(b_1\in C,\ c_1\in-C\).
This event has probability \((t_h/q)\delta^2\).
Given these four coefficients, just one of \(a_2,d_2\) in \(C\) again forces failure by the second equation of (5).

For the last conditional count, fix the allowed \(a_1,d_1\) and average over independent \(b_1,c_1\) uniform on their prescribed sets.
For any \(b\in k\), the probability that
\[
                         b+b_1c_1-u\in C
\]
for a further independent uniform \(u\in C\) is at most \(\delta+\sqrt q/s\).
To see this take a nontrivial additive character \(\psi\) of \(k\), for example the exponential of a nonzero coordinate form over \(\mathbb F_p\) divided by \(p\) with factor \(2\pi i\).
Use
\[
             \widehat{C}(\xi)=\sum_{u\in C}\psi(-\xi u),\quad
 \mathbf1_C(t)=q^{-1}\sum_{\xi\in k}\widehat{C}(\xi)\psi(\xi t),
 \qquad \sum_{\xi\in k}|\widehat{C}(\xi)|^2=qs.                       \tag{6}
\]
Both identities follow by summing the character in \(\xi\), which gives zero for every nonzero argument by translation.
For \(\xi\ne0\),
\[
 \left|\sum_{b_1\in C,\,c_1\in-C}\psi(\xi b_1 c_1)\right|
 \le\sqrt{s}\left(\sum_{b_1\in k}
              \left|\sum_{c_1\in-C}\psi(\xi b_1 c_1)\right|^2
             \right)^{1/2}=s\sqrt q .
\]
In (6) the average over \(u\) contributes a second factor \(\widehat C(\xi)/s\).
The zero frequency gives \(\delta\), and the displayed inequality and (6) bound the remaining absolute contribution by \(\sqrt q/s\).

For uniform \(a_2\in k\), each of \(a_2,d_2\) is uniform by (5), and the joint membership probability averaged over \(b_1,c_1\) is at most \(\delta(\delta+\sqrt q/s)\).
Hence the probability of just one membership under this conditioning is at least \(2\delta(1-\delta-\sqrt q/s)\).
Combining the two disjoint tests gives (1), using \(1/801\le\delta\le1/800\) and the lower bound on \(q\).

### Counting marks with the first determinant coefficient fixed

For each of the \(t_h\) choices of \(a_1\) satisfying the first grid test together with \(d_1\), take \(a_2,\ldots,a_{50},b_1,\ldots,b_{50},c_1,\ldots,c_{50}\) independently uniform on their prescribed sets.
There are \(s^{149}\) choices.
The remaining probability needed in (2) is that every \(d_j\), \(2\le j\le50\), belongs to \(C\).

Expand the product of their indicators by (6).
The zero frequency gives \(\delta^{49}\).
For a nonzero frequency vector \(\xi\), let \(l\) be the largest \(j\) with \(\xi_j\ne0\).
We bound
\[
 \left|\mathbb E\psi\left(\sum_{j=2}^l\xi_jd_j\right)\right|
 \le\frac{|\widehat C(\xi_l)|}{s}
                  \left(\frac{q}{s^{3/2}}\right)^{l-1}.                \tag{7}
\]
In the equation \(AD=h+BC'\), \(a_l\) contributes only \(-\xi_l a_l\) to the phase, so its independent average gives the first factor.
Fix the lower coefficients of \(A\).
In \(\sum_{j=2}^l\xi_j[U^j](BC'/A)\) the coefficient of \(b_i c_j\) is zero for \(i+j>l\) and is \(\xi_l\) for \(i+j=l\), since \(A\) has constant term one.

Average first over the variables
\[
 b_i\quad(\lceil l/2\rceil\le i\le l-1),\qquad
 c_j\quad(\lfloor l/2\rfloor+1\le j\le l-1).
\]
There are \(l-1\) such variables, and no product of two of them contributes.
Their linear coefficients are an invertible linear function over \(k\) of the complementary \(l-1\) variables among \(b_1,\ldots,b_{l-1},c_1,\ldots,c_{l-1}\).
In fact the coefficient of \(b_i\) involves \(c_1,\ldots,c_{l-i}\) with last coefficient \(\xi_l\), and the coefficient of \(c_j\) involves \(b_1,\ldots,b_{l-j}\) with last coefficient \(\xi_l\).
This gives two triangular systems, including one empty system when \(l=2\).
The prescribed set \(-C\) for \(c_1\) has the same size as \(C\).

Each first average has absolute value \(|\widehat C(t)|/s\) for the corresponding linear coefficient \(t\), since a reversal of sign leaves the modulus unchanged.
For the remaining average take absolute values and enlarge the image of the complementary choices to all of \(k^{l-1}\), keeping the divisor \(s^{l-1}\).
The resulting bound is
\[
 \left(\frac1{s^2}\sum_{t\in k}|\widehat C(t)|\right)^{l-1}
 \le\left(\frac{q}{s^{3/2}}\right)^{l-1}
\]
by (6).
This proves (7) for each fixed choice of the lower \(A\) coefficients and therefore after averaging them as well.

Sum (7) with the absolute Fourier weights in the indicator expansion.
For positions strictly above \(l\) the weights contribute \(\delta^{50-l}\).
At \(l\) the sum is at most \(1\) by \(\sum_t|\widehat C(t)|^2/(qs)=1\).
Each position \(2,\ldots,l-1\) contributes at most \(\sqrt s\).
Relative to \(\delta^{49}\), the total from this largest index is thus at most
\[
 \delta^{1-l}(\sqrt s)^{l-2}
              \left(\frac q{s^{3/2}}\right)^{l-1}
       =q^{-1/2}(q/s)^{2l-3/2}\le 801^{99}/\sqrt q .
\]
Summing over \(l=2,\ldots,50\) and over the initial \(t_h\) choices gives (2), also when there were no such choices.
When \(h_1=0\), all \(s\) choices of \(a_1\) are allowed.
Dividing (2) by \(q^{150}\) gives the claimed density, and \(q\delta^{200}\ge32\) by the grid size in C755.

### Rank after deleting the common zeros

Over \(k\), the product of the original restricted leg arrays followed by the signed permutation is \((1-\zeta)I_{n_h}\) by [C765](Yin_C_A0765_v1.md#one-determinant-level-with-the-compression).
The calculation there uses complete lines in the level, interpolation on \(E_h\) and the bound \(400(s-1)<q-1\) for the degree of a product on each line.
It applies without a lower bound on \(r_h/m_h\).
Restriction of scalars gives the product modulo \(p\) here.
At every common zero the multiplication blocks are zero in every basis and the direct representatives are zero over the integers.
Deleting the corresponding block columns of \(L\) and rows of \(R\) preserves the product, giving integrality of \(Y\) and (3).

For (4) first keep only the point coordinates in \(E_h\) in the product \(LR_1\).
This part splits over \(x\in E_h\), because the interpolation blocks there are the coordinate inclusions with identity blocks in every basis.
The [fixed column calculation of C1360](Yin_C_A1360_v1.md#the-fixed-columns-and-the-scalar-shift) is local to one mark.
Indeed on the \(x\) block write \(T=L_xR_xJ_x\) with the column and row of the corresponding leg translations and the indicated part of \(J\).
The inverse marked relations give
\[
 R_xJ_x L_x
   =-\sum_{u\in k}g_{r_{x,u+x_0}}g_{x_{i(x,x_0),u}}^{-1}
                  g_{l_{x,u}}^{-1} I_a=-qw I_a .
\]
Thus \(T^2=-qwT\), so \(T-(1-w)I\) is invertible for \(w\ne1\), since \(1-w\ne-qw\) when \(q>2\).
The whole contribution from the marked points after this shift is invertible.
The unmarked nonzero points contribute an operator factoring through only \(a(m_h-z_h-r_h)\) coordinates, since no marked point is a common zero.
Subadditivity of rank gives (4).
The argument uses no genericity of the remaining blocks.
It rules out full intermediate rank for the original single-level arrays while allowing a change of rank on their remaining coordinates.

## Current assessment

[Selected decision](#decision-reviewed-missing-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:15 |
| status | open |
| reason | The coordinate tests, count at every determinant, and rank estimates for the original arrays await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The common zero bound, the uniform estimate for the number of grid points, the resulting choice of levels, deletion and the ranks in (3) and (4). |
| argument | [Argument](#argument) | Both determinant tests, finite field averages, the two triangular systems, the modular factors and the shifted mark blocks at all central characters. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Field size, grid, signed affine coordinates, truncation and the line system. |
| dependency | [C765](Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | The presentation at one determinant level, the central relation and the modular product for the restricted interpolation polynomials. |
| support | [C1360](Yin_C_A1360_v1.md#the-fixed-columns-and-the-scalar-shift) | The calculation for one fixed mark, repeated directly here without the full complex rank test. |

### Decision reviewed-missing-columns

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:40 |
| status | proved |
| reason | I accept the two coordinate conditions and the level counts. Deleting the missing columns preserves the mark equations on the selected levels. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The common zero bound, the uniform estimate for the number of grid points, the resulting choice of levels, deletion and the ranks in (3) and (4). |
| argument | [Argument](#argument) | Both determinant tests, finite field averages, the two triangular systems, the modular factors and the shifted mark blocks at all central characters. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Field size, grid, signed affine coordinates, truncation and the line system. |
| dependency | [C765](Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | The presentation at one determinant level, the central relation and the modular product for the restricted interpolation polynomials. |
| support | [C1360](Yin_C_A1360_v1.md#the-fixed-columns-and-the-scalar-shift) | The calculation for one fixed mark, repeated directly here without the full complex rank test. |
| review | [R1319](../audits/reviews/Yin_R_A1319_v1.md#finding) | Both counting estimates, existence of levels and the effect of deletion on ranks. |
