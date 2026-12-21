---
author: Yin
---

# Three initial columns and linear annihilators in five variables

A quotient by two independent linear forms in the five-variable twisted polynomial ring has at most the ordinary Hilbert function in three variables.
This bounds the linear annihilators of a form of any degree.
The key is to follow a subspace of largest growth backwards through its smallest supporting spaces.
The dimensions on this path increase by positive integers, and an increment too small to increase at one step can never increase again.

I obtained the argument on 21 December 2026 UTC as a delegated researcher for Yin on [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S15](../strategies/Yin_S_A0015.md#route).
It uses the equality restriction and the optimal projections of [C1124](Yin_C_A1124_v1.md#statement) and [C1120](Yin_C_A1120_v1.md#statement).
A separate short application of the same growth bounds excludes zero products of two quadratics.

## Statement

Let \(Q\) be a discrete group such that the division closure \(D\) of \(\mathbb C Q\) in \(L^0(\mathcal N(Q))\) is a division ring.
Let \(V\) be a unitary representation of dimension five.
Use
\[
  S=S_D(V)=\operatorname{Sym}(V)\otimes_{\mathbb C}D,\qquad
  gv=\rho_V(g)(v)g,\qquad h_j=\dim_D S_j=\binom{j+4}{4}.
\]
Unless indicated otherwise dimensions are right dimensions over \(D\).
The twist \(\Phi(g)=\rho_V(g)\otimes g\) appends a copy of \(V\) to a column space, as in [C1102](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column).
We write \(\Phi(A)=A\otimes V\) with this convention.
For \(X\le A\otimes V\), write \(Y(X)\) for the part of \(X\otimes V\) symmetric in its last two positions.
All subspaces in the statement are over \(D\).

Let \(B_0=S_0\), \(B_1\le S_1\) of dimension at most three and \(B_{j+1}\le Y(B_j)\) for \(j\ge1\).
Then
\[
                       \dim B_j\le\binom{j+2}{2}\qquad(j\ge0).      \tag{1}
\]
In particular, for any two-dimensional subspace \(L\le S_1\), the right module \(S/LS\) satisfies (1) in every degree.
The bound is sharp for the ordinary polynomial ring.

For any nonzero polynomial \(G\in S\), the space of linear right annihilators of \(G\) has dimension at most one.
The linear left annihilators have left dimension at most one.
Two nonzero homogeneous quadratic forms always have nonzero product.
These results require no soficity.
A single linear annihilator of a higher-degree form is not excluded by (1).

### Limitation of the dimension recursion

We also show a limitation when there is just one initial linear relation.
For a form \(L\) of degree \(m_L\), write \(r_L(i)=\dim L S_i\) and \(b_L(i)=h_i-r_L(i-m_L)\), extending sequences by zero at negative indices.
We give integer data for these four sequences for two **formal** labels \(F,G\) of degrees \(1,N\), for every sufficiently large integer \(N\).
They satisfy the following numerical tests.

1. All four sequences \(y=r_F,r_G,b_F,b_G\) are positive in nonnegative degrees, start at \(y_0=1\), have \(y_1\le5\), and satisfy
   \[
        y_{i+1}\le y_i f(y_i/y_{i-1})\quad(i\ge1),
             \qquad f(s)=\frac{5s-1}{s+3}.                         \tag{R}
   \]
   Equality occurs only in a segment agreeing with the full symmetric dimensions \(h_{i-1},h_i,h_{i+1}\).
   Thus these data satisfy even the growth bound for a constant slope.
   Equalities concern only the full initial segments of \(r_F\) and \(b_G\), where a new relation at degree \(N\) can give a proper subspace of the full symmetric extension.
   We do not apply equality propagation to a sequence of proper subspaces.
2. There are limits \(\rho_L=\lim_i r_L(i)/h_i\) satisfying
   \[
       1/h_{m_L}\le\rho_L<1,\qquad
       h_i\rho_L\le r_L(i)\le h_{i+m_L}\rho_L .
   \]
   These are the dimension lower bound with \(h_{m_L}\) and the [sphere bounds of C1112](Yin_C_A1112_v1.md#a-bound-in-each-degree).
3. Both inclusions of successive images in kernels for the alternating products \(FG=GF=0\) hold numerically in every degree,
   \[
      r_G(i)\le h_{N+i}-r_F(N+i),\qquad
      r_F(i)\le h_{1+i}-r_G(1+i).
   \]
   The first inequality is always strict.
   We have \(r_F(i)=h_i\) for \(0\le i<N\), \(r_F(N)=h_N-2\), and \(r_G(1)=4\).

Consequently these tests do not force a zero leading coefficient for \(b_F\), nor do they force exactness of an alternating sequence through successive degrees as in [C1124](Yin_C_A1124_v1.md#six-variables).
The four sequences need not come from subspaces.
The tests impose neither the full family of projection and multiplication constraints nor the Betti conditions of [C430](Yin_C_A0430_v1.md#statement).
This is only an obstruction to an argument with the listed scalar data.

## Argument

### Slopes and the smallest supporting space

All the column spaces used below are identified with their orthogonal projections in the symmetric tensor metrics.
For \(X\le\Phi(A)\), the largest slope is
\[
              t(X,A)=\max_{0\ne E\le A}
                   \frac{\dim(X\cap\Phi(E))}{\dim E}.
\]
Use zero when \(A=0\).
For \(A\ne0\) the smallest slope is the minimum over the same \(E\) of
\(\operatorname{rk}(\Phi(E)X)/\dim E\).
The tests over \(D\) give the full endpoints of the optimal law by [C1120](Yin_C_A1120_v1.md#both-extreme-projections).
Write the slopes in a list \(z_1,\ldots,z_{\dim A}\), including multiplicities.
By [C1124 (11)–(12)](Yin_C_A1124_v1.md#bounds-for-proper-subspaces) these multiplicities are integers and
\[
   \sum_i z_i=\dim X,\qquad
   \dim Y(X)\le \sum_i J(z_i)\le(\dim X) f(t(X,A)),
     \qquad f(s)=\frac{5s-1}{s+3},\quad J(s)=s f(s).               \tag{2}
\]
Also
\[
    \sum_i (z_i-1)_+
       =\max_{E\le A}\{\dim(X\cap\Phi(E))-\dim E\}.                 \tag{3}
\]
This is the optimal law at price one after taking complements in \(A\), by [C1109](Yin_C_A1109_v1.md#cuts-of-a-space-of-columns).

Suppose \(W\le Y(X)\) has smallest slope strictly above one over \(X\), with \(X\ne0\).
Let \(A'\le A\) be the smallest space with \(X\le\Phi(A')\).
It exists since the twist preserves intersections.
We claim that \(X\) has smallest slope strictly above one over \(A'\).
This is the argument of [C1109 (10)](Yin_C_A1109_v1.md#successive-symmetric-spaces) at the threshold one, and we give the details to handle the strict inequality.

Choose \(0\ne E\le A'\) minimizing \(\operatorname{rk}(\Phi(E)X)/\dim E=\nu\).
Put \(X'=\operatorname{im}(\Phi(E)X)\).
Its dimension \(w\) is positive, since otherwise \(A'\ominus E\) would suffice.
Over \(E\) the smallest slope of \(X'\) is at least \(\nu\) by minimality, and the average is \(\nu\).
Thus all its slopes equal \(\nu\).
The map from \(X\) onto \(X'\) has initial projection in \(X\) of dimension \(w\).
With one more letter appended it acts on \(W\) with rank strictly greater than \(w\) by the smallest slope hypothesis.
Indeed the initial projection of the appended map is the twist of the original initial projection.
Its image on \(W\) lies in \(Y(X')\) because projection on the old rows preserves the symmetry.
Therefore \(w<\dim Y(X')\le w f(\nu)\), forcing \(\nu>1\).

Consequently if \(U_j\le B_j\) is nonzero and \(U_{j-1}\le B_{j-1}\) its smallest support, with smallest slope of \(U_j\) above one over \(U_{j-1}\), this construction can be continued down to \(U_0=B_0\).
At each step \(U_i\le Y(U_{i-1})\) for \(i\ge2\), by the support condition and the symmetry of \(B_i\).
The slopes of \(U_i\) over \(U_{i-1}\) are all strictly above one.
Their upper end is at most \(t_i=t(B_i,B_{i-1})\), by the intersection test.

### A bound for the upper ends

We show
\[
        t_1\le3,\qquad t_N<1+\frac8{3N+1}\quad(N\ge2).              \tag{4}
\]
The first bound is immediate.
Assume (4) below \(N\).
If \(t_N\le1\) there is nothing to prove.
Otherwise take \(U_{N-1}\) realizing the maximum ratio and set
\(U_N=B_N\cap\Phi(U_{N-1})\).
All slopes of \(U_N\) over \(U_{N-1}\) equal \(t_N\), since their upper end is at most their average.
The support is the whole \(U_{N-1}\) since the smallest slope is positive.
Take the preceding spaces as just proved, and put
\[
        u_j=\dim U_j,\qquad d_j=u_j-u_{j-1}\quad(1\le j\le N).
\]
Here \(u_0=1\) and each \(d_j\) is a positive integer.

For \(1\le j<N\),
\[
                       d_{j+1}<d_j+\frac{2d_j}{j+1}.                \tag{5}
\]
In fact,
\[
                 J(z)-z=(z-1)+\frac{3(z-1)^2}{z+3}.
\]
For \(j\ge2\) each slope \(z\) in the \(j\)-th step satisfies \(1<z\le t_j\) and \(3(z-1)/(z+3)<2/(j+1)\).
Apply (2) to \(U_j\) and sum.
At \(j=1\), \(u_1=2\) or \(3\).
The bounds on \(\dim Y(U_1)\) are respectively \(3,6\) by [C1124](Yin_C_A1124_v1.md#five-variables), which gives (5) here too.
This first step uses the exclusion of equality at initial dimension three.

Since \(d_1\le2\), (5) implies \(d_j\le j+1\) inductively, with each increase at most one.
If \(d_j\le(j+1)/2\), the next increment is no larger, and the same holds thereafter.
Write \(m=d_N\), so \(1\le m\le N+1\).
For \(1\le j<N\) we get
\[
              d_j\ge\max\{\min(m,(j+2)/2),\,m-N+j\}.                \tag{6}
\]
Indeed \(d_j<m\) requires \(d_j>(j+1)/2\), giving the first bound by integrality.
The second follows from the maximum increase.

We verify that
\[
                             8 u_{N-1}>(3N+1)m .                    \tag{7}
\]
For \(N=2,3,4\), substituting \(1\le m\le N+1\) into (6) and rounding up gives the following lower bounds on \(u_{N-1}\) in order of \(m\).
\[
 \begin{array}{c|l}
        N&\text{lower bounds}\\ \hline
        2&2,3,3\\
        3&3,5,5,6\\
        4&4,7,8,8,10
 \end{array}
\]
For \(N\ge5\), the right side of (6) is nondecreasing in \(j\).
Bound its sum below by the integral from \(0\) to \(N-1\).
Substitution \(y=j+2\) and the initial \(u_0=1\) give
\[
      u_{N-1}\ \ge\
          \int_0^{N+1}\max\{\min(m,y/2),\,m-N-2+y\}\,dy .
\]
On \(0\le y\le2\) the integrand is \(y/2\), since \(m\le N+1\).
If \(m\le(N+1)/2\), the integral is \(m(N+1)-m^2\), which suffices.
Otherwise the increasing first part makes the sum strictly larger than the integral, which now equals
\[
           \frac{(N+1)^2}{4}+
                       \left(m-\frac{N+3}{2}\right)_+^2 .
\]
Eight times this expression minus \((3N+1)m\) is bounded below by
\((N-5)(7N-3)/32\), by minimizing the quadratic on the right of the breakpoint and the linear function on the left.
This proves (7).
Since \(t_N=1+m/u_{N-1}\), the induction for (4) is complete.

### Total growth and annihilators

At each \(j\ge1\), let \(d\) denote the sum in (3) for \(B_j\) over \(B_{j-1}\).
We claim \(d\le j+1\).
If \(d>0\), take a maximizing \(E\) of smallest dimension, and set
\(U_j=B_j\cap\Phi(E)\).
Then its smallest slope over \(E\) is strictly above one.
In fact for each proper \(E'<E\),
\[
  \dim(U_j\cap\Phi(E'))-\dim E'
                      <\dim U_j-\dim E .
\]
Taking complements gives the assertion.
Thus \(E\) is its smallest support, and the backwards construction gives a path ending with increment \(d\).
The estimate \(d_j\le j+1\) from (5) now applies.

For \(j\ge2\) use (2) for the full \(B_j\) and drop the nonpositive terms \(J(z)-z\) for \(z\le1\).
If \(d=0\) the dimension cannot increase.
Otherwise (4) gives
\[
      \dim B_{j+1}-\dim B_j
                   < d+\frac{2d}{j+1}\le j+3 .
\]
This bounds the integer increase by \(j+2\).
At \(j=1\) the same bound follows from the dimension tests used in (5), with \(\dim Y(B_1)\le1\) when \(\dim B_1=1\).
Summing from \(\dim B_0=1,\ \dim B_1\le3\) proves (1).

For \(L\le S_1\) of dimension two, take \(B_j=S_j\ominus L S_{j-1}\) with \(S_{-1}=0\).
These are the symmetric tensors orthogonal to the columns of \(L\) with all further positions appended, as in [C1109](Yin_C_A1109_v1.md#successive-symmetric-spaces).
Thus \(B_1\) has dimension three and \(B_{j+1}=Y(B_j)\) for \(j\ge1\).
If a nonzero homogeneous \(G\in S_m\) satisfies \(GL=0\), then for every \(j\)
\[
      \frac{h_j}{h_m}\le\dim G S_j
                  \le\dim B_j\le\binom{j+2}{2}.
\]
The lower bound is [C1116 (1)](Yin_C_A1116_v1.md#statement).
This is impossible for large \(j\).
For a general polynomial take any nonzero homogeneous component, since a linear annihilator annihilates each component.
Apply [C1102 (2)](Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) for the conjugate representation to get the left assertion.

### Two quadratic forms

Suppose \(F,G\in S_2\) are nonzero and \(FG=0\).
Let \(B_i=S_i\ominus F S_{i-2}\), \(b_i=\dim B_i\), taking negative components to be zero.
Here \(B_{i+1}\le Y(B_i)\) for \(i\ge1\), with equality from \(i=2\).
For each \(i\ge1\) let \(p_i\) be the largest ratio \(\dim Y(U)/\dim U\) for nonzero proper \(U<B_i\).
By [C1124 (11)](Yin_C_A1124_v1.md#bounds-for-proper-subspaces), the upper end for a space \(U\le B_i\) of positive dimension \(w\) over \(B_{i-1}\) is at most \(\max\{p_{i-1},w/b_{i-1}\}\) for \(i\ge2\).
In particular \(p_{i-1}\le b_i/b_{i-1}\) makes the law of \(B_i\) constant.

We have \(b_1=5,\ b_2=14,\ b_3=30\) by [C1124](Yin_C_A1124_v1.md#statement), which excludes a linear right annihilator of \(F\).
Also \(p_1\le5/2\), using (2) on each dimension \(1,2,3,4\) and taking integer parts.
For \(U<B_2\) of dimension at most twelve the upper end is at most \(5/2\), hence the ratio is at most \(f(5/2)=23/11\).
At dimension thirteen the upper end is at most \(13/5\), and the ratio is at most
\(\lfloor13 f(13/5)\rfloor/13=27/13\).
Thus \(p_2\le23/11<30/14\).
The constant law of \(B_3\) gives
\[
                         b_4\le30 f(30/14)<57 .
\]
On the other hand \(G\) is in the kernel of \(F\) on \(S_2\), so \(b_4\ge h_4-h_2+1=56\).

Now \(p_3\le f(\max\{23/11,29/14\})=13/7<56/30\).
Hence \(b_5\le56 f(56/30)=7000/73<96\).
But \(G S_1\) lies in the kernel of \(F\) on \(S_3\) and has dimension five by the same linear exclusion applied to \(G\).
It follows that \(b_5\ge h_5-h_3+5=96\), a contradiction.

### Integer data with one initial linear relation

We prove the [limitation](#limitation-of-the-dimension-recursion).
Put \(p_i=\binom{i+3}{3}=h_i-h_{i-1}\), again zero for negative \(i\).
For \(A=5\) and integer \(N\ge1\) set
\[
  u_i=p_i-p_{i-10},\qquad
  g_i=\left\lfloor u_i+\frac{2A i^3}{N}+
                           \frac{A i^4}{N^2}+\frac12\right\rfloor
                                    \quad(i\ge0),\qquad g_i=0\quad(i<0).
\]
Use
\[
 \begin{split}
       r_G(i)&=g_i,\qquad & b_G(i)&=h_i-g_{i-N},\\
       r_F(i)&=h_i-2g_{i-N}, & b_F(i)&=p_i+2g_{i-N-1}.
 \end{split}                                                       \tag{8}
\]
For \(i\ge10\) the unrounded expression defining \(g_i\) is
\[
            P(i)=A i^2(1+i/N)^2+a i+b
\]
with fixed real constants \(a,b\), since \(u_i\) is then quadratic with leading coefficient \(A\).
In particular \(g_t/h_{N+t}=O(N^{-2})\) uniformly for \(t\ge0\), by bounding \(u_t=O((1+t)^2)\).
This gives positivity of all four sequences for large \(N\).

For a sequence \(y\) use the differences
\(\nabla y_i=y_i-y_{i-1}\), \(\Delta y_i=y_{i+1}-y_i\), and \(\Delta^2_0 y_i=y_{i+1}-2y_i+y_{i-1}\).
Write
\[
            E(y)_i=3\nabla y_i\,\Delta y_i-4y_i\Delta_0^2 y_i .
\]
For positive entries, (R) is precisely \(E(y)_i\ge0\), by clearing the denominator.
In particular \(E(h)=0\), and \(E(p)_i>0\) for \(i\ge1\).
Indeed \(h_i/h_{i-1}=1+4/i\) and \(p_i/p_{i-1}=1+3/i\).
We check the signs uniformly by considering any sequence of \(N\) tending to infinity and offending indices.
After passage to a subsequence each relevant nonnegative index is either fixed or tends to infinity.

#### The sequence \(g\)

At a fixed \(i\ge1\) the three entries eventually agree with \(u\).
For \(i\le8\) use \(p\).
For \(i\ge9\) all three \(u\) entries are given by
\(A((i-3)^2+8)\) with the appropriate indices, since the polynomial for \(p\) vanishes at \(-1,-2,-3\).
Thus \(E(u)_i/A^2=4(i-3)^2-3-64>0\).

For \(i,N\to\infty\),
\[
                         E(P)_i/(4P(i))=A+o(1).                    \tag{9}
\]
To see this put \(q(x)=A x^2(1+x/N)^2\).
Ordinary differentiation gives \(3(q')^2/(4q)-q''=A\).
Replacing \(q\) by \(P=q+a x+b\) changes this by \(O(1/i)\) at \(x=i\), since \(q\ge A i^2\) and \(q'/q=O(1/i)\).
For these degree-four polynomials each \(k\)-th derivative at \(i\) is \(O(P(i)/i^k)\).
In the product of the two first differences the terms with one second derivative and one first derivative cancel.
Consequently replacing the derivative expression for \(P\) by \(E(P)_i/(4P(i))\) changes it by \(O(P(i)/i^4)=o(1)\).
Rounding changes the term with the product of differences after division by \(4P(i)\), including replacement of the denominator, by \(O(1/i)\).
It changes the second difference by at most two.
Thus the sign is strictly positive for \(g\).

#### The two complements of shifted copies of \(g\)

Write \(i=N+t\) and \(y_i=h_i-c g_t\) for \(c=1,2\).
For \(t<-1\) we have equality for the full symmetric dimensions.
Otherwise expansion using \(E(h)=0\) gives
\[
 \frac{E(y)_i}{4h_i}
   =c\,\mathcal L_i(g)+c^2\frac{E(g)_t}{4h_i},\qquad
 \mathcal L_i(g)=\Delta_0^2 g_t-\frac{3\Delta g_t}{i+4}
                     -\frac{3\nabla g_t}{i+1}
                     +\frac{12g_t}{(i+1)(i+4)}.                    \tag{10}
\]
Here the subscript \(0\) on the second difference indicates the central difference throughout.
At fixed \(t\ge-1\) the right side tends to \(c\Delta_0^2 u_t>0\), since
\(\Delta_0^2 u_t=\min(t+2,10)\).

When \(t,N\to\infty\), we have \(\mathcal L_i(P)=2A+o(1)\).
Indeed the operator \((i+1)(i+4)\mathcal L_i\) acting on polynomials in \(i\) takes \(i^k\) to a polynomial of degree at most \(k\), with coefficient \((k-3)(k-4)\) at \(i^k\).
It takes every polynomial of degree at most four to degree at most two.
For \(k=3\) this follows from that coefficient, and for \(k=4\) also use \(\mathcal L_i(h)=0\) when the input entries are \(h_i\) and its neighbors, by \(E(h)=0\) or direct substitution.
In
\[
                  P(t)=A(i^2-2i^3/N+i^4/N^2)+a(i-N)+b
\]
only \(A i^2\) therefore contributes to the limit upon division by \((i+1)(i+4)\), using \(i\ge N\).
Rounding changes \(\mathcal L_i\) by at most \(2+o(1)\).
The last term in (10) is nonnegative by the check for \(g\), giving strict positivity.

#### The sum with \(p\)

For \(b_F(i)=p_i+2g_t\), put \(t=i-N-1\).
When \(t<-1\) use the strict inequality for \(p\).
For fixed \(t\ge-1\) the bounded perturbation changes \(E(p)_i\) by \(O(i^3)\), whereas \(E(p)_i=i^4/12+O(i^3)\) by its cubic polynomial.

For \(t,N\to\infty\), the polynomial in \(i\) for the unrounded term is
\[
             P(t)=A(i-N-1)^2(i-1)^2/N^2+a(i-N-1)+b .
\]
In powers \(4,3,2,1,0\) its coefficients are respectively
\(O(N^{-2}),O(N^{-1}),O(1),O(1),O(N)\).
The cross term
\[
 E(p+P)_i-E(p)_i-E(P)_t
\]
with \(P\) shifted as indicated is \(o(i^4)\).
Indeed the cross term pairing \(p_i\) with \(i^k\) has degree at most \(k+1\) by the differences in \(E\).
For \(k=4\) the degree-five coefficient vanishes, since \(6\cdot3\cdot4-4(3\cdot2+4\cdot3)=0\).
The stated coefficient bounds and \(i\ge N\) give the estimate.
Also \(E(P)_t=O(P(t))=o(i^4)\) by (9), and rounding changes \(E(p+2P)\) by \(O(i^3+P(t))=o(i^4)\).
Therefore the positive leading term of \(E(p)_i\) persists.
This completes the proof of (R) with the stated strictness.

#### Rank comparison and the two products

Each sequence \(y\) has \(y_i/h_i\) nonincreasing by (R), the initial bound \(y_1\le5\) and \(f(1+4/i)=1+4/(i+1)\).
With \(\beta=24A/N^2\), (8) gives
\(\rho_G=\beta,\ \rho_F=1-2\beta\) and \(b_L(i)/h_i\to1-\rho_L\).
Thus \(r_L(i)\ge \rho_L h_i\), and applying the same monotonicity to \(b_L(i+m_L)\) gives \(r_L(i)\le\rho_L h_{i+m_L}\).
The lower bounds for \(\rho_L\) hold for large \(N\).

The first product inequality follows from \(h_{N+i}-r_F(N+i)=2g_i\).
The second reduces to \(g_j\le b_F(j)=p_j+2g_{j-N-1}\) at \(j=i+1\).
At fixed \(j\) use \(g_j=u_j\le p_j\) eventually.
For \(j\to\infty\) with \(j\le10N\), \(g_j=O(j^2)=o(p_j)\).
For \(j>10N\) the ratio \(g_j/g_{j-N-1}\) is at most \((10/9)^4+o(1)<2\).
Indeed both entries are asymptotic to \(q\) at their indices, and each of the factors \(j/(j-N-1)\) and \((N+j)/(j-1)\) is at most \(10/9+o(1)\).
These bounds prove the two inequalities uniformly.
The initial rank assertions follow from (8).

This limitation concerns the four dimension lists only.
For instance the proof assigns no maps to the proposed images, so the dimensions of intersections with other projected subspaces and of the spans of the individual kernel generators are undetermined.
In particular neither a resolution nor a zero product over a division ring is obtained.

### Source scope

The search on 21 December 2026 UTC concerned growth of Hilbert functions, prolongations and symmetric tensor bounds over division rings.
The proof uses the project results linked above.
The increment argument and the integer example are derived here.

## Current assessment

[Selected decision](#decision-reviewed-three-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:06 |
| status | open |
| reason | The support and increment arguments, annihilator bounds and the scope and estimates of the numerical obstruction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All-degree growth, linear annihilators, quadratic pairs and the listed numerical tests. |
| argument | [Argument](#argument) | Formulas (1)–(10), (R), their applications and the limits of the scalar recursion. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twist, tensor positions and reversal to the conjugate representation. |
| dependency | [C1109](Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Slopes, optimal projections, exchange and growth under symmetric extension. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Positive normalized rank of a nonzero homogeneous polynomial. |
| dependency | [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Descent of extreme projections and endpoint tests. |
| dependency | [C1124](Yin_C_A1124_v1.md#decision-reviewed-symmetric-growth) | Exclusion of equality at initial dimension three, proper subspace estimates and the quadratic-linear case. |
| support | [C1112](Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | The sphere rank inequalities included among the scalar tests. |
| support | [C430](Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Distinction between the scalar tests and the additional Betti and kernel-span constraints. |

### Decision reviewed-three-columns

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:27 |
| status | proved |
| reason | The support increments give the bound for all degrees, with the equality and numerical restrictions checked separately. One linear annihilator in large degree remains possible under the listed scalar tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All-degree growth, linear annihilators, quadratic pairs and the listed numerical tests. |
| argument | [Argument](#argument) | Formulas (1)–(10), (R), their applications and the limits of the scalar recursion. |
| dependency | [C1102](Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twist, tensor positions and reversal to the conjugate representation. |
| dependency | [C1109](Yin_C_A1109_v1.md#decision-reviewed-quadratic) | Slopes, optimal projections, exchange and growth under symmetric extension. |
| dependency | [C1116](Yin_C_A1116_v1.md#decision-reviewed-equivariant-tables) | Positive normalized rank of a nonzero homogeneous polynomial. |
| dependency | [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | Descent of extreme projections and endpoint tests. |
| dependency | [C1124](Yin_C_A1124_v1.md#decision-reviewed-symmetric-growth) | Exclusion of equality at initial dimension three, proper subspace estimates and the quadratic-linear case. |
| support | [C1112](Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | The sphere rank inequalities included among the scalar tests. |
| support | [C430](Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Distinction between the scalar tests and the additional Betti and kernel-span constraints. |
| review | [R1083](../audits/reviews/Yin_R_A1083_v1.md#finding) | All-degree estimates, consequences for annihilators and pairs of quadratics, and the precise numerical limitation. |
