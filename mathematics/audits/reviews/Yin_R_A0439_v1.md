---
author: Yin
---

# Independent review of the common field of definition of regular ranks

## Finding

At 2026-12-13T21:23 UTC I completed the independent mathematical review for Yin of the [initial C497 v1 candidate](../../claims/Yin_C_A0497_v1.md#decision-initial) dated 2026-12-13T21:17 UTC.
Its unfiltered Git blob hash was `fbbe3ffac1f828a6a353c834ec6e630e4edad90b`.
I worked in a separate agent context and took no part in developing or repairing the proof.
I received the candidate locator, scope and review instructions without the proposer's reasoning, defenses or prior conclusions on C497.
I formed my first findings from the candidate and its mathematical inputs before consulting the earlier reviews of those inputs.

**Verdict.** The proof establishes all three parts for each class separately.
The field in (1) is computed for the chosen class, and the witnesses to scalar membership may use different finitely generated overgroups.
The argument leaves both the algebraicity of that field and the lower bounds of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) undecided.

### The finite sublevel

Right coset decomposition gives a faithful normal inclusion preserving the trace, affiliated kernel and range projections and actual inverses.
It reflects invertibility since a square matrix is a unit precisely at full rank.
Every finite expression therefore reduces to its support subgroup.
Scalar intersections are fields by inversion of nonzero scalars, and finite direct products give directedness within either class.
Conjugation in the group basis fixes each rational expression over \(\mathbb QJ\), hence every scalar in \(F\) is real.

For a nonempty proper sublevel, (2) of C488 bounds the number of points with \(\nu\ge(d+\nu_0)/2\) by \(2h/(d-\nu_0)\).
The evaluation proof works for arbitrary complex coefficients and zero padding, without any determinant premise.
Choose \(\ell/b\) strictly below \(d\) and above both the midpoint and every listed nullity smaller than \(d\).
Then the strict inequality in (4) retains every point of nullity \(d\).

Each fresh cyclic row has rank one on every nonzero scalar input projection because a nonzero column yields a nonzero polynomial in its generator.
The common-kernel calculation of C248 v2 therefore applies with torsion allowed and at equality of nullity with one.
After the first \(\ell\) rows the size is \((bh+\ell)\)-by-\(bh\), so the adjoint has nullity \(\ell+\eta\).
The next \(\ell\) rows leave \(\eta\) in square size.
Taking the adjoint back just adjoins fixed columns to the first stack, with the original dependence on \(z\).
Thus the same groups and matrices work for every parameter.
The square \(B(a)\) has full rank.
The Gram matrices of successive initial columns of a unit are units, so scalar Schur pivots recover its inverse over the adjoint-stable rational division closure.
The sign in \(T\) gives \(I-(z-a)T\) after removing \(B(a)\), proving (5), with no test of zero needed.

### The quotient of the tensor kernel

I checked (6) on right modules of affiliated columns.
Relative inversion identifies \(\operatorname{im}D\) with \(\ker q\), without a closed-range assumption on Hilbert space.
The finite root sums in C453 are direct by polynomial Bézout identities, even for nonorthogonal root spaces.
The complementary compression has no eigenvalues by injection of each proposed eigenmodule into every omitted tail.
Hence each diagonal block outside \(R\) is injective by the tensor result of C453.
Squaring the triangular matrix squares those diagonal blocks.
Backward substitution puts both kernels inside \(R\), and projection onto \(R-R_n\) proves (7) for both orders with the product of the unnormalized traces.

On finite chain pairs for equal roots, \(DL-LD=N_1\) has the stated sign since level \(i\) goes to \(i-1\).
The vector \(g(X)v\) stays in the kernel because \(X\) commutes with \(D\).
Thus \(f(X)v-f(\lambda)v\) belongs to \(D(R_n)\).
Unequal roots give invertible differences of a nonzero scalar and a nilpotent.
The first tail bound therefore forces rank zero for \(qf(X)p\) whenever all values vanish.

