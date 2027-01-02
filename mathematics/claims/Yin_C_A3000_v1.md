---
author: Yin
---

# Three translates of an invertible integral shear that no ordinary matrices can match

On 2 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), agent-S proposed a ten-dimensional shear over the group of [C2964](Yin_C_A2964_v1.md#a-single-presentation) with two cyclic actions of different periods.
I checked the construction, made the passage to finite matrices using bounded functions and obtained a fixed positive error at all sufficiently large tensor orders, also after changing the constant-path subtraction.
The failure concerns simultaneous approximation.
The original omitted logarithm in the example is zero.

## Statement

### A single integral input

Take the finitely presented torsion-free group \(V=\langle a,b\mid R_1,\ldots,R_h\rangle\) of C2964 and put
\[
 G=V\times\left((\mathbb Z^3\oplus\mathbb Z^2)\rtimes\langle s\rangle\right),
                   \qquad \langle s\rangle\cong\mathbb Z ,
\]
where \(s\) cycles each of the two indicated bases separately.
Let \(u,v\) denote their first elements and put
\[
 \begin{split}
 x&=u+u^{-1},\quad y=v+v^{-1},\qquad D=\operatorname{diag}(5,1,2,3,4),\\
 C&=\begin{pmatrix}1&1&1\\1&a&b\end{pmatrix},\qquad
 E=\begin{pmatrix}0&C\\ C^*&0\end{pmatrix},\qquad
 Y=\begin{pmatrix}I_5&xD+yE\\0&I_5\end{pmatrix}.
 \end{split}
\]
Then \(G\) is finitely presented and torsion-free, \(Y,Y^{-1}\in M_{10}(\mathbb ZG)\) and \(\mathcal P_G(Y)=0\).
Use the triple \(K\) of operators
\[
          K_j=s^{-j} Y^*Y s^j\qquad(j=0,2,3).
\]
We use the regular matrix trace divided by ten for the volumes and word moments below.

For every pair of indices \(i\ne j\), \(K_i+K_j\) has nonnegative trace logarithm and the relative power \(s^{j-i}\) has order \(q=\infty\) in [C2966's finite table test](Yin_C_A2966_v1.md#a-finite-table-and-the-order-seen-by-ordinary-matrices) for **every** finite multiplication table in \(G\) containing it and the identity.
In particular the [binary approximation of C2972](Yin_C_A2972_v1.md#all-binary-tensor-mixtures) applies separately to each regularized pair below.

### Simultaneous tests

Write \(X\) for the normalized triple of [C2998](Yin_C_A2998_v1.md#centering-by-the-arithmetic-mean), so \(X_j=A^{-1/2}K_j A^{-1/2}\) with \(A=(K_0+K_2+K_3)/3\).
There are \(D_0\ge4,\ \rho>0\) such that **every** triple \(B\) of ordinary positive definite complex matrices of any common size, with normalized triple \(X'\), satisfies
\[
       \max_{|w|\le D_0}|\Re\mu_X(w)-\Re\mu_{X'}(w)|\ge\rho .           \tag{1}
\]
The word moments use probability traces.
In particular the same holds for real matrices.
The matrices in \(B\) need not be conjugates of each other and have no prescribed condition number.

There are \(\epsilon>0,\ N_0,L\) such that for every \(N\ge N_0\) one can choose at most \(L\) strictly positive rational probability distributions \(\mathcal P_N\) on \(\{0,2,3\}^N\) with
\[
           \max_{p\in\mathcal P_N}|F_N(K,p)-F_N(B,p)|
                                       \ge\epsilon                   \tag{2}
\]
for every such \(B\).
Use [C2998's volumes](Yin_C_A2998_v1.md#centering-by-the-arithmetic-mean).
Every one-position marginal can be required to give each letter probability at least \(1/6\).
The three matrices must be the same throughout the tests at the given order, but can change with \(N\).

The obstruction also applies in the following variants, with a possibly smaller positive bound.

* Replace the centering term on either side by any quantity independent of \(p\).
  Alternatively subtract the volume per factor of the three constant paths on that side, with any weights that can vary with \(p\) but give each path mass at least \(1/6\).
  This includes weights given by an average of the one-position marginals.
* For fixed \(c\) a power of two at least \(\max(1,\|Y\|)\), replace \(Y^*Y\) in all three letters by the [regularization of C2951](Yin_C_A2951_v1.md#comparing-the-volumes)
  \[
                 K^{(n)}=Y^*Y+(I-Y^*Y/c^2)^{2n} .
  \]
  The result holds for all sufficiently large \(n\), uniformly in \(N\ge N_0\) after enlarging \(N_0\).

These statements give an obstruction to vanishing simultaneous error, with no numerical estimate on the required degree or gap.
They do not rule out estimates with a bounded positive error, or approximation at a single prescribed distribution.

## Argument

### Passing to two relative matrices

The semidirect product is torsion-free by projection to the infinite cyclic quotient and then torsion-freeness of the base.
It is finitely presented by the commuting relations on the finite basis and the specified conjugations by \(s\).
The direct product with \(V\) preserves both properties.
The inverse shear negates the off-diagonal block.
The [shear argument of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) gives \(\mathcal P_G(Y)=0\).
Consequently each \(K_j\) has trace logarithm zero, and monotonicity of the trace logarithm gives the join assertion.
One can see monotonicity by differentiating on the segment from \(K_i\) to \(K_i+K_j\), with nonnegative derivative by cyclicity as in [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction).

Projection of \(G\) onto the shift exponent followed by rotations of the real plane through an irrational multiple of \(2\pi\) gives an exact table assignment with no nonzero power of the indicated relative shift acting as the identity.
The constant sequence of that assignment gives \(q=\infty\).
For a regularized pair apply C2972 with first input \(s^{-i}Y s^i\), relative generator \(s^{j-i}\) and the given table.
The regularization commutes with conjugation, and its positive lower bound at fixed \(n\) holds by spectral calculus.
This application is separate for each pair.

Let
\[
                R(P)=\begin{pmatrix}I&P\\P&I+P^2\end{pmatrix}
                                                  \qquad(P=P^*) .
\]
The two elements \(X_0^{-1/2}X_j X_0^{-1/2}\) for \(j=2,3\) are simultaneously unitarily conjugate to
\[
          R(\xi D),\quad R(\eta E),\qquad
          \xi=s^{-2}xs^2-x,\quad\eta=s^{-3}ys^3-y .
\]
Indeed \(W=YA^{-1/2}X_0^{-1/2}\) is invertible with \(W^*W=I\).
Conjugating the two relative elements by \(W\) gives
\[
       (Y^{-1})^* K_j Y^{-1}
                  =((s^{-j}Ys^j)Y^{-1})^*((s^{-j}Ys^j)Y^{-1}).
\]
The upper-right block of the shear on the right is respectively \(\xi D,\eta E\) because the periods are three and two.
These blocks are self-adjoint since the lamp variables commute with \(V\).
We may conjugate the whole normalized tuple by \(W\) without changing its moments.

### Recovering two unitaries in a corner

All the entries just used lie in the matrices over the algebra of the subgroup \(V\times\mathbb Z^5\).
Its regular trace agrees with the ambient one by right coset decomposition.
The two differences \(\xi,\eta\) are central in this subgroup algebra.
On the torus of the abelian factor each is a difference of two independent copies of \(2\cos\theta\) at uniform angles.
Thus \(|\xi|\le4\), \(\Pr\{|\xi|>16/5\}>0\), and \(\eta\ne0\) almost everywhere.
The positive probability follows by taking angles near zero and \(\pi\), and the null assertion follows by conditioning on one angle.

Since \(R(P)^{-1}\) has diagonal blocks \(I+P^2,I\) and off-diagonal blocks \(-P\), the first relative matrix yields
\[
  H=\big(R(\xi D)+R(\xi D)^{-1}-2I\big)^{1/2}
                                  = I_2\otimes |\xi|D .
\]
Put \(J=(16/5,4]\), \(p_j=\mathbf1_{D_{jj}J}(H)\) for \(1\le j\le5\).
Since \(5J=(16,20]\) and the other four diagonal coefficients are at most four, \(p_1\) is the first vertex in both copies on the event \(|\xi|\in J\) and vanishes elsewhere.
In particular \(\tau(p_1)>0\).
On that event every \(p_j\) selects just vertex \(j\) in both copies, since \(J,2J,\ldots,5J\) are disjoint.
Indeed \(4j\le16(j+1)/5\) for \(1\le j\le4\), with the lower endpoints open.

For \(R=R(\eta E)\) the two products
\[
   T_a=p_1 R p_3 R p_2 R p_4 R p_1,\qquad
   T_b=p_1 R p_3 R p_2 R p_5 R p_1
\]
are \(\eta^4 a p_1\) and \(\eta^4 b p_1\).
To verify this it suffices to work on the indicated event since all factors commute with its projection.
Between the two sides \(\{1,2\}\) and \(\{3,4,5\}\), the diagonal blocks of \(R\) contribute zero because \(E^2\) preserves the sides.
The four crossings switch copies four times.
For the first product they give
\[
                    \eta^4 C_{11}C_{21}^* C_{22} C_{12}^*
                                         =\eta^4 a ,
\]
and replacing the second column of \(C\) here by the third gives \(\eta^4 b\).
The polar partial isometries of \(T_a,T_b\) are therefore \(a p_1,b p_1\).
Adding \(I-p_1\) to each gives unitaries \(U_a,U_b\) satisfying the relators of \(V\), since \(p_1\) commutes with the copy of \(V\).
They have
\[
         \|U_a-I\|_2^2=\|U_b-I\|_2^2=2\tau(p_1)>0                      \tag{3}
\]
by the nonidentity of both generators and the product trace.

### Why ordinary matrices cannot reproduce the real parts of the moments

Suppose (1) fails.
Then there is a sequence of ordinary normalized triples with all the real parts of word moments tending to the target values, by taking increasing degrees and errors tending to zero.
All letters are self-adjoint of norm at most three.

We spell out the approximations needed to transfer (3).
At any fixed stage we can test real parts of traces of expressions made by sums, products, adjoints, real constants and continuous real functions of bounded self-adjoint expressions on common compact intervals.
In fact real polynomial approximation of the functions and norm continuity of the algebra operations give uniform polynomial approximations to each such expression, successively from the innermost operations.
The polynomial traces in real part converge by assumption.
Every intermediate norm can be bounded independently of the ordinary matrix size by the preceding bounds and the chosen functions.

* In \(X_0^{-1/2}\) and the inverse used in \(H\), use bounded continuous real functions agreeing with the required inverses or inverse square roots on the **target** spectral intervals.
  They exist by positive invertibility there.
  For computing \(H\) one can apply a bounded continuous extension of \(t\mapsto(t+t^{-1}-2)^{1/2}\) directly to the first relative matrix.
  There is no assumption on lower bounds for the matrix approximants.
* In the target, approximate the interval projections \(p_j\) in trace \(L^2\) by continuous functions bounded between zero and one.
  For instance, for \((u,v]\) use ramps rising from zero at \(u\) to one at \(u+\delta\), staying one through \(v\) and decreasing to zero at \(v+\delta\).
  Use \(\delta<v-u\) and dominated convergence.
* For the polar parts use \(T(T^*T+\alpha I)^{-1/2}\) at \(\alpha>0\).
  These contractions converge in trace \(L^2\) to the polar parts by spectral calculus as \(\alpha\downarrow0\).
  At fixed \(\alpha\) first make the errors in the projections as small as needed.
  Multiplication is continuous in trace \(L^2\) on bounded sets, and the same is true of the fixed continuous functional calculus by uniform polynomial approximation.

This gives successive continuous expressions tending to the two target unitaries in trace \(L^2\), of norm at most two also on the approximants.
For each fixed stage, convergence of the real parts suffices to pass the squared trace \(L^2\)-norms of the differences from the identity, the errors \(T^*T-I\) and the errors of every relator with inverses written as adjoints.
Indeed these squared norms are real traces of expressions of the preceding type.
Choosing the stages and then sufficiently late triples gives ordinary matrices \(A,B\) along a sequence, of norm at most two, with the two unitary errors and all relator errors tending to zero and the two squared distances tending to (3).

Replace each matrix by a unitary in its polar decomposition, filling its kernel by an isometry to the cokernel.
In normalized Hilbert–Schmidt norm the change for \(A\) is
\[
                \||A|-I\|_2\le\|A^*A-I\|_2
\]
by scalar comparison, and likewise for \(B\).
All fixed word errors still tend to zero by telescoping on bounded sets.
This contradicts [C2964 (1)](Yin_C_A2964_v1.md#a-single-presentation) for the function \(f(t)=t\).
Thus (1) holds.

### The fixed positive error

Apply [C2998 (1) and the finite rational tests](Yin_C_A2998_v1.md#reading-symmetrized-products-of-moments) with \(D=D_0\) and desired moment accuracy below \(\rho\).
For \(N\ge D_0-2\) it gives (2) with uniform count and precision.
All tests before repetition in that proof use at least half the uniform law, since the total added mass \(d u\) is at most \(1/2\).
Products of blocks and uniform padding preserve the marginal lower bound \(1/6\).
Include also the uniform law as a test.

Subtracting the observation at the uniform law cancels any distribution-independent reference and costs at most a factor two in the maximum error.
For a subtraction using the three constant paths on either side, the two reference sums at any two tests lie between \(1/6\) and 6 times one another in positive order by the bounds on the weights.
Their volumes per factor differ by at most \(\log(6)/(2N)\) by monotonicity.
Thus comparing the differences from the uniform test loses at most \(\log(6)/N\) from both references together, even with no uniform bounds on the spectra of \(B\).
Taking \(N_0\) larger retains a positive error.

Finally \(Y^*Y\) has a positive lower bound and \(c\ge\|Y\|\), so \(\|I-Y^*Y/c^2\|<1\).
Consequently for some \(\delta_n\downarrow0\) we have
\[
             Y^*Y\le K^{(n)}\le(1+\delta_n)Y^*Y .
\]
The same comparison holds for each conjugate, and the factor becomes \((1+\delta_n)^N\) in each mixture by positivity of tensor products.
Thus a raw volume per factor changes by at most \(\log(1+\delta_n)/2\), uniformly in \(p,N\).
Comparing two such volumes costs at most \(\log(1+\delta_n)\).
This proves the simultaneous assertion at all sufficiently high precisions and orders.

The construction therefore separates the binary and the three-letter transfers even for a fixed invertible integral input on one torsion-free group.
Its failure of simultaneous approximation is compatible with the original equality \(\mathcal P_G(Y)=0\).

## Current assessment

[Selected decision](#decision-reviewed-three-translates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A fixed invertible integral shear over a finitely presented torsion-free group, with all relative table orders infinite, separate binary approximation and a uniform positive error for simultaneous tests at large orders. |
| argument | [Argument](#argument) | Recover the two generators on a corner from relative matrices, transfer the real continuous observations, use the unitary inequality and obtain the finite test obstruction, including changes in the reference and regularization. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Finite presentation, infinite-order generators and unitary estimate (1) with the linear function. |
| dependency | [C2998](Yin_C_A2998_v1.md#decision-reviewed-tensor-order) | Moment bound (1) with finite positive rational tests at every sufficiently large order. |
| dependency | [C2972](Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) | Binary comparison at fixed regularization and infinite table order. |
| support | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite table order and binary comparison convention. |
| support | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Regularization and the regular join hypothesis. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Zero logarithm for an elementary shear. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace differentiation on a bounded positive invertible path. |

### Decision reviewed-three-translates

| Field | Value |
| --- | --- |
| date | 2027-01-02T01:54 |
| status | proved |
| reason | The relative pair recovers both generators on one projection of positive trace. Real trace moments would transfer their squared relation errors to ordinary matrices. The resulting contradiction persists under regularization and the specified subtractions, even though each pair admits its own approximation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A fixed invertible integral shear over a finitely presented torsion-free group, with all relative table orders infinite, separate binary approximation and a uniform positive error for simultaneous tests at large orders. |
| argument | [Argument](#argument) | Recover the two generators on a corner from relative matrices, transfer the real continuous observations, use the unitary inequality and obtain the finite test obstruction, including changes in the reference and regularization. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Finite presentation, infinite-order generators and unitary estimate (1) with the linear function. |
| dependency | [C2998](Yin_C_A2998_v1.md#decision-reviewed-tensor-order) | Moment bound (1) with finite positive rational tests at every sufficiently large order. |
| dependency | [C2972](Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) | Binary comparison at fixed regularization and infinite table order. |
| support | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite table order and binary comparison convention. |
| support | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Regularization and the regular join hypothesis. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Zero logarithm for an elementary shear. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace differentiation on a bounded positive invertible path. |
| review | [R2993](../audits/reviews/Yin_R_A2993_v1.md#finding) | Independent check of the integral input, corner recovery, ordinary matrix contradiction, finite rational tests and all cited applications. |
