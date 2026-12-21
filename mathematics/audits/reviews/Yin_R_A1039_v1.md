---
author: Yin
---
# Independent review of rank bounds for averaged kernel projections

## Finding

At 2026-12-21T12:15 UTC I independently checked the entire statement and argument of C1081 v1 for Yin at Git blob `d37a7436cdac083240b7690a6794a9eb0a3799c7`.
I worked in a separate agent context with no role in developing or repairing the proof.
I received the fixed input, scope and research objective without development dialogue or prior conclusions on the candidate.
I formed my findings from the mathematics and the specified inputs before consulting the assessments and earlier project reviews of the dependencies.

The proof establishes (1)–(4) and (4') with the stated equality cases.
The divergence in (2) concerns the averages of a kernel projection and its first diagonal entry.
The integral matrices on these groups satisfy the nonnegative lower bound.
This review makes no completion judgment on A0006.

### Graphs and logarithms

The auxiliary component of the graph map is an isometry, so the Gram operator on the allowed subspace is bounded below by the identity.
Its first component times its adjoint is \(D_K\).
The bound \(0\le D_K\le4\) gives (6) by functional calculus and positivity of expectation.
For \(T_0\) the auxiliary coordinate is free and the row after division by two uses the projection \(S_2\).
A first success at \(m\) bounds the negative logarithm of the diagonal average by \(\log 5+m\log4\), integrable for the stated geometric law.

In (7) the two choices of the first line each have the independent fair bit law.
Exactly one has the incoming edge closed.
The endpoint maps of C563 apply separately to these choices, including the interval consisting of a single site.
The common \(v\) commutes with both lines, and \(v^j-v^l\) has zero kernel for \(j\ne l\).
On a match, \(x,y\) each contribute one squared input norm and the four transported coordinates each contribute \(j+1\).
The disjoint interval and offset projections give orthogonality within each choice, and the two choices occupy separate coordinates.
Thus the coefficient in (8) is \(1/(4j+6)\).
Since \(W/\sqrt2\) is a coisometry, \(WQW^*=2\pi_{\ker L}\), which doubles this coefficient in \(CWQW^*C^*\).
Eliminating \(t\) leaves exactly \(1+12+12\) columns, and clearing the scalar denominators preserves the kernel.

Conditional on a choice and length, the plane words use disjoint columns.
After averaging over both choices and all lengths the probability of no success tends to zero, while each \(j\) contributes \(2(1-p_j)\) to the sum of those probabilities over \(n\ge1\).
The lower bound in (6) gives injectivity.
For the full expectation, faithfulness gives \(Q_0\Pi_{T_*}=0\).
The constant and linear coefficients of \(Q_0(0,-z\xi,\xi)^{\mathsf T}\) kill the two auxiliary blocks separately, leaving only the first compression to test.
For each injective operator the compression on the indicated first coordinate gives mass at least \(\tau(E_n)\) up to \((4/3)4^{-n}\), since any excess dimension would meet the strictly higher spectral space.
The sum trace introduces no factor of \(1/25\).
The intervals from this threshold to the preceding one for \(n\ge2\) contribute at least \(\tau(E_n)\log4\) each to the negative logarithmic integral.

### The two original averages

The bilateral shift and the translated diagonal functions satisfy the required conjugation identity.
A nonzero net shift has zero diagonal, so the diagonal calculation extracts precisely the constant coefficient in \(z\).
The common lower bound \(VV^*+K\ge1/4\) and the spectral gap \((0,4/9)\) for \(Y_RY_R^*\) justify the two uniform approximations.
Between successive marks the image is the line with coordinates \(2^{-i}\), giving the normalization in (11).
Marks occur in both directions almost surely, and a bounded search for the first length and the neighboring marks uses only finitely many lamps.
The resulting rational cylinder functions therefore converge in rank.

I checked the same marker and support comparison in C1079.
On the event with no mark in the first \(n\) positions the compression of \(\mathbb E_H(P)\) is at most \(3\cdot4^{-n}\), and the sum of the event probabilities diverges even with just one choice of first line.
The [finite quotient argument](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) applies because reducing shifts modulo the period and adding the lamps in \(C_2\) within each residue class eventually separates each fixed nonidentity element.
The positive eigenvalue product of the integral Gram matrix is at least one, and the upper semicontinuous truncated logarithm with value zero at zero preserves the lower bound in the weak limit.
In C516 the two coordinate compressions of the graph retain the respective supports, and the restriction used for each integral system retains its full kernel.
Removing that kernel and integrating the two positive spectral counts gives finite logarithmic tails on \(R_{\mathbb Q}(H)\).
This excludes \(\mathbb E_H(P)\) there.

### Rank over the complex closure

The permutation amplification is a direct sum of regular representations after the indicated change of indices.
Dividing by \(N^4\) preserves the trace summed over the original matrix coordinates.
Conjugation cancels the shift labels off the crossing faces, each of rank \(1/N\) in one copy.
The last two terms of C417 (8) reduce to \(A^\dagger(I-BB^\dagger)\) and \(-(I-A^\dagger A)B^\dagger\).
The resulting three-term bound holds even at a change of kernel.
Thus cutting the shifts in any fixed finite coefficient expression costs \(O(1/N)\) in rank and leaves a finite partition by lamp configurations.
The diagonal averages themselves remain exact.

After fixing the first line there are only finitely many families in a box.
For the word tests the two zero endpoints in the reserved window uniquely determine \(t,j\), also for \(j=0\).
Thus the pair of patterns changes only the designated family, even for overlapping vertical windows.
Outside the coefficient columns each family's disjoint trials leave infinitely many fair choices almost surely, independent across families conditional on the revealed data.
For (13) the largest differing digit outweighs the entire tail to its left.

In (14) the vector \((1-S/2)\delta_h\) lies on the nonnegative half-line for every box offset.
The inverse quadratic form on a compression is bounded by the unrestricted one, so \(\lambda^2g_-g_+\le4/9\).
The Schur complement gives (15), and \(0<w_{h+1}\le(2/3)w_h\) makes every indicated slope strictly negative.
The endpoint recursion has denominator at least \(11/12\) on the comparison interval, hence derivative at most \(4/9\).
At the rightmost differing column the preceding \(L-1\) common updates bound the competing change in the denominator by the left side of (12).
This is strictly smaller than the changed digit.
Subsequent updates and the map to \(\theta\) are strictly increasing, so each parameter has atomless conditional law.

For \(m>0\) the term of degree \(dm\) is the selected nonzero minor of \(M'\) times the product of the \(d\)-th powers of the active linear parts.
It remains nonzero even with repeated family parameters.
Every determinant term involving a lower-degree column has degree at most \(dm-1\), regardless of the order of its matrix factors.
Independence and absence of atoms then give the rank inequality almost surely, with \(m=0\) automatic.
Integration and the face estimates give the regular case before passing to rank limits of the finitely many coefficients.
For \(X\) the constant \(4/3\) on \(1-L_1\) gives the upper bound matching (4), including the distance \(1/2\).
For \(B_0,B_*\) the product bound gives equality with zero lower terms, and testing scalar constants excludes atoms.

Finally \(WW^\dagger\) projects onto the affiliated image, so eliminating \(t\) imposes precisely the displayed kernel condition.
Zero padding preserves the rectangular rank, and the initial dimension is \(k\) minus that rank.
With all earlier coordinates zero, uniqueness forces the projected leading coefficient to be injective.
This gives the claimed obstruction also for a single output at \(d=1\).

### Evidence and limits

I compared the dependency arguments with [R1036](Yin_R_A1036_v1.md#finding), [R508](Yin_R_A0508_v1.md#sampling-and-trace), [R459](Yin_R_A0459_v1.md#the-two-spectral-comparisons) and [R359](Yin_R_A0359_v1.md#rank-limits-and-extrema) at the uses above.
I reused the [regular closure and relative inverse conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the [omitted-zero convention](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) at their recorded scopes.
I did not re-audit external proofs or the unrelated conclusions of the supporting claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1081_v1.md#statement) | Both systems, distributions, logarithms, two marker averages, matrix polynomial inequality, equality cases and finite systems. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1081_v1.md#argument) | Whole proof (5)–(15), including full injectivity, conditioned parameters, minor, rank limits and affiliated elimination. |
| [Finding](#finding) | [C1079 statement](../../claims/Yin_C_A1079_v1.md#statement) | Original marker, divergence for the averaged range projection and integral determinant bounds on both groups. |
| [Finding](#finding) | [C1079 argument](../../claims/Yin_C_A1079_v1.md#argument) | Matching lengths, support, full kernel trace argument, spectral counts and finite quotients. |
| [Finding](#finding) | [C563](../../claims/Yin_C_A0563_v1.md#decision-reviewed-sampling-sections) | Endpoint maps (7)–(8) and the interval inverses for each choice of bits. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic tails on the rational regular closure from integral determinant class. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Sum, product and adjoint estimates and (8) for relative inverses in finite sizes. |
