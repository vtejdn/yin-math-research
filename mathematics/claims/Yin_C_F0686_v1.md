---
author: Yin
---

# Scalar observations after adding arbitrary strictly expanding constant layers

<a id="statement"></a>
## Which coordinates remain controlled

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the finite equations (1)–(4)](Yin_C_F0679_v1.md#statement).
Keep the rational first tuple \(A\) strict and noisy, its repeated tuple \(I_p\otimes A\) with the trace row, the upper triangular systems and the two types of sites.
Now allow any of the prescribed lower strictly expanding tuples \(U^i\) to have zero noise.
Such a tuple has order one and nonzero drift by strict expansion.
Use the normalized tuple \((1,0,\ldots,0)\) there and keep it fixed.
Allow the other prescribed lower tuples to vary as before.
In particular the change of a lower drift by a small scalar linear combination of its noise matrices is allowed.

Write \(B_j,\ell\) for the first enlarged square system, \(D_j,T'\) for the second finite system, and \(Y,Z,u\) for the maps in (4) of the finite equations.
For any of these systems \(M=(M_j)\) put
\[
 K(M)=\bigcap_{j>0}\ker M_j .
\]
For \(B\) put \(N_0=0\) and define
\[
                 N_{a+1}=\{v:B_jv\in B_0N_a\text{ for all }j>0\},
             \qquad N=N_b,\quad b=\text{order of }B .                \tag{1}
\]
The following assertions hold with the same finite-exclusion and compact uniformity conventions.

1. The column construction, the coefficient identities (3) and (4), the weighted inequalities and the independence of the second system from the level and the free couplings all persist.
   Both systems have drift injective on their noise kernel, which intersects the kernel of their observation trivially.
   The dimensions of the noise kernels, their drift images and the kernels of the observations are constant.
   The second system and its projections depend continuously on the varying lower tuples.
   The three maps \(Y,Z,u\) have uniformly bounded left inverses.
   The map \(\pi_{K(D)^\perp}Y\) has kernel \(K(B)\) and is uniformly bounded below on its orthogonal complement.
2. The increasing spaces (1) have constant dimensions throughout these choices, \(N_{b+1}=N\), and \(B_0\) is injective on \(N\).
   Use the quotient system \(\bar B\) on the input modulo \(N\) and the output modulo \(B_0N\), writing \(P,Q\) for the two quotient maps in chosen coordinates, so
   \[
                         \bar B_j P=Q B_j .                           \tag{2}
   \]
   Then \(\bar B\) is square with jointly injective noises.
   Its maps and \(P,Q\) can be taken rational of bounded degree with uniform bounds, including bounded right inverses for \(P,Q\) and a bounded left inverse for the stacked noises on the quotient.
   An empty quotient is allowed.
3. In the [all-site estimate (2)](Yin_C_F0680_v1.md#statement) for \(B,\ell\) replace the recovered \(y\) on the left by \(P y\).
   The extra recovered space is in the corresponding quotient coordinates and has the same dimension bound \(C(1+\log n)(\dim U+\dim Z')\).
   Keep the right side unchanged, with the **original** equation \(B(z,W)y\) and observation \(\ell y\), the same allowed translations, sparse forces and extra spaces.
   Use the independence of the lower tuples from the off-diagonal entries and the level as in that estimate.
   In particular the recovered space is common to all levels, also with extra masked probe columns in the allowed application.

The quotient in (2) is only needed after the first finite-dimensional recovery.
In general the row \(\ell\) need not descend through \(P\).
The full equation error on the right in part 3 is important even when \(P\) has a kernel.

<a id="argument"></a>
<a id="scalar"></a>
## A scalar column with no noise

We check the new step of [the column construction (5)–(6)](Yin_C_F0679_v1.md#coupling) on a general old system with coefficient maps \(D_j:V\to H\), observation \(T':V\to L\), weighted gain and both kernel hypotheses.
For \(U=(1,0,\ldots,0)\) the map to be divided out in (5) becomes
\[
                   (v,w)\longmapsto
           (D_0v-w,D_1v,\ldots,D_gv,T'v).
\]
Its kernel is zero since \(K(D)\cap\ker T'=0\).
The first component can be changed arbitrarily by \(w\).
The quotient therefore identifies with
\[
           (H^g\oplus L)/\operatorname{ran}(D_1,\ldots,D_g,T')^{\rm col}
\]
where the displayed column map stacks the \(g+1\) images of one input.
Choose coordinate representatives in the last \(g+1\) components and zero drift representatives.
As in (6) use one added copy for each basis element, say \(h\) copies.
For the resulting system \(\widehat D,\widehat T\) the noise images have zero added output components.
Removing those zero components, the stacked map
\[
            (\widehat D_1,\ldots,\widehat D_g,\widehat T)^{\rm col}:
                       V\oplus\mathbb C^h\longrightarrow H^g\oplus L  \tag{3}
\]
is an isomorphism by construction.
In particular the enlarged noise kernel maps isomorphically to \(L\) by the observation.
The drift is injective on it, since the drift on the added output coordinates reads the added inputs unchanged and the old drift is injective on the old kernel.
These conclusions also hold for \(h=0\).

<a id="weighted"></a>
## The gain at the unobserved sites

We use [the same weighted test](Yin_C_F0679_v1.md#weighted), first with a general system \(D,T'\).
It is equivalent to taking **unprojected** image spans for both tests, with type-zero input \(E_0\) any space containing \(K(D)\), type-one input \(E_1\subseteq\ker T'\), and requiring strict gain unless \(E_0=K(D), E_1=0\).
Indeed adding \(K(D)\) to the original type-zero space leaves the noise images unchanged and adds the drift image \(D_0K(D)\) to the unprojected type-zero image.
Compared with the projected test the dimensions of type-zero input and output both increase by \(\dim K(D)\) by injectivity.
Conversely any such \(E_0\) is the sum of its intersection with \(K(D)^\perp\) and \(K(D)\).

Use this test on the enlarged tuple.
Intersect both input spaces with the old inputs, obtaining \(E_s\), and let \(F_s\) be the projections onto the added inputs.
Then \(E_0\) contains the old kernel since \(\widehat K\cap V=K(D)\), where \(\widehat K=K(\widehat D)\).
The old unprojected images \(G_s\) lie in the intersections of the enlarged images with the old outputs.
The projections of the enlarged images onto the added outputs are exactly \(F_s\).
Hence both enlarged dimension gains are at least the corresponding old gains.

If strict weighted gain fails, the old test must have \(E_0=K(D), E_1=0\), and each image intersection must equal the corresponding \(G_s\) because both weights are positive.
In particular the type-one image intersects the old output in \(G_1=0\).
Every enlarged noise image of either test input lies in this intersection.
Thus both inputs are in \(\widehat K\).
The type-zero space equals \(\widehat K\), and the type-one space is zero by (3).
This is the permitted exception, proving the new gain test.
For a noisy addition the original weighted argument already allows an old joint noise kernel.

<a id="exact"></a>
## Applications to adjacent finite systems

Use the [initial sequence (9)](Yin_C_F0679_v1.md#evaluation) and append the prescribed layers to all three terms.
At the scalar step the column map being divided out is injective on all three by the preceding argument.
Thus [exactness on the three enlarged coordinates](Yin_C_F0679_v1.md#exact) holds by the same proof.
In particular, after iteration, \(Y,Z,u\) are injective.
The pushes of arbitrary columns give (3) of the finite equations by the same unique decompositions.
No lower bound enters these pushes.

For the projected input map, \(Yv\in K(D)\) holds exactly when \(B_j v=0\) for all \(j>0\), by the noise equations in (4) and injectivity of \(Z\).
At a noisy addition the noise kernel stays the old one.
At a scalar addition its dimension is the observation target dimension by (3).
The observation columns are fixed throughout the variation of the lower tuples and the system dimensions are determined by the sizes and injectivity of the decompositions.
Thus the kernels and their drift images have fixed dimensions and vary continuously.
Use [the complement selection on regular compact sets](Yin_C_F0679_v1.md#iteration), using for (3) a fixed complement selected at the prescribed tuple values, at a generic level for the first system.
The second system has no level dependence.
This yields all bounds in part 1 by compactness, including the projected lower bound on the moving orthogonal complement.
For the first system its upper coefficients and observation columns can still be fixed exactly by the original coordinate choices, independent of the lower variations and of the free couplings.

<a id="successive"></a>
## Successive kernels in the first system

We compute the dimensions in (1) inductively over the appended layers.
The spaces are increasing by their definition and stabilize by the input dimension.
For a square system in this construction the drift is injective on every \(N_a\).
One way to see this is to use an invertible matrix substitution with auxiliary drift the identity as in [the finite trace construction](Yin_C_F0493_v1.md#minimum).
It exists for the initial tuple and all strict factors at regular points, and one can choose it simultaneously for the fixed finite list by passing to a common multiple of the orders and intersecting the nonempty determinant open sets.
It remains invertible on a compact set off finitely many levels after shrinking the neighborhoods of the lower tuples, since the system is triangular.
For \(v\in N_a\), every coefficient maps \(v\) into \(B_0 N_a\) by (1).
Applying the substitution to the amplification of \(N_a\) gives \(\dim N_a\le\dim B_0N_a\), which proves the assertion.

On appending a noisy factor, \(N_a\) is unchanged for every \(a\).
Indeed if this holds at \(a\) then the defining condition for \(N_{a+1}\) forces the added inputs to have all their diagonal noise images zero, hence to be zero by [the strict noise bound](Yin_C_F0424_v1.md#pairs).
For the initial repeated tuple every \(N_a=0\).

On appending a scalar factor as in (3), mark the new spaces with hats.
Write \(V,H\) for the old input and output.
We have
\[
        \widehat N_a\cap V=N_a,\qquad
             (\widehat B_0\widehat N_a)\cap H=B_0N_a.                \tag{4}
\]
The first equality at \(a=0\) holds by definition.
At every \(a\) the first gives the second because an added input is read unchanged on the added drift output.
The second at \(a\) gives the first at \(a+1\) by testing the old inputs in (1).
All new noise images are in \(H\).
Therefore under (3) the space \(\widehat N_{a+1}\) is the inverse image of
\((B_0 N_a)^g\oplus L\), giving
\[
                     \dim\widehat N_{a+1}=g\dim N_a+\dim L .
\]
This recursion establishes constancy at every step including repeated scalar additions.

The quotient maps in (2) are well defined since all coefficients take \(N\) into \(B_0N\).
The orders agree by drift injectivity there.
If all quotient noises kill \(Pv\), then \(v\in N_{b+1}=N\), proving joint injectivity.
For explicit rational choices construct bases for \(N_a\) successively from (1), using the linear equations \(B_jv=B_0v_j,\ v_j\in N_{a-1}\), with unique \(v_j\) when they exist.
Use coordinate complements for \(N\) and \(B_0N\), representing the quotients by the complementary coordinates in these bases.
At each step the ranks are fixed by the dimension calculation, so choose defining minors at generic levels for the prescribed lower tuples, discarding finitely many additional levels.
All these minors remain bounded away from zero on the compact set under sufficiently small variations.
The number of steps is fixed.
This proves the bounded degrees, uniform maps and right inverses.
The left inverse on the stacked quotient noises is uniformly bounded by compactness as well.

<a id="recovery"></a>
## Reading the quotient from the same observation

Use [the first inverse](Yin_C_F0680_v1.md#first) on the second system, with \(T'\) as observation and the ordinary sites and free ranges in that proof.
Part 1 supplies its precise hypotheses on the finite maps.
The second coefficients are determined by auxiliary information independent of the off-diagonal entries, and all required kernel dimensions are constant on the compact family.
Let \(\epsilon\) be the same sum of distances in (2) of the all-site estimate.
In [the application of the finite maps](Yin_C_F0680_v1.md#initial) use \(Y y_i\) on the observed sites retained for the first inverse and its projection off \(K(D)\) elsewhere.
Use the full equation and the original row \(\ell\).
After applying the inverse we recover \(\pi_{K(D)^\perp} Y y_i\) off the exceptional sites, modulo the stated span of the auxiliary images.
Since \(P\) kills \(K(B)\), part 1 gives a uniformly bounded linear map taking this vector to \(P y_i\).
Take the span over the constant channel units at this step.
Thus (3) of the all-site estimate holds for \(Py\) with the original error \(\epsilon\) and dimension \(O(\dim U+\dim Z')\), where \(U,Z'\) are the original additional spaces in the equation and observation.

For [the exterior recovery](Yin_C_F0680_v1.md#exterior) use the ordinary equations for \(\bar B\) on \(Py\), obtained by applying \(Q\).
The original translations and sparse forces remain allowed, and the extra equation space can be replaced by the sum of its images under the fixed channel matrix units into the quotient, of dimension \(O(\dim U)\).
The error is at most \(C\epsilon\) by (2).
There is no use of the observation or of the discarded coordinates in these steps.
All hypotheses on the quotient noises are now available.
The inverse rows and shrinking sets are independent of level and the last recovery uses the same fixed input pair consisting of the initial approximation and an element of the enlarged extra equation space.
The [coefficient count after iteration](Yin_C_F0680_v1.md#dimension) applies by the rational bounds in part 2.
This proves part 3, with error \(e^{C(\log n)^2}\epsilon\), including the cases of no extra directions or vanishing couplings to added columns.

<a id="example"></a>
## Two consecutive noiseless factors

Take \(p=g=1\) with tuple \((z,1)\) and trace row \(1\), and append the noiseless scalar twice.
In the first enlargement (3) take zero noise column and observation one, and in the second take noise column \(e_2\) and observation zero.
Indeed the new column at each step completes the old noise and observation columns to a basis.
The first system after both steps is
\[
           B_0=\operatorname{diag}(z,1,1),\qquad
           B_1=\begin{pmatrix}1&0&0\\0&0&1\\0&0&0\end{pmatrix},
               \qquad \ell=(1,1,0).
\]
Here \(N_1=\mathbb C e_2\) and \(N_2=N=\operatorname{span}(e_2,e_3)\), so a single kernel removal leaves a further unobserved noise direction.
On any ordinary set containing a sparse source site outside the observation set take an input supported at that site with arbitrary second coordinate and no others.
The equation has only the allowed sparse output and the observed scalar is zero on the observation set.
Thus a bound in part 3 for the full input in place of \(Py\) would fail even with zero additional spaces.

## Current assessment

[Selected decision](#decision-successive-kernels-reviewed)

## Assessment history

### Decision successive-kernels-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:31 |
| status | open |
| reason | The scalar enlargement gives an isomorphism for the stacked noises and observation. The successive kernels and use of the quotient after the first finite test await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Noiseless layers](#statement) | All three assertions on the enlarged systems, the successive quotients and the original right side in all-site recovery. |
| argument | [Scalar enlargement](#argument) | Whole argument including the gain test, exact sequence, dimension calculation and exterior estimate on the quotient. |
| support | [Successive kernels](#successive) | Constant dimensions and uniform quotient coordinates. |
| support | [Example](#example) | Two added scalar layers and failure of a bound on the entire input. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation on singular samples. |
| dependency | [the finite equations (1)–(4)](Yin_C_F0679_v1.md#statement) | Original tuples, maps, weighted inequality and compact conventions. |
| dependency | [all-site estimate (2)](Yin_C_F0680_v1.md#statement) | Original array hypotheses and the estimate with its exact right side. |
| dependency | [the column construction (5)–(6)](Yin_C_F0679_v1.md#coupling) | Column representatives and pushforward. |
| dependency | [the same weighted test](Yin_C_F0679_v1.md#weighted) | Test on the old inputs and all noisy additions. |
| dependency | [initial sequence (9)](Yin_C_F0679_v1.md#evaluation) | The three initial systems at two adjacent orders. |
| dependency | [exactness on the three enlarged coordinates](Yin_C_F0679_v1.md#exact) | Preservation under adding representatives. |
| dependency | [the complement selection on regular compact sets](Yin_C_F0679_v1.md#iteration) | Choices at the generic level and uniform neighborhoods. |
| dependency | [the finite trace construction](Yin_C_F0493_v1.md#minimum) | Invertible amplified substitution for each strict type. |
| dependency | [the strict noise bound](Yin_C_F0424_v1.md#pairs) | Jointly injective noise maps on a noisy strict layer. |
| dependency | [the first inverse](Yin_C_F0680_v1.md#first) | Inverse outside a small set for the second finite maps. |
| dependency | [the application of the finite maps](Yin_C_F0680_v1.md#initial) | Projection off the finite common kernel and fixed channel directions. |
| dependency | [the exterior recovery](Yin_C_F0680_v1.md#exterior) | Inverse on the previously omitted sites, applied to the quotient. |
| dependency | [coefficient count after iteration](Yin_C_F0680_v1.md#dimension) | Counting rational coefficient images over the levels. |

### Decision successive-kernels-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:39 |
| status | proved |
| reason | The independent review verifies the full weighted test after a scalar extension, the rank recursion for all successive kernels, and recovery after quotienting with the unmodified equation and observation. The two-layer example excludes recovery of the full input under these hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Noiseless layers](#statement) | All three assertions on the enlarged systems, the successive quotients and the original right side in all-site recovery. |
| argument | [Scalar enlargement](#argument) | Whole argument including the gain test, exact sequence, dimension calculation and exterior estimate on the quotient. |
| support | [Successive kernels](#successive) | Constant dimensions and uniform quotient coordinates. |
| support | [Example](#example) | Two added scalar layers and failure of a bound on the entire input. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation on singular samples. |
| dependency | [the finite equations (1)–(4)](Yin_C_F0679_v1.md#statement) | Original tuples, maps, weighted inequality and compact conventions. |
| dependency | [all-site estimate (2)](Yin_C_F0680_v1.md#statement) | Original array hypotheses and the estimate with its exact right side. |
| dependency | [the column construction (5)–(6)](Yin_C_F0679_v1.md#coupling) | Column representatives and pushforward. |
| dependency | [the same weighted test](Yin_C_F0679_v1.md#weighted) | Test on the old inputs and all noisy additions. |
| dependency | [initial sequence (9)](Yin_C_F0679_v1.md#evaluation) | The three initial systems at two adjacent orders. |
| dependency | [exactness on the three enlarged coordinates](Yin_C_F0679_v1.md#exact) | Preservation under adding representatives. |
| dependency | [the complement selection on regular compact sets](Yin_C_F0679_v1.md#iteration) | Choices at the generic level and uniform neighborhoods. |
| dependency | [the finite trace construction](Yin_C_F0493_v1.md#minimum) | Invertible amplified substitution for each strict type. |
| dependency | [the strict noise bound](Yin_C_F0424_v1.md#pairs) | Jointly injective noise maps on a noisy strict layer. |
| dependency | [the first inverse](Yin_C_F0680_v1.md#first) | Inverse outside a small set for the second finite maps. |
| dependency | [the application of the finite maps](Yin_C_F0680_v1.md#initial) | Projection off the finite common kernel and fixed channel directions. |
| dependency | [the exterior recovery](Yin_C_F0680_v1.md#exterior) | Inverse on the previously omitted sites, applied to the quotient. |
| dependency | [coefficient count after iteration](Yin_C_F0680_v1.md#dimension) | Counting rational coefficient images over the levels. |
| review | [Independent review](../audits/reviews/Yin_R_F0690_v1.md#finding) | Independent review of the extension to noiseless factors, quotient recovery and the two-layer example. |
