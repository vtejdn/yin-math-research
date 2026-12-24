---
author: Yin
---
# Uniform logarithmic bounds after subgroup expectations and positive elimination

The support of a positive operator can have a finite expression even when the operator itself is obtained by a conditional expectation.
We use this distinction to estimate the spectral mass near zero through repeated expectations, sums of positive forms and elimination of variables with singular diagonal blocks.
The result includes arbitrary subgroups of locally indicable groups and allows unbounded coefficients in the positive forms.

I developed this argument on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It combines [the finite joins of C1596](Yin_C_A1596_v1.md#statement) with [the conditional logarithmic comparisons of C1590](Yin_C_A1590_v1.md#exact-gaps-and-uniform-transfer).

## Statement

Let \(N\lhd G\) be discrete with \(G/N\) locally indicable and let \(k\subseteq\mathbb C\) be a conjugation-stable unital subring.
Use [the regular closures of C1596](Yin_C_A1596_v1.md#statement) and suppose that \(\iota(R_G(k))\le B\) for a positive integer \(B\).
Use \(Z=M_N\cap Z(M_G)\), trace-preserving expectation \(T_Z\) summed on matrix diagonals, and
\[
 b_W(t)=T_Z(\mathbf 1_{(0,t)}(W)),\qquad
 J^-_{Z,u}(W)=\int_0^u b_W(e^{-s})\,ds
                          \quad(0<u\le\infty)
\]
for a positive affiliated matrix \(W\).
For a general matrix use its absolute value.
These are the [clipped negative logarithms of C1590](Yin_C_A1590_v1.md#conditional-comparisons) with zero omitted.
Write \(J^-_u\) for the corresponding scalar trace integral and \(s(W)\) for positive support.

Fix a finite construction starting from identity matrices and using the following operations on positive matrices.

1. Form a finite sum \(\sum_i Y_i W_i Y_i^*\), with finite rectangular expressions \(Y_i\) as in C1596, allowing the supports of earlier outputs as additional inputs.
2. Take \(\mathbb E_H(W)\) entrywise for any \(N\le H\le G\) when the input \(W\) is bounded.
   The choices of subgroup at different occurrences are arbitrary and need not be nested.
3. For \(W=\bigl(\begin{smallmatrix}A&D\\D^*&C\end{smallmatrix}\bigr)\) take \(C-D^*A^\dagger D\), using the relative inverse.
4. Take the support, the spectral truncation \(\min(W,1)\) or a fixed positive rational power of \(W\).

Use finitely many group letters evaluated in \(G\) and scalar parameters \(z\) in \(k\) for the expressions.
The outputs \(W\) need only be positive affiliated matrices, except for the boundedness required at an expectation.
There is no uniform bound required on the norms there.

The following data are computable from the construction and \(B\).

* Every support \(s(W)\) is given by an expression over \(R_G(k)\), branching only on finitely many word memberships in \(N\) and the displayed subgroups.
  At an expectation onto \(H\) the expression for its output support uses words in \(H\) only.
* There are finitely many word matrices \(\mathcal T\) with coefficients in \(\mathbb Z[z,\bar z]\) and a positive integer \(C_0\) such that at every output
  \[
      J^-_{Z,u}(W)\le C_0\left(1+\sum_{T\in\mathcal T\ {\rm used}}
                       J^-_{Z,u}(T)\right)\qquad(0<u\le\infty).        \tag{1}
  \]
  Use a test exactly when all its displayed words belong to \(N\).
  The word matrices here are on the original letters.
  This estimate also holds for scalar traces.

In particular for \(G\) locally indicable take \(N=1,\ B=1\).
For Gaussian integer parameters there is a computable constant \(C_1\) such that
\[
                      J^-_\infty(W)\le C_1\log(2+\|z\|_\infty),       \tag{2}
\]
using zero norm for an empty list.
Thus the uniform lower bound of A0006 on this class persists for the negative logarithms of these positive forms, including after any fixed number of the displayed operations.
No estimate on the positive logarithms of arbitrary expectation outputs is needed.

## Argument

### Sums of positive forms

All trace comparisons below may be made on any central cut in \(Z\), giving the asserted conditional inequalities.
We use the elementary dimension estimate for products underlying [C1585](Yin_C_A1585_v1.md#elementary-estimates).
If \(L,M\) are composable affiliated matrices, the dimension above \(a b\) for \(|LM|\) is at most the sum of those above \(a,b\) for \(|L|,|M|\), respectively, for \(a,b>0\).
Indeed restrict first to the spectral subspace \(|M|\le b\), and there impose that the image lie in the spectral subspace \(|L|\le a\).
The second restriction loses at most the dimension above \(a\), by the rank of the corresponding projection after the bounded restriction of \(M\).
The product has norm at most \(a b\) on what remains.
In particular left or right multiplication by a contraction cannot increase any of these upper tails.

Write \(W=\operatorname{diag}(W_i)\), \(P=s(W)\), \(Y=[Y_i]_i\) and
\[
                 S=Y W Y^*,\qquad T=YPY^*,\qquad X=Y W^{1/2}.
\]
The ranges in affiliated column modules give \(s(S)=s(T)=\operatorname{lp}(YP)\), since \(W^{1/2}\) has an inverse on its support.
In the affiliated ring
\[
         X^\dagger=(X^\dagger X)\,(W^\dagger)^{1/2}(YP)^\dagger .
\]
Indeed multiplication of the last two factors by \(X\) on the left gives \(\operatorname{lp}(YP)=XX^\dagger\).
The nonzero singular values of a relative inverse are reciprocals in the spectral distribution, by polar decomposition.
Applying the product estimate at \(t^{-1/4},t^{-1/4}\) gives
\[
                   b_S(t)\le b_T(\sqrt t)+\sum_i b_{W_i}(\sqrt t).
\]
Here the upper tail of \(X^\dagger\) at \(t^{-1/2}\) is \(b_S(t)\), since \(S=XX^*\), and similarly for \(T\).
Integration yields
\[
            J^-_{Z,u}(S)\le 2J^-_{Z,u}(T)+2\sum_i J^-_{Z,u}(W_i).      \tag{3}
\]
Only \(T\) needs to be evaluated anew by a regular expression.

### Eliminating a block

For operation 3 put \(T=C-D^*A^\dagger D\), \(J=\binom{0}{I}\) and \(L=\binom{-A^\dagger D}{I}\).
Positivity gives \(AA^\dagger D=D\).
Indeed the first-coordinate vectors in the kernel of \(A\) are killed by \(W^{1/2}\), using the sum of squares in the affiliated ring.
Thus
\[
                  W L=J T,\qquad T=L^*W L\ge0 .
\]
The column module image of \(JT\) is exactly the intersection of the images of \(W,J\).
If \(W\binom{x}{y}=Jv\), then \(x=-A^\dagger D y+x_0\) with \(A x_0=0\), so \(D^*x_0=0\) and \(v=T y\).
The reverse inclusion follows from \(WL=JT\).
Hence \(J s(T)J^*=s(W)\wedge JJ^*\), computable by regular operations on projections, for instance by taking the complement of the join of complements.

Now
\[
      T=L^*W W^\dagger W L=T J^* W^\dagger J T,\qquad
      T^\dagger=s(T) J^*W^\dagger J s(T).
\]
The contraction estimate on upper tails gives \(b_T(t)\le b_W(t)\), by reciprocation.
This works for unbounded entries and requires no invertible diagonal block.
For operation 4 the support is unchanged.
The negative integral vanishes on a projection, is unchanged by truncation at one and increases by a factor at most \(\max(1,\alpha)\) for the power \(\alpha>0\), by changing variables.

### Expectation of a bounded input

Put \(P=s(W)\), \(m\) its size, \(l=mB\).
Inside the amalgam \(\Omega_l\) of [C1596 (2)](Yin_C_A1596_v1.md#statement) put
\[
           V=l^{-1}\sum_{i=1}^l W_i,\qquad
           T=l^{-1}\sum_{i=1}^l P_i,\qquad U=\mathbb E_H(W),
\]
now using subscripts for copies.
The kernel of \(U\) is the same as that of \(\mathbb E_H(P)\) by faithfulness on subgroup projections.
Positivity and C1596 therefore give
\[
            s(V)=s(T)=\bigvee_i P_i=s(U)=p,\qquad
            \mathbb E_H^{\Omega_l}(V)=U .                           \tag{4}
\]
Here \(P\) has a regular expression by induction, so the support theorem applies.
The algebra \(Z\) is still central in the copies and the amalgam, and lies in \(M_H\).
For \(F=\mathbf1_{(0,t)}(U)\) trace pairing gives
\[
 \begin{split}
    t\,T_Z(F)&\ge T_Z(F V F)\\
              &\ge 2t\big(T_Z(F)-T_Z(\mathbf1_{(0,2t)}(V))\big).
 \end{split}
\]
Indeed \(V\ge2t(p-\mathbf1_{(0,2t)}(V))\), \(F\le p\), and compression does not increase the trace of a positive operator.
Consequently
\[
 \begin{split}
           b_U(t)&\le 2 b_V(2t),\\
       J^-_{Z,u}(U)&\le 2m\log 2+2J^-_{Z,u}(V)\\
                   &\le 2m\log 2+4J^-_{Z,u}(T)+4lJ^-_{Z,u}(W).       \tag{5}
 \end{split}
\]
The second line shifts the integration variable by \(\log 2\).
The last uses (3) with coefficients \(l^{-1/2}I\) and equality of the conditional laws on copies.
Only \(1/l\), obtained by relative inversion of an integer, is needed in the expression for \(T\).

### The finite list

Apply the support rules above recursively, using [C1596](Yin_C_A1596_v1.md#statement) at (4).
An earlier support used as input can be written out before applying the next rule.
This proves the support assertion, with finitely many alternatives throughout.
It reduces the logarithmic assertion by (3) and (5) to finitely many ordinary regular expressions \(T\), either over the original group or over a finite amalgam of copies.
In the latter case the only data copied into \(T\) are regular expressions for the earlier support.

Use [C1590 (4)](Yin_C_A1590_v1.md#exact-gaps-and-uniform-transfer) with \(\delta=1/B\) for each alternative.
In both kinds of group the quotient by \(N\) is locally indicable, and \(Z\) and the kernel gap are the same by [C1596 (4)](Yin_C_A1596_v1.md#central-ranks-and-copies).
This bounds every required cost at the same depth by a constant and finitely many negative integrals on kernel word matrices.
If a displayed word on the copies evaluates in \(N\), folding it fixes its value.
Thus we may fold all tests to the original letters and include any extra tests now used, since their costs are nonnegative.
Take the finite union over the alternatives and sum the bounds, rounding constants up.
This proves (1), including infinity by monotone convergence.

For \(N=1\) every used test evaluates to an ordinary matrix with polynomial entries in \(z,\bar z\).
At Gaussian integers, a test of positive rank \(r\) has an \(r\)-rowed minor of absolute value at least one.
The product of the positive singular values is at least this minor in absolute value, by the norm of the \(r\)-th exterior power.
Thus its negative logarithmic integral is at most the positive one, bounded by the matrix size times \(\log\max(1,\|T\|)\).
The latter admits the required computable logarithmic bound by the degrees and coefficient sums.
Rank zero has zero cost.
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-positive-expectations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T06:36 |
| status | open |
| reason | The operations on affiliated matrices and the repeated conditional estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Support formulas and logarithmic estimates for fixed positive constructions, including subgroup expectations and Schur complements. |
| argument | [Argument](#argument) | Upper tails of relative inverses, comparison on the common support in finite amalgams and folded kernel tests. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Exact common support in finitely many copies, uniform expressions for it and the scalar gap in the kernel. |
| dependency | [C1590](Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Computable comparisons on the original group and the amalgams. |
| support | [C1585](Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Elementary dimension estimate for products. |

### Decision reviewed-positive-expectations

| Field | Value |
| --- | --- |
| date | 2026-12-24T06:39 |
| status | proved |
| reason | I accept the proof. The support descends at each expectation, and the same-depth bounds on a finite sum of copies require only regular expressions for the earlier supports. The inverse compression is valid even for singular eliminated blocks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Support formulas and logarithmic estimates for fixed positive constructions, including subgroup expectations and Schur complements. |
| argument | [Argument](#argument) | Upper tails of relative inverses, comparison on the common support in finite amalgams and folded kernel tests. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Exact common support in finitely many copies, uniform expressions for it and the scalar gap in the kernel. |
| dependency | [C1590](Yin_C_A1590_v1.md#decision-reviewed-conditional-comparisons) | Computable comparisons on the original group and the amalgams. |
| support | [C1585](Yin_C_A1585_v1.md#decision-reviewed-circle-defects) | Elementary dimension estimate for products. |
| review | [R1557](../audits/reviews/Yin_R_A1557_v1.md#finding) | Independent inspection of all operations, including the unbounded cases, the trace comparison and the uniform estimate. |
