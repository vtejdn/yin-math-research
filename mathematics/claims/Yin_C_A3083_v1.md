---
author: Yin
---

# An integral change with square-zero difference and optimal real cost at every scale

For Yin on A0006 v2 along S49, I asked on 2 January 2027 UTC whether the estimate for a real comparison of many polynomial columns survives the integral basis requirement in the tensor problem.
One nonconstant entry of the auxiliary column suffices.
With that choice a single integral shear attains the real optimum up to a common factor on every initial segment.
Its inverse has exactly the same singular values.
This also gives the least possible order of the excess in the archimedean direct sum rule.

## Statement

### A single group marker in the auxiliary column

Use a nonzero \(B\in M_k(\mathbb ZG)\) with total absolute coefficient sum at most \(b\), \(k,b\ge1\) integers, and put \(h=k+1+16b^2\).
Use \(J=G\times V\times\langle z\rangle\), \(v\in V\) as in C3013.
Put \(A=B\oplus0_{h-1-k}\) and
\[
 u_i=1\ (i<h),\qquad u_h=z^{-1}-1-z,\qquad
 X_B=\begin{pmatrix}(1-v)A& (u_i)_{i<h}\\0&u_h\end{pmatrix},
          \qquad D_B=X_B X_B^* .
\]
Use \(X_0,D_0\) for the corresponding zero input.
Use the real coefficient space with basis given by matrix positions and group elements, Euclidean norm from the regular trace summed on matrix diagonals, and as in C3082 write
\[
    F_a=\int_{(0,\infty)}\min(a^3 s^2,1/s)\,d\mu_{|B|}(s),\qquad
    \rho=\frac{h+2+\sqrt{h(h+4)}}2,\qquad
    H_n=\rho^n n^{-3/4}\sqrt{F_{\sqrt n}} .
\]
The singular law uses summed trace and omits the kernel in this integral.
For \(n\ge1\) require of a map \(T\) that
\[
                     T D_0^j X_0=D_B^j X_B\quad(0\le j<n),             \tag{1}
\]
where the map acts on the whole coefficient column after vectorization.
As in C3082, at dyadic \(n\) this also means simultaneous action on the degree \(n-1\) columns for any \(n\) distinct choices of the scale parameter in C3080, with the auxiliary column now chosen as above.