Conversely the decreasing \(d_i\) have finite sum and \(d_1>0\), so a strict drop occurs at some finite \(s\).
For every \(n>s\) the length-\(s\) multiplicity is exactly \(d_s-d_{s+1}\) and its paired dimension is the fixed positive square \(\gamma\).
In these coordinates the common antidiagonal is in the kernel.
Summing the entries of \(Dv\) there gives zero because the two sums on the next antidiagonal agree, including for \(s=1\).
On \(W_n\) the sum is \(su\), detecting every nonzero column.
Thus \(W_n\cap\operatorname{im}D\) injects into
\[
        D(\ker D^2)/D(\ker D^2\cap R_n)
\]
by taking the class of the column itself.
The denominator lies in \(D(R_n)\), disjoint from \(W_n\), and any element of the intersection has a preimage killed by \(D^2\).
This quotient is an image of \(\ker D^2/(\ker D^2\cap R_n)\), of dimension at most \(\operatorname{Tr}(R-R_n)\).
For large \(n\) the error is smaller than \(\gamma\).
It follows that \(qW_n\ne0\) and any \(f(\lambda)\ne0\) gives \(qf(X)p\ne0\).
No compatible infinite chain splitting is needed.

### Projection and scalar recovery

For the torsion-free case the two projections are blocks of the kernel projection of one matrix over \(D_{\mathbb Q}(J_1^2)\).
The join of the word problem and a code for a sequence of rational approximations to this single nullity satisfies C429 assertion 4.
No uniform oracle bound is claimed.
With torsion allowed, independent order-two averaging projections give the input zero mass \(\delta=2^{-b}\) of C461.
The intervals \([4\delta,5\delta]\) of C248 v2 and their integer multiples cover each positive supplement by taking \(b\) sufficiently large.
For zero supplement the additional block is unnecessary.
The bounded positive transform preserves exactly the original kernel and uses only actual rational inversions.
Since the stacked kernel is zero and \(\nu(W)=c\), the restriction of \(V\) to \(\ker W\) has full final projection in \(c\) coordinates.
Adjusting a preimage by a kernel column makes \(V\) vanish there.
This proves the Gram identity on \(\operatorname{im} W\) and the complementary kernel of \(W^*=W\), also for \(c=0\).
The Gram elimination uses adjoints only over rational coefficients.
The faithful inclusions preserve both vanishing and nonvanishing in (6).

A nonzero polynomial of degree less than \(m\) cannot vanish on \(\Lambda\), so (6) gives precisely the independence and degree-\(m\) relation used in the alternation.
The common left clearing factor is an affiliated unit, making the entries bounded for the Hilbert space argument.
Its only role is to test nonvanishing.
Separate matrix and group coordinates give the alternating tensor of independent vectors, nonzero even for \(m=1\).
Replacing one slot by \(-B_m\) leaves exactly the \(c_j\) term.
For a nonzero entry \(v\), the free conjugates of \(v^*v\) have support trace \(\operatorname{rk}v>0\).
The free intersection formula saturates at one, including equality, so the positive sum \(B\) is a unit.
Since \(w_{ij}=c_jv_i\), the numerator equals \(c_jB\), recovering the scalar without inverting \(v\).
All products and free enlargements preserve finite generation and preserve torsion-freeness where required.
Deleting a possible factor \(t\) leaves \(g(0)\ne0\), exactly the leading coefficient after clearing the reciprocal substitution.
At \(z=a\) the cleared polynomial takes value one before normalization, so no extra root appears.

### Extension and descent of the field

A finite list of constants in \(F\) has simultaneous rational realizations by passage to a product.
The auxiliary systems for sums and products add only triangular pivots with fixed invertible diagonal blocks.
The one-variable graph linearization adds a constant to rank, including at a singular specialization.
Hence one-variable sublevels over \(FJ\) are defined over \(F\).
On restriction of scalars from a finite extension, separability diagonalizes the multiplication representation into all embeddings over \(F\).
The variable is unchanged.
The finitely many summands are simultaneously maximal off a countable union of exceptional sets, so attaining the maximal sum forces each maximum separately.
Every proper sublevel of the restricted pencil is finite and defined over \(F\), proving maximality off \(k\).

