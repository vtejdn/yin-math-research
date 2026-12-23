---
author: Yin
---
# Finite linear equations on bounded ordered series

One can replace finitely many ordered series by rational expressions while preserving prescribed linear equations, largest labels and their coefficients.
The supports must be bounded below.
The group algebras needed for common denominators belong to the stabilizers of proper cuts in the order.
There is no requirement that the supports lie in a finite union of cosets of those subgroups.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label) and the [expressions with labels of C1451](Yin_C_A1451_v1.md#expressions-at-two-labels).
Compare the [projections on cosets of C1459](Yin_C_A1459_v1.md#statement).
Here the replacements may depend on the finite list of equations.

## Statement

### Cuts and expressions

Let \(k\) be a commutative field and \(G\) a group with a right-invariant total order.
For every nonempty proper lower segment \(L\subset G\) let \(H_L=\{g\in G:L g=L\}\) be its stabilizer.
Suppose that
\[
                      kH_L\ \text{is a right Ore domain}
                         \quad\text{for all such }L.                \tag{1}
\]
Amenability of each \(H_L\) suffices by [C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label).
Allow lower segments with or without a last point.
The same stabilizers occur on reversing the order, using complementary segments.

Let \(E\) consist of all \(k\)-series on \(G\) whose support is well ordered when read from largest to smallest.
Write \(v(\xi)\) for the largest label of \(0\ne\xi\in E\).
The right \(kG\)-submodule \(E_b\) consists of the series with support bounded below in the original order.
Let \(\mathcal R\) be the algebra presented by \(kG\) with two-sided inverses adjoined for all its nonzero elements, imposing the inverse relations.
Here the inverted elements are precisely the specified nonzero group polynomials in the presentation.
The right action on \(E\) extends to \(\mathcal R\) by [C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label).
In particular \(kG\) embeds, since applying a polynomial to the identity monomial recovers it.

We use expressions for values in \(\mathcal R\) with a specified input and output label and scalar coefficient, written \(F:x\to y\).
The rules are the following restricted form of [C1451](Yin_C_A1451_v1.md#expressions-at-two-labels).

* A monomial \(a g\) goes from \(x\) to \(xg\) with coefficient \(a\).
  Zero goes between any labels with coefficient zero.
* Add at the same pair of labels, adding coefficients.
  Multiply through a matching intermediate label, multiplying coefficients.
* Invert a nonzero group polynomial at its largest output label, reversing the arrow and inverting its leading coefficient.
* Decrease the input label or increase the output label, setting the coefficient to zero on any strict change.

These expressions control the output on every series supported at most at the input label.
Its support is at most at the output label and the coefficient there is the specified scalar times the input coefficient at the input label.
This follows for polynomials and their inverses by the strictly increasing leading bijection of C1421, and for the other rules by composition and linearity.
All identities in \(\mathcal R\) also hold in every ring of evaluation of \(kG\) making the specified polynomials units.

### Simultaneous replacements

Let \(Y_1,\ldots,Y_n\in E_b\) and prescribe finitely many identities
\[
                        \sum_i Y_i a_{ij}=b_j,\qquad
                          a_{ij},b_j\in kG.                          \tag{2}
\]
There are \(Z_i\in\mathcal R\) satisfying the same identities in \(\mathcal R\), with the following additional properties.

* For \(Y_i=0\) take \(Z_i=0\).
  For \(Y_i\ne0\) there is a finite expression
  \[
                          Z_i:1\to v(Y_i)
          \quad\text{with coefficient }(Y_i)_{v(Y_i)}.               \tag{3}
  \]
* Each series \(1Z_i\) is supported in the convex hull of \(\operatorname{supp} Y_i\) in the order.
  One can keep every polynomial among the given series unchanged.
  One may also preserve any prescribed finite sets of coefficients of the \(Y_i\) in the series \(1Z_i\).

Only inverses of polynomials in the stabilizer algebras in (1) are needed.
In particular all translation, addition and interval subdivision identities on any finite list of such series may be included in (2) when written as equations with the relevant pieces also on the list.
There is no claim of a single map realizing all coefficient prescriptions at once.

## Argument

### Induction on the supports

We give the elementary induction used to separate tails approaching different lower segments.
Start with the class \(\mathcal I_0\) of finite supports.
At an ordinal \(\alpha>0\) let
\[
              \mathcal I_{<\alpha}=\bigcup_{\beta<\alpha}\mathcal I_\beta .
\]
Define \(\mathcal I_\alpha\) to consist of finite unions of bounded reverse well-ordered sets each of whose proper initial parts, read from largest to smallest, belongs to \(\mathcal I_{<\alpha}\).
Here and below bounded means bounded below in the given order, since nonempty supports already have a largest element.

These classes increase and are closed under subsets, right translations and finite unions.
Indeed any proper initial part of a subset lies in a proper initial part of the original set, by taking a point of the subset omitted from that part.
Translation preserves the order and finite unions preserve the order property and the lower bound.
This proves the assertions by induction, including closure of each \(\mathcal I_{<\alpha}\) by nesting.
Every bounded reverse well-ordered support belongs to some class.
Induct on its order type in the reverse order, taking an ordinal strictly above the stages needed for its set of proper initial parts.

We prove (3) and the convex hull condition, keeping all polynomial variables fixed, by induction on a common stage \(\alpha\) for the finite list.
At stage zero take the given polynomials.
At a positive stage call a support small if it belongs to \(\mathcal I_{<\alpha}\), and use the same word for a series with that support.
Every finite list of small series is covered by one earlier stage.

Split each support into a small part and finitely many disjoint parts \(S\) which are not small but have all proper initial parts small.
One may disjointify the finite union defining the stage by taking successive set differences and putting all small parts together.
Each remaining \(S\) has no last member in the reverse order, since a singleton is small.
Define
\[
                        L(S)=\{u:u<s\ \text{for all }s\in S\}.
\]
This is a nonempty proper lower segment since \(S\) is bounded below and has no least element.
For each \(a\notin L(S)\) there are elements of \(S\) strictly below \(a\), and the part of \(S\) at or above \(a\) is small.
We may therefore remove that part and move it to the small part of the same original support.
The remaining tail is still not small, with the same lower segment.
In particular we keep the largest original label in the small part of every nonzero series.

A sum of finitely many translated tails can be small only if the sum grouped at each individual lower segment is small.
Indeed take the smallest of their distinct lower segments by inclusion.
If another occurs, choose a point in the next segment outside the smallest.
Strictly below that point only tails of the smallest segment occur, while the parts of those tails at or above the point are small.
This proves smallness for their group, and removing that sum proves the assertion successively.
Right translation sends \(L(S)\) to the lower segment of the translated tail.

### A system at one orbit of cuts

Group the tails by the right orbits of their lower segments.
In one orbit choose a representative \(L\) and put \(H=H_L\).
Write the tails in this orbit as \(X_i t_i\), translating their lower segments back to \(L\), so the support of \(X_i\) has lower segment \(L\).
The index \(i\) here runs over individual tails.
Each has a parent series, denoted by \(Y_{\rho(i)}\).
In an original equation \(j\), a term \(g\) from \(a_{\rho(i)j}\) sends this tail to the segment \(D=L t_i g\).
Choose \(u_D\) with \(L u_D=D\) for each segment that occurs in this way.
The sum of contributions at \((j,D)\), translated back on the right by \(u_D^{-1}\), has the form
\[
                            U_{j,D}=\sum_i X_i A_{i,(j,D)},          \tag{4}
\]
where \(A_{i,(j,D)}\in kH\) collects the indicated terms \(t_i g u_D^{-1}\) with their coefficients.
It is small by the grouping argument, since (2) makes the sum of all tail contributions in each equation small.
All labels in its support lie outside \(L\).
Use \(U=XA\) for this row of equations, allowing a matrix with no columns.
The matrix and the choices of translations are unaffected by any further removal of small initial parts of the tails.
After such a removal define \(U\) anew by (4).

Write \(D_H\) for the right fraction division ring of \(kH\).
It acts on \(E\) and embeds into \(\mathcal R\), by the common denominator argument of [C1421](Yin_C_A1421_v1.md#division-at-a-moving-largest-label).
Choose rows \(I\) and columns \(J\) of \(A\) giving an invertible submatrix of its rank over \(D_H\).
With \(B=(A_{I,J})^{-1}\), ordinary elimination over the division ring gives
\[
                  A=A_{*,J}B A_{I,*},\qquad U=U_J B A_{I,*}.          \tag{5}
\]
Indeed the columns \(J\) form a basis for the right column space and restriction to \(I\) determines the coefficients.
At rank zero both products are zero.
The second identity holds in \(E\).
It can be imposed on the small variables \(U\) by finite equations over \(kH\), clearing a common right denominator in each column of \(B A_{I,*}\) and including the left side in the multiplication.
It will then hold for the replacements in \(\mathcal R\), since the denominators are units there.

### Keeping the prescribed levels

We will replace \(X\) by the row supported on \(I\) given there by the replacements for \(U_J\) multiplied by \(B\).
Before doing so we ensure that every contribution of this row to its parent lies strictly below the parent's largest label in the rules for (3).

For a nonzero polynomial \(p\in kH\), the map \(F_p(x)=\max_{s\in\operatorname{supp}p}xs\) preserves the two sets \(L\) and \(G\setminus L\) bijectively.
Indeed each translation used preserves both, and \(F_p\) is bijective.
Thus any \(0\ne d\in D_H\), written \(p q^{-1}\), has leading bijection \(m_d=F_q^{-1}\circ F_p\) with the same property.
It has an expression at each \(x\) to \(m_d(x)\) with nonzero coefficient by the polynomial and inverse rules.

For every \(i\in I\) we have
\[
                     v(Y_{\rho(i)})t_i^{-1}\notin L
\]
since the parent contains the original tail.
There exists \(b\notin L\) so low that
\[
              m_{B_{ji}}(b)t_i<v(Y_{\rho(i)})
                        \qquad(B_{ji}\ne0,\ j\in J,\ i\in I).       \tag{6}
\]
Indeed take \(b\) below finitely many inverse images outside \(L\), using that the complement of \(L\) has no least element.
When there are no conditions any \(b\notin L\) suffices.
Remove from each \(X_i\) an initial part so that every term of \(X_i A_{ij'}\) for every column \(j'\) has label below \(b\).
For a group term \(h\) of that row of \(A\), the needed bound \(b h^{-1}\) lies outside \(L\), so a finite list of such bounds requires removing only a small part.
Move the removed pieces translated by \(t_i\) back to the small parts of the parents.
Now each nonzero \(U_{j,D}\) has largest label below \(b\).

Do this for every orbit.
The small variables are the remaining small parts \(Y_i^0\) of the parents and all the final \(U_{j,D}\).
They satisfy
\[
                \sum_i Y_i^0 a_{ij}+\sum_D U_{j,D}u_D=b_j           \tag{7}
\]
over all contributing segments, with the representatives chosen in their respective orbits.
Include also the cleared equations (5) for each orbit.
Apply induction to this finite system.
Write tildes for its replacements, keeping polynomial variables unchanged.

For each orbit take \(\widetilde X_I=\widetilde U_J B\) and set the other components to zero.
Then \(\widetilde X A=\widetilde U\) by (5).
Hence adding the contributions \(\widetilde X_i t_i\) to the corresponding \(\widetilde Y_{\rho(i)}^0\) gives the required equations (2) in \(\mathcal R\), by (7).
For a nonzero term \(\widetilde U_j B_{ji} t_i\), start at \(1\), use the expression for \(\widetilde U_j\) up to its prescribed largest label below \(b\), then use the fraction expression and the translation.
By (6) the result ends strictly below the parent's largest label, and can be widened to that label with zero coefficient.
The small part of the parent retains the original largest label and its coefficient.
This proves (3), and there were no tails to replace for a polynomial parent.

For the convex hull assertion, \(1\widetilde U_j\) is supported outside \(L\) by induction.
The projection in \(E\) to \(G\setminus L\) commutes with every right translation in \(H\), hence with all the polynomials in \(kH\) and their inverses.
Thus \(1\widetilde X_i\) is supported outside \(L\) as well.
After translation by \(t_i\), every resulting label is at least some member of the original tail and is at most the parent's largest label by (6).
The small part already has support in the required convex hull after replacement.
This proves the assertion and completes the induction.

Finally, to prescribe any further finite list of coefficients, split each original series at the requested labels into interval restrictions and the singletons there, including the identity that it is the sum of these parts.
Apply the result just proved to the enlarged finite system.
The singleton pieces stay unchanged and every other piece stays in its own interval by the convex hull condition, proving the last conclusion.

## Current assessment

[Selected decision](#decision-reviewed-bounded-replacements)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T19:20 |
| status | open |
| reason | The support induction, compatibility of the local systems and control of the levels and convex hulls await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous rational replacements preserving finite linear equations on bounded ordered series, leading expressions, convex hulls and prescribed coefficients under Ore hypotheses at proper cuts. |
| argument | [Argument](#argument) | Induct on support classes, group translated tails at their common lower segments and solve the finite systems in each orbit using a division ring at the cut. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar division, leading maps and fraction evaluation over right Ore subgroups. |
| support | [C1451](Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Rules at input and output labels, used here with inversion only of group polynomials. |
| support | [C1459](Yin_C_A1459_v1.md#decision-reviewed-compatible-projections) | Comparison with simultaneous projections on subgroup series. |

### Decision reviewed-bounded-replacements

| Field | Value |
| --- | --- |
| date | 2026-12-23T19:23 |
| status | proved |
| reason | I accept the proof after R1419. The small residual at each translated cut satisfies finite relations after clearing denominators, and trimming before the induction keeps both the leading coefficient and the convex hull of each parent. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Simultaneous rational replacements preserving finite linear equations on bounded ordered series, leading expressions, convex hulls and prescribed coefficients under Ore hypotheses at proper cuts. |
| argument | [Argument](#argument) | Induct on support classes, group translated tails at their common lower segments and solve the finite systems in each orbit using a division ring at the cut. |
| dependency | [C1421](Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Scalar division, leading maps and fraction evaluation over right Ore subgroups. |
| support | [C1451](Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Rules at input and output labels, used here with inversion only of group polynomials. |
| support | [C1459](Yin_C_A1459_v1.md#decision-reviewed-compatible-projections) | Comparison with simultaneous projections on subgroup series. |
| review | [R1419](../audits/reviews/Yin_R_A1419_v1.md#finding) | Independent inspection of the full support induction, the simultaneous linear systems and the leading, support and coefficient controls. |
