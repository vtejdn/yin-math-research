---
author: Yin
---
# Independent review of the finite kernel and logarithmic estimates in C2686

## Finding

At 2026-12-31T06:21 UTC an isolated agent for Yin, outside proof development, checked the whole statement and argument of C2686 v1 on the working revision of that date.
The agent received the mathematical texts identified below and the applicable rules, with no prior findings or development discussion.
The review covers the direct uses of the cited inputs and the scope of the consequences for A0006 v2.
It does not certify the full proof chain of C1114 or resolve the Task.

**Verdict.** Equations (1)–(5), their stated applications and the concentration example are valid with \(S=\operatorname{supp}Y\), the collected support.
The wording “supported on \(S\)” needs this reading for the auxiliary count in the setup and the automatic estimate at independent coordinates.
If it allows an arbitrary finite superset, the bound \(a_j\le b(2K)^{4j+1}/N\) is false.
In the shift group of the final example take \(Y=1\), \(K=1\), \(N>512\) distinct shifts \(w_x\), and \(S\) consisting of the identity and the \(N\) generators \(w_x g w_x^{-1}\).
The coordinate groups have pairwise trivial intersection, so \(b=1\) works, yet \(a_2=1>512/N\).
This also prevents deducing \(a_2\to0\) from independent coordinates and the coefficient bound alone with such supersets.
With the collected support, integrality gives \(|S|\le K\) and summing the word counts \((2K)^l\) for \(1\le l\le4j\) gives the claimed bound.
The estimates using the actual \(a_j\) and \(\alpha\) do not require this count.

**Trace comparison.** For fixed \(s\) the input cosets map injectively to output cosets, giving the row bound as well as the column bound, including after any coefficient homomorphism.
These bounds give operator norm at most \(K\) by applying the scalar row and column estimate to the norms of the vector components.
The disjoint output cosets give equality of the two squared Hilbert norms before taking any image.
Traciality and positivity of \(R\) permit the lower bound \(I-jT^*T/K^2\) inside the trace without commutation.
On a separated site each contributing row has a single label in that column, so the diagonal Gram entry is \(\sum_s|Y_s|^2\).
The upper bound \(P_j\le I-T^*T/K^2\) there and \(P_j\le I\) elsewhere leave at least \(D(\alpha\eta-j\epsilon/K^2)\) for the off-diagonal sum.

One forward step \(s\) and reverse step \(t\) from \(y\) to \(x\) give \(w_x^{-1}t^{-1}s w_y\).
Products telescope in this order, and two labels in one entry have quotient \(w_x^{-1}uv^{-1}w_x\) in \(H\).
Thus length \(4j\) tests the row \(x\), even for a comparison with an empty walk.
Outside the exceptional rows the one remaining label retains its entire coefficient norm under every image.
On each exceptional row the sum of squared entry norms in \(\ell^1\) is at most \(4^j\), since the absolute row sums of \(I-T^*T/K^2\) are at most two.
The trace pairs an entry with inverse Fourier labels in the reversed entry of \(R\), so the squared sum of the suprema is exactly \(M\).
Cauchy–Schwarz, squaring the positive part and dividing by \(D^2\) give (1), including \(M=0\).
No map on \(V\) or its von Neumann algebra is required.

**Spectral estimates.** The spectral measure of \(T_\rho^*T_\rho\) divided by \(N\) has mass one.
At and above \(K^2/\sqrt j\) the filter is at most \(\exp(-2\sqrt j)\).
Below that threshold each positive value costs at least \((\log j)/4\) in logarithmic deficit.
The integrated deficit on the positive part is \((1-\kappa_\rho)\log K-\mathcal P(T_\rho)/N\), which gives (2) also for infinite deficit.
The restriction to the disjoint input cosets is injective when \(Y\) is.
For \(Y^*\) the right coset \(H w_x^{-1}s^{-1}=H z_y^{-1}\) gives the adjoint entry with group factor \(w_x^{-1}s^{-1}z_y\) in C1474 (1).
Extra zero columns and independent unitary changes of representatives leave the positive singular measure unchanged.
In C1477 (1) the full rank is one, \(p=s=b=N\) in that claim's notation, and the positive log parts are finite.
The correction is zero, giving (3) by equality of the positive singular laws of each operator and its adjoint.
Substitution yields (4) with the stated sign and factor.

