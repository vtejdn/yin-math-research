---
author: Yin
---

# One coset for a weight and the positive tests needed for restriction

On 29 December 2026 UTC I tested infinite mass on the spectrum of [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) along [S116](../strategies/Yin_S_A0116.md#route).
A state gives a single character at the prescribed normalization.
Allowing that point to be a closed coset gives arbitrary weights.
The distinction between the complex span of the finite positives and the finite positives themselves affects restriction even for a normal inclusion of von Neumann algebras.

## Statement

### A closed coset

Use the unital \(C^*\) specialization of [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover).
Write \(X\) for the compact group of [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction), \(\mathcal A\) for its algebra of sections and \(\mathbb T=\mathbb R/\mathbb Z\).
Write evaluations either as \(a(x)\) or as \(x(a)\).
A weight \(\varphi:\mathcal A_+\to[0,\infty]\) is additive, homogeneous for positive real scalars and zero at zero.
We use the conventions of [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights).

Take one nonempty coset \(Z=x_0+H\) of a closed subgroup of \(X\).
Let \(M=H^\perp\) be the sections constant on \(Z\), and \(F=M\cap\mathcal A_+\).
Use the following two tests.

1. \(M=\operatorname{span}_{\mathbb C}F\), and \(0\le b\le a\in F\) implies \(b\in F\).
2. For each \(a\in F\) the functions on \(\mathbb R\) given by evaluation at any \(x\in Z\) have the forms
   \[
        x(ta)=t\lambda_a/4\bmod\mathbb Z,\qquad
        x(\mathrm i t a)=0,\qquad \lambda_a\ge0.
     \tag{1}
   \]

These are exact coordinates for all weights.
The value at \(a\ge0\) is \(\lambda_a\) on \(F\) and \(+\infty\) off \(F\).
In the latter case \(a(Z)=\mathbb T\).
In the former the slope in (1) is unique.
At mass one the coset is precisely a singleton in \(F_1\) of [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes), giving the state back.
The zero and everywhere infinite weights, both with value zero at zero, correspond respectively to \(\{0\}\) and \(X\).

### A positive cut

There is an alternative description using the arc polar of C2353 at size one.
For any \(K\subseteq X\), set \(D(K)=K^\circ\cap\mathcal A_+\).
Take
\[
            K=D(K)^\circ,\quad
            D(K)\text{ hereditary in }\mathcal A_+,\quad
            D(K)\ \text{and}\ \mathcal A_+\setminus D(K)\text{ convex}.
 \tag{2}
\]
Here hereditary means downward closed in the positive cone.
These sets \(K\) are compact.
They also give precisely all weights, with
\[
       D(K)=\{a\ge0\mid\varphi(a)\le1\},\qquad
       \varphi(a)=\inf\{s>0\mid a\in sD(K)\}.
 \tag{3}
\]
Take the empty infimum to be infinity.
The test (2) uses no additivity axiom on an extended-valued measurement.

Use distance to zero in \(\mathbb T\) with maximum \(1/2\).
For corresponding coordinates one has, for all \(a\ge0\),
\[
    \max_{\substack{x\in Z\\0\le t\le1}} |x(ta)|_{\mathbb T}
       =\max_{x\in K}|x(a)|_{\mathbb T}
       =\min(1/2,\varphi(a)/4).
 \tag{4}
\]
These bounded observations recover the pointwise order and topology on weights and hence on the extended quadratic observations of C1253.
The order on \(K\) is inclusion.
Ordinary convergence of closed sets need not follow from convergence of the bounded observations.

### Transport

Let \(h:\mathcal A\to\mathcal B\) be a unital \(*\)-homomorphism with compact group arrow \(f:Y\to X\).
For a weight of \(\mathcal B\), write \(Z,K\subseteq Y\) for its coordinates.
The pulled-back weight has the following coordinates.

* In \(f(Z)\) take the positive sections that are constant there and their complex span.
  Take all characters agreeing with \(f(Z)\) on that span.
* For the other description take \(D(f(K))^\circ\).

These formulas are functorial and continuous in the observation topologies of (4).
For a trace on a von Neumann algebra \(\mathcal B\) the first coordinate is already \(f(Z)\).
Even a normal inclusion and a faithful normal semifinite weight need not have this property without traciality.
The direct image \(f(K)\) may also be too small, even for a state on \(M_2(\mathbb C)\).

### Recognizing the normal case

Call a state path of [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) normal if its state preserves the suprema of bounded increasing nets of positive elements whenever those suprema exist.
The section algebra has a faithful unital realization as a von Neumann algebra if and only if

* the normal state paths detect every nonzero positive element, and
* the closed norm ball of radius one in the sections is compact for pointwise evaluation by those states.

Use the actual slopes of the paths for pointwise evaluation.
In this case a weight is normal if and only if its cut in (3) contains the suprema of its bounded increasing nets.
Equivalently, for a given weight, its \(K\) is the positive saturation
\[
  D(S)^\circ,\qquad
  S=\{p(1/4)\mid p\text{ is a nonnegative finite multiple of a normal state path},
                              \ \varphi_p\le\varphi\}.
 \tag{5}
\]
Include the zero path, and take scalar multiples of functionals by rescaling the real path parameter.
The weight is faithful if its cut contains no nonzero ray and conversely.
For a normal weight, semifiniteness is equivalent to the existence in \(F\) of an increasing net of positive contractions with supremum one.
Traciality is equivalent to
\(a^*a\in D(K)\Longleftrightarrow aa^*\in D(K)\) for all sections \(a\).
These choices require neither a finite reference trace nor a faithful state.
Restriction along a normal unital \(*\)-homomorphism preserves normality, but may lose semifiniteness.

## Argument

### Reading the finite part

Given a weight let \(F\) consist of all positive elements of finite weight.
This is a hereditary convex cone by additivity and nonnegativity.
Its real span consists of differences of two such positives.
If a positive \(a\) equals \(b-c\) for \(b,c\in F\), then \(a\le b\), so \(a\in F\).
Consequently \(M=\operatorname{span}_{\mathbb C} F\) meets the positive cone exactly in \(F\), by taking real parts.
The weight extends first by differences to a real-linear functional on the real span and then to a Hermitian complex-linear functional \(\varphi_M\) on \(M\).
The difference is well defined by additivity and the complexification uses the direct decomposition into Hermitian and skew-Hermitian parts.

Now take
\[
           Z=\{x\in X\mid
               x(a)=\operatorname{Re}\varphi_M(a)/4\bmod\mathbb Z
                          \quad(a\in M)\}.
\]
It is nonempty by extension of characters in C2346, or just by real-linear extension on a vector space basis.
It is a closed coset of the annihilator of \(M\).
For \(a\notin M\), a real-linear extension of the specified real functional can take any value at \(a\), so \(a(Z)=\mathbb T\).
This gives exactly the two tests.

Conversely, from a coset satisfying the tests, (1) determines each finite value since equality modulo integers for all \(t\) forces equality of the slopes.
Applying this fact to sums and positive multiples gives additivity and homogeneity on \(F\).
The span and heredity assumptions ensure that a sum is finite exactly when both summands are, and positive scaling preserves this domain.
Thus extending by infinity gives a weight.
The coset consists of all characters extending its values on \(M\), by separation of closed subgroups in C2346.
These values are determined by (1), proving exact recovery.
When the mass at the unit is one, \(0\le a\le\|a\|1\) gives finiteness for every positive \(a\), so \(M=\mathcal A\).
The resulting singleton is exactly (2)–(3) of C2353 at size one, by the identification of states there and in [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks).
The two endpoint assertions follow by setting \(M=\mathcal A\) with zero functional or \(M=0\).

### Recovering addition from two convex sets

For a weight put \(D=\{\varphi\le1\}\) inside the positive cone.
It is hereditary and both it and its relative complement are convex.
We claim \(D(D^\circ)=D\), where the outer \(D(\cdot)\) means the operation of (2).
For \(a\ge0\) of finite mass greater than one, test with a real multiple between zero and one of \(\operatorname{Re}\varphi_M/4\) giving a value strictly above \(1/4\) and at most \(1/2\) at \(a\), extended to all sections and reduced modulo one.
For infinite mass take a functional vanishing on \(M\) with value \(1/2\) at \(a\).
Both characters belong to \(D^\circ\) and exclude \(a\).
The reverse inclusion is automatic.

Conversely write \(D=D(K)\) for data as in (2).
It contains zero and is closed on each ray.
Indeed, if \(t_0a\in D\) for \(a\ge0\), \(t_0>0\), then each character in \(K\) takes the segment \(ta\), \(|t|\le t_0\), into the arc of radius \(1/4\).
The resulting additive character of \(\mathbb R\) is continuous.
For \(|t|\le t_0/m\) all of its first \(m\) positive multiples stay in the arc, forcing absolute representative at most \(1/(4m)\), by the first multiple that would leave the arc.
This proves continuity at zero and the ray assertion follows by intersecting the closed conditions.
A ray meeting \(D\) only at zero is already closed there.

The gauge in (3) is now homogeneous and monotone, with cut exactly \(D\) by this ray closure.
Convexity of \(D\) makes it subadditive by taking two radii just above the two finite infima and using the convex combination weighted by these radii.
The subadditive bound is automatic if one infimum is infinite.
For the reverse inequality take \(s,t>0\) smaller than the respective gauges of \(a,b\).
Then \(a/s,b/t\) are in the complement, hence so is \((a+b)/(s+t)\).
Taking suprema proves superadditivity.
If a gauge is zero, use monotonicity instead.
Thus (3) is a weight and (2) ensures recovery of \(K\).

To check (4), the coset formula follows from (1) and the whole circle alternative.
For \(K\), the upper bound when \(0<\varphi(a)<2\) follows because \(ta\in D\) for every \(0\le t\le 1/\varphi(a)\).
Each tested circle character is continuous on that real line and therefore has a real slope as in C2351.
Its absolute slope is at most \(\varphi(a)/4\), since a larger one would leave the arc before the end of the segment.
For zero mass the entire ray is tested so all slopes vanish.
The other upper bound is automatic.
The separating extensions above, with scalar factor one for finite values through two and scaled to give \(1/2\) for larger values, attain these bounds.

Truncated real values at every positive rescaling determine the order and topology on \([0,\infty]\), since they continuously separate its points on this compact interval and any finite pair can be read without truncation at a sufficiently small scale.
Thus (4) gives the assertions about convergence and order, including equivalence with inclusion of \(K\) by (2)–(3).
The assertion about the fitting costs follows by (3) and item 1 of C1253, including infinite values.
For a distinction from the Vietoris topology on nonempty closed sets, take the weights \(t\mapsto nt\) on the positive scalars, \(n\to\infty\).
The cosets are singletons and the limiting weight gives the whole group.
No singletons can converge to it in that topology, since they cannot meet two disjoint nonempty open sets at once.

### Why direct image needs care

Precomposition gives a weight with finite positives exactly those \(a\ge0\) for which \(h(a)\) belongs to the original \(F\).
Constancy on \(f(Z)\) tests precisely this by the coset formula.
Every character in this direct image has the correct values on their complex span.
This proves the first transport prescription.
For the second, \(D(f(K))\) is precisely the inverse image of the cut within the positive elements, so (2) gives the prescription.
Both represent precomposition, hence respect identities and compositions and are continuous by (4).

More precisely, \(f(Z)\) already comprises all characters with the prescribed values on \(h^{-1}(M)\).
To see this, fix one character of \(Z\) and translate the assertion to annihilators.
A character on \(\mathcal A\) vanishing on \(h^{-1}(M)\) factors through \(h(\mathcal A)\) and vanishes on \(h(\mathcal A)\cap M\).
It extends by zero on \(M\), then by C2346 to the whole additive group of \(\mathcal B\).
Consequently the remaining issue is exactly whether \(h^{-1}(M)\) is spanned over \(\mathbb C\) by its positive elements.

Suppose \(\mathcal B\) is a von Neumann algebra and the weight tracial.
For any selfadjoint \(b\in M\), write \(b=u-v\) with \(u,v\) finite positive.
With \(w=u+v\) and the two spectral projections \(p,q\) of \(b\) for positive and negative values, we have
\[
           |b|=pbp-qbq\le pwp+qwq .
\]
Each term on the right is finite since \(\varphi(pwp)=\varphi(w^{1/2}p w^{1/2})\le\varphi(w)\), and likewise for \(q\).
Thus the positive and negative parts of \(b\) are finite.
Here we use the bounded spectral calculus in [AP18, Section 2.2](../literature/pdf/AP18.pdf#page=37).
Since positive and negative parts commute with \(h\) by continuous functional calculus, applying this to the images of the two Hermitian parts of any member of \(h^{-1}(M)\) proves the required spanning.
This proof does not need normality of the trace.

Here is failure for a faithful normal semifinite weight.
Use \(\mathcal B=\prod_{n\ge1}M_2(\mathbb C)\), the bounded product with the diagonal representation on the sum of the coordinate Hilbert spaces, and
\[
           \varphi(b)=\sum_{n\ge1}(n^2 b_{n,11}+n^{-2} b_{n,22})
                        \qquad(b\ge0).
\]
Use the subalgebra \(\mathcal A\) whose entries at each coordinate are in the span of the identity and the flip \(s=E_{12}+E_{21}\).
These are weak-operator closed algebras by their coefficient descriptions.
Increasing bounded positive suprema are taken coordinatewise, so inclusion is normal.
The weight is faithful by positivity in each matrix, normal as a sum of vector functionals and semifinite by the increasing finite-coordinate projections.
The same assertions hold on restriction.

Set \(b_n=n^{-2}s\) and \(w_n=\operatorname{diag}(n^{-4},1)\).
Both \(w+b\) and \(w-b\) are positive by their diagonal entries and zero determinants, and both are finite since \(\sum_n 2n^{-2}<\infty\).
Thus \(b\in\mathcal A\cap M\).
But for a positive \(a_n=\alpha_n I+\beta_n s\), one has \(|\beta_n|\le\alpha_n\).
Finite mass implies \(\sum_n n^2|\beta_n|<\infty\), which persists on the complex span of these finite positives.
It fails for \(b\).
Character separation now gives strict containment of the direct image in the coset for the restriction.

For the other coordinate take the diagonal subalgebra of \(M_2(\mathbb C)\) and the vector state \(\varphi\) of \((1,1)/\sqrt2\).
A character in \(K\) on the real space of Hermitian elements is the reduction modulo one of \(\ell/4\) for a real-linear functional \(\ell\) satisfying \(-\varphi\le\ell\le\varphi\) on positives.
Indeed the real slopes exist on every positive ray by the proof of (4), and differences give all Hermitian elements and force real linearity by uniqueness.
Each of \(\varphi\pm\ell\) is nonnegative and vanishes on the orthogonal rank-one projection.
By Cauchy–Schwarz after complex-linear extension it therefore vanishes on both off-diagonal matrix units in this vector basis as well.
Hence \(\ell\) is proportional to \(\varphi\).
On the diagonal subalgebra the real functional \(\operatorname{diag}(a,b)\mapsto(\operatorname{Re}a-\operatorname{Re}b)/2\) is bounded in absolute value by the restricted state on positives.
Its quarter modulo one is in the new polar, but cannot come from the old polar by the slope computation.

### Recognizing the normal structure

First suppose the algebra is a von Neumann algebra on a Hilbert space.
Every increasing bounded positive net converges strongly to its supremum.
Indeed its quadratic forms converge pointwise to a bounded positive form by polarization, defining a positive operator.
For each difference \(d\) between this operator and a term, \(d^2\le\|d\|d\) gives strong convergence.
Weak closure puts the limit in the algebra and the quadratic forms give leastness.
Vector states are thus normal and detect positives.
The norm ball is weak-operator compact by the closed coefficient description in a product of compact disks.
Every normal state is continuous there for this topology by the sum-of-vector-functionals characterization in [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals).
In fact the sum of the squared vector norms is one, so finite partial sums approximate the state uniformly on the ball.
This proves the two conditions.

For the converse take the direct sum of the GNS representations of the stated paths.
It is faithful since every nonzero \(a^*a\) is detected.
We use the representation and isometry results of [Con90](../audits/literature/Con90/readme.md#yin), Chapter VIII, Sections 4–5.
For a normal state \(\omega\) in the sense of the tests and any \(v\in\mathcal A\), the positive functional \(\omega(v^*\,\cdot\,v)\) is normal for those same nets.
For unitary \(v\) this follows by order isomorphism.
For \(v=\sum_j c_j u_j\) a finite combination of unitaries, if \(a_\alpha\uparrow a\), put \(d_\alpha=a-a_\alpha\).
Cauchy–Schwarz gives
\[
  \omega(v^*d_\alpha v)^{1/2}
            \le\sum_j |c_j|\omega(u_j^*d_\alpha u_j)^{1/2}\longrightarrow0 .
\]
This covers all \(v\), since a selfadjoint contraction \(x\) is the real part of \(x+\mathrm i(1-x^2)^{1/2}\).

Each such functional is zero or a multiple of one of the tested states.
By polarization every coefficient on cyclic vectors acted on by sections is therefore continuous for the specified topology on the ball.
Finite sums and uniform approximation of vectors there give all coefficients on the direct sum.
Thus its represented norm ball is weak-operator compact, hence closed.
By [AP18 U001](../audits/literature/AP18/Yin_U001.md#ap18-u001), the Kaplansky density theorem applies to this unital \(*\)-subalgebra, so its ball equals the ball of the weak-operator closure.
This proves the realization.

For a weight the equivalence of normality with the increasing closure of its cut follows by rescaling.
Indeed for \(a_\alpha\uparrow a\), if \(\sup_\alpha\varphi(a_\alpha)<s<\infty\), then \(a_\alpha/s\) lies in the cut and closure gives \(\varphi(a)\le s\).
Take the infimum, using monotonicity for the opposite inequality and for the case of infinite supremum.
For (5), \(D(S)\) consists of the \(a\ge0\) at which every dominated normal positive functional is at most one.
Here \(S\) includes all positive rescalings down to zero of each of its functional tests, so reduction modulo one loses no bound.
By homogeneity, equality with the original cut is equivalent to equality of the weight with the supremum of the dominated functionals.
This equivalence with normality is Haagerup's characterization in [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals).
It holds without any assumption of semifiniteness.
In particular C1253 identifies the same normal points by increasing approximation of both quadratic fits.

The faithfulness and trace tests follow by (3) and rescaling.
The test for semifiniteness of a normal weight is [Hia20, Definition 7.1(c)](../literature/pdf/Hia20--arxiv-v1.pdf#page=63).
Restriction of normal weights under maps preserving increasing bounded positive suprema preserves normality by composition.
For the loss of semifiniteness, restrict the counting trace on \(\ell^\infty(\mathbb N)\) to the constant scalars.
The trace is normal by its sum of vector functionals and semifinite by the finite-coordinate projections, while the restricted weight is infinite on every strictly positive scalar.
The general tests therefore cover infinite counting measure and arbitrary normal weights, including on types \(\mathrm{II}_\infty\) and \(\mathrm{III}\), with semifiniteness tested separately.

## Current assessment

[Selected decision](#decision-reviewed-weight-cosets-and-positive-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:34 |
| status | open |
| reason | The coset and cut tests, normal recognition and transport assertions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weight coordinates, transport, order and topology, normal recognition and boundary examples. |
| argument | [Argument](#argument) | Character extension, two convex sets, compressed ranges, restriction examples, compact ball and normal paths. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character extension and annihilator separation. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Paths, slopes and state normalization. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Arc polarity and normalized first level. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Unital selfadjoint specialization on the same spaces. |
| dependency | [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | State identification at scale one. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | The weight convention, items 1 and 3 on extended fitting, topology and increasing nets. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Definition 7.1 and Theorem 7.2(i),(iv),(vi), including arbitrary normal weights on a concrete von Neumann algebra. |
| dependency | [AP18 U001](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Kaplansky density for the represented unit ball. |
| support | [AP18, §2.2](../literature/pdf/AP18.pdf#page=37) | Bounded spectral calculus for the two sign projections. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Chapter VIII, continuous functional calculus, GNS and faithful representations. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products in the coefficient argument. |

### Decision reviewed-weight-cosets-and-positive-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-29T15:41 |
| status | proved |
| reason | I accept both representations of arbitrary weights, including their transport formulas, the tracial direct image criterion in von Neumann algebras and the normal recognition and boundary tests. Convergence is given by the bounded observations, with the Vietoris limitation proved above. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Weight coordinates, transport, order and topology, normal recognition and boundary examples. |
| argument | [Argument](#argument) | Character extension, two convex sets, compressed ranges, restriction examples, compact ball and normal paths. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Character extension and annihilator separation. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | Paths, slopes and state normalization. |
| dependency | [C2353](Yin_C_A2353_v1.md#decision-reviewed-polar-balls-and-probes) | Arc polarity and normalized first level. |
| dependency | [C2357](Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Unital selfadjoint specialization on the same spaces. |
| dependency | [C2361](Yin_C_A2361_v1.md#decision-reviewed-equations-and-trace-ranks) | State identification at scale one. |
| dependency | [C1253](Yin_C_A1253_v1.md#decision-reviewed-weights) | The weight convention, items 1 and 3 on extended fitting, topology and increasing nets. |
| dependency | [Hia20 U001](../audits/literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Definition 7.1 and Theorem 7.2(i),(iv),(vi), including arbitrary normal weights on a concrete von Neumann algebra. |
| dependency | [AP18 U001](../audits/literature/AP18/Yin_U001.md#ap18-u001) | Kaplansky density for the represented unit ball. |
| support | [AP18, §2.2](../literature/pdf/AP18.pdf#page=37) | Bounded spectral calculus for the two sign projections. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Chapter VIII, continuous functional calculus, GNS and faithful representations. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products in the coefficient argument. |
| review | [R2333](../audits/reviews/Yin_R_A2333_v1.md#finding) | Full independent review of the statement and argument, including all transport examples, normality and earlier source interfaces. |
