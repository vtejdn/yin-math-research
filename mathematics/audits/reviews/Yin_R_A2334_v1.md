---
author: Yin
---

# Row bounds for the logarithmic determinant with two unrestricted first directions

## Finding

At 2026-12-29T15:36 UTC an isolated agent for Yin independently checked the whole [initial proposal of C2364](../../claims/Yin_C_A2364_v1.md#decision-initial) dated 2026-12-29T15:34 UTC.
The reviewer had no role in developing the proof and received the fixed proposal and its necessary inputs without development discussion or prior findings on the proposal.
The proof establishes the stated conclusions with the specified row formats and promises.

### Tests and projection

Absorbing \((1-s)Z\) into the first numerator and changing one sign gives the difference in C2362 with coefficients in the original additive span.
For commuting powers the multiplier in C2362 (4) is invertible in the affiliated algebra, including when the two directions coincide.
Otherwise the first subgroup cannot be virtually abelian, and the final exact descent supplies the common primitive with integer combinations of the weights and controlled powers.
Thus each witness reduces to abelian relations with the promised infinite orders preserved.
Fixing those integer combinations gives a rational subspace through the original relation by C2334.
Rational bases can therefore be certified by the two enumerations without deciding which group alternative holds.

The triangular equations retain invertible diagonal entries in the actual order of the factors, so the auxiliary rank and graph estimates in C2334 apply unchanged.
The strict moment bounds on the complementary unit sphere use only finitely many word answers.
Together with positive witnesses they give a cover searchable under the enumerable marking restrictions.
The inverse images of the entry kernels under rational substitutions have a rationally defined intersection.
The maximum entry distance has positive minimum on the unit sphere perpendicular to that intersection whenever the sphere is nonempty.
This justifies (3) for mixed rows and rational substitutions, using C2350 for the older formats.
Right translation conjugates the inner directions, preserving the orbit restriction and leaving all first lists unchanged.
Consequently the expanded residual gives the asserted polynomial equations, affine linear at fixed \(A\), and the rank gap.

Multiplication by \((A^*)^\dagger\) gives \(CAp=p\), whence \(CA=p\) by \(Ap=A\).
Conversely \(pA^*=A^*\).
Boundedness gives the weak tail hypothesis in C2362 or C2348 for each product entry.
This also applies to every linear combination on the span of solution products with its own additive coefficient group.
Hence a basis supplies finite support and the countable family of candidate integer rows must contain a row valid on the entire span for each coefficient.
The enlarged tests preserve these formulas on a neighborhood.
After separation into real and imaginary parts, the universal implications for the candidate supports have rational coefficients, as required for the Coste elimination procedure and the finite cover search in C2350.
For torsion-free \(G\) the resulting projection is an actual algebraic idempotent, precisely the case of the summed trace input of C2041.

### Row systems and integral tolerance

The norm of a projection row is at most one, so (3) bounds the distance of its product weights to \(\ker L_i\) by \(1/\rho\), proving (8).
The columns attaining \(D_i\) span the image, and each cofactor in the replaced column is bounded by \(D_i^-\).
The resulting weight bound preserves the whole product row.
If \(j_i=0\), every product in that row vanishes, and consistency forces the projection row to vanish too.

Before substituting the weights, every relation in \(\ker L_i\) survives right multiplication by \(A^*\).
This gives \(N_i=N_iR_iL_i\) for any rational section on the image extended to the target.
After substitution the reverse kernel inclusion follows from \(C_iAA^*=0\) by the same support inverse.
Thus the columns chosen for \(B_i\) are independent also for \(M_i\), and expansion of the minors of \(N_iR_iB_i\) costs at most a fixed multiple of \(H^{j_i}D_i\).
Inconsistency gives a nonzero integral minor of size \(j_i+1\) on the chosen columns augmented by \(z_i\).
Subtracting \(M_ic_i\) from its last column leaves the determinant unchanged even for complex \(c_i\).
The cofactor bound therefore gives the stated reciprocal lower bound, including the empty cofactor when \(j_i=0\).
Dividing by a uniform upper bound for the residual kernel matrix norm and applying (3) contradicts (6) for sufficiently small rational \(\gamma\).
In the consistent case solving on the same columns preserves the weight estimate and gives the common denominator from (10).
The finite norm bounds and \(D_i\le K''H^{j_i}\), \(j_i\le s_i\), \(H\ge1\) also justify the coarser sufficient tolerance.

### Spectral estimates

In \(P_{t,i}=C_iqAP_t\) the bounded multiplier has norm at most \(t\).
The circle law and rank subadditivity give the stated discarded rank even for repeated or noncommuting factors.
At the chosen cutoff the retained product has norm at most \(x\), so only the discarded rank is needed for the count strictly above \(x\).
The row rank is at most one when the cutoff would be below one.
Integrating the tail uses \(\int_0^1 2x^{1-1/d_i}\,dx<\infty\) even at \(d_i=1\), and the squared row norm in trace equals \(\tau((P_t)_{ii})\).
Together with \(P_t\le p\) this gives (4).

The collected coefficient norms give \(H\le U\), \(\|A\|\le U\) and \(\sum_i\sigma_i\ge1/h\).
Taking diagonal traces in the two spectral majorants for \(|A|^2\) gives \(\sigma_i\le\theta_i\) and the upper bound \(\theta_i-\sigma_i+t^2/U^2\) for the row mass.
Integration below \(\min(b_i,U)\) costs at most \(K_2d_i\), and the quadratic remainder above \(b_i\) costs at most \(1/2\).
Integrating the nonnegative loss \(\log(U/t)\) over the positive spectrum thus gives (5) without any assumption of prior logarithmic integrability.
For integral input, every positive-rank row has \(D_i\ge1\) and \(D_i^-=O(H^{j_i-1})\).
Subtracting \(j_i(\theta_i-\sigma_i)\log H\) from \(\theta_i\log H\) yields the coefficient in (7), with both masses zero for rank zero.
This covers \(H=1\) and the stated simplification when every \(j_i\le1\).

### Scope and sources

The cited interfaces suffice for this argument.
The review used the recorded source statements for real elimination and for [the algebraic trace corollary](../literature/Ope26g/Yin_U001.md#ope26g-u001) through C2041.
It did not re-audit the underlying source proofs or the entire proofs of the input Claims.
It establishes neither existence of a solution in these formats for arbitrary integral \(A\) nor completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2364 initial](../../claims/Yin_C_A2364_v1.md#decision-initial) | Fixed proposal and selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2364_v1.md#statement) | Both row formats, uniform tests, projection, bounds and integral tolerance. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2364_v1.md#argument) | Whole proof through (7), including the use of each declared input. |
| [Finding](#finding) | [C2362](../../claims/Yin_C_A2362_v1.md#decision-reviewed-arbitrary-pair) | Two directions, weak tails, exact primitive and positive witnesses. |
| [Finding](#finding) | [C2350](../../claims/Yin_C_A2350_v1.md#decision-reviewed-inverse-tails) | Uniform tests, projection, finite supports and inverse cuts. |
| [Finding](#finding) | [C2348](../../claims/Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Additive coefficients for the successive products under the gap and orbit hypotheses. |
| [Finding](#finding) | [C2334](../../claims/Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Rational witnesses, triangular moments, effective covers and matrix restrictions. |
| [Finding](#finding) | [C2041](../../claims/Yin_C_A2041_v1.md#the-integer-trace) | Summed trace on the group-ring projection in the torsion-free case. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Effective elimination for rational polynomial implications. |
