---
author: Yin
---

# How many different local powers can sparse matrices in a commutant realize?

This is my project deduction for Yin on 28 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In [C2037](Yin_C_A2037_v1.md#statement) the sparse matrices are polynomials in the tested matrix on the whole space.
Here the functional relation need hold only near zero, and one may use fractional exponents.
The global hypothesis is commutation with the tested matrix.
In particular, on the finite conditional laws of [C2190](Yin_C_A2190_v1.md#statement), even with unbounded numbers of atoms and unbounded degrees, each square in a signed Gram string can commute with only a bounded number of later squares in the run.

## Statement

### A local spectral test

Use regular left convolution on a torsion-free group \(G\) and the matrix trace \(\mathrm t\) summed over the diagonal.
Count the union of the group labels over all entries of a matrix.
Fix positive integers \(k,b,s\).
There is a finite \(M=M(k,b,s)\) as follows.

Let \(X=X^*\ge0\) in \(M_k(\mathbb CG)\) have at most \(s\) labels.
Suppose \(Z_1,\ldots,Z_M\) are matrices of the same size over \(\mathbb CG\) with at most \(b\) labels each and
\[
           [Z_j,X]=0,\qquad
           Z_j P=f_j(X)P,\qquad P=\mathbf1_{(0,\epsilon]}(X)           \tag{1}
\]
for some \(\epsilon>0\) and bounded Borel functions on \((0,\epsilon]\), extended by zero elsewhere.
Require either of the following.

* For distinct real \(\alpha_j\ge0\) one has \(c_j x^{\alpha_j}\le |f_j(x)|\le C_j x^{\alpha_j}\) near zero for constants \(0<c_j\le C_j<\infty\).
* The \(f_j\) have linearly independent convergent Puiseux germs at zero, using nonnegative powers of \(x^{1/d}\) for a common positive integer \(d\).

One may shrink the interval in (1).
The \(Z_j\) need not commute with one another.
Then there are \(A<\infty,\ \beta>0\) with
\[
                  \mathrm t\,\mathbf1_{(0,u]}(X)\le A u^\beta
                                    \quad(0<u\le1).                  \tag{2}
\]
In particular the omitted-zero logarithm is finite.
The number of matrices required does not depend on the exponents, coefficients or interval.
The constants in (2) may depend on the data.
When (2) fails, the span of all Puiseux germs obtainable in (1) with the given support bound has dimension less than \(M\).

### Consequence for signed Gram strings

Use any infinite string of [C2074](Yin_C_A2074_v1.md#statement), with
\[
              X_i=I-T_i^2,\qquad
              X_{i-1}=(I-T_i)^* D_{i-1}(I-T_i).
\]
Call an interval of transitions a run when every step has the finite rational conditional moment hypotheses of [C2190 (2)](Yin_C_A2190_v1.md#a-single-gram-comparison), including nondegeneracy.
Each step may use its own subgroup.
Choose \(b=s=1+K^2\) for the support bound \(K\) of C2074.
Then for every position \(i\) of the run
\[
       \boxed{\quad
       \#\{j>i:\ j\text{ in the run and }[X_j,X_i]=0\}
                             < M(k,b,b).\quad}                        \tag{3}
\]
Thus even an infinite subsequence commuting with the first square is excluded.
There is no bound required on the number of conditional points or the degrees or coefficients in the moment data.
This differs from [C2194](Yin_C_A2194_v1.md#uniform-length-bound), which needs no global commutations but bounds those complexities.

More generally the same conclusion holds if at each step the earlier square has small spectral projections on which the later square is a function of it with magnitude comparable to its square root, in the precise sense of (11) below.
The conclusion leaves open chains with few commutations and does not decide the unrestricted determinant questions.

## Argument

### Operators with a power bound at infinity

In the affiliated algebra over the \(k\)-square matrices use the class \(\mathcal W\) of \(V\) with
\[
                     \mathrm t\,\mathbf1_{(L,\infty)}(|V|)
                                     \le C L^{-\gamma}\quad(L\ge1)
\]
for some positive \(C,\gamma\).
It contains the bounded matrices and is closed under finite sums and products.
Indeed at level \(L\) cut down the two inputs separately to norm at most \(L\).
The discarded parts have rank at most the two tail bounds.
The sum or product of the original matrices differs from the sum or product of the cut matrices by rank at most the sum of those ranks, by telescoping in the affiliated algebra.
A rank-\(a\) error added to a bounded matrix of norm \(B\) gives trace at most \(a\) above \(B\) in absolute value, by intersection with the kernel of the error.
Use \(B=2L\) or \(L^2\) as appropriate.

For every nonzero \(h\) in the complex group ring of a finitely generated abelian subgroup \(H\), the inverse of \(hI_k\) exists and belongs to \(\mathcal W\).
Indeed \(H\) is free abelian, and the trivial subgroup gives only scalars.
Choose a primitive integer coordinate distinguishing all labels, by avoiding finitely many hyperplanes and dividing out any common divisor.
Under Fourier transformation the corresponding variable gives a Laurent polynomial whose highest coefficient has constant nonzero modulus in the other variables.
After removing a monomial it has some degree \(w\).
For \(w>0\), modulus below \(u\) requires distance at most \(C u^{1/w}\) from one of its roots by factorization, giving a power bound on circle length, uniformly in the remaining variables.
For \(w=0\) the inverse is bounded.
Integration and right cosets give the claim.

### Lifting through an action

We adapt the action and coefficient separation of [C2037](Yin_C_A2037_v1.md#extracting-a-finite-sublist).
For a left \(G\)-set \(\Omega\), write \(Z_\Omega\) for the action on \(\ell^2(G)^k\otimes\ell^2(\Omega)\) using simultaneous translation on both factors.
In row notation, for \(Z=\sum_g g Z_g\),
\[
                       (Z_\Omega B)_p=
                    \sum_g g Z_g B_{g^{-1}p},
\]
where \(B\) is a column of finitely many nonzero group-ring matrix rows \(B_p\), indexed by \(\Omega\).
Use the intertwining hypothesis
\[
                              X_\Omega B=B X .                        \tag{4}
\]
The representation \(Z\mapsto Z_\Omega\) is a unitary conjugate of the amplification acting on just the first factor, by the change \((g,p)\mapsto(g,gp)\) on basis labels.
Thus (1) holds in this representation including the spectral cut.
By (4) and selfadjointness the bounded Borel functional calculi intertwine.
For instance continuous functions intertwine by polynomial approximation and then bounded pointwise limits give the spectral projections and bounded Borel functions.
We obtain
\[
           X_\Omega(Z_{j,\Omega}B)=(Z_{j,\Omega}B) X,\qquad
                        Z_{j,\Omega}B P=B f_j(X)P .                   \tag{5}
\]
The first identity uses global commutation.
The second only uses the cut.
In particular \(Z_{j,\Omega}B\) itself may have rows **outside** the support of \(B\).
The selection below allows this enlargement.

### Selecting labels and separating rows

Pad each \(Z_j=\sum_{i=1}^b g_{i,j} A_{i,j}\) by zero numerical matrices if necessary.
At a call use a column \(B\) as in (4), a target row \(p\) and a finite list \(J\) of indices \(j\).
The initial call uses a singleton, \(B=I\) and the full list.
At depth \(l\) the column has at most \(b^l\) nonzero rows and at most \(b^l\) distinct labels across the rows, since the next columns split a single left multiplication by a \(Z_j\) without changing its terms.
We will use at most \(b+1\) splittings.
Put \(F=b^{b+1}\) and write \(S\) for the actual row support at the call.

For the target \(p\), track the positions \(i\) for which \(g_{i,j}^{-1}p\) is constant across the list.
We require every other position to give **pairwise distinct** preimages on the list.
This alternative holds initially and will be arranged anew at each child.
A constant preimage is counted even when it lies outside \(S\).
Let \(a\) bound the number of constant positions, initially \(b\).
For such an \(i\) denote the preimage by \(r_i\).

Here are explicit list sizes to justify all selections.
Set
\[
  \begin{split}
      N_{-1}&=1,\quad D=(2bsF)^2,\quad L(n)=(n+1)^2,\\
      R_a&=L^{\circ b}(N_{a-1})+bk^2+2,\\
      N_a&=2^D R_a^{b^2+1}(1+bF)
                                             \quad(0\le a\le b),
           \qquad M=N_b .
  \end{split}                                                        \tag{6}
\]
Here \(L^{\circ b}\) denotes iteration.
From \(|J|\ge N_a\), discard at most \(bF\) indices to make the nonconstant positions avoid \(S\).
If \(a=0\), (5) now gives \(B_pP=0\) after shrinking the cut to make at least one of the \(f_j\) nonvanishing there.
Indeed every \(f_j\) is bounded away from zero by a positive constant times a power of \(x\) near zero, so its multiplier has dense range on that cut.

For \(a>0\), thin the remaining list to make constant the truth values of all equalities of group labels
\[
                             x g_{i,j} u = y g_{l,j} v                \tag{7}
\]
among terms on the two sides of the first identity in (5).
Here the left products have \(x\) from \(X\) and \(u\) from \(B\), and the right products have outside label one and the final factor from \(B X\).
This needs at most \(2^D\) colors.
For any sublist \(J_1\) let \(K_i(J_1)\) be generated by \(g_{i,j} g_{i,h}^{-1}\) for \(j,h\in J_1\).
If two such groups fail to commute elementwise but do commute after restriction to a sublist of size at least \(|J_1|/R_a\), make that restriction.
Allow also the pair of a group with itself.
A positive commutation persists, so at most \(b^2\) restrictions occur.
The resulting list \(J'\) has size at least
\[
                     R_a>bk^2+1.
\]

Fix \(j_0\in J'\) and set \(c_i=(g_{i,j}g_{i,j_0}^{-1})_{j\in J'}\).
On \(\Omega\times G^{J'}\), with simultaneous conjugation in the new coordinates, use for each fixed \(j\in J'\) the full column
\[
             B^{(j)}_{r,c}=\sum_{i:c_i=c}
                           g_{i,j} A_{i,j} B_{g_{i,j}^{-1}r}.          \tag{8}
\]
This column satisfies (4) for the new action.
Indeed in a collision (7) multiply the common label at each index by the inverse of the matching label at \(j_0\) on the right.
The result is \(x c_i x^{-1}=y c_l y^{-1}\).
Thus every term of a given label in a given old row of the first identity of (5) acquires the same new coordinate.
Equality after splitting follows, even for an old row outside \(S\).
Summing (8) in \(c\) gives \((Z_{j,\Omega} B)_r\).


### Reducing the number of constant positions

Retain a constant position \(i\) if \(K_i(J')\) commutes elementwise with all \(K_l(J')\) for the constant positions \(l\), including \(i\) itself.
The retained groups generate a finitely generated abelian subgroup \(H\).
Coincident \(c_i\) have identical groups and identical constant status, since constancy is exactly the condition that all coordinates of \(c_i\) fix \(p\).
Thus the retained contributions at \(p\) are whole rows in (8).

For a nonretained constant position \(i\), choose a violating constant \(l\).
In the new action every fiber of
\[
                        h\longmapsto g_{l,h}^{-1}(p,c_i)
                                 \qquad(h\in J')
\]
has size less than \(|J'|/R_a\).
Indeed the differences on a fiber for \(l\) centralize all coordinates of \(c_i\) and thus the differences for \(i\) on the same fiber.
A larger fiber would contradict the stopping rule.
Hence we can take at least \(R_a\) indices with pairwise distinct preimages for \(l\).
For each of the \(b\) positions in turn make the preimages of \((p,c_i)\) constant or pairwise distinct.
From \(L(n)\) indices one can keep \(n\), since either some fiber has that size or there are at least \(n\) different values.
Every previously distinct position stays distinct by projection to the old action, and \(l\) now also gives distinct values.
This leaves at least \(N_{a-1}\) indices and at most \(a-1\) constant positions.
For each fixed \(j\in J'\) the resulting list can be used at the target \((p,c_i)\) for \(B^{(j)}\), independently of the index \(j\) defining this column.

### Elimination at the cut

At each call we show, for every integer \(m\ge1\),
\[
                 B_p P=C_m X^m P,\qquad C_m\in\mathcal W.             \tag{9}
\]
Shrink the interval whenever needed for a nonzero leading term or a size comparison.
Only finitely many calls and function lists occur, independently of \(m\), so use a single sufficiently small positive endpoint.
The case \(a=0\) was shown above.
For \(a>0\), write \(U_j\) for the sum at \(p\) of the nonretained constant contributions in (8), counting each tuple just once.
By induction \(U_j P\) has the form in (9) for every \(m\).
All distinct-preimage positions give zero at \(p\), so (5) gives
\[
       B_p f_j(X)P-U_j P
                =\sum_{i\text{ retained}}(g_{i,j}g_{i,j_0}^{-1})
                            g_{i,j_0} A_{i,j} B_{r_i}P .
\]
Expand \(A_{i,j}\) in matrix units.
The right sides are combinations of at most \(bk^2\) fixed matrices with left coefficients in \(\mathbb CH\).
There are more indices than that.
Take a nontrivial left dependence of these coefficient rows over the fraction field and clear denominators, obtaining \(a_j\in\mathbb CH\), not all zero, with
\[
               \sum_{j\in J'}a_j B_p f_j(X)P
                             =\sum_{j\in J'}a_j U_jP .                \tag{10}
\]
Scalar group elements and fractions on the left always act diagonally on the matrix indices.
If no positions were retained one can use just one index with coefficient one.

For the Puiseux option change the function basis on the left by an invertible complex matrix to give distinct orders.
Indeed eliminate the lowest leading power from all other germs by one germ with that power and continue on the independent remaining germs.
The coefficients on the left transform inversely and remain in \(\mathbb CH\), with at least one nonzero.
For both options take the function \(f\) of smallest order \(\alpha\) among those with nonzero coefficient \(h\) on the left.
Multiply (10) on the left by \(h^{-1}\in\mathcal W\) and on the right by the affiliated reciprocal of \(f(X)\) on the cut, zero off it.
The result is
\[
               B_pP=D+\sum_v d_v B_pP\,u_v(X),\qquad d_v\in\mathcal W,
                    \qquad |u_v(x)|\le C x^\delta\quad(0<x\le\epsilon)
\]
for some \(\delta>0\), using ratios to \(f\) and extending by zero.
Here \(D\) has the form on the right in (9) at every \(m\), since one can take the child exponent \(m+\lceil\alpha\rceil\) and \(x^{\lceil\alpha\rceil}/f(x)\) is bounded on the cut.
This includes an empty sum.
Iterate the identity at least \(m/\delta\) times if the sum is nonempty.
Products of that many ratios are bounded multiples of \(x^m\) and all right multipliers commute with \(X\).
The terms involving \(D\) keep the form in (9) by closure of \(\mathcal W\).
This proves (9).

At the singleton we have \(P=C_1 XP\).
Thus \(P X^\dagger=C_1P\in\mathcal W\), where the dagger denotes the affiliated inverse off the kernel and zero on it.
The tail bound at \(1/(2u)\) gives (2) for small positive \(u\), proving the local test.

### Reading later squares on an earlier cut

In the infinite string [C2074](Yin_C_A2074_v1.md#consequence-of-unbounded-length) gives injectivity of \(I-T_j\) and trace at least \(c/t\) for its absolute value through \(e^{-t}\) for large \(t\).
The sign gives injectivity of \(I+T_j\) as well.
Hence \(X_j\) is injective and fails (2), since \(\|X_j v\|\le (1+K/q)\|(I-T_j)v\|\) gives the same lower estimate with a fixed change of scale by spectral comparison.

At one step put \(Y=X_{j-1},\ C=X_j\).
We claim
\[
             C Q=\psi(Y)Q,\qquad Q=\mathbf1_{(0,\epsilon]}(Y),
                  \qquad \psi(y)\asymp y^{1/2}\quad(y\downarrow0).   \tag{11}
\]
Indeed [C2190](Yin_C_A2190_v1.md#locating-the-least-point) gives a least root \(\phi(x)\) increasing near zero of order two and bounded away from zero outside a short initial interval.
The remaining roots are bounded away from zero by simplicity and compactness.
Use the joint measure of left \(C\) and right \(Y\) on the identity vector in the trace Hilbert space, with the normalized trace.
Its integrals of \(f(x)g(y)\) for continuous functions are \(\tau(f(C)E(g(Y)))\).
Thus by the conditional law of C2190 it is given by the spectral law of \(C\) and the root probabilities at each \(x\), since these products determine the measure.
For small positive \(y\) only \(y=\phi(x)\) on the initial interval contributes.
Use its inverse \(\psi\) there.
Integrating \(|x-\psi(y)|^2\) on \(0<y\le\epsilon\) gives \(\|(C-\psi(Y))Q\|_2^2=0\), proving (11).

On this cut the later square reduces the range of \(Q\).
Thus (11) composes through any finite number of steps after shrinking the initial interval so that every successive image stays in the required cut.
Starting at \(i\), the later \(X_j\) on that interval act as functions of order \(2^{i-j}\).
The same reasoning uses only (11) with positive functions satisfying its two bounds.
If \(M\) of the later squares commute globally with \(X_i\), the local test gives (2) for \(X_i\), a contradiction.
This proves (3).

## Current assessment

[Selected decision](#decision-reviewed-local-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-28T13:50 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A bound on independent local germs and on later commuting squares. |
| argument | [Argument](#argument) | Coefficient separation with an enlarged row support, elimination in a class of affiliated operators and the low spectral cut. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Injectivity and the spectral lower estimate in infinite signed Gram strings. |
| dependency | [C2190](Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | The conditional law and location of its unique low branch. |

### Decision reviewed-local-powers

| Field | Value |
| --- | --- |
| date | 2026-12-28T13:53 |
| status | proved |
| reason | The tuple split respects every new row of the global intertwining relation. The child list decreases the number of constant preimages even for a self-pair. Left elimination and cutwise right division then control the low inverse. The unique low branch gives the stated composition in a string. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A bound on independent local germs and on later commuting squares. |
| argument | [Argument](#argument) | Coefficient separation with an enlarged row support, elimination in a class of affiliated operators and the low spectral cut. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Injectivity and the spectral lower estimate in infinite signed Gram strings. |
| dependency | [C2190](Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | The conditional law and location of its unique low branch. |
| review | [R2165](../audits/reviews/Yin_R_A2165_v1.md#finding) | Independent check of both function hypotheses, the power estimate and the two versions of the run bound, including the two input interfaces. |
