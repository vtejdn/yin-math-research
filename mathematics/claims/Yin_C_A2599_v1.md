---
author: Yin
---

# No positive rational means approaching the prescribed even powers

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md) at the measured example of [S49](../strategies/Yin_S_A0049.md#route).
A positive rational lift of one divergent positive mean would suffice to disprove individual finiteness by [C2597](Yin_C_A2597_v1.md#absolute-values-and-the-original-questions).
The test below concerns the powers of one matrix with a scalar modulus.
It allows approximation in measure and arbitrary extra group labels in the observations.

## Statement

Fix integers \(h\ge2\) and \(r\ge1\) with \(r\) odd.
Take the finitely presented torsion-free group \(G_0\), letters \(X,u\), order \(k\) and selfadjoint matrix
\[
           g=u+u^{-1},\qquad f=g^r,\qquad
           T=A+|g|^r I_k
\]
from the construction of [C2594 (1)](Yin_C_A2594_v1.md#statement).
Here \(A\) is over the integral group ring.
Use the words \(\mathcal S\) of length at most \(h\) in \(X^{\pm1}\), freely reduced and including the empty word, and
\[
              u_p=pup^{-1},\qquad
              \Delta=\langle u_p:p\in\mathcal S\rangle .
\]
Use the left regular representation, trace \(\mathrm t\) summed over matrix diagonals, and \(J\) for the integral of the negative part of the logarithm on strictly positive singular values.

For \(1\le j\le h\), take the target \(T^j\).
It is injective with \(J(T^j)=\infty\).
Let \(G_0\le G\le L,\ \Delta\le K\le L\) be countable discrete groups, with \(K\) locally indicable.
No further intersection condition is imposed.
Write \(M\) with a group subscript for its group von Neumann algebra, and \(E_G\) for subgroup expectation from \(L\) to \(G\).
Take any observation of the form
\[
                         Y=\sum_{i=1}^{m}R_i q_i                       \tag{1}
\]
as in [C2597 (3)](Yin_C_A2597_v1.md#a-fixed-target), with \(k\) columns, arbitrary \(q_i\in L\) and bounded evaluations \(R_i\) of fixed regular formulas over \(K\).
The operations use group marks, fixed rational numbers, arithmetic, adjoints, blocks and affiliated relative inverses.
The formulas are fixed while the groups and marks may vary.

There are \(\epsilon>0,\ C<\infty\) depending only on the construction and formulas, such that for every compatible bounded filter \(B_0\) over \(M_K\),
\[
 \begin{split}
       D&=E_G(B_0Y)-T^j,\qquad
                 \mathrm t\mathbf1_{(\epsilon,\infty)}(|D|)\le\epsilon\\
       &\Longrightarrow\quad
                    \ker E_G|Y|=0,\qquad J(E_G|Y|)\le C .              \tag{2}
 \end{split}
\]
There are no common norm bounds on the observations, filters or inverses.
The same holds with the weight \(C_0 T^j\) in place of \(T^j\) under the small exceptional dimension assumption on \(C_0\) in C2597 (4), with constants then allowed to depend on the fixed \(\nu>0\) there.

In particular, for even \(j\) there is a uniform positive separation in measure of \(E_G Y\) from \(T^j\) for **positive** \(Y\) in (1), at each fixed list of formulas.
The separation includes Gram matrices \(V^*V\) on \(G_0\times\Lambda\) with countable locally indicable \(\Lambda\) when \(V\) is a finite sum of products of bounded rational factors over \(\langle u\rangle\times\Lambda\) interleaved with at most \(\lfloor h/2\rfloor\) letters of \(X^{\pm1}\) in each product.
Here one can take \(G=G_0\times\Lambda_0\) for any subgroup \(\Lambda_0\le\Lambda\).

Signed means with \(E_G Y=T^j\) do exist with selfadjoint \(Y\) of the form (1) and only \(j\) extra circles.
For any such exact realization at even \(j\), put
\[
            P_s=\mathbf1_{(0,e^{-s}]}(|T|),\qquad \beta_s=\mathrm t(P_s) .
\]
For \(s\) sufficiently large we have
\[
       2\,\mathrm t(P_s E_G Y_-)
                  \ \ge\ \beta_s\big(\exp(-C/\beta_s)-e^{-js}\big)>0 .  \tag{3}
\]
Here \(Y_-\) is the positive negative part, so \(Y=|Y|-2Y_-\).
More generally for any realization in (2), any \(\eta,c'>0\), and any projections \(P\le P_s\) over \(G\) with \(\mathrm t(P)\ge\eta\beta_s\), one has for all sufficiently large \(s\)
\[
                     \mathrm t(P E_G|Y|)>e^{-c' s}\mathrm t(P).
\]
Thus keeping even a fixed fraction of the displayed small spaces cannot retain their exponential accuracy for this cost.

The order of choices matters.
The radius \(h\) precedes the choice of the spelling and hence of \(T\).
The observation labels in (1) have no radius restriction, but the result does not cover arbitrary inverses mixing those labels with the algebra of \(K\).
It gives no general lower bound on all inputs over \(L\).

## Argument

### A polynomial substitution with finite logarithm

Put \(T_+=A+f I_k\).
We first check
\[
                        \ker T_+=0,\qquad \mathcal P(T_+)\ge0.         \tag{4}
\]
Use the actual construction, reversing its two steps of putting the same scalar on every diagonal entry.

First consider the system before the change of spelling, with integral part \(A_*\) in [C2571 (8)](Yin_C_A2571_v1.md#one-scalar-on-the-diagonal).
In the notation there the upper left entry of \(A_*+fI\) is \(B_r+fI\), the lower right entry is \(fI\), and the off-diagonal entries are \(K_*^* f,f K_*\), with \(K_*^*K_*=I-J_*\) and \(J_*\) the signed interchange in that formula.
Since \(K_*\) is an ordinary integer matrix we have the exact bounded factorization
\[
   A_*+fI=
       \begin{pmatrix} I&K_*^*\\0&I\end{pmatrix}
       \begin{pmatrix} B_r+fJ_*&0\\0& fI\end{pmatrix}
       \begin{pmatrix} I&0\\K_*&I\end{pmatrix}.
\]
The scalar \(f\) is injective with logarithm zero by the circle law and the integral of \(\log|1+z^2|\) on the unit circle.
The shears are boundedly invertible with logarithm zero by conjugacy with their inverses and [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
We use the ordinary determinant on injective factors, taking logarithms and multiplying by matrix size to convert the normalized matrix trace to the summed one.
The upper diagonal factor is the selfadjoint dilation of \(C_r-fP\) in C2571.

In \(C_r-fP\), each bit row of C2571 has become \(2f(y-x)\) for its output \(y\) and copied operand \(x\).
Thus the bit is identically one after separating the left factor \(2f\) of logarithm \(\log2\).
The positive integer clearing factors in the other rows also have nonnegative logarithms.
Undo the copied operands and successive products by triangular elimination with identity pivots.
The interval marker \(w p(u) w^{-1}\) is now one.
Consequently [C2571 (6)](Yin_C_A2571_v1.md#one-interval-system) reduces to the two propagation rows \(t^{-1}-a\) on their respective blocks.
Indeed both terms multiplied by one minus the marker are zero.
The shift \(t\) and the element \(a\) belong to separate direct factors before the last HNN extension, so \(ta\) has infinite order.
The circle calculation for \(1-ta\) gives injectivity and logarithm zero for each propagation entry.
The subgroup inclusions preserve all these laws by right cosets.
By bounded multiplicativity, \(C_r-fP\) is injective with nonnegative logarithm.
Its adjoint has the same properties by polar decomposition in the finite algebra.
This proves (4) first for \(A_*+fI\).

For [the new spelling](Yin_C_A2594_v1.md#keeping-a-single-modulus), the square before the final dilation is \(C_*+fP_0\) after the change, where \(P_0\) selects the original positions.
Eliminating the new one-letter equations by identity pivots gives precisely \(A_*+fI\).
Thus this square is again injective with nonnegative logarithm.
Now \(T_+\) has the same shear factorization as above, with \(L_1\) and \(J_1\) of C2594 in place of \(K_*\) and \(J_*\), and with upper diagonal factor the dilation of \(C_*+fP_0\).
The change of sign in the interchange is already included in \(J_1\).
This gives (4) using only bounded factorizations.

### The rational kernel of the coefficient row

The \(u_p\) form a free basis of \(\Delta\).
Indeed the [free product argument of C2594](Yin_C_A2594_v1.md#freeness-of-the-conjugate-subgroup) gives one infinite cyclic factor per displayed conjugate, with no others and no additional free generators.
For each index the retraction onto the corresponding vertex factor kills the other generators and maps its conjugate to a nonidentity element.
Since the displayed conjugates generate, the factor is generated by this one image.
Thus we have a generating list of length equal to the finite rank of the free group.
A surjective endomorphism of a finitely generated free group is injective.
Here is the finite quotient argument for this case of the Hopf property, attributed for finitely generated residually finite groups to Mal’cev in [Bradford and Fournier-Facio, p. 1](../literature/pdf/BFF24--arxiv.pdf#page=1).
A nonempty reduced word survives a finite permutation representation by completing the partial generator permutations on a ball containing its path.
For any finite group, precomposition by a surjective endomorphism is an injection on the finite set of homomorphisms to it, hence a surjection.
A nonidentity element of the kernel would then be killed by all such representations, which is impossible.
Applying this to the given list proves the free basis assertion.

Expand \(T^j\) by moving the ordinary letters to the right, retaining the group words \(p\in\mathcal S\).
For \(p\) a prefix, moving it past a function of \(u\) replaces that function by the same function of \(u_p\).
There are at most \(j\le h\) ordinary letters in any term by the form of \(A\).
With \(F\) stacking the \(p I_k\) over \(\mathcal S\) we obtain
\[
                      T^j=W F,\qquad T_+^j=W_+ F .
\]
The entries of \(W\) are products and sums from the cyclic algebras of [C2598](Yin_C_A2598_v1.md#statement) for the two arcs of opposite signs of \(z+z^{-1}\).
The row \(W_+\) is obtained by taking the polynomial on the positive arc for every \(u_p\).
This identity holds term by term, since \(|u_p+u_p^{-1}|^r\) there is replaced by \((u_p+u_p^{-1})^r\).

Let \(e_0\) be the rational kernel projection of \(W\) in [C2597 (2)](Yin_C_A2597_v1.md#a-fixed-target).
It has entries in the division closure of \(\mathbb Q\Delta\), hence in the complex regular closure used for C2598.
By that result the equation \(W e_0=0\) implies \(W_+ e_0=0\).
It follows for the test matrix \(B=(I-e_0)F\) that
\[
                            W_+ B=T_+^j.
\]
Thus \(B\) is injective and
\[
            J(B)\le J(T_+^j)+k\log\max(1,\|W_+\|)<\infty .
\]
This follows by the comparison of norms on spectral subspaces, using (4) and \(|T_+^j|=|T_+|^j\).
No assumption on ranks over the full group \(G_0\) has entered.
The target \(T^j\) is injective with \(J(T^j)=jJ(T)=\infty\) by selfadjointness and C2594 (1).
Now C2597 gives (2) and the claimed separation for positive observations.
Take minima of the tolerances and maxima of the constants over the finitely many \(j\).

For the asserted Gram example expand \(V^*V\) before collecting.
Each product has at most \(2\lfloor h/2\rfloor\) ordinary letters.
Moving their successive prefixes to the right as above puts all coefficients over \(K=\Delta\times\Lambda\), since the auxiliary group commutes with the prefixes.
This is locally indicable, since a nontrivial finitely generated subgroup projects nontrivially to at least one of the locally indicable factors.
Here the free group is locally indicable as in C2594.
All conjugated rational expressions remain rational on the corresponding new marks.

### Signed realizations and small spaces

Use \(G=G_0,\ L=G_0\times\mathbb Z^j\), with independent circle variables \(v_i\) for the last factor.
For each \(1\le i\le j\) put
\[
       B_i'=\frac{(4-g)v_i-(4+g)}{(4-g)-(4+g)v_i},\qquad
       D_i'=\tfrac18 g^{r-1}\big(16+g^2+(16-g^2)B_i'\big).
\]
These are bounded rational expressions in commuting variables with actual affiliated denominators, and \(E_G D_i'=|g|^r\) by [C2571 (9)](Yin_C_A2571_v1.md#a-positive-expectation-of-a-unitary).
Take the selfadjoint part of the ordered product
\[
                              \prod_{i=1}^{j}(A+D_i' I_k).
\]
Expanding this expression and its adjoint as above gives the form (1) with \(K=\Delta\times\mathbb Z^j\).
The expectation of the product is \(T^j\), by integration over the independent circles one at a time, keeping factor order.
It is selfadjoint, so taking the selfadjoint part preserves that expectation.

By (5) of C2597, increasing \(C\) in (2) if necessary, every nonzero input projection \(P\) over \(G\) satisfies
\[
             \mathrm t(P E_G|Y|)
                     \ge \mathrm t(P)\exp(-C/\mathrm t(P)).
\]
By C2594 (1), \(s\beta_s\to\infty\).
This gives the assertion for \(P\le P_s\) retaining any fixed positive fraction of its trace, since \(C/(\eta\beta_s)=o(s)\).
For selfadjoint \(Y\) with the exact mean, and \(j\) even, we have
\(0\le \mathrm t(P_s E_G Y)=\mathrm t(P_s T^j)\le e^{-js}\beta_s\).
Subtracting this bound from the lower estimate for \(P_s\) gives (3).

I used the interval system and modulus formulas of C2571, the change of spelling of C2594, the [public discovery check](Yin_C_A2516_v1.md#scope-of-the-comparison) and the two independent inputs C2597 and C2598.
A delegated test on the square led to the absolute value estimate.
Here the critical property is that a right kernel relation on a product survives a specialization for which propagation alone has finite logarithm.
This leaves open other encodings and the general torsion-free questions.

## Current assessment

[Selected decision](#decision-reviewed-positive-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:44 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | For any prescribed finite radius, all indicated powers, observations with arbitrary extra labels, positive separation, signed realizations and the lower bounds on the small spaces. |
| argument | [Argument](#argument) | The all-positive sign test by bounded shears, free basis of short conjugates, preservation of rational kernel relations, the absolute value comparison and independent circles. |
| dependency | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | Propagation and boundary rows, the bit dilation, and the one-circle rational expression for the modulus. |
| dependency | [C2594](Yin_C_A2594_v1.md#decision-reviewed-short-conjugates) | Free subgroup of short conjugates, the spelling and the heavy singular tail. |
| dependency | [C2597](Yin_C_A2597_v1.md#decision-reviewed-fixed-target) | Rational projection for the coefficient row, weighted tests in measure, absolute values and the estimate on any input projection. |
| dependency | [C2598](Yin_C_A2598_v1.md#decision-reviewed-cyclic-cells) | Simultaneous choice of a cell for each generator in a product relation on a rational matrix. |

### Decision reviewed-positive-powers

| Field | Value |
| --- | --- |
| date | 2026-12-30T19:49 |
| status | proved |
| reason | I accept the proof after checking the two interchanges, the powers and the use of (2) on small projections against R2578. I added source locators for bounded multiplicativity and the Hopf property, using the existing finite tracial inspection and checking the attribution in BFF24. The radius is chosen before the spelling. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | For any prescribed finite radius, all indicated powers, observations with arbitrary extra labels, positive separation, signed realizations and the lower bounds on the small spaces. |
| argument | [Argument](#argument) | The all-positive sign test by bounded shears, free basis of short conjugates, preservation of rational kernel relations, the absolute value comparison and independent circles. |
| dependency | [C2571](Yin_C_A2571_v1.md#decision-reviewed-single-modulus) | Propagation and boundary rows, the bit dilation, and the one-circle rational expression for the modulus. |
| dependency | [C2594](Yin_C_A2594_v1.md#decision-reviewed-short-conjugates) | Free subgroup of short conjugates, the spelling and the heavy singular tail. |
| dependency | [C2597](Yin_C_A2597_v1.md#decision-reviewed-fixed-target) | Rational projection for the coefficient row, weighted tests in measure, absolute values and the estimate on any input projection. |
| dependency | [C2598](Yin_C_A2598_v1.md#decision-reviewed-cyclic-cells) | Simultaneous choice of a cell for each generator in a product relation on a rational matrix. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity for the injective operators with the regular trace. |
| support | [BFF24](../audits/literature/BFF24/readme.md#yin) | Attribution for the finite quotient argument proved here. |
| review | [R2578](../audits/reviews/Yin_R_A2578_v1.md#finding) | Independent review of all powers and observations stated here, including the direct finite quotient proof and a verification of multiplicativity. |
