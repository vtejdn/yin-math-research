---
author: Yin
---

# Forced coefficients on the free generators of a rank-one boundary

## Finding

At 2026-12-20T12:32 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A0943_v1.md#statement) and [argument](../../claims/Yin_C_A0943_v1.md#argument) in the [initial revision](../../claims/Yin_C_A0943_v1.md#decision-initial) of 2026-12-20T12:28 UTC.
The reviewer had no part in proof development and received the fixed claim, its mathematical inputs, the applicable rules and the human requirements.
The claim and its dependencies were examined before consulting any review of a dependency.
No proposer discussion, defense or earlier review of this claim was used.

**The argument establishes the stated conclusions.**
There is a minor sign ambiguity in the description of the off-diagonal blocks, resolved below.
The rank bounds, independence and weighted tails for the forced coefficients hold even in the absence of a solution.
The equivalence with the original group uses the additional hypothesis on both weights.
These are tests of the finite-rank equation within the scope of [A0009](../../tasks/Yin_T_A0009_v1.md#contract), with no completion finding on that Task or the rank conjectures [A0004](../../tasks/Yin_T_A0004_v2.md#contract) and [A0005](../../tasks/Yin_T_A0005_v1.md#contract).

### Torsion and the marking

A nontrivial projection has a nonzero coefficient away from the identity, since a scalar projection is zero or the identity.
In the derivative of the first conjugation, the positive free letter followed by the nonidentity final syllable \(h\) forces the term \(v p_*\) with precisely the given prefix, as in [C942](../../claims/Yin_C_A0942_v1.md#forcing-full-fourier-support-as-a-generating-set).
The real unitary factors are analytic near zero, so the finitely many nonzero derivatives and the surviving coefficient at \(h\) give a common punctured interval.
The support recovers \(v=(vh)h^{-1}\) and hence every base generator and every earlier free letter.
The last conjugation retains the nonidentity coefficients of \(p_0\) up to \(t^2\) and adds their \(u_l\)-translates with factor \(-t(1-t^2)\).
The reduced powers of \(g=u_1h\) have unbounded length even for torsion \(h\).
Thus \(g,u_lg\) give the free pair needed for [C941 (6)](../../claims/Yin_C_A0941_v1.md#a-norm-identity-and-a-spectral-gap).
The spectral cuts lose at most the sum of the square roots of the two discarded traces times the vector norm, so no inverse bound on the positive weights is needed.
In [the support count](../../claims/Yin_C_A0941_v1.md#a-finite-rank-commutator-cannot-see-infinitely-many-sites), the separated columns and triangular minors only use the single base syllable in \(u_l^i k u_l^{-j}\) and \(i,j\ge0\).
With commutator rank \(2m\), at most \(2m\) cosets occur and at most \(2m\) sites lie outside the joining tree, giving \(2m+2(2m)-2\), including the singleton tree case.

The right translation spans of \(a,b\) are \(pH,qH\) because \(L_a=\zeta^{\mathsf T}\), \(L_b=\gamma\) have these range projections and \(p,q\) are real.
Their bilinear orthogonality and complementary traces put them in [C936 (4)](../../claims/Yin_C_A0936_v1.md#two-gaussian-fields).
The support subgroup is all of the infinite group \(G\), so the output is full and the input is \(E=p\oplus q\).
This verifies the other use of torsion-freeness in [C941](../../claims/Yin_C_A0941_v1.md#equality-in-the-deterministic-algebra).
For [C942 (4)–(6)](../../claims/Yin_C_A0942_v1.md#all-orbits-in-the-same-space-of-summable-functions), a bounded annihilator gives \(qM_h p=0\), hence the opposite corner vanishes by transposition and the generating support forces constancy.
The divergence polynomial on the random labels has augmentation one since all remaining terms are group-ring differences.
Summing on right cosets kills those random-label divergence columns, so (5) of C942 applied to each \(\delta_g-\delta_e\) makes the coset sums of the polynomial right invariant, forcing finite index.
Omitting a free letter leaves an infinite cyclic quotient, and omitting a base generator while keeping the free letters separates the powers of \(h'u_1\) for \(h'\) outside the remaining base subgroup.
This proves the tail conclusion on every label of a solution.

### Cut, rank and input projections

In [C936](../../claims/Yin_C_A0936_v1.md#the-same-tuple-on-every-orbit) the ordinary operator encoded by \(v_s\) is \(T_s\rho_s\), since conjugating this operator by \(\rho_s\) and subtracting it gives \([\rho_s,T_s]\).
Inversion of both indices turns that conjugation into simultaneous translation by \(s^{-1}\).
At \((xj,xk)\) the translated term consequently evaluates at \((sxj,sxk)\).
Each orbit sum is absolutely convergent by Cauchy–Schwarz on the finitely many summands.
After substitution the indicator difference is positive only at \(s=u_i,x=e\), with no negative jump since \(u_i^{-1}\) is absent from the marking.
The entries \(a(xj)=\zeta(j^{-1},x)\) and \(b(xk)=\gamma(x,k^{-1})\) yield exactly (7).
Full output then fixes \(Z_{u_i}\).

In \([B_v,M_i]\) the terms from \(v\) and \(v^{-1}\) each have rank at most one.
There are \(\#S_0+1\) relevant factors for \(u_1\), one for each intermediate letter and only the single resolvent for \(u_l\).
The inverse rule preserves each bound and the product rule adds them.
Precisely, \(pM_iq\) and \(qM_ip\) are transposes, whereas the two blocks of \([p,M_i]=pM_iq-qM_ip\) are negative transposes.
Their ranks agree and add since their input and output corners are respectively orthogonal.
The rank of the commutator is at most twice that of \([V,M_i]\), and density of \(\gamma H\) in \(qH\) and injectivity of \(\zeta\) on \(pH\) preserve the corner rank.
This gives the upper bounds in (4) with the ordinary matrix rank equal to tensor length.
For an outer product with factors \(x\in pH,y\in qH\), the inverted tensor factors have convolution operators \(L_x^{\mathsf T},L_y^*\), with right supports dominated by \(p,q\).
Thus \(\mathcal D(w_i)E=\mathcal D(w_i)\) and (3) recovers the numerator without assuming a solution.

### Limits and arbitrary affiliated coefficients

Translating by \(h\) replaces \(j,k\) by \(h^{-1}j,h^{-1}k\), so the old cut variable is the new variable times \(h\) on the right.
This gives \(1_{C_i}(xh)\) and the edge difference \(c_i(x^{-1})\).
The squared Hilbert–Schmidt norm of the generator commutator is therefore exactly \(\|c_i\|_2^2\).
All base commutators vanish, and the factors and inverses multiplying the differences in (8) are fixed bounded operators.
Consequently polynomial approximation gives a Hilbert–Schmidt limit \(B\).
Subtracting the identity value preserves the differences and the commutators.
Summing differences along any fixed finite path gives pointwise convergence, sufficient for (10) even if \(\phi\) is unbounded.
The two zero diagonal corners and skew transpose pass to the limit.
The [two isometries](../../claims/Yin_C_A0936_v1.md#the-two-isometries) give square norm convergence of the rows, while multiplication of approximating coefficients by fixed affiliated operators is continuous in measure.
Uniqueness of that limit gives (9).

If \(Z\) is deterministic, the lower bound for \(J\) applied to \(1_{[0,n]}(|Z^*|)Z\) bounds its square norm by a fixed multiple of \(\|ZF\|_2\), so the increasing cuts give \(Z\in L^2(M)\).
Equation (4) of C941 and injectivity of the tensor map give the vanishing weighted difference in the claim.
Density and injectivity remove the weights in the \(p,q\) corner and skew transposition removes the opposite corner.
Thus (10) forces \(\phi-f\) constant along every generator of the support subgroup.
The resulting left \(G_0\)-invariance of \(f\in\ell^2(G)\) forces \(f=0\) on every infinite orbit.
The edge differences then force each identity column to vanish.

For bounded coefficients the numerator belongs to the Hilbert tensor image, is complex Gaussian linear and satisfies \((ZF)E=ZF\).
Since \(ZF F^\dagger=Z\), [C940](../../claims/Yin_C_A0940_v1.md#paired-rows) applies with every deterministic pair of units.
In its [rotation argument](../../claims/Yin_C_A0940_v1.md#rotation-of-copies), zero liminf gives trace integrability and zero local area liminf for every disk.
The [planar derivative criterion](../../claims/Yin_C_A0937_v1.md#a-bound-in-trace-norm) then makes the continuous trace norm bounded family constant, giving equality of independent copies and hence determinism.
This implication requires no invertibility of a difference of copies.
For arbitrary affiliated coefficients \(D(\sum_i A_i A_i^*)D=I-D^2\) bounds each \(DA_i\) by one.
The unit \(D\) preserves a nonzero tuple and \((dD^{-1})(DZ)e=dZe\).
This proves (5) with the original quantifiers and excludes every nontrivial deterministic relation.
Singleton tuples give strict positivity of each rank, in particular rank one for the last letter.

### Descent and examples

The tensor projection in C936 preserves algebraic tensors and the divergence identity, since right multiplication on both factors commutes with the left translations and fixes the target.
The verified support identities therefore suffice for both directions of (2) and the ordinary boundary condition.
The sign in [C131](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) agrees with \([\rho_s,P_e\rho_s^{-1}]s=sP_e-P_e s\).
Outer multiplication by group von Neumann algebra elements preserves the boundary space.
The product and bounded inverse rules consequently give \(V^*P_eV-P_e=-V^*[V,P_e]\) in that space.
For the resulting base weights, every cut gives \(\zeta_* M_i\gamma_*=0\), so each \(T_{u_i}\rho_{u_i}\) vanishes already in the ordinary equation.
The base coset reduces the remaining right shifts and contains both directions of the target, justifying compression and extension by zero.

For the involution the two right eigenvalues differ by two, giving exactly the indicated half multiple.
For the cyclic group the semicircle and its complement have positive measure and inversion symmetry.
The two directions are nonzero and the Laurent fraction field embeds in the affiliated algebra since each nonzero denominator vanishes only on a null set.
The [division-ring obstruction](../../claims/Yin_C_A0157_v1.md#separating-the-ranges-and-excluding-rank-one) applies because a boundary vanishes in the balanced tensor product whereas a simple tensor of two nonzero vectors over that field survives.

### Sources and limits

The cited inputs cover the uses checked here.
I used the recorded [measure topology interface](../literature/FK86/Yin_U001.md#measure-topology-interface) for finite traces and checked the [tree estimate](../literature/BKW15/readme.md#yin) against the degree-four computation.
The [relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions) agrees with the support identities.
I checked the Gaussian rotation and support argument against [C935](../../claims/Yin_C_A0935_v1.md#rotating-an-independent-copy) and used the [source checks in R895](Yin_R_A0895_v1.md#finding) for the compactness and measure representation inputs of C937.
I found no unresolved source issue for this proof.
This review does not re-audit the original source proofs or assert a general existence criterion beyond the stated descent.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0943_v1.md#statement) | All hypotheses and conclusions, including torsion, positive ranks with the three bounds, every affiliated tuple and pair of weights, conditional descent and both examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0943_v1.md#argument) | Whole proof, including the modified uses of C941 and C942, cut and shift conventions, both support identities, Hilbert tensor limit, weighted tail test, common denominator, ordinary boundary equivalence and named inputs at their uses. |
