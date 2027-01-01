---
author: Yin
---

# Subtracting the constant paths in both the lattice index and the log volume

On 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested the subtraction in [C2962](Yin_C_A2962_v1.md#arithmetic-of-one-orthogonal) against the same subtraction of real volumes.
The two constant paths have a negligible gain for exact transport at large tensor order for fixed spectral precision.
The arithmetic difference costs arbitrarily little after amplification.
What remains depends on the specified table of group products.
This comparison uses the tensor centering behind [C2961](Yin_C_A2961_v1.md#shifted-real-volumes), motivated by [OpenAI, Appendix B.5](../literature/pdf/Ope26k.pdf#page=39).

## Statement

### A finite table and the order seen by ordinary matrices

Let \(H\) be a group with an infinite-order element \(s\).
Fix a finite set \(F\) of labels in \(H\) including \(e,s\) and a finite list \(\mathcal E\) of ordered pairs \(u,v\) in \(F\) with \(uv\in F\).
A table assignment \(\phi\) uses ordinary real orthogonal matrices of one common size \(D\) with \(\phi(e)=I\).
Use the normalized Hilbert–Schmidt norm \(\|\cdot\|_{2,D}\) with divisor \(\sqrt D\), also for arrays with \(D\) columns, and write
\[
      L=\phi(s),\qquad M_{uv}=\phi(uv)^{-1}\phi(u)\phi(v),\qquad
      \epsilon=\max_{(u,v)\in\mathcal E}\|M_{uv}-I\|_{2,D}.
\]
An empty maximum here is zero.
**Definition.** Write \(q\) for the least positive \(r\) such that **every** sequence with \(\epsilon\to0\) satisfies \(\|L^r-I\|_{2,D}\to0\), setting \(q=\infty\) if there is none.
The integers with that property form a subgroup of \(\mathbb Z\) by telescoping.
This order depends only on the tests and distinguished label, with dimensions unrestricted.

### The two differences

Use [C2951 (4)–(5)](Yin_C_A2951_v1.md#comparing-the-volumes) over any group \(\Gamma\) containing \(H\).
Thus \(Y\) is an integral \(m\)-square matrix, \(X=Y^*Y,\ R=1+\|Y\|^2\), and \(c\) is a power of two at least \(\max(1,\|Y\|)\).
For \(n\ge1\) set
\[
   K_n=X+(I-X/c^2)^{2n},\qquad 0<\kappa_n I\le K_n\le R I,\qquad
   K=X+\pi_{\ker Y}.
\]
Use any strictly positive lower bound \(\kappa_n\).
For positive matrices use \(v(T)=\mathrm t(\log T)/(2m)\) for summed regular trace \(\mathrm t\) and \(v_D(T)=(2D)^{-1}\log\det T\).
Put
\[
   J_n=(K_n+s^{-1}K_ns)/2,\qquad G_n=v(J_n)-v(K_n).
\]
Assume \(v(X+s^{-1}Xs)\ge0\).
Use balanced orthonormal arrays \(W,W_s\) with \(D\) columns as in C2951, from possibly different words and translates on the same number of copies.
In the notation suppressing these copies let
\[
   A=W^* K_n W,\qquad B=W_s^*s^{-1}K_nsW_s,\qquad
   \xi=\|sW_s-WL\|_{2,D}.
\]

**Definition.** For \(N\ge2\), compare the full binary cube with its two constant paths, both with uniform probability weights.
Use the same data at every tensor position.
The ordinary volume difference per factor, and its error against the single regular join, are
\[
 \begin{split}
   g_N&=\frac1N\left[
      v_{D^N}\left(((A+B)/2)^{\otimes N}\right)
                 -v_{D^N}\left((A^{\otimes N}+B^{\otimes N})/2\right)
                             \right],\\
   d_{n,N}&=G_n-g_N .                                                \tag{1}
 \end{split}
\]
For rational orthogonal assignments take the difference of the corresponding normalized log indices
\[
                       \mathcal I_N=\sum_{(u,v)\in\mathcal E} e_N(M_{uv}) ,
\]
using C2962's quotient of the sum of all the image lattices by the sum of just the first and last, on the **same** lattice \((\mathbb Z^D)^{\otimes N}\) for all tests.

### Transfer to small arithmetic difference

Use exact transport \(\xi=0\) and set
\[
                  g(A,L)=v_D((A+L^*AL)/2)-v_D(A).
\]
Then
\[
        0\le g(A,L)-g_N\le
                        \frac{\log(R/\kappa_n)}{4\sqrt N}.           \tag{2}
\]
For a construction starting with arbitrary real orthogonal assignments one may first use \(B=L^*AL\) formally.
Let \(W\) use just the identity columns of an admissible word on all \(D\) input types.
For any fixed such data, \(n,N\) and tolerance \(\eta>0\), after taking any sufficiently large multiple of a suitable number of direct copies one can achieve all of the following.

* Use dyadic orthogonal words for all assignments within \(\eta\) in operator norm of the repeated tuple, and keep \(e\) exact.
* Use the repeated \(W\), another admissible word for \(W_s\), and \(\xi=0\).
* Have \(\mathcal I_N<\eta\) and change \(g(A,L),g_N\) and the multiplication error by less than \(\eta\) each.

No control of the individual indices is assumed or asserted in this transfer.
All dyadic words use signed permutations and the four-coordinate operation of [C2870 v2](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law), allowing also group shifts in the column selections.

### Tables forcing the identity

If \(q=1\), for **all** choices with \(\epsilon,\xi\to0\) and \(n,N\to\infty\), regardless of rationality or indices,
\[
           d_{n,N}\longrightarrow
           v((K+s^{-1}Ks)/2)-\mathcal P(Y)/m.                       \tag{3}
\]
Here \(\mathcal P\) omits zero singular values.
The first term belongs to \([-(\log2)/2,(\log R)/2]\).
The ordinary difference tends to zero if \(\mathcal P(Y)>-\infty\), and (3) means \(+\infty\) for \(\mathcal P(Y)=-\infty\).
No relation among the rates is required.

Such tests exist on a fixed finitely presented torsion-free \(H\).
One can even keep the original table of C2951 and its distinguished element by embedding its group into a larger one and **adding** finitely many tests.
This does not determine \(q\) for the original table alone.
For the enlarged table, bounding the limiting error on even one sequence per input with \(\mathcal I_N\to0\) is equivalent, with the size and coefficient changes of C2951, to the corresponding individual or uniform determinant bound.

## Argument

### What the constant paths remove

The first ordinary volume divided by \(N\) equals \(v_D((A+B)/2)\) by the tensor eigenvalues.
Write
\[
  h_N=\frac1N v_{D^N}((A^{\otimes N}+B^{\otimes N})/2)-v_D(A),
   \qquad
  g_N=v_D((A+B)/2)-v_D(A)-h_N.
\]
At exact transport, \(B=L^*AL\).
Apply the [scalar calculation of C2961](Yin_C_A2961_v1.md#shifted-real-volumes) at zero shift, which is allowed since the two matrices are bounded below by \(\kappa_n I\).
Take \(Z_i\) independent with the law of half the log of a uniform eigenvalue of \(A^{-1/2}BA^{-1/2}\).
Then
\[
   h_N=\frac1{2N}\mathbb E\log\left((1+e^{2S_N})/2\right),
                   \qquad S_N=\sum_{i=1}^N Z_i .
\]
Each variable has mean zero and absolute value at most \(\tfrac12\log(R/\kappa_n)\).
The arithmetic-geometric mean bounds the expectation below by \(\mathbb E S_N=0\).
For the upper bound use \(\mathbb E(S_N)_+=\mathbb E|S_N|/2\), then the square root of the variance.
This gives (2).

### The simultaneous dyadic approximation

First take \(b\) copies of the given tuple and word.
This repeats the Gram matrices by direct sums, leaving both ordinary gains unchanged by (1) or the formula for \(h_N\).
Use [C2962 (2)](Yin_C_A2962_v1.md#simultaneous-approximation) with operator norm tolerance \(a>0\) on the original list, obtaining size \(D'=bD\) and a bound \(C\) independent of \(b\).
Each multiplication word in the resulting tuple has length at most three, giving
\[
                 \mathcal I_N\le 9|\mathcal E|(N-1)C/D'
\]
after summing over the pairs.
The maximum multiplication error changes by at most \(3a\).
For the new \(s\) matrix \(L'\), take \(W_s=s^{-1}W^{\oplus b}L'\).
The repeated word is admissible by separate block operations, the last matrix on the right is itself a dyadic word and the left shift acts in every output coordinate.
Taking all the identity columns therefore produces precisely this array and preserves balance.

The second Gram matrix changes from the repeated \(L^*AL\) by at most \(2Ra\) in operator norm.
Both choices still have lower bound \(\kappa_n I\).
Thus the single averaged volume changes by at most \(Ra/(2\kappa_n)\) by differentiation along the line segment.
The change in the constant-path volume per tensor factor is at most \(Ra/\kappa_n\), by the one-position argument of C2961 (8), using the common lower bound in place of its shift.
Specifically, in the changed position the tensor sum dominates \(\kappa_n I\otimes Q\) for the positive product \(Q\) multiplying the changing factor, including its weight.
Cyclicity and the inverse bound after conjugating by \(I\otimes Q^{1/2}\) give at most \(2Ra/(2\kappa_n)\) per position before division by \(N\).
Choose \(a<\eta\) first to meet all three error requirements, then \(b\) sufficiently large among the allowed multiples.
This proves the transfer with no bound needed on the separate indices.

### When the distinguished element tends to the identity

Suppose \(q=1\).
Let \(\rho=\xi+\|L-I\|_{2,D}\), so \(\|B-A\|_{2,D}\le2R\rho\) and \(\rho\to0\).
Take either of the two path families in (1), and write \(g_\Omega\) for its volume per factor minus \(v_D(A)\).
For \(t>0\) introduce \(g_\Omega(t)\) by adding \(tI\) to \(A,B\) throughout.
Replacing \(B\) by \(A\) makes that gain zero, so the same one-position argument, now using normalized Hilbert–Schmidt norm and trace Cauchy–Schwarz as in C2961 (8), gives
\[
                         |g_\Omega(t)|\le R\rho/t .
\]
By [C2951 (9)](Yin_C_A2951_v1.md#controlling-the-change-under-regularization) the shift increases the volume of each of \(A,B\) by an amount in
\[
                    [0,\delta_n(t)],\qquad
           \delta_n(t)=v(K_n+tI)-v(K_n).
\]
Consequently [the shift removal of C2961](Yin_C_A2961_v1.md#removing-the-shifts) yields
\[
                       |g_\Omega|\le R\rho/t+\delta_n(t).           \tag{4}
\]
Indeed the tensor sum increases, giving the upper estimate.
Without exact transport use the same scalar variables from the actual \(A,B\).
The mean of each variable at zero shift is \(v_D(B)-v_D(A)\ge-R\rho/t-\delta_n(t)\) by the shifted comparison of these single volumes.
The lower bound follows by the weighted arithmetic-geometric mean on the scalar paths.
This argument uses no rank inequality.

For finite loss, \(\delta_n(t)\to v(K+tI)-v(K)\) at each fixed \(t\), and the difference tends to zero with \(t\).
Apply (4) to both families to obtain \(g_N\to0\).
The regular volumes have the indicated limits by C2951.
For infinite loss use the upper bound in (4) for the cube and \(h_N\ge-(\log2)/(2N)\) by retaining just the first path.
Since \(v(J_n)\ge-(\log2)/2\),
\[
         d_{n,N}\ge-\tfrac12\log2-v(K_n+tI)
                           -R\rho/t-(\log2)/(2N).
\]
Take the lower limit and then \(t\downarrow0\) to obtain (3).

### Enlarging the table

Take \(H\) to be the group \(V\) of [C2964](Yin_C_A2964_v1.md#uniform-tests-with-words-of-unbounded-length).
Embed the finitely presented torsion-free group of [C2951 (2)](Yin_C_A2951_v1.md#a-fixed-table-of-products) in it, retaining all original labels and tests.
For \(s\) use the image of the original \(\zeta\).
Adjoin the finite table from C2964 for this one element, identifying any coincident labels.
Its squared normalized Hilbert–Schmidt estimate gives \(q=1\).
All assignments with identity matrices and \(W_s=s^{-1}W\) for identity columns have \(\epsilon=\xi=\mathcal I_N=0\), so the test is nonempty.
For this enlarged \(H\) the [shear of C2951](Yin_C_A2951_v1.md#preserving-the-size-dependence-by-a-shear) uses only torsion-freeness of the auxiliary group to preserve that class, and \(s\ne e\) to give its free product binomial of infinite order.
Its size, coefficient and logarithm estimates are unchanged, with (3) giving precisely the same limit as C2951 (8).
Conversely (3) and \(\|Y\|\le\|Y\|_{\ell^1}\) control the error from a determinant bound.

## Current assessment

[Selected decision](#decision-reviewed-two-subtractions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The signed volume and lattice comparisons, arbitrary direct-sum tolerance at exact transport, the full limiting error on tables forcing the identity and an enlargement with this property. |
| argument | [Argument](#argument) | Tensor congruence, dyadic approximation, one-position log derivatives, removal of shifts in the two regimes and the enlarged table with the shear reduction. |
| dependency | [C2961](Yin_C_A2961_v1.md#decision-reviewed-shared-paths) | Scalar tensor formula, one-position perturbations and shift removal. |
| dependency | [C2962](Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) | Difference of the indices on the full integer tensor lattice and simultaneous dyadic approximation after amplification. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Table, regularization, balanced increments, convergence of regular volumes and the shear. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Allowed four-coordinate operations and shifts for orthogonal words. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Universal embedding and an additional finite table forcing the distinguished element to the identity. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=39) | Tensor centering in Appendix B.5 as motivation. |

### Decision reviewed-two-subtractions

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:07 |
| status | proved |
| reason | The real estimate on the two paths uses centered half logarithms at fixed precision. The dyadic transfer uses repeated identity columns on the same lattice. When the table forces the identity, shift removal leaves exactly the original loss, even without the index condition. The last construction proves this for the enlarged table only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The signed volume and lattice comparisons, arbitrary direct-sum tolerance at exact transport, the full limiting error on tables forcing the identity and an enlargement with this property. |
| argument | [Argument](#argument) | Tensor congruence, dyadic approximation, one-position log derivatives, removal of shifts in the two regimes and the enlarged table with the shear reduction. |
| dependency | [C2961](Yin_C_A2961_v1.md#decision-reviewed-shared-paths) | Scalar tensor formula, one-position perturbations and shift removal. |
| dependency | [C2962](Yin_C_A2962_v1.md#decision-reviewed-cyclic-denominators) | Difference of the indices on the full integer tensor lattice and simultaneous dyadic approximation after amplification. |
| dependency | [C2951](Yin_C_A2951_v1.md#decision-reviewed-relative-index) | Table, regularization, balanced increments, convergence of regular volumes and the shear. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Allowed four-coordinate operations and shifts for orthogonal words. |
| dependency | [C2964](Yin_C_A2964_v1.md#decision-reviewed-universal-matrix-tests) | Universal embedding and an additional finite table forcing the distinguished element to the identity. |
| support | [Ope26k](../literature/pdf/Ope26k.pdf#page=39) | Tensor centering in Appendix B.5 as motivation. |
| review | [R2957](../audits/reviews/Yin_R_A2957_v1.md#finding) | Independent review of both normalizations, amplification and exact transport, arbitrary rates for order one, and the shear transfer. |
