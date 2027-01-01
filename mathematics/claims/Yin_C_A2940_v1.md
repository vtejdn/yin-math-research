---
author: Yin
---

# Recovering a formal parameter from the stationary series and one rational function

For Yin on 1 January 2027 UTC along [S117](../strategies/Yin_S_A0117.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), agent-S examined a rational function constant on the fibers of the moment or determinant series at nineteen.
The key ingredients were comparison of common factors across disks, separation of roots with the same residue and a test at two successive valuation levels.
I use rationality of the coefficients of the common factor to recover the parameter even without a unit linear term in the substituted series.
This also gives a test for every nonzero integral power of the determinant and applies at all thirteen primes of [C2936](Yin_C_A2936_v1.md#decision-reviewed-analytic-changes).

## Statement

### A local inverse using two functions

Let \(q=-8\) and use the symmetric stationary law \(X^2\sim1-(1-X)^2/8\) of [C2218](Yin_C_A2218_v1.md#a-single-law), with \(M_n=\mathbb E X^{2n}\).
Write
\[
 F(x)=\sum_{n\ge0}M_n x^n,\qquad
 D(x)=\exp\left(-\sum_{n\ge1}M_n x^n/n\right),\qquad f=F-1.
\]
Also put
\[
             g(x)=-\log D(x)=\sum_{n\ge1} M_n x^n/n.
\]
Let \(p\) belong to
\[
        S=\{3,19,43,73,89,113,127,139,163,193,233,251,283\}.
\]
Write \(r\) for the order of \(q\) modulo \(p\) and define
\[
  \delta=v_p(1-q^r),\qquad h=(p-1)/r,\qquad
                  R=p^{-\delta/r+1/(p-1)} .
\]
Thus \(\delta=2,\ r=1\) at three, and \(\delta=1,\ r\ge3,\ h\ge4\) elsewhere in \(S\).
Use \(|p|_p=p^{-1}\), writing \(|\cdot|\) locally for this absolute value.
For a rational power \(s>0\) of \(p\), use the [closed and open disk rings and their fraction fields](Yin_C_A2937_v1.md#two-disks) of C2937, here with coefficients in \(\mathbb Q_p\).
Write \(\mathcal A_s(x),\mathcal M_s(x)\) for the closed disk ring and field in \(x\), and \(\mathcal A_{<1},\mathcal M_{<1}\) for the ones on the open unit disk.
Use the coefficient norms of C2936.

Take \(\psi=f\) or \(g\) and an arbitrary nonconstant \(A\in\mathbb Q_p(x)\).
For **each** \(0<s<R\) as above, put \(M=|\psi|_s\).
Under the embedding \(w\mapsto\psi(x)\),
\[
                 \mathcal M_s(x)=\mathcal M_M(w)(A(x)).              \tag{I}
\]
In particular suppose \(Z\in t\mathbb Q_p[[t]]\) is nonzero and
\[
              A(Z)\in\mathcal M_{<1}(t),\qquad
              \psi(Z)\in\mathcal A_{<1}(t).
\]
Then
\[
            Z\in\mathcal A_{<1}(t),\qquad
                         \sup_i |[t^i]Z|\le R .                     \tag{II}
\]
There is no convergence assumption on \(Z\).
For \(g\) the second hypothesis follows if \(D(Z)^k\in\mathbb Z_p[[t]]\) for **any** integer \(k\ne0\), including those divisible by \(p\).

For example, at \(p\in S\setminus\{3\}\), no nonconstant rational \(A\) is formally \(H(f(x))\) or \(H(D(x)-1)\) for any \(H\in\mathcal A_{<1}\).
Indeed use the formal compositional inverse of \(f\) or \(D-1\) for \(Z\).
Its linear coefficient is \(\pm9/7\), a unit, whereas (II) gives a strict bound below one.

### The rational auxiliary function in arithmetic holonomy

Put \(P_*=\prod_{p\in S\setminus\{3\}}p=5513062036097587007546911\).
Let \(c\in\mathbb Q^\times,\ \chi\in t+t^2\mathbb Q[[t]]\), let \(a\in\mathbb Q(x)\) be nonconstant and regular at zero, and let \(k\) be a nonzero integer.
Suppose \(a(\chi)\) and at least one of
\[
                       k F(c\chi),\qquad D(c\chi)^k
\]
have integral Taylor coefficients.
Let \(k_0\) be the largest positive divisor of \(|k|_\infty\) supported outside \(S\).
Then
\[
                \frac{7k_0 c}{9P_*}\in\mathbb Z\setminus\{0\}.       \tag{III}
\]
For a holomorphic map \(\phi\) of the open complex unit disk to \(\mathbb C\), fixing zero, with either \(F(c\phi)\) or \(D(c\phi)\) algebraic over the meromorphic functions on the disk, one has
\[
                     |\phi'(0)|<\frac{35 k_0}{3P_*}.                \tag{IV}
\]
This excludes the direct simultaneous hypotheses of [Calegari, Dimitrov and Tang, Theorem 2.0.1, p. 9](../literature/pdf/CDT25--author.pdf#page=9) for either indicated scaled series when \(k_0\le 3P_*/35\), in particular when \(k=1\).
The theorem requires a nonconstant rational auxiliary function and a complex derivative of absolute value greater than one.
That theorem imposes no convergence hypothesis on the formal change at the indicated primes.
Only those hypotheses are compared here.

The result does not exclude arbitrary \(k_0\), or settle whether almost all primes admit integral moments or an integral fixed power of the determinant.
Such integrality alone supplies no common change of variable with the properties above.
The group realization and the two torsion-free determinant questions remain open.

## Argument

### A polynomial common to the two fiber equations

By [C2301 (3)–(6) and its table](Yin_C_A2301_v1.md#statement),
\[
                v_p(M_n)\ge v_p(n!)-\delta\lfloor n/r\rfloor ,
\]
with equality for \(r\mid n\).
Using \(v_p(n!)=(n-s_p(n))/(p-1)\) by counting multiples, where \(s_p\) denotes the base \(p\) digit sum, we obtain convergence of both \(f,g\) at all \(s<R\).
Indeed \(s_p(n)\) and \(v_p(n)\) are \(O(\log(n+1))\).
Write \(n_s\) for the largest index attaining \(M=|\psi|_s\).
It is positive.

In the algebra of restricted series on the closed bidisk \(|y|\le s,\ |w|\le M\) use the maximum coefficient norm with weights \(s^i M^l\) on \(y^i w^l\).
It is multiplicative by scaling to radius one after extending constants, normalizing the two series to norm one, then multiplying their nonzero polynomial reductions.
It is complete by taking coefficient limits and using the uniform tail estimate.
The series \(\psi(y)-w\), divided by the coefficient at \(y^{n_s}\), has a monic polynomial truncation through degree \(n_s\) of norm \(s^{n_s}\) and a tail of strictly smaller norm.
For an input of norm \(L\), division in \(y\) by this truncation gives remainder of norm at most \(L\) and quotient of norm at most \(L/s^{n_s}\).
Indeed each step of monic division on polynomials respects these bounds, since the coefficient at \(y^i\) of the divisor has norm at most \(s^{n_s-i}\).
Pass to restricted series by continuity.
Now use the geometric correction of [C2937](Yin_C_A2937_v1.md#division-on-a-closed-disk) for the tail.
All these operations stay over \(\mathbb Q_p\), without a scaling constant in that field.
Dividing \(y^{n_s}\) gives first quotient one with subsequent change of norm less than one.
Consequently
\[
           \psi(y)-w=U_s(w,y)P_s(w,y)
\]
where \(U_s\) is a unit, \(P_s\) is monic of degree \(n_s\) in \(y\) with coefficients in \(\mathcal A_M(w)\), and \(|P_s|=s^{n_s}\).
Here \(U_s/[x^{n_s}]\psi(x)\) is the inverse of the quotient in the normalized division of \(y^{n_s}\), so it differs from one by an element of norm less than one.

Substitute \(w=\psi(x)\).
This is bounded since \(|\psi|_s=M\), and injective on the coefficient ring by positive order at zero.
We have a monic polynomial \(W_s(x,y)=P_s(\psi(x),y)\) of the same degree, associated to \(\psi(y)-\psi(x)\) on the bidisk of radius \(s\).
For \(|\lambda|=s\), the reduction of
\(\lambda^{-n_s}W_s(\lambda u,\lambda v)\) is the reduction of
\[
                \frac{\psi(\lambda v)-\psi(\lambda u)}
                      {\lambda^{n_s}[x^{n_s}]\psi(x)} .
\]
A monic polynomial in \(y\) of degree \(d\) and bidisk norm \(s^d\) has unique division with remainder of degree below \(d\).
Indeed after scaling to radius one its monic normalization reduces to a polynomial still monic of degree \(d\).
A nonzero analytic multiple, scaled to norm one, must reduce to a polynomial of degree at least \(d\) in \(v\).

Write \(A=a_1/a_2\) in relatively prime polynomials and put
\[
 C(x,y)=a_1(y)a_2(x)-a_1(x)a_2(y).
\]
Take the monic greatest common divisor \(G_s\) of \(C,W_s\) in the variable \(y\) over the fraction field of the one-variable disk algebra in \(x\) over \(\mathbb Q_p\).
Put \(d_s=\deg_y G_s\).
The coefficients of \(G_s\) and the monic complementary factor of \(W_s\) belong to the disk algebra.
Indeed they are integral over it as symmetric polynomials in subsets of roots of a monic polynomial.
For the integral closure assertion, a quotient of two restricted series with a pole on the disk cannot satisfy a monic relation there by comparing the pole orders.
In the absence of poles the quotient is analytic by scalar preparation and cancellation of polynomial factors as in C2937, after a finite splitting extension if needed.
Its power series coefficients remain in \(\mathbb Q_p\) by formal division.
In scaled coordinates the two monic factors have norm one since each has norm at least one and their product has norm one.
Division of \(C\) by the monic \(G_s\) also has coefficients in the disk algebra.
Thus the normalized reduction of \(G_s\) divides both normalized reductions, scaling \(C\) separately to norm one.

If \(0<t<s\) are two allowed radii then \(W_t\) divides \(W_s\) over the smaller disk.
Indeed both represent the difference there up to analytic units, and uniqueness of division by \(W_t\) gives zero remainder in polynomial division.
The same reasoning applies after a finite extension of constants, which preserves monic greatest common divisors by the Bézout identity.
Consequently \(G_t\) divides \(G_s\) after restriction and \(d_t\le d_s\).

### Leading terms at radii increasing to the boundary

First take \(\psi=f\).
At the radii
\[
        s_j=R p^{-1/(p^j(p-1))},\qquad j\ge1 ,
\]
the base-\(p\) logarithm of \(|M_n|s_j^n\) is at most
\[
                 \frac{s_p(n)-n/p^j}{p-1}-\delta\{n/r\},
\]
where braces denote fractional part.
The digit weights in the numerator are positive below position \(j\), zero at \(j\) and negative above it.
Hence the maximum is attained precisely at
\[
 n=k p^j-1,\qquad k=1,1+r,\ldots,p.
\]
These indices have greatest common divisor \(r\), since the first is \(p^j-1\) divisible by \(r\) and their spacing is \(rp^j\).
None is divisible by \(p\).
In particular \(\log_p |f|_{s_j}=j-(1-p^{-j})/(p-1)\) tends to infinity.

Replace \(a_1\) by \(a_1-c_0 a_2\) if necessary to give the two polynomials different dominant exponents near \(R\) from below.
In fact each polynomial has one such exponent on a sufficiently short interval by finiteness.
If they coincide, cancel that coefficient, leaving a nonzero polynomial.
This does not change \(C\).
At all sufficiently late \(s_j\) the normalized reduction of \(C\) is therefore proportional to \(v^a u^b-u^a v^b\) for distinct \(a,b\).
The normalized reduction of \(W_{s_j}\) has the form \(P_j(v)-P_j(u)\) with exactly the exponents just listed in \(P_j\).
It has neither axis as a factor.
The only possible common lines over an algebraic closure have \(v=\zeta u,\ \zeta^r=1\), by the greatest common divisor of those exponents.
Each occurs with multiplicity one in the difference since \(P_j'(\zeta u)\ne0\).
These lines exhaust the possible common factors by the binomial form of the other reduction.
Since the normalized factor stays monic, this bounds its degree in \(v\).
Thus for \(f\) we have \(d_s\le r\) on every smaller disk by monotonicity.

### Repeated residues for the logarithm

We prove \(d_s\le r\) for \(\psi=g\) as well.
Use the same \(s_j\) with \(j\ge1\) and choose scalars
\[
 \theta^{p-1}=p,\qquad \rho=\theta^{\delta h-1},\qquad
 \eta_j^{p^j}=\theta,\qquad \lambda_j=\rho\eta_j .
\]
Thus \(|\rho|=R,\ |\lambda_j|=s_j\).
The digit estimate is now
\[
 \log_p\left(|M_n/n|s_j^n\right)
 \le\frac{s_p(n-1)+1-n/p^j}{p-1}-\delta\{n/r\}.                         \tag{1}
\]
This follows immediately from the bound for \((n-1)!\), with equality for \(r\mid n\).
The maximizing digits below position \(j\) in \(n-1\) are all \(p-1\), with none above position \(j\).
Maximizing the digits of \(n-1\) gives \(|g|_{s_j}=p^j\), with dominant indices \(n=k p^j,\ 1\le k\le p,\ r\mid k\).
Thus the binomial comparison with the normalized reduction of \(C\) at all sufficiently late \(s_j\) again gives only the lines \(v=\zeta u,\ \zeta^r=1\), since the greatest common divisor of the indices is \(rp^j\) and the residue field has characteristic \(p\).
The difference again has neither axis as a factor, but now the lines could have multiplicities.

Work at the generic point \(x=\lambda_j u\) with the Gauss valuation on the field of fractions of the disk algebra over \(\mathbb Q_p(\eta_j)\).
Here \(u\) has norm one and transcendental residue over \(\mathbb F_p\) by the polynomial norm.
The coefficient field has residue field \(\mathbb F_p\) and discrete valuation since the powers of \(\eta_j\) below its defining degree \(p^j(p-1)\) have distinct valuations modulo one and span the coefficient field.
The Gauss valuation has the same value group.
Extend to a splitting field of \(G_{s_j}(x,y)\) by [The26b U001](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation), then take a completion for evaluating convergent series.
Every root \(Y\) has \(|Y|=s_j\), with \(\overline{Y/\lambda_j}=\zeta\bar u\), by the normalized monic factorization and the lines above.
The roots are distinct.
Indeed at any root of \(C\) we have \(A(Y)=A(x)\), since a zero of the denominator cannot be a zero of the relatively prime numerator.
A repeated root would satisfy \(A'(Y)=0\), making \(Y\) algebraic over the constants, contrary to transcendence of \(A(x)\).
Also \(g(Y)=g(x)\) by preparation.

Suppose two distinct roots \(Y,Z\) have the same normalized residue.
Write \(T=Z/Y-1\), so \(0<|T|<1\).
I first show that
\[
                              |T|=|\eta_j|.                           \tag{2}
\]
Consider
\[
 g(Y(1+T))-g(Y)=
     \sum_{n\ge1}\sum_{l=1}^n
                 \frac{M_n}{n}\binom nl Y^n T^l.                    \tag{3}
\]
At \(|T|=|\eta_j|\) the largest magnitude of individual terms is \(p^j|\theta|\).
The full list attaining it is
\[
 \begin{array}{ll}
 l=p^j,\quad n=k p^j,                    & k=r,2r,\ldots,p-1,\\
 l=p^a,\quad n=k p^j-p^a,\quad 0\le a<j,& k=1,1+r,\ldots,p .
 \end{array}                                                       \tag{4}
\]
In fact for \(l\ge p^j\) use \(|g|_{s_j}=p^j\) and \(|\eta_j|^{p^j}=|\theta|\), with \(\binom{k p^j}{p^j}\equiv k\bmod p\) by binomial expansion.
The endpoint \(k=p\) in the preceding digit maximum occurs only for \(p=3\) and its binomial coefficient vanishes modulo \(p\), so it contributes no term to (4).
For \(l<p^j\), terms with \(v_p(l)<v_p(n)\) lose at least one full factor of \(p\) by \(\binom nl=(n/l)\binom{n-1}{l-1}\).
Otherwise \(a=v_p(n)\le v_p(l)<j\).
Among such \(n\), digit \(a\) of \(n-1\) is at most \(p-2\).
Compared with the unrestricted maximum in (1), the loss is at least \((1-p^{a-j})/(p-1)\).
Taking \(l\ge p^a\) gives the claimed bound.
Equality requires \(l=p^a\), all the other lower digits maximal, higher digits zero and \(r\mid n\), giving the second line of (4).
Here \(\binom n{p^a}\equiv-1\bmod p\) by the digit at \(a\) of \(n\).

At each listed \(l\) the coefficient in (3) attains its predicted norm since the corresponding distinct powers of \(Y/\lambda_j\) cannot cancel in the residue field.
The sums converge since all binomial coefficients have norm at most one and the \(n\)-terms tend uniformly to zero.
For smaller nonzero \(|T|\), the linear term therefore dominates strictly.
For larger \(|T|<1\) the term at \(l=p^j\) dominates those below it, and those above it by the common coefficient bound \(p^j\).
Since (3) is zero, this proves (2).

### A finite set of residues and the block recurrence

Put \(U=\rho T/Y\), so \(|U|=1\).
The nonzero polynomial
\[
                       C(Y,Y(1+YU/\rho))
\]
vanishes at this pair.
Its coefficients before evaluation are fixed in \(\mathbb Q_p(\theta)\).
In the scaled variable \(w=Y/\lambda_j\), for all sufficiently late \(j\) its norm-one normalization reduces to \(w^m B(\bar U)\) with a fixed nonzero polynomial \(B\) over the residue field, writing the variables in the reduction by their residues.
Indeed, among the finitely many powers of \(Y\), weighted by the maximum coefficient norm of the accompanying polynomial in \(U\), one fixed power \(m\) strictly dominates for \(s_j\) sufficiently close to \(R\) from below.
Divide by \(\lambda_j^m\) times a coefficient of maximum norm at that power.
Consequently \(\bar U\) belongs to a fixed finite set of nonzero elements algebraic over \(\mathbb F_p\), whereas \(\bar w\) is transcendental over these elements.

Substitute \(T=YU/\rho\) into (3), multiply by \(p^j/\theta\) and reduce.
By (4) the resulting polynomial in \(\bar w\) has powers \(n+l=k p^j\).
Its coefficient at \(\bar w^{p^j}\) must vanish.
Only the second line of (4) with \(k=1\) occurs, and \(\eta_j^{p^j}=\theta\).
Using \(\binom n{p^a}\equiv-1\bmod p\), we get
\[
 \sum_{a=0}^{j-1}\beta_{j,a}\bar U^{p^a}=0,\qquad
 \beta_{j,a}=-\overline{p^j\rho^n M_n/n},\qquad n=p^j-p^a.          \tag{5}
\]

To evaluate (5), let \(H_*\) denote the polynomial called \(H\) in [C2301 (4)](Yin_C_A2301_v1.md#statement) at the chosen prime.
Use the nonzero periodic sequence in the prime field
\[
 d_i=\frac{r H_*(ri)}{(1-q^r)/p^\delta},\qquad
 C_*=\prod_{i=1}^{p}d_i,\qquad E_*=\prod_{i=1}^{h}d_i .
\]
Here \((1-q^r)/p^\delta\) is a unit, and nonvanishing follows from C2301 (5)–(6) at the tabulated prime.
After changing the normalization from \((1-q^r)^{n/r}\) to \(p^{\delta n/r}\), that recurrence gives for \(r\mid n\)
\[
                 \overline{p^{\delta n/r}M_n/n!}=\prod_{i=1}^{n/r}d_i .
\]
For \(n=p^j-p^a\) we have
\[
 \rho^n=p^{\delta n/r-n/(p-1)},\qquad
 v_p(n!)=n/(p-1)-(j-a),\qquad n/p^a\equiv-1\bmod p .
\]
The unit part of \(n!\) reduces to \((-1)^{j-a}\).
Indeed, in complete blocks of \(p\) the nonmultiples have product \(-1\) modulo \(p\) by pairing inverses.
Iterating on the multiples shows that the unit part is \((-1)^{v_p(n!)}\) times the product of the factorials of the digits.
Here \(v_p(n!)=\sum_{i=a}^{j-1}(p^i-1)\) is even, and \(j-a\) digits equal \(p-1\) with all others zero.
Thus
\[
                      \beta_{j,a}=(-1)^{j-a}\prod_{i=1}^{n/r}d_i .
\]
Since \(n/r=h\sum_{i=a}^{j-1}p^i\), grouping into periods of length \(p\) gives, with \(\mu=-C_*^h\),
\[
 \beta_{j,0}=\mu^j E_* C_*^{-h},\qquad
 \beta_{j,a}=\mu^{j-a}\quad(1\le a<j).
\]
For \(a>0\) there are \(h\sum_{i=a}^{j-1}p^{i-1}\equiv h(j-a)\bmod (p-1)\) whole periods.
For \(a=0\) we have \(h\) more terms after the \(h\sum_{i=1}^{j-1}p^{i-1}\) full periods, giving the factor \(E_*\).

Choose \(j\) arbitrarily large with \(j-1\) divisible by \(p(p-1)\) times a common Frobenius period of all the nonzero roots of \(B\).
Such a period exists because those roots belong to a finite field.
For any of them (5) divided by \(\mu^j\) would read
\[
             E_* C_*^{-h}\bar U+
                 \sum_{a=1}^{j-1}\mu^{-a}\bar U^{p^a}=0 .
\]
The sum is zero because it comprises a multiple of \(p\) whole periods.
The first term is nonzero.
Thus there are no two roots with the same normalized residue at these arbitrarily late \(s_j\).
At most \(r\) residues were available, so monotonicity gives \(d_s\le r\) everywhere as required.

### Descent from the larger radius

We have \(d_s\le r\) for either series, and \(y-x\) is always a factor of \(G_s\) by setting \(y=x\).
This gives \(G_s=y-x\) at \(p=3\).
For \(p\ne3\) put \(s_0=p^{-1/r}\), \(\pi^r=p\).
Take any \(s_0<s<R\), and set \(d=d_s\).
Write \(c_{ij}=[x^iy^j]G_s\).
The norm bound on the monic factor gives
\[
                        |c_{ij}|\le s^{d-i-j}.
\]
For \(i+j<d\), the coefficients lie in \(\mathbb Q_p\), so \(|c_{ij}|\le p^{-1}\le s_0^{d-i-j}\).
The second inequality is strict unless \(i=j=0,\ d=r\), where \(c_{00}=0\) by the diagonal factor.
If \(i+j>d\), the bound with \(s\) is strictly smaller than \(s_0^{d-i-j}\).
Thus
\[
                  G(u,v)=\pi^{-d}G_s(\pi u,\pi v)
\]
has norm one, and its reduction is homogeneous of total degree \(d\), monic in \(v\).
It divides \(\psi(\pi v)-\psi(\pi u)\) in restricted series by restriction from the larger disk.
At \(s_0\) the norm of the difference is one by the factorial bound with equality at multiples of \(r\) through \(p-1\).
Thus the analytic quotient has norm one as well.

Work in \(\mathbb Q_p(\pi)\), with residue field \(\mathbb F_p\) and valuation ideal generated by \(\pi\), by the distinct valuations modulo one of \(1,\pi,\ldots,\pi^{r-1}\).
We have
\[
               \psi(\pi u)=P(u^r)+\pi u P_1(u^r)\pmod{\pi^2} .
\]
For \(a_n=[x^n]\psi\), the two polynomials reduced modulo \(p\) are
\[
      P(z)=\sum_{k=1}^h \overline{p^k a_{kr}} z^k,\qquad
      P_1(z)=\sum_{k=0}^h \overline{p^k a_{kr+1}} z^k .
\]
Indeed \(v_p(a_n)+\lfloor n/r\rfloor\) is at least \(v_p(n!)\) for \(f\) and \(v_p((n-1)!)\) for \(g\).
All terms of degree greater than \(p\) vanish in these two layers, as do terms in other residue classes of the degree modulo \(r\).
The coefficient at \(p\) vanishes for \(f\).
We have \(\deg P=h,\ P'(0)\ne0\) since all \(kr\) here are below \(p\).
Use arbitrary integral lifts of the polynomials in the congruence since \(r\ge3\).

Taking the lowest homogeneous terms of the reduction of the difference, we see that \(\bar G\) divides \(v^r-u^r\) since \(P'(0)\ne0\).
If \(d>1\), it has a factor \(v-\zeta u\) for some nonidentity \(r\)-th root \(\zeta\in\mathbb F_p\), as \(q\) has order \(r\) and \(r\mid p-1\).
The reduced quotient of the difference by \(\bar G\) is
\[
       \frac{v^r-u^r}{\bar G(u,v)}
                    \frac{P(v^r)-P(u^r)}{v^r-u^r}.
\]
At \(v=\zeta u\) this gives a nonzero constant times \(u^{r-d}P'(u^r)\), since the \(r\) linear factors are distinct.
In the original identity substitute \(v=\tilde\zeta u\) for an integer lift, divide by \(\pi\) and reduce modulo \(\pi\).
The factor \(G(u,\tilde\zeta u)\) is divisible by \(\pi\), while \(\tilde\zeta^r=1\bmod p\) makes the first layer of the difference zero modulo \(\pi^2\).
Consequently \(P'(u^r)\) divides \((\zeta-1)uP_1(u^r)\).
Restricted series reduce to polynomials, and \(P'(0)\ne0\).
Dividing \(P_1\) by \(P'\) with remainder before substituting \(u^r\) yields
\[
                                  P'\mid P_1 .                       \tag{6}
\]

### The two coefficient tests

For \(f\) we have \(\deg P_1\le h-1\), so (6) requires that the coefficient of \(z\) in \(P_1/P'\) vanish.
For \(g\) we have \(\deg P_1\le h\), so the coefficient of \(z^2\) must vanish.
Call these two coefficients \(F_1,G_2\), respectively.
They can be computed without the coefficient at \(p\), since \(3r\le3(p-1)/4\).
For \(0\le n\le3r\) put \(u_n=p^{\lfloor n/r\rfloor}M_n\bmod p\), with \(u_0=1\), and write \(b_i=u_{ir}\).
For \(1\le n\le3r\), set \(l=r\lfloor(n-1)/r\rfloor\).
The row from [C2301 (1)](Yin_C_A2301_v1.md#statement) is
\[
 \frac{1-q^n}{p^{[r\mid n]}}u_n
      =\sum_{i=l}^{n-1}
         \left((-1)^{n-i}q^n\binom ni-\binom{2n}{2i}\right)u_i .
\]
Here the bracket is one for divisibility and zero otherwise.
Multiplying the recurrence by \(p^{\lfloor(n-1)/r\rfloor}\) kills the earlier terms, and the divisor on the left is a unit since \(\delta=1\) and \(n<p\).
For \(f\) take the power series quotient of the lists
\[
                 (u_1,u_{r+1}),\qquad (b_1,2b_2),
\]
and for \(g\) take those of
\[
        \left(u_1,\frac{u_{r+1}}{r+1},\frac{u_{2r+1}}{2r+1}\right),
                 \qquad (b_1/r,b_2/r,b_3/r) .
\]
These are the initial coefficients of \(P_1,P'\) above.
The [exact computation in J24](../computations/programs/Yin_J_A0024/readme.md#reproduction) gives the following residues.

| \(p\) | \(r\) | \(b_1\) | \(b_2\) | \(b_3\) | \(F_1\) | \(G_2\) |
| --- | --- | --- | --- | --- | --- | --- |
| 19 | 3 | 14 | 13 | 8 | 2 | 9 |
| 43 | 7 | 32 | 41 | 23 | 34 | 32 |
| 73 | 6 | 25 | 36 | 61 | 8 | 31 |
| 89 | 22 | 65 | 73 | 58 | 28 | 8 |
| 113 | 28 | 80 | 58 | 37 | 55 | 79 |
| 127 | 14 | 90 | 44 | 101 | 38 | 75 |
| 139 | 23 | 75 | 76 | 131 | 75 | 124 |
| 163 | 27 | 68 | 21 | 76 | 76 | 89 |
| 193 | 32 | 43 | 168 | 90 | 46 | 127 |
| 233 | 58 | 58 | 165 | 107 | 20 | 140 |
| 251 | 25 | 154 | 136 | 231 | 243 | 32 |
| 283 | 47 | 229 | 98 | 103 | 275 | 132 |

For example, at nineteen the rows give
\((u_1,\ldots,u_9)=(5,3,14,2,5,13,17,2,8)\).
For \(g\) this gives quotient \(16+9z+9z^2\) through degree two.
Neither of the required zero coefficients occurs in any row.
This excludes \(d>1\) on every \(s_0<s<R\).
Monotonicity then gives \(G_s=y-x\) at every \(s<R\).

### Recovering the argument of a formal composition

Put \(F_0=\mathcal M_M(w)\) embedded by \(w=\psi(x)\).
The proof of [C2937 for pullbacks](Yin_C_A2937_v1.md#pullback-on-a-disk-of-specified-size) works over \(\mathbb Q_p\) with the weighted division above.
Indeed dividing any restricted series of radius \(s\) in \(y\) by \(\psi(y)-w\), then substituting \(y=x,\ w=\psi(x)\), gives a linear combination of \(1,x,\ldots,x^{n_s-1}\) over the embedded disk algebra in \(w\).
Thus \(\mathcal M_s(x)=F_0(x)\), and \(x\) is algebraic over \(F_0\) by \(P_s(w,x)=0\).
Over \(F_0(A(x))\) its minimal polynomial in \(y\) divides both \(P_s(w,y)\) and \(a_1(y)-A(x)a_2(y)\).
After extending to \(\mathcal M_s(x)\), these are \(W_s\) and \(C/a_2(x)\).
The greatest common divisor just proved forces the minimal polynomial to have degree one.
This proves (I).

Fix any closed subdisk of radius \(\tau<1\) in \(t\), using rational powers of \(p\).
Choose \(s<R\) with \(M>|\psi(Z)|_\tau\), possible by the unbounded norms at \(s_j\).
All series in the embedded disk algebra in \(w\) can be composed with \(w=\psi(Z)\) on that subdisk.
By (I), \(x\) is a rational expression in \(A(x)\) and series over this disk algebra.
Substitute \(x=Z\) formally.
Nonzero denominators stay nonzero by injectivity of substitution of a positive-order series on the field of formal Laurent series.
Hence \(Z\) belongs to the field \(\mathcal M_\tau(t)\).
The monic equation \(P_s(\psi(Z),Z)=0\) then places it in \(\mathcal A_\tau(t)\) by the integral closure argument above.
The coefficient of \(y^i\) in \(P_s(\psi(Z),y)\) has norm at most \(s^{n_s-i}\) there.
If \(|Z|_\tau>s\), the leading term in the monic equation would strictly dominate all others by multiplicativity.
Thus \(|Z|_\tau\le s<R\).
Letting \(\tau\uparrow1\) proves (II).
If \(D(Z)^k\) is integral then \(D(Z)^k-1\) has norm at most \(\tau\) on this subdisk.
Its logarithmic expansion \(\log(D(Z)^k)=-k g(Z)\) converges since \(|1/j|_p\le j\).
Division by the fixed nonzero integer \(k\) preserves convergence.

For (III) take \(Z=c\chi\) and \(A(x)=a(x/c)\).
Integrality gives the two hypotheses of (II) at every prime in \(S\), using division by \(k\) and subtraction of the constant term for \(kF\).
In particular \(|c|_p\le R\) there.
Thus \(v_3(c)\ge2\) and \(v_p(c)\ge1\) at the other primes of \(S\), since the valuations of rationals are integers and at three the exponent \(\delta/r-1/(p-1)\) is \(3/2\).
The linear coefficient in either integral series is \(\pm7kc/9\) by \(M_1=7/9\), so \(7k_0c/9\) is integral at all primes outside \(S\) as well.
This proves (III) by rational factorization.
For a nonconstant complex change, [C2936 (1)](Yin_C_A2936_v1.md#two-series-and-a-finite-set-of-places) gives \(|c|_\infty|\phi'(0)|<15\) by the complex estimate alone.
Its other hypotheses can also be met independently with sufficiently small linear changes at the finite places, using the convergence of \(F\) below \(R\).
Substituting (III) gives (IV), immediate for a constant map too.
Taking a nonzero power of \(D\) or multiplying \(F\) by a nonzero constant at the complex place does not affect the algebraicity test.

## Current assessment

[Selected decision](#decision-reviewed-formal-recovery)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:29 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality of fields at every smaller radius, local recovery of the formal parameter at thirteen primes, rational composition obstruction and global arithmetic and derivative bounds. |
| argument | [Argument](#argument) | Common polynomials, generic root comparison and block recurrence, rational descent and two coefficients, field generation and specialization. |
| dependency | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | Stationary law and linear coefficient. |
| dependency | [C2301](Yin_C_A2301_v1.md#decision-reviewed-moment-denominators) | Moment recurrence, prime table, factorial normalization and nonvanishing block recurrence (5). |
| dependency | [C2936](Yin_C_A2936_v1.md#decision-reviewed-analytic-changes) | Disk norms, thirteen places, derivative comparison and analytic inputs at infinity. |
| dependency | [C2937](Yin_C_A2937_v1.md#decision-reviewed-two-disks) | Preparation by monic truncation, integral closure argument by cancellation and finite generation by powers on a closed disk. |
| dependency | [The26b U001](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Valuation extension to a finite splitting field with the original normalization. |
| dependency | [J24](../computations/programs/Yin_J_A0024/readme.md#results-and-limits) | The two nonzero residues at each of the twelve higher-order primes and the product of these primes. |
| support | [CDT25](../literature/pdf/CDT25--author.pdf#page=9) | The simultaneous formal integrality and complex derivative hypotheses only. |

### Decision reviewed-formal-recovery

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:35 |
| status | proved |
| reason | The common polynomial has degree one at each radius. This recovers the formal parameter at all thirteen primes, including for determinant powers divisible by a tested prime, with the separate bound on the remaining part of the exponent in the global comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equality of fields at every smaller radius, local recovery of the formal parameter at thirteen primes, rational composition obstruction and global arithmetic and derivative bounds. |
| argument | [Argument](#argument) | Common polynomials, generic root comparison and block recurrence, rational descent and two coefficients, field generation and specialization. |
| dependency | [C2218](Yin_C_A2218_v1.md#decision-reviewed-stationary-law) | Stationary law and linear coefficient. |
| dependency | [C2301](Yin_C_A2301_v1.md#decision-reviewed-moment-denominators) | Moment recurrence, prime table, factorial normalization and nonvanishing block recurrence (5). |
| dependency | [C2936](Yin_C_A2936_v1.md#decision-reviewed-analytic-changes) | Disk norms, thirteen places, derivative comparison and analytic inputs at infinity. |
| dependency | [C2937](Yin_C_A2937_v1.md#decision-reviewed-two-disks) | Preparation by monic truncation, integral closure argument by cancellation and finite generation by powers on a closed disk. |
| dependency | [The26b U001](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Valuation extension to a finite splitting field with the original normalization. |
| dependency | [J24](../computations/programs/Yin_J_A0024/readme.md#results-and-limits) | The two nonzero residues at each of the twelve higher-order primes and the product of these primes. |
| support | [CDT25](../literature/pdf/CDT25--author.pdf#page=9) | The simultaneous formal integrality and complex derivative hypotheses only. |
| review | [R2930](../audits/reviews/Yin_R_A2930_v1.md#finding) | Independent review of all assertions, including both root arguments, the endpoint at three, separate exact recomputation of J24 and the external hypotheses. |

I included \(k=p\) at \(p=3\) in the list of dominant indices for \(g\) following (1), as noted in [R2930](../audits/reviews/Yin_R_A2930_v1.md#common-factors-and-boundary-radii).
The index \(3^{j+1}\) has the same norm, with no change to the greatest common divisor or the list in (4).