I checked the induction of C489 with this algebraically closed \(k\).
The primitive equation stays irreducible over \(\mathbb C\) because factorization would give a solvable coefficient system over the algebraically closed constants.
Avoiding denominators, discriminant and the cleared Bézout equations works simultaneously for every sheet of the finite cover.
For density the base may lie in \(k\) because \(k\) is infinite, and every root over it lies in \(k\).
The power basis sums the sheet ranks and forces each to attain the supremum at the independent base.
For a dominant exceptional hypersurface, the fixed higher-rank specialization persists on a complex open set.
The \(k\)-points there are Euclidean dense, and the one-variable result puts every root over them in \(k\).
Elimination gives density on the hypersurface, so the linear equations on its coefficients give a defining polynomial over \(k\).

Only the nondominant components at rational thresholds require additional avoidance.
For countable \(k\) the real null-set argument applies.
Otherwise \(F\) is uncountable, and translation by any vector in \(F^b\) preserves independence over \(k\) and reality of \(x\).
On the product of the uncountable coordinate sets \(x_i+F\), one nonzero coefficient polynomial for each excluded equation can first be kept nonzero in the first \(b-1\) coordinates.
Only countably many last coordinates are then forbidden.
If no independent base of a given length exists, the corresponding induction assertion is vacuous.
The zero-variable assertion concerns points already in \(k\).

The excess-nullity corner subtracts exactly the generic kernel dimension \(h-r\) by the surjective row of C489.
All finite truncations use adjoints on the base, where the transport commutes with conjugation because \(F\) is real and the bases are real.
The scalar in the final generalized kernel equations enters without its conjugate.
The comparison of the two algebraic closures therefore needs only a field isomorphism.
Common finite truncations suffice for each fixed power and each transported scalar, by rank continuity of relative inverses and the trace tails of the joins and meets.
The product group and its square belong to the same class.
C453 gives the entire sum of squared dimension increments, with at most countably many nonzero terms even for uncountable \(k\).
The transported terms exhaust that sum at the second base, leaving no additional positive term at the first.
This establishes (8) without invoking a countability argument for the set of scalars outside \(k\).

For each point of a rational sublevel, (8) puts its entire \(k\)-variety in the sublevel.
Density there and C128 give the complex closure of the \(k\)-points.
A primitive element for the tuple of such a point reduces invariance to one-variable sublevels over \(F\).
Field automorphisms preserve Zariski closure, and uniqueness of reduced row echelon form fixes the equations degree by degree.
The fixed-field argument of C7 v10 works for every subfield by separability and translation of a transcendence basis element.
Specialization at the extra coefficients therefore gives equations over \(KF\), with no conjugation requirement on \(K\).

### Sharpness and determinant implications

The bordered pencil has Schur complement \(z-\lambda\), so its rank sublevel at the pivot size is precisely the singleton.
This forces every simultaneous field to contain every realized scalar.
By (2) the singleton is defined over \(KF\), giving the upper inclusion in (3).
Directedness gives the reverse inclusion since the union contains both \(K\) and \(F\).
For rational pencils the same test forces every rank-preserving automorphism to fix \(F\).
Conversely (2) on rational templates preserves all complex ranks under such automorphisms.
Induction on actual inverse gates tests the full rank of each successive square input and subtracts the auxiliary size for the final rank.
This covers undefined expressions in either direction and involves no adjoint of a transported coefficient.
For any eigenvalue of a defined output \(W\), the rank sublevel of \(W-zI\) through that point requires a fixed positive nullity.
The direct sum of distinct eigenspaces on any finite list bounds its cardinality by the output size divided by this nullity.
Schur realization and (2) now give algebraicity over \(KF\), even for unbounded \(W\).

