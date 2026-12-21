---
author: Yin
---
# Independent review of bounded transforms and matrix approximation of tracial laws

## Finding

At 2026-12-21T11:38 UTC I found that the [argument of C1077 v1](../../claims/Yin_C_A1077_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1077_v1.md#statement).
I checked the working file with Git blob ID `b2a83cc8212a446cd511fd35b8377699161608f8`.
This finding concerns the Claim alone.

I reviewed the mathematics for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the human objective, fixed input, dependency scope and applicable rules without proposer dialogue, author defenses or prior verdicts.
I formed my initial findings from the mathematics before consulting the assessment tables and the reviews of the inputs.

### Contraction coordinates

The two generator inequalities bound left multiplication by each generator and its adjoint on the GNS quotient.
Traciality makes taking adjoints isometric, so the commuting right action is also bounded on each polynomial and cyclic at the identity.
This gives separation, and the vector trace extends by separate weak operator continuity.
Matching moments identifies the dense polynomial vectors and intertwines the generators in the two generated realizations.
All the defining conditions on word coordinates are closed and convex, even with uncountably many words.
The decreasing powers detect precisely the atom at one, whose mass is affine and nonnegative.
Scaling proves density without imposing relations.

The scalar transform preserves zero and all polar supports.
Faithfulness turns zero mass at one into injectivity of \(J_i\), even if its spectrum contains zero.
The inverse in (1) therefore gives an affiliated operator with the prescribed bounded transform.
Both operations preserve the generated algebra and weighted direct sums.
The graph entries \(J_i,Y_i\) are images of elements of the bounded algebra of C1074 by C1062 at scale one.
At fixed \(\delta>0\), uniform polynomial approximation gives continuity of the regularized moments and of the bound for the squared \(L^2\) norm \(\|b_i-b_{i,\delta}\|_2^2\).
That bound tends to zero at the given point.
Telescoping a word costs at most the sum of the individual \(L^2\) errors since all other factors are contractions.
Only finitely many local estimates are needed for each word.

### Rank control and topology

In (4) the scalar top block gives both tall matrices a left inverse.
Their graph projections have trace \(n\), and the common range projection of \(Ye=Y'e\) has trace \(n-r(Y-Y')\) by the product bounds in both directions.
Both residual projections thus have trace \(r(Y-Y')\).
The two bottom compressions of these residuals have traces in the same interval from zero to that rank.
Taking their difference costs only the length of the interval.
The zero top block in the difference leaves the stacked rank unchanged, and the scalar ratio \(t^2/(\gamma+t^2)\) approaches one.

The cutoff changes each generator only on the indicated right spectral subspace.
Adjoints have the same rank, so the sum and product inequalities give (5) with the actual multiplicities of both types of letter.
The continuous tail majorants vanish pointwise in the limit on \(\mathcal D_I\).
At fixed cutoff the input norms are uniformly bounded, so the spectrum of the matrix inverted in \(w\) lies in a fixed compact interval with lower endpoint \(\gamma>0\).
Consequently (4) controls the local approximation of every form coordinate, and the same cutoff sequence works pointwise for all polynomial matrices.
Zero observation of a relation is equivalent to its vanishing by faithfulness.
Lifting the witnesses \(S,C\) gives the asserted subspace topology without any requirement that truncation preserve the ideal.

Compactness of the closure in \(K_I\) converts decreasing convergence to zero there into uniform convergence for each separate generator.
For the tail bound from moments, fixing \(m\) first makes \(u^{2m}\) approach one.
For the reverse bound, fixing \(R\) first makes that power tend to zero.
For countable \(I\) the functions \(s_{ik}\) are continuous by uniform convergence and positive exactly when some moment is below \(1/k\).
The reciprocal graph is closed in the indicated complete second countable product.
The quotient face is relatively closed, including the possibility of an empty face.
The empty generating set imposes no cutoff or reciprocal conditions.

### Matrix tests and the two sequences

In finite dimension the inverse transform exists exactly when each contraction separately has norm less than one.
Scaling approximates arbitrary matrix contraction laws on each finite word list, and block repetitions give the claimed weights because the total dimension divided by \(L\) tends to one.
For exact models one must test the relations after inversion.
For free approximations the scalar bound on \(x/(1+x)\) gives convergence of each relation in measure.
In the proof of (3) the integral for the rank error omits the atom at zero, while the entire measure has mass equal to the column count.
The lower estimate tests the interval \((0,1/s]\).
The upper estimate permits taking the upper limit over the net first, then sending \(s\) to infinity at fixed \(\delta\), then shrinking \(\delta\).
These orders give both implications, also for zero ranks or empty blocks.

I checked the wrap entry \(1-a^N\), the norm bound for the two diagonal matrices and the nonzero scalar \(a_N-a\) multiplying the second unitary product.
The normalized ranks for the relation are \(1/N\) and \(1\), while its limiting rank is zero.
A fixed word needs finitely many interchanges, each contributing bounded rank and norm error.
The shift diagonal and the geometric sum give (6), and the transform of either unitary scales it by \(1/\sqrt2\).
The determinant obstruction uses only invertibility and irrationality.

For (7) the phase factors preserve the unique leading exponent in a product.
The unitary orthonormal monomials make every diagonal entry of the range projection compression equal to \(r(f)\).
The ratio of the two box dimensions tends to one, forcing full rank of each nonzero \(f\).
The same dimensions give the strict inequality needed for common left multiples.
At finite size the wrap exclusions and the zeros of the leading Laurent coefficient remove only boundedly many columns since the \(a^j\) are distinct.
The remaining last nonzero rows are strictly increasing.
Thus each nonzero row multiplier is invertible in the affiliated algebra and has bounded nullity on the models.
Each elimination step incurs only that nullity and bounded rank errors from ordering fixed products.
The triangular pivot block has nullity bounded by the sum of its diagonal nullities, and the zero rows give the matching upper bound.
The finite elimination depends on the fixed matrix, so no uniform bound over all matrices is required.

### Input checks

I compared the used portions of C1072, C1074, C1062 and C1059 with [R1029](Yin_R_A1029_v1.md#finding), [R1031](Yin_R_A1031_v1.md#finding), [R1020](Yin_R_A1020_v1.md#finding) and [R1018](Yin_R_A1018_v1.md#finding), respectively.
For each input, restoring its initial selector and omitting the later decision reproduced the reviewed Git blob ID.
I used the recorded source inspections at the scopes below without a new audit of the original proofs.
The [AP18 qualification](../literature/AP18/Yin_U003.md#polar-commutation) explains why a bounded operator commuting with \(X\) need not commute with its polar factors.
The polar calculus used here requires only the unitary test for affiliation.
Finite square amplifications admit a normalized faithful normal trace, while ranks and block traces here use the summed trace.
Rectangular product bounds follow by zero padding.
The finite support argument is checked directly over the twisted Laurent algebra, independently of any general embedding of an Ore localization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1077 statement](../../claims/Yin_C_A1077_v1.md#statement) | Both coordinate spaces, affine topology, tightness, approximation, sharp rank estimate, rank criterion and the two unitary sequences. |
| [Finding](#finding) | [C1077 argument](../../claims/Yin_C_A1077_v1.md#argument) | Whole proof through (7), including unbounded inverses, graph projections, cutoffs, quotient faces and elimination for rectangular matrices. |
| [Finding](#finding) | [C1072](../../claims/Yin_C_A1072_v1.md#quadratic-forms) | Quadratic points with the condition at zero, form witnesses, scaling and normalization of the observation. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#representation-and-topology) | Generated affiliated laws, affine identification, trace formula and convergence on the bounded subalgebra. |
| [Finding](#finding) | [C1074 ranks](../../claims/Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations) | Spectral integrals, summed trace and rank as the increasing limit of observations. |
| [Finding](#finding) | [C1062](../../claims/Yin_C_A1062_v1.md#the-bounded-subalgebra-and-the-graph) | Algebraic boundedness of both graph entries in the iterated localization. |
| [Finding](#finding) | [C1059](../../claims/Yin_C_A1059_v1.md#why-the-state-is-tracial) | Bounded left and right tracial GNS actions, separating vector and faithful normal trace. |
| [Finding](#finding) | [Keh25](../literature/Keh25/Yin_U001.md#exact-accepted-interfaces) | Theorem 1.22 for arbitrary products of compact scalar discs. |
| [Finding](#finding) | [AP18](../literature/Miy26/Yin_U004.md#miy26-u004) | Polar and spectral calculus and operations by closure in finite tracial algebras and their matrix amplifications. |
| [Finding](#finding) | [MSY23 support](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) | Equal support traces, kernel formula and full square rank giving affiliated invertibility. |
| [Finding](#finding) | [MSY23 product](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) | Rank inequalities for closed affiliated products and invariance under invertible factors. |
| [Finding](#finding) | [Lin06](../literature/Lin06/Yin_U001.md#amenable-domain-localization) | Finite support dimension argument in both multiplication orders for the domain in (6). |
