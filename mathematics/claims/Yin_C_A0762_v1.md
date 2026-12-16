---
author: Yin
---

# Positive integral tests with a prescribed spectral lower bound and polynomial coefficient cost

For [A0006](../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) consider integral matrices whose spectrum lies above a prescribed positive number \(\delta\).
The main researcher for Yin on 16 December 2026 combined the [simultaneous primes of C478](Yin_C_A0478_v1.md#combining-the-congruences), the [common central generator of C757](Yin_C_A0757_v1.md#the-common-center-before-embedding) and the [positive comparison of C761](Yin_C_A0761_v1.md#the-positive-matrix-and-the-logarithmic-comparison).
The first question is whether one can approach the elementary lower bound \(\log\delta\) per input at polynomial cost as \(\delta\) decreases exponentially.
The second is whether one can do this with a scalar and a restriction on the finite subgroups, still keeping stable finiteness in every characteristic.

## Statement

Take \(P\) to be the **one** finitely presented torsion-free diffuse group with an infinite cyclic central subgroup \(\langle z\rangle\) of [C757](Yin_C_A0757_v1.md#statement).
There is also a single two-generated finitely presented group \(J\) containing \(P\), whose finite subgroups are all 2-groups of exponent dividing four and nilpotency class at most two.
Their orders are unbounded.
For \(G=P,J\) and any field \(k\), all the group rings \(k[G^j]\) for \(j\ge1\) are stably finite.

Fix any integer \(m\ge1\).
There are \(C_m>0\) and \(N_m\) with the following property.
For every even integer \(N\ge N_m\), every integer modulus \(r\) and real number \(\delta\) with
\[
           1\le r\le e^{N/10},\qquad e^{-N/2}\le\delta\le1,
\]
there is a selfadjoint \(K\in M_t(\mathbb ZG)\) satisfying
\[
 \begin{split}
        & K\equiv I_t\bmod r,\qquad K\ge\delta I_t,\qquad
          \|K\|_{\ell^1}\le (Nr)^{C_m},\\
        & 0\le \frac{\mathcal P_G(K)}{t}-\log\delta\le C_m N^{-m}.
 \end{split}                                                       \tag{1}
\]
For \(P\) one may take \(t=t(m,N)\le N^{C_m}\), independently of both \(r\) and \(\delta\).
For \(J\) one may take \(t=1\).
Use the left regular representation, canonical trace **summed** on matrix diagonals, sum of absolute coefficients over all entries and omitted-zero logarithm as in A0006.
The tests in (1) have bounded operator inverses.

In particular on the fixed group \(J\), one has positive integral **scalars** congruent to one modulo any prescribed polynomially bounded \(r=r(N)\), with polynomially bounded coefficient norm and logarithm
\[
                            -N/2+O_m(N^{-m}).                       \tag{2}
\]
For \(r=2\) this rules out a lower bound of order \(-\log(1+\|K\|_{\ell^1})\) even with the stated restrictions on the finite subgroups and stable finiteness.
There is also [simultaneous approximation](#simultaneous-limits) by integral scalars at all primes and in the logarithmic sense of C761.
There is no assertion of an inverse over the rational group ring, a uniform bound on the coefficient norm or a single infinite negative logarithm.
In particular the scalar conclusion is only for the group with torsion.

## Rectangular factorizations with controlled sizes

For each prime \(\sqrt N<p\le N\) put \(a=2m+4,\ q=p^a,\ d=200,\ s=\lfloor q/(4d)\rfloor\).
Taking \(N_m\) sufficiently large gives \(q\ge32(8d)^d\).
For these choices the [incidence system of C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) and [central extension of C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) give matrices with product \((1-z)I_{n_p}\) over \(\mathbb F_p P\), with
\[
       n_p=a q s^d,\qquad b_p=a q^d\text{ intermediate columns},
          \qquad b_p/n_p\le(8d)^d p^{-a}.
\]
Indeed [the groups used in C757](Yin_C_A0757_v1.md#the-common-center-before-embedding) include this choice of exponent at every such prime, and the [embedding there](Yin_C_A0757_v1.md#keeping-the-center-through-both-hnn-extensions) keeps the same \(z\).
The [arrays of C753 (9)](Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) used in [C754](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) have at most one label per entry even after permuting the columns and multiplying by individual signed labels.
Restriction of scalars replaces each coefficient by a matrix of size \(a\) over \(\mathbb F_p\) with the same label.
This accounts for both the sizes and a polynomial bound on the total number of nonzero coefficients.

Take \(t=\max_p n_p\le aN^{(d+1)a}\) before excluding any primes dividing the modulus.
The product of these primes is at least \(e^{N/2}\) for large even \(N\) by [the middle binomial coefficient estimate of C478](Yin_C_A0478_v1.md#one-involution-for-all-primes).
We prove the matrix assertion allowing an integer modulus \(R\le e^{N/8}\), \(R\ge1\).
Use only primes in the interval which do not divide \(R\), and denote their product by \(Q\).
Thus \(Q\ge e^{3N/8}\).
Take \(\lceil t/n_p\rceil\) diagonal copies at each retained prime and keep the first \(t\) rows of the first factor and the first \(t\) columns of the second factor.
The resulting matrices satisfy
\[
    \overline U_p\,\overline V_p=(1-z)I_t,\qquad
    w_p=\lceil t/n_p\rceil b_p,\qquad
    w:=\sum_{p\mid Q} w_p=O_m(tN^{-m-1}).                         \tag{3}
\]
Indeed \(w_p/t\le2b_p/n_p\) and there are at most \(N\) primes each larger than \(\sqrt N\).
Each \(w_p\) is the corresponding intermediate width.

## Approximating a small positive scalar away from the trivial character

Put \(h=(1+2N^{-m})\sqrt\delta\).
If \(h\ge1\), the identity of size \(t\) works since \(-\log\delta\le2\log(1+2N^{-m})\).
Otherwise take \(L=N^{2m+4}\) and put
\[
                f_*(z)=h+(1-h)\left(\frac{2+z+z^{-1}}4\right)^L .
\]
This Laurent polynomial has nonnegative real coefficients of sum one, equals one at the trivial character and is at least \(h\) everywhere on the circle.
Round each pair of equal coefficients of \(z^{\pm i}\) in \(Q f_*\), \(1\le i\le L\), to the same nearest multiple of \(R\).
Choose the constant coefficient to make the value at one equal to \(Q\).
The resulting integral Laurent polynomial \(Y\) satisfies
\[
 Y\equiv Q\bmod R,\qquad f=Y/Q,\qquad
      \|f-f_*\|_{\ell^1}\le 2LR/Q .
\]
For the required uniform error also use the sharper estimate
\[
      \log(Q/R)\ge N\log2-\log(N+1)-\sqrt N\log N-2\log R
                    \ge N/3
\]
for large \(N\), by the same [binomial estimate](Yin_C_A0478_v1.md#one-involution-for-all-primes).
Thus \(2LR/Q=o_m(N^{-m}\sqrt\delta)\).
We have
\[
          f\ge(1+N^{-m})\sqrt\delta,\qquad\|f\|_{\ell^1}\le2 .
                                                                    \tag{4}
\]

On \([-\pi,\pi]\) outside \(|\theta|<N^{-m-1}\), the term
\(\cos^{2L}(\theta/2)\) is at most \(\exp(-N^2/4)\), using \(\cos x\le\exp(-x^2/2)\) for \(|x|\le\pi/2\), obtained by integrating \(\tan x\ge x\) for nonnegative \(x\).
Here \(f(e^{i\theta})/\sqrt\delta=1+O_m(N^{-m})\).
On the small arc \(0\le\log(f^2/\delta)\le\log4+N/2\).
Since \(z\) has infinite order, all its nonzero integral powers have trace zero and its spectral measure is normalized circle measure.
Consequently
\[
             0\le\tau_P\log(f^2)-\log\delta=O_m(N^{-m}).            \tag{5}
\]
The condition at the trivial character will allow us to use (3) with a coefficient cost polynomial in \(N\) and \(R\).

## Integral matrices and the logarithmic comparison

For each \(p\mid Q\) the Laurent polynomial \(Y\) modulo \(p\) vanishes at one.
Write it there as \((1-z)Z_p\) with at most \(2L+1\) powers in \(Z_p\), by ordinary polynomial division after multiplying by \(z^L\).
In \(\mathbb F_p P\) multiply the first matrix in (3) on the left by the scalar matrix of
\[
                            (Q/p)^{-1} Z_p .
\]
Lift the resulting entries to an integral matrix \(U_p\), choosing each coefficient to be a multiple of \(R\) of absolute value at most \(Rp\).
This is possible since \(p\nmid R\).
Lift \(\overline V_p\) to \(V_p\) with coefficients of absolute value at most \(p\).
Concatenate the \(U_p\) horizontally into \(U\), stack the \(V_p\) vertically into \(V\) and put \(\Delta=\bigoplus_{p\mid Q}p^{-1}I_{w_p}\).
The total coefficient norms of \(U,V,U\Delta\) are polynomially bounded in \(N,R\) for fixed \(m\), since multiplying a single label by \(Z_p\) requires at most \(2L+1\) labels.

Now set
\[
                         W=f I_t-U\Delta V .
\]
The integral matrix \(QW\) reduces to zero at each \(p\mid Q\), since all terms except \(Y I_t\) and \(-(Q/p)U_p V_p\) vanish there and those two cancel.
Hence \(W\) is integral by square-freeness of \(Q\).
Also \(QW\equiv QI_t\bmod R\), so \(W\equiv I_t\bmod R\).
Its coefficient norm is polynomially bounded in \(N,R\) by (4) and submultiplicativity of the summed norm.

Take \(c\) to be the smallest positive multiple of \(R\) with \(c\ge N^m\|U\Delta\|_{\ell^1}^2\).
Then
\[
                        K=W^*W+c V^*V
\]
is integral, congruent to \(I_t\) modulo \(R\), with coefficient norm at most \((NR)^{O_m(1)}\).
For a Hilbert space vector \(x\), Cauchy–Schwarz gives
\[
    \|fx\|^2
       \le(\|Wx\|+\|U\Delta\|\,\|Vx\|)^2
       \le(1+\|U\Delta\|^2/c)\langle Kx,x\rangle
       \le(1+N^{-m})\langle Kx,x\rangle .
\]
Together with (4) this implies \(K\ge\delta I_t\).

The regular rank of \(W-f I_t\) is at most \(w\).
Writing \(W^*W-f^2I_t=(W^*-f I_t)W+f(W-f I_t)\) and adding \(c V^*V\) bounds the rank of \(K-f^2I_t\) by \(3w\).
For two selfadjoint matrices differing by this rank their spectral tail counts above any real number differ by at most \(3w\).
Indeed intersect the strict upper spectral subspace of the first with the kernel of the difference and compare by orthogonal projection to the strict upper spectral subspace of the second, as in [C698](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank).
The projection on the intersection is injective by the quadratic form comparison.
Interchange the matrices for the other inequality.
Integrating the tail counts against \(du/u\) between \(\delta\) and \(B=\max(4,\|K\|_{\ell^1})\) gives
\[
       \left|\mathcal P_P(K)/t-\tau_P\log(f^2)\right|
                 \le(3w/t)\log(B/\delta)=O_m(N^{-m}).              \tag{6}
\]
Here \(\log B=O_m(N)\) even for the larger allowed \(R\).
This proves (1) over \(P\) by (5), using \(R=r\) in the statement for that group.

## Matrix units from groups of exponent four

For each \(v\ge1\) let \(k_v=\mathbb F_{2^v}\), \(b=2^v\), and set
\[
           B_v=k_v^2\rtimes k_v,\qquad
                   c\cdot(x,y)=(x+cy,y)
\]
using additive groups.
In coordinates \((x,y,c)\) all commutators and squares are in the central subgroup of the first coordinate, of exponent two.
The whole group has order \(b^3\).
Put \(L_0=P\times\bigoplus_{v\ge1} B_v\) with finite supports.

Work in the group algebra of \(B_v\) over \(\mathbb Q\) and, for the later ring calculation, over any field \(F\) of odd characteristic.
Fix a nonzero \(\mathbb F_2\)-linear form \(\lambda:k_v\to\mathbb F_2\).
As in the [binary characters of C478](Yin_C_A0478_v1.md#a-scalar-with-a-polynomial-coefficient-bound), the elements
\[
       e_{\alpha,\beta}=b^{-2}\sum_{x,y\in k_v}
                 (-1)^{\lambda(\alpha x+\beta y)}(x,y,0),
                     \qquad \alpha,\beta\in k_v,
\]
are orthogonal idempotents of sum one.
For distinct pairs the product character is nontrivial since multiplication by any nonzero field element is onto, and summation vanishes by a translation changing sign.
This also gives the sum identity by summing in the parameters.
Over \(\mathbb Q\) they are selfadjoint projections of trace \(b^{-2}\) and coefficient norm one, and their multiples by \(b^2\) are integral.

Write \(u_i=(0,0,i)\).
Conjugation by \(u_i\) takes the second parameter to \(\beta+\alpha i\).
For each \(\alpha\ne0\) we get a full system of matrix units
\[
                      E^\alpha_{ij}=u_i e_{\alpha,0}u_j^{-1},
                             \qquad i,j\in k_v .
\]
The products between different systems vanish and the adjoint over the rationals interchanges \(i,j\).
Indeed the diagonal elements in each system exhaust the orbit of \(e_{\alpha,0}\), and orthogonality leaves just the matched inner indices in multiplication.
Each matrix unit has coefficient norm one and denominator dividing \(b^2\).

Choose the least power \(b=2^v\) at least \(t N^{m+1}\) and select \(\lfloor b/t\rfloor\) disjoint sets of size \(t\) inside each of the \(b-1\) systems.
We use this \(b\) for the value of \(t=t(m,N)\) already chosen, without dependence on the modulus.
Let \(\Phi\) be the sum of the corresponding disjoint copies of \(M_t(\mathcal N(P))\) into \(\mathcal N(P\times B_v)\), using the two commuting direct factors.
It is a normal \(*\)-homomorphism with unit projection \(e=\Phi(I_t)\).
Its trace on any matrix is the normalized matrix trace with group trace, multiplied by \(\tau(e)\), by cyclicity on matrix units and the product trace.
Thus
\[
          1-\tau(e)=1-\frac{(b-1)t\lfloor b/t\rfloor}{b^2}
                      \le b^{-1}+t/b\le2N^{-m-1}.                 \tag{7}
\]

Use the matrix construction with \(R=r b^2\), allowed since \(b\) is polynomially bounded in \(N\) and \(r\le e^{N/10}\).
Then the scalar
\[
                   y=1+\Phi(K-I_t)=1-e+\Phi(K)
\]
is integral and congruent to one modulo \(r\), since \(b^2 E^\alpha_{ij}\) is integral.
The sum uses at most \(b^2\) copies, so its coefficient cost is still polynomial in \(N,r\).
It is at least \(\delta\) on both orthogonal summands.
Functional calculus yields
\[
   \mathcal P_{P\times B_v}(y)-\log\delta
     =\tau(e)(\mathcal P_P(K)/t-\log\delta)+(1-\tau(e))(-\log\delta)
     =O_m(N^{-m})
\]
by (7).
All these assertions persist over \(L_0\) and every overgroup by the decomposition over right cosets.
In particular (2) follows by choosing \(\delta=e^{-N/2}\).

## A single finite presentation and all the stable finiteness tests

The group \(L_0\) has a recursive presentation with countably many generators, using the presentation of \(P\), the effective multiplication tables of the \(B_v\) and the cross commutations.
Every finite subgroup of any finite power of \(L_0\) is a subgroup of a finite product of the \(B_v\), since \(P\) is torsion-free.
For any field \(F\), all finite powers of \(L_0\) have stably finite group algebras.
Indeed only a finite list of \(B_v\) factors occurs in any proposed pair of inverse matrices.
Use the finite regular representation on their product to embed the ring of the finite stage into matrices over the corresponding group ring of a power of \(P\), and apply C757.

To obtain one finite presentation use [the embedding assertion of C750](Yin_C_A0750_v1.md#statement).
For positive characteristic we check the additional negative \(K\)-group hypothesis there.
For a finite product \(B'\) of the finite factors, with repetitions allowed, one has
\[
                         K_j(F[B'])=0\qquad (j<0).                  \tag{8}
\]
In odd characteristic the character calculation above gives a decomposition of \(F[B_v]\) into full matrix algebras over \(F\).
In fact the nonzero \(\alpha\) yield \(b-1\) copies of size \(b\), linearly independent by the matrix unit identities.
The \(b\) idempotents with \(\alpha=0\) commute with the entire group and for each the \(b\) products with \(u_i\) are linearly independent by disjoint supports.
They span a copy of the group algebra of the additive \(k_v\), split by its binary characters into \(b\) copies of \(F\).
These disjoint summands account for \((b-1)b^2+b^2=b^3\) dimensions.
Tensor products over \(F\) preserve this description by taking tensor products of the matrix units.
Such a finite product of matrix rings is regular Noetherian, since each module splits by the central idempotents and in each factor is a direct sum of column or row modules by the matrix units and a basis at one diagonal position.
The negative groups therefore vanish by [Lück and Reich, pp. 708–709](../literature/pdf/LR05.pdf#page=6).

In characteristic two the augmentation ideal of \(F[B']\) is nilpotent.
For nontrivial \(B'\) take a central element \(u\) of order two and pass to the quotient by it.
Such an element exists in the nontrivial center, which follows by the class equation for a finite 2-group.
The kernel ideal generated by \(u-1\) has square zero.
By induction a power of the augmentation ideal is in this kernel, proving nilpotence.
The augmentation splits, so [the idempotent and Laurent variable calculation of C757](Yin_C_A0757_v1.md#the-projective-class-groups) injects each negative group into the corresponding one for the field.
This proves (8) in both cases.

Now \(P^j\) belongs to the class \(\mathcal C\) of [C747](Yin_C_A0747_v1.md#statement) for every \(j\ge1\).
Apply (ii) there with coefficient algebra \(F[B']\) and rational localization.
It gives vanishing of the negative groups of \(F[P^j\times B']\) after rationalization.
It passes to \(F[L_0^j]\) by [finite descent of classes with Laurent variables](Yin_C_A0747_v1.md#closure-of-the-relative-theorem).
This verifies (1) of C750 and gives a two-generated finitely presented \(J\) containing \(L_0\) with the required stable finiteness on every power in every positive characteristic.
Characteristic zero follows as in [C755](Yin_C_A0755_v1.md#simultaneous-tests), by embedding a finitely generated coefficient field into \(\mathbb C\) and using the finite operator trace.

Finally in [the first step of C750](Yin_C_A0750_v1.md#the-first-quotient-and-its-presentation) every finite subgroup lies in the restricted product of copies of the input because the quotient has a finite series of free quotients.
In the [second step](Yin_C_A0750_v1.md#the-second-extension-and-the-simultaneous-tests) every finite subgroup is conjugate into the preceding group by the [tree argument of C746](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel).
The [finite presentation construction of C745](Yin_C_A0745_v1.md#finite-presentation) uses subgroups, finite direct products and extensions with **infinite** cyclic quotient, even though the [permutation action](Yin_C_A0745_v1.md#a-finite-cyclic-action-and-two-commutators) is periodic.
All these operations preserve the stated restrictions on finite subgroups.
Their orders in \(J\) are unbounded since each \(B_v\) embeds.

## Simultaneous limits

Write \(\ell(X)=\tau_J\log(1+|X|)\) on bounded operators in \(\mathcal N(J)\).
For \(x\ge\delta\) and \(0<\delta\le1\) one has \(1+x-\delta\le x/\delta\).
Thus the scalar \(y\) from (1) satisfies \(\ell(y-\delta)\le C_m N^{-m}\).
For \(\delta=e^{-N/2}\) one also has \(\ell(y)\le C_m N^{-m}+\log(1+\delta)\), since \(1+y\le (1+\delta)y/\delta\).
These inequalities are in the scalar functional calculus.

For every family \(x_p\in\mathcal B_p(J)\) in the [completed group rings of A0008](../tasks/Yin_T_A0008_v2.md#original-question) and every \(T\in\mathcal N(J)\) with real Fourier coefficients there are \(y_i\in\mathbb ZJ\) satisfying
\[
          y_i\to x_p\text{ in }\mathcal B_p(J)\text{ for each prime }p,
                        \qquad \ell(y_i-T)\to0 .
\]
Indeed for each fixed modulus we have just obtained approximations with residue one to every scalar in \([0,1]\).
Differences give approximations with zero residue.
The [sum, translate and Hilbert norm bounds of C761](Yin_C_A0761_v1.md#simultaneous-approximation-by-integral-scalars) now apply verbatim.
They allow any fixed rational group polynomial as a target with zero residue, and the addition of a polynomial residue by using the approximation to zero with residue one.
Take the residue modulo the product of the first \(i\) primes each raised to the \(i\)-th power by the Chinese remainder theorem on the finitely many labels of those reductions.
Approximate \(T\) in trace Hilbert norm by a rational group polynomial with error below \(1/i\), then approximate the polynomial in \(\ell\) with the prescribed residue with error below \(1/i\).
The estimate \(\ell(A+B)\le 2\ell(A)+2\ell(B)\) gives the limit.
This approximation does not identify zero evaluations of a fixed rational expression.

## Current assessment

[Selected decision](#decision-reviewed-positive-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:31 |
| status | open |
| reason | Check polynomial coefficient cost and exponential lower bounds simultaneously, the two distinct moduli, the trace of the unused corner and the hypotheses for stable finiteness after embedding. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both groups, the same parameters for matrix and scalar accuracy, all characteristics and the scope of (1) and (2). |
| statement | [Limits](#simultaneous-limits) | Logarithmic approximation with arbitrary specified completed coefficients. |
| argument | [Dimensions](#rectangular-factorizations-with-controlled-sizes) | A common size for all primes, with restriction of scalars and the uniform width estimate. |
| argument | [Trivial character](#approximating-a-small-positive-scalar-away-from-the-trivial-character) | Symmetric rounding and the real integral with an exponentially small lower bound. |
| argument | [Integral comparison](#integral-matrices-and-the-logarithmic-comparison) | Cancellation at all primes, positivity, coefficient cost and the normalized logarithm. |
| argument | [Exponent four](#matrix-units-from-groups-of-exponent-four) | Full character systems, losses in trace and the enlarged modulus for scalars. |
| argument | [Embedding](#a-single-finite-presentation-and-all-the-stable-finiteness-tests) | All powers of one recursively presented input, both steps and the final finite product construction. |
| dependency | [C757](Yin_C_A0757_v1.md#statement) | The torsion-free central group, its embeddings and class membership. |
| dependency | [C753](Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Number of labels in the original arrays. |
| dependency | [C754](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Sizes, column operations and restriction of scalars. |
| dependency | [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Admissible exponents, the dimension and the grid. |
| dependency | [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | The same infinite-order central difference on all diagonal positions. |
| dependency | [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes) | Binomial coefficient estimate with the small primes removed. |
| dependency | [C761](Yin_C_A0761_v1.md#simultaneous-approximation-by-integral-scalars) | Sum and translation bounds in the simultaneous approximation. |
| dependency | [C750](Yin_C_A0750_v1.md#statement) | The first embedding result and the finite presentation. |
| dependency | [C747](Yin_C_A0747_v1.md#statement) | Part (ii) and descent to finite stages in negative degrees. |
| dependency | [C757 negative groups](Yin_C_A0757_v1.md#the-projective-class-groups) | Nilpotent augmentation ideals with a section. |
| dependency | [LR05](../literature/pdf/LR05.pdf#page=6) | Negative vanishing for regular Noetherian rings. |
| dependency | [C755 characteristic zero](Yin_C_A0755_v1.md#simultaneous-tests) | Coefficient embedding and finiteness of the operator trace. |
| dependency | [C746](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Finite subgroups conjugate into the input group. |
| dependency | [C745](Yin_C_A0745_v1.md#finite-presentation) | Periodic actions with infinite cyclic acting group. |
| support | [C478 character calculation](Yin_C_A0478_v1.md#a-scalar-with-a-polynomial-coefficient-bound) | Comparison with the transitive binary action. |
| support | [C698](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) | Comparison of spectral counts. |
| support | [C761 positivity](Yin_C_A0761_v1.md#the-positive-matrix-and-the-logarithmic-comparison) | Positive majorant and the integration interval. |

### Decision reviewed-positive-tests

| Field | Value |
| --- | --- |
| date | 2026-12-16T07:40 |
| status | proved |
| reason | The independent review verifies the estimates uniformly in the four parameters, with the groups fixed in advance, and checks both scalar packing and preservation of stable finiteness. The coefficient norm can grow and the torsion-free construction uses growing matrix sizes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both groups, the same parameters for matrix and scalar accuracy, all characteristics and the scope of (1) and (2). |
| statement | [Limits](#simultaneous-limits) | Logarithmic approximation with arbitrary specified completed coefficients. |
| argument | [Dimensions](#rectangular-factorizations-with-controlled-sizes) | A common size for all primes, with restriction of scalars and the uniform width estimate. |
| argument | [Trivial character](#approximating-a-small-positive-scalar-away-from-the-trivial-character) | Symmetric rounding and the real integral with an exponentially small lower bound. |
| argument | [Integral comparison](#integral-matrices-and-the-logarithmic-comparison) | Cancellation at all primes, positivity, coefficient cost and the normalized logarithm. |
| argument | [Exponent four](#matrix-units-from-groups-of-exponent-four) | Full character systems, losses in trace and the enlarged modulus for scalars. |
| argument | [Embedding](#a-single-finite-presentation-and-all-the-stable-finiteness-tests) | All powers of one recursively presented input, both steps and the final finite product construction. |
| dependency | [C757](Yin_C_A0757_v1.md#statement) | The torsion-free central group, its embeddings and class membership. |
| dependency | [C753](Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Number of labels in the original arrays. |
| dependency | [C754](Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Sizes, column operations and restriction of scalars. |
| dependency | [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Admissible exponents, the dimension and the grid. |
| dependency | [C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | The same infinite-order central difference on all diagonal positions. |
| dependency | [C478](Yin_C_A0478_v1.md#one-involution-for-all-primes) | Binomial coefficient estimate with the small primes removed. |
| dependency | [C761](Yin_C_A0761_v1.md#simultaneous-approximation-by-integral-scalars) | Sum and translation bounds in the simultaneous approximation. |
| dependency | [C750](Yin_C_A0750_v1.md#statement) | The first embedding result and the finite presentation. |
| dependency | [C747](Yin_C_A0747_v1.md#statement) | Part (ii) and descent to finite stages in negative degrees. |
| dependency | [C757 negative groups](Yin_C_A0757_v1.md#the-projective-class-groups) | Nilpotent augmentation ideals with a section. |
| dependency | [LR05](../literature/pdf/LR05.pdf#page=6) | Negative vanishing for regular Noetherian rings. |
| dependency | [C755 characteristic zero](Yin_C_A0755_v1.md#simultaneous-tests) | Coefficient embedding and finiteness of the operator trace. |
| dependency | [C746](Yin_C_A0746_v1.md#the-hnn-extension-and-its-kernel) | Finite subgroups conjugate into the input group. |
| dependency | [C745](Yin_C_A0745_v1.md#finite-presentation) | Periodic actions with infinite cyclic acting group. |
| support | [C478 character calculation](Yin_C_A0478_v1.md#a-scalar-with-a-polynomial-coefficient-bound) | Comparison with the transitive binary action. |
| support | [C698](Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) | Comparison of spectral counts. |
| support | [C761 positivity](Yin_C_A0761_v1.md#the-positive-matrix-and-the-logarithmic-comparison) | Positive majorant and the integration interval. |
| review | [R714](../audits/reviews/Yin_R_A0714_v1.md#finding) | Full independent verification, including both enlargement steps, completion limits and the supporting sources. |
| support | [Webb](../literature/pdf/Web16--author.pdf#page=99) | Proposition 6.3.3(3) on the augmentation ideal, also proved above. |
| support | [Hungerford](../literature/pdf/Hun74.pdf#page=119) | Theorem 5.2 and Corollary 5.4 in Chapter II on central elements. |
| support | [Stacks Project](../literature/pdf/The26b--algebra-20261002.pdf#page=30) | Lemma 15.4(1) on simultaneous residues. |
