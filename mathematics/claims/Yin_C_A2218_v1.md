---
author: Yin
---

# Finitely many parameters at fixed support for a stationary quadratic law

I obtained this project deduction on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The scalar comparison of [C2074](Yin_C_A2074_v1.md#why-a-scalar-selfadjoint-substitute-fails) at \(c=1/8\) and the [one-sided test of C2173](Yin_C_A2173_v1.md#two-tests-at-the-upper-endpoint) suggest asking for just one law.
I drop the equation between two operators, all signs on labels and even the requirement of rational entries in testing realizability.
The restriction on parameters comes from poles of the prime moments of the square.
A delegated researcher for Yin also supplied the test at a later degree in finite characteristic below.

## Statement

### A single law

Let \(X\) have a symmetric probability law on \([-1,1]\) other than the unit mass at zero.
Take \(c>0\) and require equality in distribution
\[
                        X^2\ \sim\ 1-c(1-X)^2 .                       \tag{1}
\]
There is such a law exactly for \(0<c\le1/4\).
It is unique for each of these parameters, has no atoms and satisfies
\[
 \Pr(1-X\le e^{-t})\asymp_c 1/t \quad(t\to\infty),
                 \qquad \mathbb E\log(1-X)=-\infty .                \tag{2}
\]
For \(c<1/4\) the support is a Cantor set with a partition into \(2^j\) relatively open and closed sets of mass \(2^{-j}\) at every depth \(j\ge1\).
At \(c=1/4\) the support is the whole interval.

Use the normalized regular matrix trace for a group-ring realization as the spectral law of a selfadjoint \(T\in M_k(\mathbb C G)\).
For \(c<1/4\) the algebra \(C^*(I,T)\) inside \(M_k(C^*_r G)\) would already contain projections of unnormalized trace \(k/2^j\) for every \(j\).
At **any** admissible parameter, a rational realization on a torsion-free group gives a counterexample to both torsion-free bounds of A0006 by clearing denominators in \(I-T\).

### A uniform restriction on the parameter

Given positive integers \(k,s\) one can compute a nonzero polynomial \(P_{k,s}\in\mathbb Z[z]\) such that
\[
                 P_{k,s}(c)=0                                        \tag{3}
\]
for every realization of (1) with matrix size \(k\) and at most \(s\) distinct group labels across all entries.
This holds simultaneously for **all** discrete groups and complex coefficients.
Even the following partial information suffices for (3).

* Use \(0<c\le1/4\), \(q=-1/c\) and \(M_0=1\).
  Define \(M_n\in\mathbb Q(q)\) first with \(q\) an indeterminate by the recurrence
  \[
       (1-q^n)M_n=
       \sum_{j=0}^{n-1}
       \left((-1)^{n-j}\binom nj q^n-\binom{2n}{2j}\right)M_j .      \tag{4}
  \]
* Require the normalized traces of \(T^{2l}\) to agree with the specialized \(M_l\) for the odd primes \(l\) through a computable bound depending only on \(k,s\).
  There is no symmetry or adjoint condition needed for this partial test.

For any realization of (1), at a **rational** parameter all the \(M_n\) are rationals with denominators divisible by only finitely many distinct primes, even for complex entries.
With rational entries those primes must divide \(k\) or an entry denominator.

### A test at good primes

Use a rational parameter and write \(\lambda(y^n)=M_n\) for its specialized moments.
Let \(p\) be an odd prime with \(q\) a unit at \(p\).
In \(\mathbb F_p[y]\) put \(y=x^2\) and define
\[
 \begin{split}
 Ag&=\tfrac12\left(g((x+1)^2)+g((x-1)^2)\right),\\
 \Delta g&=\tfrac12\left(g((x+1)^2)-g((x-1)^2)\right),\\
 Bg&=g(q(y-1)),\qquad L=A-B,\qquad V_i=\mathbb F_p[y]_{\le i}.
 \end{split}                                                         \tag{5}
\]
Here \(\Delta g\) is odd in \(x\).
If \(1\in L(V_i)\) some moment through degree \(i\) has denominator divisible by \(p\).

Let \(r\) be the order of \(q\) modulo \(p\).
In the range \(2\le r\le(p-1)/2\) there is a unique monic \(h\) of degree \(r-1\) with \(Ah=qBh\).
The full test through degree \(p+r-1\) reduces to
\[
       L(V_{p+r-1})\cap V_{p-1}
          = L(V_{p-1})+\mathbb F_p\, x^p\Delta h .                   \tag{6}
\]
In particular, finding \(1\) on the right for infinitely many such primes would exclude the given parameter at every size and support.
No such infinitude is assumed or proved here.

## Argument

### Endpoints and the stationary measure

Write \(a=\max|\operatorname{supp} X|\) for the largest absolute value on the support.
By symmetry, comparing extremes in (1) gives
\[
                a^2=1-c(1-a)^2,\qquad 0\le 1-c(1+a)^2 .
\]
If \(0<a<1\), the first equality gives \(c=(1+a)/(1-a)>1\), impossible by the second.
Thus \(a=1\) and \(c\le1/4\).

For every such positive \(c\) define
\[
            f_\pm(x)=\pm\sqrt{1-c(1-x)^2}.
\]
Symmetry and (1) say exactly that the law is the average of its images under these two maps.
In the metric given by the coordinate \(\arccos x\) both are contractions with Lipschitz constant at most \(1/\sqrt2\).
Indeed the squared absolute derivative in this coordinate on the interior is
\[
           \frac{c(1-x^2)}{1-c(1-x)^2}
                  \le\frac{1-x}{3-x}\le\frac12 .
\]
Continuity includes the endpoints.
The images of \([-1,1]\) by successive prefixes of a sign sequence, first sign outermost, are nested intervals shrinking uniformly to a point.
Independent fair signs thus define a stationary law.
Applying a random prefix to any other stationary law and using the diameter bound gives the same law in the limit.
The support is the image of the sign space since the map is continuous and each prefix has positive probability.

Both maps are strictly monotone.
For \(c<1/4\) the first intervals are disjoint, giving a homeomorphism of sign space onto the support and the indicated partitions.
For \(c=1/4\) the two intervals cover \([-1,1]\) with just one common endpoint.
At each depth they subdivide into a partition by intervals with disjoint interiors, so the support is full and the probability of any point is at most \(2\cdot2^{-j}\).
In both cases the law is nonatomic.

For \(u=(1-x)/2\) its image \(u'\) under a plus sign satisfies
\[
              c u^2\le u'=\frac{2cu^2}{1+f_+(x)}\le2c u^2.
\]
Let \(N\) count the initial plus signs before the first minus, finite almost surely.
At that minus the variable \(u\) belongs to \([1/2,1]\).
Iteration gives
\[
    (2^N-1)\log(1/(2c))\ \le -\log u
                      \le 2^N\log 2+(2^N-1)\log(1/c).
\]
Since \(\Pr(N\ge j)=2^{-j}\), this proves (2).
For regular matrices the trace is faithful, so the spectrum is exactly the support and the clopen indicator functions give the projections by continuous functional calculus.
The logarithmic integral in (2) is for an injective \(I-T\) and multiplying by a positive integer adds just a finite constant.
This proves the assertions concerning A0006.

### Poles of the prime moments

Writing (1) as \((1-X)^2\sim q(X^2-1)\) and expanding powers gives (4) for \(M_n=\mathbb E X^{2n}\), since odd moments vanish.
No denominator \(1-q^n\) vanishes in the allowed range.
In fact the rational function \(M_l\) has a pole at **every** primitive \(l\)-th root \(\zeta\) for each odd prime \(l\).

To see this, specialize all earlier terms at \(q=\zeta\), put \(\pi=1-\zeta\) and work in \(\mathbb Z[\zeta]\) localized at \((\pi)\).
The quotient by \(\pi\) is \(\mathbb F_l\), by the cyclotomic polynomial \(1+z+\cdots+z^{l-1}\), irreducible by Eisenstein after translation by one.
For \(1\le i<l\), \(1-\zeta^i\) is \(\pi\) times a unit since the geometric sum reduces to \(i\).
Their product is \(l\).
Induction in (4) gives \(\pi^j M_j(\zeta)\) in the local ring for \(0\le j<l\).

At \(n=l\) the right side has constant contribution \(-2\) from \(j=0\).
For \(1\le j\le l-2\) both binomial coefficients are divisible by \(l\), as seen by expanding \((1+z^l)\) and \((1+z^l)^2\) in characteristic \(l\) in place of the corresponding binomial powers.
These terms therefore vanish modulo \(\pi\) even after multiplication by \(M_j(\zeta)\).
The coefficient at \(j=l-1\) is \(-l-l(2l-1)=-2l^2\), again sufficient.
Thus the numerator reduces to \(-2\ne0\) while the denominator vanishes, proving the pole assertion.

### Eliminating the coefficients uniformly

We use a simple denominator fact.
Let \(R=\mathbb Q[q]\) with \(q\) indeterminate, or \(R=\mathbb Z\), and let \(K\) be its fraction field.
If \(a_1,\ldots,a_m\) belong to an extension field of \(K\), then for some nonzero \(D\in R\)
\[
                     R[a_1,\ldots,a_m]\cap K\subset R[1/D].         \tag{7}
\]
Indeed take a maximal algebraically independent subset \(w\) of the \(a_i\) over \(K\).
The generated field is finite over \(K(w)\).
Choose a vector space basis beginning with one.
The multiplication matrices of all \(a_i\) have a common denominator \(d(w)\ne0\) in \(R[w]\).
For a scalar in the intersection, its first diagonal entry thus gives a representation with numerator in \(R[w]\) and denominator a power of \(d(w)\).
Specialize \(w\) to ordinary integers avoiding the zero set of \(d\), possible successively by the polynomial identity principle, and take \(D\) to be the resulting denominator base.
This proves (7).
For a group matrix take \(R=\mathbb Z\), the finitely many complex coefficients and \(1/k\) among the \(a_i\).
This gives the assertion about finitely many primes when the moments are rational.
For rational coefficients the sharper restriction follows by expansion.

For (3) take \(s\) formal matrices \(Z_b\) of size \(k\) with independent commuting entries \(Z\), allowing a zero matrix after specialization.
For each odd prime \(l\), form the finite list of polynomials
\[
  H_{l,E}(Z)=\frac1k\sum_{(b_1,\ldots,b_{2l})\in E}
                       \operatorname{Tr}(Z_{b_1}\cdots Z_{b_{2l}}),
                \qquad E\subseteq\{1,\ldots,s\}^{2l}.
\]
It includes the trace polynomial obtained by selecting exactly those words with product the identity, without having to recognize which subsets can occur.
Choose \(M_l=N_l(q)/D_l(q)\) by clearing only factors from (4).
In the polynomial ring over \(K=\mathbb Q(q)\) consider
\[
                F_l(Z)=\prod_E\left(D_l(q)H_{l,E}(Z)-N_l(q)\right).
\]
The ideal generated by all the \(F_l\) is the unit ideal.
Otherwise, quotienting by a maximal ideal containing it gives a field extension of \(K\) with simultaneous zeros \(a\).
For every \(l\), some factor must vanish there, so \(M_l\in\mathbb Q[q,a]\).
By (7) all these rational functions have poles only at zeros of a single polynomial at finite distance.
The distinct prime orders contradict this.

One can therefore find an identity \(1=\sum_l U_l F_l\) with finitely many terms by enumerating finite polynomial combinations over the computable field \(\mathbb Q(q)\) and testing equality.
Clearing denominators gives a nonzero polynomial in \(q\) on the left and polynomial coefficients on the right, all over \(\mathbb Q\).
Use the largest prime in the identity as the cutoff.
For the required agreements every term on the right vanishes after specialization.
Substitute \(q=-1/c\) on the left and clear powers of \(c\) and integer denominators to get (3).
This algorithm asserts finiteness without a practical size estimate.

### Reduction at a prime

If all moments through \(i\) are integral at \(p\), (4) makes the reduced functional on \(V_i\) vanish on \(L(V_i)\) and take value one at \(1\).
This proves the obstruction.
For (6) the diagonal of \(A-qB\) on \(V_{r-1}\) is \(1-q^{j+1}\) at degree \(j\), zero just at the top.
This gives \(h\) and the one-dimensional kernel.
For any \(g\in V_{r-1}\), Frobenius gives
\[
       L(y^p g)=y^p(A-qB)g+Ag+qBg+2x^p\Delta g .
\]
The last three terms have degree less than \(p\) in \(y\), since the degree of \(x^p\Delta g\) is at most \((p-1)/2+r-1\) when nonzero.
Every input in \(V_{p+r-1}\) is uniquely a sum of a member of \(V_{p-1}\) and \(y^p g\).
The high part vanishes precisely when \(g\) is a multiple of \(h\).
For \(h\) the sum \(Ah+qBh=2qBh\) is already in \(L(V_{p-1})\) since \(Lh=(q-1)Bh\).
As \(2\) is invertible, this proves (6).

Neither a zero of the elimination polynomial nor the failure of a particular reduction to detect a denominator proves realizability.
The rational value \(1/8\) in the motivating example remains to be decided at unbounded support.

## Current assessment

[Selected decision](#decision-reviewed-stationary-law)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:28 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stationary laws, spectral and determinant consequences, uniform computable parameter restriction, prime divisors and finite field test. |
| argument | [Argument](#argument) | Contractions in the angle variable, prime cyclotomic poles, denominator control, unit ideal certificate and Frobenius calculation. |
| support | [C2074](Yin_C_A2074_v1.md#why-a-scalar-selfadjoint-substitute-fails) | The motivating stationary example and the earlier obstruction for a whole chain. |
| support | [C2173](Yin_C_A2173_v1.md#two-tests-at-the-upper-endpoint) | Motivation from equal laws with a one-sided comparison. |

### Decision reviewed-stationary-law

| Field | Value |
| --- | --- |
| date | 2026-12-29T01:32 |
| status | proved |
| reason | The prime moments force distinct poles, so finitely many trace agreements already bound the parameter to a computable finite set at fixed size and support. R2183 checks the endpoint laws, proof of termination and finite field test. Realization at one eighth remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Stationary laws, spectral and determinant consequences, uniform computable parameter restriction, prime divisors and finite field test. |
| argument | [Argument](#argument) | Contractions in the angle variable, prime cyclotomic poles, denominator control, unit ideal certificate and Frobenius calculation. |
| support | [C2074](Yin_C_A2074_v1.md#why-a-scalar-selfadjoint-substitute-fails) | The motivating stationary example and the earlier obstruction for a whole chain. |
| support | [C2173](Yin_C_A2173_v1.md#two-tests-at-the-upper-endpoint) | Motivation from equal laws with a one-sided comparison. |
| review | [R2183](../audits/reviews/Yin_R_A2183_v1.md#finding) | Independent inspection of the whole statement and argument, including the scope of the comparison inputs. |
