---
author: Yin
---

# A single tensor position and finitely many powers of one shift

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested on 2 January 2027 UTC whether the failure of simultaneous approximation in [C3000](Yin_C_A3000_v1.md#simultaneous-tests) requires correlated tensor positions.
A longer list of translates permits the fourth polynomial of [C3001](Yin_C_A3001_v1.md#allowing-other-summands) to occur already in the ordinary weighted mean.
All translates come from powers of the same shift.

## Statement

### The comparison at one position

There are a finitely presented torsion-free group \(G\), an infinite-order element \(s\), an integer \(m\ge3\) and a sequence
\[
        Y_n,\ Y_n^{-1}\in M_6(\mathbb ZG),\qquad \mathcal P_G(Y_n)=0
\]
with the following properties.
Use the \(m\)-tuple
\[
         K_{n,j}=s^{-j}Y_n^*Y_n s^j\qquad(0\le j<m)
\]
and the [one-position volume of C2998](Yin_C_A2998_v1.md#centering-by-the-arithmetic-mean)
\[
       F(K,p)=\tfrac12\tau\log\left(\sum_j p_j K_j\right)
                    -\tfrac12\tau\log\left(\frac1m\sum_j K_j\right),
\]
where \(\tau\) is the probability trace.
Each pair of distinct powers in the list satisfies the nonnegative join and infinite table order conditions of [C3000](Yin_C_A3000_v1.md#a-single-integral-input).

There exist a **fixed finite** list of strictly positive rational probability vectors \(p^1,\ldots,p^L\), integers \(c_1,\ldots,c_L\) of sum zero and \(\delta>0\) such that for every sufficiently large \(n\) and **every** \(m\)-tuple \(B\) of ordinary positive definite complex matrices of any common size,
\[
            \sum_{i=1}^L c_i F(K_n,p^i)
                    \ \ge\ \sum_{i=1}^L c_i F(B,p^i)+\delta .          \tag{1}
\]
All weights can be taken arbitrarily close to uniform, with the list, integers and \(\delta\) allowed to depend on the neighborhood.
In particular the error in at least one of the tested uncentered volumes per coordinate is at least \(\delta/\sum_i|c_i|\), even after any subtraction independent of the test on each side.

For any fixed sufficiently large \(n\), (1) with \(\delta/2\) persists after [regularizing \(Y_n^*Y_n\) as in C2951](Yin_C_A2951_v1.md#comparing-the-volumes) at sufficiently high precision, and each regularized pair separately has [C2972's binary approximation](Yin_C_A2972_v1.md#all-binary-tensor-mixtures).
There is no assertion that the precision threshold can be taken independently of \(n\).
The construction and the list length \(m\) depend on a fixed presentation.
The proof gives existence of the separating weights and gap without computing them.

### Two product distributions

There are two strictly positive rational **product** distributions on the same number \(N\) of tensor positions for which, at every sufficiently large \(n\), the difference of the two regular volumes per factor exceeds the corresponding difference on every ordinary tuple by a fixed positive amount.
The same is true with a possibly smaller fixed gap at every sufficiently large order by repeating the distributions and padding.
In both cases one uses the same tuple in every position and in the two tests.
The orders refer to tensor products of inputs of size six.
The failure does not imply divergence of any of the original logarithms or a growing error.

## Argument

### Sparse placements on a cycle

Use \(V,\mathcal E\) as in [C3001](Yin_C_A3001_v1.md#projections-from-a-finite-presentation).
For every \(P\in\mathcal E\) include \(P,I-P\) twice each in a list \(A_1,\ldots,A_R\), with labels matching the variables \(S_{P,i}, B_{P,i}\) there.
These projections have denominators dividing thirty, and
\[
                  R=4|\mathcal E|,\qquad
                  \sum_{j=1}^R A_j^2=2|\mathcal E| I_3 .
\]
Put \(t=2R\), \(m=4t^3+1\).
In \(\mathbb Z/m\mathbb Z\) use the \(t\) residues
\[
                         b_j=2t^2 j+j^2,\qquad 0\le j<t .
\]
Their nonzero ordered differences are all distinct.
In fact the representatives lie in \([0,2t^3)\), so equality of differences modulo \(m\) gives equality over the integers.
For a positive difference the leading multiple of \(2t^2\) determines the difference of the indices since the remainder is in \([0,t^2)\).
The difference of the squares then gives their sum and hence both indices.
Negative differences follow by reversal.

Assign the matrices \(30 A_j,-30 A_j\) to \(b_{2j-2},b_{2j-1}\), respectively, for \(1\le j\le R\), assigning zero to unused residues.
Write \(D_i\in M_3(\mathbb ZV)\) for these matrices indexed modulo \(m\).
Thus
\[
         \sum_i D_i=0,\qquad
           \frac1m\sum_i D_i^2=c I_3,\qquad c=\frac{3600|\mathcal E|}{m}>0 .
\]
A nonzero cyclic shift of the set of listed residues intersects it in at most one point.

### An integral shear and its normalized limit

Take
\[
   G=V\times\left(\mathbb Z^m\rtimes\langle s\rangle\right),\qquad
                s z_i s^{-1}=z_{i+1}
\]
on the indicated basis, with \(\langle s\rangle\cong\mathbb Z\).
Put
\[
  f_i=3+z_i+z_i^{-1},\qquad
   U_n=\sum_i f_i^n D_i,\qquad
                  Y_n=\begin{pmatrix}I_3&U_n\\0&I_3\end{pmatrix}.
\]
The two factors in each summand of \(U_n\) commute and are self-adjoint.
The same [group, shear and table arguments as in C3000](Yin_C_A3000_v1.md#passing-to-two-relative-matrices) apply.
In detail the cyclic quotient and abelian base give torsion-freeness of the semidirect factor and its finite presentation uses just the finite basis, its commutations and the shift equations.
The inverse shear negates \(U_n\), and the omitted logarithms of both shears vanish.
The sum of two conjugate Gram matrices dominates either, giving the join bound.
Every relative shift of distinct powers maps to a nonzero integer under the same cyclic quotient and hence has infinite order under an irrational plane rotation representation.
This gives the table condition even for the full selection of labels at once.

Write \(U_{n,j}=\sum_i f_{i-j}^n D_i\).
The arithmetic mean of the Gram matrices is
\[
                \operatorname{diag}(I_3,H_n),\qquad
           H_n=I_3+\frac1m\sum_j U_{n,j}^2 ,
\]
since \(\sum_j U_{n,j}=0\).
After congruence by its inverse square root the normalized letter is
\[
 X_{n,j}=\begin{pmatrix}
  I_3 & U_{n,j}H_n^{-1/2}\\
  H_n^{-1/2} U_{n,j} & H_n^{-1/2}(I_3+U_{n,j}^2)H_n^{-1/2}
 \end{pmatrix}.                                                       \tag{2}
\]
Each letter lies in \([0,mI_6]\) by positivity and the identity mean.
No commutation of \(H_n\) with the individual \(U_{n,j}\) is used.

All entries can be studied in the subgroup \(V\times\mathbb Z^m\) with its regular trace, by right cosets.
On the torus of the abelian factor the \(f_i\) are independent copies of \(3+2\cos\theta\) at uniform angles.
Their maximum \(M\) is strictly greater than one and attained at a unique index \(h\) almost everywhere, since the common distribution has no atoms.
Each \(h\) occurs with probability \(1/m\).
At such a point there is norm convergence in matrices over \(\mathcal N(V)\),
\[
             M^{-n}U_{n,j}\longrightarrow D_{h+j},\qquad
                   M^{-2n}H_n\longrightarrow c I_3 .
\]
The second limit uses the sum of squares above.
By continuity of the inverse square root near \(cI_3\), (2) tends in norm at that point to
\[
             X_j(h)=
             \begin{pmatrix}
              I_3 & D_{h+j}/\sqrt c\\
              D_{h+j}/\sqrt c & D_{h+j}^2/c
             \end{pmatrix}.
\]
Thus all word moments converge to those of this finite direct sum by dominated convergence and the uniform bound \(m\).

### Recovering the fourth polynomial

For each \(1\le j\le R\) form
\[
              Z_j=\tfrac12\big(X_{b_{2j-2}}-X_{b_{2j-1}}\big)
\]
in the limit.
On the sector \(h=0\) the two diagonal blocks cancel, giving
\[
         Z_j=\frac{30}{\sqrt c}
                 \begin{pmatrix}0&1\\1&0\end{pmatrix}
                                \otimes A_j ,
\]
where the displayed two-by-two flip has scalar entries.
For \(h\ne0\) at most one of the listed residues lands on another listed residue under addition of \(h\).
At every other tested residue the limit is \(\operatorname{diag}(I_3,0)\), so at most one difference \(Z_j\) is nonzero.
Consequently [C3001 (2)](Yin_C_A3001_v1.md#allowing-other-summands) gives a positive distance \(\eta\) in the maximum coefficient norm between this fourth moment polynomial and all those of ordinary self-adjoint tuples of norms at most \(m\).

For finite \(n\) make the same differences \(Z_{n,j}\) in (2).
For the ordinary \(B\) make the same differences \(Z'_j\) after normalization by its own mean.
The norm of each such difference is at most \(m\) and for the regular inputs the fourth polynomial converges coefficientwise to the preceding limit.
Thus for all large \(n\)
\[
                     \|\mathcal Q_{Z_n}-\mathcal Q_{Z'}\|_{\rm coeff}
                                                \ge\eta/2 .           \tag{3}
\]
This lower bound does not require the ordinary matrices to be conjugate or to come from group assignments.

### Testing only means with rational weights

Write \(p_0\) for the uniform law and for \(x\in\{0,1,2,3,4\}^R\) set
\[
         d_x=\tfrac12\sum_{j=1}^R x_j
                    (\delta_{b_{2j-2}}-\delta_{b_{2j-1}}).
\]
Thus \(d_x\) has mass zero.
Test the distributions \(p_0+r u d_x\) for \(r=0,1,2,3,4\) and a fixed sufficiently small positive rational \(u\).
They are strictly positive in any prescribed neighborhood of \(p_0\) once \(u\) is small enough.
By [C2998 (3)](Yin_C_A2998_v1.md#reading-symmetrized-products-of-moments),
\[
       2F(K_n,p_0+r u d_x)
                =\tau\log\left(I+r u\sum_j x_j Z_{n,j}\right).
\]
The same equation holds for the ordinary tuple.
The norm of \(\sum_j x_j Z_{n,j}\) is at most \(4Rm\), also for its ordinary counterpart.
Choose \(16Rm u\le1/2\).
The coefficient at order four in the series in \(r u\) is \(-\mathcal Q_{Z_n}(x)/4\).
The terms after degree four have absolute sum at most \(2(16Rm u)^5\).
Thus the fourth forward difference in \(r\) at zero, divided by \(4!u^4\), gives this coefficient to within \(C_{R,m}u\), uniformly for both tuples.

A polynomial of degree at most four in each variable is determined by its values on the displayed grid, by successive one-variable interpolation.
The maximum coefficient difference is bounded by a fixed constant times the maximum difference at grid points, since the inverse linear map is finite dimensional.
Consequently if all the tested volumes agree within \(\epsilon\), the left side in (3) is at most \(C'_{R,m}(u+\epsilon u^{-4})\).
Fix a sufficiently small rational \(u\), then a sufficiently small \(\epsilon>0\), making this less than \(\eta/2\).
This gives a common finite list of tests with positive minimum error.

### One signed comparison

Let \(z_n\) be the vector of the regular tested volumes.
It converges to a vector \(z\).
Indeed the normalized mixtures at these finitely many weights are uniformly bounded above and below by positive constants, since their normalized letters sum to \(mI\) and each weight is positive.
Use uniform polynomial approximation to the logarithm and convergence of the moments.
The same spectral bounds apply to all ordinary normalized tuples.
In particular the closure \(C_*\) of their tested volume vectors is bounded.
It is convex since direct sums with arbitrary numbers of repetitions approximate any desired convex combination of two probability traces, and normalization acts blockwise.

The vector \(z\) lies at positive distance from \(C_*\) by the preceding estimate.
For a nearest point \(y\in C_*\) in Euclidean norm, differentiation of the squared distance along segments from \(y\) gives
\[
             (z-y)\cdot(z-w)\ge\|z-y\|^2
                                    \qquad(w\in C_*).
\]
Approximate this normal vector by a rational one retaining a positive gap, using boundedness.
Clear denominators and adjust the coefficient of the uniform law to make the coefficient sum zero.
That coordinate always vanishes.
The strict gap persists for every sufficiently late \(z_n\), proving (1).
The error bound for arbitrary distribution-independent references follows by the triangle inequality.
For fixed \(n\), the positive lower bound of \(Y_n^*Y_n\) gives norm convergence of the regularizations to it, so (1) persists with half the gap.
The pairwise comparison follows as in C3000.

Finally let \(d\) be the sum of the positive integer coefficients in (1), also the absolute sum of the negative ones.
Create one product distribution of length \(d\) with the positive multiplicities of the \(p^i\), and another with the negative multiplicities taken in absolute value.
The volumes per factor subtract to give the signed comparison divided by \(d\), by the tensor product logarithm rule.
This gives a gap at least \(\delta/d\).
At length \(N\ge d\), repeat complete blocks and pad the remaining positions with independent uniforms on both sides.
At least half the positions belong to complete blocks, giving a gap at least \(\delta/(2d)\).
This uses independent coordinates with possibly different marginals at different positions.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-shear)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:03 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A six-dimensional integral shear and a signed gap for one-position volumes along a finite list of powers of one shift, including uniformity along the sequence and a two-product-law separation. |
| argument | [Argument](#argument) | Place signed projections sparsely on a cycle, take normalized powers of independent torus coordinates, recover a fourth moment gap from nearby weights and separate the convex set of ordinary comparison vectors. |
| dependency | [C3001](Yin_C_A3001_v1.md#statement) | Fourth moment gap with two copies and a single nonzero variable allowed in each other summand. |
| dependency | [C3000](Yin_C_A3000_v1.md#decision-reviewed-three-translates) | Shear, cyclic table orders, positive joins, norm convergence and the separate applications to pairs. |
| dependency | [C2998](Yin_C_A2998_v1.md#decision-reviewed-tensor-order) | Congruence by the mean and product volume identity. |
| dependency | [C2972](Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) | Binary comparison for regularized pairs. |
| support | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The regularization used at each fixed input. |

### Decision reviewed-cyclic-shear

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:08 |
| status | proved |
| reason | The distinct differences isolate one common sector while all other sectors permit at most a single nonzero difference. The uniform normalized bounds let the fourth coefficients pass to finite integer shears. Separation of the closed ordinary comparison set gives the signed and product tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A six-dimensional integral shear and a signed gap for one-position volumes along a finite list of powers of one shift, including uniformity along the sequence and a two-product-law separation. |
| argument | [Argument](#argument) | Place signed projections sparsely on a cycle, take normalized powers of independent torus coordinates, recover a fourth moment gap from nearby weights and separate the convex set of ordinary comparison vectors. |
| dependency | [C3001](Yin_C_A3001_v1.md#decision-reviewed-fourth-table) | Fourth moment gap with two copies and a single nonzero variable allowed in each other summand. |
| dependency | [C3000](Yin_C_A3000_v1.md#decision-reviewed-three-translates) | Shear, cyclic table orders, positive joins, norm convergence and the separate applications to pairs. |
| dependency | [C2998](Yin_C_A2998_v1.md#decision-reviewed-tensor-order) | Congruence by the mean and product volume identity. |
| dependency | [C2972](Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) | Binary comparison for regularized pairs. |
| support | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | The regularization used at each fixed input. |
| review | [R2995](../audits/reviews/Yin_R_A2995_v1.md#finding) | Independent review of the construction and limit, moment and volume separation, and the precise product, regularization and pairwise quantifiers. |
