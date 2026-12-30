---
author: Yin
---

# Separating the logarithmic cost of an auxiliary group from the original input

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) for Yin.
A delegated strategy researcher proposed stacking copies of a row of observations and testing small output on subspaces over the original group.
Here the stack is allowed to have a kernel.
One can remove its entire kernel before measuring the cost of the input, without paying for the norm of the remaining auxiliary coordinates.
There is also a comparison at every logarithmic depth without a mean condition on the observations.

## Statement

Let \(G,K\) be subgroups of a discrete group \(L\) with \(H=G\cap K\).
Use the group von Neumann algebras \(M_G,M_K,M_L,M_H\), regular left convolution, trace \(\mathrm t\) summed over matrix diagonals and subgroup expectations \(E\) given by Fourier restriction.
Use the affiliated algebras with sums and products taken with closure.
For an operator matrix \(T\), put
\[
 b_T(t)=\mathrm t\mathbf1_{(0,t]}(|T|),\qquad
 J_h(T)=\int_0^h b_T(e^{-s})\,ds\quad(0<h\le\infty).
\]
Thus \(J_h\) counts only negative logarithms of positive singular values, clipped at \(h\).
Write \(\mathcal P\) for the corresponding integral of the logarithm with zero omitted.
All operator norms below are the usual ones, and \(\|T\|_2^2=\mathrm t(T^*T)\).

Let \(Q\in M_{m,b}(M_K)\) and put
\[
      W=E_H(Q^*Q),\qquad U=s(W)=\mathbf1_{(0,\infty)}(W).
\]
Use any \(b\)-by-\(k\) matrix \(F\) over \(M_G\) and define
\[
       Y=UF,\qquad
       Z=\big(E_G((QF)^*QF)\big)^{1/2}.
\]
The following comparisons concern the root of the mean square.
They do not estimate the small singular values of \(QF\) on arbitrary subspaces over \(L\).

### Comparison on the original group

The kernels of \(Z,Y\) agree and, for \(h>0\) including infinity,
\[
 \begin{split}
 J_h(Y)&\le J_h(Z)+ k\log\max(1,\|Q\|),\\
 J_h(Z)&\le J_h(Y)+\tfrac12 J_{2h}(W),\\
 b_Z(t v)&\le b_Y(v)+ b_W(t^2)\qquad(t,v>0).
 \end{split}                                                          \tag{1}
\]
If \(Y^*Y\ge I_k\), in the last line one can use \(v=1\) and omit \(b_Y(v)\).
In particular this applies when \(k\) rows of \(F\) give the whole \(I_k\) and \(U\) acts as the identity on those \(k\) coordinates.

More generally, let \(F\) be affiliated over \(G\) and \(P\) a projection over \(G\) of trace \(\beta\).
Assume just that \(UFP\) is bounded below by one on \(P\), meaning \(|UFP|\ge P\).
If
\[
                          \|QFP\|_2^2\le s^2\beta,\qquad s>0,           \tag{2}
\]
then \(\beta\le2 b_W(2s^2)\).
No upper bound on the auxiliary solutions is imposed.

### Passing to one integral matrix

Assume \(Q\) is a bounded evaluation of a rational matrix expression over \(\mathbb Q K\) using actual affiliated inverses.
Take
\[
         n=b+1,\qquad J=*_{H,\,1\le i\le n}K_i
\]
with each copy identical on \(H\).
Assume integer ranks for all finite matrices over \(\mathbb Q J\).
Let \(C\) be the vertical stack of the \(n\) copies of \(Q\).
Then
\[
                        \pi_{\ker C}=I-U .                            \tag{3}
\]
In particular \(U\) has a rational expression over \(\mathbb Q J\) of bounded formula size.
There exist an integer \(d\ge1\) and a positive integral Gram matrix \(B\) on \(J\), depending on the observations alone, such that
\[
 \begin{split}
      b_W(t)&\le2b_B(2nd^2t)\qquad(t>0),\\
       J_h(W)&\le J_h(B)+b\log(nd^2)+\delta_h\,\mathrm t(U),\\
 \text{in (2)}\qquad \beta&\le2 b_B(2nd^2s^2).
 \end{split}                                                          \tag{4}
\]
Here \(\delta_h=h e^{-h}\) for \(0<h\le1\), \(\delta_h=e^{-1}\) for \(1<h<\infty\), and \(\delta_\infty=0\).
If \(U=I_b\), \(B\) is injective.
The general statement omits its zero singular values.
The formula size for \(U\), the order and total absolute coefficient sum of \(B\), and \(d\) are bounded in terms of the rational formula for \(Q\), including its rational scalars, independently of the groups and substitutions.
In particular under the determinant sign on integral matrices over \(J\), \(J_\infty(W)\) is uniformly bounded in this setting.

