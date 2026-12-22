---
author: Yin
---
# Measuring a weight by quadratic fitting without subtracting infinities

To include infinite mass, let a fitting cost take the value \(+\infty\), put zero mass at the zero mark and compare the two sides at positive marks.
The last change replaces the difference of two observations at the identity.
On a unital \(C^*\)-algebra this gives exactly the cone of all weights.
For normal weights on a von Neumann algebra the coupling can be checked on projections alone.

I developed this extension for Yin on 22 December 2026 UTC for the [infinite measure and weight calibration of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
It concerns marked quadratic observations with coefficients in the algebra.
No density of a finite ideal or assumption on the type of the algebra is needed for recognition.

## Statement

### Extended quadratic observations

Let \(A\) be a unital complex \(C^*\)-algebra, allowing a von Neumann algebra.
Use [C1186 v2, Example B and Definition 2](Yin_C_A1186_v2.md#bilateral-valuations-and-the-spectrum), with \(e=1\) and its two sums of squares preorders.
Use \(V_{\mathrm L},V_{\mathrm R}\) on exactly those matrix pairs and put
\[
             q_{\mathrm L}(x)=V_{\mathrm L}(\varnothing,x),\qquad
             q_{\mathrm R}(x)=V_{\mathrm R}(\varnothing,x)
             \quad(x\in A).
\]
Make the following changes to Definition 2.

* The values lie in \([0,\infty]\), with the usual sum, \(0\cdot\infty=0\) and pointwise order and convergence.
* Keep comparisons (6)–(7) and splitting (8)–(9).
* Replace unit normalization by \(q_{\mathrm L}(0)=0\), and (10) by
  \[
                 q_{\mathrm L}(h)=q_{\mathrm R}(h)\quad(h\in A_+).    \tag{1}
  \]

A weight \(\varphi:A_+\rightarrow[0,\infty]\) is additive, homogeneous under positive real scaling and zero at zero, as in [Blackadar II.6.7.1, p. 126](../literature/pdf/Bla06--author-2017-02-08.pdf#page=134).
For a positive \(k\times k\) matrix \(H\) write \(\varphi_k(H)=\sum_{j=1}^k\varphi(H_{jj})\).
Use the [normality, faithfulness, semifiniteness and trace conventions of Hiai](../audits/literature/Hia20/Yin_U001.md#hia20-u001).
For a von Neumann algebra call a pair normal if for each increasing net \(h_\alpha\uparrow h\) in \(A_+\),
\[
          q_{\mathrm L}(h_\alpha^{1/2})\uparrow q_{\mathrm L}(h^{1/2}) \tag{2}
\]
and likewise on the right.

### Recognition and finite approximations

1. These pairs are in additive, positively homogeneous order-homeomorphism with all weights under pointwise order and pointwise convergence on the positive cone.
   For a left pair \((B,C)\) with \(k\) marked columns, and a right pair \((B',C')\) with \(k'\) marked rows, the formulas are
   \[
   \begin{aligned}
    V_{\mathrm L}(B,C)&=\varphi_k\big(C^*(I+BB^*)^{-1}C\big),\\
    V_{\mathrm R}(B',C')&=\varphi_{k'}\big(C'(I+(B')^*B')^{-1}(C')^*\big),\\
    \varphi(h)&=q_{\mathrm L}(h^{1/2})=q_{\mathrm R}(h^{1/2}).
   \end{aligned}                                                    \tag{3}
   \]
   Even splitting only at empty fittings suffices if the comparisons are retained.
   At mass one the pairs coincide with the original quadratic valuations of Definition 2 on \(A\).
   Simply clearing the differences in the old coupling (10) by cross-addition fails at infinite mass.

2. The two orientations satisfy \(q_{\mathrm L}(x)=q_{\mathrm R}(x^*)\).
   The finite left ideal is \(\mathfrak n=\{x:q_{\mathrm L}(x)<\infty\}\) and the finite right ideal is \(\mathfrak n^*\).
   A left observation is finite exactly when every entry of its mark is in \(\mathfrak n\), independently of the fitting matrix.
   The right statement uses \(\mathfrak n^*\).
   Faithfulness is detected by the zero set of \(q_{\mathrm L}\).
   The weight is a trace precisely when \(q_{\mathrm L}(x)=q_{\mathrm R}(x)\) for every \(x\in\mathfrak n\), where the right side must then be finite.
   On a von Neumann algebra (2) detects normality and \(\sigma\)-weak density of \(\mathfrak n\) detects semifiniteness of a normal weight.
   In the normal case it suffices to impose (1) on projections, with (2) on both sides.

3. A pair on a von Neumann algebra is normal if and only if it is the pointwise supremum of an increasing net of nonnegative finite multiples of normal state observations, including the zero pair.
   Equivalently, for a pair satisfying the rules one may take the supremum of **all** such pairs dominated by it.
   In the increasing-net description the same net works simultaneously on both sides and on every matrix.
   The pointwise supremum of any increasing net of normal pairs again satisfies the rules and is normal.

## Argument

### Reduction to a mark without variables

We use the continuous functional calculus and positive square root in matrix algebras and matrices over the center, as in [Blackadar II.2.3.1–2 and II.3.1.1–2, pp. 63–65](../literature/pdf/Bla06--author-2017-02-08.pdf#page=71).
In particular the square comparisons here are just positive matrix inequalities.
For a fitting block \(B\) put \(P=I+B^*B,\ R=(I+BB^*)^{-1},\ L=P^{-1}B^*C\).
There is an identity of matrix forms in the fitted variables \(z\) and marks \(w\).
\[
        |Cw-Bz|^2+|z|^2
             = |R^{1/2}Cw|^2+|P^{1/2}(z-Lw)|^2.                    \tag{4}
\]
Here \(|u|^2=u^*u\).
Indeed \(PL=B^*C\) and \(I-BP^{-1}B^*=R\) by multiplication.
Expansion proves equality of the augmented Gram matrices.

Discard the last square for one comparison in (6) of C1186 v2.
For the reverse comparison set \(z=Lw\) in the system on the left of (4).
Both changes of marks are identities.
Thus
\[
                 V_{\mathrm L}(B,C)=V_{\mathrm L}(\varnothing,R^{1/2}C).\tag{5}
\]
This holds before additivity, even at infinite values.
The adjoint of a right system is a left system, with the adjoint substitutions interchanging (7) and (6).
It suffices to argue for the left side and then apply the result to \((B,C)\mapsto V_{\mathrm R}(B^*,C^*)\).

### The cone from two marks

Write \(Q(C)=V_{\mathrm L}(\varnothing,C)\).
Equal column Gram matrices give equal \(Q\) by comparison in both directions.
In particular a single column \(c\) has value \(f(c^*c)\) where \(f(h)=q_{\mathrm L}(h^{1/2})\).
The same reasoning applies to the right side after adjunction, and both functions vanish at zero by (1).
An empty or zero mark has value zero by comparison with the scalar zero using a zero change of marks.
By (5) adjoining zero fitting columns has no effect, so splitting at the empty fitting simply adds the separate column values.
Multiplication of \(C\) on the right by a scalar unitary preserves \(Q(C)\) by the two comparisons.

Here is the two-mark calculation of [C1068](Yin_C_A1068_v1.md#quadratic-observation) with the infinite cases kept.
Rotate the marks \((c\ \,c)\) into \((\sqrt2c\ \,0)\).
This gives \(f(2h)=2f(h)\) for all \(h\ge0\).
Now rotate the two columns of \(\operatorname{diag}(h^{1/2},k^{1/2})\) by
\(2^{-1/2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\).
The new single-column squares both equal \((h+k)/2\).
Consequently
\[
               f(h)+f(k)=2f((h+k)/2)=f(h+k).
\]
Monotonicity and integer multiplication give rational homogeneity, including when \(f(h)=\infty\).
In that case \(f(th)=\infty\) for any \(t>0\) by comparison with a smaller positive rational.
In the finite case rational approximation from both sides gives the same homogeneity.
Thus \(f\) is a weight.
The two recovered weights agree by (1) at \(h^{1/2}\), proving (3).
For normal weights it suffices that they agree on projections, since every positive element is the increasing limit of finite nonnegative linear combinations of its spectral projections by [bounded Borel calculus, AP18 Section 2.2](../literature/pdf/AP18.pdf#page=37).
For instance use dyadic step functions rounded down on the bounded positive spectrum.

### Why every weight gives the comparisons

Given a weight, use (3).
For a left comparison (6) in C1186 v2 write the two systems as \((B,C)\) and \((F,G)\) with central change of marks \(U\).
Substitute the minimizer \(z=(I+F^*F)^{-1}F^*GUw\) for the fitted variables of the second system in the matrix inequality.
By (4) the first form, with its prescribed affine substitution, dominates its own minimum.
Thus for \(H=G^*(I+FF^*)^{-1}G\),
\[
                     C^*(I+BB^*)^{-1}C\le U^*HU.
\]
Write \(\operatorname{tr}_{\rm sum}(H)=\sum_j H_{jj}\) for the diagonal sum with values in \(A\).
Since \(U\) is central and \(UU^*\le I\), the matrix \(W=(I-UU^*)^{1/2}\) also has central entries.
Moving just the central factors through individual entries gives
\[
    \operatorname{tr}_{\rm sum}(U^*HU)+
    \operatorname{tr}_{\rm sum}(W^*HW)=\operatorname{tr}_{\rm sum}(H).
\]
The two summands are positive.
Monotonicity and additivity of \(\varphi\) give the desired comparison, without commuting entries of \(H\) or taking differences of infinite values.
The right comparison follows by adjunction.
The zero and positive-mark conditions and both splitting laws follow directly from the formulas.

Every evaluation in (3) is a finite sum of values at fixed positive elements and the inverse is evaluation at a single mark.
This proves the assertions on order, convergence and the cone operations.
At unit mass, \(0\le\varphi(h)\le\|h\|\) on positive elements, so all values are finite.
The weight extends by differences and complex linearity to a state, and the two square expansions in [C1186 v2](Yin_C_A1186_v2.md#quadratic-bilateral-valuations-and-central-contractions) give the original coupling.
Conversely an original pair on \(A\) gives one state by item 2 of that result, with both scalar values on positive marks equal.
Hence it satisfies our rules.

For the failure of cross-addition take the counting weight on \(\ell^\infty(\mathbb N)\) on the left and twice that weight on the right, using (3) separately.
For a square matrix \(M\) of positive size \(n\), at each coordinate the sum of squared entries of \(M\) and \(I_n+M\) together is at least \(n/2\), by completing the square at \(-I_n/2\).
Consequently both sides of the cross-added (10) are infinite.
For size zero both are zero.
The two weights disagree already on a singleton projection.

### The finite ideals and normality

For \(x,y\in A\) one has
\[
       (x+y)^*(x+y)\le2x^*x+2y^*y,\qquad
                   (ax)^*(ax)\le\|a\|^2 x^*x.
\]
Thus \(\mathfrak n\) is a left ideal.
Formula (3) identifies the finite right ideal and the adjoint coupling.
Because \((1+\|B\|^2)^{-1}I\le(I+BB^*)^{-1}\le I\), the value on the left in (3) is between \((1+\|B\|^2)^{-1}\varphi_k(C^*C)\) and \(\varphi_k(C^*C)\).
Expansion of the diagonal gives the asserted entry test, and adjunction gives the other one.
Faithfulness is equivalent to \(q_{\mathrm L}(x)=0\) only for \(x=0\).
The trace equality on the finite left ideal implies it everywhere.
Indeed if \(q_{\mathrm L}(x)=\infty\) but \(q_{\mathrm R}(x)<\infty\), apply the test to \(x^*\) for a contradiction.
The converse is immediate.
The normality and density tests are now precisely those of [Hiai and Blackadar](../audits/literature/Hia20/Yin_U001.md#hia20-u001).

### One approximation on all systems

By [Haagerup's characterization as stated in Hiai, Theorem 7.2](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals), every normal weight is a sum of bounded normal positive functionals.
Take the net of finite subsums ordered by inclusion.
Each nonzero subsum is its value on one times a normal state.
For every fixed system (3) passes to the supremum along this same net, since directed suprema commute with finite sums of increasing nonnegative numbers.
This also gives the supremum over all dominated finite normal observations by the order isomorphism.

Conversely, an increasing net of normal weights has a pointwise supremum which is additive by the same finite sum argument and homogeneous by inspection.
It is normal since the two suprema over the net and an increasing family of positive elements commute.
Formula (3) gives its pointwise supremum on observations.
If an existing pair is the supremum of all its dominated finite normal observations, (3) on \(h^{1/2}\) makes its weight the supremum of normal functionals on positives.
Interchanging suprema again proves normality without assuming that this entire collection of functionals is directed.

## Current assessment

[Selected decision](#decision-reviewed-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:44 |
| status | open |
| reason | Completing the square on the algebra and splitting two marks give the proposed extension. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All weights and their observations, both orientations, trace and normality tests, approximation and the failed coupling. |
| argument | [Argument](#argument) | Exact minimum, rotation, central contractions, ideals, counterexample, and directed approximation. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Quadratic Definitions 1–2, state identification in item 2 and finite-mass coupling. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Theorem 7.2 on normal weights on any von Neumann algebra, including its finite subsums consequence. |
| dependency | [Blackadar III.2.2.22](../literature/pdf/Bla06--author-2017-02-08.pdf#page=279) | Density of the finite left ideal for a normal semifinite weight and the converse. |
| dependency | [Blackadar II.2.3 and II.3.1](../literature/pdf/Bla06--author-2017-02-08.pdf#page=71) | Continuous functional calculus, positivity and square roots in a unital C*-algebra. |
| dependency | [AP18 Section 2.2](../literature/pdf/AP18.pdf#page=37) | Bounded spectral calculus and approximation by spectral step functions in a von Neumann algebra. |

### Decision reviewed-weights

| Field | Value |
| --- | --- |
| date | 2026-12-22T07:52 |
| status | proved |
| reason | The matrix minimum and two rotations recover the weight without cancellation. I accept R1204 and its check of the normality and approximation inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All weights and their observations, both orientations, trace and normality tests, approximation and the failed coupling. |
| argument | [Argument](#argument) | Exact minimum, rotation, central contractions, ideals, counterexample, and directed approximation. |
| dependency | [C1186 v2](Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Quadratic Definitions 1–2, state identification in item 2 and finite-mass coupling. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Theorem 7.2 on normal weights on any von Neumann algebra, including its finite subsums consequence. |
| dependency | [Blackadar III.2.2.22](../literature/pdf/Bla06--author-2017-02-08.pdf#page=279) | Density of the finite left ideal for a normal semifinite weight and the converse. |
| dependency | [Blackadar II.2.3 and II.3.1](../literature/pdf/Bla06--author-2017-02-08.pdf#page=71) | Continuous functional calculus, positivity and square roots in a unital C*-algebra. |
| dependency | [AP18 Section 2.2](../literature/pdf/AP18.pdf#page=37) | Bounded spectral calculus and approximation by spectral step functions in a von Neumann algebra. |
| review | [R1204](../audits/reviews/Yin_R_A1204_v1.md#finding) | All parts, both orientations, infinite and zero values, the failure of cross-addition and the stated external and project inputs. |
