---
author: Yin
---

# Measuring the logarithm by a single family of translates on each spectral interval

For A0006 v2 on S49 I returned to the alternative in D231 on 30 December 2026 UTC.
The estimates in that draft allow any two real regularization parameters, but leave arbitrary signed linear combinations open.
One should use all such combinations together.
The endpoint to test is the integral over the spectral parameter of the square root of the largest Gram norm relative to the diagonal.
If it is finite individually or bounded uniformly, the corresponding torsion-free bound would follow.
The example with torsion from C1114 must force infinite integral.
The trace is summed on the diagonal unless divided explicitly by the width.

## Complex shift

In the notation of C2601 and D231 take \(m=\mathrm t((M+z)^{-1})/K\), \(s=zm,\ u=(z+2/m)/(9K)\).
By the computation of the rooted column in D231 and analytic continuation, with \(E_i\) the incoming families, the compression of the resolvent to those three families has matrix
\[
        \frac{(3I-J_3)/u+J_3\otimes(D+u)^{-1}}{9K}.
\]
Here the first term is amplified by the identity on the receiving space.
Also \(s=\tau_D(u/(D+u))\), writing \(\tau_D\) for the normalized trace.
In the upper half-plane set \(b=-\Im m,\ y=\Im z,\ H=-\Im(1/u)\), all positive.
Then
\[
 H=\frac{9K(2b+y|m|^2)}{|2+s|^2},\qquad
 |s|^2\le\tau_D|u/(D+u)|^2=\frac{9Kb}{H}-2
             \le |2+s|^2/2-2.
\]
Thus \(|s-2|\le2\) everywhere.
This already gives the lower Gram bound for arbitrary nonnegative spectral weights on one or two of the incoming families, even on signed combinations of scales.
Indeed the negative imaginary part of the resolvent compression dominates \(bI/18\) there.
Integrate with the Poisson kernel and pass to general positive weights.

## The upper bound and the integral

For \(z=-x+iy,\ x,y>0\), put \(W_{x,y}=y((M-x)^2+y^2)^{-1}\), so its constant diagonal is \(b\).
For \(E=(E_1+E_2+E_3)/\sqrt3\) the compression is \(\Im u\,|D+u|^{-2}/(3K)\).
Its norm times \(b\) has square root at most
\[
   \sqrt{b/(3K\Im u)}=\sqrt{\frac{3}{2+y|m|^2/b}}\ |m|,
\]
and there is equality if \(-\Re u\) belongs to the spectrum of \(D\).
One family alone gives the same estimate up to the factor \(1/\sqrt3\) and a term bounded by a constant times \(b\) after taking the square root.
To cover every scale first multiply the original input by \(1-v\) with an independent central cyclic generator, padding before multiplication.
This preserves the logarithm and gives the spectral interval \([0,d]\) with \(d=\|D\|\ge4\).
The resulting density is bounded below locally on \((0,d)\).

At fixed \(0<x\le1\), every cluster point of \(s\) as \(y\downarrow0\) is either zero or has positive imaginary part.
Indeed a real nonzero limit \(s_0\) is positive, giving \(u_0=-x(1+2/s_0)/(9K)\).
If \(-u_0\ge d\), the real part of \(s_0\) is at least one by the integral for \(s\) and the uniform second moment bound, impossible since then \(-u_0\le x/(3K)\).
At an interior resonance the second moment diverges by the lower density bound.
At a nonreal limit, \(u_0\) is in the upper half-plane and \(\Re u_0<0\).
If \(-\Re u_0\ge d\), then \(\Re(u_0/(\lambda+u_0))\ge1\) on the spectral interval, again a contradiction.
Hence
\[
    \sqrt{b\|E^* W_{x,y}E\|}-\sqrt{3/2}|m(-x+iy)|\longrightarrow 0 .
\]
This passes to integrals on every compact subinterval of \((0,1]\).

Since \(\Re(zm)\ge0\), the difference between \(|m|\) and \(-\Re m\) there costs at most an absolute multiple of \(b\) once \(y\le x\).
The integral of \(b\) is at most \(\pi\).
Rotate the integral of the analytic \(m\) from positive arguments to negative arguments using \(|zm|\le4\) on the two circular arcs.
This identifies the integral on \((0,1)\), taking the boundary limit on compact intervals first, up to bounded absolute error with
\[
           \int_0^1 m(x)\,dx
             = K^{-1}\mathrm t\log(I+M)-2\mathcal P(Z)/K .
\]
One can avoid contour deformation by evaluating the real parts through scalar logarithms and using the upper density \(4/(\pi x)\) at each positive \(x\).
The signed combinations see the original divergent cost even on a single incoming family.
The open question becomes an integral of norms of the spectral measure restricted to its right translates rather than a bound on a single Gram matrix.

