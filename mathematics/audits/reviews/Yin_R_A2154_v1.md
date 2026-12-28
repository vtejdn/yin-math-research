---
author: Yin
---

# Independent review of the two-letter test for square-zero elements

## Finding

At 2026-12-28T11:45 UTC I independently checked the entire statement and argument of [C2189 v1 as proposed](../../claims/Yin_C_A2189_v1.md#decision-initial) for Yin.
I was an isolated reviewing agent outside proof development.
I received the fixed proposal and inspected its declared inputs at the uses below, without development discussions, author defenses or prior review findings.
I found the argument sufficient for all the stated conclusions.
The review covers the interfaces of the nine dependencies, with no fresh audit of their underlying sources or of any Task completion.

### Height and central summands

Projecting away the other columns uses only rank additivity in C2188 and works even when both letters occur in the same column.
The fixed range projection is over the subgroup, so both resulting coefficient ranks are common to the extensions.
In the height decomposition, using \(y^j u\) for the input at height \(j\) gives the two coefficients conjugated at the respective output heights.
Their ranks survive both subgroup inclusion and conjugation.
Either triangular truncation bounds the finite rank below by \(s r_j\), since each successive fiber has dimension at most the corresponding diagonal nullity.
The full finite image lies in the global image closure and in the retained output heights.
Its projection is therefore dominated by the compressed global projection, with trace \((s+1)\operatorname{rk}(Y_0+Y_1y)\).
The interval in (4) has length at most \(\min(r_0,r_1,1-r_0,1-r_1)\).

A noncommuting group unitary gives a nonzero off-diagonal corner, while central initial support precludes a nonzero square-zero element.
With central supports the initial and range projections coincide and relative inversion gives a unit on that support.
The polynomial divisions use the inverse leading coefficient on the appropriate side since \(x\) is central over the coefficient ring.
On a complementary piece a vanished leading term reduces degree, and every restart with a nonzero remainder also decreases pivot degree.
Isolation reduces matrix size, giving finite branching of finite depth by the terminating division procedure.
For unbounded coefficients the left multiplier \(B=(1+\sum_i a_i a_i^*)^{-1/2}\) satisfies \(B a_i a_i^* B\le 1\) and has an affiliated inverse.
Thus the leading coefficient retains full rank and the triangular estimate loses only \(d\) heights for degree \(d\).
On each refined piece the rank increase from adding one column is an integral multiple of the piece trace between zero and that trace.
This collapses (4) there, also for the enlarged fixed part in condition 5.

### Realization and sparsity

Writing \(t=\operatorname{rk}V\), the four applications of \(V^*\) have combined kernel dimension \(4(1-t)\).
Since \(b=Va\), the two equations after eliminating \(h,l\) separate into their orthogonal \(p,q\) components, and \(V\) is injective on \(p\).
Only \(\xi'\in p\) remains, subject to \((xy-yx)\xi'=0\).
The commutator has infinite order in both nonabelian groups, so this parameter contributes exactly \(t\) more in the abelian group, including the degenerate case \(t=0\).
The affiliated graphs in C837 and C1093 have unique outputs and may have nonunique witnesses.
Separate witnesses give a direct sum of zero-input fibers over \(kJ\) when the original variables vanish.
Its common dimension cancels in both differences.
Denominators are cleared only in fixed equations, and the final copying and summation step in C2174 preserves each letter with coefficient one in a separate position.
Each term column meets at most two equality rows and one sum.

### Scalar and universal scopes

When \(J\) is amenable and \(\mathbb CJ\) is a domain, C1092 supplies injectivity.
For a sufficiently invariant Følner set \(S\) the two images of \(\mathbb CS\) intersect nontrivially since each has dimension \(|S|\) and their joint support has size less than \(2|S|\).
The resulting common right multiples suffice even for the adjoint rewrite \((b^*)^{-1}a^*\), giving a division ring closed under the required operations.
Conversely the finite conjugacy classes support any central projection.
The argument of C2183 applies to the union of the conjugacy classes of any finite subset there.
The resulting torsion-free abelian subgroup permits Fourier injectivity for each nonzero coset coefficient, so orthogonality excludes annihilation of a nonzero central projection.
The join of translates of the first factor's range is central and nonzero.
Hence some \(A_2 g A_1\) is nonzero and square-zero, giving (3) directly with both products torsion-free amenable.

Integrality on the specified product groups forces equality by the spread bound.
For the converse, C1394 with central order one provides a rational regular half projection, including the recursively presented choice without a computability hypothesis in the finitely presented case.
The free cyclic extension makes \(sps^{-1}\) and \(p\) free with zero meet by C124, so \(1-p\) loses no rank on \(sp\).
This yields the same witness of both differences, preserved by embedding into the universal group of C2174 where required.
The deletion conclusion uses the universal quantifier in C2090.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2189_v1.md#statement) | All five conditions, enlarged fixed part, spread and realization, sparse integral forms, amenable test and both universal alternatives. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2189_v1.md#argument) | Whole proof including the height estimates, central elimination, packed equations, auxiliary dimensions and all declared interfaces. |
| [Finding](#finding) | [C2188](../../claims/Yin_C_A2188_v1.md#decision-reviewed-commutation-losses) | Projecting out the fixed columns. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Relative inverse generation and graphs on affiliated columns. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Graph projection and dimension of the zero-input fiber. |
| [Finding](#finding) | [C2174](../../claims/Yin_C_A2174_v1.md#decision-reviewed-injectivity-orbit) | Copy chains and partial sums, universal group and both scopes. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Density of finite kernel vectors for an amenable group. |
| [Finding](#finding) | [C2183](../../claims/Yin_C_A2183_v1.md#decision-reviewed-central-commutators) | Torsion-free subgroups generated by finite conjugacy classes. |
| [Finding](#finding) | [C1394](../../claims/Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Half projection for trivial central subgroup in both presentation regimes. |
| [Finding](#finding) | [C124](../../claims/Yin_C_A0124_v1.md#decision-free-cyclic-kernel) | Free conjugates and the meet at trace sum one. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Universal deletion equivalence in the unrestricted torsion-free class. |
