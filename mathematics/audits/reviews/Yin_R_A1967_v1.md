---
author: Yin
---

# Independent review of the rank estimate and the two range tests

## Finding

At 2026-12-26T20:08 UTC I independently checked the full [statement](../../claims/Yin_C_A2000_v1.md#statement) and [argument](../../claims/Yin_C_A2000_v1.md#argument) of [C2000 v1 dated 2026-12-26T20:05 UTC](../../claims/Yin_C_A2000_v1.md#decision-initial) for Yin.
I worked as an isolated Codex reviewer with no part in developing the proof.
I formed my findings from the fixed mathematics, the [A0003 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary mathematical inputs, without drafts, development discussion, author defenses or prior verdicts on C2000.
I then checked the selected decisions and review coverage of the four direct dependencies.
The proof is correct, including the simultaneous choices, the sharp constant, both equivalences and the minimum rank.
The new criterion permits a commutator sum of higher rank and leaves the deletion question for the original equation open.

### A single column for all matrices

The right support \(P=A^\dagger A\) has the rank of \(A\), and \(A=AP\) gives the reverse inequality to \(\operatorname{rk}(Pv)\le\operatorname{rk}(Av)\).
Each entry over the regular closure uses a finite expression, and the support is obtained by a fixed matrix operation on such entries.
The compactness in [C973, part 1](../../claims/Yin_C_A0973_v1.md#compactness-and-approximation-by-smaller-submodules) applies separately to the countably many shapes and finite lists of letters, allowing all scalar coefficients within each template.
On the coefficient box, the bounds by \(1/j!\) give continuity of evaluation in operator norm by uniform tail control.
For \(w=Pv_n(x)\) the resolvent formula in C2000 therefore gives lower semicontinuity of rank jointly in coefficients and projection in the indicated topologies.
The complement of (4) is closed, and projecting that complement along the compact family of projections gives a closed set.

The critical uniformity concerns the right supports of \(P D_t\) as \(t\) tends to zero.
The substitution matrix before the constant Lagrange basis change has entries \(\binom{i}{k}f_0(z_0)^{i-k}(t z_0^a)^k\) for \(0\le k\le i<n\).
Its diagonal consists of affiliated units since Haar measure gives zero mass to the two zeros of \(z+z^{-1}\) on the circle.
Thus \(D_t\) preserves the rank of \(P\) under right multiplication for every \(t\ne0\).
Its template uses neither the oscillation frequency nor the approximating polynomial.
C973 applies to the supports with the extra fixed letter \(z_0\) and variable scalar \(t\).
For \(P_j\to P\) and fixed \(t\ne0\), any subsequential limit \(Q\) of these supports satisfies \(P D_t Q=P D_t\) by bounded multiplication in trace Hilbert space.
The right support below \(Q\) already has trace \({\rm t}(P)={\rm t}(Q)\), so equality follows by faithfulness.
This uses no uniform bound on the inverses of \(D_t\).

The law of \(z_N\) is the same nonatomic law for every \(N\ge1\).
Approximating interval indicators in that law by polynomials gives weak convergence of \(l_i(z_N)\) to \(1/n\), since each fixed nonzero Fourier mode becomes an orthonormal sequence.
The functionals against these indicators are uniformly bounded on the trace Hilbert space, so finite nets give uniform convergence on the compact set of diagonal entries of \(Q\).
Cyclicity brings distinct interval projections together and annihilates the cross terms in \(\|Q l(z_N)\|_2^2\).
Continuous interpolation followed by uniform approximation works for all \(N\) since the transition intervals have arbitrarily small common mass and the Lagrange polynomials are uniformly continuous on a bounded interval containing all approximating values.

Write \(L_N=L(p(z_N))\) and \(q=\operatorname{supp}((QL_N)^* QL_N)\).
The column \(l(z_N)\) is isometric, so \(\|Ql(z_N)q\|_2^2\le\tau(q)\).
Since \(QL_N(1-q)=0\), we have \(\|Ql(z_N)(1-q)\|_2^2\le\|l(z_N)-L_N\|_2^2\).
The two parts are orthogonal for the trace inner product.
Together the two strict errors below \(\epsilon/2\) give (4) since \(P D_t L_N=P v_n(x)\) and left multiplication by \(P D_t\) has the same rank effect as left multiplication by its right support \(Q\).
The choice of \(N\) precedes that of \(t\).
The perturbation has finite degree and starts beyond both the frozen segment and the degree of \(f_0\), so a nonzero real \(t\) can meet every remaining coefficient bound.

Each successful open condition in a fixed slice contains a relative cylinder with rational new entries and arbitrary tails in the box.
Freezing increasingly long segments meets all countably many conditions and keeps \(f>1\) on the given interval.
The rank error after applying the column is bounded by the sum of the entry rank errors, which proves (1) on the rank closure.
For \(A=I_n\) the column has rank one by its first entry, including \(n=1\).
If \(A v_n(x)=0\) for a row over \(E\), then (1) gives \(\operatorname{rk}(A)=0\), forcing every entry to vanish.
Taking adjoints gives right independence since \(x=x^*\) and \(E\) is closed under adjoints.

### The two ranges and the local maps

An infinite-order group element has trace zero at every nonzero power, so the same \(x\) works for all \(u\) and finite markings of this group.
The finite-rank pairing uses second vector \(b^*\) for the functional \(\xi\mapsto\tau(b\xi)\).
Precomposition by \(\rho_j\) replaces \(b\) by \(X_j b\) by cyclicity, giving the stated sign of \(\Psi_j\).
The vectors \(h x^k\) are independent by left cancellation of \(h\) and (1) for scalar coefficients.
Consequently prescribing the adjoint range gives exactly the independent functionals with second factors \(x^k h\) as a basis of the functional space.
Their joint map onto \(\mathbb C^r\) is surjective, so the first factors span the prescribed range and form a basis.
The removed part lies in \(\mathbb C s\otimes H\).
Outer division commutes with each \(\Psi_j\) and gives (6) in the algebraic tensor product over \(\mathbb C\), even if the divided vectors are unbounded.

Applying a local map on the first factor and multiplying annihilates every boundary and the \(1\otimes z\) term.
In [C137](../../claims/Yin_C_A0137_v1.md#testing-a-whole-space-or-a-single-vector), the relation columns encode exactly the consistency of the values on the first translates.
Thus \(P=I-KK^\dagger\) has rows giving local maps and fixes all such rows by right multiplication.
Crucially its entries belong to the regular closure of the group ring because \(K\) has group-ring entries, regardless of the choice of the vectors \(v_i'\).
The column \(e_1\) in \(K\) gives \(Pe_1=0\).
The last \(r\) columns of \(P\) multiply \(v_r(x)\) to zero by (6), so (1) forces their rank to vanish for \(r>0\).
For \(r=0\) the first column exhausts \(P\).

Conversely the row kernel in the [coordinate argument of C1924](../../claims/Yin_C_A1924_v1.md#extra-finite-rank-equations-for-the-given-solution) vanishes because a local map zero on \(V\) vanishes on \(V^+\).
The image complement of the matrix with first row removed then has every row zero, giving a right inverse over \(U\).
Multiplication detects the remaining discrepancy \(1\otimes z'\) and kills both the desired difference and all boundaries, hence \(z'=0\).
These steps and the trace pairing use no torsion restriction from the surrounding C1924 statement.
Right multiplication on the second factors by \(x^{i-1}\) preserves the boundary formula.
After clearing, projection kills the term along \(s\) and leaves the basis \((I-\pi_s)sv_i'\) paired with \(x^{i-1}h\).
Both families are independent, giving both range equalities.

For (3), left multiplication by the original \(s\) identifies the translation relations for \(s^{-1}W_0\) and \(W_0\).
The same kernel projection detects nonzero solutions over \(U\) and over \(H\), since its own rows lie in \(M\subset H\).
Extension on the orthogonal complement of the finite span gives the bounded finite-rank test in [C131 v4](../../claims/Yin_C_A0131_v4.md#the-relation-matrix-of-the-prescribed-subspace).
For (2), \(c^{-1}W\) contains \(1,u\) and has dimension \(r+1\) by the orthogonal projection in \(B\).
C137, part 1, now recovers the basis row \(v\) from \(vK=(1,0,\ldots,0)\) by multiplying on the right by \(K^*(KK^*)^{-1}\).
The leading principal blocks of the injective \(KK^*\) are injective by positivity, so scalar Gram elimination takes place in \(D_G\).
Conversely the entries of an affine realization row \(\eta=\alpha L^{-1}\) and \(1\) span a space containing \(u\), and \(\phi(\eta)L=0\) gives local uniqueness by invertibility of \(L\).
For any such space the single positive contraction satisfies \(c yy^* c,c y^* y c\le1\) for every listed factor, making \(cy,yc\) bounded simultaneously.
In particular the input tensors have both factors in \(M\), so their adjoint ranges are in \(M\) as required.
This realizes \(r=\dim V-1\) even at the minimum with all extra conditions, and the input ranges bound their ranks by \(r+1\).
The scalar case uses rank zero and the trivial group permits the zero tuple even for the empty marking.

### Source coverage

The selected independent findings [R931](Yin_R_A0931_v1.md#finding), [R167](Yin_R_A0167_v1.md#finite-dimensional-tests), [R1889](Yin_R_A1889_v1.md#finding) and [R165 v5](Yin_R_A0165_v5.md#prescribed-witness-space) cover the respective direct inputs at the uses below.
I checked those interfaces and used their existing coverage for the underlying results.
The polynomial approximation in C2000 is the Bernstein construction, proved locally by the variance bound.
For attribution, [VV16, formula (5) and Theorem 3](../literature/VV16/Yin_U001.md#original-source-and-inspection) give the same approximation by taking a continuous function of one coordinate, extending it constantly past the endpoints and summing the other binomial weights to one.
This identification uses the recorded source inspection and introduces no external proof assumption.
I found no unresolved mathematical dependency and made no assessment of novelty or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2000_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T20:05 UTC with the four direct dependencies below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2000_v1.md#statement) | All quantifiers of (1)–(3), optimality, rational coefficients, simultaneous data, boundedness and rank minima. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2000_v1.md#argument) | Whole proof, including compact support families, the order of choices in (4)–(5), rank closure, tensor orientations, (6) and both directions of both tests. |
| [Finding](#finding) | [C973](../../claims/Yin_C_A0973_v1.md#decision-reviewed-compact-projections) | Part 1 for image and support projections over fixed finite templates with scalar parameters and the extra fixed letter. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | The relation kernel, its projection and the whole-space equivalence in part 1 for the fixed marking. |
| [Finding](#finding) | [C1924](../../claims/Yin_C_A1924_v1.md#decision-reviewed-critical-lists) | Trace pairing and coordinate proof of (3) there, including its applicability without torsion-freeness. |
| [Finding](#finding) | [C131 v4](../../claims/Yin_C_A0131_v4.md#decision-prescribed-space) | The local condition on the original solution and its relation matrix for exactly that space. |
