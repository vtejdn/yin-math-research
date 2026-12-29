---
author: Yin
---

# Independent review of the Gram determinant bound and its equality cases

## Finding

At 2026-12-29T18:59 UTC I found the full statement and argument of [C2416 v1, initial decision](../../claims/Yin_C_A2416_v1.md#decision-initial) valid under the stated hypothesis \(D(G*\mathbb Z)\).
I reviewed the proposal for Yin as a separate agent with no role in developing the proof.
I read the fixed proposal and the mathematical inputs listed below without prior review findings, development discussions or author defenses.

**Heights and coefficients.**
The right coset decomposition preserves the singular laws, supports and relative inverses, so the determinant sign and the specified height restrict to \(G\).
In particular C516 applies after zero padding and clearing denominators.
The graph estimates of C2401 allow torsion and require no moment bound.
Integral coordinate maps assemble and extract entries, so vanishing of \(q\) passes in both directions between a matrix and its entries.
The inverse estimate applies when the omitted-zero logarithm also vanishes.
In (6) the graph embedding sends the kernel \(K\) isometrically to \(K\oplus0\) and sends its orthogonal complement in \(W\) orthogonally to this block.
Thus the embedding logarithm on \(W\) is exactly the one canceled by the last-coordinate observation on its support, with the original trace.
Taking \(W\) full gives the sign used for scalar integrality.
Any finite set of rational regular expressions uses a finitely generated subgroup inheriting \(D\), so C2404 gives rational scalar relations even for arbitrary \(G\).
For a scalar in \(\mathcal I\) of reduced denominator \(b\), the logarithm of the resulting Bézout combination \(1/b\) is \(-\log b\), forcing \(b=1\).

**The two rank cases.**
Coefficient conjugation fixes rational expressions and their relative inverses, so \(J\) is real.
Condition (4) checks every proper nontrivial scalar subspace in two coordinates.
The kernel has dimension \(1-r\), hence contributes \(H(r)/2\) after doubling the height inequality.
C692 gives the remaining \(H(r/2)\) for the real metric of determinant one.
The metric change and its inverse on the image are bounded in the ambient algebra, so the support logarithms add without evaluating a height on the changed image.
The squared singular values have total integral \(2\sqrt{\det J}\) on mass \(r\).
The chord estimate following (7) is strict for \(0<r<1\).
At determinant one we therefore have \(r=1\), and strict concavity of the logarithm forces the squared singular values to equal two almost everywhere.
Faithfulness gives (8) and boundedness of both entries.

Two distinct lines with intersections of dimension greater than \(r/2\) would give a sum of dimension greater than \(r\) inside the image.
To compute the rank of a linear form on this image, use the graph equations of C837 with a common input and append the weighted output row.
Both ordinary ranks in the difference are invariant by C476, including under embeddings moving algebraic slopes.
No adjoint of the weights occurs, so uniqueness forces a rational line.
After the integral basis change the joint kernel still has dimension \(1-r\), giving rank \(y\) on \(K=\ker X\).
The height of \(K\) cancels in the sum of the two observations, while right multiplication by \(P_K\) is an orthogonal projection killing \(X\).
In (9) the separate lower bound on \(\mathcal P(X)\) has positive multiplier \(2(1/x-1/y)\).
The two denominators in the derivative estimate sum to two, giving a lower bound \(4y\) for the subtracted logarithms, at least \(2y/(1-x)\).
The endpoint \(x=1-y\) gives zero difference and at \(x=y\) the weighted arithmetic mean of \(u,1+u\) is one, with \(u=0\) handled by continuity.
Thus (9) is strictly greater than one since \(0<x<1/2\).

**Rigidity.**
Translating any nonzero coefficient of an element of norm at most one makes its centered norm strictly less than one.
Equation (10) and scalar integrality then give a signed group element.
At equality in (10), (8) gives an isometry, hence a unitary in the finite algebra.
When \(T+T^*\) is scalar, integrality of \(2a\) and \(1+a^2\) forces \(a\) integral.
Otherwise (11) gives a unique expansion in an independent pair and therefore rational coefficients.
The centered Bézout combination is \((U+U^*)/b\).
Equality at \(b=2\) forces \(U=U^*\), contradicting scalar integrality of \(1-a^2\).
This verifies (12), including the scalar case.

For the reduced integral basis, \(1=\alpha\beta-\gamma^2\ge3\alpha^2/4\).
The case \(\alpha=1\) reduces to (12) with \(\gamma\) integral and at most \(1/2\).
For \(\alpha>1\) the real Gram matrix is unchanged by taking adjoints, giving both operator identities used in (13).
Traciality gives \(\|X^*Y\|_2^2=2-\tau((X^*X)^2)=1-\|A\|_2^2\).
The norm test applies to the bounded nonscalar \(S^*S\), so \(v\ge\sqrt3/2\).
On \([\sqrt3/2,1]\) the bound \(v/\sqrt3+\sqrt{1-v^2}\) decreases from one.
Hence (12) would give integral trace in \((2,4/\sqrt3]\), impossible.
Unimodular changes preserve the determinant in the converse direction.

**Lists and arithmetic.**
Adding any nonzero positive semidefinite summand to a positive definite Gram matrix strictly increases its determinant.
In the remaining case rational dependence and Bézout give primitive integral columns with factors still in \(\mathcal I\cap L^2\).
Each nonzero squared minor contributes at least one, and any third nonzero column contributes another minor with one of an independent pair.
This yields exactly the stated coordinate basis cases.
Only finitely many Fourier coefficients can have modulus at least \(1/2\), so rounding away from \(g\) and translating makes the sum in (2) the centered squared norm.
Equation (12) rules out even equality for a nonintegral element.
The column and adjoint column bounds for a contraction give the asserted row and column restrictions.
Minimality of \(m\) supplies a common nonzero residue to omit.
The remaining \(N_p-1\) nonzero residues each contribute mean \(1/4\) for \(p=2\) and \((p+1)/(12p)\) for odd primes, giving (3) with the strict inequality preserved.

**Sources and limits.**
I found no missing substantive source for the argument at these interfaces.
I used the eight proved inputs below at their stated scopes without reauditing their proofs or underlying sources.
This finding covers neither the introductory comparison with sofic groups nor completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2416 statement](../../claims/Yin_C_A2416_v1.md#statement) | All hypotheses, ring operations, pair and list bounds and equality, rounding, contractions and residue counts. |
| [Finding](#finding) | [C2416 argument](../../claims/Yin_C_A2416_v1.md#argument) | Whole proof, including both entropy cases and all equality and arithmetic deductions. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Height existence, restriction and integral observations. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Scalar entropy and the two-coordinate metric under (4). |
| [Finding](#finding) | [C2401](../../claims/Yin_C_A2401_v1.md#decision-reviewed-two-nullities) | Vanishing of the graph quantity, matrix operations and graph adjunction in (6). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic tails on the rational regular closure. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Additivity on supports and trace conventions in (6) and (7). |
| [Finding](#finding) | [C2404](../../claims/Yin_C_A2404_v1.md#decision-reviewed-varying-subgroups) | Rational scalar relations over one subgroup. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Part 2 for embeddings of the line coefficient field. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated graph systems and ordinary rank differences. |
