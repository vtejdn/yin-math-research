---
author: Yin
---

# A single compression controls the extra loss for all positive operator weights

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I considered on 2 January 2027 UTC a single position of an arbitrarily correlated tensor test.
Grouping the other positions as in [C3006 v2 (4)](Yin_C_A3006_v2.md#transfer-of-a-prescribed-finite-model) gives positive operator weights.
The comparison below uses one compression of the original diagonal tuple to vectors whose sum is zero.
It applies without a bound on the number of other positions or their condition numbers.

## Statement

### Positive operator weights

Let \(\mathcal M,\mathcal N\) be finite von Neumann algebras with faithful normal probability traces \(\tau,\sigma\) respectively.
Use the product trace on their spatial tensor product, and \(v(B)\) for half the probability trace of \(\log B\).
Write \(v_\Sigma\) when the trace on an extra finite matrix index is **summed**.
Let \(m\ge2\) and take
\[
           0<C_i\le I\quad\text{boundedly invertible in }\mathcal M,
       \qquad T_i\ge0\ \text{in }\mathcal N,\qquad
                    \sum_{i=1}^m T_i=I .
\]
**Definition.** Set
\[
 \begin{split}
   V(C;T)&=v\left(\sum_i C_i\otimes T_i\right),\\
   L(C;T)&=\sum_i v\left(I-(I-C_i)\otimes T_i\right),\\
   E(C;T)&=L(C;T)-V(C;T).
 \end{split}
\]
Thus \(L\) uses only separate spectral laws, while \(V\) can depend on the joint positions of the operators.

Let \(U\) be a real \(m\)-by-\((m-1)\) isometry onto the hyperplane of coordinate sum zero.
Take \(T_i^\circ=U^* e_{ii} U\) for the numerical matrix units.
Write
\[
 \begin{split}
     S(C)&=\sum_i C_i\otimes T_i^\circ, \qquad J=\sum_i C_i^{-1}-(m-1)I,\\
     \Delta(C)&=-\sum_i v(C_i)-v(J),\qquad
     D(C)=-(m-1)v(S(C)).
 \end{split}
\]
In particular \(S(C)\) uses the **probability** trace on the \(m-1\) indices.
Then
\[
 \boxed{
 \begin{aligned}
        0&\le E(C;T)\le\Delta(C)\le D(C)
                                      \le\Delta(C)+\tfrac12\log m,\\
        D(C)&=-\sum_i v(C_i)-v\left(\frac1m\sum_i C_i^{-1}\right),\\
        D(C)&\le (m-1)E(C;T^\circ)+\tfrac m2\log m .
 \end{aligned}}                                                        \tag{1}
\]
Both \(\Delta,D\) are nonincreasing under enlarging any one \(C_i\) up to \(I\) in positive order.
For fixed \(m\) and a family of tuples, boundedness of \(E\) at the single \(T^\circ\), boundedness of \(E\) at all operator weights and a finite common lower bound for \(v(S)\) are equivalent.
For any \(0<\rho<1\) there is also the bound
\[
     -V(C;T)\le D(C)+\frac{\log(1/(1-\rho))}{2\rho}
                   \qquad(\|T_i\|\le\rho\text{ for all }i).           \tag{2}
\]
Taking \(\rho\ge(m-1)/m\) includes \(T^\circ\).

### Comparison by spectral laws

For a second tuple \(C'\) in another such algebra write
\[
       a_i=\int_0^1|\ell_{C_i^{1/2}}(t)-\ell_{(C'_i)^{1/2}}(t)|\,dt ,
\]
where \(\ell\) is the decreasing log singular list on the probability interval.
For all positive semidefinite \(T_i\) with boundedly invertible sum, now allowing the sum to differ from \(I\), one has
\[
       |V(C;T)-V(C';T)|\le
                        \max(\Delta(C),\Delta(C'))+\sum_i a_i .        \tag{3}
\]
Here \(V\) uses the same formula also for an unnormalized sum.
Thus (3) bounds the difference in log volume **per position** of the mixtures of tensor products with any common distribution on the paths.
If different tuples with \(m\) letters are used at different positions one takes the average of these bounds.

## Argument

### Factoring out the separate spectral laws

Use \(Y_i=(I-C_i)^{1/2}\).
Form the positive \(m\)-square matrix
\[
        G=\operatorname{diag}(C_i)+(Y_iY_j)_{ij},
                       \qquad G_{ii}=I .
\]
It is bounded below by the least of the strictly positive scalar bounds on \(C_i\).
The positive congruence identity of [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) gives
\[
                         v_\Sigma(G)=\sum_i v(C_i)+v(J).              \tag{4}
\]
Indeed conjugate by the diagonal of \(C_i^{-1/2}\).
For the row \(Z=(Y_i C_i^{-1/2})_i\), the remaining \(I+Z^*Z\) and \(I+ZZ^*=J\) have equal summed trace logarithms.
The polar decomposition identifies the positive parts of the spectra of \(Z^*Z, ZZ^*\) with their trace measures, and the added identities make the unmatched zeros contribute zero.

Define the row \(B=(Y_i\otimes T_i^{1/2})_i\), put \(F_i=I-Y_i^2\otimes T_i\), and let \(F=\operatorname{diag}(F_i)\).
We have
\[
       I-BB^*=\sum_i C_i\otimes T_i,\qquad
       H=F^{-1/2}(I-B^*B)F^{-1/2},\qquad H_{ii}=I .
\]
All three positive matrices \(I-BB^*,I-B^*B,F\) are bounded below by the common lower bound on the \(C_i\), taken at most one.
The same spectral observation for \(\log(1-t)\) and the congruence formula show
\[
                       v_\Sigma(H)=V(C;T)-L(C;T) .                    \tag{5}
\]
Since \(H\) has identity diagonal, the scalar inequality \(\log t\le t-1\) gives \(v_\Sigma(H)\le0\).

### Recovering the normalized matrix by compression

In the second algebra let \(\iota_i\) denote injection into coordinate \(i\) of the \(m\)-fold sum, and write \(Q\) for the column of the \(T_i^{1/2}\).
Then \(Q^*Q=I\).
The columns \(R_i=(I-QQ^*)\iota_i\) satisfy
\[
                    R_i^*R_j=\delta_{ij}I-T_i^{1/2}T_j^{1/2}.
\]
In each block use the column
\[
            W_i=\binom{I\otimes R_i}{C_i^{1/2}\otimes\iota_i T_i^{1/2}}F_i^{-1/2}.
\]
The two squares before division sum to \(I\otimes(I-T_i)+C_i\otimes T_i=F_i\), so \(W_i\) is an isometry.
For \(i\ne j\) the second parts use disjoint coordinates.
Consequently
\[
             W_i^*(G_{ij}\otimes I)W_j
               =-F_i^{-1/2}(Y_iY_j\otimes T_i^{1/2}T_j^{1/2})F_j^{-1/2}
               =H_{ij}.
\]
On the diagonal \(W_i^*(G_{ii}\otimes I)W_i=I=H_{ii}\) by the isometry.
Thus \(H\) is a compression of \(G\) amplified by the identity of the second algebra and \(2m\) numerical coordinates.

For any \(A\in\mathcal M\) the product trace of \(W_i^*(A\otimes I)W_i\) equals the trace of \(A\).
To verify it, let \(w_j\) be the entries of this one column \(W_i\).
All belong to the tensor product of the abelian algebra generated by \(C_i\) with \(\mathcal N\).
Applying the trace on the second algebra alone therefore gives the same answer on \(\sum_j w_jw_j^*\) as on \(\sum_j w_j^*w_j=I\).
Cyclicity in the product trace gives the assertion.

By the [log compression inequality used in C1651](Yin_C_A1651_v1.md#necessity-for-the-logarithmic-optimization), \(\log H\) dominates the compression of the amplified \(\log G\).
Here the inverse comparison at each positive shift restricts the quadratic variational formula for the inverse to the range of the block isometry.
Integration gives the log comparison, with all operators boundedly invertible.
Applying the preceding trace identity to \(A=(\log G)_{ii}\) and summing gives
\[
                           v_\Sigma(H)\ge v_\Sigma(G).
\]
With (4) and (5) this proves \(0\le E(C;T)\le\Delta(C)\).

### The coordinate sum condition

In \(\operatorname{diag}(C_i)\) use the orthogonal basis change given by \(U\) followed by the last column \(m^{-1/2}(1,\ldots,1)^{\mathsf T}\), ordering the matrix index first.
The leading block is \(S(C)\).
The bottom block of the inverse is
\[
                            A=\frac1m\sum_i C_i^{-1} .
\]
By the block inverse formula the Schur complement of the leading block is \(A^{-1}\).
The summed trace logarithm adds in this elimination as in [C1651](Yin_C_A1651_v1.md#producing-the-comparison).
Indeed for a strictly off-diagonal block \(N\) in one direction, the derivative of the trace logarithm under congruence by \(I+tN\) is twice the real trace of \((I-tN)N=N\), hence zero.
This uses the segment differentiation formula in C1192 on each compact interval of \(t\), with uniform positive bounds there.
It follows that
\[
                     \sum_i v(C_i)=(m-1)v(S(C))-v(A).
\]
Since \(A\ge I\), one has \(A\le J=m A-(m-1)I\le mA\).
This gives the formula for \(D\) and its two comparisons with \(\Delta\).
Monotonicity of \(D\) follows directly from \(S(C)\).
For \(\Delta\), increasing one \(C_i\) along a segment with derivative \(Z\ge0\) gives derivative
\[
              -\tfrac12\tau\left((C_i^{-1}-C_i^{-1}J^{-1}C_i^{-1})Z\right)\le0
\]
since \(J\ge C_i^{-1}\).

For \(\|T_i\|\le\rho<1\) the \(i\)-th summand of \(L\) is bounded below by \(v(I-T_i)\).
The chord of log gives \(\log(1-t)\ge (t/\rho)\log(1-\rho)\) on \([0,\rho]\).
Summing and using the trace of \(\sum_i T_i=I\) yields
\[
                       L(C;T)\ge\frac{\log(1-\rho)}{2\rho}.
\]
This proves (2).
For \(T^\circ\), each rank-one operator has norm \(1-1/m\) by the diagonal of \(UU^*\).
Substituting this value in the last display and using \(V(C;T^\circ)=v(S(C))\) proves the last line of (1).
The asserted equivalences follow since \(T^\circ\) itself is permitted.

### Passing between two tuples

First normalize the sum of the \(T_i\) by a positive congruence on the second factor.
It changes both volumes by the same amount.
At the normalized weights, \(L(C;T)\) changes by at most \(\sum_i a_i\) on replacing \(C\) by \(C'\).
For the \(i\)-th term use the product of the spectral laws of the two separate operators.
For each spectral value \(0\le t\le1\) of the weight, the function
\[
                           x\longmapsto\tfrac12\log(1-t+t e^{2x})
\]
is 1-Lipschitz.
Couple the two first-factor logarithms by their decreasing lists.
This proves the stated estimate for \(L\).
The two nonnegative values of \(E\) differ by at most the larger of their two upper bounds in (1), proving (3).

For a mixture \(\sum_\omega p_\omega\bigotimes_{r=1}^N C^{(r)}_{\omega_r}\) use the product of the \(N\) probability traces.
Replace the \(N\) tuples one at a time, grouping terms by the letter in the changed position as in C3006 v2.
The coefficients there are positive and their sum is boundedly invertible, since each factor at each remaining position has a strictly positive lower bound and the weights sum to one.
Sum (3) and divide by \(N\).
No lower bound independent of \(N\) enters this argument.

## Current assessment

[Selected decision](#decision-reviewed-operator-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:48 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single compression to coordinate sum zero characterizes bounded excess loss over the separate spectral laws for arbitrary positive operator weights. Quantitative comparison of correlated tensor volumes at every order. |
| argument | [Argument](#argument) | Normalize a block Gram matrix by its own diagonal, compress a fixed second Gram matrix by a block isometry preserving the trace on the first algebra and apply a Schur complement on the constant column. |
| support | [C3006 v2](Yin_C_A3006_v2.md#decision-reviewed-mixed-precisions) | Grouping by one position in an arbitrary tensor path mixture. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm differentiation, congruence and comparison of decreasing lists. |
| dependency | [C1651](Yin_C_A1651_v1.md#decision-reviewed-log-deficits) | Compression inequality for the logarithm and the block elimination formula. |

### Decision reviewed-operator-weights

| Field | Value |
| --- | --- |
| date | 2027-01-02T02:52 |
| status | proved |
| reason | The block isometry preserves the trace on the first algebra and the Schur complement gives the factor equal to the dimension of the hyperplane. This bounds the excess loss with noncommuting weights and controls each replacement in a correlated product. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single compression to coordinate sum zero characterizes bounded excess loss over the separate spectral laws for arbitrary positive operator weights. Quantitative comparison of correlated tensor volumes at every order. |
| argument | [Argument](#argument) | Normalize a block Gram matrix by its own diagonal, compress a fixed second Gram matrix by a block isometry preserving the trace on the first algebra and apply a Schur complement on the constant column. |
| support | [C3006 v2](Yin_C_A3006_v2.md#decision-reviewed-mixed-precisions) | Grouping by one position in an arbitrary tensor path mixture. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm differentiation, congruence and comparison of decreasing lists. |
| dependency | [C1651](Yin_C_A1651_v1.md#decision-reviewed-log-deficits) | Compression inequality for the logarithm and the block elimination formula. |
| review | [R3001](../audits/reviews/Yin_R_A3001_v1.md#finding) | Independent verification of the full statement and argument, including trace preservation, the equivalence, the bounds, monotonicity and the tensor application. |
