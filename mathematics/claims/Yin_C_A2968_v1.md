---
author: Yin
---

# Sharp error for two tensor volumes when a distinguished power tends to the identity

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested the order dependence of the comparison against a pair of conjugate spectral bands.
Both the bound on arbitrary finite comparisons and the sharpness examples use the original input size in the volume normalization.

## Statement

### Optimal error at a prescribed spectral ratio

Fix any table as in [C2966](Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices) with \(s\) of infinite order in \(H\).
Keep the notation there for \(q,G_n,g_N,d_{n,N},\epsilon,\xi,\mathcal I_N\).
Use \(\beta_q\) of [C2967](Yin_C_A2967_v1.md#a-bound-for-the-difference-after-subtraction), extending it by \(\beta_1=0\).
For \(r\ge1\) put
\[
                 P_r=\frac{(r-1)^2}{4r},\qquad
                 C_q(r)=\frac14\log\frac{1+P_r}{1+\beta_q P_r}.
\]

Use all integral matrices \(Y\) over groups containing \(H\) satisfying the regular join hypothesis of C2966, with a bounded regular inverse and
\[
                 \|X\|\|X^{-1}\|\le r,\qquad X=Y^*Y .
\]
For each input take the infimum of \(\limsup |d_{n,N}|\) over all data sequences of C2966 with \(n,N\to\infty\), \(\epsilon,\xi\to0\) and rational assignments with \(\mathcal I_N\to0\).
Then
\[
               \boxed{\quad\sup_Y\inf\limsup |d_{n,N}|=C_q(r).\quad}  \tag{1}
\]
This holds with any allowed regularization scale for each input.
The same supremum results if the infimum permits arbitrary real assignments with no lattice requirement, or if it requires dyadic words, exact transport and only identity columns as in C2967.
One can also take \(\liminf\) in place of \(\limsup\).

The supremum is unchanged by taking only **scalar** inputs in one fixed group
\[
              \Gamma=\left(\bigoplus_{H/\langle s^2\rangle}
                                          \mathbb Z\right)\rtimes H .
\]
This group is torsion-free whenever \(H\) is, and finitely generated whenever \(H\) is.
Thus with no ratio restriction the optimal universal error is \(+\infty\) for \(q=1\), is \(-(\log\beta_q)/4\) for finite odd \(q>1\), and is zero for even or infinite order.
These unrestricted suprema remain the same on admitting all the possibly singular inputs of C2966.
No individual torsion-free input with divergent logarithm is claimed.

### The possible orders

Every value \(1,2,\ldots,\infty\) occurs on a finite table in a finitely presented torsion-free group with infinite-order distinguished element.
In particular \((\log(4/3))/4\) is sharp over the tables not forcing the identity in normalized Hilbert–Schmidt distance.

## Argument

### Upper bound

For boundedly invertible input, \(K_n\to X\) in norm, since the nonnegative \(I-X/c^2\) has norm less than one.
Write \(l=\|X^{-1}\|^{-1},\ h=\|X\|\).
Then \(lI\le K_n\le (h+o(1))I\).
For \(q\ne1\), apply [C2967 (3)](Yin_C_A2967_v1.md#a-bound-for-the-difference-after-subtraction) and use monotonicity in the ratio.
For \(q=1\) take the identity table with exact transport and identity columns.
Then \(g_N=0\) and \(\mathcal I_N=0\).
The [upper bound for \(G_n\)](Yin_C_A2967_v1.md#an-upper-bound-from-opposite-spectral-orders) there used no hypothesis on \(q\) and gives the result also for \(\beta_1=0\).

### An ordinary upper bound for a unitary of finite order

Suppose \(q<\infty\), \(U\) unitary of size \(D\) with \(U^q=I\) and \(0<lI\le A\le hI\).
Then
\[
             g(A,U)=v_D((A+U^*AU)/2)-v_D(A)
                  \le\frac14\log(1+\beta_q P_{h/l}).               \tag{2}
\]
The case \(h=l\) is immediate.
Fix an eigenbasis of \(A\).
With the other entries fixed, vary one eigenvalue \(x\) on \([l,h]\).
The average is \(B+xC\) for \(B,C\ge0\) with \(B+C>0\).
Conjugate by \((B+C)^{-1/2}\) and diagonalize the resulting coefficient of \(x\).
Up to an additive constant the log determinant is a sum of \(\log(1-\lambda+\lambda x)\) for \(0\le\lambda\le1\).
Each is convex in \(\log x\), and subtracting the log determinant of \(A\) only subtracts an affine function there.
Hence one may successively choose endpoints without decreasing the gain.

Write \(A=lI+(h-l)P\) with \(P\) a projection, \(Q=U^*PU\).
We may take \(a=\operatorname{rank}P/D\le1/2\) by using the complementary projections and interchanging the scalar endpoints if necessary.
In what follows the calculation for \(l,h\) is symmetric in them.
The case \(a=0\) is clear.
If \(\lambda_i\) are the eigenvalues of \(PQP\) on the range of \(P\), then
\[
               g(A,U)=\frac1{2D}\sum_{i=1}^{aD}
                      \log(1+P_{h/l}(1-\lambda_i)).                \tag{3}
\]
Here \(P_{h/l}\) still uses the original ordered endpoints.
For a direct verification write \(P=VV^*, Q=WW^*\) with \(V,W\) isometries of width \(aD\).
The nonzero spectra of \(P+Q\) and the Gram matrix of \((V\ W)\) agree with multiplicities by polar decomposition.
The latter has eigenvalues \(1\pm\sqrt{\lambda_i}\) by singular value decomposition of \(V^*W\).
Add \(D-2aD\) zeros to this list for \(P+Q\).
In the determinant of \(lI+(h-l)(P+Q)/2\) the two resulting factors per pair multiply to \(hl+(h-l)^2(1-\lambda_i)/4\).
The remaining factors cancel against \(\det A\), proving (3).

In a unitary eigenbasis of \(U\), conjugation on matrices multiplies each entry by a \(q\)-th root.
Its real part for the Hilbert–Schmidt inner product is therefore at least \(1-2\beta_q\) times the identity as a quadratic form.
Apply this to \(P-aI\), of squared normalized norm \(a(1-a)\), with conjugate \(Q-aI\).
Writing \(\tau=\operatorname{Tr}/D\) gives
\[
          a-\tau(PQ)\le2\beta_q a(1-a),\qquad
          \frac1{aD}\sum_i(1-\lambda_i)\le2\beta_q(1-a).
\]
By concavity the right side of (3) is at most
\[
                  \frac a2\log(1+2\beta_q P_{h/l}(1-a)).
\]
For \(b\ge0\), \(a\log(1+b(1-a))\) is increasing up to \(a=1/2\), since \(\log(1+x)\ge x/(1+x)\) and \(1-a\ge a\) there.
This proves (2).

### Passing the bound to all approximate assignments

Let \(q<\infty\), \(\epsilon,\xi\to0\) on a fixed boundedly invertible input and \(n,N\to\infty\).
By definition \(\|L^q-I\|_{2,D}\to0\).
Round each eigenvalue of \(L\) to a nearest \(q\)-th root, without changing its eigenvectors.
This gives a possibly complex unitary \(U\) with \(U^q=I\) and \(\|L-U\|_{2,D}\to0\).
Indeed if the angular distance is \(\theta\le\pi/q\), the rounding error is at most \(\theta\) while the error in the power is \(2\sin(q\theta/2)\ge 2q\theta/\pi\).

In the notation of C2966 both \(A,B\) lie between \(lI\) and \((h+o(1))I\), and
\[
             \|B-U^*AU\|_{2,D}\le2R(\xi+\|L-U\|_{2,D})\to0 .
\]
The averaged volumes therefore differ by \(o(1)\), by differentiation with inverse norm bounded by \(1/l\).
The contribution \(h_N\) of the two constant paths in [C2966](Yin_C_A2966_v1.md#what-the-constant-paths-remove) is at least \(-(\log2)/(2N)\) by positivity.
Consequently (2) gives
\[
                      \limsup g_N\le
                        \tfrac14\log(1+\beta_q P_{h/l}).             \tag{4}
\]
This covers arbitrary allowed column selections, with no arithmetic assumption.

### Scalar tests in a fixed group

Use \(\Gamma\) of the statement, with the left action on cosets.
It is an extension with torsion-free kernel, giving torsion-freeness if \(H\) is torsion-free.
One coordinate and the generators of \(H\) generate the whole group by transitivity.
Since \(s\) has infinite order, \(s\) exchanges the two distinct cosets of \(\langle s^2\rangle\) represented by \(e,s\).
Let \(u,w\) be the two corresponding commuting infinite cyclic generators.
Their joint law is product Haar measure on two circles by [Fourier transformation on their free abelian subgroup](Yin_C_A0552_v1.md#intersections-and-countable-groups) and right-coset decomposition.
Set
\[
            T=\frac12+\frac{u+u^{-1}-w-w^{-1}}8 .
\]
This takes values in \([0,1]\), and \(s^{-1}Ts=1-T\).
Its event \(T=1/2\) is null since a fixed real part permits at most two values on the other circle.
The two sides have equal probability by interchange.

Choose integers \(b\ge a\ge1\) with \(r_0=(b/a)^2\le r\).
For odd \(j\) use the integral scalar
\[
 Y_j=8^j\left(a+(b-a)\sum_{i>j/2}^j
                       \binom ji T^i(1-T)^{j-i}\right).             \tag{5}
\]
Both \(8T\) and \(8(1-T)\) are integral.
The sum lies between zero and one and tends to the upper-half indicator almost everywhere.
In fact it is the probability that a sum of \(j\) independent Bernoulli variables of parameter \(T\) exceeds \(j/2\), and its sample mean has variance at most \(1/(4j)\).
Thus \(8^ja\le Y_j\le8^jb\), giving the inverse, the ratio constraint and the regular join hypothesis.

For each fixed \(j\) pass first to \(n\to\infty\) in \(G_n\).
This gives the gain on \(Y_j^2\), by the norm limit above.
The common scaling by \(8^{2j}\) cancels.
Next let \(j\to\infty\).
The rescaled Gram matrix takes limiting values \(a^2,b^2\) with equal probability, and its conjugate has the other value almost everywhere.
Bounded convergence of the rescaled logarithms gives
\[
             \lim_{j\to\infty}\lim_{n\to\infty}G_n(Y_j)
                    =\tfrac12\log\frac{a^2+b^2}{2ab}
                    =\tfrac14\log(1+P_{r_0}).
\]
Using (4) separately for each fixed input gives a supremum of the infima of \(\liminf |d_{n,N}|\) at least \(C_q(r_0)\), even for the unrestricted real assignments.
Let \(b/a\) approach \(\sqrt r\) from below or by equality.
This proves (1) for finite \(q\), and for infinite \(q\) the upper bound is already zero.
The unrestricted conclusions follow by taking \(r\to\infty\) and using [C2967 (2)](Yin_C_A2967_v1.md#a-bound-for-the-difference-after-subtraction) for all inputs when \(q\ne1\).

### Realizing the orders

For a fixed positive integer \(q_0\) take the group \(V\) of [C2964](Yin_C_A2964_v1.md#a-single-presentation) and an infinite-order element \(a\) there.
Form
\[
                        H=V*_{a=s^{q_0}}\langle s\rangle .
\]
This amalgam over two infinite cyclic subgroups embeds both factors, is finitely presented and is torsion-free by the normal form and tree argument of C2964.
Include the finite table in \(V\) forcing the image of \(a\) to tend to the identity.
Add \(s\) and its powers through \(s^{q_0}=a\), testing the successive products by \(s\).
Telescoping gives \(\|L^{q_0}-I\|_{2,D}\to0\) whenever \(\epsilon\to0\).
On the other hand there is a homomorphism onto the cyclic group of order \(q_0\) killing \(V\) and sending \(s\) to the generator.
Its real regular permutation matrices give exact assignments failing every power identity not divisible by \(q_0\).
Thus the order defined by this table is \(q_0\).
For \(q=\infty\) use the infinite cyclic group with its generator, since exact rotations of infinite order are available.
Taking \(q_0=3\) now gives the last sharpness assertion.

## Current assessment

[Selected decision](#decision-reviewed-sharp-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal error at fixed spectral ratio, versions with and without a lattice condition, a single scalar test group and the possible orders. |
| argument | [Argument](#argument) | Endpoint choices, determinants for two projections, the real part of conjugation, spectral rounding, two exchanged infinite cyclic coordinates and a root amalgam. |
| dependency | [C2966](Yin_C_A2966_v1.md#statement) | Finite table and order convention, error definition and the lower estimate on the constant paths. |
| dependency | [C2967](Yin_C_A2967_v1.md#statement) | Upper bounds at prescribed spectral ratio and controlled recovery without invertibility. |
| dependency | [C552](Yin_C_A0552_v1.md#decision-reviewed-abelian-characters) | Fourier law on two commuting free generators. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Finite table forcing the identity in normalized Hilbert–Schmidt norm and torsion-free amalgams over an infinite cyclic subgroup. |

### Decision reviewed-sharp-orders

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:08 |
| status | proved |
| reason | Endpoint choices reduce the ordinary bound to conjugating one projection. The extreme real part on matrix entries gives the stated constant. The exchanged cyclic coordinates approach it through integral scalars, taking the input limit last. The order-one supremum uses varying inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Optimal error at fixed spectral ratio, versions with and without a lattice condition, a single scalar test group and the possible orders. |
| argument | [Argument](#argument) | Endpoint choices, determinants for two projections, the real part of conjugation, spectral rounding, two exchanged infinite cyclic coordinates and a root amalgam. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite table and order convention, error definition and the lower estimate on the constant paths. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Upper bounds at prescribed spectral ratio and controlled recovery without invertibility. |
| dependency | [C552](Yin_C_A0552_v1.md#decision-reviewed-abelian-characters) | Fourier law on two commuting free generators. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Finite table forcing the identity in normalized Hilbert–Schmidt norm and torsion-free amalgams over an infinite cyclic subgroup. |
| review | [R2959](../audits/reviews/Yin_R_A2959_v1.md#finding) | Independent review of both directions of the optimum, all limiting versions, the scalar construction, source use and realization of the orders. |