### Locally indicable auxiliary groups

For \(K\) locally indicable the integer rank assumption on \(J\) holds.
The support \(U\) can be computed instead by the finite rule of C1596 with a regular expression **over \(H\)**.
By C1597 there is a computable bound \(J_\infty(W)\le C_Q\), independent of \(H\) and of the realization.
If \(F\) also has a fixed rational formula over \(\mathbb Q G\) using actual inverses and bounded final output, then for a positive integral matrix \(B_G\) on the original group,
\[
                      J_h(Z)\le \tfrac12 J_{2h}(B_G)+C_{Q,F}.         \tag{5}
\]
The size, absolute coefficient sum and constant are bounded in terms of the formulas alone.
Moreover \(\dim\ker B_G=\dim\ker Z\).
This assertion requires no rank or determinant hypothesis on \(G\).
In particular the auxiliary contribution cannot by itself yield individual or bounded-complexity divergence on the original input spaces.

## Argument

### Products and clipping

Fourier restriction gives \(E_G(Q^*Q)=W\), even in the presence of relations between \(G\) and \(K\) in \(L\).
Thus \(Z^2=F^*WF=Y^*W Y\) and \(\ker Z=\ker Y\) by the definition of \(U\).
Also \(Q(I-U)=0\), by taking the trace of the squared norm.

We recall two elementary comparisons.
If \(A\) is bounded below by \(c\) strictly in norm on all nonzero vectors of a subspace, that subspace intersects the spectral subspace \(|A|\le c\) trivially.
Dimensions are trace dimensions of closed invariant subspaces, using the polar decomposition of a restricted projection or map.
Consequently multiplication by contractions can only decrease singular dimensions above each threshold, by intersecting with the smaller spectral subspace or taking adjoints.
A perturbation of rank at most \(r\) changes the dimensions through any threshold, **including** zero, by at most \(r\), by intersecting with its kernel and applying the same argument in both directions.
These statements also follow by the argument of [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).

On the spectral space \(0<|Y|\le v\) the norm of \(W^{1/2}Y\) is at most \(\|Q\|v\).
Kernel equality proves the first inequality of (1) by integration, using \(\max(1,\|Q\|)\) in place of the norm if necessary.
On \(0<Z\le tv\) restrict further to the spectral space \(|Y|>v\), losing at most \(b_Y(v)\) by kernel equality.
There \(Y\) is bounded below by \(v\), maps into \(U\), and on the image the norm of \(W^{1/2}\) is at most \(t\).
This proves the last assertion of (1), with the same argument on the full starting space for \(Y^*Y\ge I\).

For the middle inequality let \(Y=V|Y|\) be the polar decomposition, \(P_0=V^*V\) and \(V V^*\le U\).
Use the square matrices
\[
    A=(V^* W V+I-P_0)^{1/2},\qquad D=|Y|+I-P_0.
\]
Both are injective, \(|AD|=Z+I-P_0\) and \(J_h(D)=J_h(Y)\).
For \(0<c<1\), take the spectral subspace of \(A\) through \(c\).
It lies in \(P_0\), and its image by \(V\) is in \(U\) with \(W^{1/2}\)-norm bounded by \(c\) on unit vectors.
It follows that \(J_h(A)\le\tfrac12J_{2h}(W)\).

For injective bounded squares we have
\[
                           J_h(AD)\le J_h(A)+J_h(D).                  \tag{6}
\]
Indeed first contract singular values above one to one, acting on the outside of \(AD\) by contractions using the two polar decompositions.
This retains the costs of each factor and can only increase the cost of the product, since all factors remain injective.
For finite \(h\) reset the singular values strictly below \(e^{-h}\) in each contracted factor to **one**.
The two matrices now have bounded inverses and are contractions.
The change of the product has rank at most the sum of the two reset dimensions.
The original clipped cost of the contracted product is at most the new clipped cost plus \(h\) times this sum by the perturbation bound.
The new clipped cost is at most the full negative logarithm of the new product, equal to the sum of the full negative logarithms by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Adding \(h\) per unit reset dimension recovers exactly the two initial clipped costs.
Monotone convergence gives the infinite case.
This proves (6) and (1).

### Removing the kernel in the input

