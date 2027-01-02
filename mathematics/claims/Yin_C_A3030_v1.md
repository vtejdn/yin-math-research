---
author: Yin
---

# Uniform absolute precision for negative logarithms with just one moving matrix entry

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I studied on 2 January 2027 UTC how the [one-entry construction of C3024](Yin_C_A3024_v1.md#one-occurrence-without-a-rational-projection) changes a prescribed logarithm.
The contribution of all patterns other than a chosen one cannot simply be discarded.
We integrate the regularized losses of [C3029](Yin_C_A3029_v1.md#one-formula-for-every-subset) over their actual distribution.
This allows the absolute error to be chosen before the magnitude of the loss.

## Statement

### A whole sequence with one error bound

Use regular left convolution, group trace \(\mathrm t\) summed over matrix diagonals and \(\mathcal P(M)=\mathrm t\log|M|\) for an injective square matrix, allowing \(-\infty\).
Write \(b_M(a)=\mathrm t\mathbf1_{(0,a]}(|M|)\).

Use either of the following settings.

1. Allow all torsion orders dividing two.
2. Require torsion-free groups and assume that [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) fails on torsion-free groups.

For each \(\varepsilon>0\) there is one integral square template, with size and absolute coefficient sum bounded independently of the targets, as follows.
Take **any** sequence \(t_e\in[-\infty,0]\), \(e=0,1,\ldots\).
There is a finitely generated group \(J\) in the chosen setting, with \(s,x\) freely generating, and matrices on it
\[
           M_e=M_*-e_a s^e x s^{-e} e_b^*,\qquad (M_*)_{ab}=0        \tag{1}
\]
where \(e_a,e_b\) denote coordinate vectors.
The fixed part uses the same formal coefficients for the whole construction.
There are at most three signed terms per row and per column, counting multiplicity.
All \(M_e\) are injective.

* If \(t_e\) is finite then \(M_e\) is boundedly invertible and \(|\mathcal P(M_e)-t_e|<\varepsilon\).
* If \(t_e=-\infty\) then \(\mathcal P(M_e)=-\infty\) and for \(a_0>0\) and all sufficiently large \(t\)
  \[
                 b_{M_e}(e^{-t})\ge a_0 t^{-1+10^{-10}}.            \tag{2}
  \]
  The constants here can be common to all these indices.

No uniform bound on the inverses, and no word algorithm for this group, is required.

### A list independent of the target sequence

In setting 1, or in setting 2 assuming failure already on a finitely presented torsion-free group, there is also a **single finitely presented** \(J\) with (1) on which the finite values approximate every real in \((-\infty,0]\) within \(\varepsilon\).
All the finite values in this list come from boundedly invertible matrices.
The list also contains an injective example satisfying (2).
This assertion requires no prescribed order of occurrence.

## Argument

### Inputs and their marks

Let \(f\) be the average projection of a group of order two in the first case.
In the second take the fixed contraction with two positive endpoint masses from [C3021](Yin_C_A3021_v1.md#two-endpoint-masses), using the finite presentation version when required.
All its inverse gates are boundedly invertible.
Use \(\theta_0,\theta_1\) and a fixed \(h\) as in [C3029 (5)](Yin_C_A3029_v1.md#filling-an-interval-up-to-bounded-error).

We need one integral template of positive matrices \(Y\) of size \(k\) with the following evaluations.

* There is a sequence of boundedly invertible evaluations with \(\Phi_0(Y)=\mathrm t\log^-Y\) unbounded.
* A further evaluation is injective with the lower tail (2).

Indeed use the Gram of the [matrices of C3024](Yin_C_A3024_v1.md#a-single-entry) for the first block, treating its moving conjugate as one label.
The positive logs are bounded by the fixed template norm, and its negative logs are unbounded by C3024 (2).
For the other block use a fixed injective positive \(B\) satisfying (2) from [C1114](Yin_C_A1114_v1.md#statement) or, in the torsion-free setting, [C1396 with central order one](Yin_C_A1396_v1.md#statement).
On the direct product with a new free group on \(u,v\), use
\[
                  B+(|1-u|^2+|1-v|^2)I .
\]
This is bounded below for the free choice by the regular tree bound in [C1222](Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost).
In the further evaluation use \(u=v=1\), keeping the first block at a fixed boundedly invertible input.
This proves the two assertions on a common finitely generated product, with uniformly recursive presentations for the indicated list in the cases requiring finite presentation.
Indeed in those cases the first block uses a fixed finitely presented group and a computable sequence of marked words by C3024, and the second can also use a fixed finite presentation.
None of this requires deciding the logarithms.

Use a direct sum of \(h\) copies of the integral matrix in [C3029 (4)](Yin_C_A3029_v1.md#integer-realization) with the same \(Y\) and separately chosen sets \(I_j\), \(1\le j\le h\).
The auxiliary groups can be separate direct factors.
In setting 1, wreath products used here have torsion of order dividing two because the shift has infinite order and all torsion in the restricted base has this property.
All other group operations in C3029 retain the required torsion restriction as well.

Use the [pair construction of C3024](Yin_C_A3024_v1.md#choosing-one-label-and-keeping-every-evaluation-invertible) on a list of these markings.
At index \(e\) recover the complete marking by fixed words in \(y=s^e x s^{-e}\) and a fixed second label, using its construction from [C3020](Yin_C_A3020_v1.md#putting-the-table-on-conjugates).
The cyclic retractions on the pair groups allow the indicated free amalgams.
The group contains all assigned marked copies with their regular spectral laws, \(s,x\) freely generate, and the stable letter \(d_0\) fixes \(s\) and inverts \(x\).
Thus \(y^{-1}=d_0 y d_0^{-1}\).
These choices work for every list, so it suffices to specify the entries of the list after obtaining uniform estimates for one marking.

Apply the multiplication equations of [C3017](Yin_C_A3017_v1.md#common-operations) as in C3024, obtaining a square \(H(y)=A+yB_1\) with \(B_1\) an ordinary integer matrix and \(A\) fixed.
Use
\[
                 T(y)=H(y)^*H(y)=T_0+\sum_{i=1}^{m} A_i y B_i'       \tag{3}
\]
with fixed columns and rows, using \(d_0\) in the adjoint terms.
Here \(T_0=A^*A+B_1^*B_1\), and we can take \(m\ge1\).
Let \(D\) denote the size of \(T\).
The fixed word substitutions followed by this linearization preserve injectivity and bounded invertibility at the respective inputs.
The auxiliary pivots are signed unitaries and all elimination bounds are uniform by the fixed words.
Therefore, as in the trace comparison for C3029 (4),
\[
      \Phi_v(T(y))
          =2\sum_{j=1}^h\sum_{l\in I_j}a_l(Y,\sqrt v)+O(1)
                                  \qquad(0\le v\le1).                \tag{4}
\]
In fact the squared norm form with \(v\) times the squared input norm is comparable on the two systems after the bounded change of variables, and identity summands add zero.
The implicit bound and the bound on \(\|T\|\) are independent of every marking.

### The error from mixed terms

Introduce a direct factor with \(r\ge m\) separate copies of the group of \(f\) and an infinite cyclic generator \(w\) rotating those copies.
Put
\[
      q=f_0\prod_{i=1}^{r-1}(1-f_i),\qquad V_i=w^i q\quad(1\le i\le m),
            \qquad D_q=I-q^2 .
\]
This group is finitely generated with the required torsion restriction.
For \(i\ne l\), [C3024 (6)](Yin_C_A3024_v1.md#one-occurrence-without-a-rational-projection) gives
\[
          |\langle V_i^*V_l\xi,\eta\rangle|
                      \le\|D_q^{1/2}\xi\|\|D_q^{1/2}\eta\| .
\]
The two distinct rotations still correspond to disjoint single-success patterns since \(0<|i-l|<r\).
We can increase \(r\) without changing \(m\).

Take an integer \(K\ge1\) above the uniform bound on \(\|T\|\).
Consider
\[
 \begin{split}
        S_0&=K D_q I_D + q^2 T(y),\\
        S&=K D_q I_D + q^2 T_0+
                       \Big(\sum_i A_i V_i^*\Big)y\Big(\sum_l V_l B_l'\Big).
 \end{split}                                                         \tag{5}
\]
Only one multiplication by \(y\) occurs in \(S\).
With \(C_0\) bounding \(\sum_{i\ne l}\|A_i\|\|B_l'\|\) uniformly, the difference satisfies
\[
        |\langle(S-S_0)\xi,\eta\rangle|
             \le C_0\|D_q^{1/2}\xi\|\|D_q^{1/2}\eta\|
             \le(C_0/K)\|S_0^{1/2}\xi\|\|S_0^{1/2}\eta\|.
\]
This uses commutation with the original factor and unitarity of \(y\).
The commuting formula in (5) makes \(S_0\) injective, boundedly invertible when \(T\) is.
The form on the dense range of \(S_0^{1/2}\) thus gives a factorization
\[
               S=S_0^{1/2}(I+E)S_0^{1/2},\qquad \|E\|\le C_0/K .
\]
The bounded extension commutes with the right translations by uniqueness, so lies in the matrix algebra.
For \(K>2C_0\) the middle factor has singular values in \([1-C_0/K,1+C_0/K]\).
Hence \(S\) has the same injectivity and bounded inverse implications.
By [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), including the case of logarithm \(-\infty\),
\[
                   \mathcal P(S)=\mathcal P(S_0)+O(2 D C_0/K),       \tag{6}
\]
where the displayed error is itself a bound.

### The distribution in the main term

Let \(\mu_r\) be the spectral probability law of \(q\).
Then
\[
           \mu_r(\{1\})=\theta_1\theta_0^{r-1}>0,\qquad
           \int z^2\,d\mu_r(z)=\tau(f^2)\tau((1-f)^2)^{r-1}
                           \longrightarrow0 .
\]
Here \(\tau\) denotes the scalar trace, and \(\tau((1-f)^2)\le1-\theta_1<1\).
Let \(\sigma_r\) be the image under \(z\mapsto\sqrt{1-z^2}\) of the restriction of \(\mu_r\) to \(z>1/2\), without normalization.
In particular its mass tends to zero and it has positive mass at zero for every \(r\).

For a spectral value \(t\) of \(T\), the logarithm in \(S_0\) after subtraction of \(\log K\) is
\[
                       \log(1-z^2+z^2 t/K).
\]
On \(z\le1/2\) it is between \(-2z^2\) and zero.
On \(z>1/2\), the argument is between \((1-z^2+t)/(4K)\) and \(\min(1,1-z^2+t)\).
The logarithm therefore differs from \(-\log^-(1-z^2+t)\) by at most \(\log(4K)\) in absolute value.
Using the product trace and (4) gives
\[
 \begin{split}
        \mathcal P(S_0)&=D\log K
                 -2\sum_{j=1}^h\sum_{l\in I_j} b_l + O(\eta_r),\\
        b_l&=\int a_l(Y,u)\,d\sigma_r(u),\\
        \eta_r&=2D\int z^2\,d\mu_r(z)
           +(D\log(4K)+C_1)\sigma_r([0,1]),                         \tag{7}
 \end{split}
\]
where \(C_1\) bounds the error in (4) and \(\eta_r\) itself bounds the error here.
These estimates apply as two inequalities, including when both logarithms under comparison are \(-\infty\).
First choose \(K\) so the error bound in (6) is less than \(\varepsilon/3\), then choose \(r\) so \(\eta_r<\varepsilon/3\).
Neither choice depends on the targets.

### One integral entry and the choices of subsets

Use auxiliary equations for (5) with separate input \(z_0\) and output \(w_0\) at the multiplication by \(y\), leaving the equation \(w_0-yz_0=0\) unchanged.
As in [C3024](Yin_C_A3024_v1.md#one-occurrence-without-a-rational-projection), all other operations use fixed columns and rows, products, sums and the fixed expressions for the copies of \(f\).
The auxiliary pivots for elementary operations are units.
For inversions in the fixed expressions, the pivot contributions are the same in every marking.
Indeed only those subexpressions are inverted in the equations, and their regular laws in the added direct factor are fixed.
Their full logarithms are finite by bounded invertibility.
Clearing denominators in the other rows adds a fixed logarithm, and the sparse copy and sum equations with separate variables add zero by [C3017](Yin_C_A3017_v1.md#common-operations).
Even when further copies of \(w_0\) are used, a separate copy tree keeps the moving row unchanged and \(z_0\) may have its own defining equation.
Thus the changing entry is isolated with sign minus as in (1), and injectivity and bounded invertibility pass through these operations.
The total logarithm is \(\mathcal P(S)\) plus a fixed finite constant, by the same multiplicativity as in (6).

Consequently there is a constant \(C_*\) independent of all markings such that for finite sums
\[
             \left|\mathcal P(M_e)-C_*+
                       2\sum_{j=1}^h\sum_{l\in I_j} b_l\right|
                                          <2\varepsilon/3 .          \tag{8}
\]
We may take \(C_*\ge0\) by including sufficiently many fixed scalar blocks \(2\), which also satisfy the sparsity bound.
For infinite sums the logarithm is \(-\infty\).

Given \(t_e\) finite, choose a boundedly invertible evaluation of \(Y\) with
\[
         2h\theta_0^2\sigma_r(\{0\})\,\Phi_0(Y)>C_*-t_e.
\]
This is possible since \(\sigma_r(\{0\})>0\), however small.
The integral of \(\Phi_u(Y)\) is finite for this choice.
By [C3029 (5)](Yin_C_A3029_v1.md#filling-an-interval-up-to-bounded-error), choose the \(h\) subsets so the doubled sum in (8) equals \(C_*-t_e\).
Even finite subsets suffice within a further error strictly less than \(\varepsilon/3\), by summability.
This proves the finite assertion.
The choices of indices and sets need not be computable.

For \(t_e=-\infty\), take the further evaluation of \(Y\) and \(I_1=\{0\}\), with the other subsets empty.
The mass at zero in \(\sigma_r\) and the two exact end zeros in C3029 give \(b_0=\infty\).
For (2), on the event \(s_{-1}=s_0=0\) in (7) of C3029, site zero is isolated even without rounding.
Since \(0\in I_1\), its two boundary conditions vanish simultaneously on the vectors
\[
                          (a,y'a,z'a,y'z'a)
\]
where \(y',z'\) denote the commuting boundary letters in that marking.
This subspace is isometric to the input after division by two, and the action there is \(Y\).
The expected diagonal trace therefore contains \(\theta_0^2\) times the small spectral measure of \(Y\).
The integral linearization and the change to \(H(y)\) preserve the lower count up to a constant dilation of its threshold, by [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) applied to the graph of the solved coordinates.
The Gram squares the threshold.
On the one-eigenspace of \(q\), of trace \(\theta_1\theta_0^{r-1}\), \(S=T\), by the first mixed term estimate after (5).
Thus the lower count retains this further fixed fraction.
The final auxiliary equations and row multipliers again cost just a fixed threshold factor by the graph lift.
Since a fixed multiple of \(e^{-2t}\) is at most \(e^{-t}\) for all large \(t\), (2) follows.

### The finite presentation assertion

For this choice of hypotheses use one list of **all** the boundedly invertible input indices paired with all \(h\)-tuples of finite subsets, and include the further input with the prescription just given for (2).
It is a computable list of markings with uniformly recursive presentations.
For a finite subset the commutator group has the explicit integer coordinate law of C248 v2.
In each restricted wreath product with \(\mathbb Z\), enumerate the lamp relations and commutation between distinct shifts of lamp generators.
Finite products and the finite cyclic permutation of factors by the infinite cyclic generator use the corresponding generator and action relations.
These procedures are uniform, and the pair construction is recursively presented as in [C3024](Yin_C_A3024_v1.md#choosing-one-label-and-keeping-every-evaluation-invertible).
Hence [Chiodo, Theorem 2.2, p. 3](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) at the scope used in C3024 supplies a finitely presented overgroup preserving the torsion orders.
The regular laws, inverse bounds and all word identities persist by the copies on right cosets.
Finite subsets already give the claimed precision by (8).
This argument uses existence of a suitable index for each target, with no algorithm to find one on that list.

## Current assessment

[Selected decision](#decision-reviewed-one-entry-precision)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T05:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All nonpositive targets to arbitrary fixed absolute precision on one varying entry, with bounded inverses at the finite targets, an injective infinite loss with the stated tail, and the separate finite presentation assertion. |
| argument | [Argument](#argument) | A small total mass in the distribution of regularizations while retaining an atom at zero, a relative bound for the mixed terms, and a fixed additive cost in the sparse realization. Selection of finite subsets and the count at the infinite input. |
| dependency | [C3029](Yin_C_A3029_v1.md#statement) | Integrated formula for a sum of selected losses with uniform error and the full interval of sums. |
| dependency | [C3024](Yin_C_A3024_v1.md#decision-reviewed-invertible-orbit) | Unbounded invertible inputs, marked pair construction, mixed term inequality, sparse equations and presentation control. |
| dependency | [C3021](Yin_C_A3021_v1.md#decision-reviewed-bounded-gates) | Positive endpoint masses with bounded rational gates. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective input with the required tail and exponent two torsion. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective tail in the torsion-free case including the finite presentation option. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Free tree lower bound for the two added differences. |
| dependency | [C3020](Yin_C_A3020_v1.md#decision-reviewed-value-range) | The assigned copies on a common sequence of conjugates. |
| dependency | [C3017](Yin_C_A3017_v1.md#decision-reviewed-moving-term) | Multiplication equations, integer costs, sparse operations and thresholds. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity including infinite loss and zero logarithms of block shears. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Graph subspaces at the given threshold. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Integer coordinate law for the auxiliary commutator groups. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2 with preservation of torsion orders, as used in C3024. |

### Decision reviewed-one-entry-precision

| Field | Value |
| --- | --- |
| date | 2027-01-02T05:50 |
| status | proved |
| reason | R3024 verifies the order of the uniform choices, including the small total mass and the positive atom at zero, and the independence of all auxiliary costs from the assigned logarithms. The infinite targets keep a common spectral lower bound and finite presentation is used at the separate list scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All nonpositive targets to arbitrary fixed absolute precision on one varying entry, with bounded inverses at the finite targets, an injective infinite loss with the stated tail, and the separate finite presentation assertion. |
| argument | [Argument](#argument) | A small total mass in the distribution of regularizations while retaining an atom at zero, a relative bound for the mixed terms, and a fixed additive cost in the sparse realization. Selection of finite subsets and the count at the infinite input. |
| dependency | [C3029](Yin_C_A3029_v1.md#decision-reviewed-weighted-intervals) | Integrated formula for a sum of selected losses with uniform error and the full interval of sums. |
| dependency | [C3024](Yin_C_A3024_v1.md#decision-reviewed-invertible-orbit) | Unbounded invertible inputs, marked pair construction, mixed term inequality, sparse equations and presentation control. |
| dependency | [C3021](Yin_C_A3021_v1.md#decision-reviewed-bounded-gates) | Positive endpoint masses with bounded rational gates. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective input with the required tail and exponent two torsion. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective tail in the torsion-free case including the finite presentation option. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Free tree lower bound for the two added differences. |
| dependency | [C3020](Yin_C_A3020_v1.md#decision-reviewed-value-range) | The assigned copies on a common sequence of conjugates. |
| dependency | [C3017](Yin_C_A3017_v1.md#decision-reviewed-moving-term) | Multiplication equations, integer costs, sparse operations and thresholds. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity including infinite loss and zero logarithms of block shears. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Graph subspaces at the given threshold. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Integer coordinate law for the auxiliary commutator groups. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2 with preservation of torsion orders, as used in C3024. |
| review | [R3024](../audits/reviews/Yin_R_A3024_v1.md#finding) | Independent review of the entire statement and argument, with confirmation of the uniform errors, finite presentation and tail estimates. |
