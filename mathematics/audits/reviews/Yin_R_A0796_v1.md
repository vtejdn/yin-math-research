---
author: Yin
---
# Fox elimination and exactness for the dyadic Baumslag–Solitar group

## Finding

At 2026-12-20T02:12 UTC an isolated agent for Yin independently checked the entire statement and argument of [C842 v1](../../claims/Yin_C_A0842_v1.md#statement).
The inputs were the sections registered in the [open decision](../../claims/Yin_C_A0842_v1.md#decision-initial) of 2026-12-20T02:05 UTC.
The reviewer took no part in development and received the fixed claim, the applicable rules and access to its mathematical inputs and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract).
No development discussion, author defense or prior review of this claim was supplied.
The reviewer formed the findings from the argument and its inputs before consulting reviews of the earlier claims on balancing and flatness.

**Mathematical conclusion.**
All five parts hold at the indicated scopes.
The obstruction concerns the given marking and the specified coefficient spaces.
This verifies a test of the two-sided calculus in Axiom (A5) and leaves the general unification and completion criteria of A0009 open.

### The two complexes and the norm estimates

Right multiplication reverses order, so inversion of the basis indices sends \(U,V\) to \(\lambda_b,\lambda_t\).
The four logarithmic contributions to the relation are \(y,Bx,-A^2y,-(I+A)x\), and \(Jd=BA-A^2B=0\).
The group relation generates the Laurent ideal, and a nonzero group-ring element has infinitely many disjoint translates of its finite support, so passage modulo finite rank introduces no extra relation.
The product rule kills every term containing the evaluated relator difference.
Trace transposition therefore gives exactly the column \(J^*\) for the corresponding gauges, with a common minus sign in the inverse generators because \(\operatorname{Tr}((-U^{-1}x)XU)=-\operatorname{Tr}(xX)\) and likewise for \(V\).
The two commutators and the change \(K\mapsto KU^2\) in (3) follow using \(V^{-1}U^2V=U\).
The dyadic coordinates are valid since refining the denominator in \(t^{-j}b^pt^j\) leaves the element unchanged.

For (6) the possibly unbounded scalar primitive enters only finite differences.
Its doubling identity gives (5) and bounds both coordinates by the indicated Lipschitz estimates.
In (7) the top \(Q\)-sum contributes \(2^N(f(u)-f(v))\) per period up to two bounded endpoints.
The bottom sum costs at most \(2L\|k(\cdot,0)-h(\cdot,0)\|_\infty\) over all periods.
At level \(i\) the two intervals in the \(j\)-index differ by a shift \(2^{N-1-i}\), so even for disjoint intervals the error costs at most \(2(2^N-1)\|E\|\) per period after adding the levels.
Taking the period average first removes the bottom endpoints and the finitely many vanishing tails at fixed \(N\).
Sending \(N\) to infinity for each fixed candidate and then using dyadic density proves the bound, including the quotient by constants.

In (8) the negative sum is bounded by orthogonality of the lines \(a=-j\), has boundary \(R\) and vanishes on the positive tail.
At the identity the two homogeneous boundary contributions are \(2,-2\).
For \(R=\xi\xi^*\) on the stable line, (9) bounds synthesis by the translates \(V^{-j}\xi\).
Monomial shifts extend the resulting multiplier bound to Laurent polynomials and Fatou's inequality gives it on indicators, forcing \(\widehat\xi\in L^\infty\).
Conversely that bound gives an increasing uniformly bounded sequence of positive sums whose negative strong limit solves the equation.
The fixed-length bounds also pass to weak operator limits.
The lines \(a=-2^{-j}\) for the modified output are disjoint, confirming the distinction between changing a boundary by finite rank and preserving it exactly.

For the fixed stable letter, a shortest signed expansion has distinct exponents, so a negative least exponent would leave an uncancelled denominator for an integer.
The odd-integer recursion and the unit-step bound give \(\ell(4r+1)=1+\ell(r)\), hence (10).
The horizontal path and the path with two downward steps between successive horizontal steps both change the primitive by \(N\).
Their lengths are \(q_N\) and \(3N-2\).
At fixed \(N\) every visited point escapes as the starting height increases, removing compact diagonals and leaving at most two bounded endpoints.
This proves (11) and the coupled \(1/3\) bound.
For the root alone the cocycle average leaves the error \(2^{-N}c(b^{2^N})\).
Conjugating by \(t^N\) gives the asserted essential seminorm estimate even in the algebraic quotient.
For the example the binary expansion costs at most \(N\) in primitive norm, matching the logarithmic order from (11).

### Hilbert–Schmidt tangents and finite-rank exactness

In the orbit \((g,gh)\) the cocycle law evaluated at the identity gives (12).
For trace-class \(y\), Cauchy–Schwarz on each rank-one summand gives \(\|y_h\|_1\le\|y\|_{\mathcal S_1}\).
At each end the error \(k_n-g_\pm\) has \(\ell^1(D_0)\) norm bounded by the corresponding tail of \(\|y_h\|_1\) and thus tends to zero in that norm.
Every fixed difference of \(g_-\) is square summable by finite telescoping at one dyadic step.
Translating that difference by \(2^{-n}\) as \(n\to-\infty\) gives pointwise zero in the limit and norm convergence to the original difference by (13).
Thus \(g_-\) is constant.
At the opposite end the steps also escape every finite set of the discrete dyadic group, so the squared difference norm of \(g_+-g_-\) tends both to zero and to twice its squared norm.
This verifies (14), including necessity of summability over all three indices and entrywise sufficiency.
Taking \(y=0\) gives uniqueness, boundedness of \(J\) gives closedness and absence of fixed vectors for \(B^{-1}\) gives density.
The rank-one interval projections have stable overlap \(1-1/N\) and orthogonal root translates, proving unboundedness.

For the stable-line examples the orbit sums are Fourier correlations.
Compression to that line recovers the negative primitive from the root, so square integrability of (15) is necessary as well as sufficient.
Separated arcs give bounded kernels with arbitrarily many independent sections by evaluation at the distinct poles after clearing denominators.
Adjacent arcs retain zero correlations but the integral of \((u+v)^{-2}\) near the corner diverges.

For (17) replacing \(\eta\) by \(W^{-1}\eta\) gives exactly the balancing relation with second action \(\overline W^{-1}\).
Every nonzero Laurent polynomial acts injectively on each bilateral-shift component and hence on the entire Hilbert sum.
Torsion-free modules over this principal ideal domain are directed unions of finite free submodules.
Flatness of the second factor and then of the localized first factor justifies the successive injections, and inverse denominators balance after localization.
This includes arbitrary Hilbert vectors.

For \(W\in\{U,U^2\}\) both tensor factors transform by the same injective substitution \(z\mapsto z^2\).
A nonzero eigenvalue preserves minimal tensor length, so contraction in the second factor identifies the same first span before and after transformation.
Invariance into that finite-dimensional span suffices to obtain (18) after clearing denominators.
This step needs only injectivity of the substitution.
After removing the least stable power, the diagonal coefficients on \(t^sD_0\) are the conjugates of the nonzero constant coefficient, each injective.
The compression of the group kernel projection is a positive contraction of trace \(l\) times the group nullity by right translation of \(\delta_e\) to \(\delta_{t^s}\).
Its support lies in the kernel of the last \(l-d\) rows.
Projection onto the first \(d\) levels is injective there by triangular substitution, giving dimension at most \(d\) by polar decomposition, also for \(d=0\).
The bound \(d/l\) excludes (18).

Projection gives \(B\pi_U(x)=2\pi_U(x)\) and \(B\pi_{U^2}(Y)=\pi_{U^2}(Y)\).
The absence of nonzero eigenvectors forces both images to vanish.
Subtracting the resulting columns leaves a single component killed by \(I-A^2\) or \(A^{-1}-I\), each injective by infinite translation orbits.
This proves (16) with uniqueness.
Since \(B-I\) and \(B^{-1}-I\) have the same image on \(\mathcal F\), (17) gives both lifting and (19).
Nonzero simple tensors survive localization.
The two diagonal orbits of the vacuum difference have opposite nonzero sums.
For the tangent lift the interval projection gives stable and root ranks \(2,2N\) and ratio \(N^{1/p}\) for every finite \(p>0\).

### Closure, compact examples and affiliated coefficients

On each orbit the two orthogonal injective columns form a square matrix in a finite von Neumann algebra.
Its polar isometry has full final trace, giving (20) by orthogonal summation and density.
Injectivity removes the zero atom in (21).
The regularized range multipliers are bounded by one and converge pointwise to one, and the squared primitive multipliers increase to \(\lambda^{-1}\).
For the alternating half-grid vectors, integer shifts agree away from the endpoints and the top half-shift reverses the sign.
Only the lower endpoint of norm \(2^{-l-1}\) survives the first limit while the input norm is at least one.
Thus \(J^*\) fails to be bounded below and its range is nonclosed.

In (22) each scalar summand inside the inner sum is at least \((2N)^{-3/4}\).
For the flow the destination convention gives positive source and negative terminal weights.
The uncancelled terminal projections have orthogonal horizontal supports and weight \(2^{-n'}\).
The geometric trace-norm bound per block is summable to every power \(p>1\), and the forward stable support confines the diagonals to \(0\le s<1\).
Compact elimination for this flow alone would force zero trace by telescoping the absolutely summable diagonal of the stable difference, contradicting \(\operatorname{Tr}R=1\).

In (23) the root shift preserves parity below the top and reverses it at the top, while the \(Q\)-shift always preserves parity.
Thus the bounds \(1,2\) hold even at the cutoff and the disjoint boxes give one sequence converging in every \(\mathcal S_p\) for \(p>2\).
On the testing grid the flow diagonal and its forward neighbor vanish.
Top summation contributes \(-MN^2\) after weighting, and the extra period makes the bottom contribution zero.
The two endpoint costs total at most \(2(M+2^{N-1})\|K\|\), while distinct points in each of the two grids cost at most \(2\|F\|_{\mathcal S_1}\).
Division by \(M=2^N\) contradicts boundedness.
This excludes every bounded gauge with trace-class residual both for the homogeneous cycle and for the sum in (24).
The rank-one boundary of the latter still violates (9).
The construction leaves the endpoint \(p=2\) open.

Finally the opposite product sends \(g\otimes(h^{-1})^{\mathrm{op}}\) to \(bg\otimes((bh)^{-1})^{\mathrm{op}}\) under \(A\), and likewise for \(B\).
The three normal differences have zero kernel and dense range, hence affiliated inverses.
The factored relation in the claim then gives an inverse for \(B-I-A\) and its adjoint in the specified order.
This proves the two unique affiliated solutions without imposing Hilbert–Schmidt integrability on their coefficients.

### Sources and limits

The [right-action convention](../../claims/Yin_C_A0131_v4.md#statement), [balancing](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) and [whole-space flatness](../../claims/Yin_C_A0370_v4.md#reflecting-injectivity-to-the-whole-hilbert-tensor) agree with the uses above.
The earlier [C131 v1](Yin_R_A0165_v1.md#group-algebra-criterion), [C131 v4](Yin_R_A0165_v5.md#prescribed-witness-space) and [C370 v4](Yin_R_A0281_v1.md#balancing-and-reflection-on-the-whole-hilbert-space) reviews concern their own inputs.
The flatness calculation here is confined to the cyclic Laurent ring.
[L110 Proposition 2](../../ledger/Yin_L_A0110_v6.md#proposition-kvv-cotangent-identification) supplies the triangular convention.
Its [Proposition 5(2)](../../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-inner-rank-and-integer-dimension-embeddings) matches the scalar height estimate with kernel \(D_0\), checked directly above.
Its [Proposition 4(4)](../../ledger/Yin_L_A0110_v6.md#proposition-scaling-hnn-wstar-versus-rational-generation) and [L96 Propositions 3–4](../../ledger/Yin_L_A0096_v1.md#schatten-and-compact-relaxations) supply comparisons only.
For the finite product trace I accept the affiliated algebra and \(L^2\) identification in [the AP18 source check](../literature/Miy26/Yin_U004.md#miy26-u004), Theorems 7.2.8 and 7.3.2, printed pp. 105–107 of the inspected draft.
The original foundational proofs were not re-audited.
I found no outstanding source or applicability issue at these uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0842_v1.md#statement) | All five parts in the given marking, with their respective ideals, topology, quantifiers and examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0842_v1.md#argument) | Entire argument (1)–(24) and the affiliated comparison, including the two complexes, simultaneous estimates, exactness and source interfaces. |
