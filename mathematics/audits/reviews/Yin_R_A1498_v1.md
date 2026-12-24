---
author: Yin
---
# Independent review of ordered block selection and alternating sections

## Finding

At 2026-12-24T01:55 UTC I found (1)–(3) of [C1539 v1](../../claims/Yin_C_A1539_v1.md#decision-initial) proved in full.
I reviewed the proposal through its initial decision as an isolated agent outside proof development, then checked the cited mathematical interfaces.
I received no development discussion, defense or earlier review of this proposal.
This finding covers the stated finite tracial result and its proof, with no conclusion about Task completion.

The opening obstruction already occurs for the row \((c,1-c)\) with a nontrivial central projection \(c\).
Its range is full and each individual entry has smaller rank.
For (1), \(P_{<i}A\) and \(P_{<i}e\) have the same range closure, so both have rank \(r-\mathrm t(p_i)\).
On \(p_i\) the kernel of \(P_i\) is exactly \(p_{i+1}\), which makes \(P_i g_i\) injective on \(g_i\) with dense range in \(E_i\).
The lower triangular map \(Ee\) therefore has invertible diagonal maps over the affiliated ring, using spectral inversion on their supports.
The same calculation for \(A^*\) gives the column increments and the full map \(fF\).
Composition through \(A\) gives the asserted rank, and central cuts preserve all the kernels and range supports.

For (2), the sum of the diagonal polar isometries identifies \(e\) with \(E\) block by block.
In this identification every sum \(\sum_{j\ge i}g_j\) is invariant for both \(Ee\) and \(EV_s\), and their diagonal maps agree.
The positive squares satisfy \(V_s^*EV_s\le V_s^*V_s\) on \(e\).
Adding \(\epsilon e\) before taking logarithms and letting \(\epsilon\downarrow0\) gives the lower bound since both maps have full input support.
For the upper bound each fixed lower clipping gives a norm-continuous trace functional on the uniformly bounded absolute values.
At the diagonal limit it decreases to \(\mathcal P(Ee)\) as the clipping level tends to \(-\infty\).
The correction from the input scaling is exactly \(-a\log s\).
Adjunction gives the second correction \(-b\log s\), and all three limiting summands are bounded above, so a divergent negative part causes no cancellation.
Rank zero gives zero throughout.

For (3), testing the degree \(k\) equation against \(y_0\) eliminates every coefficient of lower degree by selfadjointness and induction.
Positivity forces \(H_k^{1/2}y_0=0\), so removing \(y_0\) and shifting is valid through length one.
For \(eR^u e\) the surviving kernel at position \(j\) is \(p_{\lceil(n-j)/u\rceil}\), since the equations here require \(P_i y_j=0\) for \(ui<n-j\).
Each index \(i\ge1\) occurs at most \(u\) times and \(\sum_{i\ge1}\mathrm t(p_i)=a\) by telescoping.
The column count gives \(ub\).
Expanding the product leaves one outside \(R\) and one outside \(K\), with \(m\) intervening pairs of \(K^2,R^2\), including no pairs for \(m=0\).
Modulo \(z^n\) the constant maps have full rank \(nr\), and each next kernel removes at most its own dimension from the preceding image.
This gives exactly the claimed upper bound without a rank threshold.

The source coverage is sufficient.
I checked HS07 Propositions 2.5 and 2.24 at the cited source units, accepting the recorded statements without reauditing the original proofs.
All factors in the logarithmic identities are bounded on matching supports, where the full logarithm equals the one omitting zeros.
Multiplication by the corner trace restores the summed trace and cancels the normalization weights, with empty blocks omitted.
C1523 supplies the product pattern with initial and final support letters interchanged here.
The present calculation uses neither its generic rank assertion nor its scalar tests.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1539_v1.md#statement) | All three formulas, central cuts in (1), the extended limit and all integer lengths. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1539_v1.md#argument) | Full proof from support selection through triangular logarithms, coefficient kernels and product deficiencies. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity on identified nonzero supports with finite positive logarithmic parts. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Invariant corners, equation (2.60), including a zero determinant. |
| [Finding](#finding) | [C1523](../../claims/Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Alternation and the two outside adjoints in the two-variable construction only. |
