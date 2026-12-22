---
author: Yin
---
# Independent review of logarithmic limits on three layers and through dimension five

## Finding

At 2026-12-22T04:07 UTC I found that the [argument of C1221 v1](../../claims/Yin_C_A1221_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1221_v1.md#statement) at Git blob `87a3bd5d5814b9b2a8e2cb6fbb126628bd91a99a`.
I reviewed the fixed claim for Yin in a separate agent context and took no part in proof development or repair.
I received the review scope, human requirements, applicable rules and access to the mathematical inputs, without proposer discussion or defense.
I formed my initial findings before reading assessments or prior project reviews.
This finding gives no Task completion verdict.

### The three inequalities

For each fixed rectangle over the group algebra the sum of the coefficient norms bounds its norm in every unitary representation.
Thus C1212 applies to the nets here, and the error in (9) vanishes on every fixed test.
The summed traces on the two sides of a rectangle give the same integrals for functions vanishing at zero by polar decomposition.
In (10), replacing \(P^*P\) by \(\max(I,P^*P)\) increases the input Gram matrix.
After passing to the output Gram matrix, the positive sandwich adds twice the trace of \(\log^+|P|\) to the traced logarithm, giving just \(\ell_+(P)\) after normalization.
Taking adjoints gives the other multiplier cost even when the sizes differ.

For \(x\le1/2\), the numerator \((m-2)\phi_1+\phi_2\) equals \(m-1-mx\).
On \([1/2,1]\) it exceeds this linear function by \(2x-1\), and above one the positive part under consideration vanishes.
The right factor costs \(\phi_m/m\), since the alternating product raises each positive singular value to its \(m\)-th power for either parity.
These estimates also cover singular values above one and kernels.
The scalar error from replacing each positive part by its regularized logarithm is at most \(\eta\).
This proves (1), including \(m=2\).

For (11) the lower block of \(I+cZZ^*\) is \(D^{-2}\), and \(I-cSD^2S=D^2\) gives the displayed Schur complement.
Each eliminating shear is conjugate to its inverse, so its logarithmic determinant is zero.
The two diagonal factors contribute \(2b(S)\), leaving \(b(DYD)\).
The row factorization similarly leaves \(b(D_1Y)\).
In (12), with \(\phi_j\) in place of \(d_j\), the two positive parts sum to \(1-3x\) below \(1/3\), then zero up to \(1/2\).
From \(1/2\) to one, \((x-2/3)_+\le(2x-1)/3\), and beyond one both bounds equal \(1/3\).
Replacing the \(\phi_j\) costs at most \(2\eta\) on the left and \(2\eta/3\) on the right.
The coefficient of \(b(S)\) after multiplying by three is therefore \(6-1=5\), with error \(8n\eta\).
For (3) the two opposite transfers have the same integrated cost because interchanging the signs leaves \(|d_2-1/6|\) unchanged.
The bound follows from \((\phi_2-1/3)_+=2\phi_3/3\), giving error \(6n\eta\).
Both signs pass to the closed convex hull.
Halving the scale exactly gives \(B_L(X^*X)=B_{L/2}(X)\), so iteration preserves this hull and adjoint symmetry at the next scale gives the second equality in (4).

### Pencils, products and realization

The truncated logarithm coordinates of C1213 identify \(h_i\) with the selfadjoint letters through degree two.
The form pairing the outer copies of \(V\) in (5) intertwines the action with its adjoint on all rectangles.
For a pencil, the two quadratic ranks before normalization are the ordinary ranks of the pencils in \(C_i\) and \(C_i^*\), since the long blocks never enter a quadratic product.
The images of the two arrow families span their respective targets by the hypotheses on \(W\) and \(F\).
Every compression in C1213 (3) is among the rectangular tests.
Thus the two square-zero modules have identical ranks and the same dimension, so C990 gives identical multiplicities of every indecomposable.
The induced isomorphisms on the tops and radical images give the stated intertwining equations.
The adjoint solution interchanges the maps, and \(\det(\zeta^2 S_1+R_1^*)\) has nonzero leading coefficient \(\det S_1\) as a polynomial in \(\zeta^2\).
This yields (6), whose common Hermitian pencils give the reverse implication by fixed invertible factors.
If \(F=0\) the spanning hypothesis forces \(W=0\), so no nonzero module is needed in this comparison.

In (13) both off-diagonal factors in the Gram elimination have positive order.
Only the constant inverse pivot contributes, cancelling \(B^*B\) modulo degree three.
The residual Gram block has rank \(k_X\).
For \(X\) the two successive arrows give \(2k_X\), and projection to the middle layer leaves exactly the stated quotient rank \(q_X\) beyond those arrows.
This includes empty pivots.
The first iterate is consequently the square-zero rank with \(N-2f\) added trivial directions and is symmetric by (6).
C1213 realizes it and supplies both Gram comparisons for the original rank, since the identities being compared hold over \(A\).

The elimination preserves both invariant subspaces in (14) since the pivot inverse is a finite radical expansion.
On the larger subspace the extra inputs from \(E\) lie in the first arrow's kernel and add at most \(q_X\) modulo the second image.
The first bound and its adjoint give \(N(p_X+p_Y)+k_X+k_Y\) for twice the product rank before normalization.
Twice the first bound plus the second gives \(N(2p_X+p_Y)+3k_X+q_X\) for three times that rank.
The diagonal action of \(P_m(Y)\) repeats a scalar matrix of rank \(p_Y\) once per basis vector of the layers, and the ordinary product bound accounts for every \(m>3\).

The coordinate change before (15) makes the successive arrows equal and preserves Hermitian symmetry of the long block by congruence.
Division by a least-order nonzero analytic entry uses only a power of \(s\) and an invertible germ.
The eliminations and their inverses remain bounded near zero and invertible modulo \(s^a\).
For each diagonal power, multiplication modulo \(s^a\) has rank \((a-b_j)_+\), while evaluation at \(s=e^{-L/a}\) gives \((1-b_j/a)_+/l\) with normalized trace.
These agree after division of the rank by \(al\), including zero contribution at \(b_j=a\).
The tuple is fixed independently of the test matrix.
For a preserved \(E\), Hermitian symmetry splits the long blocks and the three copies on \(W\) give trace weights \(3f/N\) and \(2e/N\) with the square-zero realization.

### Dimension restrictions and alternatives

For an arbitrary adjoint-symmetric module, C990 applies to its conjugate dual action in the same dimension.
The phase argument gives a nondegenerate Hermitian form.
The annihilator \(K=(JM)^\perp\) has radical \(K\cap JM\), so a nondegenerate trivial complement splits off, and subtraction preserves both symmetries.
On the remainder \(K\subseteq JM\), the induced form on \(JM/K\) is nondegenerate and the dual isotropic complement gives (16).
The image of \(R\) is \(JM\) and the kernel of \(R^*\) is \(K\), giving \(w\le\dim J^2M\le p\) by the second symmetry.
When \(K=J^2M\), no trivial part was removed and (1) gives \(3p\le p+2w\) because the cubic product vanishes.
This proves equality of the three dimensions without a positivity assumption.
The length-six example has annihilator and second image \((s^4)\), while \(h_2^2=0\) and \(h_1h_2=s^5\ne0\) exclude (5).

If \(J^2M\ne0\) then \(w\ge1\), so \(2p+w\le5\) forces \(w=1\) and \(p=1\) or \(2\).
The sign choice makes the middle form positive, and (6) makes all rows real multiples of a single row.
The \(p=1\) case uses (15).
The scalar inequalities are needed only at \(p=2\), where no trivial summand was removed.
Conjugation by \(P\) adds \(A_i^*C+C^*A_i\), and the \(Q\) congruence gives the displayed transformations of \(d_x,e_x\).
Thus vanishing on \(U\cap\ker e\) allows simultaneous removal of the cross terms, including when \(e|_U=0\).
Otherwise \(e_t=0\) gives exactly (7) after normalization and subtraction of \(k_x t^2\).
If \(e_t\ne0\) is unavoidable, the sign and scale make it one.
For a real line of values of \(\delta\), a common phase gives real coefficients, and multiplication by \(s^2\) takes \(1,s,s^2\) to \(s^2,s^3,s^4\) in the length-five model.
The \(s^3,s^4\) terms then give precisely the remaining actions, and the inverse real change of letters preserves unitarity of the exponentials.
For a real plane of values the two conjugate coefficient rows are complex linearly independent, giving the single map \(a\mapsto b'\).
Together with \(t^2\) this gives \(6|2/5-1/5|>1\) in (3).
The square-zero case follows from C1213, and for one generator the chain construction covers lengths one to three.
Repetition by the chain lengths, or by five in the scalar length-five construction, gives the required total size and normalized weights.

### Obstruction and evidence

The first two actions of C1217 agree with (7).
The two intertwining equations give triangular matrices with one common diagonal scalar.
An idempotent thus induces zero or identity simultaneously on both ends and on the middle quotient via \(t\).
In the zero case its cube vanishes, and the identity case applies this argument to its complement.
Restoring the third generator can only restrict these idempotents.
This proves indecomposability in both settings, while (5) and (6) apply to the two-generator product tests.

The row image has dimension three, and \(Z\) depends on exactly the two independent coordinates \(\alpha,\beta+\gamma\).
Together with the ranks of the three powers of \(t\), this gives \(14/5-13/5=1/5\) in (2).
The width-two matrix \(Z\) has norm at most two on unitary pairs, giving \(18\eta\) with its coefficient.
The remaining right-side costs including (12) are \(12\eta\).
Hence the gap is at most \(15\) times the maximum discrepancy plus \(30\eta\), proving (8).
For a normalized rank \(q\), splitting the rows of \(Z\) and using \(q(T^3)\le q(S)\le q(T)\le1\) gives \(D(q)\ge-3\).
Normalizing the C990 residual when nonzero gives \(0\ge w_M(s)/5-3(1-w_M(s))\), also excluding residual mass zero.
This yields \(15/16\) in both algebras.

I checked the input arguments at these uses and compared the coverage in [R1163](Yin_R_A1163_v1.md#finding), [R1164](Yin_R_A1164_v1.md#finding), [R948](Yin_R_A0948_v1.md#finding) and [R1168](Yin_R_A1168_v1.md#finding).
Restoring the initial selector and omitting the later decision in memory reproduced the reviewed blobs of C1212, C1213 and C1217.
The [triangular estimate](../../claims/Yin_C_A1146_v1.md#a-rank-in-a-limiting-field) applies directly to the bounded unitary evaluations.
The [projected equation dimensions](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) apply to all left modules in C990, so its composition series estimate gives a nonnegative residual rank on the entire rank space.
The generators and inverses give both required finite presentations.
I reused the source inspections for the [rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures), [rectangular singular value estimates](Yin_R_A1164_v1.md#finding) and bounded determinant formula without reopening the original papers.
In FK52-U001 the traced derivative and invertible product argument use cyclicity and functional calculus, valid for finite tracial algebras and scaled summed traces.
I found no unresolved source issue at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1221_v1.md#statement) | All inequalities and iterates, definite pairings, layer dimensions, realization through dimension five and for one generator, exposure and quantitative separation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1221_v1.md#argument) | Whole proof including the multiplier estimates, Gram elimination, invariant subspaces, analytic limits, dimension reduction, all alternatives and both constants. |
| [Finding](#finding) | [C1212](../../claims/Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Normalized ranks of logarithmic limits, both Gram comparisons, adjoint symmetry, halving and convex closure for unitary tuples. |
| [Finding](#finding) | [C1213](../../claims/Yin_C_A1213_v1.md#decision-reviewed-free-group-jets) | Free coordinates through degree two, both comparisons on the original algebra, compressed pencil formula and full square-zero realization. |
| [Finding](#finding) | [C990](../../claims/Yin_C_A0990_v1.md#decision-reviewed-finite-weights) | Finite presentations, recovery of multiplicities in equal dimensions, exposure of both indecomposables, positivity and mass of the residual rank. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative, monotonicity and multiplicativity for bounded invertibles with summed trace in (10) and (11). |
| [Finding](#finding) | [C1217](../../claims/Yin_C_A1217_v1.md#decision-reviewed-fifteen-tests) | The three specified actions, restriction to the first two and preservation of the five observations on restoring the third. |
