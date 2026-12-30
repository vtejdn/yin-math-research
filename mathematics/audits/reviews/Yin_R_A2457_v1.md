---
author: Yin
---

# Fixed supports at all precisions and the finite rank obstruction to linear soficity

## Finding

At 2026-12-29T23:53 UTC I independently checked the full [initial C2485 proposal](../../claims/Yin_C_A2485_v1.md#decision-initial) for Yin, including the complete construction in [C2484](../../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels).
I was a separate agent with no part in developing either proof.
I received the fixed proposal and the scope of the assignment, then read the required mathematical inputs and cited passages.
The selected C2484 decision identified its status and summarized its review scope.
I consulted no earlier review findings, development discussion or author defenses.
**Both arguments pass** at the stated scopes.
In C2485 (2) the lower limit is taken as the precision \(m\) tends to infinity through the available integers.

### The fixed supports

The two legs at \(O\) specify the point and both directions, hence at most one face.
At \(V_u\) two different incident points on a common line have different time coordinates, so the slope of their first \(y\) coordinate determines \(v\).
This excludes four-cycles.
Intersecting distinct lines have different directions, so a six-cycle would give a vanishing sum of three nonzero multiples of distinct Vandermonde columns \((1,v,v^2)\).
The determinant is nonzero even in characteristic two.
The same test using \(x\) applies at \(W_v\).
Thus C787 applies to the connected finite complex with all edge generators retained and the specified integer weights.
It gives both torsion-freeness and an infinite central generator.

The differences of distinct lifts are units.
The interpolation polynomial in C2484 (6) and its input agree modulo a monic polynomial of degree \(qm\), and both have smaller degree, including over the truncated coefficient ring.
The line substitution in the product has degree at most \(10(sm-1)\le qm-2\), so comparing coefficients of \(Z^{qm-1}\) gives the required zero sum.
On the marked grid, reduction modulo \(p\) first separates the \(t\)-jets.
Translation by \(T\alpha_u\) preserves the separate polynomial degree bounds and has inverse translation before the four remaining jet evaluations.
These evaluations are isomorphisms by comaximality, so the square map of size \((sm)^5\) has unit determinant over \(R\).
Multiplication by \(d_t^{-1}\) preserves the perfect complementary-monomial pairing.
The relation gives \(\lambda^{-1}\rho=\xi\zeta^{\mathbf1_{u=v}\mathbf1_{z\in S^5}}\).
After the line sums cancel, the remaining sign in (9) is therefore \(\zeta-1\).

At a point, every term of a displacement component raised to \(3m\) contains \(p^m\), \(T^m\) or the corresponding variable to power \(m\).
Expanding the two factors depending on the opposite directions leaves the \(X\) extraction on the row side and the \(Y\) extraction on the column side.
The remaining \(T\) pairing needs \(m\) coordinates for each of \((3m)^4\) choices, shared by all directions.
This count also works for \(m=1\).
The negative block inverse uses scalar matrices around one inverse line label and commutes with the central difference.
It leaves at most \(q(q^5)^2\) left labels and \(q^6\) right labels, independent of \(m\).
Concatenation over \(q^5\) points and scalar restriction of degree \(e\) give the claimed widths.
Since \(s\ge q/40\), the ratio tends to zero as \(q\) grows at fixed \(p\).
All choices can be made by finite arithmetic, finite searches and the displayed inverses.
C642 keeps its widths fixed by conjugating a moving central power back to the original element.
In C2176 (4) the weight is bounded above by support size, so the exponential lower bound applies to the specified fixed right factor.
Neither comparison is a premise of this construction.

### The rank comparison and amplification

The two ranks to preserve are those of \(\phi(x)\) and of the horizontal concatenation of all defects.
Restriction to the rational function field multiplies both image dimensions and the normalization by the same degree.
Avoiding finitely many denominator and minor zeros preserves both ranks, since larger minors vanish identically.
The rational model is now fixed.
Projecting by \(L\) annihilates each product defect exactly, so collecting identical group labels gives (4) even if \(p\) divides \(D\).
For positive rank \(a\), one \(a\times a\) submatrix with nonzero determinant \(c\) suffices for every block and precision.
Its adjugate yields an image of size \(p^{(m-v_p(c))n_m a}\) through at most \(p^{m b_m d}\) elements for \(m>v_p(c)\).
The loss \(v_p(c)/m\) vanishes independently of the widths.
A zero projected rank needs no minor, and the dimension lost in the projection is at most \(\dim E\).
In characteristic \(p\) reduction and projection give the same comparison directly by rank.

For \(0<a<1/8\) in the amplification step, \(W\) meets the image of \(I-A\) only in zero, so a complement containing that image exists and is invariant.
On each tensor summand with exactly one complement factor the rank is \(ad(\dim W)^{l-1}\), with independent images in the \(l\) summands.
Since \(a(l-1)<1/4\le al\), the lower bound is at least \(1/8\).
Telescoping costs at most \(l\Delta\) in normalized rank, so \(l\Delta\ge1/16\) and \(al\le3/8\) give the factor six.
At \(a\ge1/8\) the original comparison gives the factor two, and \(a=0\) is immediate.

### Group and source interfaces

The finite list allows all representative defects to vanish together in the ultralimit.
Each cyclic identification embeds the torsion-free base by [Britton reduction, Example 3.12 and Remark 3.13](../../literature/pdf/DW13--arxiv-v3.pdf#page=24).
Positive powers of a cyclically reduced word with a stable letter remain reduced, so finite stages and their union are torsion-free.
The presentations of the factors, the commutations between factors and the extra conjugations are uniformly enumerable.
[Chiodo, Theorem 3.9](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) covers this countably generated group.
Conjugacy therefore transfers the obstruction at each fixed characteristic to the same infinite-order element.
Its infinite orbits give zero regular kernel, hence regular rank one.

[Arzhantseva and Păunescu, Notation 2.1 and Definition 2.5](../../literature/pdf/AP17.pdf#page=4) and [Definition 4.1](../../literature/pdf/AP17.pdf#page=7) match the normalization, quotient and group embedding tested here.
Sections 5 and 6 supply precedents only.
In particular [Proposition 6.4(2)](../../literature/pdf/AP17.pdf#page=15) as printed includes the identity if it belongs to the test set.
For \(B=\phi(1)\) invertible, \(r(B^2-B)=r(B-I)\) contradicts the two printed bounds when \(\varepsilon<1/8\).
No step here invokes that formulation.
I checked the cited interfaces, without re-auditing the external theorem proofs, searching for priority or assessing Task completion.
The proof gives no uniform test across unbounded positive characteristics and settles no Hilbert–Schmidt approximation or regular rank integrality question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2485 initial proposal](../../claims/Yin_C_A2485_v1.md#decision-initial) | Fixed proposal dated 2026-12-29T23:51 and its declared inputs. |
| [Finding](#finding) | [C2485 statement](../../claims/Yin_C_A2485_v1.md#statement) | Both finite rank inequalities, the group obstruction, the single element for fixed fields and the regular comparison. |
| [Finding](#finding) | [C2485 argument](../../claims/Yin_C_A2485_v1.md#argument) | Whole proof through scalar restriction, projection, counting, amplification and embedding. |
| [Finding](#finding) | [C2485 source comparison](../../claims/Yin_C_A2485_v1.md#relation-to-linear-soficity) | AP17 definitions and the roles of the cited tensor and field arguments. |
| [Finding](#finding) | [C2484 selected input](../../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Fixed supports for C2485 at each prime, including effective choices. |
| [Finding](#finding) | [C2484 statement](../../claims/Yin_C_A2484_v1.md#statement) | Group, central element, dimensions, ratios and uniform supports for every precision. |
| [Finding](#finding) | [C2484 argument](../../claims/Yin_C_A2484_v1.md#argument) | Full incidence, interpolation, factorization and normalization proof. |
| [Finding](#finding) | [C787](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Link hypotheses and central extension for the specified weighted triangles. |
| [Finding](#finding) | [C642](../../claims/Yin_C_A0642_v1.md#statement) | Comparison with fixed widths at increasing precision. |
| [Finding](#finding) | [C2176](../../claims/Yin_C_A2176_v1.md#products-of-cyclic-subgroups) | Comparison with support growth for its specified fixed right factor. |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#the-same-target-at-many-primes) | HNN normal form and torsion-freeness at each stage. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) | Universal embedding for a countably generated recursively presented torsion-free group. |
