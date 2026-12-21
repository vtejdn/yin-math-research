---
author: Yin
---
# First moments of orders on curves and along a tower of finite lamplighter quotients

For a square matrix of full rank the measure of orders has no atom at infinity.
When the varying scalars generate a field of transcendence degree at most one, the measure also has finite first moment.
With two scalars, even one integral matrix on a residually finite group allows infinite first moment along an analytic arc.
A different arc on the same matrix has finite first moment, yet the logarithmic determinants on a nested residual tower have every subsequential limit from minus infinity to the logarithmic determinant on the group.

This project deduction applies the [spectrum of finite systems](Yin_C_A1078_v1.md#definition) through [C1144](Yin_C_A1144_v1.md#statement), [C1145](Yin_C_A1145_v1.md#statement) and [C1146](Yin_C_A1146_v1.md#statement) to the logarithmic integral in [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The group has torsion and the evaluated coefficients are complex.
The example leaves the integral question on torsion-free groups open.

## Statement

### A bound in transcendence degree one

Use the [tracial rank setting of C1145](Yin_C_A1145_v1.md#the-extension-at-one-height).
Thus \(R\) is a complex unital star algebra, \(r\) a rank from a tracial representation by affiliated operators, and \(r_K\) its greatest extension over an algebraically closed field \(K\) with real valuation \(v\) onto \(\mathbb R\), trivial on \(\mathbb C^\times\).
Write \(O=\{v\ge0\}\) and use tensor products over \(\mathbb C\).
For \(X\in M_n(R\otimes O)\), let \(\mu_X\) be the [measure of orders](Yin_C_A1145_v1.md#a-measure-from-the-ranks) of mass \(n\), and put \(d(X)=\int s\,d\mu_X(s)\).
Suppose \(r_K(X)=n\) and \(X\) is defined over \(F\cap O\) for a field \(\mathbb C\subseteq F\subseteq K\) finitely generated over \(\mathbb C\), with \(\operatorname{trdeg}_{\mathbb C}F\le1\).
Then \(d(X)<\infty\).

More precisely, if \(v\) is trivial on \(F\), then \(d(X)=0\).
Otherwise take any \(t\in F^\times\) of positive value and put \(e=[F:\mathbb C(t)]\).
Represent multiplication by the coefficients in \(F\) on a \(\mathbb C(t)\)-basis of \(F\), and multiply the resulting matrix by a nonzero common denominator \(h(t)\in\mathbb C[t]\) to obtain \(Y(t)\in M_{ne}(R[t])\).
Then
\[
                         d(X)\le ne\,v(t)\deg Y .                  \tag{1}
\]
In particular a single fixed polynomial matrix in one scalar cannot give infinite first moment at full rank, whatever the order of the scalar.

### An integral matrix in two scalars

Use the group \(G=(C_2\times C_2)\wr\mathbb Z\) with lamps \(a,b\) at zero and shift \(u\).
Use the regular trace and sum over matrix diagonals.
Write \(\mathcal P\) for the [omitted-zero logarithmic Fuglede–Kadison determinant](../audits/literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant), so \(\mathcal P(X)=\int_{(0,\infty)}\log s\,d\sigma_X(s)\) for the spectral measure \(\sigma_X\) of \(|X|\).
The group satisfies \(D(G)\), meaning \(\mathcal P\ge0\) on square integral group matrices.
Set
\[
   E=(1-a)/2,\qquad D=(1-b)/2,\qquad S=(1-E)u,\qquad
   X(z,w)=4\begin{pmatrix}
          1-zS/2&E\\
          D&1-2S^*-E+wE
       \end{pmatrix}\in M_2(\mathbb ZG[z,w]).                      \tag{2}
\]
For any binary sequence \((\epsilon_i)_{i\ge0}\) put
\[
    w(z)=\sum_{i\ge0}\epsilon_i z^i,\qquad
    \alpha(f)=\operatorname{ord}_{z=0}f(z,w(z)).
\]
Use order infinity on zero.
Let \(\mu\) be the measure of (2) for this scalar parameter as in [C1144 (4)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters), or equivalently C1145 with the complex profile.
For \(m\ge1\) set \(l_m=\max(\{0\}\cup\{i<m:\epsilon_i=1\})\).
The measure has total mass two, is supported on the nonnegative integers and infinity, and satisfies
\[
 \boxed{\quad T_m=\mu([m,\infty])=\frac{4^{-m}}{3}+
                    \frac{4^{-l_m}}6,\qquad
              d=\int s\,d\mu(s)=\frac19+\frac16\sum_{m\ge1}4^{-l_m}.\quad}       \tag{3}
\]
In particular it determines every bit of positive index.
The initial bit can be fixed to zero, so every binary sequence can be encoded in the remaining bits.

Full rank at the valued parameter is equivalent to infinitely many ones.
In this case list the positive indices of ones as \(s_1<s_2<\cdots\) and put \(s_0=0\).
Then
\[
                d=\frac19+\frac16\sum_{j\ge0}
                              (s_{j+1}-s_j)4^{-s_j}.                \tag{4}
\]
For every sequence \(\delta_m>0\) tending to zero there is such an arc with \(d=\infty\) and \(\limsup_m T_m/\delta_m=\infty\).
Every full rank arc in this family also has \(T_m=4^{-m}\) infinitely often.

For \(0<|z|<1/2\) the ordinary matrix \(X_z=X(z,w(z))\) is injective exactly when there are infinitely many ones.
In that case
\[
                 \mathcal P_G(X_z)=2\log4+d\log|z|+B(z),\qquad
               |B(z)|\le \frac12\log\frac{1-|z|}{1-2|z|}.         \tag{5}
\]
Thus the logarithm is finite everywhere on this punctured disk if (4) converges and is minus infinity everywhere there otherwise.
For finitely many ones the omitted-zero logarithm is finite despite the kernel.
Whenever (4) diverges, \(z,w(z)\) are algebraically independent over \(\mathbb C\) as germs.

### A nested tower at finite first moment

One can choose a single sequence of bits with infinitely many ones, finite \(d\) and algebraically independent germs, together with a nested sequence of finite quotients \(H_j\) of \(G\) with trivial intersection of the kernels, so that the following hold.
Use \(X_{j,z}\) for the image of \(X_z\), and \(\mu_j,d_j\) for the order measure and its first moment on \(H_j\) at the same profile.
Each \(d_j\) is finite and \(X_{j,z}\) is invertible for every \(0<|z|<1/2\).
One has \(\mu_j\rightarrow\mu\) weakly on \([0,\infty]\).
Write \(\operatorname{Clust}\) for the set of subsequential limits, including infinite ones.
Then
\[
 \boxed{\quad
   \operatorname{Clust}(d_j)=[d,\infty],\qquad
   \operatorname{Clust}\big(\mathcal P_{H_j}(X_{j,z})\big)
              =[-\infty,\mathcal P_G(X_z)]\quad(0<|z|<1/2).
       \quad}                                                     \tag{6}
\]
One subsequence gives minus infinity simultaneously at every such \(z\).
The numerical pair \(z,w(z)\) is algebraically independent over \(\mathbb Q\) outside a countable set.

Furthermore, for **every** \(0<|z_j|<1/2\) tending to zero put \(L_j=\log(1/|z_j|)\).
Send each singular value \(s\) to \((-\log s)_+/L_j\), sending zero to infinity, and write \(\eta_j\) for the resulting image of \(\sigma_{X_{j,z_j}}\).
Then
\[
          \eta_j\longrightarrow\mu\ \text{weakly},\qquad
                   \operatorname{Clust}\left(\int x\,d\eta_j(x)\right)
                              =[d,\infty].                         \tag{7}
\]
Thus even a finite first moment of the weak limit and injectivity throughout the punctured disk do not justify passing to first moments.

## Argument

### Restriction of scalars

If \(v\) is trivial on \(F\), reduction embeds \(F\) into the residue field.
Choose a section containing \(F\) by [C1144 on sections](Yin_C_A1144_v1.md#sections-and-ranks).
The rank of \(X\) at every height is then the same residue rank by C1145 (1).
Its limit is \(n\) by C1145 (3)–(4), so \(\mu_X=n\delta_0\).

In the other case \(t\) is transcendental and \(F/\mathbb C(t)\) is finite separable.
After scalar extension to \(K\), a scalar change of basis \(Q\) gives
\[
           QY(t)Q^{-1}=\bigoplus_{\sigma:F\hookrightarrow K}
                                    h(t)X^\sigma ,
\]
using embeddings over \(\mathbb C(t)\).
Indeed evaluation on all conjugates of a primitive element gives an invertible Vandermonde matrix as in [C1028](Yin_C_A1028_v1.md#no-comparison-on-separable-algebraic-extensions).
Each embedding extends to an automorphism of \(K\) over \(\mathbb C(t)\) by fixing a transcendence basis over \(F\) and extending to the algebraic closure.
It preserves the greatest rank since it permutes all rank extensions of \(r\).
No invariance of \(v\) under this automorphism is required.
Consequently \(r_K(Y(t))=ne\), so the natural generic rank over \(\mathbb C(t)\) is also \(ne\) by [C1028](Yin_C_A1028_v1.md#maximal-extensions).

Put \(a=v(t)\).
Replacing \(v\) by \(v/a\) divides all orders by \(a\), since the rank at height \(b\) for the new valuation is that at height \(ab\) for the original one by uniqueness in C1145 (1).
For the rescaled valuation, [C1145 (5)](Yin_C_A1145_v1.md#one-parameter) gives
\[
          d(Y)/a=\lim_{m\to\infty}\big(mne-r(T_m(Y))\big)
                                   \le ne\deg Y .
\]
Here \(T_m(Y)\) denotes multiplication modulo \(t^m\) in the power basis.
The equality sums the integer order tails and the bound is [C1052 (5)](Yin_C_A1052_v1.md#simultaneous-bound-with-the-point-at-infinity) at the place \(t=0\).

Choose \(g=t^N\), \(N\ge0\), making \(gQ,gQ^{-1}\) integral for \(v\).
By the product rule of C1145 their valuations sum to \(2ne\,v(g)\), the valuation of \(g^2 I_{ne}\).
Thus \((gQ)Y(gQ^{-1})\) has finite valuation \(2ne\,v(g)+d(Y)\).
It is block diagonal with integral blocks, including \(g^2h(t)X\) for the original embedding.
In fact each \(h(t)X^\sigma\) is already integral.
Expand the entries of \(X\) on a complex basis of their finite coefficient space in \(R\).
For each resulting scalar \(c\in F\) the multiplication matrix of \(h(t)c\) has entries in \(\mathbb C[t]\), by applying the corresponding coordinate functional to \(Y\).
Its characteristic polynomial is monic with integral coefficients, so none of its roots \(h(t)\sigma(c)\) can have negative value.
Removing \(g^2\) in all blocks therefore gives
\[
           d(Y)=\sum_\sigma d(h(t)X^\sigma)
                    \ge n v(h(t))+d(X)\ge d(X).
\]
This proves (1).

### The interval determinant

The ordinary quotients \((C_2\times C_2)\wr C_q\) preserve every fixed nonidentity element for all sufficiently large \(q\), by retaining its nonzero height or separating its finitely many occupied sites.
Their regular permutation tuples give \(D(G)\) by [C1146 on groups](Yin_C_A1146_v1.md#integer-tests-for-groups).
For the constant tuple of \(G\), and likewise on each finite quotient, C1146 identifies the limits of the logarithmic singular value measures as \(z\rightarrow0\) with the order measures for both the complex and the integer polynomial tests.
Indeed for every polynomial \(f\) with complex coefficients
\[
           \frac{-\log |f(z,w(z))|}{\log(1/|z|)}
                                 \longrightarrow\alpha(f)
\]
by factoring out the initial power, including the identically zero case with value infinity.
The scalars are bounded.
We compute the same weak limits by intervals.

At heights \(i\in\mathbb Z\) use independent uniform bits \(x_i,y_i\).
Let \(a,b\) act diagonally by \((-1)^{x_i},(-1)^{y_i}\), and \(u e_i=e_{i+1}\) on the height basis.
Thus \(u^s a u^{-s}\) acts at \(i\) by \((-1)^{x_{i-s}}\).
The expected diagonal at height zero is the regular trace on words, since a nonzero shift has zero diagonal and a nontrivial lamp product has mean sign zero.
This also gives singular value measures by taking moments of the Gram matrix and using boundedness.
The same reasoning applies on \(C_2\wr C_q\) with the \(x_i\) alone, cyclic indices and \(b\) a prescribed product of lamps.
In that case take the expected trace divided by \(q\) on the heights, equivalently the expected diagonal at zero by translation invariance.

Cut the heights just before each \(x_i=1\).
On the line this gives finite intervals almost surely since each fixed half-line has probability zero of being all zeros.
Both \(S\) and its adjoint preserve the decomposition.
On a length \(n\) interval starting at zero, \(S\) is the truncated forward shift, \(E\) projects onto the initial coordinate, and \(D\) has diagonal \(b_0,\ldots,b_{n-1}\), say.
Write \(A\) for the corresponding block of \(X_z/4\).
The upper left block \(1-zS/2\) is unit triangular.
Eliminating it changes the first column of the lower right block to
\[
                (w(z)-b_0,-b_1 z/2,\ldots,-b_{n-1}(z/2)^{n-1})^{\mathsf T}
\]
and leaves the remaining columns \(e_i-2e_{i-1}\), \(1\le i<n\).
Expansion of the determinant gives
\[
              \det A=w(z)-\sum_{i=0}^{n-1}b_i z^i.                \tag{8}
\]
Deleting the initial row and column of the second set of coordinates gives a minor of determinant one, including when \(n=1\).

Write \(M\) for the first index at which the word padded by zeros differs from \((\epsilon_i)\), with \(M=\infty\) for equality.
For \(r_0=|z|<1/2\), \(z\ne0\), finite \(M\) gives
\[
       \frac{1-2r_0}{1-r_0}
           \le\left|\frac{\det A}{z^M}\right|
                                      \le\frac1{1-r_0}            \tag{9}
\]
by summing the remaining geometric series.
Thus the block has rank \(2n\) for finite \(M\), and \(2n-1\) otherwise.
For fixed \(n\) and word, all but the smallest singular value stay bounded above and away from zero as \(z\rightarrow0\) by the minor at zero.
The product of all singular values is \(4^{2n}|\det A|\), so the limiting order measure for \(4A\) is
\[
                         (2n-1)\delta_0+\delta_M .                 \tag{10}
\]

On the line the weight for this particular word of length \(n\ge1\) is
\[
       \mathbb P(x_0=x_n=1,\ x_1=\cdots=x_{n-1}=0,\
                   y_i=b_i\ (0\le i<n))=4^{-n}/2 .
\]
This weight multiplies the summed trace on the interval.
Indeed the origin can occupy each position in that interval with this same probability, and the sum of those diagonal entries is the block trace.
The weights over all words sum to \(1/2\), and with an extra factor \(n\) they sum to one.
Consequently (10) can be summed against these weights by dominated convergence for continuous test functions.
This adapts the [interval calculation of C634](Yin_C_A0634_v1.md#orthogonal-delimiter-blocks-determinants-and-the-singular-minor) to (2).

### Matching a prefix

To have \(M\ge m\), a word of length \(n\ge m\) needs its first \(m\) bits specified.
If \(n<m\) it needs all bits specified and \(n\ge l_m+1\).
Hence
\[
   T_m=\sum_{n\ge m}2^{n-m}\frac{4^{-n}}{2}
           +\sum_{n=l_m+1}^{m-1}\frac{4^{-n}}{2}
             =\frac{4^{-m}}{3}+\frac{4^{-l_m}}6 .
\]
For \(i\ge1\), \(\epsilon_i=1\) exactly when \(T_{i+1}=4^{-(i+1)}\).
Summing the tails gives (3) and grouping the integers \(s_j<m\le s_{j+1}\) gives (4).
The limiting tail is zero exactly for infinitely many ones.
By the rank endpoint of C1145 (4), this is exactly full rank.
By (8)–(9) the same test gives injectivity at each nonzero \(z\) in the disk, since every finite word occurs with positive trace weight.

For an arbitrarily slow subsequence choose \(s_{j+1}\) recursively with
\[
        s_{j+1}-s_j\ge 4^{s_j},\qquad
                   \delta_{s_{j+1}}\le 4^{-s_j}/(6(j+1)).
\]
Then each gap contributes at least \(1/6\) in (4), and \(T_{s_{j+1}}/\delta_{s_{j+1}}\ge j+1\).
With infinitely many ones and \(d=\infty\) the algebraic independence follows from (1), applied in a realization of the complex profile to the field generated by the two scalars over \(\mathbb C\).
A polynomial relation of germs would hold in that field since the relation has order infinity.

For every block the positive logarithms sum to at most \(2n\) times a constant by the uniform operator norm bound.
Thus one can sum the block logarithms even if the negative integral diverges, by monotone convergence for the negative parts.
In the injective case use (8)–(9), the scale factor \(4^{2n}\), and the weight sum \(1/2\).
This gives (5) with \(B\) the weighted sum of \(\log|\det A/z^M|\).
For finite support of the bits, the finite \(M\) are bounded by \(n\) plus the last positive index of a one, using zero if absent.
For \(M=\infty\) the product of the positive singular values of \(4A\) is at least \(4^{2n-1}\) by the minor, since taking a submatrix of the rank size can only decrease this product.
Indeed in a compact singular value decomposition the two restricted isometries are contractions.
These bounds give finiteness of the omitted-zero logarithm.

### Choosing the tower and the arc together

Choose a positive sequence \(c_j\) with \(1/j\le c_j\le j\) and subsequential limits all of \([0,\infty]\).
For instance concatenate the lists \(k/h\), \(1\le k\le h^2\), for \(h=1,2,\ldots\).
Put \(q_0=1,\ q_1=16\) and for \(j\ge1\) let
\[
      q_{j+1}=q_j\left\lceil c_j 2^{q_j}/q_j\right\rceil,\qquad
      s_{2j-1}=q_j-q_{j-1}-1,\qquad s_{2j}=q_j-1 .                \tag{11}
\]
In particular \(q_{j+1}\ge4q_j\) by induction using \(q_j\ge 4j+12\), and \(q_{j+1}\le j2^{q_j}+q_j\).
Use ones exactly at these \(s_i\), \(i\ge1\).
The gaps in (4) from \(s_{2j-1}\) to \(s_{2j}\) contribute a summable series since \(s_{2j-1}\ge 3q_j/4-1\) and the gaps are \(q_{j-1}\).
The next gaps contribute a summable series by \(q_{j+1}4^{-q_j}\le j2^{-q_j}+q_j4^{-q_j}\).
This gives \(d<\infty\).

The polynomials \(w_j=\sum_{i=1}^{2j} z^{s_i}\) have degree \(q_j-1\), while \(\operatorname{ord}(w-w_j)=s_{2j+1}\) and \(s_{2j+1}/q_j\rightarrow\infty\).
For a nonzero relation \(P(z,w(z))=0\) with \(P\in\mathbb C[z,w]\), all but finitely many \(P(z,w_j)\) must be nonzero since the \(w_j\) are distinct elements of \(\mathbb C(z)\).
Their degrees are at most \(\deg_z P+(q_j-1)\deg_w P\), yet their orders are at least \(s_{2j+1}\), a contradiction.
For every nonzero \(P\) with rational coefficients the analytic function \(P(z,w(z))\) has at most countably many zeros in the disk, giving the numerical independence assertion by countable union.

Map \(G\) onto \(H_j=C_2\wr C_{q_j}\) by taking \(u,a\) to the usual shift and the lamp at zero, and
\[
                   b\longmapsto\prod_{i=1}^{2j}u^{s_i}a u^{-s_i}.
                                                                    \tag{12}
\]
This defines a homomorphism since all the lamps in the image commute and have exponent two.
Under reduction of the height modulo \(q_j\) from \(H_{j+1}\), the two additional lamp positions agree modulo \(q_j\) and cancel, giving compatible quotients.

To see that the kernels intersect trivially, a nonzero height survives eventually.
Write a lamp element as a pair \(P,Q\) of Laurent polynomials over \(\mathbb F_2\), recording the sites of \(a,b\) respectively.
Its image is represented by \(P+Q\sum_{i=1}^{2j}t^{s_i}\) modulo \(t^{q_j}-1\).
For \(Q\ne0\) the translate \(t^{s_{2j-1}}Q\) is disjoint from the other terms for large \(j\), since the cyclic distances from \(s_{2j-1}\) to zero and to all other exponents tend to infinity.
For \(Q=0\), a nonzero \(P\) survives by separation of its fixed sites.
Thus this is a residual tower and the marked groups converge to \(G\).

### The extra contribution on finite quotients

Use \(q=q_j\), \(p=q_{j-1}\).
In the cyclic representation the bits \(x_i\) are independent and uniform, and (12) gives
\[
           y_i=x_{i+1}+x_{i+p+1}
                    +\sum_{k=1}^{2j-2} x_{i-s_k}\pmod 2 .         \tag{13}
\]
If any \(x_i=1\) the same interval decomposition applies around the cycle.
Each word again has the weight of the event that the interval starts at zero with that length and word.
Indeed averaging the summed trace over the \(q\) cyclic heights counts every start once and divides by \(q\).
If all \(x_i=0\), the determinant after removing the factor \(4^{2q}\) is
\[
                          (1-(z/2)^q)(1-2^q).
\]
Here \(S\) is the cyclic shift and \(E=0\).
This determinant is nonzero even at zero, so that configuration contributes only order zero.
All other configurations have finite \(M\) on every interval.
This proves finite \(d_j\) and invertibility on the punctured disk.
The weak convergences of \(\mu_j\) and \(\eta_j\) follow from [C1144 (4)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters) and [C1146 (6) on groups](Yin_C_A1146_v1.md#integer-tests-for-groups), respectively, since the finite groups have \(D\) and the profiles are fixed in the first case and convergent in the second.

For \(1\le m\le p\) the tail \(T_{j,m}=\mu_j([m,\infty])\) equals \(T_m\) exactly.
For \(i=0,\ldots,m-1\), the bits \(x_{i+p+1}\) in (13) are distinct and independent of all remaining bits in those equations and of \(x_0,\ldots,x_m\).
Indeed their indices lie in \([p+1,2p]\), while the others have representatives in \([1-p,p]\), disjoint modulo \(q\ge4p\).
Thus the first \(m\) label bits are independent uniform bits even conditional on \(x_0,\ldots,x_m\).
These variables decide if an interval starts at zero and its word matches the first \(m\) bits after padding, since only ends strictly before \(m\) need to be located.

For \(n\le q-p-1\), a word padded beyond length \(n\) has a zero where the target has a one at \(q-p-1\), so \(M\le q-p-1\).
For an interval of length \(q-p-1<n<q\), translate its start to zero.
Then \(y_{n-1}\) has the prescribed value \(\epsilon_{n-1}\) from the shifts \(s_k\le q-p-1\), toggled by \(x_n=1\) from the shift \(q-1\).
Indeed all earlier shifts sample indices in \([0,n-1]\) where only the initial bit is one.
So all intervals shorter than \(q\) have \(M<q\).

An interval of length \(q\) starting at zero occurs with weight \(2^{-q}\).
Its only marker is at zero, hence (12) gives exactly the target prefix of length \(q\), and \(M=s_{2j+1}\).
For \(j\ge2\) one has \(T_p=4^{-p}\) since \(p-1=s_{2j-2}\).
Splitting the sum of the tails at \(p\) now gives
\[
     0\le d_j-\sum_{m=1}^p T_m-2^{-q}(s_{2j+1}-p)
                           \le q\,4^{-p}.
\]
The right side tends to zero by (11), and \(2^{-q}s_{2j+1}=c_j+o(1)\).
Therefore
\[
                              d_j=d+c_j+o(1).                      \tag{14}
\]

Finally,
\[
                 \mathcal P_{H_j}(X_{j,z})
                     =2\log4+d_j\log|z|+B_j(z).
\]
The interval terms in \(B_j\) use the same normalized logarithms as in (5).
The remaining contribution is \(2^{-q}q^{-1}\log|(1-(z/2)^q)(1-2^q)|=O(2^{-q})\) uniformly on the disk.
For any fixed maximum interval length all the weights agree exactly with those on the line for large \(j\), by the independence argument for (13).
The total weight of intervals longer than \(N\) is at most \(2^{-N}\) on either group for \(q>N\), since the next \(N\) sites after a start must have zero marker bits.
By (9) this proves \(B_j(z)\rightarrow B(z)\) uniformly on each \(0<|z|\le r<1/2\).
Consequently (14) gives (6), and taking \(c_j\rightarrow\infty\) along a subsequence works at every fixed \(z\) in the punctured disk.
For the moving \(z_j\) of (7), the positive parts of the logarithms of singular values have bounded integral by the uniform operator norm.
The last determinant formula therefore gives \(\int x\,d\eta_j(x)=d_j+O(1/L_j)\), proving (7).

## Comparison with previous examples

The earlier [lamplighter pencil of C634](Yin_C_A0634_v1.md#statement) tests logarithmic integrability by a series over words at an individual complex coefficient.
[C635](Yin_C_A0635_v1.md#canonical-trace-transcendental-divergence-versus-haar-finiteness) gives comeager divergence and almost everywhere finiteness on the unit circle.
Here the first mismatching bit controls the order and the actual logarithm on an entire punctured disk.
The loss in (14) comes from identifying two families of lamps in the quotients, while their finite windows become independent.

Failure of determinant approximation with a complex coefficient already occurs on cyclic quotients in [Lück, Example 13.69, pp. 485–486](../ledger/Yin_L_F0062_v1.md#reduced-determinants), by choosing a unit scalar exceptionally close to roots of unity.
[Kam26, Theorem 2](../ledger/Yin_L_F0062_v1.md#finite-quotient-counterexample) concerns an integral Heisenberg group example with invertible finite images.
Neither comparison is a proof input.
For (6) the same tower exhibits all losses on the analytic arc, with exact order tails up to a height tending to infinity and a finite first moment of the weak limit.
The use of an integral polynomial in (2) puts no integrality constraint on its complex evaluations.

## Current assessment

[Selected decision](#decision-reviewed-interval-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:01 |
| status | open |
| reason | Check restriction of scalars, the two order measures, and whether the nested cyclic lamp identifications give exactly the asserted excess for the first moments and logarithms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bound (1), the binary family (2)–(5), algebraic independence and the common tower with (6)–(7). |
| argument | [Argument](#argument) | Restriction of scalars, block traces, profile calculation, residual tower and the uniform comparison of logarithms. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Splitting the finite separable multiplication representation and greatestness of the natural generic rank over the algebraically closed ground field. |
| dependency | [C1052](Yin_C_A1052_v1.md#decision-reviewed-divisor) | Equation (5) at the origin bounds the total truncated rank loss for the polynomial matrix of full generic rank. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Sections extending a lifted subfield, the group measure and its weak continuity in the marked group. |
| dependency | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Tracial order measure, rank at both endpoints, scaling by uniqueness, product rule and one-variable truncations. |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Constant tuple and finite permutation versions of the weak logarithmic limit, including the integer determinant bound for the limit group. |
| support | [C634](Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series) | Earlier interval decomposition and complex determinant series, adapted directly here with a different alphabet and matrix. |
| support | [C635](Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation) | Comparison with category and measure phenomena for one complex coefficient. |
| support | [L62](../ledger/Yin_L_F0062_v1.md#reduced-determinants) | The cyclic and Heisenberg determinant approximation comparisons, with their distinct coefficient hypotheses. |

### Decision reviewed-interval-orders

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:10 |
| status | proved |
| reason | Independent review confirms the finite first moment in transcendence degree one and the binary and residual tower constructions. The [sum corrected in Luc02 U002](../audits/literature/Luc02/Yin_U002.md#example-1369) concerns only the comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bound (1), the binary family (2)–(5), algebraic independence and the common tower with (6)–(7). |
| argument | [Argument](#argument) | Restriction of scalars, block traces, profile calculation, residual tower and the uniform comparison of logarithms. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Splitting the finite separable multiplication representation and greatestness of the natural generic rank over the algebraically closed ground field. |
| dependency | [C1052](Yin_C_A1052_v1.md#decision-reviewed-divisor) | Equation (5) at the origin bounds the total truncated rank loss for the polynomial matrix of full generic rank. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Sections extending a lifted subfield, the group measure and its weak continuity in the marked group. |
| dependency | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Tracial order measure, rank at both endpoints, scaling by uniqueness, product rule and one-variable truncations. |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Constant tuple and finite permutation versions of the weak logarithmic limit, including the integer determinant bound for the limit group. |
| support | [C634](Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series) | Earlier interval decomposition and complex determinant series, adapted directly here with a different alphabet and matrix. |
| support | [C635](Yin_C_A0635_v1.md#decision-reviewed-canonical-dichotomy-and-liberation) | Comparison with category and measure phenomena for one complex coefficient. |
| support | [L62](../ledger/Yin_L_F0062_v1.md#reduced-determinants) | The cyclic and Heisenberg determinant approximation comparisons, with their distinct coefficient hypotheses. |
| review | [R1102](../audits/reviews/Yin_R_A1102_v1.md#finding) | Statements (1)–(7), the whole argument, all inputs and the scope of the comparisons. |
