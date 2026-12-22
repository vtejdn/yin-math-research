---
author: Yin
---

# Singular tails of rows, entries and rational combinations in a minimal equation

## Finding

At 2026-12-22T21:00 UTC I found that the full [argument of C1312 v1](../../claims/Yin_C_A1312_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1312_v1.md#statement) as registered at 2026-12-22T20:58 UTC.
I performed this initial independent review for Yin as a separate agent with no role in developing the proof.
I read the claim, its mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope, without proposer discussion, defenses or prior findings on this claim.
After forming my findings I checked [R1143](Yin_R_A1143_v1.md#finding) and [R1264](Yin_R_A1264_v1.md#finding) for the corresponding expansion and minimality arguments.
This conclusion is conditional on the specified smallest failure and gives no verdict on existence or Task completion.

### Directed comparisons

The summed trace makes the positive singular tails invariant under adjunction even for different input and output sizes.
On the low spectral subspace of \(U\) at \(e^s\), the restriction of \(A_0U\) has norm at most \(e^s\) for a contraction \(A_0\).
Its high subspace therefore has trace at most \(N_U(s)\).
For \(A=A_0P\) the expansion \(P=I\vee |A|\) costs exactly \(\operatorname{Tr}\log P=J(A)\) on the right of [C1192 (4)](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction).
There the bounded regularization gives ordered tails and the half trace of the log difference for the squares.
The trace derivative along the conjugation path is \(2\operatorname{Tr}\log P\).
Fatou's inequality removes the regularization, and truncating both factors changes the product by rank tending to zero, so the estimate and order survive for arbitrary affiliated \(U\).
Restricting to \(s\ge0\), applying the adjoint estimate on the right and adding the directed bounds gives (4).

Every tail is finite pointwise.
The inequality \(N_{AD}\le N_D+(N_{AD}-N_D)_+\) gives the product bound even for infinite moments.
For (5) the block diagonal adds \(N_Z\) exactly, and each summing map costs at most its source dimension times \(\log\sqrt2\).
A stack uses just one such map.
Consequently all comparisons integrate nonnegative functions, and \(L(T,U)=E(T,U)+E(U,T)\) needs no subtraction of infinite values.

### The two minimality conditions

In [C1311](../../claims/Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure), the bound for smaller pairs in the sequence problem applies at any fixed size and coefficient bounds, since only finitely many pairs then occur.
For an individual failure only finitely many smaller matrices are used at a time.
The label normalization preserves the edge count and singular law.
Restriction to the generated subgroup preserves the trace and spectral cuts by the right coset decomposition in [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [C169](../../claims/Yin_C_A0169_v1.md#finite-index-and-free-factors).

In [C1311 (5)](../../claims/Yin_C_A1311_v1.md#deleting-a-row), \(q\le p\) and \(qX=0\) give \(XBpX=pX\), and only row \(i\) of \(BpX\) can survive.
The complementary term \(Z\) has bounded \(J\) since \(B_0X\) is a contraction, also when the sole row is removed.
Thus \(e_i^*(BX-BZ)\) has bounded \(J\) by (4) and (5), which suffices to compare \(X\) to \(x\).
Compression gives the converse.
Splitting a row preserves every edge and adds one nonempty vertex.
The new kernel is contained in the old one, so \((B')^\dagger B'X=X\).
The stack of \(BX\) and \(vX\) recovers \(B'X\) by a bounded map, while bounded left multiplication gives the reverse comparison to \(X\).
The adjoint yields the column versions, and \(N_x\le1\) bounds the excess integral by \(E(X,x)\).

### Integral rank and the row tests

A deletion preserving rank would give \(p=q\) and \(X=Z\), contradicting divergence, eventually for the sequence.
Under the integral rank hypothesis the successive strict increases on adjoining rows are one, and reaching full row span early would permit deletion.
The same reasoning on columns gives the square affiliated inverse.
In the triangular support case injectivity on the first coordinate and density after projection force both square diagonal blocks to have full rank.
They have smaller pairs by deletion, so the displayed triangular inverse has bounded \(J\).
This excludes singleton vertex support for size greater than one.
For size one a single edge already has inverse norm at most one.
If \(x_j=0\), deleting column \(j\) leaves an injective matrix with the shortened \(x\) equal to \(B_1^\dagger e_i\).
This bounds \(J(x)\), contradicting \(J(X)\le J(x)+E(X,x)\).

A replacement with \(wx\ne0\) keeps the row nonempty and all columns occupied, including in size one.
Fewer edges lower the pair, also after collecting coincident terms.
For a common denominator \(h>0\), \(D(w)^\dagger=h(hD(w))^\dagger\).
The finite coefficient set bounds \(h\) and the cleared coefficient norm independently of the labels.
The rank of \(D(w)X\) equals that of the cleared matrix.
Subtracting left multiples of the unchanged rows from row \(i\) gives rank \(n-1+\operatorname{rk}(wx)\).
Integrality and faithfulness force the nonzero pivot to have rank one.
The identity \(D(w)x=e_i(wx)\) verifies the order in (6), and \(e_i^*Bx=1\) verifies its second equality.
The bounded \(J\) of \(D(w)^{-1}\) therefore controls the reciprocal and \(E(x,wx)\).
Bounded \(w\) controls the reverse, and \(wD(w')^{-1}e_i\) gives the ratio with the correct order.
Coordinate tests are allowed since \(d\ge2\).

The sum of the \(z_\alpha\) is one.
A fixed nonzero rational relation would give a shorter test with \(wx=1\), hence \(J(X)=L(1,X)\) bounded by (2).
For nonconstant \(a\), each vector \((a_\alpha-a_\gamma)_\alpha\) is nonzero and has a zero component.
The finitely many corresponding tests give (3) by (2) and the two directed bounds for adding or subtracting \(a_\gamma\).
In a sequence the estimates allow varying group labels under the fixed coefficient restrictions.
Exclusion of relations holds eventually for each fixed relation, with no common cutoff claimed over all rational vectors.
Adjunction preserves the rational coefficients and reverses the order of the products.

### Source coverage

I found the source coverage adequate.
I accepted the recorded [AP18 §§2.2 and 7.2](../literature/AP18/readme.md#central-spectral-variables), including Proposition 7.2.3 and Theorem 7.2.8, for spectral calculus and closed affiliated operations in finite tracial matrix algebras.
I also checked the [support trace identities](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) and [rank invariance under invertible factors](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) at this scope.
The summed matrix trace rescales the normalized trace and assigns one unit to a scalar coordinate.
I did not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1312_v1.md#statement) | Both minimality conditions, (1)–(3), excess integral, nonvanishing, reciprocal and ratio bounds, independence, coefficient quantifiers and adjoints. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1312_v1.md#argument) | Whole proof including (4)–(6), infinite moments, splitting, deletion, support patterns, rank of the pivot and rational weights. |
| [Finding](#finding) | [C1311 statement](../../claims/Yin_C_A1311_v1.md#statement) | Minimal pairs, normalization, uniform bounds at smaller pairs, rank losses and integral rank consequence. |
| [Finding](#finding) | [C1311 deletion](../../claims/Yin_C_A1311_v1.md#deleting-a-row) | Equation (5), possible kernel and passage to the square inverse. |
| [Finding](#finding) | [C1192 expansion](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Ordering and (4) through the two limiting arguments for arbitrary rectangular affiliated inputs. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#central-spectral-variables) | Recorded §§2.2 and 7.2 for polar decomposition, spectral cuts and affiliated operations. |