**Limits and applications.** For fixed \(j\), (1) with \(\Delta\le C\) forces the lower limit of the normalized filter trace to be at least \(1/(CK^4)\) by integrality, \(\alpha\to1\), \(\epsilon\to0\) and \(a_j\to0\).
With a common lower bound for \(\mathcal P(T_\rho)/N\), the two errors in (2) vanish on subsequently sending \(j\) to infinity.
For the numerical Gram matrix the product of its positive eigenvalues is a positive integer, including the empty product.
For a sofic image C451 applies to the square integral Gram matrix and gives \(2\mathcal P(T_\rho)\ge0\), uniformly.
The passage to \(J\) uses the identical regular actions on right cosets.
Rational elimination therefore gives the stated eventual dimension and permits clearing denominators.
In the varying-\(j\) alternative the positive part in (1) is eventually at least \(1/(2K^2)\), forcing \(\Delta>0\).
The resulting loss in (4) is at least \((\log j)/(16K^4\Delta)\) before the two vanishing errors, which proves divergence under the stated rates.

For projection \(R\) each omitted diagonal trace is at most one.
Distinct projected colors force separation whenever the map kills \(H\).
In C2575 the translate by \(x^{-1}y\) with \(x\in F\) different from \(y\) puts \(y\) in a nonidentity translate, so the two-edge walk in C2680 identifies every pair of parallel labels there.
This proves separation after collection, and the coordinate groups at distinct projected inputs give \(b=1\) as in C2682.
Coordinatewise maps commute with the shift.
Disjoint input cosets make the lifted kernel vector nonzero, and collecting its product by the original output rows gives zero even if projected outputs coincide.
For a torsion-free target the nonzero scalar has kernel trace strictly between zero and one, violating complex strong Atiyah and giving the conditional matrix consequence of C1114, possibly on a different group.
Finally the example has residual \(1-g^N\) at the sole occupied input, squared norm two and input mass \(N\).
All other numerical columns have disjoint two-point supports, so nullity stays one although the off-diagonal coefficients vanish.
The example indeed loses the separated mass.

**Sources.** The direct mathematical inputs below cover the non-elementary steps used here.
I found no missing external theorem in C2686.
The introductory comparisons use no additional proof input from C2682 or C2685.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2686 statement](../../claims/Yin_C_A2686_v1.md#statement) | Entire setup, estimates and consequences, with the support qualification above. |
| [Finding](#finding) | [C2686 argument](../../claims/Yin_C_A2686_v1.md#argument) | Whole proof, constants, image and scalar applications, limits and counterexample. |
| [Finding](#finding) | [C1474 section](../../claims/Yin_C_A1474_v1.md#a-whole-row-section) | Right coset indexing and formula (1) for the adjoint. |
| [Finding](#finding) | [C1477 bounds](../../claims/Yin_C_A1477_v1.md#two-finite-bounds) | First bound of (1) at full row mass. |
| [Finding](#finding) | [C451 sofic case](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Omitted-zero integral determinant bound on the image Gram matrix. |
| [Finding](#finding) | [C2575 section](../../claims/Yin_C_A2575_v1.md#the-full-section) | Labels, representatives and translate condition in the scalar realization. |
| [Finding](#finding) | [C2680 separation](../../claims/Yin_C_A2680_v1.md#separation-of-the-labels-and-sites) | Parallel edges on nonidentity translates and the position projection. |
| [Finding](#finding) | [C2682 coordinates](../../claims/Yin_C_A2682_v1.md#counting-repeated-coefficients) | Intersections of conjugated coordinate subgroups. |
| [Finding](#finding) | [C2682 promotion](../../claims/Yin_C_A2682_v1.md#promotion-from-shrinking-thresholds) | Scope of the projection comparison only. |
| [Finding](#finding) | [C2685 partition](../../claims/Yin_C_A2685_v1.md#a-partition-estimate) | Scope of the introductory comparison only. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free implication from failure of complex strong Atiyah. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention and distinction between individual and uniform divergence. |
