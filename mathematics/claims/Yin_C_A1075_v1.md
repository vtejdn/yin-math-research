---
author: Yin
---
# A fixed-scale test on affine pencils for the spectrum of finite systems

One can discard every background after computing two ordinary matrix values.
Even among those values, affine pencils suffice in both geometries.
The topology here includes convergence to arbitrary laws of unbounded operators.

## Statement

### Two ordinary values

Use either background in [C1072](Yin_C_A1072_v1.md#definition-by-comparison-and-splitting).
Set \(V(X)=F(X\mid\varnothing)\).
For \(C\) of height \(p\),
\[
 \boxed{
 F(C\mid S)=(1+e)\left(
   p+V\binom SC-
   V\begin{pmatrix}S&0\\ \sqrt{1+e}\,C&I_p\end{pmatrix}\right).
 }                                                                    \tag{1}
\]
Thus pointwise convergence of \(V\) is equivalent to that of \(F\).
The formula also holds before the condition at zero.
It gives an alternative intrinsic test for functions \(V\) alone.
Form the right side, require that it return \(V\) for the empty background, and check normalization, comparison, splitting and the condition at zero for that right side.

### Testing and comparing points

Choose any generating set of the unital algebra, as a \(*\)-algebra in the quadratic case.
An affine pencil has entries in the complex linear span of the unit and those generators, including the adjoints in the quadratic case.

1. For exact constraints the values \(V\) on rectangular affine pencils determine the point, its topology and the order on empty-background observations.
   This last order is the usual order of normalized Sylvester matrix ranks.
2. For quadratic cost just the values \(V(H)\) on **selfadjoint affine pencils** of arbitrary finite sizes determine the point and its topology.
   In the tracial realization these are
   \[
        V(H)=2\,\mathrm t\big(H^2(I+H^2)^{-1}\big).
   \]
   No asymptotic coefficient, derivative, choice of spectral scale or separate measure is needed as input.
   The comparison \(V_1(H)\le V_2(H)\) for every such pencil forces equality of the points.
3. In both cases ordering by **all** the observations \(F\) forces equality.
   For every \(m\ge1\) expansion of blocks and division by \(m\) identify the spectrum of \(A\) with that of \(M_m(A)\), affinely and homeomorphically, preserving both orders and commuting with substitutions of algebra elements.

## Argument

### Recovering a background

For \(e=0\) the last matrix in (1) has rank \(r(S)+p\) by an invertible column operation.
Use the exact formula of [C1072](Yin_C_A1072_v1.md#decision-reviewed-shares).
For the rest of (1) use the linear measurements \(d\) there with \(e=1\).
Put \(Z=[S;C]\) and let \(Q\) be the constant diagonal projection onto the last \(p\) output coordinates.
Write \(N=I+ZZ^*\).
The square substitution
\[
           U=\begin{pmatrix} I&-Z^*\\Z&I\end{pmatrix},
      \qquad U^*U=(I+Z^*Z)\oplus N
\]
gives equality on pulling back the direction \(0\oplus Q\) at the identity.
Average the result under the sign change on the second block, which preserves the new total.
This gives
\[
              p=d_{I+Z^*Z}(C^*C)+d_N(Q).
\]
The first term is \(F(C\mid S)/2\).
Write \(L=I+(\sqrt2-1)Q\) and denote the last matrix in (1) by \(T\).
The identity \(I+TT^*=LNL\) gives
\[
        d_{I+TT^*}(I)=d_N(L^{-2})=d_N(I)-\tfrac12 d_N(Q)
\]
by square pullback with \(L\).
For \(X=Z,T\) with common output height \(q\), adjoint symmetry and the total mass rule give
\(V(X)=2(q-d_{I+XX^*}(I))\).
Consequently \(V(T)-V(Z)=d_N(Q)\), proving (1).
All calculations so far use only the rules before tightness.

### Affine equations

For any finite list of matrices \(M\) over \(A\), form their products with the same input column \(x\) by auxiliary equations.
For example, to apply \(a_1\cdots a_k\) first set \(z_1=a_k x_j\) on the chosen input coordinate and then \(z_2=a_{k-1}z_1\), continuing up to the desired word.
Stack equations for all entries, adding scalar combinations only to the outputs as needed.
This yields a matrix \(R=(R_x,R_z)\) on \((x,z)\) with affine entries and \(R_z\) lower unitriangular of size \(m\).
For each output there is an affine matrix \(U\) with
\[
              U\binom I{-R_z^{-1}R_x}=M .
\]
In the exact case invertible elimination gives
\(r([R;U])=m+r(M)\).
Thus convergence, equality and comparisons of ranks on affine pencils pass to every \(M\).
In particular these tests retain nontrivial order when it is present.
For example over \(\mathbb C[x]\) the rank at zero is at most the rank over \(\mathbb C(x)\) by the minors test, strictly so on \(x\).
On the other hand \(F(I_n\mid M)=n-r(M)\) for every \(M\) of width \(n\), proving the claim about all backgrounds.

For quadratic cost and an arbitrary rectangular affine pencil \(Y\), use
\[
           H(Y)=\begin{pmatrix}0&Y^*\\Y&0\end{pmatrix}.
\]
Adjoint symmetry and addition give \(V(H(Y))=2V(Y)\).
By (1) the given tests therefore recover all \(F(C\mid S)\) with both \(C,S\) affine, continuously and by finite operations.

Suppose the given tests converge on a net of points to the tests of a point.
For every generator \(a\), \(W(I,s|a|^2)\) is a test divided by four using \(H(\sqrt s\,a)\).
For any desired error choose \(s>0\) making this small at the limit point.
It is then small eventually on the net for this and all smaller parameters by monotonicity.
The same smallness holds on any fixed finite list of polynomial matrices, by the sum, product and adjoint estimates in [C1072](Yin_C_A1072_v1.md#estimates-and-the-condition-at-zero).
More explicitly, a product at scale \(s\) costs at most the sum for its two factors at scale \(\sqrt s\).
A sum of two terms costs at most the sum for its terms at scale \(2s\).
These estimates provide the assertion on a neighborhood in the topology of the indicated tests.

To reach general \(S,C\), use the affine equations for both outputs with respective output matrices \(L,U\).
Apply the [finite estimates of C1073](Yin_C_A1073_v1.md#finite-estimates-for-evaluating-an-inverse) to the identity map on \(A\), using \(R\) as residual and \(\gamma=1\).
All error matrices are fixed polynomial matrices since \(R_z\) has polynomial inverse.
The preceding neighborhood estimate applies to them.
Thus for any prescribed error, small \(\delta>0\) and large \(t>0\) approximate \(F(C\mid S)\) to that error, both at the point and throughout some such neighborhood, by
\[
  2W\big(\operatorname{diag}(I,\delta I)+tR^*R+L^*L,\ U^*U\big).
\]
This coordinate is itself a continuous function of finitely many of the tests.
Indeed rescale the two forms by \(1/\min(1,\delta)\) to make the constant diagonal dominate the identity, and use affine square factors for its excess and the other terms.
This proves the topological assertion and separation, also by taking a constant net.

For order use the [tracial realization of C1074](Yin_C_A1074_v1.md#statement).
If \(V_1\le V_2\) on selfadjoint affine pencils, then for a fixed such pencil \(H\) of size \(j\) and every \(s\in\mathbb R\),
\[
  j-V_1(H-sI)/2\ \ge\ j-V_2(H-sI)/2 .
\]
Each side is the integral of \(1/(1+(\lambda-s)^2)\) against the corresponding spectral measure of \(H\), a measure of mass \(j\).
Both are continuous in \(s\), and both have integral \(\pi j\) over the line by Tonelli's theorem.
They agree everywhere, in particular at \(s=0\).
The separation just proved finishes the comparison.

### Matrix amplification

As in the [corner construction in C1066](Yin_C_A1066_v1.md#matrix-levels), write \(\operatorname{ex}\) for expansion and \(j(a)=aE_{11}\) for the entrywise corner embedding.
The maps on points are
\[
 \begin{split}
       F_m(C\mid S)&=\tfrac1m F(\operatorname{ex}(C)\mid\operatorname{ex}(S)),\\
       F(C\mid S)&=m F_m(j(C)\mid j(S)).
 \end{split}
\]
Expansion preserves all the conditions by direct sums and expansion of witnesses.
The corner preserves products, stacks and the exact factorizations.
For quadratic comparison the input side of the upper bound on the background acquires the complementary identity projection, a positive summand.
In both cases splitting, the condition at zero and the observation comparison therefore hold for the corner.
Permuting any individual expanded coordinates in the two outputs or simultaneously on the input preserves \(F_m\), since the permutation matrices over the block algebra are invertible and unitary.
Zero padding preserves values by the independent-system calculation in C1072.
The block matrix with \(m\) diagonal copies of \(E_{11}\) thus has the value of the block unit, giving the required corner normalization.
Expanding a corner or taking the corner entrywise after expansion recovers both matrices in the original pair up to permutations and zero padding, proving the inverse formulas.
Affineness, continuity, orders and naturality follow from these formulas.

## Current assessment

[Selected decision](#decision-reviewed-affine-pencils)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:29 |
| status | open |
| reason | The same augmentation by an identity block eliminates a background in both geometries. Triangular equations then reduce all tests to affine pencils. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-value formula, tests, convergence, orders, matrix compatibility and naturality in both backgrounds. |
| argument | [Argument](#argument) | Square pullbacks, affine elimination and uniform estimates, shift integral and corners. |
| dependency | [C1072](Yin_C_A1072_v1.md#decision-reviewed-shares) | Exact ranks, both comparisons, linear measurements, calibration, direct sums and estimates including adjoint symmetry before tightness. |
| dependency | [C1073](Yin_C_A1073_v1.md#decision-reviewed-relative-extension) | Finite estimates and local control for the identity target with polynomial triangular equations. |
| dependency | [C1074](Yin_C_A1074_v1.md#statement) | Realization and evaluation of the test on each selfadjoint pencil with no integrability assumption. |
| support | [C1066](Yin_C_A1066_v1.md#matrix-levels) | Corner and expansion argument for the earlier observations, adapted here to pairs. |

### Decision reviewed-affine-pencils

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:33 |
| status | proved |
| reason | A single augmentation recovers all rows with background. The finite estimates give local uniform reduction to fixed scale, and integrating over shifts gives the order test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-value formula, tests, convergence, orders, matrix compatibility and naturality in both backgrounds. |
| argument | [Argument](#argument) | Square pullbacks, affine elimination and uniform estimates, shift integral and corners. |
| dependency | [C1072](Yin_C_A1072_v1.md#decision-reviewed-shares) | Exact ranks, both comparisons, linear measurements, calibration, direct sums and estimates including adjoint symmetry before tightness. |
| dependency | [C1073](Yin_C_A1073_v1.md#decision-reviewed-relative-extension) | Finite estimates and local control for the identity target with polynomial triangular equations. |
| dependency | [C1074](Yin_C_A1074_v1.md#statement) | Realization and evaluation of the test on each selfadjoint pencil with no integrability assumption. |
| support | [C1066](Yin_C_A1066_v1.md#matrix-levels) | Corner and expansion argument for the earlier observations, adapted here to pairs. |
| dependency | [Tao11](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, printed pp. 200–201, for the nonnegative continuous shift kernel on the product of Lebesgue and finite spectral measures, with statement and application checked in R1032. |
| review | [R1032](../audits/reviews/Yin_R_A1032_v1.md#finding) | The formula in both backgrounds, topology and both orders, amplification and naturality, all mathematical inputs and their evidence. |
