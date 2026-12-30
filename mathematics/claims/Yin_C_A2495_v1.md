---
author: Yin
---

# Exact low spectra of rational matrices under integral congruences

I developed the prime power step of [S49](../strategies/Yin_S_A0049.md#route) for Yin on 30 December 2026 UTC.
The size in [C2494](Yin_C_A2494_v1.md#statement) is efficient for primes in an interval.
Here I allow an arbitrary denominator and prescribe the multiplicity of the entire low spectrum, including zero.
The dependence on a prime power in the size bound is polynomial in the prime and the exponent.
The two tests at the end distinguish the actual and limiting nullities in [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).

## Statement

Use left convolution, regular trace \(\mathrm t\) summed on matrix diagonals, \(\nu\) for the kernel trace, and the sum \(\|\cdot\|_{\ell^1}\) of absolute group coefficients across all entries.
Let \(s(A)\) count the nonzero coefficients, with positions included.
Write \(\mu_X\) for the spectral measure of a selfadjoint \(X\) with this trace and use the omitted-zero logarithm \(\mathcal P\) of [A0006](../tasks/Yin_T_A0006_v2.md#contract).
Let \(U\) be the fixed universal finitely presented torsion-free group of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).

Take integers \(Q,r\ge1\) and \(0<\delta<1/2\).
Use the parameters
\[
  M=2rQ,\qquad P_*=\max_{p\mid M}p\quad(p\text{ prime}),\qquad
  T=2+P_*+\log M+\delta^{-1}.
\]
There are integers \(k,J\) with
\[
          2\le J\le k,\qquad J\ge(1-\delta)k,\qquad k\le T^{O(1)}
\]
and increasing projections \(E_j\in M_k(C^*_r(U))\) for \(0\le j\le J\) with \(\mathrm t(E_j)=j\).
Here \(C^*_r\) denotes the reduced group algebra completed in operator norm.
These choices work simultaneously for all the following data.

Let \(G\) be any discrete group, \(h\ge1\), \(A\in M_h(\mathbb QG)\) with \(QA\) integral, \(C\in M_h(\mathbb ZG)\) and \(\Lambda\ge1\).
There are \(B_j\in M_{hk}(\mathbb Z[G\times U])\) such that, writing \(\varepsilon_U\) for killing the second factor and \(e_j=I_h\otimes E_j\),
\[
 \begin{split}
   \varepsilon_U(B_j)&= C\otimes I_k,\qquad B_j\equiv C\otimes I_k\bmod r,\\
   B_j e_j=e_j B_j&=A\otimes E_j,\\
   (I-e_j)\operatorname{Re}(B_j)(I-e_j)&\ge\Lambda(I-e_j),\\
   B_{j-1}-B_j&\ge0,\qquad
        \operatorname{rk}(B_{j-1}-B_j)=h\qquad(1\le j\le J).
 \end{split}                                                         \tag{1}
\]
The real part means \((B+B^*)/2\).
One can take all the \(B_j\) selfadjoint when \(A,C\) are selfadjoint, and then positive if \(A\ge0\).
With absolute exponents throughout,
\[
   \max_j\|B_j\|_{\ell^1}
       \le r T^{O(1)}\big(2+h+\Lambda+s(A)+\|A\|_{\ell^1}
                                      +\|C\|_{\ell^1}\big)^{O(1)}.     \tag{2}
\]
In particular a prescribed high multiplicity for the denominator prime can be used even at small coefficient cost when \(r\) is fixed.

For every \(z\in\mathbb C\) with \(\operatorname{Re}z<\Lambda\) one has equality of measures
\[
       \mu_{|B_j-zI|}=j\,\mu_{|A-zI|}
                \quad\text{on }[0,\Lambda-\operatorname{Re}z).        \tag{3}
\]
Thus \(\nu(B_1)=\nu(A)\).
For \(1\le j\le J\),
\[
 0\le \mathcal P(B_j)-j\,\mathcal P(A)
       \le h(k-j)\log\max(1,\|B_j\|_{\ell^1})                          \tag{4}
\]
when \(\mathcal P(A)>-\infty\), and otherwise \(\mathcal P(B_j)=-\infty\).
In particular, the two torsion-free questions of A0006, individual finiteness and uniform lower bounds at fixed size and coefficient sum, can each be tested on integral positive matrices of identity augmentation congruent to the identity modulo any one fixed \(r\).
The construction also applies with \(G\) finitely presented and torsion-free, in which case the whole product embeds back into \(U\).

### Two tests on a fixed finitely presented group

Use \(P_{\rm fp}=P(U)\) of [C1359 v2](Yin_C_A1359_v2.md#consequences).
For a real constant \(c>0\) and integer \(N\ge2\) consider the positive integral matrices \(B\) over \(P_{\rm fp}\), of size \(l\), satisfying
\[
 \begin{gathered}
  l,\ \|B\|_{\ell^1}\le N^c,\qquad
  \varepsilon B=I_l,\qquad B\equiv I_l\bmod N,\\
  \operatorname{spec}(B)\subset[0,2^{-N}]\cup[N,\infty),\qquad
  \mu_B((0,2^{-N}])\ge (1-1/N)l .                                    \tag{5}
 \end{gathered}
\]
The augmentation condition makes every such matrix the identity under every homomorphism of \(P_{\rm fp}\) to a group of the class \(\mathcal X\) there.

* A0004 fails if and only if for some \(c\) and all sufficiently large \(N\) the **actual** nullities in (5) contain a subset of \([0,1]\) dense in that interval.
* A0001 fails if and only if for some \(c\) and all sufficiently large \(N\) the masses at zero in **weak limits** of the measures in (5) include all of \([0,1]\).

In each assertion the witnesses, or the sequences for the limits, can use a single size for each \(N\).
The limits are taken at fixed \(N\).
If A0004 holds and A0001 fails, all the limits with prescribed mass in \([0,1]\) required here can be obtained from injective matrices.
For any strictly positive prescribed mass their logarithms tend to \(-\infty\).
This gives restrictions on the tests, leaving both conjectures and the torsion-free questions of A0006 open.

## Argument

### A large kernel with an invertible coordinate map

In this proof a polynomial bound without further parameters means a bound \(T^{O(1)}\) with an absolute exponent.
Fix once and for all the finitely presented torsion-free group \(D\) and the matrix of [C2013 (1)](Yin_C_A2013_v1.md#statement) for modulus two.
Also use its positive integral scalar \(F\) of augmentation zero bounded below by a fixed positive constant, as constructed [inside \(D\)](Yin_C_A2013_v1.md#compression-to-any-requested-number-of-coordinates).
Take the smallest power of two \(d\ge 4/\delta\).
On separate copies of \(D\), tensor the matrix \(\log_2 d\) times to get the integral matrix
\[
      S=\binom{1}{Z^*}B(1,Z)\in M_d(\mathbb Z[D^{\log_2 d}]),
               \qquad B>0,\quad\varepsilon S=I_d .                    \tag{6}
\]
Indeed the tensor of the pivot factorizations in C2013 has the first coordinate as shown.
The pivot \(B\) is invertible, and \(\|B^{-1}\|,\|Z\|,\|S\|_{\ell^1}\) are polynomially bounded by the fixed tensor factors.
The nonzero spectrum of \(S\) has a polynomial lower bound \(T^{-O(1)}\) since
\(B^{1/2}(1+ZZ^*)B^{1/2}\ge B\).
On \(\ker S\) projection onto the last \(d-1\) coordinates is bijective with inverse \(x\mapsto(-Zx,x)\).
Thus \(S\) has rank one.
Write
\[
        y=I_d-S=\sum_{\alpha=1}^a n_\alpha E_{i_\alpha j_\alpha}
                                      (1-g_\alpha).
\]
Here \(a\) and the absolute coefficients are polynomially bounded by collecting the nonidentity terms and using zero augmentation.
Every \(g_\alpha\) has infinite order.

### The moduli and the auxiliary coordinates

For each exact prime power \(p^{m_p}\Vert M\), use [C2484 (1)–(2)](Yin_C_A2484_v1.md#statement) at this prime and exponent.
There is a choice of field size \(q_p\), a power of \(p\), giving a factorization of \((1-\zeta_p)I_{n_p}\) modulo \(p^{m_p}\) through \(w_p\) coordinates with
\[
           w_p/n_p\le 81\cdot40^5/q_p .
\]
Choose \(q_p\) to be the least such power at least
\[
             \max\{40,\ 64\cdot81\cdot40^5 (a+1)
                                   (1+\textstyle\sum_{p\mid M}m_p)/\delta\}.
\]
It is polynomially bounded since the rounding costs at most \(P_*\) and the sum of exponents is at most \(\log_2 M\).
The sizes and the numbers of labels in C2484 are therefore polynomially bounded as well.

Take the direct product of the group of (6) and all the groups from these factorizations.
For each \((p,\alpha)\) adjoin a stable letter conjugating \(\zeta_p\) to \(g_\alpha\).
Both elements have infinite order, so the cyclic HNN steps give embeddings and preserve torsion-freeness by [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
The result is finitely presented and embeds in \(U\).
Right cosets preserve the regular calculations, including the operator bounds.
Use
\[
              t=\max_p n_p,\qquad k=td,\qquad S_*=I_t\otimes S .
\]
Repeat the two factors for \(p\) diagonally \(\lceil t/n_p\rceil\) times and retain the first \(t\) output rows and input columns.
For each term of \(y\) use the resulting pair between the \(i_\alpha\) and \(j_\alpha\) positions in the \(t\) copies.
Multiply the outside ends by the stable letter and its inverse, respectively, and include \(n_\alpha(M/p^{m_p})^{-1}\) in the left factor modulo \(p^{m_p}\).
The multiplier uses the inverse of the cofactor of this prime power.
Concatenating the middle coordinates gives factors \(U_p,V_p\) with
\[
   (M/p^{m_p}) U_pV_p\equiv I_k-S_*\pmod {p^{m_p}},
         \qquad U_p:k\times b_p,\quad V_p:b_p\times k ,
\]
where \(b_p=a\lceil t/n_p\rceil w_p\).
In particular, writing \(b=\sum_p m_p b_p\), we have
\[
            b\le 2at\sum_p m_p w_p/n_p\le \delta t/32 .              \tag{7}
\]

### A common pair of integral factors for all numerators

For each \(p\), write \(m=m_p\) in this paragraph.
Use the \(m\)-by-\(m\) block matrix \(N_p\) with identity blocks of size \(b_p\) on the first superdiagonal and zeros elsewhere.
Set \(P_p=pI-N_p\).
Index the blocks by \(0,\ldots,m-1\), so
\[
 (P_p^{-1})_{ij}=
   \begin{cases}
     p^{i-j-1}I_{b_p}&i\le j,\\
     0&i>j .
   \end{cases}
\]
Expand all collected coefficients of \(U_p,V_p\) into base \(p\) digits using representatives between zero and \(p^m-1\).
Put the digits of \(U_p\) in horizontal blocks in increasing order and those of \(V_p\) in vertical blocks in **decreasing** order.
Call the resulting integral matrices \(L_p,R_p\).
For an integer \(x\) let \(x_s\) be the digits of its representative modulo \(p^m\) and set \(D_p(x)=\sum_{s=0}^{m-1} x_s N_p^s\).
The weight in \(P_p^{-1}N_p^s\) for left digit \(i\) and right digit \(j\) is \(p^{i+j+s-m}\) when \(i+j+s<m\), and zero otherwise.
All discarded terms would have integral weights.
Consequently \(L_p P_p^{-1}D_p(x) R_p\) agrees with \(x U_p V_p/p^m\) modulo the integral group matrices, using any integral representatives in the latter expression.

Let \(P,D(x)\) be the direct sums of \(P_p,D_p(x)\), and let \(L,R\) concatenate the \(L_p\) horizontally and stack the \(R_p\) vertically.
The congruences at the separate prime powers imply
\[
   L P^{-1}D(x)R-\frac{x}{M}(I_k-S_*)\in M_k(\mathbb ZU)
                               \qquad(x\in\mathbb Z).                 \tag{8}
\]
Indeed after multiplying by \(M\), modulo \(p^{m_p}\) only the term at \(p\) and the target remain.
The coefficient norms of \(L,R,P,P^{-1},D(x)\) are polynomially bounded uniformly in \(x\) by the sizes, label bounds, digits and inverse formula above.

In (8) we may change
\[
                     L\mapsto L+W P,\qquad R\mapsto R+P V             \tag{9}
\]
for arbitrary integral \(W,V\) of the appropriate sizes.
The new cross terms are integral because \(D(x)\) commutes with \(P\).
This freedom makes it possible to prescribe all the multiplicities below.

### Gaps for a nested family of kernels

Let \(n=k-t\).
Write \(W_0\) for the \(n\) coordinate rows dropping the first position of each copy in (6), and partition these rows into \(W_1,W_2,W_3\) of lengths \(b,b,n-2b\).
Let \(K=\ker S_*\).
On \(K\), \(W_0\) is bijective with polynomially bounded inverse by (6).
In (9) take \(W=m_0 W_1^*\), \(V=m_0 W_2\) with a large positive integer \(m_0\), and henceforth use the modified \(L,R\).
The stack
\[
                        \mathcal L=\begin{pmatrix}L^*\\ R\\ W_3\end{pmatrix}
\]
is again bijective from \(K\) onto the full \(n\)-coordinate space with polynomially bounded inverse.
Indeed premultiplication by
\(\operatorname{diag}(m_0^{-1}(P^*)^{-1},m_0^{-1}P^{-1},I)\)
gives \(W_0\) plus the original first two blocks multiplied by the corresponding inverse factors.
Choose \(m_0\) polynomially bounded and large enough that on \(K\) the perturbation has norm at most half the reciprocal of the inverse norm of \(W_0|_K\).
The inverse series and the polynomial norm of the premultiplier give the assertion.
All new coefficient bounds remain polynomial.

Set \(J=n-2b\) and for \(0\le j\le J\) take the first \(n-j\) rows \(\mathcal L_j\) of \(\mathcal L\).
Thus these rows always include \(L^*,R\).
On \(K\) the shortened map is onto with a polynomially bounded right inverse by zero extension of the data.
Take
\[
 E_j=\pi_{K\cap\ker\mathcal L_j},\qquad
 H_j=S_*^*(F I_k)S_*+\mathcal L_j^*(F I_{n-j})\mathcal L_j .            \tag{10}
\]
Surjectivity and \(\mathrm t(\pi_K)=n\) give trace \(j\) for \(E_j\).
The projections increase, and \(J\ge(1-\delta)k\) by \(d\ge4/\delta\) and (7), in particular \(J\ge2\).
The matrices \(H_j\) are integral positive of zero augmentation and polynomially bounded coefficient norm.
They have kernels \(E_j\) and a uniform lower bound \(T^{-O(1)}\) on their complements.
To see the bound, the distance from a vector \(v\) to \(K\) is at most a polynomial times \(\|S_*v\|\) by (6).
Correct its orthogonal projection onto \(K\) using the indicated right inverse of \(\mathcal L_j|_K\).
The total distance to the joint kernel is thus at most a polynomial times \(\|S_*v\|+\|\mathcal L_j v\|\).
Use the fixed positive lower bound for \(F\) in (10).
The spectral gap puts \(E_j\) in the reduced matrix algebra by continuous functional calculus.
For \(1\le j\le J\), \(H_{j-1}-H_j\) is \(u^*F u\) for one coordinate row \(u\) of \(W_3\).
Its rank is exactly one.

### Integral lifting and the complementary spectrum

For \(x\in\mathbb Z\) set
\[
       X(x)=\frac{x}{M}(I_k-S_*)-L P^{-1}D(x)R,\qquad
       Y(x)=X(x)-S_*\,\varepsilon(X(x))\,S_* .
\]
Both matrices are integral by (8)–(9).
The second has augmentation zero by (6).
Both reduce every \(E_j\) and act there by \(x/M\), because \(S_*,L^*,R\) vanish on \(E_j\).
Their coefficient norms are bounded by \(T^{O(1)}(1+|x|/M)\).

Take \(a_0=2\) when \(A,C\) are both selfadjoint and \(a_0=1\) otherwise.
Expand \((A-C)/(a_0 r)\) into rational multiples \(x/M\) of individual group labels in individual matrix positions, which is possible by \(M=2rQ\).
Replace each such coefficient by \(Y(x)\) in the second factor to obtain \(Z_0\).
Use \(Z_1=Z_0+Z_0^*\) for \(a_0=2\) and \(Z_1=Z_0\) otherwise.
Then
\[
   \varepsilon_U(Z_1)=0,\qquad
   Z_1 e_j=e_j Z_1=((A-C)/r)\otimes E_j,\qquad
   \|Z_1\|_{\ell^1}\le T^{O(1)}
                (1+s(A)+\|A\|_{\ell^1}+\|C\|_{\ell^1}).
\]
Here \(s(C)\le\|C\|_{\ell^1}\) by integrality.
Finally put
\[
                  B_j=C\otimes I_k + r Z_1 + r m_1 I_h\otimes H_j .   \tag{11}
\]
Take one positive integer \(m_1\) large enough that \(m_1\) times the common lower bound in (10) is at least
\(\Lambda+\|C\|_{\ell^1}+\|Z_1\|_{\ell^1}\).
One can take the ceiling of this threshold divided by the lower bound.
This proves (1) and (2), including the selfadjoint and positive cases.
On the complement of \(e_j\) the real part of \(B_j-zI\) is bounded below by \(\Lambda-\operatorname{Re}z\).
When positive this bounds the singular spectrum there from below by the same number by Cauchy–Schwarz.
On \(e_j\) the product trace multiplies the original spectral measure by \(j\).
This gives (3) and integrating at zero gives (4), since the entire complementary spectrum of \(|B_j|\) lies above or at one.

For the determinant tests apply \(j=1\) to the positive integral input \(A=X^*X\) with \(C=I_h\), \(Q=1\), \(\Lambda=1\) and \(\delta=1/4\).
The kernel is unchanged from \(X\) and \(\mathcal P(A)=2\mathcal P(X)\).
At fixed \(r\), size and coefficient sum of \(X\), all costs in (2) and (4) are bounded.
The product group preserves torsion-freeness.
The reverse implication follows by restriction.
If considering uniform bounds separately on each fixed group, the product is fixed for that group too.
For finitely presented torsion-free \(G\) use the universality of \(U\) again.

### Actual and limiting nullities

The [group \(P_{\rm fp}\) of C1359 v2](Yin_C_A1359_v2.md#consequences) is finitely presented and torsion-free, contains \(U\), and has only trivial homomorphisms into members of \(\mathcal X\).
This gives the assertion about augmentation.
If A0004 fails, \(U\) has a nonintegral complex nullity by universality.
Use the [actual-nullity alternative of C413](Yin_C_A0413_v1.md#two-ways-in-which-the-test-could-fail) for a fixed triple and integral matrices \(M_i\) over \(U\) of some size \(f\).
Their nullities contain a subset of \([0,1]\) dense there.
If A0001 fails, use the same section of C413 for a fixed triple for which the masses at zero in weak limits of the spectral measures of \(M_i^*M_i\) include every number in \([0,1]\).
The normalization there is a fixed positive scalar, so removing it only rescales the measures in their spectral variable.
Both uses have bounded coefficient sum independently of \(i\).

For each \(N\ge2\) take
\[
  \delta=1/(4N),\qquad \Lambda=r=N,\qquad
  Q=2^{N+d_0},\qquad
  A_i= Q^{-1}(M_i^*M_i\oplus I_{4N f}),\qquad C=I_{(4N+1)f}
\]
with a fixed integer \(d_0\ge0\) such that \(2^{d_0}\ge\sup_i\|M_i\|_{\ell^1}^2\).
Use \(G=U\) and \(j=J\) throughout.
The size \(l=k(4N+1)f\) and coefficient sum in (2) are at most \(N^c\) for one fixed \(c\) and all large \(N\), since \(P_*\le N\), \(\log M=O(N+\log N)\) and the number of input coefficients is \(O(N)\).
The product \(U\times U\) embeds in \(U\) and hence in \(P_{\rm fp}\), preserving all the requirements.
The complementary spectrum starts at \(N\) and \(\|A_i\|\le 2^{-N}\).
Even the identity padding alone gives positive low mass fraction at least
\[
                      \frac{J}{k}\frac{4N}{4N+1}\ge 1-1/N.
\]
Thus (5) holds for every \(i\).
The nullities are exactly \(J\nu(M_i)\), so in the actual case restriction to the values in \([0,1]\) gives the claimed density.

At fixed \(N\), given \(\theta\in[0,1]\) in the limit case, choose a subsequence giving limiting mass \(\theta/J\) for the Gram measures.
On the prescribed corner scaling by \(1/Q\), adding the fixed positive atom and multiplying by \(J\) give limiting mass \(\theta\).
The complementary measures are supported in one compact interval bounded away from zero by (2) and (1).
Passing to a further weakly convergent subsequence of those finite measures preserves this limiting mass.
If A0004 holds, the original nullities are integers.
They eventually vanish on the chosen subsequence because their upper limit is at most \(\theta/J<1\) by the closed-set inequality for weak convergence.
Thus the resulting matrices are eventually injective.
For \(\theta>0\) and every \(0<\eta<1\) their mass in \((0,\eta)\) is eventually at least \(\theta/2\) by weak convergence and injectivity.
The positive logarithmic contributions are uniformly bounded at fixed \(N\) by (2).
Letting \(\eta\) decrease to zero proves logarithmic divergence along the sequence.

Conversely, A0004 forces integer actual nullities in (5).
Under A0001 all the limiting masses at zero at fixed \(N,c\) are integers too.
Indeed pass to a subsequence with the same size, integral coefficient matrices and number of distinct group labels, possible by the coefficient bound.
Pass diagonally to a further subsequence where each word in the labels is eventually always trivial or eventually always nontrivial.
The free group on these labels modulo the eventually trivial words is torsion-free, since every approximating group is torsion-free.
The same matrix on the limiting labels is selfadjoint by the word equalities and has the limiting spectral measure by convergence of each moment on a uniformly bounded interval.
Thus its kernel trace, an integer under A0001, is the limiting mass at zero.
This proves both equivalences.

## Current assessment

[Selected decision](#decision-reviewed-low-spectra)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:46 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact low spectra (1)–(4), the costs, positivity, determinant tests and both equivalences for (5). |
| argument | [Argument](#argument) | Whole proof including (6)–(11), the gaps, nested kernels and fixed-size weak limits. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | A fixed integral rank-one positive matrix with identity augmentation and invertible first pivot, its tensor factorization and an invertible positive integral scalar of zero augmentation. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Prime power factorizations with controlled widths and numbers of labels in finitely presented torsion-free groups. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality, cyclic HNN steps, and the actual and limiting alternatives for fixed integral triples. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | The fixed finitely presented torsion-free group containing the universal group and triviality of the stated images. |
| support | [C2494](Yin_C_A2494_v1.md#decision-reviewed-common-grid) | Earlier common space for a squarefree denominator. |

### Decision reviewed-low-spectra

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:50 |
| status | proved |
| reason | The prime power pivots preserve integrality under the changes of both factors. The coordinate map on the original kernel permits all the shortened stacks with a common bound for the right inverses. I accept the spectral identities and both fixed-group tests with limits at fixed N. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact low spectra (1)–(4), the costs, positivity, determinant tests and both equivalences for (5). |
| argument | [Argument](#argument) | Whole proof including (6)–(11), the gaps, nested kernels and fixed-size weak limits. |
| dependency | [C2013](Yin_C_A2013_v1.md#decision-reviewed-congruence-graph) | A fixed integral rank-one positive matrix with identity augmentation and invertible first pivot, its tensor factorization and an invertible positive integral scalar of zero augmentation. |
| dependency | [C2484](Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Prime power factorizations with controlled widths and numbers of labels in finitely presented torsion-free groups. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality, cyclic HNN steps, and the actual and limiting alternatives for fixed integral triples. |
| dependency | [C1359 v2](Yin_C_A1359_v2.md#decision-reviewed-local-development) | The fixed finitely presented torsion-free group containing the universal group and triviality of the stated images. |
| support | [C2494](Yin_C_A2494_v1.md#decision-reviewed-common-grid) | Earlier common space for a squarefree denominator. |
| review | [R2468](../audits/reviews/Yin_R_A2468_v1.md#finding) | Complete proof and uses of the four declared dependencies at their interfaces, including the digit order, uniform inverse bounds, nested projections, actual nullities and weak limits. |
