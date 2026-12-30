---
author: Yin
---

# Independent review of the tensor substitution bound in C2612 v2

## Finding

At 2026-12-30T21:25 UTC I independently checked the entire statement and argument of C2612 v2 for Yin.
I worked in an isolated agent context outside proof development, with the fixed mathematics, the direct inputs below, the Task contract and the applicable rules.
I used no development discussion, earlier version or prior verdict on this claim.
I find the inequalities, all three sufficient conditions for equality of ranks and the implications for integral inputs valid.

### The two trace conventions and the mixture

The separate sign hypotheses suffice for the use of C516.
Its positive tail bound uses an integral comparison matrix, whose negative logarithmic part is finite by padding to a square and applying the sign bound.
The HS07 ring property then applies after each trace-preserving tensor inclusion and after finite matrix amplification.
C1505 (6) bounds the positive logarithmic moment of each Brown probability by the corresponding singular moment.
Dividing each internal trace by \(k_i\) produces precisely the probability used in the product, while summing over the outer columns retains their full dimension.

For any allowed height, C2610 gives equal masses on each conjugate orbit and \(0\le A_i\le\beta_i<\infty\).
In the probability law the orbits contribute \(A_i/k_i\) to the mean of \(w_i\).
Only when \(M_i>0\) does the continuous law have a weight \(M_i/k_i\) multiplying the cost \((\beta_i-A_i)/M_i\) from C2610 (3).
In particular the purely atomic mean is \(A_i/k_i\), with no need for equality of \(A_i\) and \(\beta_i\).
All continuous components retained this way have conjugation symmetry, finite logarithmic moment and the full scalar tests of C2609.
C2611 (2) applies with the original degree bounds and the independent orbit choices, including the cases with no continuous or no atomic coordinates.
The costs are constant almost surely within each component, so multiplying by its actual mean rank and summing gives exactly the weighted rank integral in (1).
The positive part is integrable by the polynomial norm bound.
On each component the negative part is bounded in integral by the positive part plus the cost times mean rank.
The costs times mean ranks, weighted by component probabilities, sum to at most \(\rho\sum_i d_i\beta_i/k_i\), justifying countable summation even for unbounded coordinates.

### Comparison of the singular laws

Tensor inclusion preserves the shifted singular laws of the invariant restriction and the complementary compression.
Uniqueness in C1505 therefore lifts each coordinate projection, and their meets across distinct factors have product trace.
C1510 gives the required product law and common flags.
The extension of C1521 to unbounded inputs uses the measure bound of C1508 correctly.
For a bounded diagonal coefficient \(V\), the step approximants \(V_m\) converge in measure by trace square norm convergence.
Their block coefficients belong to the separate first factor, so they commute with the second-factor blocks of \(d_m(Q_i)\).
Consequently both products in \([d_m(Q_i),V-V_m]\) vanish in measure by uniform boundedness in measure of \(d_m(Q_i)\).
This proves membership of \([Q_i,V]\) in the triangular ideal.
Centrality of the flag algebra modulo the ideal and commutation of the original tuple also give the required commutators with every \(N_j,T_j,Q_j\).

The padded normal-coordinate substitution \(Y\) is affiliated to the matrix algebra over \(M\bar\otimes D\).
Finiteness gives equivalent complements to its polar supports, hence a bounded unitary in that same algebra with \(VY=|Y|\).
After moving a chosen \(Q_i I\) to the left in each difference term, C1508 (2) removes the ideal error.
For each application of (3) the amplified factor has Brown probability \(\delta_0\) and commutes modulo the ideal with both the residual product and the remaining sum.
It follows that \(VX\) has the Brown law of \(|Y|\).
Applying C1505 (6) with exponent one at every scale and restoring the summed outer trace gives the comparison in (2).
The bounded spectral boxes used for \(Y\) reduce it, so the trace identities on the boxes exhaust its singular law and integrate each logarithmic part separately.

The majorant \(1+\log^+s\) for the scaled positive logarithm is integrable and the pointwise limit is \(\mathbf 1_{\{s>0\}}\).
Thus \(\operatorname{rk}X\ge\operatorname{rk}Y=h\).
At an interior cut choose \(t>0\) so the singular mass strictly above \(t\) is at most \(h\) and the mass at or above \(t\) is at least \(h\).
The excess over \(\log t\) then integrates exactly over the strict upper tail, including when a tie is split.
At zero mass the excess tends to zero as \(t\to\infty\).
At full positive rank the expression integrates \(\log\max(s,t)\) on \(s>0\), decreasing to the omitted logarithm even if the negative part diverges.
These checks justify the infimum formula and its direction in (1), including zero rank and rectangular padding.

### Equality of ranks and limits of the sign assertion

After fixing any chosen atoms, the remaining independent atomless coordinates avoid each proper polynomial zero set by induction on the number of variables.
Thus C1512 identifies the conditional almost sure rank with the remaining scalar maximum.
Its upper bound for a commuting affiliated substitution follows from the translation argument without a diffuseness requirement on that substitution.
With no variables left, the rank is simply the constant rank.

