---
author: Yin
---

# Independent review of the two divisibility tests for invariant convolution rings

## Finding

At 2026-12-31T04:25 UTC an isolated agent who took no part in proof development checked the full statement and argument of C2669 v1.
The initial inputs were the fixed mathematics and comparison materials identified below, the review instructions and the applicable rules.
No prior verdict, development discussion or author defense was supplied.
I found no gap in either equivalence, the least universal positive integer exponent at each \(m\), or the stated Gram witnesses.

The map killing \(\mathbb Z^A\) is injective on each finite subgroup and preserves its projection to \(A\).
In \(J*A\) the finite orbit subtree has an invariant center, and the two vertex types prevent edge inversion.
Projection is injective on every conjugate of \(A\), so a nontrivial intersection with \(G\) forces the entire finite subgroup into the kernel of projection and gives an embedding into \(J\).
For a finite nonempty site set the translation stabilizer acts freely on sites, making its order a divisor of the size.
The combined stabilizer is finite and projects onto the stabilizer of the translation class, proving the full orbit size \(L\) when the translation stabilizer is nontrivial.

In the row-to-column expansion the group coordinate after \(j\) steps from the identity is \((g_1\cdots g_j)^{-1}\).
For a primitive list with product \(p\) of order \(h\), advancing one period right translates the corresponding coordinates by \(p^{-1}\).
Thus the first closing walk already visits the entire set for every closing repetition, and rerooting preserves its translation class.
The \(l\) rotations at length \(lhj\) give the logarithmic multiplier \(1/(hj)\) with the negative sign in \(R_m\).
For \(h>1\) the visited set itself has nontrivial translation stabilizer containing \(p\), independently confirming freeness on the cyclic classes.
The rotation argument also works directly since a nonidentity element of \(A\) fixes no syllable index, and the proposed block element \(g\beta\) would have finite order with a nontrivial power in \(G\) and nontrivial projection.
Grouping therefore gives exponent \(L/h\), with exponent one already sufficient for \(h=1\).
This uses only commuting orbit weights, with finitely many factors per degree.
For the scalar converse any mixed word of length \(h\) has every run shorter than \(h\) and survives free reduction, leaving precisely the coefficient \(-L/h\) at degree \(h\) of \(R_h\).

In C2668 the inclusion-exclusion trace counts each based translation class \(|G_S|\) times on \(S\).
The invariant matrix gives identical principal determinants on translates and \(A\)-images, so \(d_m(J)\mid Le_m\) clears all exponents in the finite product without dividing coefficients.
For sharpness the subgroup averages are projections, giving \(V\ge I_r\) and \(V^2=V^*V\).
Squaring \(Y\) gives multiplicities \(L^2+L(h-1)\), \(2L+h-2\) and one on the three indicated types.
For \(L>1\) this gives \(a>b>r\), and a section of size \(t\le m\) has row sums at most \(1+tb+(a-b)\min(t,r)\), strictly increasing in \(t\).
Equality at the top eigenvalue forces connectedness and equality in every row by propagation from a maximal absolute coordinate.
All represented fibers are full, and after translation to include the identity, two nonidentity coordinates in different factors would give coefficient \(r<b\).
The \(h\) coordinates therefore exhaust one \(F_i\).
These \(L\) distinct classes have stabilizer order \(h\) and a simple top eigenvalue by strict positivity.
No proper subset contributes at \(1/\lambda\).
For \(L=1\) the single component calculation gives the same formula with \(\lambda=(m+1)^2\).
Hence rationality of a power \(e\) forces the integer order \(eL/h\) even over \(\mathbb C\), giving the asserted least exponent on taking all \(h\mid m\) that occur as subgroup orders.
When only the trivial order occurs, including \(m=1\), the exponent is one.
Taking \(m=h\) for each finite subgroup proves the simultaneous criterion.

The independent coefficient variables are allowed in the formal tests, while the sharpness examples already have integral coefficients.
C2655 supplies comparison only.
This review covers the cited interfaces and makes no finding on the logarithmic lower bounds or completion of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2669 v1 statement](../../claims/Yin_C_A2669_v1.md#statement) | All quantifiers, both criteria, exact exponent, variables and witnesses. |
| [Finding](#finding) | [C2669 v1 argument](../../claims/Yin_C_A2669_v1.md#argument) | Entire proof including the combined action, primitive rotations, rational powers and spectral equality cases. |
| [Finding](#finding) | [C2668 v1 trace polynomials](../../claims/Yin_C_A2668_v1.md#trace-polynomials-and-rationality) | Site convention, summed trace, formal powers and determinant product (1). |
| [Finding](#finding) | [C2668 v1 visited sets](../../claims/Yin_C_A2668_v1.md#visiting-exactly-a-prescribed-set) | Translation multiplicity, finite product and single-factor component calculation. |
| [Finding](#finding) | [C2652 v1 primitive words](../../claims/Yin_C_A2652_v1.md#primitive-words-and-finite-orders) | Rotation count, matrix closure and formal factor (4). |
| [Finding](#finding) | [C399 v3 tree actions](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Free product vertex stabilizers and fixed vertex argument. |
| [Finding](#finding) | [C2655 v1 statement](../../claims/Yin_C_A2655_v1.md#statement) | Comparison with the formal tests for a fixed ring under an involution only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and boundary of the lower-bound questions only. |