There is an additive integral automorphism \(T=I+N\) on finitely supported columns, independent of \(n\), satisfying (1) at every \(n\) and with \(N^2=0\).
It induces the identity on the quotient killing \(V\).
There are increasing finite coordinate spaces containing the inputs and outputs through \(n\), preserved by the map and its inverse.
On each such space of dimension \(l_n\) the restriction \(T_n\) is unimodular and
\[
             \|T_n\|=\|T_n^{-1}\|\asymp H_n
                  \asymp\inf_{T'}\|T'\|,                              \tag{2}
\]
where the infimum is over arbitrary real linear maps satisfying (1) at \(n\).
The comparison depends only on \(k,b\).
The finite spaces will be chosen explicitly by supports.
One may add identity coordinates when comparing finite matrices.
We claim no bounded action of the infinite automorphism on the Hilbert space.

### Two positions

Use the arithmetic tensor functionals of C3080 at any fixed distance \(d\ge0\), scale \(\lambda>0\), and put \(p=\lambda/(d+\lambda/2)\).
For a unimodular integral comparison \(Y\) on any finite coordinate space of dimension \(l\) containing the required columns, define
\[
            E_p(Y)=\exp\left(\frac{P_\infty(Y)}{d+\lambda/2}\right)-l.
\]
Every such comparison has \(\mathscr H(Y)=P_w(Y)=d\log l\) at every finite place \(w\).
At infinity
\[
              E_p(T_n)=E_p(T_n^{-1})\asymp H_n^p
                            \asymp\inf_Y E_p(Y).                       \tag{3}
\]
Here the infimum imposes (1) at \(n\).
Its lower estimate even holds for real matrices of absolute determinant one, using \(\sum_i\sigma_i^p-l\) with the ordinary singular values in place of \(E_p\).

Consequently the expression
\[
           \sum_{r\ge0}(1+r)^q n\rho^{-2n} E_p(T_n)^{2/p},
                    \qquad n=4^r,                                     \tag{4}
\]
is comparable to \(1+J_q(B)\) for every \(q>0\), also with the infimum in (3).
The constants in (3) and (4) may also depend on \(p\) and in (4) on \(q\).
They are effective for positive rational \(p\) at \(q=1\).
Thus the omitted logarithmic determinant questions on any group or class are equivalent to finiteness of (4) individually and to boundedness at fixed input budgets respectively, at \(q=1\).
The zero input needs no test.
These conclusions give no general upper bound on the resulting series.

## Argument

### Polynomial columns

Put \(Q_0=1\) and \(Q_j(x)=2T_j^{\rm Ch}((h+2-x)/2)\) for \(j\ge1\), where \(T_j^{\rm Ch}(\cos t)=\cos(jt)\).
They have integer coefficients and unit leading coefficients up to sign by the cosine recurrence, using \(2\) as the initial constant in the recurrence before resetting \(Q_0\) to one.
Write \(U_j(B)=Q_j(D_B)X_B\).
The change from monomials is triangular with unit diagonal up to signs.
The parameter interpretation in (1) uses only the polynomial interpolation of C3082 and hence still holds.

We need the uniform estimates
\[
  \|U_j(0)\|_2\asymp 1,\qquad
  \|U_j(B)\|_2\asymp H_{j+1},\qquad
  \frac{H_{i+1}}{H_n}\le \rho^{-(n-i-1)}(n-i)^{3/4}
                       \quad(0\le i<n).                               \tag{5}
\]
Indeed the only positive eigenvalue of \(D_0\) in each central fiber is
\(S=h+2-z^2-z^{-2}\), between \(h\) and \(h+4\).
The last column of \(U_j(0)\) is \(Q_j(S)u\), the other columns being zero.
Here \(Q_j(S)=z^{2j}+z^{-2j}\) for \(j>0\), proving the first comparison.
The last inequality follows by monotonicity of \(F_a\) and \(n/(i+1)\le n-i\).

For the middle estimate of (5), the multiplier and inverse used in C3013 still have norms at most \(1+3\sqrt h\), since the first \(h-1\) entries of \(u\) have modulus one and \(1\le |u_h|\le3\).
Thus the proof of C3082 (5) applies unchanged to these \(D_B\).
It uses only the ordered comparison with the squared chordal multiplier on \(B\), the padding, the last unit and the nonzero integral norm bound.
Explicitly, for every fixed \(c>0\) the trace of \(D_B e^{-cnD_B}\), even restricted to \([0,h/2]\), compares in both directions with \(n^{-3/2}F_{\sqrt n}\).
Now the spectrum lies in \([0,h+4+4b^2]\).
On \([0,h/2]\) the function \(a(x)=\operatorname{arcosh}((h+2-x)/2)\) has \(a(0)=\log\rho\) and \(a(0)-a(x)\asymp x\).
Thus \(|Q_{n-1}(x)|^2\) there is bounded above and below by constant multiples of \(\rho^{2n}e^{-cnx}\), with possibly different positive \(c\)'s, by the hyperbolic formula of C3082.
On the remaining interval the absolute affine argument is at most \(\max(1+h/4,1+2b^2)<1+h/2\), so the upper estimate extends to it after decreasing its \(c>0\).
Integrating against \(x\) times the spectral law proves (5).
In particular \(H_n\) is bounded away from zero since \(F_{\sqrt n}\ge b^{-3}\).
Testing the last polynomial column already gives the lower norm bound of (2) for every comparison.

### An integral shear

Let \(f_i\) take the coefficient at the identity of \(G\) and exponent \(2i\) of \(z\) in position \((1,h)\), **after** killing the entire factor \(V\).
This is an integer linear functional on finitely supported columns.
The explicit column for zero input gives \(f_i(U_j(0))=\delta_{ij}\), including \(i=0\).
Since killing \(V\) makes the two inputs agree, \(f_i(U_j(B))=\delta_{ij}\) as well.
Define
\[
              N=\sum_{i\ge0} (U_i(B)-U_i(0)) f_i .
\]
On each finitely supported column only finitely many functionals contribute.
Thus \(N^2=0\), its image vanishes in the quotient and \(I-N\) is the inverse of \(I+N\).
This proves (1).

Let the finite coordinate space be spanned by the union of the supports of \(U_j(B),U_j(0)\) for \(0\le j<n\).
All its \(z\) exponents are at most \(2n-1\), so only \(i<n\) act and the space is invariant in both directions.
Moreover the restriction of \(f_i\) has norm at most \(\sqrt{2(n-i)+1}\).
To see this write \(D_B=D_0+E\), where \(E\) is independent of \(z\) with \(v\) exponents of absolute value at most one.
In an expansion of \(D_B^j X_B\) a term with \(l\) occurrences of \(E\) has height at most \(2(j-l)+1\) and absolute \(v\) exponent at most \(l+1\).
Thus to reach height \(2i\) for \(j<n\) one needs \(l\le j-i\) and the exponent lies between \(-(n-i)\) and \(n-i\).
All \(V\) labels are powers of \(v\).
With the other coordinates fixed this gives the claimed bound by Cauchy–Schwarz.
These estimates apply also to all the lower degree terms in \(Q_j\).

The summand at \(i=n-1-t\), \(0\le t<n\), has norm at most
\[
                     C H_n (1+t)^2 \rho^{-t}
\]
by (5).
In particular the sum has norm at most \(C' H_n\).
For its \(j\)-th singular value \(\sigma_j\), in decreasing order starting with one, discard the first \(j-1\) terms in order of increasing \(t\).
On the kernel of those terms the remaining sum bounds the norm, giving
\[
                       \sigma_j\le C'' H_n \rho^{-(j-1)/2}.            \tag{6}
\]
The bound follows by summing the geometric tail with its polynomial factor.
This proves the upper norm estimate for \(T_n\) and its inverse.

### Cost after subtracting the identity contribution

For unimodular matrices the finite and geometric values and the formula
\(E_p(Y)=\sum_i\sigma_i(Y)^p-l\) follow directly from C3080 (2), (4).
For any real comparison of absolute determinant one, the largest singular value \(s\) is at least a constant times \(H_n\).
It also satisfies \(s^2\ge 1+2/(h+2)\) because (1) at \(j=0\) compares \(X_0\) with \(X_B\), whose squared coefficient norms are \(h+2\) and \(h+2+2\|B\|_2^2\).
Use \(z^p-1\ge p\log z\) on the other singular values, whose product is \(1/s\).
This gives
\[
           \sum_i\sigma_i(Y)^p-l\ge s^p-1-p\log s\ge c_{p,h}s^p.
\]
Indeed \(1-(1+u)e^{-u}\) is positive and increasing for \(u=p\log s>0\).

On the finite space the range of \(N\) lies in its kernel.
Its nonzero singular values \(\sigma_j\) therefore give orthogonal two-dimensional blocks of \(I+N\) of the form
\(\left(\begin{smallmatrix}1&\sigma_j\\0&1\end{smallmatrix}\right)\), with identity on the complement, by choosing left and right singular vectors in the orthogonal final and initial spaces.
The inverse has the same singular values by changing one sign in each block.
For each block the singular values are \(w,w^{-1}\), \(1\le w\le1+\sigma_j\).
The contribution \(w^p+w^{-p}-2\) is at most \(C_p \sigma_j^p\).
For \(\sigma_j\ge1\) use the upper bound on \(w\).
For \(\sigma_j\le1\) use \(\log w\le\sigma_j\), the quadratic bound for \(\cosh(p\log w)-1\) on this interval and \(0<p\le2\).
Summing (6) to the power \(p\) now gives the upper estimate of (3).
All comparisons are effective at the stated parameters.
Finally (4) follows by the summation in C3082 (3), since after scaling the summand compares with \(2^{-r}(1+r)^q F_{2^r}\).
The conclusion concerns exact integral changes of basis and their real cost.
The estimates still require control of that cost after the exponential factor is removed.

## Current assessment

[Selected decision](#decision-reviewed-integral-shear)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:45 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A simultaneous integral shear attaining the real optimum through each cutoff up to constants, equal inverse costs and a sharp lower bound for archimedean excess among determinant-one comparisons. |
| argument | [Argument](#argument) | One nonconstant entry, exterior polynomial responses, coefficient recovery after killing the auxiliary group, singular estimates by summable rank one terms and the two-position formula. |
| dependency | [C3082](Yin_C_A3082_v1.md#decision-reviewed-exterior-comparison) | Interpolation, exterior comparison including the argument for (5), and weighted summation. |
| dependency | [C3080](Yin_C_A3080_v1.md#decision-reviewed-two-points) | Two-position formulas (2) and (4) and the scaling parameter interpretation. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Auxiliary group and column multiplier with bounded inverse. |

### Decision reviewed-integral-shear

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:49 |
| status | proved |
| reason | Coefficient extraction after killing the auxiliary group gives a square-zero correction on the whole module. Its rank-one terms have a geometric norm bound, giving the same optimal scale for both directions on the prescribed finite spaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A simultaneous integral shear attaining the real optimum through each cutoff up to constants, equal inverse costs and a sharp lower bound for archimedean excess among determinant-one comparisons. |
| argument | [Argument](#argument) | One nonconstant entry, exterior polynomial responses, coefficient recovery after killing the auxiliary group, singular estimates by summable rank one terms and the two-position formula. |
| dependency | [C3082](Yin_C_A3082_v1.md#decision-reviewed-exterior-comparison) | Interpolation, exterior comparison including the argument for (5), and weighted summation. |
| dependency | [C3080](Yin_C_A3080_v1.md#decision-reviewed-two-points) | Two-position formulas (2) and (4) and the scaling parameter interpretation. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Auxiliary group and column multiplier with bounded inverse. |
| review | [R3078](../audits/reviews/Yin_R_A3078_v1.md#finding) | Independent review of the changed auxiliary column, finite restrictions, singular tail estimate, real and integral optima and the weighted sum. |
