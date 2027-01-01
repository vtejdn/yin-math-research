---
author: Yin
---

# Counting nonzero lifts of maximal minors

## Finding

On 2027-01-01T05:09 UTC an isolated agent for Yin independently checked the full statement and argument of C2875 v1.
The reviewer had no part in developing the proof and received the fixed mathematical inputs below without development discussions, defenses, assessments or prior findings on the claim.
Both (1) and (2) hold at the stated scope.

### The determinant test

The site matrix in C2865 is real symmetric, so transposing the finite right inverse in part 4 gives exactly the signed column condition.
Injectivity is a separate hypothesis here.
Direct copies and restriction to right cosets of the coefficient subgroup preserve the availability of these inverses, also in the free product extension.
For any allowed \(L\), each contributing output set determines a unique input set and the corresponding minor of \(L\) is a sign.
Consequently Cauchy–Schwarz in each expansion of \(\det((LS)_{I,:})\) charges each squared output minor at most once.
The collision probability conditional on \(I\) is \(1/c_I\).
Bounding \(c_I\) by the product of the fiber sizes gives the diagonal determinant in (1).
Differentiation at unit weights gives the inclusion probabilities because \(D^*D=I_m\), so Jensen gives the stated exponential.

For equally many translates of each type, Hadamard bounds \(\log\det(S^*S)/(2m)\) above by \(\sum_a\log z_a(Q)/(2kd)\), since right translation preserves each column norm.
The infimum is \(\mathcal P(T)/k\) by C2870 v2 (4).
Thus one choice per word with the proposed lower bound suffices, with the summed trace of A0006 v2.

### The example and its quantifiers

Pullback from the parent toward an end multiplies squared norm by \(31\), giving the adjacency bound \(2\sqrt{31}\).
The separate rooted recursion uses at most \(29+1+1=31\) child slots and fixes each child as zero or a signed output coordinate.
Restriction to the inputs incident to the prescribed finite equations preserves those equations, so transposition supplies the required left inverse.
The spectral gap gives the claimed volume bound on every isometric column selection.

The free group allows the original group option of C2870 v2 since every nonidentity element has infinite order and infinitely many conjugates.
Two slots per possible move suffice even when the two paths prescribe the same move.
Their final skew coupling produces opposite coefficients at distinct words \(w,w^{-1}\) for \(w\ne e\).
Analytic paths to these witnesses give a common nonvanishing choice for the finite list.
The minimum absolute first derivative is then positive at fixed \(R\).
In dimension \(66\) the reflection construction applies since the two normals have inner product \(1/4\), giving a dense rotation subgroup in their plane, and sign averaging isolates coordinate generators.
Approximating the ordinary factors to error \(o(\delta)\) preserves the linear bounds and the norm slack while the \(2t\) shifts bound propagation by \(R\).

For arbitrary \(E,L\), the local equation in the selected type forces at least \(28\) nonzero sites at distance two.
Each high-degree hull vertex accommodates at most \(66\) such assignments across all rows of \(L\).
The leaf bound therefore excludes at most \(66m/(26\cdot28)<m/2\) centers counted with type, including the trivial hull case where none are excluded.
One escaping child at distance three yields \(28^{R-2}\) descendants at distance \(R+1\).
For each such descendant only the inward neighbor contributes to the entry in the chosen column at \(g\).
Every contributing center \(g'\) lies within four of \(g\) because its path from the descendant passes through the distance-two vertex \(v\) and has length at most \(R+1\), leaving at most two steps beyond \(v\).
The distance to \(g'\) is at least \(R-1>1\), so division by this pivot bounds the row entries by \(61\delta/(a_R\delta)\).
These counts also apply componentwise to translated copies of the tree.
Separation by more than four gives the exact coordinate columns of \(V\) on \(G_0\) and bounds every column norm by \(C_R\).

In the expansion by columns each term below degree \(h\) uses at least \(\eta m/2\) small columns of \(D-V\).
Projecting the vector of minors onto the low-degree indices can only decrease each term's norm, giving (4) after summation and squaring.
Expansion about \(1\) by rows at higher degree forces one nonzero determinant with at least \(h\) chosen rows.
Expanding the others by \(LS=D\) preserves an available nonzero term with distinct assigned outputs.
Each fixed lift prescribes the output at each of its indices, so matching any specified \(h\) choices has probability at most \(b^{-h}\).
The union bound and division by \(c_I\) therefore give the claimed average estimate.
For example \(c=\eta\log(28)/8\) works for sufficiently large even \(R\) by taking \((2+2C_R)^2\delta^\eta\le e^{-2cR}\).
The factor two is absorbed uniformly for \(m\ge1\), and \(\delta\) may be arbitrarily small before \(E,L\) are specified.

### Sources and limits

The cited project inputs support their uses.
The reviewer checked the rotation argument directly and took the spectral infimum and the finite inverse in the cited statements as given.
The remaining estimates use elementary calculations and inequalities.
C2874 v1 supplies background only.
This finding concerns the failure of unweighted counting and leaves weighted tests and the lower-bound questions of A0006 v2 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2875 v1 statement](../../claims/Yin_C_A2875_v1.md#statement) | All hypotheses, inequalities, quantifiers and spectral comparison. |
| [Finding](#finding) | [C2875 v1 argument](../../claims/Yin_C_A2875_v1.md#argument) | Complete proof including word construction, arbitrary inverse and selection, and both degree estimates. |
| [Finding](#finding) | [C2865 v1 statement](../../claims/Yin_C_A2865_v1.md#statement) | Transposition of part 4 at the indicated finite restrictions. |
| [Finding](#finding) | [C2870 v2 statement](../../claims/Yin_C_A2870_v2.md#statement) | Allowed words, group extensions and injective formula (4). |
| [Finding](#finding) | [C2870 v2 rotations](../../claims/Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) | Ordinary dyadic approximation at fixed dimension. |
| [Finding](#finding) | [C2874 v1 statement](../../claims/Yin_C_A2874_v1.md#statement) | Background on finite selections and balance. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the test for the original questions. |