## A uniform test at a finite cutoff

A simpler estimate works already for \(y\le x\le1\).
Here \(y|m|^2/b\le1\) by Cauchy–Schwarz.
If \(-\Re u\ge d\), then \(\Re s\ge1\) by the spectral formula and \(-\Re u\le x/(3K)\) by the formula for \(u\) since \(\Im s\ge0\), impossible.
If \(\Re u>0\), then \(\Re m>0\) while \(\Re(zm)\ge0\) gives \(\Re m\le yb/x\le b\).
The resulting error costs only an absolute constant after integration.
Thus the integral from \(y\) to one is comparable up to constant factors and bounded additive terms with \(\int_y^1 m(x)\,dx\), by integration along a path at height \(y\) and connecting its endpoints to \(y,1\) by arcs.
On a mesh of width \(y\) the positive spectral kernels from adjacent centers compare by absolute factors.
Taking \(y\) reciprocal to an integer, one can realize these same quantities up to absolute factors by finite integral polynomials in \(M\), after removing an explicit scalar.
No boundary value theorem is needed.

I checked the rooted tree argument, the mixed Gram calculation, the local literature on free conditional resolvents and the comparison of logarithmic moments in HM13b.
I also checked the public ACME discovery information and searched for multiplicative subordination, spectral measures of overlaps, conditional densities, Hilbert transforms and logarithmic moments.
The tree recursion and direct upper half-plane estimates above are enough for the compression and logarithm comparison.
I have not used a boundary regularity result for free convolution.

## A cyclic subgroup and finite integer polynomials

In the comparison above pad first to a power of two \(K\) with \(2k\le K<4k\) and then multiply the entire padded matrix by a central \(1-w\).
This gives mass at least one half from identities before multiplication by the central factor.
In one incoming family, one coordinate and just one right orbit of an infinite cyclic subgroup suffice.
Take the inputs \((j,s_{ji}^{-1} w^n)\).
Under compression from the receiving space to \((j,w^n)\), any positive function of \(D\) gives the Fourier multiplier which at \(\theta\) is the normalized trace of that function of
\(|1-e^{i\theta}|^2|A\oplus I|^2\).
This follows from the conjugation by \(U\), since the auxiliary \(v\) removes all off-diagonal entries before averaging.
For \(-\Re u\in[0,4]\) the multiplier for \(\Im u\,|D+u|^{-2}\) therefore reaches at least half the maximal possible norm.
If \(-\Re u\ge4\), the padding gives
\(\tau_D |u/(D+u)|^2\ge1/8\) so \(|s|\ge1/32\) by (8) of C2628.
This would imply \(|u|\le65\sqrt2 x/(9K)<4\) for \(0<y\le x\le1/2\), which is impossible.
The other sign of \(\Re u\) has bounded total cost as above.

For mesh width \(1/n\) and centers \(j/n\), the scaled kernel is \(P(t)^{-1}\), \(P(t)=1+(nt-j)^2\).
Fix an integer \(L\ge\max(1,\|M\|_{\ell^1})\) and let \(h=n(L+1)\).
Use the Chebyshev residual of C349 at \(a=1,\ b=\sqrt{1+h^2}\), degree \(h\) and argument \(P(t)\).
Writing \(Y=1+2/h^2,\ X(t)=1-2(nt-j)^2/h^2\) it gives
\[
          Q(t)=(1-T_h(X(t))/T_h(Y))/P(t).
\]
Here \(T_h(Y)\ge3\) and \(Q\) is polynomial of degree at most \(2h-2\).
In the variable \(t/L\) the coefficient sum of \(X\) is at most three, and the coefficient sum of \(T_h\) in its own variable is at most \(3^h\).
Divide \(T_h(Y)-T_h(X)\) by \(Y-X=2P/h^2\) using differences of monomials.
The resulting coefficient sum for \(Q\) is at most \(9^h\).
Rounding coefficients in \(t/L\) to multiples of \(2^{-8h}\) therefore gives, after multiplication by \(d=2^{8h}L^{2h}\), an integer polynomial \(R\) with \(1/2\le PR/d\le3/2\) on \([0,L]\).
Stack \(R(M)\) and \((nM-j)R(M)\), and keep one column.
Its Gram operator divided by \(d^2\) is between \(1/(4P(M))\) and \(9/(4P(M))\) in positive order.
The coefficient sum grows at most exponentially in \(n\) for fixed \(L\).
For each column \(z\), the operator norm on the cyclic orbit equals the maximum over one circle of the length of the Fourier series of its coefficients along right powers, keeping separate coordinates and distinct orbits orthogonal.
The target at this mesh is the sum of those maxima times the respective ordinary column lengths divided by \(d^2\).
The analogous sum using only squared ordinary lengths is uniformly bounded by summing \(1/P\).
