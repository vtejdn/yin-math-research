---
author: Yin
---
# Independent review of the simultaneous logarithmic tests for three left fractions

## Finding

At 2026-12-26T17:53 UTC I independently reviewed for Yin the entire statement and argument of [C1983 v1 submitted at 2026-12-26T17:51 UTC](../../claims/Yin_C_A1983_v1.md#decision-initial).
I worked in an isolated agent context and took no part in developing or repairing the proof.
I formed my findings from the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the relevant mathematical inputs before checking their selected decisions and review coverage.
I received no development discussion, author defense or prior verdict on C1983.

The proof establishes all the stated tests, including the order of the quantifiers over representations in (3) and (4).
One qualification concerns the description of C1972 in the closing discussion, as detailed below.
It affects none of the deductions.

### Half-plane and columns

For \(v=(r,s)\) and \(w=(r',s')\), the multiplication factor in \(W_vW_w\) is \(\gamma^{sr'}\).
In particular \(X_3=\nu\gamma W_{(-1,-1)}\).
The ring argument of C1959 applies to arbitrary finite tracial \(M\) here.
At cutoff \(e^t\) the rank of the error after adding or multiplying the two low parts is bounded by the sum of the two discarded traces.
The resulting bounds at \(2e^t\) and \(e^{2t}\) integrate in logarithmic coordinates, and adjoints have the same modulus law.

If every direction admitted a representation of \(1\), strict positivity on each finite support would persist with half the minimum margin on a neighborhood.
A finite cover supplies a common positive margin and a finite radius.
Right multiplication by \(W_p\) introduces only the scalar factors above, and all squared lengths decrease strictly outside the stated ball.
Induction on integer squared lengths therefore proves finite generation.
For the column \(W\) of generators in this ball, the identity entry gives \(D=|W|\ge1\).
The column \(U_0=WD^{-1}\) has bounded entries since \(U_0^*U_0=1\), and \(U_0^*W=D\) gives the reverse inclusion of the generated modules.
Right stability under \(P^{\pm1},Q^{\pm1}\) puts both conjugates by \(D\) and their inverses in \(\mathcal L\).
Their scalar commutation is unchanged, contradicting C1328 (3) with \(d=\log\gamma\).

For a unique minimum at \(v\), right multiplication by \(W_v^{-1}\) places the coefficient in the same positive half-plane module for every relation.
If \(c\) is any injective stack of these coefficients, its polar column has bounded entries, so its adjoint expresses \(|c|\) as a left combination in the module and in \(\mathcal L\).
Finiteness of the negative logarithm would put \(|c|^{-1}\) in \(\mathcal L\) and hence \(1\) in the module.
The three inner products sum to zero and cannot all vanish.
Both signs therefore occur strictly, even when the remaining inner product vanishes.
The formulas for \(b_i\) and \(a_j\) use the positive exponent and the inverse of the negative exponent, respectively, independently of any choice of coefficients.

### Triangles and passage to the tails

The first two edges multiply in traversal order to \(QP=\gamma PQ\) on \(\Delta_+\) and \(PQ\) on \(\Delta_-\).
The last edges close both paths.
Subtracting the plus sum from the minus sum leaves two translates separated by \(\log\gamma\).
The difference of their clippings is bounded by \(\log\gamma\) and converges to it at each real logarithmic value, a set of full measure since \(X_3\) is an affiliated unit.

The column normalization gives injective contractions at each vertex and an injective contraction \(D\) for the two endpoints.
The corresponding \(A,B\) satisfy \(B=YA\), so \((1+Y^*Y)^{1/2}A\) is an isometry and thus a unitary by finiteness.
For \(h=\log|Y|\) the two negative logarithms are \(h_+\) and \((-h)_+\) plus the same remainder \(\tfrac12\log(1+e^{-2|h|})\).
The remainder is bounded, so the error after clipping in (6) tends to zero by bounded convergence.
Here \(J_T\) on an injective contraction is precisely the integral \(L_T\) of C1327, with the strict positive tail and the input tracial state.
Substituting \(AD=T_l,\ BD=T_m\) leaves the signs \(+\delta_T(A,D)-\delta_T(B,D)\).
The vertex terms cancel separately on each path.
The lower bound zero in C1327 (2) permits dropping the negative terms in the difference of the two sums, and its upper bound gives (7).

For the edge of type \(k\), the order \((i,k,j)\) starting at the opposite vertex makes \((i,j,k)\) cyclic precisely on \(\Delta_-\).
If the other edge multipliers are \(\lambda_i,\lambda_j\), then
\[
 b_i T_r=\lambda_i^{-1}a_i T_l,\qquad
 a_j T_r=\lambda_j b_j T_m .
\]
Squaring and adding the norm bounds gives the required Gram bound by a fixed multiple of \(D^2\) for each finite stack.
The remaining comparison uses \(a_k B=\lambda b_k A\) on the minus path and its rearrangement on the plus path, exactly the two choices of \(C_{ij}\).
On the low spectral space of \(L\), the complementary \(E\) is bounded below by \(\sqrt{1-e^{-2t}}\).
Its image is closed with unchanged trace, and the bound \(2ce^{-t}<e^{C-t}\) on \(V\) there rules out a nonzero intersection with the high spectral space, including its endpoint.
This proves the claimed comparison with strict tails.

At each end of the integral a fixed bounded interval costs \(o(1)\) since the opposite tail tends to zero.
On the rest, for a shift of the first factor, the increase of the minimum tends pointwise to zero with the opposite tail and is bounded by \(F_V(s-C)-F_V(s)\).
Integrating the difference first to a finite endpoint bounds its integral by \(C\), even for a nonintegrable tail.
Changing variables to \(T-s\) gives the second shift by the same argument.
This proves (4) for six independently chosen pairs of stacks, with constants allowed to depend on those choices.
If every pair admitted a choice with upper limit below \((\log\gamma)/6\), those six choices together would contradict (4).
An integrable negative tail on either side would force the overlap to vanish by dominated convergence.
The argument requires no identification of the pair obtained here with the pair from (3).

### Similarity, differences and full support

In (8), \(D=(B-A)^{-1}A\) commutes with \(Y\), giving \(Y^nVY^{-n}=q^nV+(q^n-1)D\) for either sign of \(n\).
Along the specified sequence \(0<q^n\le1\), so for \(z=0,1\) the intersection of the two low spaces of \(V,D\) at \(t\ge1\) bounds \(|V_n-z|\) there in norm by \(3t\).
The sum of the discarded traces controls the high tail and is integrable in logarithmic coordinates, giving uniform integrability of the positive logarithms.
C1504 (1) applies to each similarity through \(Y^n\) without any logarithmic requirement on \(Y^n\).
Its (2) applies to the measure limit \(-D-z\), with the negative logarithm counting any kernel.
This gives (9) in the indicated direction.
Finiteness from below at zero or one puts \(D\) or \(D+1\) in \(\mathcal L^\times\), respectively.
Multiplication on the left by \(B-A\) recovers \(A\) or \(B\).
All three differences being units would put \(Y\) in \(\mathcal L^\times\), contradicting C1328 (3) for \(Y\) or \(Y^{-1}\) with \(d=|\log q|\), since \(I_T(Z)/T\to0\).

Equality of the indicated principal left ideals gives mutually inverse multipliers by cancellation of the affiliated units.
The substitutions yield \(Y=z_i^{-1}X_i\), \(Z=(z_i z_j)^{-1}X_i X_j\) and \(C-B=z_j^{-1}r(b_j-z_j a_j)\).
Thus the implication at one contradicts \(b_i\) lying in the module missing \(1\).
For the set with invertible distinct differences, the same module first forces \(b_i=a_j\).
Now \(A=B\), \(A=C\) or \(B=C\) would force \(Y=1\), \(Z=1\) or \(Y=Z\), respectively, impossible for units with \(q\ne1\).
All three differences would therefore be units.
Multiplying the fractions by arbitrary nonzero scalars changes \(\nu\) by their product and preserves the commutation scalar.

In the translate test, distinct labels give a binomial in an infinite-order unitary whose nonconstant integer moments vanish, hence whose law is Haar.
The possible simple zero has integrable logarithm, and coincident labels with distinct coefficients give a scalar times a unitary.
For the examples let \(p_n\) cut the modulus of \((X_i-1)^{-1}\) at \(n\) over \(H\).
Then \(a_i p_n=(t_i-s_i)(X_i-1)^{-1}p_n\) is supported on the two stated cosets and \(\|a_i-a_i p_n\|_2\le\|a_i\|\tau(1-p_n)^{1/2}\to0\).
The support of \(a_i\) retains the entire two-ball since \(s_i\) lies outside the support of \(p\).
If \([G:H]\ge3\), the connected coset graph has either at least two neighbors of the base vertex or a path of length two to a third vertex.
At index two the subgroup is normal and both even powers belong to it, which would put the generating set in \(H\).
Only \(H=G\) remains.
Strict dominance of the identity coefficient gives bounded inverses by a norm-convergent geometric series.

### Scope of supporting results

I checked the selected decisions and the coverage of [R1926](Yin_R_A1926_v1.md#finding), [R1281](Yin_R_A1281_v1.md#finding), [R1280](Yin_R_A1280_v1.md#finding) and [R1463](Yin_R_A1463_v1.md#finding) for the four direct dependencies at the uses above.
The contextual comparisons are covered by [R1927](Yin_R_A1927_v1.md#finding), [R1939](Yin_R_A1939_v1.md#finding) and [R1944](Yin_R_A1944_v1.md#finding).
C1960 supplies the setting, with the entries of an ordinary left fraction for \(PQ\) exchanged to obtain \((PQ)^{-1}\).
In the [closing discussion](../../claims/Yin_C_A1983_v1.md#limits), “any additional ordinary fractions” needs the qualification “beyond the scalar and fractional linear possibilities of C1972”.
For instance \(1+P'\) is among the permitted rational expressions in that conditional construction.
The relevant restriction here is that further powers cannot be assumed to have ordinary fractions.
C1977 allows division ring coefficients under its division and commensuration hypotheses.
None of these comparisons supplies existence of a triple or resolves either torsion-free question of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1983 v1 submission](../../claims/Yin_C_A1983_v1.md#decision-initial) | Fixed proposal of 2026-12-26T17:51 UTC and the exact inputs below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1983_v1.md#statement) | All hypotheses and conclusions, including quantifiers over representations, the overlap lower limit, common denominators, differences and full support. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1983_v1.md#argument) | Whole proof (3)–(9), both orientations, all limits, the two scalar choices, repetitions, rescalings, coset examples and scope of the final comparisons. |
| [Finding](#finding) | [C1959](../../claims/Yin_C_A1959_v1.md#decision-reviewed-rotated-coefficients) | Rank argument for the logarithmic ring, column normalization and clipping error in a finite tracial algebra. |
| [Finding](#finding) | [C1328](../../claims/Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Equation (3) for affiliated units after common conjugation and after inverting one member for the sign of the scalar. |
| [Finding](#finding) | [C1327](../../claims/Yin_C_A1327_v1.md#decision-reviewed-log-cutoffs) | Both sides of (2) for the clipped product defect of injective contractions with the input tracial state. |
| [Finding](#finding) | [C1504](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Equations (1) and (2) for the scalar shifts of the conjugates and the measure limit with uniform positive logarithmic tails. |
| [Finding](#finding) | [C1960](../../claims/Yin_C_A1960_v1.md#statement) | Context for the three ordinary fractions and inversion of the third by exchange of entries. |
| [Finding](#finding) | [C1972](../../claims/Yin_C_A1972_v1.md#statement) | Conditional restriction on additional powers with the scalar and fractional linear possibilities retained. |
| [Finding](#finding) | [C1977](../../claims/Yin_C_A1977_v1.md#changing-the-denominator) | Scope of denominator replacement with division ring coefficients under the stated extra hypotheses. |
