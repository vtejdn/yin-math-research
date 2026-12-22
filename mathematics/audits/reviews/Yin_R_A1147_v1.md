---
author: Yin
---
# Independent review of graph approximation and the cofinality of separation

## Finding

At 2026-12-22T01:43 UTC I found that the [argument of C1196 v1](../../claims/Yin_C_A1196_v1.md#argument) establishes its [whole statement](../../claims/Yin_C_A1196_v1.md#statement) at Git blob `8599623eff2f4e2bbb52a3b90e3ac2042079977d`.
The least cofinality is \(\mathfrak c\) whenever the specified group admits \(u\in R\setminus D\).
The example has torsion and gives no conclusion about equality of the two closures for all torsion-free groups.
This review concerns the Claim alone.

I reviewed the mathematics for Yin as an isolated agent outside proof development and repair.
I received the fixed inputs, scope, rules and human objective without proposer dialogue or prior verdicts.
I formed my initial findings from the statements, proofs and necessary mathematical inputs before consulting assessment tables or earlier project reviews.
I checked [C1195 v1](../../claims/Yin_C_A1195_v1.md#argument) at Git blob `ae9f803cf399ac6fc65e07cecc5a94cb14e56960`.

### Strong convergence for independent weights

Stacking \(B/\sqrt\delta\) and \(\sqrt{t/\delta}\,Y\) gives the inverse in (1) with the two weights from (4) after factoring out \(\delta\).
The [pivots in C1194](../../claims/Yin_C_A1194_v1.md#algebraic-least-squares) apply because both closures contain inverses of their affiliated units.
The updated positive coefficient stays bounded and its subtraction formula keeps its entries in the algebra.
The geometric series applies locally in norm since the coefficient of the quadratic form dominates \(\delta I\).
Its inverse sends \(B^*h\) to the unique minimizer, so the nonnegative minimum and positivity of the compression give both contraction bounds.

With a gap \(c\), the component perpendicular to the kernel changes the fitted vector by at most \(\|h\|/(c\sqrt t)\).
The resulting lower bound for the minimum in (4) and the upper bound from each fixed kernel vector require no relation between \(\delta\) and \(t\).
Weak convergence to a projection \(P\) gives strong convergence since \(\limsup\|P_{\delta,t}h\|^2\le\langle Ph,h\rangle=\|Ph\|^2\).

For the spectral cut, the difference of the two inverse coefficients factors through \(\mathbf1_{(0,c)}(|Y|)\).
Compression cannot increase its rank.
Projecting the new closed image onto the orthogonal complement of the old closed image leaves just the closed span contributed by that spectral band.
Its dimension is at most \(\epsilon_c\) by polar decomposition with the summed matrix trace.
Thus each replacement costs at most \(2\sqrt{\epsilon_c}\) in trace \(L^2\), independently of the weights.
Normality of the finite trace gives \(\epsilon_c\to0\), including when the kernel is nonzero.
Testing the cut family on the finitely many trace vectors and then using bounded right multiplication on a dense set verifies the transfer to strong convergence.

### Recognition of graphs

In the [equations of C1191](../../claims/Yin_C_A1191_v1.md#testing-scalar-expressions), the condition \(w=Y^*q\) selects the initial support module and \(Y^*(Yw-z)=0\) prescribes the final component of \(z\).
Thus the equations for a relative inverse use only affiliated algebra operations, with independent auxiliary coordinates.
The [coordinate construction in C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) applies over the stated \(A\) and permits separate input and output slots even for the identity.
Successive letter coordinates have unique values once their inputs are given, so the affine group system preserves the projected kernel.

The left support of \(B(I-Y^\dagger Y)\) represents both the affiliated image and the closure of the Hilbert space image.
For the graph isometry the top factor \((I+X^*X)^{-1/2}\) has Hilbert space range \(\operatorname{Dom} X\) and is an affiliated unit.
This identifies the two graph projections even for unbounded \(X\).
Conversely the matrix rings over \(R\) are star regular by positive definiteness, so rectangular relative inverses also have entries in \(R\), by embedding in a square corner.
Recovering \(X\) uses the inverse of the upper left block on the right of the lower left block.
Only affiliated invertibility is needed here.

### Analytic parameters and normal functionals

For a cofinal set of size \(\kappa<\mathfrak c\), the common zero sets of its tails cover the interval by pointwise eventual vanishing.
If every tail contained a nonzero analytic function, the union would have size at most \(\max(\kappa,\aleph_0)<\mathfrak c\).
This also works for complex values and requires no regularity of the continuum.
For several variables the induction gives a tail for each fixed first coordinate.
Choosing one nonzero section per cofinal starting index bounds the number of such first coordinates for that tail by the same countable estimate.

Right multiplication in (5) cancels the perturbed coefficient because \(I+\delta^{-1}B_1^*B_1 Q_s^{-1}=(Q_s+\delta^{-1}B_1^*B_1)Q_s^{-1}\).
The extra row is over \(A\) after scalar rescaling, so (3) applies before either limit.
The two-variable result gives one tail for this \(x\).
For each fixed functional on it, the bound \(1/\delta\) suffices for the strong limit as \(s\to\infty\), by continuous calculus on the positive contractions.
Normality passes this bounded limit, with no bound needed across functionals.
The upper left block of \(P_x\) dominates \((1+\|x\|^2)^{-1}I\), giving the final norm limit.
Differences of squares and complex linearity recover all of \(A_+\) from smaller observations using only finitely many tails per element.
The summed diagonal formula of C1194 then applies to both sides over \(R\cap\mathcal M\).

### Sharpness and the inputs

The four quadratic forms in C1195 recover both diagonal entries and both off-diagonal entries by polarization.
If they all belonged to \(B_D\), graph recovery would put \(u\) in \(D\).
The separating real linear functional from basis extension annihilates \(1\).
I checked its use and that of any prescribed homogeneous variation via C1195 (4), including the empty-fitting Gram identities, the two least squares comparisons and the faithfulness argument for equality in the leading coordinate.
On the finite real span of the test elements and \(1\), the trace pairing with the dense selfadjoint group polynomials has zero annihilator and hence fills the dual.
The chosen \(h\) has trace zero, so the opposite perturbations have equal squared norm \(1+t^2\tau(h^2)/4\).
Their difference of readings has numerator \(2t\tau(hK(o))\), verifying the single positive rescaling for the whole list.
Including the distinguished observation at every index gives persistent disagreement, while increasing the integer coordinate ensures convergence to \(\delta_e\).
Finite expressions over a countable group use at most continuum many scalar choices, so the directed family has size at most \(\mathfrak c\).
The lower bound applies to differences of arbitrary normal states, and membership in \(D\) rules out persistent disagreement at any cofinality.

For [C131 v1](../../claims/Yin_C_A0131_v1.md#argument) I checked the tensor equalizer against [JZ19, Propositions 4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization), the outer denominators and the sign of the finite-rank commutator.
The criterion quantifies both the fraction pair and the finite-rank operators existentially for each scalar.
For [C177](../../claims/Yin_C_A0177_v1.md#argument) the remaining cell line has eigenvalue \(m/(n+m)\) and its projection has first diagonal entry \(m/[n(n+m)]\).
At \(c/(a+c)\) the [periodic evaluation](../../claims/Yin_C_A0173_v1.md#periodic-specialization-of-a-proposed-rational-projection) on \(n=ak,\ m=cs\) therefore gives a nonzero entry exactly when \(k=s\).
The denominator never vanishes, so this contradicts the [bounded rank of the numerator](../../claims/Yin_C_A0173_v1.md#a-finite-sum-of-products-for-every-rational-numerator) on arbitrarily large square subarrays.
The spectral projection is a kernel projection over \(D\), hence belongs to \(R\).

I checked the corresponding coverage of [R1142](Yin_R_A1142_v1.md#finding), [R1145](Yin_R_A1145_v1.md#finding), [R1146](Yin_R_A1146_v1.md#finding), the [self-review of C131](Yin_R_A0165_v1.md#group-algebra-criterion) and [R176](Yin_R_A0176_v1.md#spectral-atoms).
Restoring the initial selectors and omitting the later decisions reproduced the reviewed blobs for C1191 and C1194.
I used the recorded [regularity and relative inverse facts](../literature/JZ19/Yin_U001.md#regular-closure-definitions), [polar decomposition and affiliation](../literature/AP18/Yin_U003.md#polar-commutation) and [tracial predual identification](../literature/AP18/Yin_U003.md#l1-predual-interface) at their indicated scopes.
I found no unresolved dependency in these uses and did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1196_v1.md#statement) | All graph, weight, cofinality, state, realization and example assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1196_v1.md#argument) | Whole proof including both directions of graph recognition, rank estimates, analytic sections, iterated limits, lower bound and sharpness. |
| [Finding](#finding) | [C1191](../../claims/Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | Finite homogeneous equations for regular matrices on affiliated columns, including nested relative inverses. |
| [Finding](#finding) | [C1194](../../claims/Yin_C_A1194_v1.md#marked-observations) | Positive scalar pivots for the matrix inverse condition and both marked evaluation formulas. |
| [Finding](#finding) | [C1195](../../claims/Yin_C_A1195_v1.md#statement) | Choice of a separating column, homogeneous variations and simultaneous exact realization by opposite polynomial perturbations. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Scalar regular membership with all finite-rank and fraction witnesses existential. |
| [Finding](#finding) | [C177](../../claims/Yin_C_A0177_v1.md#decision-spectral-atoms) | The group trace case of the interior rational spectral projections in the regular closure outside the division closure. |
