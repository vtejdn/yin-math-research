---
author: Yin
---

# Passing singular matrices to an invariant ring with a bounded change of logarithm

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), an integral change of coordinates can impose all the site tests of [C2669](Yin_C_A2669_v1.md#statement) when the finite subgroup orders have a common multiple.
We control the logarithm on the two support projections separately, including for noninjective matrices.
Compare the two copies in [C2655](Yin_C_A2655_v1.md#keeping-the-two-operators-in-the-fixed-ring).

## Statement

Take a discrete group \(J\), a finite group \(A\) of order \(L\) and
\[
           G=\left(*_{i\in A}J_i\right)\times\mathbb Z^A,\qquad
           \mathcal R=(\mathbb ZG)^A ,
\]
where \(A\) permutes both sets of factors by its regular left action.
Enumerate its elements by the integers from zero through \(L-1\).
Let \(z_i\) be the corresponding generators of \(\mathbb Z^A\).
For \(Y\in M_k(\mathbb ZJ)\), use its copies \(Y_i\) and set
\[
       D=\operatorname{diag}(Y_i),\qquad
       V=(z_i^j I_k)_{0\le i,j<L},\qquad Z=V^*DV .                    \tag{1}
\]
Use the group trace summed on matrix diagonals, the sum of absolute coefficients over all entries, and logarithms omitting exactly the kernel.
Write \(r=\operatorname{rk}_J Y\) for the trace of the initial support.
Then \(Z\in M_{kL}(\mathcal R)\), positive if \(Y\) is positive, and
\[
 \begin{split}
       \|Z\|_{\ell^1}&\le L^3\|Y\|_{\ell^1},\qquad
                  \operatorname{rk}_G Z=Lr,\\
       L\mathcal P_J(Y)&\le\mathcal P_G(Z)
                \le L\mathcal P_J(Y)+Lr\log L .                    \tag{2}
 \end{split}
\]
When \(Y\) is injective the first logarithmic inequality is equality, even for value \(-\infty\).

Fix \(A\).
Consider either of the following classes of \(J\).

* All finite subgroup orders divide \(L\).
* All finite element orders divide \(L\).

Within either class the individual lower-bound question and the uniform question in order and coefficient norm are each equivalent to the corresponding question just on the invariant rings (1), even just on the displayed images \(Z\) as \(J\) and \(Y\) vary.
The equivalences include the existence of explicit bounds and the assertions made separately for every fixed group with group-dependent bounds.
They also preserve a fixed word template on passing to a new fixed template.
In the first class every site function \(R_m\) of [C2669](Yin_C_A2669_v1.md#statement) is rational on all invariant matrices, including with independent coefficient variables.
In the second class all its Taylor coefficients belong to the coefficient ring.
Here the tests with variables allow any unital subring of a commutative rational algebra, as in C2669.

## Argument

### An integral matrix with full logarithm zero

The \((a,b)\) block of \(Z\) is \(\sum_i z_i^{b-a}Y_i\), giving the invariance and norm bound.
Positivity follows from the congruence.
In Fourier coordinates of the abelian direct factor the \(z_i\) are independent Haar variables.
The determinant of \(V\) there is the \(k\)-th power of \(\prod_{i<j}(z_j-z_i)\).
It is nonzero almost surely and the function \(\log|\det V|\) has integral zero, since each difference gives the integrable circle function \(\log|1-z|\) with mean zero by Jensen's formula.
Hence \(V,V^*\) are injective with dense range and logarithm zero.
The integral computes the summed logarithm by finite-dimensional singular values, with the positive parts bounded.
Each copy \(Y_i\) has the original singular law by restriction to the subgroup, so \(D\) has rank \(Lr\) and logarithm \(L\mathcal P_J(Y)\).

### Multiplication on a support

Write \(W=V^*\).
For any bounded square \(X\) of the same size in the matrix von Neumann algebra let \(p\) be its closed range projection.
Then \(WX\) has the same initial support as \(X\), and
\[
                \mathcal P_G(WX)=\mathcal P_G(X)+\mathcal P_G(Wp).    \tag{3}
\]
Indeed write \(X=|X^*|u\) and \(Wp=v|Wp|\) by polar decomposition.
The final projection of \(u\) and the initial projection of \(v\) are \(p\), using injectivity of \(W\).
Thus the nonzero singular law in (3) on the left is that of \(|Wp|\,|X^*|\) on \(p\).
Both factors are injective there.
Extend both by the identity on \(1-p\) and use ordinary logarithmic multiplicativity as in [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
The extensions add only singular values one and the formula allows \(-\infty\).
For \(p=0\) the identity holds as well.

First apply (3) to \(D\), then to \((WD)^*\), using invariance of the omitted logarithm under adjoint.
The second range projection is the initial support of \(D\) because \(W\) is injective.
This proves the rank assertion by polar decomposition and leaves two corrections \(\mathcal P_G(Wp)\), one for each support of \(D\).
Both projections are block diagonal, independent of the torus, and have trace \(Lr\).

### The two volume corrections

Write \(\mathrm t\) for the summed trace.
For either such block diagonal \(p\), we have
\[
                  0\le\mathcal P_G(Wp)
                              \le\tfrac12\mathrm t(p)\log L .        \tag{4}
\]
Assume \(p\ne0\).
The diagonal blocks of \(W^*W\) are \(L I_k\), so \(\mathrm t(pW^*Wp)=L\mathrm t(p)\).
Scalar Jensen applied to the spectral measure on \(p\) gives the upper bound.

For the other direction form the polynomial
\[
                    F(t)_{ji}=t^{(j-i)^2}z_i^{-j}I_k .
\]
On the unit circle this is \(W\) with \(z_i\) rotated to \(z_i t^{2i}\), with rows multiplied by \(t^{j^2}\) and columns by \(t^{i^2}\).
Column phases commute with \(p\) and the rotations preserve the trace and fix \(p\).
Hence \(F(t)p\) has the singular law of \(Wp\) on the circle, whereas \(F(0)\) is diagonal unitary.
For \(\epsilon>0\) the function
\[
       t\longmapsto\tfrac12\mathrm t\log(pF(t)^*F(t)p+\epsilon I)
\]
is subharmonic by the trace calculation in [C468](Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
Indeed the trace agrees with the output-side expression by polar decomposition of the square matrix.
With \(U=\epsilon^{-1/2}F(t)p\), twice the mixed derivative is
\(\mathrm t((I+UU^*)^{-1}U'(I+U^*U)^{-1}(U')^*)\ge0\).
Apply the submean inequality at zero and subtract the constant contribution of \(1-p\) on both sides.
On the input support \(p\) the center value is \(\tfrac12\mathrm t(p)\log(1+\epsilon)\).
Letting \(\epsilon\) decrease to zero gives the lower bound in (4) by monotone convergence after subtracting from a constant.
This also proves finiteness of both corrections.
They vanish for \(p=I\) by the full determinant computation.
Equations (3) and (4) give (2).

### Classes and bounds

In either class \(G\) belongs to the same class as \(J\), since a finite subgroup embeds into \(J\) by [C2669](Yin_C_A2669_v1.md#finite-subgroups-and-the-combined-action).
The site tests follow from that claim.
Thus a bound on the whole class applies in particular to the invariant matrices.
Conversely an individual bound for the images gives finiteness for \(Y\) by (2).
Given lower bounds \(-F(kL,s)\) on the images, use
\[
             \mathcal P_J(Y)\ge
              -L^{-1}\max_{0\le s\le L^3\|Y\|_{\ell^1}} F(kL,s)
              -k\log L ,
\]
taking integer \(s\) and defining unused bounds to be zero.
For group-dependent bounds take the bound for the single group \(G\) constructed from \(J,A\).
Finally, for a word matrix use \(L\) copies of the marking and the fixed list of \(z_i\) in (1), a single word matrix in the new marking.
For generating markings these letters generate \(G\).
In particular no uniformity across unrelated templates is needed to pass a bound for this template back to the original one.

## Current assessment

[Selected decision](#decision-reviewed-support-corrections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:31 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Invariant integral matrices with exact rank scaling, two-sided logarithmic estimates, full rank equality and the separate individual and uniform reductions. |
| argument | [Argument](#argument) | Support projection formula, submean comparison for the volume of each compression, and inheritance of the order tests. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity in matrix algebras including zero determinants. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Subharmonic regularized trace logarithm and its mixed derivative. |
| dependency | [C2669](Yin_C_A2669_v1.md#decision-reviewed-orbit-orders) | Orders of finite subgroups and elements, and the two corresponding formal tests. |
| support | [C2655](Yin_C_A2655_v1.md#decision-reviewed-swap-ring) | Earlier two-factor congruence for a projection and an injective input. |

### Decision reviewed-support-corrections

| Field | Value |
| --- | --- |
| date | 2026-12-31T04:35 |
| status | proved |
| reason | The two support volumes are finite and nonnegative by the polynomial with exponents given by squared differences. The isolated review checked the two applications of multiplicativity, including the case of a divergent logarithm, the norm budget and the template and group quantifiers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Invariant integral matrices with exact rank scaling, two-sided logarithmic estimates, full rank equality and the separate individual and uniform reductions. |
| argument | [Argument](#argument) | Support projection formula, submean comparison for the volume of each compression, and inheritance of the order tests. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary multiplicativity in matrix algebras including zero determinants. |
| dependency | [C468](Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Subharmonic regularized trace logarithm and its mixed derivative. |
| dependency | [C2669](Yin_C_A2669_v1.md#decision-reviewed-orbit-orders) | Orders of finite subgroups and elements, and the two corresponding formal tests. |
| support | [C2655](Yin_C_A2655_v1.md#decision-reviewed-swap-ring) | Earlier two-factor congruence for a projection and an injective input. |
| review | [R2652](../audits/reviews/Yin_R_A2652_v1.md#finding) | Independent review of the entire statement and argument, also checking the comparisons and uses of the three direct inputs. |
