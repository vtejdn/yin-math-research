---
author: Yin
---

# An exact kernel in the completed group ring for the unsigned scalar construction

On 30 December 2026 UTC I continued the scalar test of [C2531](Yin_C_A2531_v1.md#statement) for A0006 v2.
Primitive columns killed modulo arbitrarily large prime powers need not furnish compatible solutions.
Here the skew difference in that test has an actual kernel with a complementary inverse in a completion with exponential decay.
In the injective case the ordinary integral cokernel must contain infinitely many independent Prüfer groups.

## Statement

Let \(T_0,\ldots,T_h\in M_k(\mathbb ZG)\) be a finite string as in C2531 (1), with \(k\ge1\), \(G\) any discrete group and total absolute coefficient sum at most \(K\) per matrix.
Thus for a fixed rational \(0<c<1\)
\[
 A_i=I-T_i,\quad X_i=I-T_i^2,\qquad
 X_i=c A_{i+1}^*A_{i+1}\qquad (0\le i<h).
\]
There are no character or trace assumptions on the string.
With \(L=1+K\) and \(M=\lfloor 4kL^2\log L/\log(1/c)\rfloor\), fix
\[
          \max(M,3)<j<h,\qquad p\ \text{prime},\quad v_p(c)<0.
\]
Use \(H=\langle\operatorname{supp} T_j\rangle\), \(T=T_j\), \(X=I-T^2\), \(N=T-T^*\).
One may also take any homomorphic image of \(H\), denoting images by the same symbols, provided \(X\ge0\) in the image regular representation.
Use the word length from the support labels before collection and their inverses, augmentation \(\varepsilon\), and the identity coefficient trace \(\mathrm t\) **summed** on matrix diagonals.

Write \(B_0=c_0(H,\mathbb Q_p)\) for the convolution algebra with coefficients tending to zero off finite sets and supremum norm, \(|p|_p=p^{-1}\).
For \(\eta>0\) let \(B_\eta\) have the same definition with \(|f(g)|_p\) replaced in both conditions by \(p^{\eta |g|}|f(g)|_p\).
The involution inverts labels and fixes coefficients, with transposition on matrices.
The following conclusions hold.

1. For some \(\eta>0\) there is a selfadjoint idempotent \(E\in M_k(B_\eta)\) with
   \[
   E=\lim_{r\to\infty}\left(\frac{(I+T)(I+T)^*}{4}\right)^{p^r},
   \quad \varepsilon E=I,\quad \mathrm t E=\mathrm t T,\quad NE=EN=0.      \tag{1}
   \]
   The matrix \(N\) has a two-sided inverse on the complementary summand in this algebra.
   In particular \(E\) projects onto exactly the kernel on columns over \(B_\theta\) for every \(0\le\theta\le\eta\).
   The same assertions hold with \(p=2\) whenever it divides the reduced denominator.
   For odd \(p\), \(E\) has coefficients in \(\mathbb Z_p\).
2. If \(T\ne I\), the class \([E]-[I_k]\) has infinite order in the kernel of augmentation on \(K_0(B_\theta)\) for every such \(\theta\).
   Here \(K_0\) uses finitely generated projective right modules.
3. Suppose also that \(X\) is injective on the complex regular Hilbert space.
   Then \(N\) is injective on finite columns over both \(\mathbb C H\) and \(\mathbb Q_p H\).
   Each \(B_\theta\) above fails to be flat as a left \(\mathbb Q_p H\)-module.
   The ordinary abelian cokernel
   \[
             (\mathbb ZH)^k/N(\mathbb ZH)^k
   \]
   contains a direct sum of countably infinitely many copies of \(\mathbb Z[1/p]/\mathbb Z\).
   For the first copy, representatives of the successive generators of order \(p^s\), \(s\ge1\), can be supported at distance \(O(s)\) from the identity.
   For the other copies one can use right translates of the same representatives.

All conclusions including the third apply in the original support group at every such position of an infinite string with zero traces, by the injectivity argument in C2531.
The assertion is conditional on the specified matrices and supplies no example of that string.

## Argument

### Two commuting products

Multiplication on finite group matrices is submultiplicative for each of the indicated norms, using the largest entry norm, the ultrametric inequality and subadditivity of word length.
Completion gives the stated algebras and continuous augmentation, trace and involution.
Use
\[
 a=(I-T)^*(I-T)/4,\qquad b=(I+T)(I+T)^*/4,\qquad x=X/4,\qquad n=N/2 .
\]
By C2531 (3), \(\varepsilon T=I\).
The divisibilities in its argument for (4) give
\[
                     \|a^8\|_0\le p^{-2}.                             \tag{2}
\]
Indeed for \(P=4a\) one has \(v_p(P^8)\ge8\) at odd primes and \(v_2(P^8)\ge18\) at the dyadic prime.
These estimates only use the preceding links and selfadjointness of the squares through the current index.
They pass to images by collecting labels, as does augmentation.

Since \(T^2=(T^*)^2\), \(x\) commutes with all four matrices.
The middle factors of \(ab\) multiply before scaling to \(X\), and the outer factors to \(X^*\).
The same calculation or adjunction gives
\[
 ab=ba=x^2,\qquad nb=an,\qquad na=bn,\qquad n^*n=b-U,
 \quad U=I-2x-a.                                                        \tag{3}
\]
For the interchange use \(NT=-T^*N,\ NT^*=-TN\).
For the last equality expand \(N^*N=T^*T+TT^*-2T^2\).

Let \(\rho\) denote the limit of the \(m\)-th roots of norms of powers in \(B_0\).
It equals their infimum by submultiplicativity, including when a power is zero.
For commuting factors the radius of a product is bounded by the product of the radii, and the radius of a sum by their maximum.
For the latter bound, majorize both power sequences by a constant times \(\lambda^m\) for any positive \(\lambda\) above both radii, then use the binomial expansion.
By (2), \(\rho(a)\le p^{-1/4}<1\).
If \(R=\rho(b)>1\), then \(\rho(x)\le\sqrt{\rho(a)R}<R\) and \(\rho(U)\le\max(1,\rho(x),\rho(a))<R\).
But (3) gives
\[
 b^{m+1}=Ub^m+n^*a^m n,\qquad
 b^m=U^m+\sum_{s=0}^{m-1}U^{m-1-s}n^*a^s n.
\]
Taking \(\lambda\) strictly between \(\max(1,\rho(a),\rho(U))\) and \(R\) bounds the right side by a constant times \(\lambda^m\), a contradiction.
Hence \(\rho(b)\le1\) and \(\rho(x)<1\).
In particular both \(a\) and \(V=I-U\) have powers tending to zero exponentially.

### A limit with exponential decay

Choose one positive power of each of \(a,V\) with norm strictly below one.
The powers are finite matrices, so both inequalities persist for the weighted norm at some sufficiently small \(\eta>0\).
Work now in \(M_k(B_\eta)\).
Both power sequences still decay exponentially.
Thus \(U=I-V\) is invertible and \(U^m\) is bounded uniformly over **all** integers \(m\), by the binomial expansions with integral coefficients, convergent also for negative exponents.
Furthermore \(U^{p^r}\to I\), since for each fixed \(s\ge1\) the coefficient \(\binom{p^r}{s}\) tends to zero \(p\)-adically and the tails are uniformly small.

Put \(D=bU^{-1}\).
By commutation of \(b,U\) and (3),
\[
 D^{m+1}-D^m=n^*a^m n\,U^{-1-m}.
\]
The right side tends to zero exponentially.
The powers therefore converge to an idempotent \(E\), by completeness, the ultrametric inequality and passage to the even subsequence.
Commutation of the two selfadjoint factors gives \(E^*=E\).
One has \(DE=ED=E\), \(nD^m=a^m n U^{-m}\to0\), so \(nE=En=0\) by adjunction.
On \(I-E\) the powers of \(D\) tend to zero.
Both \(U\) and its inverse commute with \(E\), and \(n^*n=(D-I)U\) is consequently invertible on this summand by the geometric series.
Since \(n^*=-n\), this gives a two-sided inverse for \(N\) there.

Now \(b^{p^r}=D^{p^r}U^{p^r}\to E\).
Augmentation gives \(I\) at every power.
For odd \(p\) the coefficients of these powers are integral at \(p\), proving the integrality assertion.
By [C2529 (1)](Yin_C_A2529_v1.md#statement) applied to \(T\) in the regular representation, and equality of singular laws for adjoints,
\[
                     \mathrm t b^m-\mathrm t a^m=\mathrm t T
                     \qquad(m\ge1).
\]
Indeed the measures there are pushed forward under \(s\mapsto s^2/4\), so the atom at two contributes exactly one to each positive moment.
This is a rational identity and passes to (1) by taking \(m=p^r\) and using (2).

The same signed difference of measures implies \(\mathrm t T\le k\), with equality only if \(I-T=0\) by faithfulness.
The summed identity coefficient is cyclic, first on finite matrices and then by continuity, including the trace interchange for rectangular products.
It therefore gives an additive invariant of projectives, since two idempotents with isomorphic images factor as the opposite products of the maps implementing the isomorphism, extended by zero.
Its value on \([E]-[I_k]\) is the nonzero integer \(\mathrm t T-k\) when \(T\ne I\).
This proves the second assertion.

### Compatible torsion in the ordinary cokernel

Assume \(X\) is injective.
For clarity we repeat the finite support argument of C2531 in a form that also works for the images.
A nonzero finite column killed by \(N\) over either field would give one over \(\mathbb Z\), since the equations on that support form a finite rational matrix.
The complex Hilbert space kernel of \(N\) reduces \(T\) by the two interchange identities above.
On this kernel \(T\) is a selfadjoint contraction since \(X\ge0\), with no endpoint mass by injectivity.
Thus \(T^m v\to0\) for a finite integral solution \(v\).
These columns are integral, so a power vanishes and selfadjointness there gives \(Tv=0\).
But
\[
                 c(I-T)^*(I-T)v=cv
\]
and the matrix on the left is integral, being \(X_{j-1}\) before passage to any image.
Its support already lies in the support group at position \(j\) by the displayed factorization.
Its powers on \(v\) give integral columns tending to zero, impossible for \(v\ne0\).
Tensoring the injective right module map given by \(N\) with \(B_\theta\) now loses injectivity by (1), proving nonflatness.

Choose a nonzero column of \(E\) and rescale by a power of \(p\) to a column \(w\) of norm one in \(B_0\).
Its reduction modulo \(p\) has nonempty finite support \(F\).
Take the coordinatewise residues \(v_s\) of \(w\) in \(\{0,\ldots,p^s-1\}\).
Their support is finite and contained in balls of radius \(O(s)\), by the weighted bound.
From \(Nw=0\) one obtains integral columns \(y_s=Nv_s/p^s\) with
\[
       p[y_{s+1}]=[y_s],\qquad p^s[y_s]=0,\qquad [y_1]\ne0 .
\]
The first identity uses \(v_{s+1}-v_s\in p^s(\mathbb ZH)^k\).
The last follows since \(Nv_1=pNz\) would give \(v_1=pz\) by finite support injectivity.
The support bound persists on multiplying by \(N\).

The group \(H\) is infinite, since on a finite group \(N\) over \(\mathbb Q_p H\) could not be injective with nonzero completed kernel.
Choose countably many right translates of \(F\) pairwise disjoint, starting with \(F\), by avoiding finitely many labels at each choice.
The corresponding translates of \([y_1]\) are independent over \(\mathbb F_p\) by the same cancellation argument and disjointness.
They generate the order-\(p\) subgroups of the translated Prüfer groups.
Any nonzero kernel of the map from their external direct sum would contain an element of order \(p\), which independence excludes.
This proves the third assertion.

## Current assessment

[Selected decision](#decision-reviewed-completed-kernel)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:54 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The idempotent and complementary inverse with exponential decay, reduced projective class, nonflatness and compatible torsion, including images and all denominator primes. |
| argument | [Argument](#argument) | The commuting products and power estimates, the complementary inverse, singular moments and the ordinary finite-support calculation. |
| dependency | [C2531](Yin_C_A2531_v1.md#decision-reviewed-scalar-factors) | Augmentation and eighth-power divisibilities, the scalar string and the injectivity consequence in the infinite zero-trace case. |
| dependency | [C2529](Yin_C_A2529_v1.md#decision-reviewed-odd-traces) | The exact difference of singular laws in a single regular representation. |

### Decision reviewed-completed-kernel

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:58 |
| status | proved |
| reason | The power recurrence gives a uniformly weighted limit and an inverse on its complement. The ordinary trace difference and the compatible integral torsion follow under the separate hypotheses in the statement. This does not realize the string. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The idempotent and complementary inverse with exponential decay, reduced projective class, nonflatness and compatible torsion, including images and all denominator primes. |
| argument | [Argument](#argument) | The commuting products and power estimates, the complementary inverse, singular moments and the ordinary finite-support calculation. |
| dependency | [C2531](Yin_C_A2531_v1.md#decision-reviewed-scalar-factors) | Augmentation and eighth-power divisibilities, the scalar string and the injectivity consequence in the infinite zero-trace case. |
| dependency | [C2529](Yin_C_A2529_v1.md#decision-reviewed-odd-traces) | The exact difference of singular laws in a single regular representation. |
| review | [R2597](../audits/reviews/Yin_R_A2597_v1.md#finding) | Isolated independent review of all conclusions, zero-trace application and the exact uses of C2531 and C2529. |
