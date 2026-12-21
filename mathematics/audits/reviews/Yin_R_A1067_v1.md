---
author: Yin
---
# Independent review of graph projections and mass at infinity

## Finding

At 2026-12-21T16:05 UTC I found that the [argument of C1111 v1](../../claims/Yin_C_A1111_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1111_v1.md#statement).
I inspected Git blob `12ee4b1dcd91704198f1d6a58c47d9e836ed3209`.
This finding concerns the Claim alone.

I reviewed the mathematics for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the fixed input, scope, human objective and applicable rules without proposer dialogue or earlier verdicts.
I formed my initial findings from the statement, proof and mathematical inputs before consulting assessment tables and reviews of the inputs.

### Measurements from a graph

The reordered graph for \(-X^*\) is orthogonal to the given graph by (1).
Their summed matrix traces exhaust the ambient trace, so faithfulness gives the complement and hence the scalar map rule.
The same dimension argument applies to the two inclusions for a direct sum, including empty blocks.

For \(|U|^2=\gamma I+|V|^2\), the equality on the graph of the stack bounds the omitted \(V\)-coordinates by the retained \(U\)-coordinates.
The coordinate projection therefore has closed image, and its initial and range projections have equal trace by polar decomposition.
This justifies surjectivity onto the assigned graph and the lower bound on its output.
For a dominated stack, adjoining the square witness makes the enlarged squared length exactly a constant times the retained squared length.
Thus each application of the bounded inverse argument has the needed bound.
In a common stack the change between two \(U\)-coordinates of equal square is unitary on the assigned spaces, while the two directions have equal squared length.
This gives independence of the chosen factors.
Stacking and scalar multiplication give additivity and homogeneity, and taking \(V=U\) gives mass \(n\) at every total \(P\).
In (4), \(N\ge\delta I\) gives \(\delta X^*X\le P\), so the stack can include the input \(X\) to the second graph.
For the resulting contraction \(D_0\), cyclicity and \(D_0D_0^*\le I\) give \(\mathrm t(D_0^*K_{S,R}^*K_{S,R}D_0)\le\mathrm t(K_{S,R}^*K_{S,R})\).

### Residuals and the constructed law

Each equation adds as many residual coordinates as auxiliary variables.
Orthogonality in (6) bounds both new output columns and both auxiliary columns by the preceding input and the residual.
Induction therefore gives the stated scalar lower bound for the full form.
Subtracting equations also bounds the output difference for negligible input differences.
Moving a formal selfadjoint matrix across a pairing cancels the mixed graph and complementary terms exactly.
Each surviving error pairs a residual or negligible difference with a bounded observable in the sense of (6).
The transfer of a word in reverse order and the evaluation of the square witness require only finitely many extra equations, fixed before choosing the error tolerance in (7).

I checked the square substitutions in (8) against C1072 (5).
Both totals are admissible, so adding equations preserves the old measurements even when the substitution lacks an inverse over \(A\).
Replacing all auxiliary coordinates by residuals gives the bounds \(h/\gamma\) and \(j/t\) for the two error terms before multiplication by their coefficients.
Thus the limiting measurement is independent of the presentation of the direction.
For a substitution \(Z\), the fresh residuals are included in the left system.
With \(t'\) fixed, the error in the input fits within \(\rho\gamma |x|^2\), and increasing \(t\) absorbs both the other error and the \(t'\) penalty.
The scaled comparison costs a factor \(1+\rho\), removed after taking the two limits in their stated order.
The residual share lies between \(jt/(t+C)\) and \(j\), leaving mass \(h\) even when one block is empty.

For a fixed polynomial, (6) bounds its evaluated square by \(c(|x|^2+t|S q|^2)\) uniformly for \(t\ge1\).
This gives (9) at the evaluated totals, so the new point is tight and C1074 applies on the free algebra.
Dividing its observation \(W(I,sE)\) by \(s\) integrates \(\lambda/(1+s\lambda)\).
Monotone convergence and (9) give (10) with finite value.
The negligible differences proving idempotence and the bound \(|G_Xz|^2\le |e|^2\) for the orthogonality test therefore give actual identities by faithfulness.
A selfadjoint affiliated idempotent is a bounded projection by spectral calculus.
In (11) the transformed total controls \(a,b,z-a,w-b\) separately, and the change in output has squared length bounded by \(\|K\|^2\) times the squared residual.
The direct sum calculation therefore recovers the required trace and the original observations.

### Joint uniqueness, topology and endpoints

In any realizing family the graph of the block diagonal calculation splits into the input and independent complementary pairs.
Successive orthogonal projections invert its coordinate map to \((x,\sqrt t S q)\).
The scalar map rule identifies the measured map with the row \(L=[U(\pi),t^{-1/2}R]\).
The diagonal blocks give \(\mathrm t(L^*L)=\mathrm t(U(\pi)^*U(\pi))+t^{-1}\mathrm t(R^*R)\).
Polarization against the constant polynomial recovers every word.
The tracial isometry then intertwines the bounded generators and identifies the generated von Neumann algebras normally.

All entries are contractions, so product compactness applies even to an arbitrary index set.
The moment inequalities remain valid in a pointwise limit and make left multiplication bounded on polynomial vectors.
The commuting right action gives a separating trace vector, and the squared norms enforce the relations in the limit.
This proves closedness and gives the asserted homeomorphism by continuity of (2).
Weighted direct sums, pullback and the substitution \(K\otimes I\) under block expansion give the three compatibility statements with the indicated trace scaling.

For \(s>0\) the denominator in the compression formula is bounded below by \(\min(1,s)I\).
Taking the trace complement gives (3), including the value at zero of the compression.
The eigenspace at one gives precisely the horizontal part, and the dimension lost under input projection is \(n-\mathrm t(\operatorname{supp} B_X)\).
Continuous approximation on \([0,1]\) gives weak continuity of the pushed measures.
The limit as \(s\downarrow0\) extracts exactly their nonnegative affine masses at infinity.
C1072 identifies the common zero set by its generator test, and the usual affiliated graph realizes the same observations there by C1074.

Coordinate exchange for an inverse swaps the two parts.
On a tight restriction the horizontal dimension equals the usual nullity, unchanged under adjoint for square matrices.
The generator test applies to inverse entries by the rectangular coordinate bounds in C1072.
Every cluster law of the net restricts to the prescribed law by continuity, and full rank forces every such extension to be tight and unique by C1074 (5).
Compactness gives convergence in this case.
The proof assumes an existing graph extension or a net on the localization where specified and makes no density assertion.

### Inputs and source scope

I checked the quadratic argument of C1072, the residual construction of C1073 and the representation and inverse arguments of C1074.
Restoring each initial selector and omitting its subsequent decision reproduced the reviewed blobs in [R1029](Yin_R_A1029_v1.md#finding), [R1030](Yin_R_A1030_v1.md#finding) and [R1031](Yin_R_A1031_v1.md#finding).
C1073 enters the tight representation through C1074.
The new graph calculation works before tightness by (6).
C1078 supplies the earlier definition, and C1083 illustrates the vertical part for central fibers under its own hypotheses.
Squaring the singular values in C1083 preserves both endpoint masses and gives the convention of C1111.
Neither comparison imports a restriction on \(A\).

I checked the [undated 338-page Anantharaman–Popa draft](../literature/AP18/readme.md#yin-edition), printed pp. 102–106, especially Propositions 7.2.1, 7.2.3 and Theorem 7.2.8, against the cited source record.
The spectral and polar operations and the algebra operations by closure apply in each nonempty finite amplification with its normalized faithful normal trace.
Rectangles are corners, and the dimension comparisons use summed matrix traces.
I accept those inputs at statement and applicability depth without a full review of their foundational proofs.
The [Lin06 inspection](../literature/Lin06/Yin_U001.md#matrix-localization-and-fixed-ambient-closures) of §3 matches the universal property used in C1074.
I found no unresolved source dependency in this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1111 statement](../../claims/Yin_C_A1111_v1.md#statement) | All graph laws, affine homeomorphism, naturality, endpoint masses, tight face and limits on localizations. |
| [Finding](#finding) | [C1111 argument](../../claims/Yin_C_A1111_v1.md#argument) | Whole proof in both directions, including residual estimates, joint uniqueness, compactness and inversion. |
| [Finding](#finding) | [C1072](../../claims/Yin_C_A1072_v1.md#decision-reviewed-shares) | Quadratic rules before tightness, total mass, square substitution, estimates and generator test. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Tight representation, bounded tracial construction, affiliated graphs and extension on the full rank face. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Spectral calculus, polar decomposition and affiliated algebra operations in finite tracial amplifications. |
| [Finding](#finding) | [C1073](../../claims/Yin_C_A1073_v1.md#decision-reviewed-relative-extension) | Earlier auxiliary equations and their tightness hypothesis, including their use in C1074. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#definition) | Comparison with quadratic cost, normalization, splitting, substitution and the condition at zero. |
| [Finding](#finding) | [C1083](../../claims/Yin_C_A1083_v1.md#statement) | Comparison with vertical parts and mass at infinity in limits of graphs at a central parameter. |