If \(F\) is algebraic, a proper sublevel of a pencil over the algebraic numbers can contain only algebraic points.
Maximality therefore holds at transcendental parameters on every required power, giving C489 equation (1) and part 2 with their original hypotheses on embeddings.
That equation recovers one-variable maximality since the variety of a transcendental parameter is the line.
The rational singleton test then excludes transcendental elements of \(F\).
Failure of maximality gives the unrestricted injective Gram example by C488 part 3.
For torsion-free groups the additional failure of complex strong Atiyah supplies the projection hypothesis of C491.
By its part 3, maximality failure forces failure of individual determinant class.
C461 converts this to an injective positive integral Gram example in the same class, and finite support preserves the spectral law on restriction.
Neither implication requires the witness on the original group.

### Source coverage and limits

I found no missing substantive source input.
I used [R201 v2](Yin_R_A0201_v2.md#all-real-nullities) and [R395](Yin_R_A0395_v1.md#tensor-differences) for the unchanged free row and affiliated tensor inputs, [R371](Yin_R_A0371_v1.md#recovery-in-overgroups) and [R403](Yin_R_A0403_v1.md#uniform-nullities) for the recovery and supplement constructions, and the [CK14 source inspection](../literature/CK14/Yin_U001.md#ck14-u001) for the free meet formula.
I used [R164](Yin_R_A0164_v1.md#rank-strata-at-fixed-support) and [R431](Yin_R_A0431_v1.md#finding) for the interpolation, field-theoretic inputs and unchanged corner comparisons, and [R430](Yin_R_A0430_v1.md#transcendental-rank-finding) and [R433](Yin_R_A0433_v1.md#finding) for the two determinant implications at their respective scopes.
I checked the auxiliary equations of C347 v3 directly without using its Brown measure conclusions.
The sofic result checked in [R20 v10](Yin_R_A0020_v10.md#whole-finding) and [JZLA20, Corollary 6.10](../literature/JZLA20/Yin_U001.md#the-actual-analytic-division-ring-and-the-consequences-in-section-6) are comparisons only.
The latter applies to countable locally indicable groups, sufficient by support restriction.
I accept the external inputs within their recorded inspection limits without a fresh audit of the original proofs.
This review makes no priority or Task completion judgment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0497_v1.md#decision-initial) | The candidate and its fourteen selected dependencies at the dated input above. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0497_v1.md#statement) | All three parts, both group classes, arbitrary coefficient fields, actual inverse gates and the distinct determinant hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0497_v1.md#argument) | Whole proof through (1)–(8), the two tail estimates, recovery, descent, minimality, consequences and limits. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Finite pencil losses, graph linearization and the unrestricted determinant implication. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Bounded free row calculation (8) and the interval construction (5)–(7) with independent order-two projections. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#argument) | Gram pivots for square affiliated units over adjoint-stable rational coefficients. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Module inclusions, root complements, finite chains, trace products, tensor nullity and the corner construction used by C489. |
| [Finding](#finding) | [C429](../../claims/Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Assertion 4 for one block diagonal input and an oracle coding its nullity and the word problem. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Unrestricted supplements and torsion-free injective Gram reduction. |
| [Finding](#finding) | [C124 v2](../../claims/Yin_C_A0124_v2.md#a-single-gram-inverse) | Integer-nullity Gram identity on the bounded selfadjoint stack. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings) | Common left clearing and nonvanishing for independent matrix factors. |
| [Finding](#finding) | [C124 v1](../../claims/Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Positive affiliated sums on free conjugates, including equality at full rank. |
| [Finding](#finding) | [C7 v10](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Scalar realization, singleton pencil and fixed field without soficity. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual systems and rank subtraction for rational outputs with arbitrary coefficients. |
| [Finding](#finding) | [C489](../../claims/Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | Real base induction over algebraically closed constants of either cardinality and original parts 1 and 2 over the algebraic numbers. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Complex Zariski closedness and rank semicontinuity for bounded polynomial matrices. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Part 3 with both torsion-free determinant class and failure of universal complex integrality. |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Division closure by inversion of scalar elements that are units in the fixed ambient algebra. |
