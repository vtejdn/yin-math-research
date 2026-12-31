---
author: Yin
---

# DoS — Can a positive rational operator have conditional mean equal to the square in the one-modulus example?

On 30 December 2026 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I tested the square of the operator in [C2571](../claims/Yin_C_A2571_v1.md#statement) after the change of letters in [C2594](../claims/Yin_C_A2594_v1.md#statement).
The following obstruction concerns this realization at any prescribed finite word radius.
It uses the different conjugates of the modulus in the **square**.
There is no prescribed mean for a square root or a Gram factor.

## A positive mean would suffice

Suppose \(H\le K\) are torsion-free discrete groups and \(V\) is a bounded positive rational operator matrix over \(\mathbb Q K\), using actual affiliated inverses.
Write \(M_K\) for the left group von Neumann algebra, \(E_H\) for entrywise subgroup expectation, \(\mathrm t\) for the regular trace summed on matrix diagonals, \(\|X\|_j^j=\mathrm t(|X|^j)\) for \(j=1,2\), and \(J_\infty\) for the negative logarithmic integral omitting zero as in [C2591](../claims/Yin_C_A2591_v1.md#statement).
Even without a rational square root, put \(Q=V(I+V)^{-1}\).
The scalar inequality \(x^2/(1+x)^2\le x/4\) gives
\[
           E_H(Q^*Q)\le E_H(V)/4,\qquad
           \ker E_H(Q^*Q)=\ker E_H(V).
\]
Indeed a projection over \(H\) is killed by either expectation exactly when its range lies in \(\ker V=\ker Q\), by faithfulness of the trace.
Thus divergence of \(J_\infty(E_H V)\) passes to the rational Gram mean by spectral comparison on the common support.
The same applies to unbounded negative costs at bounded formula size.
By [C2591 (4)](../claims/Yin_C_A2591_v1.md#passing-to-one-integral-matrix) this would give integral Gram matrices of the required cost on the finite amalgam of copies when it has integer ranks.
That group is torsion-free by amalgam normal form, as in [C2571](../claims/Yin_C_A2571_v1.md#making-all-bit-inputs-conjugates-of-one-letter).
Failure of integer ranks there already gives the torsion-free implication of [C1114](../claims/Yin_C_A1114_v1.md#statement).
The positive logarithmic parts of the integral Grams are uniformly bounded at fixed formula size including the rational scalars.

## An obstruction at the square

Fix an integer \(h\ge2\) and a positive odd integer \(r\).
Use \(G_0,u,X,\mathcal S,A,T\) from [C2594 (1)](../claims/Yin_C_A2594_v1.md#statement), starting with the gate choices of [C2580](../claims/Yin_C_A2580_v1.md#a-sufficient-condition-for-the-obstruction).
Use a separate chain for each nonidentity group term of each entry when changing the spelling.
Write \(1\) for the empty word,
\[
    u_p=pup^{-1},\quad D_p=|u_p+u_p^{-1}|^r,\quad
    \Delta=\langle u_p:p\in\mathcal S\rangle,\quad
    f=(u+u^{-1})^r,\qquad T=A+D_1 I_k .
\]
In particular \(T\) is injective and for all large \(s\)
\[
      P_s=\mathbf1_{(0,e^{-s}]}(|T|),\qquad
      \beta_s=\mathrm t(P_s)\ge c s^{-1+10^{-10}} .
\]
Take any countable locally indicable group \(\Lambda\) and subgroup \(\Lambda_0\).
Use
\[
 L=G_0\times\Lambda,\quad G=G_0\times\Lambda_0,\quad
 K=\Delta\times\Lambda,\quad H=\Delta\times\Lambda_0.
\]
Take any bounded \(m\)-by-\(k\) matrix
\[
             Y=\sum_{p\in\mathcal S} R_p p,\qquad
             R=[R_p]_p,\qquad F=(p I_k)_p,\qquad Y=RF,              \tag{1}
\]
with rational formulas for \(R_p\) over \(\mathbb Q K\) using actual affiliated inverses.
As in [C2594](../claims/Yin_C_A2594_v1.md#the-mean-and-the-covariance), the \(R_p\) are bounded by disjointness of the cosets \(Kp\).
This includes products with at most \(h\) letters from \(X^{\pm1}\) interspersed with rational operations over \(\langle u\rangle\times\Lambda\), and their finite sums.

For fixed formulas including the rational scalars, there are constants \(\delta>0,\ C<\infty\) independent of \(\Lambda,\Lambda_0\) and the substituted labels in \(K\) such that, for any bounded \(k\)-by-\(m\) matrix \(B_0\) over \(M_K\),
\[
      \|E_G(B_0Y)-T^2\|_1<\delta
      \quad\Longrightarrow\quad
      \ker E_G|Y|=0,\qquad J_\infty(E_G|Y|)\le C .                   \tag{2}
\]
No common upper norm bound or injectivity of \(Y\) is assumed.
In particular the conditional means of positive \(Y\) stay a fixed positive distance from \(T^2\) in trace norm.
This includes \(Y=V^*V\) for any bounded rectangular rational expression \(V\) of the interspersed form with at most \(\lfloor h/2\rfloor\) ordinary letters per summand, by expanding the product.
The number of letters in a multiplication is counted after writing out the ordinary letters outside the rational operations.

### Independent rotations of the moduli

The group \(\Delta\) is free.
For each fixed \(q\in\mathcal S\) there is a character sending \(u_q\) to \(z\in\mathbb T\) and every other \(u_p\) to one, with integer powers of \(z\) on all elements.
Indeed in [the tree argument of C2594](../claims/Yin_C_A2594_v1.md#freeness-of-the-conjugate-subgroup) each \(u_p\) is conjugate in \(\Delta\) to a generator of its own cyclic free factor, as seen by retraction onto that factor.
Use division closure \(\mathcal D_\Delta\) in the affiliated algebra as in [C2592](../claims/Yin_C_A2592_v1.md#statement).

I claim that \(1,(D_p)_{p\in\mathcal S}\) are right linearly independent over \(\mathcal D_\Delta\).
If a relation has nonzero coefficient at \(D_q\), solve for \(D_q\) by right division.
Apply the trace-preserving automorphism multiplying each group element by the character above.
All the other moduli stay fixed.
The rotated rational coefficients have expressions using Laurent polynomials in \(z\) with bounded operator coefficients and actual affiliated inverses at each \(z\) on the circle.
Thus the same is true of
\[
     |z u_q+z^{-1}u_q^{-1}|^r,\qquad
     \pi(z)=\mathbf1_{(0,\infty)}(z u_q+z^{-1}u_q^{-1}).
\]
Indeed, for \(f_z=(z u_q+z^{-1}u_q^{-1})^r\) one has \(\pi(z)=(I+|f_z| f_z^{-1})/2\) by oddness of \(r\) and injectivity of \(f_z\) by the circle law.
The rank of \(\pi(1)\pi(z)\) must then be constant outside a countable subset of the circle.
Indeed linearize as in [C2591 (7)](../claims/Yin_C_A2591_v1.md#a-finite-number-of-copies), treating \(\pi(1)\) as a fixed bounded coefficient and replacing adjoints of \(z\) by \(z^{-1}\).
Rank is the rank of the resulting Laurent matrix minus the order of its invertible auxiliary block.
Use [C22](../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) after clearing a scalar monomial.
But the rank at \(z=e^{i\theta}\), \(-\pi\le\theta\le\pi\), is \((\pi-|\theta|)/(2\pi)\) by the intersection of the two semicircles.
This proves independence.

### Rational columns of the square

Write \(\mathcal X=X^{\pm1}\) for the individual letters and put
\[
       A=A_1+\sum_{a\in\mathcal X} A_a a,\qquad
       T^2=\sum_{p\in\mathcal S} W_p p,\qquad W=[W_p]_p .
\]
Here \(A_1\) is a matrix of integral Laurent polynomials in \(u\), and \(A_a\) are ordinary integer matrices.
The coefficients of \(A^2+f^2 I_k\) in this expansion are over \(\mathbb Z\Delta\), since moving \(a\) to the right conjugates \(u\) to \(u_a\).
The length bound two suffices.
For rational columns \(x=(x_p)_p\) over \(\mathcal D_\Delta\), the part of \(Wx\) left after subtracting these rational contributions is
\[
          D_1\left(2 A_1 x_1+\sum_{a\in\mathcal X} A_a x_a\right)
                +\sum_{a\in\mathcal X} D_a A_a x_a .
\]
By independence, \(Wx\) is rational precisely when \(A_1 x_1=0\) and \(A_a x_a=0\) for all \(a\).
Write \(B\) for the block diagonal with these \(A_p\), using zeros at words of length at least two.
Thus the rational-column projection \(e\) of [C2592](../claims/Yin_C_A2592_v1.md#the-subspace-where-the-values-are-rational) for \(W\) satisfies \(Be=0\).

The cyclic positive matrix
\[
               S=F^*B^*B F=A_1^*A_1+\sum_{a\in\mathcal X} A_a^* A_a     \tag{3}
\]
is injective for the indicated spelling.
The verification uses the individual letter coefficients as well as \(A_1\).
The initial integral part \(A_*\) of [C2571 (8)](../claims/Yin_C_A2571_v1.md#one-scalar-on-the-diagonal) is injective by [C2580 on the kernel of the sign matrix](../claims/Yin_C_A2580_v1.md#on-the-kernel-of-the-sign-matrix), taking the sign matrix zero and the character trivial.
In [the construction of C2594](../claims/Yin_C_A2594_v1.md#keeping-a-single-modulus) the new integral part is
\[
      A=\begin{pmatrix}
             \begin{pmatrix}0&C_*\\ C_*^*&0\end{pmatrix}&L_1^*f\\
                            fL_1&0
         \end{pmatrix}.
\]
Write \(P\) for the projection onto the original coordinates of \(C_*\) and \((A_*)_1\) for the identity coefficient before changing the spelling.
If \((\xi,\eta)\) is killed by every \(A_p\), the equation \(f L_1\xi=0\) gives \(\xi=(v,v)\) with \(Pv=v\).
The individual letter coefficients of \(C_*\) kill \(v\).
The first equation of each chain sets a fresh output equal to one letter applied to an original input, so every coordinate of \(v\) used by a nonidentity term of \(A_*\) vanishes.
Compressing the upper equation of \(A_1\) to \(\ker L_1\) kills \(L_1^* f\eta\) and gives \((A_*)_1 v=0\) on the original coordinates, since the identity coefficient of \(A_*\) is selfadjoint.
All other terms of \(A_*\) kill \(v\) by the vanished input coordinates.
Thus \(v=0\), and \(L_1^* f\eta=0\) gives \(\eta=0\) by the independent rows of \(L_1\).
This proves that \(S\) has trivial kernel.
It has finite negative logarithmic integral by [C1597 (2)](../claims/Yin_C_A1597_v1.md#statement) on the cyclic subgroup.

### Testing the common kernel and the absolute value

Put \(n=|\mathcal S|\), \(D_0=I+RR^*\), \(Q=D_0^{-1}R\), \(U=s(E_H(Q^*Q))\) and \(\Pi=I-U\).
Here \(s\) denotes the positive support projection.
Then \(Q\Pi=R\Pi=0\) by faithfulness and invertibility of \(D_0\).
The entries of \(\Pi\) over \(H\) have a finite list of regular formulas by [C2591](../claims/Yin_C_A2591_v1.md#locally-indicable-auxiliary-groups), since \(K\) is locally indicable.
Disjoint cosets give
\[
       E_H(B_0R_p)-W_p
                  =E_H\big((E_G(B_0Y)-T^2)p^{-1}\big).
\]
Trace norm contracts under expectation by duality against contractions.
Since \(E_H(B_0R)\Pi=E_H(B_0R\Pi)=0\), summing the bounds for the \(n\) blocks gives
\[
       \|W\Pi\|_1\le n\delta,\qquad
       \|W\Pi\|_2^2\le \|W\|n\delta
\]
under the hypothesis of (2).
For any column \(x\) of \(\Pi\) the normalized error
\(\|Wx(1+x^*x)^{-1}\|_2\) is at most \(\|W\Pi\|_2\).
By [C2592 (2)](../claims/Yin_C_A2592_v1.md#the-subspace-where-the-values-are-rational), applied to the fixed \(W\), the locally indicable overgroup \(H\) and the finite list of columns paired with zero, sufficiently small \(\delta\) forces \((I-e)\Pi=0\).
This uses the rational domain of the whole coefficient row, extending the kernel test in [C2593](../claims/Yin_C_A2593_v1.md#testing-the-common-kernel).

Hence \(B\Pi=0\), which alone suffices for the remainder without a mean condition.
Since \(B=BU\), we have \(F^*UF\ge S/\max(1,\|B\|)^2\).
Thus \(UF\) is injective with uniformly finite negative logarithmic integral.
By [C2591 (1)](../claims/Yin_C_A2591_v1.md#comparison-on-the-original-group) and its locally indicable estimate for \(E_H(Q^*Q)\), the matrix
\[
                   Z=\big(E_G((QF)^*QF)\big)^{1/2}
\]
is injective with \(J_\infty(Z)\) uniformly bounded.

The normalization by \(D_0\) removes all dependence on an upper bound for \(Y\).
Indeed \(YY^*\le nRR^*\) since \(F^*F=nI_k\), so
\[
    (QF)^*QF=Y^*D_0^{-2}Y
      \le Y^*D_0^{-1}Y
      \le Y^*(I+YY^*/n)^{-1}Y
      \le (\sqrt n/2)|Y|.
\]
Use order reversal under inversion and the inequality \(x^2/(1+x^2/n)\le(\sqrt n/2)x\) for \(x\ge0\) after polar decomposition.
Taking expectations gives \(Z^2\le(\sqrt n/2) E_G|Y|\).
Spectral comparison yields (2) with the bound \(2J_\infty(Z)+k\log^+(\sqrt n/2)\).

## One-sided tests on small spaces

For any nonzero projection \(P\) over \(G\) of trace \(\beta\), apply the scalar Jensen inequality to the spectral measure of \(E_G|Y|\) in the state \(\mathrm t(P\,\cdot\,)/\beta\).
Its negative logarithmic integral is at most \(C/\beta\) by (2).
Consequently
\[
                \mathrm t(P E_G|Y|)\ge\beta\exp(-C/\beta).             \tag{4}
\]
This rules out upper bounds \(\beta e^{-c' s}\), \(c'>0\), even on subspaces of \(P_s\) retaining any fixed positive fraction of \(\beta_s\) for large \(s\).
For positive \(Y\) take \(B_0=I_k\) and fix one such large \(s\) with \(\exp(-C/\beta_s)>e^{-2s}\).
The trace norm distance of \(E_G Y\) from \(T^2\) is at least the minimum of \(\delta\) and \(\beta_s(\exp(-C/\beta_s)-e^{-2s})\), by pairing with \(P_s\).

For selfadjoint \(Y\) with exact mean \(T^2\) the same test gives
\[
       2\,\mathrm t(P_s E_G Y_-)
          \ge \beta_s\big(\exp(-C/\beta_s)-e^{-2s}\big) .
\]
This measures the negative part required on the very spaces where cancellation matters.
Such signed averages exist already with one extra circle.
Take \(R'\) to be the rational preimage of \(D_1\) in [C2571 (9)](../claims/Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary), multiplying the preimage of the modulus by \((u+u^{-1})^{r-1}\).
Then \(Y=A^2+f^2I_k+A R'+(R')^*A\) has the exact mean and belongs to (1).

The radius is chosen before constructing \(T\).
The argument leaves open inverses mixing the ordinary letters with the auxiliary algebra, and low-energy tests with no approximation to the square and \(B\Pi\ne0\).
For the latter case the first test is whether \(F^*UF\) still dominates an injective positive cyclic matrix of finite logarithm.
If so the argument from (3) through (4) still excludes individual divergence, and a uniform bound on the negative logarithmic integral of the minorant excludes unbounded cost across the family.
Otherwise the remaining negative logarithmic cost of \(UF\) in C2591 must be addressed on the original group.
This probe gives no torsion-free counterexample or general lower bound.

## Fixed target with arbitrary finite cosets

I will test the onset of an actual integral counterexample directly on the original group.
For a fixed row \(W=[W_p]\) over a common locally indicable subgroup \(\Delta\), let \(e_0\) be the largest rational projection with \(We_0=0\), taking the projection onto the right kernel over the division ring.
Assume \(WF\) injective.
With the filters allowed above, every approximate realization in measure should force \(U\ge I-e_0\).
Conversely \((I-e_0)F\) itself has a rational expression over the original group and the fixed bounded filter \(W\) gives the exact target.
Thus either the negative logarithmic cost is already infinite on one such rational matrix, giving the desired integral counterexample by C2591, or every positive approximation to a divergent target has a fixed error in measure at each fixed formula.
The square is the first nontrivial test of the second possibility.

For the necessity, one can extract the coefficients even for errors tending to zero only in measure.
Write an error as \(E=\sum E_p p\) on finitely many distinct right cosets with coefficients over \(H\).
Normalize on the left by \((I+\sum E_p E_p^*)^{-1/2}\).
The normalized coefficients have norm at most one, so the normalized error tends to zero in trace square norm by boundedness.
Orthogonality on the cosets gives this also for the normalized coefficient row, which forces the original row to zero in measure.
Consequently \(W\Pi\to0\) in measure, hence also in trace square norm since \(W\) is fixed.
C2592 gives \(e\Pi=\Pi\) for the rational domain projection.
Then \(We\Pi\) itself is a bounded rational formula, so its convergence to zero in trace square norm forces eventual vanishing by marked convergence and the nonzero rank bound.
This forces \(e_0\Pi=\Pi\).
The same reasoning allows a small exceptional dimension on the left of the target as in C2593.
The distinction between \(E_G|Y|\) and \(|E_G Y|\) remains necessary for a signed realization.
