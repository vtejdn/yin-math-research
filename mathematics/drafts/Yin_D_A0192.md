---
author: Yin
---

# Concentrating the missing projection in a single absolute value

I pursued the individual question of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) for Yin on 30 December 2026 UTC after the combined shifts in [C2570](../claims/Yin_C_A2570_v1.md#statement).
Use the affine systems \(Y_j(p)\) there with the measured bits before the extra central variable is introduced.
All scales can be put into a single torsion-free group with a single spectral bit, without assigning a rational expression to the bit.

## All scales

Take the sequence \(P_j\) in C1114, (6).
Take a free product of the countably many torsion-free groups \(H_j\) of C2570 and a common infinite cyclic generator \(u\).
Use one HNN stable letter for each desired conjugacy of \(u\) to the infinite-order input of a spectral bit at step \(j\).
Use two such conjugates for every ordinary label, since a label \(g\) can be written \((gz)z^{-1}\) with a fresh free generator \(z\).
The stable letters freely generate, by killing the base.
Amalgamate their free subgroup with the subgroup on \(a^j b_i a^{-j}\) in the free group on \(a,b_1,\ldots,b_l\), where \(l\) is the common number of conjugacies per step.
This list is free by reducing the consecutive runs at each height.
The result is torsion-free and the subgroup on these finitely many letters and \(u\) contains all the needed evaluations.
Every label and every bit can thus be written by a fixed word or conjugation from \(u,p(u)\) and the letters \(a^j b_i a^{-j}\).

Linearizing ordinary products gives systems \(M_j=A+a^j B a^{-j}\) of fixed size where \(A\) uses only \(u,p(u)\) and \(B\) uses the \(b_i\) and their inverses.
The triangular auxiliary equations preserve injectivity and the small singular spaces by retaining the input coordinate.
In (6) of C448 use \(a\) to propagate both columns, \(A\xi_k+\eta_k\) at the right boundary and \(\eta_{k+1}-B\xi_{k+1}\) at the left boundary.
The norm of \(B\) only needs to be bounded, since the original input remains a coordinate and hence the lift is bounded below.
The spectral bits for the random intervals can be taken from \(\mathbb Z\wr\mathbb Z\) with the projection onto positive cosine.
Conjugate that lamp generator to \(u\) by a further HNN extension.
The same proof as C448 and C1114 gives a single injective system with at least \(c t^{-1+10^{-10}}\) units of singular mass through \(e^{-t}\) for all large \(t\), and hence logarithm minus infinity.

## One diagonal modulus

Introduce fresh copies of each operand before applying \(p(u)\).
The equations of these gates have the form \(w-p(u)x\) with their input columns distinct.
Set \(g=u+u^{-1}\), \(D=|g|\), and multiply these rows on the left by \(2g\).
The factor is injective with finite logarithm.
Now \(2gp(u)=g+D\).
Clear rational coefficients in the other rows.
The resulting matrix is \(A_1-DP\) after row and column permutations, \(A_1\) integral and \(P\) diagonal with entries zero or one.
No other term uses the spectral bit.
The multiplicative factors are bounded so the lower tail persists up to bounded changes in log depth.

Use the selfadjoint dilation with off-diagonal \(A_1-DP\).
Its coefficient of \(D\) is the symmetric matrix \(J\) of negative pair swaps and zeros.
Write \(I-J=K^*K\) integrally using the sum of each paired pair and the unmatched coordinate rows.
Then the block matrix with top diagonal the integral dilation plus \(D I\), bottom diagonal \(D I\) and off-diagonal \(K^*g,gK\) is an integral selfadjoint group matrix plus exactly \(D I\).
The Schur correction is \(D K^*K\) and the graph lift uses only the bounded sign \(g/D\).
This gives a single selfadjoint injective matrix with logarithm minus infinity and this one extra modulus.
Replace \(g\) throughout by any positive odd power for arbitrarily many continuous derivatives on the cyclic subgroup.
No matrix with only finite support in the integral group ring follows yet.

## A rational unitary with this exact average

For \(Q_0=4\) and \(g=u+u^{-1}\), put \(b=(Q_0+g)/(Q_0-g)\).
Let \(v\) be one central infinite cyclic generator.
Then
\[
     W=\frac{(Q_0-g)v-(Q_0+g)}{(Q_0-g)-(Q_0+g)v}
       =\frac{v-b}{1-bv}
\]
is an actual rational unitary.
The denominator has trivial kernel by the joint circle law.
Averaging over \(v\) gives \(-b\) where \(b<1\) and \(-1/b\) where \(b>1\).
Consequently
\[
   |g|=\frac{Q_0^2+g^2+(Q_0^2-g^2)E W}{2Q_0}.
\]
This also gives \(|g|^r\) on multiplying by \(g^{r-1}\) for odd \(r\).
Thus the bad selfadjoint \(H=A+|g|^r I\) divided by a sufficiently large constant is an average of a power of two many conditional expectations of rational unitaries of the same size.
For integral entries use a pair of signed permutation matrices with a group label and the opposite value at one chosen entry, cancelling all the other entries.
Each additional summand is a signed group unitary or \(u^lW\) times a sign on all coordinates.
Clear rational coefficients, double all multiplicities if needed and pad by cancelling pairs.
Take \(N\) the resulting power of two and \(\|H\|/C<1/2\) for the scaling constant.

Use \(v^N\) in place of \(v\) in the unitaries.
Conjugate their block sum by the normalized Walsh matrix of order \(N\) followed by the diagonal blocks \(v^i I\) for \(0\le i<N\).
The entries use only rational coefficients since normalization occurs twice.
All diagonal blocks have conditional expectation \(H/C\), and every off-diagonal expectation vanishes by rotating \(v\) by an \(N\)-th root of unity.
We therefore have a single rational unitary \(U\) of logarithm zero, with \(E U\) injective of logarithm minus infinity.
Replace it by the selfadjoint unitary with upper right \(U\), lower left \(U^*\) and zero diagonal.
Its plus projection is a genuine kernel projection of a finite integral group matrix.
Indeed undo the common conjugation on the two halves, and clear the single denominator on each nonpolynomial diagonal block and its adjoint in the equations for the plus space.
The clearing multipliers are injective, so these operations preserve kernel before restoring the conjugation and clearing scalar denominators.
The average projection stays uniformly inside the interval from zero to one but after subtracting one half it is injective with logarithm minus infinity.
This gives the obstruction at an interior threshold of a subgroup expectation over torsion-free groups.
