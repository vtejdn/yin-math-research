---
author: Yin
---

# Scalar observations with both noisy and noiseless lower layers

## Finding

On 2026-12-27T04:37 UTC an isolated agent working for Yin independently reviewed the full statement and argument of [the candidate](../../claims/Yin_C_F0686_v1.md#decision-successive-kernels-candidate), including the example.
The reviewer had no role in development and received the fixed candidate, its listed mathematical inputs and Task scope, with access to applicable rules and necessary linked definitions and source facts.
No development discussion, author defense or prior review finding was used.

**Verdict.** All three assertions hold at the stated scope.
I found no unresolved step or missing source for this extension.
I checked the cited finite and probabilistic arguments at their uses here, taking the underlying matrix substitution and random array estimates as established inputs without a new audit of their original sources.
This finding covers recovery of the quotient with the full equation and scalar observation on the right.
It makes no determination of convergence or of the choice of evaluation at singular samples in the Task.

### The two kinds of columns

With zero noise every line has image of dimension at most one, so strict expansion forces order one and a nonzero drift.
For the normalized scalar the free output variable eliminates the entire drift coordinate in the column quotient.
The remaining old column map is injective by \(K(D)\cap\ker T'=0\).
Completing its columns in \(H^g\oplus L\) gives exactly \(h=g\dim H+\dim L-\dim V\) added coordinates.
The enlarged stack is bijective, including when \(h=0\).
Its inverse takes \(0\oplus L\) onto the new noise kernel.
An element there killed by the drift has zero added component and hence vanishes by old drift injectivity.

In the unprojected test, adjoining the noise kernel to the type-zero input increases the input dimension by \(\dim K(D)\).
The unprojected output contains \(D_0K(D)\) and projects onto the original image, so its dimension increases by the same amount.
The type-one image and the noise spans remain unchanged.
For a scalar addition the difference between the new and old gains at type \(s\) is exactly
\[
       \dim(\widehat G_s\cap H)-\dim G_s\ge 0,
\]
since both added projections have dimension \(\dim F_s\).
Failure of strict gain requires the old exception and equality in both differences, even if an individual gain could have been negative.
All the enlarged noise images of both inputs lie in \(\widehat G_1\cap H=0\), leaving only the permitted pair by the stack isomorphism.

For a noisy addition the added diagonal noises have trivial common kernel and span the added output on each copy.
The old kernel and its drift image persist, so the type-zero projection acts identically on the added outputs.
Failure of strict gain for a nonzero test would force zero old intersections for both inputs and images and equality in the two projected dimension bounds.
Strict amplification and the shared noise images then force tensor subspaces with the same nonzero multiplicity space.
The type-one input and image would be graphs over those subspaces, giving a vanishing class of a nonzero combination of representatives.
This contradiction still works after any preceding scalar layers.

### Exactness and uniformity

The initial repeated tuple has strict weighted gain because its nonzero full-coefficient equality spaces cannot lie in the trace kernel, and the noises are jointly injective.
At the adjacent row orders the increments \(p^2,p^2,1\) match the three evaluation ranks, and evaluation kills the images of multiplication by \(w-z\).
Both row duals satisfy the required kernel and gain tests at sufficiently large orders.
At each subsequent step the column boundary is injective on all three systems.
Exactness of the boundary domains and targets therefore gives exactness of their cokernels.
Uniqueness of decomposition preserves composition, so the triangular enlarged maps with these diagonal sequences still form an exact sequence.
Pushing the arbitrary columns through the same decompositions uses no division by a free coupling.

Fixed coordinate complements at generic levels require only finitely many nonzero rational determinants.
Their lower bounds on a regular compact set persist in sufficiently small closed neighborhoods of the prescribed noisy layers.
The scalar layers remain fixed.
Observation columns stay fixed and the kernel dimension either persists or becomes \(\dim L\), giving continuous projections also for the drift images.
The second system uses no level or free coupling.
Exactness supplies the three injections, and \(D_jY=ZB_j\) with \(Z\) injective gives \(\ker(\pi_{K(D)^\perp}Y)=K(B)\).
The fixed ranks give the required uniform lower bounds by compactness.

### The successive quotients

The increasing filtration stabilizes by step \(b\).
Every coefficient takes \(N_a\) into \(B_0N_a\), so the common invertible substitution on the amplification forces drift injectivity there.
Repetition to a common size and intersection of finitely many determinant open sets suffice, since triangular invertibility depends only on the diagonal blocks.
As a separate check, nonshrinkage itself passes through a triangular extension by intersecting the input with the old space and projecting to the added space.
Applying it to \(N_a\) gives the same dimension inequality.

At a noisy extension the added coordinates of \(\widehat N_{a+1}\) vanish inductively by joint noise injectivity.
At a scalar extension the identity on the added drift outputs gives the second intersection in (4) from the first, and testing old vectors gives the first intersection at the next step.
The noise images lie in the old output, so the stack identifies \(\widehat N_{a+1}\) with \((B_0N_a)^g\oplus L\).
This proves the asserted rank recursion even for consecutive scalar layers.
The homogeneous equations \(B_jv=B_0v_j\) with \(v_j\in N_{a-1}\) have unique auxiliary vectors for each \(v\in N_a\) by drift injectivity on \(N_{a-1}\).
Thus their nullity is exactly \(\dim N_a\), giving fixed ranks for rational elimination and the same finite-exclusion argument for coordinate complements.
In these coordinates \(P,Q\) have bounded right inverses and \(\bar B_jP=QB_j\).
The common quotient noise kernel is \(N_{b+1}/N_b=0\), giving uniform lower stretch on every nonempty quotient.

### Recovery on all ordinary sites

For the stated array and omission hypotheses, condition on the independent auxiliary data, fixing one second system across all levels.
The weighted gains have a positive minimum over the finitely many admissible rank lists and two weight endpoints.
Continuity of the projections and compactness of the test planes at fixed dimensions preserve a positive margin for sufficiently small eigenvalue thresholds, since every positive eigenvalue of a limiting test is eventually counted.
The first inverse thus applies with the same free columns and exceptional set construction.
On the retained observed subset use \(Yy_i\), and elsewhere on the retained sites project it off \(K(D)\).
The noise terms are unchanged and the lost drift is removed by the type-zero projection.
The identity multiplier supplies the missing columns, the sparse outputs are omitted, and the observed rows still give \(u\ell y_i\).
This step uses the full equation before applying \(Q\).

Write \(M=\pi_{K(D)^\perp}Y\).
The bounded map \(PM^\dagger\) sends \(My_i\) to \(Py_i\) since \(K(B)\subseteq N\).
Taking spans over channel matrix units for the images of \(U,Z'\) before the inverse and for \(PM^\dagger\) after projection yields one initial space of dimension \(O(\dim U+\dim Z')\).
The inverse norm bound gives error \(O(n^2\epsilon)\) for the original sum of distances \(\epsilon\).
This requires no rational dependence of the orthogonal projections.

Now \(Q\) preserves the allowed translation and sparse ranges in the new channels and sends \(U\) into the span of its channel images of dimension \(O(\dim U)\).
The projected equation error is bounded by \(C\epsilon\).
Both exterior row selections miss the sparse forces, using the reserved rows in the first range and adjoining the sparse support to the test set in the second.
Extra independent columns vanishing on the reserved interval leave the first test unchanged and cost only the allowed additional dimension in the second.
For the allowed signed conjugate arrays the two orientations in the translation space and the prescribed conjugation closure preserve these tests.
Applying the exterior estimate to the inverse and a sufficiently large multiple of the kernel projection leaves fewer than \(\lceil |R|/2\rceil\) exceptional sites at each nonempty step.
On the other sites the kernel projection has zero rows, so the inverse recovers the stacked inputs there with all choices independent of level.
The bounded left inverse of the quotient noises gives the same error recurrence \(C n^6(\epsilon+\delta)\), hence the factor \(e^{C(\log n)^2}\).
For each fixed minor formula the iteration is linear in a single pair of initial vectors, with common denominator and numerator degrees \(O(1+\log n)\) after clearing denominators.
The finitely many formulas therefore give the claimed common dimension bound, including zero extra spaces.
An empty quotient needs no exterior step.

### The example

The first extra column completes \((1,1)\) by \((0,1)\), and the second completes the plane \(\{(x,0,x+y)\}\) by \((0,1,0)\).
Thus \(B_1e_2=0\), \(B_1e_3=e_2=B_0e_2\), and the displayed \(N_1,N_2=N_3\) follow.
At a permitted sparse site outside the observation set, a nonzero \(e_2\) input has only a sparse equation output and zero restricted observation.
With both extra spaces zero the dimension bound forces the recovered space to vanish, disproving the proposed full-input strengthening.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0686_v1.md#statement) | All three assertions, allowed variations, exclusions and uniform recovery with the original right side. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0686_v1.md#argument) | Whole proof from the scalar column to the all-site estimate and example. |
| [Finding](#finding) | [Successive kernels](../../claims/Yin_C_F0686_v1.md#successive) | Rank recursion, stabilization, drift injectivity and rational quotient maps. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0686_v1.md#example) | Both columns, the residual kernel and the sparse obstruction. |
| [Finding](#finding) | [Singular evaluations](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation and limits of the application only. |
| [Finding](#finding) | [Finite equations](../../claims/Yin_C_F0679_v1.md#statement) | Initial tuple, triangular couplings, weighted inequality and map requirements. |
| [Finding](#finding) | [All-site estimate](../../claims/Yin_C_F0680_v1.md#statement) | Array, preparation, auxiliary independence, orientations, error and simultaneous scope. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_F0679_v1.md#coupling) | Boundary injectivity, representatives and arbitrary pushes. |
| [Finding](#finding) | [Gain](../../claims/Yin_C_F0679_v1.md#weighted) | Noisy step with a possibly nonzero old kernel. |
| [Finding](#finding) | [Initial sequence](../../claims/Yin_C_F0679_v1.md#evaluation) | Dual systems, evaluation and adjacent orders. |
| [Finding](#finding) | [Exactness](../../claims/Yin_C_F0679_v1.md#exact) | Cokernel sequence and induced system maps. |
| [Finding](#finding) | [Complements](../../claims/Yin_C_F0679_v1.md#iteration) | Fixed choices on regular compact sets. |
| [Finding](#finding) | [Matrix substitution](../../claims/Yin_C_F0493_v1.md#minimum) | Amplified invertibility for strict diagonal types. |
| [Finding](#finding) | [Strict noise bound](../../claims/Yin_C_F0424_v1.md#pairs) | Trivial common noise kernel and spanning noise images. |
| [Finding](#finding) | [First inverse](../../claims/Yin_C_F0680_v1.md#first) | Compact family, projections and omitted columns. |
| [Finding](#finding) | [Initial recovery](../../claims/Yin_C_F0680_v1.md#initial) | Full equation and observation before the bounded quotient decoder. |
| [Finding](#finding) | [Exterior recovery](../../claims/Yin_C_F0680_v1.md#exterior) | Both row ranges, masks, inverse rows and error recurrence in quotient coordinates. |
| [Finding](#finding) | [Dimension count](../../claims/Yin_C_F0680_v1.md#dimension) | Fixed input pair, rational formulas and common image span. |
