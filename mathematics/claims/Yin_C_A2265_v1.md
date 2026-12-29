---
author: Yin
---

# Scaling when the product preserves the cyclic poles of both factors

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Consider the multiplier \(1/64\).
For two fractions in distinct nonconjugate malnormal cyclic directions, with denominators \(1-g^p,1-h^q\), scaling requires at least one pole from each direction to disappear from the product.
On a single malnormal cyclic subgroup the same test applies to disjoint sets of poles, even with repeated roots.
This complements the [equal pole order test](Yin_C_A2262_v1.md#statement).

The main issue is that small singular values of one factor may accumulate under repeated multiplication.
I use a pair of recurrences for all the products in one order.
They first give exponential bounds in a quotient where translations permute a basis.
Taking successive differences with respect to the exponents then gives scalar recurrences by arithmetic.
These leave only finitely many basis vectors in that quotient, which permits the same argument in the next lower one.

## Statement

Let \(G\) be a countable discrete group with group ring \(R=\mathbb C G\) acting by regular left convolution and affiliated algebra \(U\).
Let \(H=\langle g\rangle\) and \(K=\langle h\rangle\) be malnormal infinite cyclic subgroups, either equal or nonconjugate.
Thus \(H\cap x H x^{-1}=\{1\}\) for \(x\notin H\), and similarly for \(K\).
In the equal case take \(g=h\).
Let \(a=a(g)\), \(c=c(h)\) be nonconstant polynomials with nonzero leading coefficients and whose roots are roots of unity.
Write
\[
                        P=a^{-1} b,\qquad Q=c^{-1}d,\qquad b,d\in R
\]
and suppose these are affiliated units.
We consider nonzero algebraic \(\lambda\) whose conjugates over the rationals all have modulus greater than one or all have modulus less than one.
In particular every rational multiplier of modulus different from zero and one is included.

### Recurrence criterion

Suppose
\[
 \begin{split}
             P Q&=\lambda Q P=u P+v Q+T,\\
                b&=a v+X c,\qquad d=\lambda^{-1} c u+Y a,           \tag{1}
 \end{split}
\]
where \(u=u(g),v=v(h)\) are polynomials, \(T,X,Y\in R\).
Then \(u\) vanishes at some root of \(a\) and \(v\) vanishes at some root of \(c\).

### Consequences for actual poles

In each of the following two cases take \(P Q=\lambda Q P\) and assume the displayed denominators give the actual pole orders of their fractions.
This means that at each root of \(a\) the maximum order in the Laurent fractions of \(P\) on the cosets \(Hy\) equals its multiplicity in \(a\), and similarly for \(Q,c,K\).
Equivalently \(b\notin(g-\xi)R\) for each root \(\xi\) of \(a\), and \(d\notin(h-\eta)R\) for each root \(\eta\) of \(c\).

1. Let \(H,K\) be nonconjugate, let \(\langle g,h\rangle\) be torsion-free and take \(a=1-g^p,\ c=1-h^q\) for positive integers \(p,q\).
2. Let \(g=h\) and take relatively prime \(a,c\).

Then
\[
                             P Q=u P+v Q+T                          \tag{2}
\]
with polynomial \(u,v\) in the respective generators and \(T\in R\).
On the \(H\) part at least one maximum pole order of \(uP\) is strictly smaller than that of \(P\), and on the \(K\) part at least one maximum pole order of \(vQ\) is strictly smaller than that of \(Q\).
These parts are uniquely determined modulo \(R\).
In case 1 the losses mean disappearance of a pole in each direction.

This does not decide existence with a lost pole or the general determinant bounds.
The hypotheses on a common subgroup in case 2 allow coprime denominators after reducing each member separately.

## Argument

### Recovering the identities from the actual poles

In case 1, \(H\cap K\) is trivial since intersecting nontrivially would force equality by malnormality.
The group \(\langle g^p,h^q\rangle\) is torsion-free and noncyclic.
Move the finitely many right labels of the numerators through the inverses in
\[
                        a(PQ)=bQ,\qquad c(PQ)=\lambda dP .
\]
This gives simple right poles at roots of unity on conjugates of \(H,K\), using partial fractions in their primitive generators.
There is one transported generator per conjugate of each subgroup since its normalizer is itself.
Distinct conjugates in this list have trivial intersection.
Apply [C2259 (2)](Yin_C_A2259_v1.md#closure-and-the-obstruction) with left labels \(g^p,h^q\).
Thus \(PQ\) is a finite sum of simple fractions on these directions plus a group-ring term.

For clarity fix a generator \(g\) of the first class and a pole \(\xi\).
Modulo \(R\) the terms
\[
                          x(g-\xi)^{-1}y
\]
have independent coordinates indexed by representatives \(x\) of \(G/H\) and \(y\) of \(H\backslash G\), across all poles and both classes.
Indeed moving \(y\) to the left gives the separate principal parts by [C2251](Yin_C_A2251_v1.md#separating-the-top-order), as in [C2262 (3)](Yin_C_A2262_v1.md#two-congruences-from-the-product).
Changing representatives acts on these coordinates by powers of \(\xi\) because one evaluates Laurent multipliers at the pole.
Consequently the finite coefficient array at \(\xi\) has left translations acting on its first index only, permuting it with scalar multipliers.
The only finite \(g^p\)-orbit on this index is \(H\), by malnormality.
There is no finite \(h^q\)-orbit, by nonconjugacy and trivial intersections.
Since \(a(PQ)\) has no poles of this class, the array for \(PQ\) is supported on that single first index.
Since \(c(PQ)=\lambda dP\), its second-index vector must be proportional to that of \(P\) there.
Indeed every functional killing the latter gives a finite vector killed by \(1-h^q\), necessarily zero.
The same reasoning applies to \(K\) with the two operators interchanged.
Interpolating the proportionality factors gives (2).

In case 2 choose polynomials \(r,s\) with \(r a+s c=1\).
Then \(PQ=r bQ+s\lambda dP\).
Modulo \(R\), the two summands belong to the separate sets of poles of \(c,a\) respectively, allowing the two outside labels in the preceding coordinates.
For higher orders the same independence of principal parts follows in descending order by C2251.
On the \(a\) part we also know \(a(PQ)=bQ\) has no such poles.
Hence this part is killed by \(a\) modulo \(R\), and is supported at first index \(H\).
Indeed the action of \(g\) gives invertible transports of the spaces of principal parts between cosets, and on any infinite orbit a nonzero Laurent polynomial acts injectively on finite vectors by the extreme index.
On the index \(H\), Laurent multipliers act modulo \(a\).

For this part consider \(c(PQ)=\lambda dP\) at the first index \(H\).
Only the terms of \(d\) on \(H\) contribute since \(P\) has just this first index.
Thus the part is \(u P\) modulo \(R\), with \(u\) congruent modulo \(a\) to \(\lambda c^{-1}\sum_{x\in H}d_x x\), using \(d_x\) here for the scalar coefficient of \(x\).
The inverse modulo \(a\) exists by coprimality.
Interchanging the roles gives \(vQ\) on the other part.
This proves (2) also in case 2.

In both cases \((b-a v)Q=u b+aT\in R\).
This forces \(b-a v\in R c\).
In fact at each root \(\eta\) of \(c\), expand \(b-av\) on the cosets \(xK\) and \(d\) on \(Ky\).
The products of the Laurent coordinates must all vanish modulo the corresponding power of \(h-\eta\) by the same separation as in C2262 (3).
At least one coordinate of \(d\) is a unit modulo this power by the actual order assumption.
Therefore each coordinate of \(b-av\) vanishes modulo it.
The other divisibility follows from \((\lambda d-c u)P=v d+c T\in R\).
This gives (1).
The asserted loss now follows from the recurrence criterion, since a polynomial multiplier lowers the maximum order at a pole precisely when it vanishes there.

### Two arrays with a common finite bound on the layer

Assume (1) with at least one of \(u,v\) a unit modulo its respective denominator.
Interchanging \(P,Q\) replaces \(\lambda\) by \(\lambda^{-1}\), \(u,v\) by \(\lambda^{-1}v,\lambda^{-1}u\), and \(X,Y\) by \(Y,X\).
We may take all conjugate moduli greater than one.

The two product identities lift to any representation of \(R\) on which \(a,c\) are invertible.
Indeed after multiplying the identity for \(PQ\) by \(a\) on the left it reduces to \(X d=u b+aT\).
The identity for \(\lambda QP\) similarly reduces to \(\lambda Y b=v d+c T\).
Both are equalities in \(R\).

Use [the integral module of C2262](Yin_C_A2262_v1.md#an-integral-module-for-adjoining-a-cyclic-inverse), with one inverse for each distinct direction.
Here are the changes for two directions.
Choose \(e_i=1-g_i^{p_i}\) for \(g_1=g,g_2=h\), taking \(p_i>0\) so the roots of the denominator in that direction are \(p_i\)-th roots of unity.
For one direction choose a common exponent for both polynomials.
Start at \(M_0=\mathbb ZG\).
In (5) there take the direct sum of the tensor summands for the directions, imposing the relations for each \(e_i\) with the same first summand \(M_j\).
The injection of \(M_j\) follows as before since the second components for different directions lie in separate summands.
The quotient \(M_{j+1}/M_j\) is the direct sum of the induced modules on \(G/\langle g_i\rangle\) with fibers \(M_j/e_i M_j\).
On this quotient the kernel of \(e_i\) is exactly the fiber at \(\langle g_i\rangle\) in its own summand, since all other orbits are infinite by malnormality and nonconjugacy.
Lifting this fiber as in C2262 proves injectivity on \(M_{j+1}\).
We have \(M_j\subset e_i M_{j+1}\) for each \(i\), so the next fiber has the permutation basis of \(\langle g_i^{p_i}\rangle\)-orbits in the quotient basis.
This gives the same induction, integral bases extending the earlier ones and a map of the complexified union into \(U\) intertwining all the indicated left inverses.
On \(M_j/M_{j-1}\), with \(M_{-1}=0\), left and right \(G\) act by permutations of the quotient basis.

Use brackets for evaluation of a left expression on the vector \(1\), as in C2262, and use the same \(M_j\) over \(\mathbb C\).
For \(n,m\ge0\) put
\[
           A_{n,m}=[Q^m P^n a^{-1}],\qquad B_{n,m}=[Q^m P^n c^{-1}],
                \qquad W_{n,m}=(A_{n,m},B_{n,m}).
\]
Right group-ring coefficients act on these vectors by right multiplication.
We have
\[
\begin{aligned}
 W_{n,m} &=\lambda^{-1} u W_{n,m-1}
         +\lambda^{-m}(v W_{n-1,m}+T W_{n-1,m-1}) &&(n,m\ge1),\\
 B_{n,m} &= B_{n-1,m} v+A_{n-1,m}X &&(n\ge1),\\
 A_{n,m} &=\lambda^{-n}(\lambda^{-1} A_{n,m-1}u+B_{n,m-1}Y) &&(m\ge1).
\end{aligned}                                                       \tag{3}
\]
The first formula moves \(P\) to the left of \(Q^m\) and uses (1) on the first two factors.
The next two use
\(P c^{-1}=v c^{-1}+a^{-1}X\) and \(Q a^{-1}=\lambda^{-1}u a^{-1}+c^{-1}Y\), moving \(Q\) past \(P^n\) in the last formula.
We will also use
\[
 \begin{aligned}
       a W_{n,m}&=\lambda^{-m} b W_{n-1,m},& A_{n,m}a&=A_{n-1,m} b
                                                     &&(n\ge1),\\
       c W_{n,m}&=d W_{n,m-1},& B_{n,m}c&=\lambda^{-n} B_{n,m-1}d
                                                     &&(m\ge1).
 \end{aligned}                                                       \tag{4}
\]

To advance in \(m\) with \(n\) fixed, compare the first and second equations of (3) at \((n+1,m)\).
This gives
\[
 B_{n,m} v-\lambda^{-m} v B_{n,m}
    =\lambda^{-1}u B_{n+1,m-1}+\lambda^{-m}T B_{n,m-1}-A_{n,m}X .     \tag{5}
\]
On the right use the second equation for \(B_{n+1,m-1}\) and the third for \(A_{n,m}\).
Thus only the pair at \((n,m-1)\) is needed.
Both \(c B_{n,m}\) and \(B_{n,m}c\) also use just that pair.
Similarly, at \((n,m+1)\) compare the first and third equations for \(A\).
Then
\[
 \lambda^{-1}(u A_{n,m}-\lambda^{-n} A_{n,m}u)
   =\lambda^{-n} B_{n,m}Y
      -\lambda^{-m-1}(v A_{n-1,m+1}+T A_{n-1,m}).                    \tag{6}
\]
Here the right side reduces to the pair at \((n-1,m)\), as do \(a A_{n,m}\) and \(A_{n,m}a\).

Take \(L\ge\max(\deg a,\deg c)\).
The following reduction holds even if some residues of \(u\) or \(v\) vanish.
For \(n\) sufficiently large \(W_{n,m+L}\) belongs to the subbimodule generated by the \(W_{n-1,m+i}\), \(0\le i\le L\), taking both components as generators.
Indeed modulo that subbimodule all \(B_{n,m+i}\) vanish by (3).
The corresponding \(A\)'s are killed by left and right \(a\) by (4), and satisfy
\[
                               u A=\lambda^{-n} A u
\]
by (6).
In the polynomial quotient by \(a(x),a(y)\) for left and right \(g\), the difference \(u(x)-\lambda^{-n}u(y)\) is a unit on every local factor except possibly pairs of roots at which both values of \(u\) vanish.
This holds for all large \(n\) since there are finitely many nonzero ratios.
On the remaining factors \(u(y)^L=0\).
Thus the class of \(A_{n,m}\) is killed by right \(u^L\), and (3) gives \(A_{n,m+L}=0\) in the quotient.
The analogous assertion for large \(m\) puts \(W_{n+L,m}\) in the subbimodule generated by \(W_{n+i,m-1}\), \(0\le i\le L\).
Here all \(A_{n+i,m}\) vanish in that quotient, (5) gives \(Bv=\lambda^{-m}vB\), and right \(v^L\) kills the class of \(B_{n,m}\).

If \(u\) is a unit modulo \(a\), the first argument with just \(i=0\) gives the one-step reduction of \(W_{n,m}\) to \(W_{n-1,m}\) for all sufficiently large \(n\).
Indeed the polynomial difference is then invertible on every factor.
Likewise if \(v\) is a unit modulo \(c\), the second argument reduces \(W_{n,m}\) to \(W_{n,m-1}\) for all large \(m\).

Choose one of these units.
Write the pair as \(\mathcal W(t,r)\) with \(r=n,t=m\) for the choice of \(u\), and \(r=m,t=n\) for \(v\).
Choose \(N\ge1\) beyond both thresholds.
All \(\mathcal W(t,r)\) for
\[
                            t\ge N,\qquad r\ge N+L(t-N)
\]
lie in \(M_j^2\) for one fixed \(j\).
In fact put the pair at \((N,N)\) in \(M_j^2\).
Use the one-step reduction in \(r\) on the initial line \(t=N\).
For \(t>N\) the other reduction uses only \(t-1\) and indices between \(r-L\) and \(r\), so induction proves the assertion.

### Two scalar polynomials

Write \(S_m,S_n\) for the forward shifts of the respective indices.
Choose monic scalar polynomials \(f,k\) of positive degree so that
\[
                        a\mid f(\lambda^{-1}u),\qquad c\mid k(v) .
\]
One can take characteristic polynomials of multiplication in the two finite polynomial quotients.

For \(n,m\ge1\) there are finite lists of fixed linear maps \(L_i,D_i\) on pairs, sums of left and right group-ring multiplications between their components, such that
\[
 \begin{split}
       (f(S_m)W)_{n,m}
                   &=\lambda^{-m}\sum_{i\ge0} L_i W_{n-1,m+i},\\
       (k(S_n)W)_{n,m}
                   &=\lambda^{-n}\sum_{i\ge0} D_i W_{n+i,m-1}.        \tag{7}
 \end{split}
\]
For the first line subtract from \(f(S_m)\) the left action of \(f(\lambda^{-1}u)\).
The difference factors through \(S_m-\lambda^{-1}u\), to which the first formula of (3) applies.
The remaining term uses left \(a\) in (4).
For the second line the \(A\) component follows directly from the third formula of (3).
For \(B\) subtract the right action of \(k(v)\).
The difference uses \(B_{n+1,m}-B_{n,m}v=A_{n,m}X\) followed by the formula for \(A\).
The remaining term uses right \(c\) in (4).
Every extra forward shift of an exponential factor only changes a fixed scalar.

Let \(S\) be the forward shift of \(r\), and take \(F=k\) if \(r=n\), \(F=f\) if \(r=m\).
Put
\[
                        F_b(z)=\prod_{\ell=0}^{b-1}F(\lambda^\ell z)
                        \qquad(b\ge0),
\]
where the subscript \(b\) here and below is an integer index.
For \(V=F_b(S)\mathcal W\), the chosen line of (7) holds with \(F(\lambda^b S)\) on the left and \(V\) in place of \(\mathcal W\) on the right.
Indeed apply \(F_b(\lambda S)\) to the original recurrence, commuting the shifts past \(\lambda^{-r}\).
In particular for fixed \(b,s\ge0\), iteration gives
\[
       (F_{b+s}(S)\mathcal W)(t,r)
                =\lambda^{-s r}\sum_i E_{b,s,i}
                         (F_b(S)\mathcal W)(t-s,r+i),               \tag{8}
\]
for a finite list of fixed maps of the same kind whenever \(t>s,\ r\ge1\).
Shifts of the previously extracted exponentials are absorbed into the constants.

### Bounds for the next quotient

Use the adapted integral bases, always taking the coordinates on one quotient in the fixed extensions of the earlier bases.
We show by descending induction on \(i=j,\ldots,0\) that at level \(i\), for each sufficiently large fixed \(t\), the coordinates of \(\mathcal W(t,r)\) are supported in one finite list as \(r\) increases.
The list may depend on \(t\).
At the same time the coordinates are at most exponential in \(r\) after the specializations below, with growth rate independent of the fixed \(t\).
The induction needs finite support at higher levels even for estimating a single lower one, since the integral basis lifts need not be equivariant.

Take the field generated by the fixed scalar data over \(\mathbb Q(\lambda)\), including the coefficients of the polynomials, inverses needed for Laurent divisions, and the constants in (1) and (7).
Use a transcendence basis, multiplication matrices and one small closed polydisk with all root branches for each embedding of \(\mathbb Q(\lambda)\), as in [C2262 (8)–(9)](Yin_C_A2262_v1.md#arithmetic-of-one-layer).
For no variables use the single point.
Avoid the discriminant and fixed denominator zeros, and keep the chosen inverse of \(u\) or \(v\) in its polynomial quotient defined and bounded.
These are finitely many conditions.
As there, exact coordinate identities from the initial products and the displayed recurrences specialize by multiplication in a power basis.
This includes the vanishing of individual coordinates and requires no invertibility of specialized operators in \(U\).
Write \(\rho\) for the image of \(\lambda\).
The number \(\theta=\min_\rho|\rho|\) is strictly greater than one.

Suppose all levels above \(i\) already have the asserted finite support and exponential bounds for each sufficiently large fixed \(t\), vacuously so when \(i=j\).
Use the one-step equations for advancing in \(r\), projecting to level \(i\) only after the substitutions specified for (5) or (6).
The equations there hold with errors bounded by \(C(t) C_0^r\) in coefficient supremum norm, uniformly at all specializations, for all sufficiently large \(r\) depending on \(t\).
Indeed the multipliers are fixed group-ring elements with bounded specialized coefficients or involve powers of \(\rho^{-1}\).
On the higher levels only finitely many lifted basis vectors are used for that \(t\).
Each of their translates by the fixed labels has a finite coordinate list.
Lower levels cannot contribute, and the diagonal action on this quotient is by permutations for group elements.

It follows that the coordinates \(w(t,r)\) on this level are at most exponential.
For \(r=m\) use (5) after the indicated substitutions and the right identity for \(B c\) in (4).
A fixed Bézout identity for \(v,c\) bounds the current \(B\) component by a constant times the sum of the norms after right multiplication by \(v,c\).
Thus its norm is at most
\[
      C_1\|w(t,r-1)\|_\infty+C_1|\rho|^{-r}\|w(t,r)\|_\infty
                                  +C'(t) C_0^r.
\]
The third line of (3) bounds the current \(A\) component by the preceding pair and the exponential error.
Absorb the small multiple for large \(r\).
The case \(r=n\) uses (6), the left identity for \(a A\) and Bézout for \(u,a\) on the left, while the second line of (3) bounds \(B\).
Taking a fixed starting value for each \(t\) and iterating proves
\(\|w(t,r)\|_\infty\le C''(t) C_2^r\) with \(C_2\) independent of \(t\).
Here one can take \(C_2\) strictly larger than both the one-step growth factor after absorption and \(C_0\).

### Forcing scalar recurrences by arithmetic

For a coordinate \(z\) of any \(F_b(S)\mathcal W\), its multiplication matrix \(M(z)\) satisfies
\[
              \Delta^{t+r+C_b} M(z)\in
                         \operatorname{Mat}(\mathcal O_{\mathbb Q(\lambda)}[s_0])
                                                                    \tag{9}
\]
with degrees bounded linearly in \(t+r+C_b\), where \(s_0\) denotes the transcendence basis.
One uses a common nonzero polynomial denominator \(\Delta\) and a constant \(C_b\) depending on the fixed shift polynomial.
This follows as in C2262 (8), since each left inverse is a fixed polynomial times a fixed power of an integral operation \(e_i^{-1}\).
Only the fixed original scalar data and their products are used in each shift polynomial.
The original products need \(t+r+1\) operations, and only an additive constant in the number of scalar factors or in degrees depends on the fixed shift polynomial.
Thus the linear rate is independent of \(b\), of the fixed \(t\) and of the coordinate.

We claim that for a single integer \(b'>0\)
\[
                 (F_{b'}(S)w)(t,r)=0                               \tag{10}
\]
for every sufficiently large fixed \(t\) and all sufficiently large \(r\) depending on \(t\).
At the top use (8) with \(b=0\).
At lower levels start with an index \(b\) large enough for (10) already proved on all higher levels.
Increasing such an index by a fixed amount preserves the zero by the forward shifts.
For any fixed \(s\) and every sufficiently large \(t\), the higher levels of the vectors \((F_b(S)\mathcal W)(t-s,r+i')\) in (8) therefore vanish for large \(r\).

The maps on the right of (8) now act on level \(i\) just by finite linear combinations of permutations between components.
The exponential estimate gives a bound
\[
                      C(t,b,s) C_2^r\theta^{-s r}                    \tag{11}
\]
on all the specialized coordinates at level \(i\) after applying \(F_{b+s}(S)\).
Here \(C_2\) is independent of \(s\) since all extra shifts, constants and numbers of terms depend only on the fixed \(b,s\).
Passing to (9) by the bounded Vandermonde change of basis and clearing denominators costs at most another exponential in \(r\) with rate independent of \(s,t\).
Cauchy estimates on the chosen disks and binomial expansion back to the original variables have the same kind of cost by the linear degree bound.
Take \(s\) sufficiently large that every polynomial coefficient in (9) has absolute value strictly less than one for all embeddings at sufficiently large \(r\) for each sufficiently large fixed \(t\).
Its integer norm forces it to be zero.
This proves (10) with \(b'=b+s\).

The leading coefficient of \(F_{b'}\) is nonzero.
Thus at each such \(t\) the late coordinate vectors are linear combinations of finitely many consecutive ones, proving the asserted finite support and completing the induction.

At level zero and above we now have (10).
Choose a common index \(b'\) large enough for all levels and then sufficiently large \(t\) and \(r\).
The \(A\) component of \((F_{b'}(S)\mathcal W)(t,r)\) vanishes in the union.
Mapping to \(U\) gives \(F_{b'}(Q) Q^m P^n a^{-1}=0\) if \(r=m\) and \(Q^m P^n F_{b'}(P) a^{-1}=0\) if \(r=n\).
Since the other factors are units, \(P\) or \(Q\) is algebraic over \(\mathbb C\).
But each is conjugate by the other to a nontrivial dilation of itself.
A monic minimal polynomial of such a unit would have its finite nonempty set of nonzero roots invariant under multiplication by \(\lambda\).
This is impossible, proving the criterion.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-shifts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:15 |
| status | open |
| reason | Independent verification is pending for both recurrences, the induction through the integral module and the two pole tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessity of a zero for each multiplier in (1) and loss of a pole order on each part in both cases of (2). |
| argument | [Argument](#argument) | Formal lift, the two inverse directions, layer bounds, scalar shift polynomials, arithmetic descent and extraction of the principal parts. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Separation of leading pole coefficients for finite sums with distinct directions and arbitrary phases and orders. |
| dependency | [C2259](Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Closure for two first differences in case 1 with malnormal conjugate directions and a noncyclic torsion-free generating pair. |
| dependency | [C2262](Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Principal-part divisibility, construction of the integral inverse module, its permutation quotients and multiplication matrix specialization at the stated scopes. |

### Decision reviewed-cyclic-shifts

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:19 |
| status | proved |
| reason | The shift recurrence and an integral permutation basis force a scalar relation whenever either residue is a unit. Independent review confirms both necessary zeros and the two pole tests. For a repeated pole the required loss is a strict reduction in order and may leave the pole present. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Necessity of a zero for each multiplier in (1) and loss of a pole order on each part in both cases of (2). |
| argument | [Argument](#argument) | Formal lift, the two inverse directions, layer bounds, scalar shift polynomials, arithmetic descent and extraction of the principal parts. |
| dependency | [C2251](Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Separation of leading pole coefficients for finite sums with distinct directions and arbitrary phases and orders. |
| dependency | [C2259](Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Closure for two first differences in case 1 with malnormal conjugate directions and a noncyclic torsion-free generating pair. |
| dependency | [C2262](Yin_C_A2262_v1.md#decision-reviewed-equal-cyclic-poles) | Principal-part divisibility, construction of the integral inverse module, its permutation quotients and multiplication matrix specialization at the stated scopes. |
| review | [R2232](../audits/reviews/Yin_R_A2232_v1.md#finding) | Both recurrences, the induction on quotients, the arithmetic at every embedding, the two extractions of the pole coefficients and the precise order losses. |
