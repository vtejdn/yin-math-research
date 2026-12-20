---
author: Yin
---

# A flag formula for every truncated nullity of a free perturbation

The free angular and Brownian perturbations have different laws.
Their initial orders are identical and can be evaluated without adjoining either family.
Only the ranks of compressions of the original pencil by complex subspaces are needed.
The same formula gives the least possible truncated nullities among all perturbations of the marked tuple.

## Statement

### Flags in the input

Fix matrices \(A_i\in M_{m,n}(\mathbb C)\), \(0\le i\le d\), and any unitaries \(v_i\) in a von Neumann algebra \((\mathcal M,\tau)\) with a faithful normal tracial state.
Put
\[
           B=A_0\otimes I+\sum_{i=1}^d A_i\otimes v_i.
\]
Let \(L(z)\) be the pencil with \(v_i\) replaced by \(U_i(z)v_i\), using either analytic family of [C887](Yin_C_A0887_v1.md#statement).
For \(l\ge1\) write \(b_l\) for the kernel dimension of multiplication by \(L(z)\) modulo \(z^l\) with the summed matrix trace, \(b_0=0\) and \(d_l=b_l-b_{l-1}\).
For a subspace \(p\subseteq\mathbb C^n\) we also denote its projection by \(p\), and put
\[
             F(p)=\sum_{i=0}^d A_i p\mathbb C^n\subseteq\mathbb C^m,\qquad
             \beta=\max_p(\dim p-\dim F(p)),\qquad R=n-\beta.
\]
Use \(F(p)\) also for the projection onto that space.
For \(p\subseteq q\subseteq\mathbb C^n\) define
\[
       c(p,q)=\dim q-\dim F(p)
                   -\operatorname{rk}_{\mathcal M}
                        \big((I-F(p)) B(q-p)\big).                  \tag{1}
\]
Then
\[
        b_l=\max_{0=p_{-1}\subseteq p_0\subseteq\cdots\subseteq p_{l-1}}
                           \sum_{j=0}^{l-1} c(p_{j-1},p_j).          \tag{2}
\]
The right hand side is a lower bound for the truncated nullity with \(v_i\) replaced by **any** series \(v_i+\sum_{j\ge1}z^j w_{ij}\), with bounded coefficients in any common unital normal trace-preserving extension.
No relations on those coefficients or convergence of the series are needed.
Free additive semicircular increments \(v_i+z s_i\), with the \(s_i\) free also from the initial algebra, attain the bound as well.

### The order and its first step

The numbers \(\beta,R\) are the nullity and rank at a free Haar tuple.
In the notation of [C888](Yin_C_A0888_v1.md#a-finite-order-calculation), the order of the logarithm satisfies
\[
 \begin{split}
      d_l&=\beta\quad(l>R),\qquad
          J=b_R-R\beta=\sup_{l\ge0}(b_l-l\beta),\\
      \nu(B)-\beta&\le J\le\min\{R,\ R(\nu(B)-\beta)\}.              \tag{3}
 \end{split}
\]
If \(R=0\) the pencil is zero and \(J=0\).
The stabilization index is sharp for every \(R\ge1\).
In particular this improves the order calculation in (1) of C888.
The singular tail exponent and the order used there for the **constant term** are separate questions.

Let \(P=\pi_{\ker B}\), \(Q=\pi_{\ker B^*}\).
Then
\[
             d_2=\max_{p\subseteq\mathbb C^n}
                   \big\{\mathrm t(P\wedge p)-
                                   \operatorname{rk}(Q F(p))\big\}. \tag{4}
\]
Thus \(J=\nu(B)-\beta\) exactly when every test in braces is at most \(\beta\).
For \(R>0\), if all proper input subspaces satisfy \(\mathrm t(P\wedge p)\le\beta\), there is no further excess after the first step.

## Argument

### An order-by-order commutator

In the common tracial Hilbert space there are bounded operator coefficients forming formal series \(D_i(z)\) with
\[
          [U_j(z)v_j,D_i(z)]=\delta_{ij}z P_\Omega .                \tag{5}
\]
This assertion needs a compatible Taylor calculation, since bounded duals at individual parameters alone would not give (5).

For the Brownian model take the approximants of [C887](Yin_C_A0887_v1.md#correcting-the-vacuum-commutator).
At the level of one factor their duals multiplied by \(z\) are
\[
                       (i e^{-z^2/2})^{-1}\mathcal T_N^{-1}(D_0).
\]
They are holomorphic and uniformly bounded in norm in a common disk about zero.
Indeed the two subproducts are polynomials, right multiplication is complex linear, and the inverses are given by uniformly convergent Neumann series on a sufficiently small disk.
Thus their Taylor coefficients are bounded at each order by Cauchy's estimate.
Take simultaneous weak operator cluster limits of the coefficients, using compactness of the product of those bounded balls in their weak operator topologies.
For each fixed order the commutator identity has only finitely many terms.
The corresponding coefficients of \(U_N\) converge in norm to those of \(U\) by local uniform convergence.
Passing to the limit proves (5) within this factor before multiplication by the initial mark.
For the angular model \(zD(z)\) in [the angular construction](Yin_C_A0887_v1.md#angular-variables-and-the-initial-marks) is already bounded holomorphic at zero.

Extend each coefficient by acting on the terminal factor as in [C885](Yin_C_A0885_v1.md#extending-through-a-free-product), and compose on the right with right multiplication by \(v_i^*\).
The terminal decomposition applies coefficient by coefficient, since on nonempty prefixes ending in another factor the commutator is zero and on the empty prefix it is the original one.
On the constant vacuum term \(P_\Omega v_i\rho(v_i^*)=P_\Omega\).
This gives (5) on the common space.
For the additive perturbation use instead the constant terminal right creation dual of each \(s_i\) without the right correction.
It commutes with the initial algebra, and gives (5) for \(v_j+z s_j\) by [C883](Yin_C_A0883_v1.md#free-inputs-and-the-converse-test).

### The least coefficient projection carrying a jet kernel

On the \(l\) copies indexed \(0,\ldots,l-1\) let \(Z\) be the forward nilpotent shift with \(Z e_j=e_{j+1}\) and \(Z e_{l-1}=0\).
In this paragraph tensor products with identities on the tracial Hilbert space or on finite coordinate spaces are understood.
Let \(T=L(Z)\) be the truncated multiplication matrix, \(K=\pi_{\ker T}\), and
\[
                       e=s(({\rm id}\otimes\tau)(K))
\]
where the trace now includes the fresh factors.
This is the least scalar projection on \(\mathbb C^l\otimes\mathbb C^n\) carrying \(K\), by [C883](Yin_C_A0883_v1.md#dimension-difference).
Its range is invariant under \(Z\otimes I_n\).
Indeed the shift takes the kernel into the kernel, so \((I-e)(Z\otimes I_n)K=0\).
The scalar kernel projection of \((I-e)(Z\otimes I_n)\) must therefore contain \(e\).

For every scalar projection \(f\) with such shift-invariant range define
\[
     H_f=\big[(I_l\otimes B)f,\ (Z\otimes A_1)f,\ldots,(Z\otimes A_d)f\big].
\]
The range of \(T f\) is contained in the closed range of \(H_f\), for **any** perturbation as in the statement.
Indeed each nonconstant term acts through \((Z\otimes A_i)(Z^{j-1}\otimes I_n) f\) on the scalar legs, with an additional operator on the tracial leg.
Shift invariance puts the intermediate scalar vectors in \(f\).
It follows by restriction that
\[
                       \nu(T)\ge\dim f-\operatorname{rk} H_f .      \tag{6}
\]
Here the right side is computed in the original algebra and is unchanged by the inclusion.

We claim equality at \(e\) for the three chosen free perturbations.
Let \(C=\pi_{\ker (T e)^*}\) and use the truncated series \(D_i(Z)\) diagonally on the input and output coordinates.
On the input it carries \(e\) into itself by shift invariance.
Consequently
\[
          C\big(T D_i(Z)-D_i(Z)T\big)K
                    = C(Z\otimes A_i\otimes P_\Omega)K =0 .        \tag{7}
\]
In fact the first product factors through \(C T e=0\) and the other through \(T K=0\).
The displayed coefficient is exactly (5) truncated modulo \(z^l\).

Compress (7) to the vacuum on the two outside tracial legs.
It gives \(E(C)(Z\otimes A_i) E(K)=0\), writing \(E\) for entrywise scalar trace.
As in [the two-kernel calculation of C883](Yin_C_A0883_v1.md#tracial-contractions-of-the-two-kernels), taking supports yields \(C(Z\otimes A_i)e=0\).
This kills the ranges of all the nonconstant terms of \(T e\), again by shift invariance.
Since \(C T e=0\) it kills \((I_l\otimes B)e\) too.
Thus the two closed ranges for \(T e\) and \(H_e\) are equal, and \(K\le e\) proves equality in (6).
Every maximizing shift-invariant \(f\) in (6) must carry \(K\) by dimension equality after restriction, hence contains \(e\).

### Rotation and the flags

For \(|\zeta|=1\) the diagonal unitary with entries \(\zeta^j\) in the shift coordinates conjugates \(Z\) to \(\zeta Z\).
Its action on \(f\) preserves the class of shift-invariant subspaces and the right side of (6), since the individual nonconstant blocks only acquire a phase after rotation of input and output.
Thus it preserves the least maximizer \(e\).
This forces \(e\) to be diagonal in the levels.
Its blocks are projections \(p_j\), necessarily increasing by shift invariance.

For a diagonal flag the range of \(H_f\) splits orthogonally by output level.
At level \(j\) it is the closed span of \(B p_j\) and \(A_i p_{j-1}\) for \(i>0\).
It already contains \(A_0 p_{j-1}\), since \(B p_{j-1}\) is among the images and the other summands \(A_i p_{j-1} v_i\) use the marked ranges.
Therefore this span is generated by \(F(p_{j-1})\) and \(B(p_j-p_{j-1})\).
Its dimension equals the dimension of \(F(p_{j-1})\) plus the rank after projecting the latter term onto the orthogonal complement.
Subtract from the input dimension and sum over levels.
This proves (2), its attainment and its universality.

### Bounding the number of strict steps

The free value \(\beta\) is [C883](Yin_C_A0883_v1.md#a-projection-in-the-coefficient-algebra) at scalar coefficients.
The increments are nonincreasing by [C886](Yin_C_A0886_v1.md#a-finite-construction), since each \(p_j\) in the **column division** there maps injectively to the preceding kernel.
These column projections are different from the scalar flag projections here.
The constant flag at a maximizer of \(\dim p-\dim F(p)\) gives \(b_l\ge l\beta\), since \(c(0,p)\ge\dim p-\dim F(p)\).
Hence \(d_l\ge\beta\) for all \(l\) by monotonicity.

Suppose \(d_l>\beta\) and take a maximizing flag of length \(l\).
No two consecutive spaces, including the initial zero and \(p_0\), can agree.
Deleting a repeated step loses only \(c(p,p)\le\beta\), which would contradict \(b_l>b_{l-1}+\beta\).
Deleting the first step can only increase the next contribution at its fixed endpoint, since the range in the definition of \(H_f\) is then generated by \(B p_1\) alone.
Thus \(c(0,p_0)>\beta\), also for \(l=1\).
In particular \(\dim p_0\ge\beta+1\), and all subsequent steps are strict.
This forces \(l\le n-\beta=R\).

We obtain stabilization and the upper bound \(R(\nu(B)-\beta)\) in (3).
Also \(c(p,q)\le\dim q-\dim p+\beta\), while \(c(0,q)\le\dim q\).
Telescoping over any nonempty flag gives \(b_l-l\beta\le R\).
The lower bound follows from \(b_1=\nu(B)\).
For sharpness take the square pencil of size \(R\) with \(x-I\) on the diagonal and \(I\) immediately above it, at \(v=I\).
Its free rank is \(R\), since the diagonal blocks are injective for a Haar unitary.
In a jet kernel the first input determines all the others by successive multiplication by \(-(U(z)-I)\), and must be killed by the \(R\)-th power of \(U(z)-I\) modulo \(z^l\).
Its leading coefficient at degree \(R\) is injective since the first coefficient is \(i\) times a diffuse semicircular or uniform variable.
Thus \(b_l=\min(l,R)\), proving sharpness.

### The first step

At fixed \(p_0=p\) the last projection of a two-step flag may be taken to be \(I_n\).
Indeed the gain in input dimension dominates the rank increase from adding the corresponding columns to the last output.
The first contribution is \(\dim p-\operatorname{rk}(B p)=\mathrm t(P\wedge p)\).
The last is \(n-\operatorname{rk}[B,F(p)]=\nu(B)-\operatorname{rk}(Q F(p))\).
Use projection onto the orthogonal complement of the closed range of \(B\) for the last rank difference.
This proves (4).
All increments beyond the first contribute zero excess exactly when \(d_2=\beta\) by monotonicity.
At \(p=I_n\) the test in (4) equals \(n-\dim F(I_n)\le\beta\), since this coefficient space contains the whole image of \(B\).
This proves the final sufficient condition.

## Current assessment

[Selected decision](#decision-reviewed-flag-formula)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:06 |
| status | open |
| reason | Check the exact flag formula including higher terms of the two analytic paths and the minimal stabilization bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All affine pencils, arbitrary initial unitaries, three minimizing perturbations, general competitors, the sharp order bound and the first-step criterion. |
| argument | [Argument](#argument) | Coefficientwise duals, nilpotent shift, two kernel projections, rotation of the least maximizer, deletion of repeated steps and triangular sharpness example. |
| dependency | [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Entire models and uniformly analytic corrected duals for the finite product approximants after multiplication by the parameter. |
| dependency | [C885](Yin_C_A0885_v1.md#extending-through-a-free-product) | Terminal extension and right correction by the fixed mark. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Vacuum support test, free ranks and semicircular dual. |
| dependency | [C886](Yin_C_A0886_v1.md#a-finite-construction) | Kernel dimension recurrence and monotonicity of the increments. |
| dependency | [C888](Yin_C_A0888_v1.md#a-finite-order-calculation) | Interpretation of J for the two analytic paths only. |

### Decision reviewed-flag-formula

| Field | Value |
| --- | --- |
| date | 2026-12-20T07:09 |
| status | proved |
| reason | The formal dual kills the shifted coefficient ranges on the least scalar projection containing the kernel. Rotation of that least maximizer yields a nested flag. Deleting the first or a repeated step bounds the number of strict excesses by the free rank and the triangular example attains it. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All affine pencils, arbitrary initial unitaries, three minimizing perturbations, general competitors, the sharp order bound and the first-step criterion. |
| argument | [Argument](#argument) | Coefficientwise duals, nilpotent shift, two kernel projections, rotation of the least maximizer, deletion of repeated steps and triangular sharpness example. |
| dependency | [C887](Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) | Entire models and uniformly analytic corrected duals for the finite product approximants after multiplication by the parameter. |
| dependency | [C885](Yin_C_A0885_v1.md#extending-through-a-free-product) | Terminal extension and right correction by the fixed mark. |
| dependency | [C883](Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Vacuum support test, free ranks and semicircular dual. |
| dependency | [C886](Yin_C_A0886_v1.md#a-finite-construction) | Kernel dimension recurrence and monotonicity of the increments. |
| dependency | [C888](Yin_C_A0888_v1.md#a-finite-order-calculation) | Interpretation of J for the two analytic paths only. |
| review | [R846](../audits/reviews/Yin_R_A0846_v1.md#finding) | Independent check of all orders, the general competing series, commuting shift calculation, both analytic paths, sharpness and the first-step criterion. |
