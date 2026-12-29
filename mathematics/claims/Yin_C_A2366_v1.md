---
author: Yin
---

# Derivations, graded differentials and higher cochains on the compact group

On 29 December 2026 UTC I tested the differential calibration in [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) along [S116](../strategies/Yin_S_A0116.md#route).
In degree one the extra datum can be a single additive operator on the group.
For other coefficients the same test uses an intertwining relation between two groups.
We can read higher differentials, including the obstruction to a unital algebra section of a linearly split square-zero extension, using the same operations.

## Statement

### A differential without a choice of coefficients

Let \(X,\epsilon,\mathscr T,\mathscr L\) be as in [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction).
Use the central action \(c_\lambda\) of [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) for a commutative base \(k\), allowing \(k=\mathbb Z\) with its automatic action.
Write \(A\) for the sections.
For a continuous additive \(D:X\to X\) impose
\[
  \epsilon D=0,\qquad c_\lambda D=D c_\lambda,\qquad
                   [T,D]=TD-DT\in\mathscr T\quad(T\in\mathscr T).
 \tag{1}
\]
These are exactly the \(k\)-derivations \(\delta:A\to A\), by \(\delta(a)=aD\).
In particular no choice of values on a generating set is part of the test.
Spectral arrows intertwining the differentials correspond contravariantly to unital \(k\)-algebra maps commuting with the derivations.

For the graded version use continuous additive idempotents \(P_i:X\to X\) (\(i\in\mathbb Z\)) commuting with scalars and satisfying \(P_iP_j=0\) for \(i\ne j\).
Require \(a=\sum_i aP_i\) with finite support for each section, \(\epsilon P_0=\epsilon\), and
\[
       P_i T_b=T_b P_{i+j}
              \quad\text{if }b=bP_j .
 \tag{2}
\]
Let \(S\) act dually by the parity sign on homogeneous sections.
Use the first two conditions of (1) and replace the last by
\[
       S[T,D]\in\mathscr T\quad(T\in\mathscr T),\qquad
       P_iD=DP_{i+1},\qquad D^2=0 .
 \tag{3}
\]
These are exactly unital differential graded \(k\)-algebras, in cohomological degrees and without graded commutativity.
Require arrows to intertwine the projections too.

### Coefficients and cochains

Use a compact Hausdorff abelian group \(Y\) with separating characters and two commuting actions by continuous endomorphisms \(T_a^M,L_a^M\), one for each translation \(T_a,L_a\) respectively.
They are additive and unital, and
\[
       T_a^M T_b^M=T_{ab}^M,\qquad
       L_a^M L_b^M=L_{ba}^M,\qquad
       T_{\lambda1}^M=L_{\lambda1}^M=c_\lambda^M .
\]
The two actions commute across families.
They correspond exactly to unital \(k\)-central \(A\)-bimodules \(M\), by taking characters of \(Y\).
For a continuous additive scalar-intertwining map \(D:Y\to X\), test
\[
 \epsilon D=0,\qquad
 L_a(T_bD-DT_b^M)=(T_bD-DT_b^M)L_a^M
                             \quad (a,b\in A).
 \tag{4}
\]
Then \(\delta(a)=aD\) gives exactly all \(k\)-derivations into \(M\).
These also give precisely the retractions on spectra dual to unital \(k\)-algebra sections of the split square-zero projection \(A\ltimes M\to A\).

For every \(n\ge1\) let \(X_n\) consist of all multiadditive maps \(A^n\to\mathbb T\) balanced over \(k\), meaning that multiplication by the same scalar may be moved from one argument to another.
Give it the pointwise topology and act by a scalar via precomposition in any one argument.
Here \(X_1=X\), by evaluation.
Use \(X_0=\widehat{k_{\rm add}}\) with the dual scalar multiplication.
Form the additive groups
\[
      C^n=\{F:Y\to X_n\mid F\text{ is continuous, additive and intertwines scalars}\}.
\]
For \(F\in C^0\) read its values at the empty tuple by evaluation at \(1\in k\).
Use the following differential with the indicated order of the two outer actions.
\[
 \begin{split}
 (\partial F)(y)(a_1,\ldots,a_{n+1})
  ={}&F(L_{a_1}^M y)(a_2,\ldots,a_{n+1})\\
     &+\sum_{i=1}^n(-1)^i F(y)(a_1,\ldots,a_i a_{i+1},\ldots,a_{n+1})\\
     &+(-1)^{n+1} F(T_{a_{n+1}}^M y)(a_1,\ldots,a_n).
 \end{split}
 \tag{5}
\]
This is canonically the algebraic Hochschild cochain complex over \(k\), in all degrees.
The continuity required in \(Y\) places no norm bound on the cochains.
The degree-one cocycles are (4) and the coboundaries are the inner derivations.
Degree two classifies unital square-zero extensions inducing the indicated module structure and split as \(k\)-modules, up to isomorphisms fixing the quotient and kernel.
There is no assumption of projectivity.
We use the cochain convention of [Wei94, Chapter 9](../audits/literature/Wei94/readme.md#yin-edition), §§9.1–9.3, and give the extension proof for this precise scope.

## Argument

### Reading the commutator

By C2346 a continuous additive map of the envelopes is precisely the dual of an additive map on sections.
Scalar intertwining is exactly \(k\)-linearity by C2351.
For \(b\in A\), if \(\epsilon D=0\) then
\[
                       \epsilon[T_b,D]=bD=\delta(b).
\]
In (1) the unique translation with that value is \(T_{\delta(b)}\).
Evaluating the commutator by \(a\) gives
\[
               a[T_b,D]=\delta(ab)-\delta(a)b .
\]
Thus (1) forces the Leibniz rule.
Conversely a derivation sends the unit to zero by subtracting \(\delta(1)\) from the identity at \(1\cdot1\), and the rule gives \([T_b,D]=T_{\delta(b)}\) by separation.

Orthogonal projections with the finite expansion give the internal direct sum of the homogeneous components \(A_i=\{a\mid a=aP_i\}\), where orthogonality here means zero composites.
For homogeneous \(b\) of degree \(j\), (2) means \((aP_i)b=(ab)P_{i+j}\).
This is equivalent to \(A_i A_j\subseteq A_{i+j}\) by finite expansion.
A grading gives these projections by duality in return.
The additive parity map \(\sigma\) on the direct sum acts by \((-1)^i\) in degree \(i\), so its dual \(S\) exists and \(S^2=1,\epsilon S=\epsilon\).
The first test in (3) is therefore equivalent to
\([T_b,D]=S T_{\delta(b)}\).
Evaluating as before gives
\[
                \delta(ab)=\delta(a)b+\sigma(a)\delta(b).
\]
The remaining tests give exactly degree one and square zero.
The criteria for arrows in both versions follow by composing and using separation.
For example \(f:Y'\to X\) intertwines the differentials exactly when
\(aD_X f=a f D_{Y'}\) for all sections \(a\).

These are genuine additional choices.
On \(k[t]\) with \(k\ne0\) both the zero derivation and formal differentiation satisfy (1), and only the latter takes \(t\) to \(1\).
Even vanishing on the unit cannot be omitted from (1).
The identity on \(X\) commutes with all translations and scalars but is not dual to a derivation for \(A\ne0\).

### Intertwining instead of an internal translation

With the actions on \(Y\), characters \(m\) give the bimodule by \(a m=m L_a^M,\ m b=m T_b^M\).
The two product rules are exactly the two module associativities, the commutation is bimodule compatibility and the common central action gives \(k\)-centrality.
Conversely take the dual group of any such module as a discrete additive group and dualize its actions.
The evaluation result of C2346, which only needs separation for compact groups, identifies the two constructions as inverses, and intertwiners are dual to bimodule maps.

For \(m\in M\) let \(U_m,V_m:Y\to X\) be dual to \(a\mapsto a m,\ a\mapsto m a\), respectively.
Any continuous additive \(C:Y\to X\) satisfying \(L_a C=C L_a^M\) for all \(a\) equals \(U_{\epsilon C}\).
Indeed
\[
            a C=\epsilon L_a C=(\epsilon C)L_a^M=a\cdot(\epsilon C)
\]
where the last expression means the module product.
Conversely each \(U_m\) satisfies this condition by associativity.
Since \(\epsilon(T_bD-DT_b^M)=\delta(b)\) when \(\epsilon D=0\), (4) is equivalent to that unit condition and
\[
                      T_bD-DT_b^M=U_{\delta(b)}.
\]
Reading by \(a\) gives the same Leibniz calculation with the two module products.
For \(M=A\) with the regular actions this recovers (1).

The ring \(A\ltimes M\) has additive group \(A\oplus M\) and product
\[
                  (a,m)(b,n)=(ab,a n+m b).
\]
Its compact envelope is \(X\times Y\), with unit test \((x,y)\mapsto\epsilon(x)\).
Its translations are
\[
 \begin{split}
   T_{(b,n)}(x,y)&=(T_bx+U_n y,T_b^M y),\\
   L_{(b,n)}(x,y)&=(L_bx+V_n y,L_b^M y).
 \end{split}
\]
These formulas follow by evaluation on \((a,m)\) and give the pair comparison by the orbit closure in C2346.
The projection is dual to \(x\mapsto(x,0)\).
A continuous additive retraction of this map has form \((x,y)\mapsto x+Dy\).
It preserves the unit exactly when \(\epsilon D=0\).
For a scalar-intertwining retraction its dual \(a\mapsto(a,\delta(a))\) is multiplicative exactly under the Leibniz rule.
By C2346 this is exactly the missing comparison inclusion for the retraction.

### Higher degrees

The balancing and additivity equations cut out a closed subgroup of the product of circles, so each \(X_n\) is compact with separating coordinate characters.
For \(n\ge1\) set
\[
           g(a_1,\ldots,a_n)(y)=F(y)(a_1,\ldots,a_n).
\]
For each tuple this is a character of \(Y\), hence belongs to \(M\).
The resulting \(g\) is \(k\)-multilinear by balancing and scalar intertwining.
Every such \(g\) gives a continuous \(F\) since all its coordinates are continuous.
For \(n=0\) the same correspondence reads \(m(y)=F(y)(1)\), with \(F(y)(\lambda)=(\lambda m)(y)\).
This proves directly the claimed cochain identification.
In these coordinates (5) has outer terms \(a_1g(\ldots)\) and \((-1)^{n+1}g(\ldots)a_{n+1}\) and the standard signed internal products.
In particular it maps cochains to cochains.

For the square of the differential, call its unsigned terms \(d_i^n\), \(0\le i\le n+1\), in the order displayed in (5).
For \(i<j\) one has
\[
                    d_j^{n+1}d_i^n=d_i^{n+1}d_{j-1}^n .
\]
Disjoint internal products are independent and overlapping ones use associativity.
At the ends the same identities use left and right module associativity and commutation of their actions, including the two ends acting on one module element in degree zero.
Each composite on the left cancels its partner on the right, and these pairs exhaust the square.
In degree one the kernel is the derivation rule and in degree zero the differential of \(m\) is \(U_m-V_m\), as claimed.

A degree-two cocycle \(c:A\times A\to M\) satisfies
\[
        a c(b,d)-c(ab,d)+c(a,bd)-c(a,b)d=0.
 \tag{6}
\]
Writing \(m=c(1,1)\) gives \(c(a,1)=a m,\ c(1,b)=m b\) by setting the middle argument to one.
Subtract the coboundary of \(a\mapsto a m\) to arrange that both vanish.
Such a normalized \(c\) gives a unital algebra on \(A\oplus M\) by
\[
           (a,u)(b,v)=(ab,a v+u b+c(a,b)).
 \tag{7}
\]
Its unit is \((1,0)\), and comparing the second components in the two associations gives exactly (6).
Bilinearity and normalization ensure the \(k\)-algebra structure with the given scalar action.

Conversely choose a \(k\)-linear splitting \(s\) of the quotient map of an extension as stated.
If \(s(1)=1+u\) in the extension with \(u\in M\), replace \(s(a)\) by \(s(a)-a u\), using the given action.
This adjusts the unit even when \(k1\) is not known to be a summand of \(A\).
The resulting defect \(s(a)s(b)-s(ab)\) is a normalized cocycle by expansion and associativity, and (7) is the extension in these coordinates.
Changing \(s\) by a \(k\)-linear map \(g:A\to M\) adds the coboundary \(a g(b)-g(ab)+g(a)b\) since \(M^2=0\).
If the two cocycles are normalized, any such coboundary relating them forces \(g(1)=0\) by evaluation at \((1,1)\).
The coordinate change intertwines the extensions.
Conversely an isomorphism fixing quotient and kernel is necessarily such a change of splitting.
This proves the classification of [Wei94, Theorem 9.3.1](../literature/pdf/Wei94--chapter-9.pdf#page=13) directly here.

On \(X\times Y\) formula (7) just adds the dual of \(a\mapsto c(a,b)\) applied to \(y\) to the first component of \(T_{(b,v)}(x,y)\), and uses \(a\mapsto c(b,a)\) for \(L_{(b,v)}\).
Thus the class vanishes exactly when a spectral retraction respecting the comparisons and scalars exists for the inclusion dual to the quotient.
As a concrete nonzero class over a field take \(k[t]/(t^3)\to k[t]/(t^2)\).
The kernel generated by \(t^2\) is square zero, yet every lift \(t+\lambda t^2\) of the residue of \(t\) has nonzero square \(t^2\).
A linear splitting exists by choosing representatives of degree at most one.
In contrast \(\mathbb Z/4\to\mathbb Z/2\) has square-zero kernel but no additive splitting, since every lift of one has additive order four.
It lies outside the degree-two classification over \(\mathbb Z\), though both rings and the map are covered by C2346.

## Current assessment

[Selected decision](#decision-reviewed-derivations-and-cochains)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:37 |
| status | open |
| reason | The translations for derivations, gradings, arbitrary coefficients and extensions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Internal derivation and grading, bimodules, degree-one test, full cochain complex and extensions. |
| argument | [Argument](#argument) | Commutators, dual actions, square-zero retractions, coface identities, extension calculation and examples. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Evaluation and separation, translations and the arrow criterion. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central actions and scalar compatibility. |
| support | [Wei94](../audits/literature/Wei94/readme.md#yin-edition) | Retained Chapter 9, pp. 300–301, 306 and 311–312, for the Hochschild conventions, derivations and extension classification. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products in the description of the cochain targets. |

### Decision reviewed-derivations-and-cochains

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:44 |
| status | proved |
| reason | I accept (1)–(7) in the stated category. In the extension classification the isomorphisms are unital \(k\)-algebra isomorphisms fixing the two ends. Formula (5) uses the complete coface range. The independent proof and the reading qualifications in Wei94 U003 resolve the source ambiguities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Internal derivation and grading, bimodules, degree-one test, full cochain complex and extensions. |
| argument | [Argument](#argument) | Commutators, dual actions, square-zero retractions, coface identities, extension calculation and examples. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Evaluation and separation, translations and the arrow criterion. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Central actions and scalar compatibility. |
| support | [Wei94](../audits/literature/Wei94/readme.md#yin-edition) | Retained Chapter 9, pp. 300–301, 306 and 311–312, for the Hochschild conventions, derivations and extension classification. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products in the description of the cochain targets. |
| support | [Wei94 U003](../audits/literature/Wei94/Yin_U003.md#wei94-u003) | The coface indexing on p. 301 and the scalar requirement on p. 312. |
| review | [R2335](../audits/reviews/Yin_R_A2335_v1.md#finding) | Full independent verification, including characteristic two, the degree shift, both module actions, split extensions and the loss of classification if the scalar action is forgotten. |
