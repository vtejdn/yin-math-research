---
author: Yin
---
# A spectrum of finite systems from one comparison and one splitting rule

Ask what a block \(C\) of rows contributes in the presence of the other rows \(S\).
One can compare answers by changing the input variables, and one can split an observation into two groups of rows.
This gives a common definition with no choice of generators, ambient representation, series coefficients or law.
The structure one chooses is how to compare the rows and whether to charge for the input variables.

## Statement

### Definition

For a unital complex algebra \(A\), use all finite rectangular matrices over \(A\), including empty blocks.
Write \([S;C]\) for vertical stacking and \(S_e=[eI;S]\).
Choose one of the following backgrounds.
\[
 \begin{array}{c|c|l}
        &e&C\preceq D\\ \hline
 \text{exact constraints}&0&C=UD\text{ for some }U\\
 \text{quadratic cost}&1&D^*D-C^*C=Z^*Z\text{ for some }Z .
 \end{array}
\]
The second requires a specified involution.
The witnesses are over the original algebra.

A point gives a finite real number \(F(C\mid S)\) to each pair of common input width.
Normalize \(F(1\mid\varnothing)=1\) and require \(\lim_{a\downarrow0}F(aC\mid aC)=0\).
For every change of variables \(X\) and every splitting of the output impose
\[
 \boxed{\begin{aligned}
 C\preceq DX,\quad T_e X\preceq S_e
     &\quad\Longrightarrow\quad F(C\mid S)\le F(D\mid T),\\
 F([C;D]\mid S)
     &=F(C\mid[S;eD])+F(D\mid[S;C]).
 \end{aligned}}                                                     \tag{1}
\]
The spectrum is the convex space of points with the pointwise topology.
Write \(V(C)=F(C\mid\varnothing)\).
We distinguish comparison on \(V\) from comparison on all \(F\).
This is the [definition of C1072](Yin_C_A1072_v1.md#definition-by-comparison-and-splitting).

### What the points are

For exact constraints the points are all normalized Sylvester matrix ranks \(r\), and for quadratic cost they are all joint tracial laws of affiliated operators satisfying the algebra relations.
The respective formulas are
\[
 \begin{array}{ll}
    F(C\mid S)=r([S;C])-r(S),\\[2mm]
    F(C\mid S)=2\,\mathrm t\big(C(I+S^*S+C^*C)^{-1} C^*\big).
 \end{array}                                                       \tag{2}
\]
Here and throughout the second case take any unital \(*\)-homomorphism into \(L^0(\mathcal M)\), with a faithful normal tracial state \(\tau\) on \(\mathcal M\), and write \(\mathrm t=\operatorname{Tr}\otimes\tau\) with the matrix size understood.
Use closed affiliated operations and omit the homomorphism in evaluated expressions.
It may have a kernel.
The law means the images up to trace-preserving normal isomorphism of their generated von Neumann algebras respecting the specified elements.
Neither moments nor logarithms need be finite.
Both correspondences are affine, natural under pullback and compatible with matrix amplification by expanding blocks and dividing by the block size.

The exact spectrum is compact.
Its integer points correspond to division rings generated as division rings by the image of \(A\), up to isomorphism over \(A\).
They are extreme points.
No involution or division ring assumption is needed on \(A\).
At a tracial point \(V\) recovers the spectral measures of all \(X^*X\), their zero atoms, the joint law and in particular the law of every bounded Borel function of the observables within that realization.
Each positive matrix observable has its own spectral resolution.
Bounded action of any given element is detected by compact support of its squared singular measure.
For a commutative unital \(C^*\)-algebra, the extreme quadratic points are the characters with their usual topology.
A faithful point recovers the classical joint spectrum of any generating tuple as the support of its joint law.

In either background \(V\) alone suffices.
For any generating family it is enough to observe affine pencils, using just selfadjoint affine pencils in the quadratic case with adjoints available.
These tests also give the topology.
Ordering \(V\) gives the usual rank order in the exact case and forces equality in the quadratic case.
Ordering all \(F\) forces equality in both.

### What changes when the rows are marked

We use the [marked systems \(Q(B,C)\) of C1068](Yin_C_A1068_v1.md#definition-by-substitution-and-splitting).
They allow a specified input in a fitting problem with free columns \(B\) and marked columns \(C\).
In the exact case take \(Q\) over the opposite algebra and let \(X^\#\) denote transposition into that algebra.
In the quadratic case take \(Q\) over \(A\) and use \(X^\#=X^*\).
The same formula removes the mark in the two settings,
\[
       F_Q(C\mid S)=(1+e)\,Q([S^\#,e C^\#],C^\#).                   \tag{3}
\]
For exact constraints this is a bijection of marked points with all points of (1).
For quadratic cost, marked points with \(q(ax)\le K_a q(x)\) for every \(x\) and some finite \(K_a\) for each \(a\), where \(q(x)=Q(\varnothing,x)\), are precisely all states with bounded GNS action.
The state need not be tracial.
Without the bound every state occurs but need not specify a unique marked point.

For an arbitrary quadratic marked point, (3) satisfies (1) with normalization and the zero condition **if and only if** the two integrated columns exchange at every background.
Precisely, let
\[
     J(B,C)=\int_0^1 Q([B,\sqrt t\, C],C)\,dt .
\]
Then the test is
\[
      J(B,c)+J([B,c],d)=J(B,d)+J([B,d],c)
\]
for individual columns \(c,d\).
On this class (3) is a bijection to the points of (1) with finite limits
\[
             \lim_{s\downarrow0}\frac{V(\sqrt s\,x)}{2s}
                   \quad(x\in A).                                \tag{4}
\]
These are the laws with all moments.
Under the boundedness test exchange at the empty background already suffices and amounts to traciality.

### What rank and logarithms retain

For either background the same specialization gives the contribution of the block to rank,
\[
       \lim_{a,u\rightarrow\infty}
          F(aC\mid[a\sqrt{2u}\,S;\ e a C])=r([S;C])-r(S).           \tag{5}
\]
For quadratic cost \(r\) is the tracial rank.
In that realization the right side is the dimension of the output of \(Sz=0,\ y=Cz\) on affiliated columns, measured by the trace of its projection \(E\).
The finite observations also recover this projection and its relative logarithmic volume
\[
                 \tfrac12\mathrm t_E\log(EGE|_E)
\]
for every bounded positive metric \(G\) with bounded inverse.
The volume satisfies the change of coordinates rule (8) below, including for singular systems.
The scales in (5) are independent.

Rank alone can lose the joint law even with all individual generator laws specified and with every generator a positive contraction.
On a \(C^*\)-algebra the ranks of its elements already determine the tracial state.
For quadratic cost the absolute logarithmic observations
\[
        \mathcal L(X)=\frac{1}{2\log 2}\int_0^1 V(\sqrt t\,X)\,\frac{dt}{t}
                                                                    \tag{6}
\]
recover the same points exactly on the class where they are all finite.
This is the class with finite positive logarithm on each element.
Its topology of pointwise convergence of \(\mathcal L\) can be strictly finer than the topology in (1).

## Argument

### Recognition and change of coordinates

[C1072](Yin_C_A1072_v1.md#decision-reviewed-shares) gives positivity, zero on zero maps, addition of independent systems and the exact assertion in both directions.
For exact constraints the condition at zero costs nothing.
For quadratic cost it suffices to check this condition on generators.
It cannot be omitted even on one real polynomial variable, by the escaping evaluations there.
Splitting at a common total forces a linear measurement on positive directions bounded by that total up to a constant.
Its mass on the total equals the input width, forced by the scalar normalization alone.
[C1073](Yin_C_A1073_v1.md#decision-reviewed-relative-extension) extends the resulting observations by auxiliary equations.
[C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) then proves (2) in both directions.
A graph projection recovers a bounded trace, and the zero condition rules out the kernel of each bounded denominator needed to construct the affiliated images.
Conversely a relative measurement traces a positive contraction.

In particular the law recovers spectral projections by functional calculus in the generated algebra.
Concretely for an input width \(n\),
\[
       n-\tfrac12 V(\sqrt t\,X)
               =\mathrm t\big((I+tX^*X)^{-1}\big).
\]
These values for \(t>0\) determine the measure by C1074.
If the evaluated \(X\) is positive, applying the positive square root to the recovered distribution of \(X^*X\) gives that of \(X\).
The trace is faithful on the generated algebra, so the support detects bounds.
For bounded actions (4) gives \(\tau(x^*x)\), and polarization gives the state and every joint moment.

For the compact rank space and integer assertion use [C844, ranks and rational charts](Yin_C_A0844_v1.md#ranks-and-rational-charts).
Inverting the full square matrices over \(A\) and dividing by the ideal of extended rank zero gives a ring with faithful rank.
The formula by a bordered matrix there makes every nonzero element have rank one at an integer point.
Full squares are invertible in this ring, so it is a division ring.
Conversely elimination over a division ring gives integer rank, and the same localization gives uniqueness and extremality.
These assertions concern numerical systems at arbitrary rank points and require no orthogonal projection realization of an abstract rank.

[C1075](Yin_C_A1075_v1.md#decision-reviewed-affine-pencils) proves the orders, amplification and reduction to affine tests for any generating set.
In fact if \(C\) has height \(p\),
\[
      F(C\mid S)=(1+e)
       \left(p+V\binom SC-
           V\begin{pmatrix}S&0\\\sqrt{1+e}\,C&I_p\end{pmatrix}\right).
\]
This identity uses just two values on matrices of the original algebra.
An invertible change in the generating coordinates is undone on the coefficients of the affine tests.
Any substitution of algebra elements pulls all systems back entrywise.
Thus changing the generating family changes the available short tests while preserving the underlying point and its topology.

### The commutative case

A tracial state on a unital \(C^*\)-algebra gives a quadratic point and every such point arises this way.
Indeed for each \(x\) the positive element \(\|x\|^2-x^*x\) is a square in the algebra, so all images act boundedly.
The usual pointwise topology of tracial states agrees with the point topology.
The recovery in (4) is uniform for a fixed scalar bound by [C1074 (6)](Yin_C_A1074_v1.md#recovering-the-bounded-trace).
Conversely the matrix expression in (2) belongs to the algebra at the indicated matrix size since its denominator has lower bound \(I\).
Its evaluation agrees with that in the representation.

For commutative \(A\) all states are tracial.
A state \(\varphi\) with positive variance on some selfadjoint element also has positive variance on a positive contraction \(h\) by rescaling and translation.
Then \(0<\varphi(h)<1\).
Splitting \(1=h+(1-h)\) writes \(\varphi\) as a proper mixture of the states obtained by multiplying by the two summands and normalizing.
Their values on \(h\) differ by the positive variance divided by \(\varphi(h)(1-\varphi(h))\).
Zero variance on every selfadjoint forces the cyclic vector to be an eigenvector for every element, hence gives a character.
A convex decomposition of a character has the same zero deviations \(\varphi(|x-\varphi(x)|^2)\) in both components, forcing equality.
This proves the assertion on extreme points.

For a finite commuting normal tuple use the [commutative calculation of C844](Yin_C_A0844_v1.md#symmetries-and-the-commutative-case) on the unital \(C^*\)-algebra it generates.
The joint spectrum is the image of the characters under evaluation of the tuple.
Its measure has full support for a faithful state since every nonempty open set contains a nonzero continuous positive test supported in that set.
For an arbitrary generating family take the compact character space in the product of the closed coordinate disks.
It is compact since characters are the closed subset defined by multiplicativity in the state space, which is closed in the product of disks indexed by the elements with radii their norms.
Use product compactness as in [C814](Yin_C_A0814_v1.md#finite-tests).
Evaluation on the family is injective by generation.
For a faithful state form the finite joint spectra for every finite subfamily.
Projection from a larger finite subfamily onto a smaller takes its support onto that of the smaller, by compactness, consistency of the laws and full support.
Consequently any point in a fixed finite spectrum extends to a tuple in the product whose every finite restriction belongs to its finite spectrum, by the finite intersection property.
Evaluation there defines a character on the polynomial algebra, since on each finite subfamily it is well defined and bounded by the algebra norm by the finite assertion.
It extends by norm density.
Conversely a character restricts to a character on each of the finite subalgebras.
This proves the claimed support description, since every basic neighborhood of a point in the image has positive mass by the finite assertion.
Here the joint law can equivalently be read by its finite marginals, and its support by these neighborhoods.

### Removing a mark

By [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems), in the exact case \(Q(B,C)=r'([B,C])-r'(B)\) for a unique rank on the opposite algebra.
Transposition reverses products and exchanges the two triangular tests up to permutations.
Hence \(r(X)=r'(X^\#)\) gives precisely all ranks on \(A\), proving (3) in that case.

In the quadratic case C1068 gives the statements about states and bounded exchange.
The full exchange test in [C1071](Yin_C_A1071_v1.md#decision-reviewed-unbounded-exchange) is equivalent to the formula
\[
           Q(B,C)=\mathrm t\big(C^*(I+BB^*)^{-1} C\big)             \tag{7}
\]
in a tracial affiliated law with square integrability of every element.
This last condition gives all positive integer moments by applying it to polynomials in \(x^*x\).
Such a mark gives (2) by (3).
By monotone convergence in the spectral measure, (4) is exactly \(\tau(x^*x)\), possibly infinite before imposing its finiteness.
Consequently every quadratic point satisfying (4) occurs this way.

Conversely, let (3) give a quadratic point.
By homogeneity of the mark,
\[
      \frac{F_Q(\sqrt t\, C^*\mid B^*)}{2t}
                    =Q([B,\sqrt t\,C],C)\quad (t>0).
\]
The right side is at most \(q(C)\) since adding fitting variables decreases the cost by the substitution rule.
In particular (4) is finite for every \(x\) by using \(B\) empty and \(C=x^*\).
The resulting law therefore gives a mark \(Q'\) by (7), with the same \(F_Q\).
The displayed equality shows that the two integrands agree at every positive \(t\), hence their integrals coincide.
Since \(Q'\) passes the exchange test, \(Q\) does also.
By C1071 the integrated potential determines the mark including its value at the zero endpoint.
Thus \(Q'=Q\).
In particular restricting to tracial laws in (2) is forced by the ability to remove the mark in this manner.

### The solution space and the information lost at rank

[C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) proves (5), including the exact rank interpretation for every tracial law.
For \(K=C(vI+uS^*S+C^*C)^{-1} C^*\) it controls the trace norm distance to \(E\) by two separate deficits of rank, both measured on the original algebra.
An invertible input substitution on affiliated columns preserves the solution space.
For a bounded invertible output substitution \(T\) with bounded inverse the volume transforms by
\[
       V_E(T^*G T)=V_E(T^*T)+V_{E'}(G),
          \qquad E'\text{ the range projection of }TE .             \tag{8}
\]
These volumes are obtained by integrating the finite observations of a change in the metric, as in C1076 (4).
In particular \(V_E(e^{2t}I)=t\,\mathrm t(E)\).
Rank specialization commutes with applying the same substitutions to the matrices.
An inequality specific to quadratic cost can fail after specialization.
For example with \(S\) empty, \(T=D=1,\ C=X=1/2\) in (1), the quadratic hypotheses hold but the two specialized values are \(1\) and \(0\), in that order, as in [R1033](../audits/reviews/Yin_R_A1033_v1.md#finding).

For loss of information take \(A=\mathbb C[x,y]\) with both variables selfadjoint.
Use multiplication by the coordinates on \([0,1]^2\) with the two probability densities
\[
                   1,\qquad 1+(2x-1)(2y-1).
\]
Both laws are faithful and the two individual generator laws are uniform in each.
Each nonzero polynomial vanishes on a Lebesgue null set, by taking a nonzero coefficient in \(y\) and then using the finite root test outside that coefficient's finitely many zeros in \(x\).
By the minors test every polynomial matrix has constant rank almost everywhere, equal to its rank over \(\mathbb C(x,y)\).
All ranks therefore coincide, even at this integer point.

One observation separates the two joint laws.
For \(f(z)=2z^2/(1+z^2)\), their second minus first value of \(V((x+y)/4)\) is
\[
 \int_0^1\!\!\int_0^1
             x(1-x)y(1-y)\,\frac{f''((x+y)/4)}{16}\,dx\,dy>0 .
\]
Integrate by parts once in each variable and use
\(f''(z)=4(1-3z^2)/(1+z^2)^3>0\) for \(0\le z\le1/2\).
Thus the loss persists even with joint support and marginal laws fixed.
On a \(C^*\)-algebra the availability of cutoffs restores the state.
For \(b\ge0\), integration in the spectral measure gives
\[
                  \tau(b)=\int_0^{\|b\|}r((b-s)_+)\,ds .
\]
The cutoff belongs to the algebra, and positive elements span it.
This also explains why passing from polynomials to the full continuous functional calculus changes what rank can detect.

### Absolute logarithms

Integrating \(t\lambda/(1+t\lambda)\) against \(dt/t\) in the spectral measure yields
\[
          (\log 2)\mathcal L(X)=\mathrm t\log(I+X^*X).
\]
All changes in the order of integration above involve bounded functions on finite measure spaces or nonnegative functions on sigma-finite ones.
We use [Tao11, Theorem 1.7.15](../literature/pdf/Tao11--author-preliminary.pdf#page=216), as checked in [R1032](../audits/reviews/Yin_R_A1032_v1.md#finding), for the latter.
By [C1066](Yin_C_A1066_v1.md#decision-reviewed-general-representation) finiteness for all matrices is equivalent to \(\tau\log^+|x|<\infty\) for each element.
These are exactly the continuous-at-zero potentials there.
They determine the same law, also directly by differentiating \((\log 2)\mathcal L(\sqrt s\,X)\) at \(s=1\) to obtain \(V(X)/2\), with a uniformly bounded scalar derivative near that scale.
Convergence of these potentials implies convergence of the traces on the bounded subalgebra of the iterated localization by C1066, hence convergence in (1) by C1074.

The following examples use one selfadjoint polynomial generator \(x\).
On \(0<t<1\) with Lebesgue probability, \(x=e^{1/t}\) gives a point for which (6) is infinite on the generator.
Taking \(x=1/t\) makes (6) finite on all polynomial matrices by the bound by a fixed power of \(1/t\) times a constant for each such matrix, while (4) fails already on \(x\).
Finally, the probability laws \((1-1/j)\delta_0+j^{-1}\delta_{\exp(j)}\) converge to \(\delta_0\) in (1) since every observation is bounded in fixed dimensions.
Their \(\mathcal L(x)\) tend to \(2/\log 2\) in place of zero.
This proves the claimed distinction of topologies.

## Current assessment

[Selected decision](#decision-reviewed-intrinsic-spectrum)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:40 |
| status | open |
| reason | The two finite rules, the removal of marks and the rank and logarithm tests give a common construction whose full chain needs review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common point definition, both recognitions, testing, naturality, analytic recovery, marks, geometry and the two information comparisons. |
| argument | [Argument](#argument) | Whole chain including commutative recovery, removal and reconstruction of marks, changes of variables, both separation examples and convergence. |
| dependency | [C1072](Yin_C_A1072_v1.md#decision-reviewed-shares) | The common definition, exact ranks, forced linear measurements and the zero condition including its necessity. |
| dependency | [C1073](Yin_C_A1073_v1.md#decision-reviewed-relative-extension) | Extension to Gram inverses and finite estimates. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Affiliated recognition in both directions, recovery of the generated law, spectra and topology. |
| dependency | [C1075](Yin_C_A1075_v1.md#decision-reviewed-affine-pencils) | The reduction to ordinary matrices and affine tests, matrix levels and comparisons. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Ranks and relative geometry of all singular systems, both errors and metric transport. |
| dependency | [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | Marked points, all bounded states, the scope for other states and exchange at the empty background under boundedness. |
| dependency | [C1071](Yin_C_A1071_v1.md#decision-reviewed-unbounded-exchange) | Equivalence of exchange at every background with the tracial formula for all moments and uniqueness from the integrals. |
| dependency | [C1066](Yin_C_A1066_v1.md#decision-reviewed-general-representation) | Identification and topology of the finite continuous logarithmic observations. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Compactness of rank space, integer ranks and division rings, and commutative recovery for a finite generating tuple. |
| dependency | [C814](Yin_C_A0814_v1.md#finite-tests) | The finite intersection property and product compactness with Keh25 as used there. |
| dependency | [Tao11](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, printed pp. 200–201, for products of sigma-finite measures and nonnegative integrands, as checked in R1032. |

### Decision reviewed-intrinsic-spectrum

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:50 |
| status | proved |
| reason | The common rules give both recognitions and the mark removal test. The affine tests use algebraic generation. Metric recovery is for supplied metrics in the generated realization, with an enlarged law if needed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common point definition, both recognitions, testing, naturality, analytic recovery, marks, geometry and the two information comparisons. |
| argument | [Argument](#argument) | Whole chain including commutative recovery, removal and reconstruction of marks, changes of variables, both separation examples and convergence. |
| dependency | [C1072](Yin_C_A1072_v1.md#decision-reviewed-shares) | The common definition, exact ranks, forced linear measurements and the zero condition including its necessity. |
| dependency | [C1073](Yin_C_A1073_v1.md#decision-reviewed-relative-extension) | Extension to Gram inverses and finite estimates. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Affiliated recognition in both directions, recovery of the generated law, spectra and topology. |
| dependency | [C1075](Yin_C_A1075_v1.md#decision-reviewed-affine-pencils) | The reduction to ordinary matrices and affine tests, matrix levels and comparisons. |
| dependency | [C1076](Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Ranks and relative geometry of all singular systems, both errors and metric transport. |
| dependency | [C1068](Yin_C_A1068_v1.md#decision-reviewed-marked-systems) | Marked points, all bounded states, the scope for other states and exchange at the empty background under boundedness. |
| dependency | [C1071](Yin_C_A1071_v1.md#decision-reviewed-unbounded-exchange) | Equivalence of exchange at every background with the tracial formula for all moments and uniqueness from the integrals. |
| dependency | [C1066](Yin_C_A1066_v1.md#decision-reviewed-general-representation) | Identification and topology of the finite continuous logarithmic observations. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Compactness of rank space, integer ranks and division rings, and commutative recovery for a finite generating tuple. |
| dependency | [C814](Yin_C_A0814_v1.md#finite-tests) | The finite intersection property and product compactness with Keh25 as used there. |
| dependency | [Tao11](../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Theorem 1.7.15, printed pp. 200–201, for products of sigma-finite measures and nonnegative integrands, as checked in R1032. |
| review | [R1035](../audits/reviews/Yin_R_A1035_v1.md#finding) | Entire statement and proof, all declared inputs and the independent end-to-end comparison with the A0009 v2 contract. |
