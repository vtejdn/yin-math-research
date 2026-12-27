---
author: Yin
---

# A single kernel column with finitely many deleted outputs

## Finding

At 2026-12-27T21:21 UTC I completed an independent mathematical review for Yin of the full statement and argument of [C2141 v1, dated 2026-12-27T21:19 UTC](../../claims/Yin_C_A2141_v1.md#decision-initial).
I find all three parts proved at the stated scope.
I worked in a separate agent context and took no part in developing the proof.
I formed my judgment from the fixed mathematics, the relevant Task contracts and the necessary mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no proof development discussion, author defense or earlier finding on C2141.

### Deleted outputs and the free equation

In the absence of a finite hitting set, the vertices already used at each finite stage leave an inconsistent simple cycle available for the next choice.
Conversely a disjoint sequence cannot meet a fixed finite set in every cycle.
An input in a hitting set can be replaced by all its output neighbors because its degree is finite.
Splitting a closed walk at a repeated vertex reduces it to shorter closed walks, ending with backtracks and simple cycles.
Their multipliers are trivial and remain so under conjugation by the path to the split.
Thus any two paths to one surviving site give the same lift, since following the first and reversing the second gives multiplier \(q^{-1}p\) for the respective multipliers \(p,q\).
This also permits isolated input sites.

Projection distinguishes different input sites of the same type.
At each surviving output the path rule collects exactly the summands in the original equation.
Each edge to a deleted output supplies at most one lifted output, so \(\# E\) is bounded by the stated degree sum even when several edges end together upstairs.
At a deleted output, summing the lifted equations in its fiber recovers the original equation.
This proves both directions of (4) with the support restriction.
The map \(\xi\mapsto C^*BJ\xi\) is injective there by injectivity of \(B\), including the case \(E=\varnothing\) where the supported kernel vanishes.
A matrix coefficient of the right translations of two finitely supported columns vanishes outside a finite set of translating elements.
Approximation therefore gives weak convergence to zero along distinct elements, inconsistent with a fixed positive norm in this finite-dimensional kernel space.

For \(X=B^*B\), the multiplier \(t\lambda/(1+t\lambda)\) is bounded by one and tends to one off zero.
Its action converges strongly to the identity since \(X\) has zero kernel.
This proves (5) without a spectral gap.
For each fixed source space take \(W\) to be the finite union of the supports of \(B^*C\) on the coordinate vectors, augmented by the identity.
The exceptional columns in the tree argument of C2138 number at most \(1+\sum_{w\in W}|w|\).
For any other reduced suffix \(v\), all translated sources in \(Wv^{-1}\) end with the inverse first letter of \(v\).
On that branch the Hankel column vanishes by nonreduction.
On each other branch invertibility of the positive compressed equation makes its restriction a linear function of at most \(b|B_r|\) boundary values for propagation bound \(r\).
Together with the empty row this gives a finite bound uniform in \(t>0\), even though the source values in (5) scale with \(t\).
Every larger minor vanishes in the coordinatewise limit.
Only the limiting column needs the fiber bound of C2138 (1), and it has bound one in each entry because it is supported on \(\widetilde S\).
Thus C2138 (2) applies with the signed free alphabet, giving membership in \(D_G\) and exponential square norm tails in the projected word length.

### Coefficients and the actual range

The free separator argument of C2136 applies before any test on the quotient.
For both \(B\) and \(B^*\) its real coefficient field with \(\mathrm i\) adjoined is exactly \(K\).
The compositum with the conjugate fields is finite over \(K(t)\).
The constant and leading coefficients of a cleared irreducible equation restrict the zeros and poles of a nonzero element to finitely many arguments.
Applied also to a real or imaginary part minus a rational level, this precludes distinct lower and upper limits by continuity on a final interval.
The finite limits form a conjugation-stable field.
In a cleared polynomial dependence among representatives, scaling by the largest degree leaves at least one nonzero leading coefficient in \(K\).
This gives the claimed degree bound for \(L\) by testing any finite independent list of limits.

For \(Q=BB^*\) and \(h=C\eta\), the limiting quadratic form is finite precisely when \(h\perp\ker Q\) and \(\int_{(0,\infty)}\lambda^{-1}\,d\langle E_Q(\lambda)h,h\rangle<\infty\).
Writing \(B=Q^{1/2}V\), the partial isometry \(V\) is an isometry onto the support of \(Q\).
The solution is then \(V^*Q^{-1/2}h\) on that support, with squared norm equal to the integral.
This tests the actual range even at a continuous spectral edge.

The field of limits need not have been embedded as constant functions in \(\mathcal K\).
For a representative tending to \(a\), the highest coefficient in \(t\) of a cleared relation is a nonzero polynomial \(P\) in the function variable.
Boundedness gives \(P(f)=O(t^{-1})\), hence \(f-a=O(t^{-1/m})\) for the multiplicity \(m\) of \(a\).
Newton iteration using the separable minimal polynomial has denominator bounded away from zero eventually and squares the error at each step.
This validates the \(O(t^{-2})\) replacements within \(\mathcal K\).

Since \(0\le H(t)\le tI\), replacing the basis on both sides of the compression changes it and its trace by \(O(t^{-1})\).
An unbounded trace tends to infinity by monotonicity.
After division by the respective traces, the two compressions differ by \(o(1)\), since the norm of a positive matrix is at most its trace.
The limit therefore has entries in \(L\), is positive and has trace one.
Every bounded direction has zero quadratic form there and lies in the kernel.
The dimension strictly drops while retaining every solvable source, and bounded trace at termination gives solvability on the entire remaining space.
The same replacement in the final compression recovers the solution Gram matrix over \(L\) by polarization.
For each solution coordinate the replacement error in (5) is \(O(t^{-1})\) by the bound \(t\|B\|\).
The approximating coordinate belongs to \(\mathcal K\) by finite support and right translation invariance.
No field enlargement depends on \(E\) or the quotient.

The zero sums and all forbidden coordinates span only finitely many independent rows over \(L\).
Elimination and the isometry \(J\) give a basis downstairs with entries and Gram matrix over \(L\).
For the matrix \(U\) of these basis columns the projection is \(U(U^*U)^{-1}U^*\), with zero projection for an empty basis.
On \(\delta_o\) it agrees with \(P\) because \(P\delta_o\) lies in this subspace and the residual is orthogonal to the whole kernel.
For all identity columns of the fixed lift the same \(L\) works, so \(b-\sum_j P_{jj}(e)\) belongs to \(L\) with the prescribed trace convention.

### The border and the quantifiers

For a realization \(x=\alpha M^{-1}\beta\) from C1985 take \(u=\beta\), \(v=-\alpha\), \(c=0\).
For every realization the rational block eliminations give \(\operatorname{diag}(M,x)\).
The nonzero range support of \(x\) has strictly positive trace, so C2131 (8) forces the integer free rank to equal \(l+1\).
C1985 transports rationality of the kernel projection in both directions through the eliminations.
The scalar relative inverse identities hold on the two supports and their complements, including for unbounded affiliated \(x\).

In the affiliated module the first block equation gives \(P=TDP\).
Taking adjoints and inserting \(P^2=P\) gives \(P=TDP^2D^*T^*=TzT^*\).
The entries of \(T\) are rational by Gram inversion, so this one corner suffices.
Part 1 gives \(z\) from the last component at the identity because a bounded convolution operator is determined by its identity column.

The existential fraction equation in [A0003](../../tasks/Yin_T_A0003_v3.md#contract) is precisely the one in C131 v1.
Its tensor argument uses epicity inside the regular closure and the dominion property for its inclusion in \(U_G\).
The outer denominators cancel on the two different sides, and the negative sign in the finite-rank tensor solution gives \(sP_e b-aP_e t\).
Thus deletion amounts to closure under every scalar kernel projection in \(D_G\).
The zero scalar already has projection one.
Failure supplies one nonzero scalar whose projection is outside \(D_G\), before choosing any realization or lift.
For every such choice (3) and part 1 exclude (1), which forces the disjoint cycles.
The support test suffices for rationality, and the disjoint cycles are necessary for failure of deletion.
Universal deletion and the integrality question of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) remain undecided here.

### Sources and scope

I found the direct sources adequate for these uses.
I checked the selected statements, arguments and review bindings of the five dependencies at the interfaces below.
[R2100](Yin_R_A2100_v1.md#finding), [R2107](Yin_R_A2107_v1.md#finding), [R2105](Yin_R_A2105_v1.md#finding) and [R1952](Yin_R_A1952_v1.md#finding) independently cover the corresponding fixed arguments.
[R165](Yin_R_A0165_v1.md#group-algebra-criterion) is a self-review.
I checked the C131 criterion against the recorded [JZ19 inspection](../literature/JZ19/Yin_U001.md#epic-rank-linearization) of Propositions 4.2 and 6.1.
I did not repeat the underlying literature audits or review either Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2141 v1 statement](../../claims/Yin_C_A2141_v1.md#statement) | All three parts, including disjoint cycles, translations, the uniform field and every realization and lift in the failure assertion. |
| [Finding](#finding) | [C2141 v1 argument](../../claims/Yin_C_A2141_v1.md#argument) | Whole proof including (4)–(5), the actual range, approximation and dimension descent, projection recovery and all implications in (3). |
| [Finding](#finding) | [C2131 v1](../../claims/Yin_C_A2131_v1.md#decision-reviewed-support-walks) | Path independence on surviving components and the upper bound by the integer free rank in (8). |
| [Finding](#finding) | [C2138 v1](../../claims/Yin_C_A2138_v1.md#decision-reviewed-projection-series) | Tree cut in (5) for arbitrary fixed finite source sites and the word-series criterion (1)–(2) with one supported word per fiber. |
| [Finding](#finding) | [C2136 v1](../../claims/Yin_C_A2136_v1.md#decision-reviewed-finite-discrepancies) | The common free coefficient field for the two Gram resolvents before imposing quotient conditions. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Linear realizations, affiliated Gram inversion and rational transport of kernel projections over the given group. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular closure detected by the unrestricted finite-rank equation and its equivalence with division closure under the scalar kernel criterion. |
