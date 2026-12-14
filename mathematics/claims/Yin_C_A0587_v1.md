---
author: Yin
---

# Comparing rational evaluations in the affiliated algebra and the completion at a prime

The main agent for Yin developed this argument on 14 December 2026 UTC for [S25](../strategies/Yin_S_A0025.md#powers-of-the-error-in-a-modular-inverse), [S13](../strategies/Yin_S_A0013.md#rational-coefficients-and-subgroup-cosets), [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The [bordered test of C582](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) asks when a nonzero reduction forces positive regular rank after elimination.
The [kernel calculation of C584](Yin_C_A0584_v1.md#a-determinant-identity-and-the-rank-increase) gives one implication for all precisions together.
For the other implication we adapt the [infinite cyclic coordinates of C434](Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism).
One can clear many conjugate denominators without a logarithmic cost, even though their support may be large.
A finite cyclic base yields a separate quantitative argument.

## Statement

### Two evaluations of an inverse

Use a discrete group \(G\), left convolution, regular trace summed on matrix diagonals, affiliated algebra \(U_G\) and logarithmic determinant \(\mathcal P_G\) with zero singular values omitted.
Write \(D(G)\) for \(\mathcal P_G(T)\ge0\) on integral square group-ring matrices of all sizes.
Fix a prime \(p\).
Use the completion
\[
           \mathcal B_p(G)=\varprojlim_{a\ge1}(\mathbb Z/p^a\mathbb Z)G ,
\]
so the reductions have finite support separately at each precision.
Equivalently the coefficients belong to \(\mathbb Z_p\) and only finitely many have valuation below any given bound.
Let \(A\) be a square integral group-ring matrix of positive size \(n\), invertible after reduction modulo \(p\).
Take an integral row \(B\) and column \(C\).
All three are over \(G\).
Under \(D(G)\) one has both evaluations
\[
             x_\infty=B A^{-1} C\in U_G,\qquad
             x_p=B A^{-1} C\in\mathcal B_p(G) .                         \tag{1}
\]
The two inverses use their indicated rings.
Write \(J\wr G=J^{(G)}\rtimes G\) for the restricted wreath product with left translation.

1. Under \(D(G)\), \(x_p=0\) implies \(x_\infty=0\).
   The subring of \(\mathcal B_p(G)\) of the values (1) therefore maps onto the corresponding subring of \(U_G\) by evaluation on the same expressions.
2. Either of the following hypotheses suffices for this map to be an **isomorphism**.
   \[
                   D(\mathbb Z\wr G)
           \qquad\text{or}\qquad
                   D((\mathbb Z/l\mathbb Z)\wr G)
                           \quad(l\ge2,\ p\nmid l).                       \tag{2}
   \]
   Each includes \(D(G)\) by restriction.
   The first wreath product is torsion-free whenever \(G\) is, by projection to \(G\) and torsion-freeness of the base.
3. Suppose \(D(G)\) holds and the evaluation map has nonzero kernel.
   Then in the first wreath product there are **injective** integral matrices \(T_a\) of one fixed size and a finite constant \(c\), with
   \[
                         \mathcal P(T_a)=c-a\log p\qquad (a\ge1).        \tag{3}
   \]
   More precisely one can take \(c=s\mathcal P_G(A_0)\), with \(A_0\equiv I\pmod p\) a fixed normalized pivot for a witness whose residue is nonzero, \(s\) the size of that residue support and matrix size \(s\operatorname{size}(A_0)+1\).
   The matrix labels and norms are allowed to vary.
   Every determinant in (3) is strictly positive.
   This construction alone does not give a single matrix of determinant zero.

### Quantitative comparison and consequences

Set \(f=x_p\bmod p\).
If \(f\ne0\) has support size \(s\), under the finite cyclic hypothesis in (2) we have
\[
           \operatorname{rk}_G(x_\infty)\ \ge\ \frac{1}{2s-1}.            \tag{4}
\]
The same estimate holds under \(D(G)\) alone if **some one** element of \(\operatorname{supp}f\) can be separated from all the others by a homomorphism to a sofic group.
In particular a nonzero residue of an element of the kernel of the evaluation map has no singleton fibre under the projection to the quotient by the [sofic radical of C580](Yin_C_A0580_v1.md#statement).
This last assertion concerns any \(G\) satisfying \(D(G)\).

Both hypotheses of (2) imply [C582 (3)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) at this prime.
The second gives a rank excess at least (4) there.
For either hypothesis, the group algebra of \(G\) over **every field of characteristic \(p\)** is stably finite.
Here this means that \(XY=I_n\) implies \(YX=I_n\) in all matrix sizes.
It suffices for all primes at once to assume \(D(\mathbb Z\wr G)\), or just
\(D((\mathbb Z/6\mathbb Z)\wr G)\).
In these two cases if a matrix value (1) has entries of finite group support in \(U_G\) and \(A\) is invertible modulo \(m\ge2\), the entries are rational, integral at the primes dividing \(m\), and their reductions agree with the modular evaluations.
We do not claim (2) for arbitrary \(G\) satisfying \(D(G)\).

## Argument

### Rational operations and powers of a prime

The reduction of \(A\) has a two-sided inverse by hypothesis.
The inverse in \(U_G\) follows from [C469, part 3](Yin_C_A0469_v1.md#statement) and finiteness of the matrix algebra.
Choose an integral lift \(F\) of the inverse modulo \(p\).
The products \(AF\) and \(FA\) are the identity modulo \(p\) and invert by convergent geometric series in the completion, giving the same right and left inverse for \(A\).
Also \(F\) is invertible at both evaluations.
We may replace \(A,B\) by \(AF,BF\), respectively.
Thus we may and shall take
\[
                       A=I-p Z,\qquad Z\in M_n(\mathbb ZG).
\]

Both value sets in (1) contain integral group-ring elements by taking \(A=1\).
Sums use block diagonal pivots with the rows and columns concatenated, and negatives use a change of sign.
For a product of two values use pivot, row and column
\[
               \begin{pmatrix}A_1&-C_1 B_2\\0&A_2\end{pmatrix},
               \qquad (B_1,0),\qquad \binom0{C_2} .
\]
This pivot is invertible modulo \(p\).
These operations compute the desired expressions at both evaluations, and the normalization is available again.

With \(V=(A\ C)\), \(Y=(B\ 0)\), and \(S_a=\sum_{j=0}^{a-1}(pZ)^j\), one has
\[
                 BS_a V\equiv (B\ \ BS_a C)\pmod {p^a}.                 \tag{5}
\]
If \(x_p=0\), the right side is \(Y\) modulo \(p^a\).
Apply [C584 (1)](Yin_C_A0584_v1.md#a-determinant-identity-and-the-rank-increase) with \(q=p^a\).
For \(E=\ker V\ominus(\ker V\cap\ker Y)\), it gives
\[
                  (\dim_G E)a\log p
                        \le\mathcal P_G(V)+\mathcal P_G(Y|_E).
\]
The fixed right side is bounded above by the positive logarithms of two bounded matrices or restrictions with finite trace.
Hence \(\dim_G E=0\).
The column \(\binom{-A^{-1}C}{1}\) is killed by \(V\) and therefore by \(Y\).
This says \(x_\infty=0\).
For the affiliated column the statement follows by factoring it through the kernel projection, or by first multiplying it on the right by a bounded injective operator giving a bounded column.
This proves part 1, using differences of expressions for well-definedness.

If \(x_\infty=0\) and \(x_p\ne0\), we may arrange that \(x_p\) is nonzero already modulo \(p\).
Indeed if \(x_p\bmod p=0\), then \(BC=pD_0\) for an integral group polynomial \(D_0\).
In both rings
\[
                    BA^{-1}C=p\big(D_0+B A^{-1}Z C\big).              \tag{6}
\]
The expression in parentheses still has the form (1) by closure under sums.
The analytic value stays zero and the valuation of the nonzero completed value drops by one.
This operation terminates because some coefficient is nonzero.
It also preserves analytic rank when that rank is positive.

### Interpolation with one infinite cyclic coordinate at every site

Take a witness with \(x_\infty=0\) and nonzero \(f=x_p\bmod p\) as above.
By left translation and multiplication by an integer prime to \(p\), normalize the identity coefficient of \(f\) to one.
Write \(S=\operatorname{supp}f\setminus\{1\}\), so \(|S|=s-1\).
In the wreath product \(W=\mathbb Z\wr G\), let \(z_g\) be its commuting base generators, and set
\[
        \prod_{g\in S}(X-z_g)=\sum_{j=0}^{s-1} d_j X^j,\qquad
                          h=\prod_{g\in S}(z_1-z_g).
\]
For \(S=\varnothing\) use the constant polynomial one.
In the terminology of [C434](Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism) this computes all the successive differences with \(s\) copies of the initial expression.
More precisely let
\[
  A'=\operatorname{diag}(A,\ldots,A),\qquad
  B'=(d_j B)_{j=0}^{s-1},\qquad C'=(C z_1^j)_{j=0}^{s-1}
\]
with \(s\) copies and \(C'\) stacked as a column.
Then
\[
         B'(A')^{-1}C'=0\quad\text{in }U_W,\qquad
                          B'C'\equiv h\pmod p .                         \tag{7}
\]
For the first equality use subgroup inclusion and the fact that the sum is \(\sum_j d_j x_\infty z_1^j\).
For the second, \(g z_1^j=z_g^j g\) gives evaluation of the displayed polynomial at \(z_g\) on the coefficient of \(g\).
All unwanted terms disappear.

Every factor of \(h\) is a unitary times \(1-z\) for a group element \(z\) of infinite order.
Its convolution is injective with dense range and logarithmic determinant zero, by the Haar law and the [circle integral used in C434](Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism).
The same holds for every product of conjugates of \(h\), including the empty product.
They all lie in the commutative integral base ring.

### Clearing conjugates without a logarithmic loss

Put \(Z'=(I-A')/p\) and \(S_a'=\sum_{j=0}^{a-1}(p Z')^j\).
The scalar \(R_a=B'S_a' C'\) equals \(h+p Q_a\) with \(Q_a\in\mathbb ZW\).
We claim there are \(L_a\in\mathbb ZW\) and a product \(h_a\) of conjugates of \(h\) such that
\[
                          L_a R_a\equiv h_a\pmod {p^a}.                \tag{8}
\]
To see this use the ring of finite sums over \(G\) with coefficients in the localization of the integral base ring obtained by inverting all the conjugates of \(h\).
It contains \(\mathbb ZW\) since the base is a Laurent domain, and the action extends since the denominators are invariant as a set.
In this ring put
\[
                  D_a=h^{-1}\sum_{j=0}^{a-1}(-p Q_a h^{-1})^j .
\]
Because \(R_a=(1+p Q_a h^{-1})h\), we have \(D_a R_a=1+p^a J_a\) for a finite sum \(J_a\) in this ring.
Write all base coefficients on the left.
A single product \(h_a\) of conjugates clears the finitely many left coefficients of both \(D_a\) and \(J_a\).
Taking \(L_a=h_a D_a\) proves (8).
This step clears denominators also in the error term, so it requires no reduction map on an affiliated ring.

Let \(N=sn\) and
\[
       V'=\begin{pmatrix} A'& C'\\ B'&0\end{pmatrix},
       \quad M_a=\begin{pmatrix} L_a B' S_a'&-L_a\end{pmatrix},
       \qquad
       T_a=\begin{pmatrix}
                    (A'\ \ C')\\
                    p^{-a}\big(M_a V'-(0\ \ h_a)\big)
                  \end{pmatrix}.                                      \tag{9}
\]
Here the final displayed row has \(N+1\) entries.
It is integral by \(S_a' A'=I-(p Z')^a\) and (8).
Subtract the multiple \(p^{-a}L_a B'S_a'\) of the top block of rows from it.
The resulting bottom row is \(p^{-a}(-L_a B',-h_a)\).
Eliminating \(A'\) gives the scalar Schur complement \(-p^{-a}h_a\) by (7).

The row operation is a bounded shear.
The elimination may use unbounded entries of \((A')^{-1}\).
By \(D(G)\) the injective \(A'\) has finite logarithm and hence inverse in the [logarithmic ring of C513](Yin_C_A0513_v1.md#argument).
Its entries and the products in the elimination belong to that ring.
The same is true of \(h_a^{-1}\) by the circle integral.
These invertible shears have logarithmic determinant zero by [the same multiplicativity and sign conjugation](Yin_C_A0513_v1.md#argument).
Thus \(T_a\) is invertible in the logarithmic ring, hence injective as a bounded operator, and
\[
                        \mathcal P_W(T_a)=s\mathcal P_G(A)-a\log p.
\]
This proves (3) with \(A_0=A\) after normalization and gives injectivity of the evaluation map under the first hypothesis in (2).
No determinant assumption on \(W\) was used to build the sequence.

### Finite cyclic coordinates

Assume now \(D((\mathbb Z/l\mathbb Z)\wr G)\), \(p\nmid l\), and normalize \(f\) as in (7).
We will show (4) without assuming \(x_\infty=0\).
The following argument also works if a homomorphism \(\pi:G\to H\) to a sofic group separates the chosen term from the others and \(D(G)\) holds.
For that case take \(l\) prime to \(p\) and embed \(G\) by \(g\mapsto(g,\pi(g))\) into
\[
                        G\times ((\mathbb Z/l\mathbb Z)\wr H).
\]
We may replace \(H\) by the image times an infinite cyclic group and use the trivial last component of the homomorphism.
The regular wreath product of sofic groups is sofic by [the wreath product argument of C460](Yin_C_A0460_v1.md#the-base-of-a-permutational-wreath-product), or the direct finite construction below.
Thus the displayed ambient group satisfies the determinant bound by [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions).

Here is the finite construction for a finite cyclic base \(J\).
For a finite test take increasingly accurate permutation models \(\sigma\) of the finitely many required translations of \(H\) on a set \(V\).
Represent a pair \((b,h)\) on \(V\times J^V\) by
\[
             (v,\xi)\longmapsto
                      (\sigma(h)v,\ \xi+\sigma_v(h^{-1}b)).
\]
Here \(h^{-1}b\) denotes the shifted finitely supported configuration and \(\sigma_v\) sends its coefficient at \(u\) to site \(\sigma(u^{-1})v\), adding any colliding values.
Use \(\sigma(1)=I\).
For a product \((b,h)(c,k)=(b+h c,hk)\), the two increments compose correctly whenever
\(\sigma(u^{-1})\sigma(k)v=\sigma(u^{-1}k)v\) on the support of \(h^{-1}b\), since the combined configuration is \(k^{-1}h^{-1}b+k^{-1}c\).
These and the first-coordinate tests hold at a fraction tending to one.
A nontrivial top element moves almost all first coordinates, and a nonzero configuration with trivial top moves every second coordinate whenever its support sites are distinct, again for a fraction tending to one.
The displayed transformations are permutations.
This verifies the required soficity using only finite lists, also for an uncountable \(H\).

In the original finite cyclic hypothesis work in the stated wreath product itself, taking \(\pi\) to be the identity and \(H=G\).
If \(G\) is finite we can use the second construction instead since \(G\) is then sofic.
Thus there is an infinite set \(H\) of lamp sites in an ambient group with the determinant bound, with conjugation by \(g\) moving site \(u\) to \(\pi(g)u\).
The translation used to normalize the chosen term ensures \(\pi(g)\ne1\) for \(g\in S\).
Let \(D_0\) be the symmetric subset \(\pi(S)\cup\pi(S)^{-1}\), of size \(d\le2s-2\).

At each site use the projection \(e\) averaging the cyclic group there and its complement.
Under the regular trace these are the indicators of a bit taking its two values with probabilities \(1/l,1-1/l\).
Choices at distinct sites are independent by the identity coefficient formula.
For a positive integer \(k\) choose sites \(u_1,\ldots,u_k\) so that the sets \((\{1\}\cup D_0)u_i\) are disjoint, possible by avoiding a finite set at each step.
For each \(h\in\{1\}\cup D_0\) form a string of \(k\) bits at \(h u_i\), denoted by \(b_h\).
Use the projection \(P_k\) onto the event that \(b_1\) is the unique least of these strings in lexicographic order.
This is a finite sum of products of the averaging projections and complements, with rational coefficients of denominators prime to \(p\).
For \(d=0\) take \(P_k=1\).
The strings are independent with the same law, and the largest atom has probability at most \(\max(1/l,1-1/l)^k\).
By symmetry and a union bound on ties,
\[
                 \tau(P_k)\longrightarrow\frac1{d+1},\qquad
                       P_k g P_k=0 \quad (g\in S).                  \tag{10}
\]
Indeed the translated event requires \(b_{\pi(g)}< b_1\), by the comparison with the neighbour \(\pi(g)^{-1}\), whereas the original requires the opposite.

Put \(P=P_k\) and use the analytic matrix
\[
                        M=\begin{pmatrix}
                                  A&C P\\ -P B&1-P
                            \end{pmatrix}.
\]
It is over the group ring with coefficients integral at \(p\).
After reduction modulo \(p\) the upper left block is the identity and the Schur complement is \(1-P+P f P=1\) by (10).
Thus \(M\) is invertible in the affiliated algebra by [C469](Yin_C_A0469_v1.md#statement), clearing a scalar denominator prime to \(p\).
Its analytic Schur complement \(1-P+P x_\infty P\) is therefore invertible.
The range of its first term has trace \(1-\tau(P)\), forcing
\[
                          \operatorname{rk}(x_\infty)
                          \ \ge\ \operatorname{rk}(P x_\infty P)
                          \ \ge\ \tau(P).
\]
Here ranks of the included elements are unchanged under the ambient group inclusion.
Taking limits gives (4), proving the second case of (2) by (6).
A singleton fibre in the assertion about the sofic radical can be tested by taking a finite product of sofic targets, one separating map for each of the other labels.
The product is sofic by taking products of the approximating sets.

### The bordered test and stable finiteness

For \(A\equiv I\bmod p\) and \(BC\not\equiv0\bmod p\), we have \(x_p\bmod p=BC\bmod p\).
The bordered matrix of [C582 (3)](Yin_C_A0582_v1.md#the-two-conditions-used-for-modular-reduction) has regular rank \(n+\operatorname{rk}_G(x_\infty)\) by elimination in \(U_G\).
Indeed the shears and the invertible pivot preserve the dimension of affiliated images.
Either hypothesis (2) therefore gives the strict inequality.
The [coefficient conclusion of C582](Yin_C_A0582_v1.md#a-single-prime-and-a-composite-modulus) now applies, using \(D(G)\) for its rationality condition.
For modulus \(m\) we need the comparison at all prime divisors.
For the cyclic group of order six, choose a subgroup of order two for odd primes and of order three for \(p=2\), using restriction of the determinant bound to the corresponding wreath subgroup.

Suppose \(\bar X\bar Y=I_n\) over \(\mathbb F_p G\) for integral lifts \(X,Y\).
Take \(A=XY\), invertible modulo \(p\).
The identity \(Y A^{-1} X=I_n\) in the affiliated algebra follows from the one-sided inverse there by finiteness.
Each entry is a value (1).
The comparison gives the same identity in the completion and hence \(\bar Y\bar X=I_n\).
This also proves stable finiteness over any finite extension field by representing its elements as matrices of multiplication over \(\mathbb F_p\).
For an arbitrary field of characteristic \(p\), a failure gives a finite list of polynomial equations over \(\mathbb F_p\) in all occurring coefficients, after collecting products on fixed supports.
Take also the equation that a chosen nonzero coefficient of \(I_n-YX\) times a new variable be one.
The equations would have a solution in a finite extension.
For clarity we give the standard algebra argument.
The generated algebra is nonzero and of finite type over \(\mathbb F_p\).
Pass to a maximal ideal quotient and choose a maximal algebraically independent subset of the finite algebra generators of the resulting field.
Every other generator is integral over the polynomial algebra on that subset after inverting one common nonzero polynomial by clearing leading coefficients.
The whole field is integral over the localized polynomial ring, so the latter must be a field by applying a monic equation to the inverse of each nonzero element.
With at least one variable this is impossible, since in that variable there are infinitely many irreducible polynomials by the product-plus-one argument and some does not divide the inverted polynomial.
Thus all generators are algebraic, proving the finite extension assertion.
This contradicts the preceding matrix argument.
The evaluation comparison is for expressions with the indicated integral pivots.
It gives no general identification of the entire affiliated algebra with a completion.

## Current assessment

[Selected decision](#decision-reviewed-completed-ring-evaluations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:30 |
| status | open |
| reason | The two evaluations, the determinant sequence, the quantitative finite lamp argument and the consequences await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both evaluation directions, both wreath product hypotheses, the fixed size determinant sequence, quantitative rank and sofic separation, finite residues and fields of positive characteristic. |
| argument | [Argument](#argument) | Whole argument including (1)–(10), normalization at the prime, both determinant calculations, the finite permutation construction, compression and specialization. |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Analytic invertibility of a square pivot with invertible reduction. |
| dependency | [C584](Yin_C_A0584_v1.md#a-determinant-identity-and-the-rank-increase) | Saddle matrix inequality on the kernel of the fixed block row in (5). |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusions and rank under restriction. |
| dependency | [C434](Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism) | Circle determinant of the individual differences and the interpolation precedent, independent of the existence input there. |
| dependency | [C513](Yin_C_A0513_v1.md#argument) | Inverses and shears in the logarithmic ring with [HS07 multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms). |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Passage of the integral determinant bound to a product with a sofic group. |
| dependency | [C582](Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | The two hypotheses, their consequence for polynomial residues and the lifting argument at composite modulus. |
| support | [C460](Yin_C_A0460_v1.md#the-base-of-a-permutational-wreath-product) | Comparison with the permutational wreath product argument. |
| support | [C580](Yin_C_A0580_v1.md#decision-reviewed-simultaneous-detection) | Definition of the sofic radical. |

### Decision reviewed-completed-ring-evaluations

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:39 |
| status | proved |
| reason | The saddle identity at all precisions gives the evaluation map. In the infinite cyclic base the denominators are products of conjugates of elements of logarithmic determinant zero. In a finite cyclic base the disjoint translated events give the stated rank excess. These arguments prove both comparisons without assuming the bound on extensions from its validity on the initial group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both evaluation directions, both wreath product hypotheses, the fixed size determinant sequence, quantitative rank and sofic separation, finite residues and fields of positive characteristic. |
| argument | [Argument](#argument) | Whole argument including (1)–(10), normalization at the prime, both determinant calculations, the finite permutation construction, compression and specialization. |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Analytic invertibility of a square pivot with invertible reduction. |
| dependency | [C584](Yin_C_A0584_v1.md#a-determinant-identity-and-the-rank-increase) | Saddle matrix inequality on the kernel of the fixed block row in (5). |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusions and rank under restriction. |
| dependency | [C434](Yin_C_A0434_v1.md#infinite-cyclic-coordinates-and-a-weak-isomorphism) | Circle determinant of the individual differences and the interpolation precedent, independent of the existence input there. |
| dependency | [C513](Yin_C_A0513_v1.md#argument) | Inverses and shears in the logarithmic ring with [HS07 multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms). |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Passage of the integral determinant bound to a product with a sofic group. |
| dependency | [C582](Yin_C_A0582_v1.md#decision-reviewed-rank-closure-coefficients) | The two hypotheses, their consequence for polynomial residues and the lifting argument at composite modulus. |
| support | [C460](Yin_C_A0460_v1.md#the-base-of-a-permutational-wreath-product) | Comparison with the permutational wreath product argument. |
| support | [C580](Yin_C_A0580_v1.md#decision-reviewed-simultaneous-detection) | Definition of the sofic radical. |
| support | [The26b](../audits/literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Theorem 10.34.1(1), the weak Nullstellensatz for the final specialization, also proved directly in the argument. |
| review | [Independent finding R533](../audits/reviews/Yin_R_A0533_v1.md#finding) | Entire argument including the support and kernel conventions, finite cyclic and sofic constructions and specialization to a finite field. |