By C2610 (2), a positive atom forces a nonzero first kernel, since a zero first kernel would give zero kernels for all powers.
The tensor product of the selected eigenspaces is therefore a nonzero invariant corner, with unrestricted factors elsewhere.
Its normalized trace preserves the coefficient trace on \(M\).
Injectivity on affiliated columns restricts to that corner and forces the conditional maximum to equal the column count.
The adjoint gives the dense-image case since conjugation reflects the Brown laws and preserves the rank of the corresponding adjointed evaluations.

If the first and second kernels agree at each atom, induction stabilizes every higher kernel.
C2610 (2) and maximality in C1505 then identify the eigenspace with the full single-atom Brown projection by equality of traces.
For finite partitions the C1510 idempotents split the input and output columns into corresponding algebraic direct sums.
The image of each input summand lies in its own output summand, so these images form an algebraic direct sum equal to the full image of \(X\).
Their dimensions add without an orthogonality assumption.
Each cell rank is bounded by the remaining scalar maximum times the cell probability, since the compressed variables commute and still lie in the separate tensor factor.
For almost every tuple the finitely many atomic coordinates are eventually all selected, and the final maximum equals its rank outside a null set for each of the countably many choices.
The uniform outer dimension bound permits passage to the integral.
This proves the reverse rank inequality in this case.
If the scalar rank is already maximal almost surely, the unconditional C1512 upper bound gives the same conclusion directly.

For integral inputs C2610 gives \(\beta_i=0\) for every \(i\).
A negative omitted logarithm therefore entails both \(\operatorname{rk}X>h\) and a strict increase from the first to the second kernel at some atom.
The estimate leaves the additional positive singular mass uncontrolled.
It does not settle the individual or uniform questions of A0006 v2 for arbitrary groups or for the torsion-free class.

### Source scope

I found the direct source identifications and applicability sufficient at the stated scope.
I used the recorded HS07 author-edition inspection of Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 on pages 3–7 for the logarithmic ring.
I checked the project inputs at their invoked statements and argument passages without independently reauditing the original external proofs or the full ancestry of those claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2612 v2 statement](../../claims/Yin_C_A2612_v2.md#statement) | All hypotheses, trace conventions, mean formula, inequalities (1), rank equalities and integral consequences. |
| [Finding](#finding) | [C2612 v2 argument](../../claims/Yin_C_A2612_v2.md#argument) | Whole proof, including countable mixtures, unbounded comparison, quantiles, invariant restrictions and exhaustion. |
| [Finding](#finding) | [C2609 v1](../../claims/Yin_C_A2609_v1.md#statement) | Full scalar tests, atomlessness and continuous-product estimates used in the orbit transfer. |
| [Finding](#finding) | [C2610 v1](../../claims/Yin_C_A2610_v1.md#statement) | Equations (1)–(3), orbit masses, heights, normalized continuous cost, generalized kernels and integral case. |
| [Finding](#finding) | [C2611 v1](../../claims/Yin_C_A2611_v1.md#statement) | Equation (2) for independent orbits and continuous factors with componentwise average rank. |
| [Finding](#finding) | [C516 v1](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Positive logarithmic integrability over the rational regular closure. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring closure and matrix amplification under finite tracial normalization. |
| [Finding](#finding) | [C1505 v1 projections](../../claims/Yin_C_A1505_v1.md#statement) | Lifting, uniqueness and maximality of single-coordinate Brown projections. |
| [Finding](#finding) | [C1505 v1 comparison](../../claims/Yin_C_A1505_v1.md#a-decreasing-determinant-increment) | Equation (6) with exponent one for positive moments and the scaled polar comparison. |
| [Finding](#finding) | [C1508 v1](../../claims/Yin_C_A1508_v1.md#statement) | Equations (1)–(3), centrality, uniform measure bounds, two-sided products and the matrix ideal. |
| [Finding](#finding) | [C1510 v1](../../claims/Yin_C_A1510_v1.md#statement) | Joint rectangle rule, simultaneous flags, normal coordinates and remainders. |
| [Finding](#finding) | [C1510 v1 modules](../../claims/Yin_C_A1510_v1.md#commuting-decompositions-of-the-right-module) | Invariant algebraic direct sums for finite coordinate partitions. |
| [Finding](#finding) | [C1512 v1](../../claims/Yin_C_A1512_v1.md#statement) | Conditional generic rank and the universal upper bound for commuting affiliated substitutions, including corners. |
| [Finding](#finding) | [C1521 v1](../../claims/Yin_C_A1521_v1.md#coefficients-in-a-separate-algebra) | Bounded comparison argument, polar unitary and singular-law integration extended in C2612. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the omitted-zero convention and the scope of the open lower-bound questions only. |