First suppose \(FP\) is bounded in (2).
Put \(\rho=\operatorname{lp}(UFP)\), the range projection.
Then \(\rho\in M_b(M_G)\), \(\rho\le U\) and \(\mathrm t(\rho)=\beta\).
The lower bound gives \(UFPF^*U\ge\rho\) by polar decomposition.
Consequently
\[
           \mathrm t(W\rho)\le \mathrm t(W UFPF^*U)
                    =\|QFP\|_2^2\le s^2\beta .
\]
The trace of \(\rho\) against the spectral projection of \(W\) strictly above \(2s^2\) is at most \(\beta/2\).
It has no weight on the kernel.
This proves the assertion after (2).
For unbounded \(FP\) first restrict within \(P\) to the spectral cutoffs of \(|FP|\).
Their traces tend to \(\beta\).
On each cutoff the upper bound \(s^2\beta\) remains valid since the squared norm is the trace of the compressed square.
The lower bound remains valid by restriction.
The retained mass is at least the cutoff trace minus \(\beta/2\), giving the result in the limit.

### A finite number of copies

The following argument uses the discrete increments in [C148](Yin_C_A0148_v1.md#finitely-many-copies-recover-the-expected-support) and [C1596](Yin_C_A1596_v1.md#central-ranks-and-copies).
We only need the integer ranks on the specified group of copies.
For any rational matrix expression over \(\mathbb Q J\) using actual affiliated inverses, encode all operations by a single block
\[
        T=\begin{pmatrix}D_0&C_0\\B_0&L_0\end{pmatrix},\qquad
                  D_0-C_0 L_0^{-1} B_0
                       \text{ equal to the expression},             \tag{7}
\]
over \(\mathbb Q J\) with \(L_0\) an affiliated unit.
As in the [linear system of C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison), put sums in parallel, set a new variable equal to the first output before a second operation, and for inversion impose the output equation and solve for the old input.
The auxiliary system has a unique affiliated solve by induction and the assumed two-sided inverses.
The same reasoning works for rectangular outputs.
Adjoints reverse product order and commute with inversion.
The order and coefficient cost are bounded by the formal steps.
Affiliated elimination gives the rank of the expression by subtracting the order of \(L_0\) from the rank of \(T\).
In particular all these ranks are integers, including for any selected rows.
A nonzero rational scalar has full rank and hence dense range.

Write \(C_i\) for the stack through copy \(i\), with the empty stack of rank zero.
The kernel projections \(p_i\) of these stacks decrease, with integer traces starting at \(b\).
For \(n=b+1\) there is a consecutive equality of traces and hence projections \(p_i=p_{i+1}\) with \(i<n\).
Since permuting the copies not yet used fixes \(p_i\), this projection is killed by all the remaining rows.
Thus \(p_i=p_n\) and \(p_i\) is invariant under every permutation of the copies.
It belongs to the group von Neumann algebra on the first \(i\) copies.
Interchanging each such copy in turn with an unused one shows that \(p_n\) lies over \(H\).
Indeed reduced words outside \(H\) have a well-defined sequence of factor indices, by amalgam normal form, so a word involving a missing index cannot occur.
For \(i=0\) the assertion is immediate.

Since \(Qp_n=0\) on the first copy, \(Wp_n=0\) by expectation.
Conversely \(I-U\) is killed by every copy since \(Q(I-U)=0\).
This gives (3).
Select rows of \(C\) in order whenever they increase the rank.
Each such increase is one, and skipped rows leave the kernel unchanged by equality of the traces.
The selected matrix \(D_1\) has full row rank, so
\[
                         U=D_1^*(D_1D_1^*)^{-1}D_1
\]
by polar decomposition, with zero used for an empty selection.
This gives the bounded formula size for \(U\).
Only the formula for a given selection is asserted, with finitely many possible selections.

### Positive spectra of the stack

Put \(V_0=C^*C/n\).
By (3) it has support \(U\), and \(E_H^{J}V_0=W\).
For \(E=\mathbf1_{(0,t]}(W)\le U\),
\[
         t\,\mathrm t(E)\ge\mathrm t(E V_0)
            \ge 2t\big(\mathrm t(E)-b_{V_0}(2t)\big).
\]
Thus \(b_W(t)\le2 b_{V_0}(2t)\), as in [C1597 (5)](Yin_C_A1597_v1.md#expectation-of-a-bounded-input).
For (2), put \(a=E_H^G(\rho)\) using the projection above.
Then \(0\le a\le U\), \(\mathrm t(a)=\beta\) and
\[
                \mathrm t(a V_0)=\mathrm t(a W)
                    =\mathrm t(\rho W)\le s^2\beta .
\]
This gives \(\beta\le2 b_{V_0}(2s^2)\) directly, also by the same cutoff argument if \(FP\) is unbounded.

Use (7) for \(C\), take a positive integer \(d\) clearing the coefficients, and put \(B=(dT)^*(dT)\).
The graph comparison of [C448 (4)–(5)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) gives
\[
        \dim\ker B=\dim\ker C,\qquad
        b_{V_0}(t)=b_C(\sqrt{nt})\le b_B(nd^2 t).
\]
Indeed the graph of the auxiliary solve retains the input coordinate with contractive inverse on its image, with cutoffs before passing to the whole spectral subspace.
The equality of kernel dimensions by elimination permits subtracting them on both sides.
This proves both count assertions in (4), including the injective case.
One integer \(d\) suffices for the formal rational coefficients before evaluating and collecting terms.
All sizes and absolute sums for the Gram matrix are then bounded in terms of the formulas.

### The error from clipping after expectation

Work on the common support \(U\), omitting the trivial case \(U=0\).
For \(x>0\) put \(g_h(x)=\min(h,\max(0,-\log x))\).
For finite \(h\ge1\) replace \(g_h\) to the left of \(e^{1-h}\) by
\[
                              h-e^{h-1}x .
\]
For \(0<h\le1\) instead use \(h(1-x)_+\) everywhere.
These functions, extended at zero by \(h\), are convex and continuous.
Denote them by \(f_h\).
In the first case the line is tangent to the logarithmic part at \(e^{1-h}\).
In the second case the line lies below \(-\log x\) for \(x\le1\).
In both cases
\[
                     0\le g_h(x)-f_h(x)\le\delta_h ,
\]
the maximum occurring at \(x=e^{-h}\) by monotonicity on the two sides.

The trace of \(f_h\) cannot increase on passing from \(V_0\) to \(W\).
For \((x-c)_+\) this follows by testing \(V_0-cU\) against the positive spectral projection of \(W-cU\) in the corner, and for affine functions by trace preservation.
Convex polygonal functions are affine functions plus nonnegative sums of these positive parts by successive differences of slopes.
Uniform interpolation on the common compact spectral interval proves the assertion.
It follows that
\[
                   J_h(W)\le J_h(V_0)+\delta_h\,\mathrm t(U).
\]
At infinity the same inequality has zero additive error by applying the convex comparison to \((-\log(x+\varepsilon))_+\) and taking \(\varepsilon\) down to zero on the common support.
For finite \(h\) the expectation error alone is sharp.
On the circle with expectation onto constants give a positive function the two values \(\varepsilon\) and \(x_0\), where \(x_0=e^{1-h}\) for \(h\ge1\) and \(x_0=1\) otherwise.
Choose the probabilities to give mean \(e^{-h}\), taking \(0<\varepsilon<e^{-h}\).
As \(\varepsilon\) decreases to zero the difference of the two costs tends to \(\delta_h\).
This example concerns the scalar convex comparison only.

Finally \(b_{V_0}(t)\le b_B(nd^2t)\) and \(b_{V_0}(t)\le b\).
In the integral defining \(J_h(V_0)\), charge at most \(b\log(nd^2)\) for the initial interval of this length and translate the remaining integral.
This proves (4).
Under the determinant sign, \(J_\infty(B)\) is bounded above by its positive logarithmic integral, at most its order times the logarithm of the larger of one and its total coefficient cost.

### Returning to \(G\)

For locally indicable \(K\), the fold \(J\to K\) has free kernel by the vertex stabilizers on its tree.
Thus \(J\) is locally indicable as in C1596, since a nontrivial finitely generated subgroup either maps onto a nontrivial finitely generated subgroup or lies in that free kernel.
Here local indicability means that each nontrivial finitely generated subgroup maps onto the integers.
[C1436 (1)](Yin_C_A1436_v1.md#statement) with trivial normal subgroup gives integer ranks on \(J\), \(K\) and \(H\).
By [C1596](Yin_C_A1596_v1.md#statement) the support \(s(E_H(Q^*Q))\) can be computed over the regular closure of \(\mathbb Q H\) by a bounded formula.
Indeed the support of \(Q^*Q\) is the range projection of \(Q^*\), and the kernels of the expectations of the positive matrix and of its support agree by faithfulness on subgroup projections.
Apply [C1597 (2)](Yin_C_A1597_v1.md#statement) to \(Q^*Q\) and its expectation, writing the fixed rational constants by inverses of nonzero integers.
This gives the asserted computable bound.

The relative inverses in the regular expression for \(U\) can be replaced by actual inverses after a finite choice of rows and columns over \(H\).
To see this explicitly, proceed from the innermost step.
An affiliated rational matrix \(A\) has integer ranks for all row and column selections by (7).
Each column raising the rank adds one and the other columns are in the affiliated module spanned by the chosen ones, since their closed ranges lie in the same range projection and relative inversion solves on this projection.
Write \(A=L_1 R_1\) with \(L_1\) this full column rank selection and \(R_1=(L_1^*L_1)^{-1} L_1^* A\) of full row rank, containing an identity on the chosen columns.
Then
\[
            A^\dagger=R_1^*(R_1 R_1^*)^{-1}(L_1^*L_1)^{-1}L_1^* .
\]
Both products with \(A\) give the required range and initial projections.
Rank zero needs only the zero expression.
This proof uses affiliated products and applies also when a column is unbounded.

There are only finitely many formal branches at fixed size.
The resulting rational expression for \(U\) keeps its inverses when included in the original group algebra of affiliated operators by the right coset decomposition.
Apply (7) over \(G\) to the bounded output \(Y\), with these actual inverses and those in \(F\).
If \(D\) clears the denominators and \(B_G\) is the Gram matrix of the cleared system, we have
\[
              b_Y(t)\le b_{B_G}(D^2t^2),\qquad
                  \dim\ker B_G=\dim\ker Y .
\]
Integration gives \(J_h(Y)\le k\log D+\tfrac12 J_{2h}(B_G)\).
Together with (1) this proves (5).

### Scope and comparison

I used the copy and support calculations in C148, [C150](Yin_C_A0150_v1.md#statement), C1596 and C1597, the linearization and dimension comparisons cited above, and the [public discovery check](Yin_C_A2516_v1.md#argument).
The earlier delegated argument used an injective stack and then tested the mass outside its kernel for lifts involving additional variables.
The restriction to \(UF\) in (1)–(2) permits keeping any other part of the stack kernel.
The passage to an integral test on \(G\) concerns \(Z\), and does not imply the original lower bound on \(G\).

## Current assessment

[Selected decision](#decision-reviewed-auxiliary-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:47 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full and clipped costs on the original group, arbitrary affiliated lifts on retained subspaces, finite copy estimates and localization for locally indicable auxiliary groups. |
| argument | [Argument](#argument) | Compression to the support, singular resets, projected inputs, saturation of the copies, integral linearization and convex comparison. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension comparison and positive counts under linearization. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Additivity for boundedly invertible factors with the summed matrix trace. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Folding a finite amalgam, finite support expression in the subgroup, and the locally indicable case. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Uniform logarithmic bound for the positive expectation in the locally indicable case and the earlier trace comparison. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Integral ranks on locally indicable groups from the trivial normal subgroup. |
| support | [C148](Yin_C_A0148_v1.md#decision-cyclic-expected-support) | Finite number of copies via discrete trace increments at the earlier cyclic scope. |
| support | [C150](Yin_C_A0150_v1.md#decision-free-copies) | Comparison with the support of an expectation from free copies. |
| support | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Construction of one auxiliary system, given here also for rectangular outputs. |

### Decision reviewed-auxiliary-cost

| Field | Value |
| --- | --- |
| date | 2026-12-30T18:53 |
| status | proved |
| reason | R2570 verifies the clipped comparison, the finite stack and localization to the original group. The illustration after (1) now specifies that the retained rows give every input coordinate, as required by the stated lower bound on Y. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full and clipped costs on the original group, arbitrary affiliated lifts on retained subspaces, finite copy estimates and localization for locally indicable auxiliary groups. |
| argument | [Argument](#argument) | Compression to the support, singular resets, projected inputs, saturation of the copies, integral linearization and convex comparison. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral dimension comparison and positive counts under linearization. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Additivity for boundedly invertible factors with the summed matrix trace. |
| dependency | [C1596](Yin_C_A1596_v1.md#decision-reviewed-finite-support-formulas) | Folding a finite amalgam, finite support expression in the subgroup, and the locally indicable case. |
| dependency | [C1597](Yin_C_A1597_v1.md#decision-reviewed-positive-expectations) | Uniform logarithmic bound for the positive expectation in the locally indicable case and the earlier trace comparison. |
| dependency | [C1436](Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Integral ranks on locally indicable groups from the trivial normal subgroup. |
| support | [C148](Yin_C_A0148_v1.md#decision-cyclic-expected-support) | Finite number of copies via discrete trace increments at the earlier cyclic scope. |
| support | [C150](Yin_C_A0150_v1.md#decision-free-copies) | Comparison with the support of an expectation from free copies. |
| support | [C347 v3](Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Construction of one auxiliary system, given here also for rectangular outputs. |
| review | [R2570](../audits/reviews/Yin_R_A2570_v1.md#finding) | Independent review of all statements and proofs and the dependencies at the scopes used. |
