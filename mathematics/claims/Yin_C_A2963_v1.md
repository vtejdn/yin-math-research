---
author: Yin
---

# Uniform estimates down to rank for a subgroup killed in tracial matrix ultraproducts

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested how much of the obstruction to approximating a finite multiplication table persists when lattice costs are allowed to cancel.
On 1 January 2027 UTC I obtained the following extension of [C2439](Yin_C_A2439_v1.md#testing-a-word-by-matrix-limits) from finite-order words to a subgroup with finite abelianization.
Restricting the images of the individual differences allows the quadratic terms to be absorbed on a subspace of small codimension relative to the errors.
The resulting comparison controls regularized log singular values of arbitrary rectangular word matrices down to any choice of precision.

## Statement

### Words and singular tails

Let
\[
           G=\langle x_1,\ldots,x_l\mid R_1,\ldots,R_h\rangle
\]
be a finite presentation and \(w_1,\ldots,w_m\) a nonempty finite list of words.
Assume

* the subgroup \(H\) they generate in \(G\) has finite abelianization, and
* every homomorphism of \(G\) into the unitary group of any tracial matrix ultraproduct kills \(H\).

Take any tuple \(X\) of ordinary unitary matrices of size \(d\).
Write \(\tau=d^{-1}\operatorname{Tr}\) and \(p_A(u)=\tau\mathbf1_{(u,\infty)}(|A|)\).
There is a constant \(C\ge1\) depending only on the fixed data such that for every \(u>0\),
\[
 \sum_i p_{w_i(X)-I}(u)
   \le C\sum_j\big(p_{R_j(X)-I}(u/C)+\|R_j(X)-I\|_2^2\big),            \tag{1}
\]
where \(\|B\|_2^2=\tau(B^*B)\).
For **every** finite-valued nondecreasing concave \(f:[0,\infty)\to[0,\infty)\) with \(f(0)=0\), the same constant after enlargement gives
\[
       \sum_i\tau f(|w_i(X)-I|^2)
            \le C\sum_j\tau f(|R_j(X)-I|^2).                        \tag{2}
\]
This includes rank by a jump at zero.
It includes the normalized Schatten costs to their respective powers \(0<p\le2\).
One can also take independent infima over scalar phases for each word in (2), and replace the left list by any fixed finite list in the normal closure of \(H\) in \(G\), changing the constant as needed.
When \(H=G\) the second hypothesis alone suffices.

### Word matrices

Let \(P,Q\) be two fixed \(a\)-by-\(b\) complex matrices of finite sums of words in the free group on these generators, agreeing over the group algebra of \(G/\langle\!\langle H\rangle\!\rangle\).
Take the trace on their input space to be \(d^{-1}\operatorname{Tr}\), of mass \(b\).
For a constant \(C_{P,Q}\) independent of \(X,d,f\),
\[
 d^{-1}\operatorname{Tr} f(|P(X)-Q(X)|^2)
                  \le C_{P,Q}\sum_j\tau f(|R_j(X)-I|^2).             \tag{3}
\]
Let \(s_i(P(X)),s_i(Q(X))\) be the decreasing singular values on all \(bd\) input coordinates including any zeros.
At every \(\delta>0\),
\[
 \boxed{\quad
   \frac1d\sum_{i=1}^{bd}
       \left|\log\frac{\sqrt{\delta^2+s_i(P(X))^2}}
                         {\sqrt{\delta^2+s_i(Q(X))^2}}\right|
       \le 2 C_{P,Q}\sum_j\tau\log\left(I+\frac{|R_j(X)-I|}{\delta}\right).
       \quad}                                                        \tag{4}
\]
In particular if \(H=G\), one may take \(Q=P(1,\ldots,1)\) for any such \(P\).
The conclusions refer to ordinary matrices.
No determinant comparison for the regular representation of \(G\) is assumed.

## Argument

### Restricting the images of the differences

Let \(U_i=w_i(X)\), \(A_i=U_i-I\), \(B_j=R_j(X)-I\).
By [C2439 (1)](Yin_C_A2439_v1.md#testing-a-word-by-matrix-limits) at the single scale two, the second assumption gives
\[
                       \sum_i\|A_i\|_2^2\le C_0\sum_j\|B_j\|_2^2 .     \tag{5}
\]
Indeed that cost is exactly one quarter of the squared normalized Hilbert–Schmidt norm of the difference from the identity.
Use the estimate for each fixed word and add.
If \(H=G\), any nonzero finitely generated abelian quotient would admit a nontrivial unitary character by the structure of finitely generated abelian groups.
Such a character gives a homomorphism in the second assumption by scalar matrices.
Thus the abelianization is trivial in that case.

Since \(H\) has finite abelianization there is a positive integer \(k\) and for each \(i\) a word \(V_i\) in \(m\) letters with exponent vector \(k e_i\) and \(V_i(w)=1\) in \(G\).
Indeed express \(w_i^k\) as a product of commutators in \(H\), choose representatives in the given generators of \(H\) and multiply by the inverse product.
Thus the free word \(V_i(w)\) is a fixed finite product of conjugates of the defining relators and their inverses.

Writing the matrices of the letters as \(I+A_j\) gives
\[
          V_i(U)-I=k A_i+\sum_\nu B_{i\nu} A_{s(i,\nu)}A_{t(i,\nu)}
                                                                    \tag{6}
\]
with finitely many terms and uniformly bounded left coefficients.
For an inverse letter use \(U_j^{-1}=I-A_j+U_j^{-1}A_j^2\).
More explicitly, on multiplying a word \(W\) by a last letter \(L\) on the right, expand
\[
       WL-I=(W-I)+(L-I)+(W-I)(L-I).
\]
The cross term can always be written as a sum with two rightmost differences by using the polynomial expansion in \(A_j\) for positive letters and the displayed inverse expression.
To justify the order when an inverse occurs between differences, factor the last letter difference as \(A_j\) for a positive letter and \(-A_j+A_j U_j^{-1}A_j\) for an inverse.
The second term here already equals \(U_j^{-1}A_j^2\), so any prefix can be kept as a bounded left coefficient of that square.
The linear part of the last difference leaves just a single \(A_j\) on the right, preceded in the cross term by a sum of bounded left multiples of other differences.
This proves (6) by induction, with the exponent vector supplying the first term.

Fix a small constant \(\theta>0\).
Use the subspace
\[
       E=\bigcap_{s,t=1}^m A_t^{-1}
                  \big(\operatorname{ran}\mathbf1_{[0,\theta]}(|A_s|)\big),
\]
where the superscript means preimage.
Each preimage loses at most the codimension of the target subspace, even for singular \(A_t\).
By (5),
\[
            \frac{\operatorname{codim}E}{d}
                 \le m\theta^{-2}\sum_s\|A_s\|_2^2
                 \le m\theta^{-2}C_0\sum_j\|B_j\|_2^2 .              \tag{7}
\]
For \(x\in E\) all products satisfy
\(\|A_s A_t x\|\le\theta\|A_t x\|\).
Taking \(\theta\) small enough in terms of (6) and \(k\), and summing the norm bounds, gives
\[
                  \sum_i\|A_i x\|\le (2/k)\sum_i\|(V_i(U)-I)x\| .
                                                                    \tag{8}
\]

By the free word identities each \(V_i(U)-I\) is a finite sum of unitary left and right multiples of some \(B_j\) up to sign, by telescoping the products and using \(R^{-1}-I=-R^{-1}(R-I)\).
For \(u>0\) restrict \(E\) further by requiring that each such right multiple applied to \(x\) lie in the spectral subspace of the corresponding \(|B_j|\) through \(u/C_1\).
Here the right multiple acting on \(x\) is the unitary on the right of \(B_j\).
Choose \(C_1\) sufficiently large in terms of the number of terms in (8) and \(k\).
Then \(\sum_i\|A_i x\|\le u\|x\|\) throughout this subspace.
The added codimension divided by \(d\) is bounded by the number of terms times \(\sum_j p_{B_j}(u/C_1)\).
Intersecting with the high spectral subspace of any \(|A_i|\) can now give only zero.
Thus (7) proves (1), with a fixed enlargement for the sum over \(i\).

### Passing through the scales

Use \(D_t(U)\) of C2439.
For \(0<t\le2\),
\[
                D_t(U)=\frac{2}{t^2}\int_0^t
                                   u p_{U-I}(u)\,du .
\]
Integrating (1) gives a bound of the left sum by a constant times \(\sum_j (D_{t/C}(R_j(X))+\|B_j\|_2^2)\).
Since \(D_{t/C}\le C^2D_t\) and \(\|B_j\|_2^2\le4D_t(R_j(X))\), this gives the bound at every scale with the same constant.
Taking \(t\downarrow0\) gives the rank inequality.
By [the phase and interpolation argument in C2439](Yin_C_A2439_v1.md#phases-concave-costs-and-finite-order), the bound holds also at every scale with independent phase infima and implies (2) in the ordinary form.
To obtain phase infima for a general \(f\) directly, let \(U\) have uniformly sampled eigenvalue \(z\), with \(z'\) an independent copy.
Then
\[
  \inf_{|\lambda|=1}\mathbb E f(|\lambda z-1|^2)
      \le\mathbb E f(|z\overline{z'}-1|^2)
      \le4\inf_{|\lambda|=1}\mathbb E f(|\lambda z-1|^2).
\]
The lower bound averages over \(z'\), and the upper bound uses the triangle inequality after rotating both points, with subadditivity of \(f\) and \(f(2x)\le2f(x)\) by concavity.
Apply (2) to the tuple \(X\otimes\bar X\).
This gives exactly the phase assertion.
For a fixed list in the normal closure, take products of conjugates modulo the relators, use [C2439 (5)](Yin_C_A2439_v1.md#common-bounds-and-group-quotients) for the ordinary costs at all scales and interpolate again before taking the tensor with the conjugate.
Here interpolation needs only \([0,4]\), by finite-dimensional spectral calculus as in C2439.

### Rectangular matrices

The difference \(P(X)-Q(X)\) is a finite sum of terms
\[
                         C_\nu\otimes U_\nu L_\nu V_\nu
\]
where \(C_\nu\) is a fixed numerical matrix, \(U_\nu,V_\nu\) are unitary and \(L_\nu\) is one of \(A_i,B_j\).
Indeed collect formal words in each entry by their images in the quotient group.
The coefficient sum in each fiber is zero, so subtract a single representative from each word in that fiber.
The quotient of each word by the representative belongs to the free group normal closure of the relators and \(w_i\).
Telescoping gives the stated expression.

For \(F=\sum_\nu\|C_\nu\|>0\) the input trace above \(u>0\) for the absolute value of this difference is at most
\[
                         b\sum_\nu p_{L_\nu}(u/F) .
\]
Indeed require for every term that the right unitary send each of the \(b\) components into the low spectral space of \(|L_\nu|\) through \(u/F\).
The norm bound on this intersection is \(u\) by the triangle inequality.
The same reasoning works at threshold zero.
Comparing tails of the finite spectra and using monotonicity of \(f\) gives
\[
       d^{-1}\operatorname{Tr} f(|P(X)-Q(X)|^2)
                       \le b\sum_\nu \tau f(F^2|L_\nu|^2).
\]
The case \(F=0\) is immediate.
Now \(f(F^2x)\le\max(1,F^2)f(x)\), so (2) proves (3).

### Shifted singular values

Set \(A=P(X)\), \(B=Q(X)\).
Write
\[
          T_A=\binom{I}{A/\delta},\qquad
          S=\begin{pmatrix} I&0\\ (A-B)/\delta&I\end{pmatrix}.
\]
Thus \(T_A=S T_B\), with \(T_B\) defined analogously.
The log singular values of \(T_A\) are nonnegative and equal to
\(\log\sqrt{\delta^2+s_i(A)^2}-\log\delta\).
The left side of (4) is therefore the area between the two positive log tails with trace \(d^{-1}\operatorname{Tr}\).
Indeed the superlevel sets of decreasing lists are initial intervals, so the lengths of their symmetric differences integrate to the distance between the lists.
By [C1312 (4)](Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) in both directions this is at most
\[
         d^{-1}\operatorname{Tr}\log^+|S|
                  +d^{-1}\operatorname{Tr}\log^+|S^{-1}| .
\]
The estimate applies to rectangular matrices and is independent of the minimality assumptions elsewhere in C1312.

By singular value decomposition of \((A-B)/\delta\), each shear is a direct sum up to unitary changes of identities and scalar shears with parameters of moduli \(s_i(A-B)/\delta\), omitting excess zero parameters.
For parameter modulus \(x\) the two singular values have product one and the larger is \(\sqrt{1+x^2/4}+x/2\le1+x\), by the two by two Gram matrix.
Each term in the last display is therefore bounded by \(d^{-1}\operatorname{Tr}\log(I+|A-B|/\delta)\).
Apply (3) with the increasing concave function \(f(x)=\log(1+\sqrt x/\delta)\).
This proves (4), with no dependence of the constant on the shift.

## Current assessment

[Selected decision](#decision-reviewed-all-scales)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:30 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite abelianization inside the kernel of all tracial matrix ultraproduct representations gives scale-uniform comparisons, including projective costs, rectangular differences and regularized log singular lists. |
| argument | [Argument](#argument) | Restricting the first differences to low spaces after taking preimages, absorbing quadratic terms, integrating tail comparisons, passing to conjugate tensors and using a rectangular shear. |
| dependency | [C2439](Yin_C_A2439_v1.md#decision-reviewed-uniform-word-costs) | Amplification at the single Hilbert scale, tracial quotients, product estimates for words, phases and interpolation. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Directed log tail comparison for arbitrary compatible products. |

### Decision reviewed-all-scales

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:36 |
| status | proved |
| reason | The common preimage subspace controls the quadratic terms at every scale. R2953 checks the full proof, the extensions for (2) and the two directed logarithmic estimates. Its attribution question is resolved by Theorem II.2.1 of Hun74. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finite abelianization inside the kernel of all tracial matrix ultraproduct representations gives scale-uniform comparisons, including projective costs, rectangular differences and regularized log singular lists. |
| argument | [Argument](#argument) | Restricting the first differences to low spaces after taking preimages, absorbing quadratic terms, integrating tail comparisons, passing to conjugate tensors and using a rectangular shear. |
| dependency | [C2439](Yin_C_A2439_v1.md#decision-reviewed-uniform-word-costs) | Amplification at the single Hilbert scale, tracial quotients, product estimates for words, phases and interpolation. |
| dependency | [C1312](Yin_C_A1312_v1.md#decision-reviewed-minimal-tails) | Directed log tail comparison for arbitrary compatible products. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, printed p. 76, decomposition into a finite direct sum of cyclic groups. |
| review | [R2953](../audits/reviews/Yin_R_A2953_v1.md#finding) | Independent review of the entire statement and argument, all scale and trace conventions, both directions of the shear and the indicated source interfaces. |

On 1 January 2027 UTC I checked the theorem and its proof on the retained page image of [Hungerford, printed p. 76](../literature/pdf/Hun74.pdf#page=102).
I accept it for the finitely generated abelian quotient here, without re-auditing the preceding structure results.
Projection onto any nonzero cyclic summand gives a nontrivial unitary character by sending its generator to a primitive root of the corresponding order, or to minus one in the infinite case.
