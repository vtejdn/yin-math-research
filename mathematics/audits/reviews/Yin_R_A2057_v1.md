---
author: Yin
---

# Universal deletion and rank complements on the same group

## Finding

At 2026-12-27T14:36 UTC I independently reviewed for Yin the [initial decision of C2090 v1](../../claims/Yin_C_A2090_v1.md#decision-initial), dated 2026-12-27T14:32 UTC.
The entire [statement](../../claims/Yin_C_A2090_v1.md#statement) follows from the [argument](../../claims/Yin_C_A2090_v1.md#argument) at its stated quantifiers.
In particular the equivalence survives simultaneous restriction to amenable groups.
The proof changes groups and leaves the common truth value open under the contracts of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).

I worked in a separate review context with no role in development or repair.
I formed my finding from the fixed text, the contracts and necessary mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no development discussion, defense or earlier review of this proposal.

### Comparing the ranks

Only finitely many ordered pairs in the two finite supports can contribute to the cocycle, even for infinite \(I\).
Bilinearity gives the group law and antisymmetrization gives the commutator.
On \(e_{l+2},e_0\) the reverse term vanishes and the forward term is exactly the \(d_l\) contribution when present.
The pair \(e_1,e_0\) supplies \(d\).
Thus the two generators supply all the central coordinates as well as generators of \(L_I/C_I\).
For a nontrivial finitely generated subgroup the first nonzero image in the shift, array or central layer is free abelian of positive finite rank.
This proves local indicability, and the same layers give torsion-freeness and solvability.

For \(I\subseteq J\), forgetting the extra central coordinates sends the cocycle for \(J\) to that for \(I\).
It fixes the chosen representatives of the common quotient \(Q\), hence specializes every block \(\widetilde w^{-1}g\widetilde v\) correctly even when several words coalesce.
With inputs on \(F\) all outputs lie on \(SF\), so the window kernel embeds in the global kernel.
Compression of the global kernel projection has subgroup trace \(|F|\nu(B)\), since right translations identify all diagonal traces with the one at the identity.
Subtracting the resulting upper bound for the window nullity from the input dimension gives the lower bound in (4).
Applying the same domination to the closed image on \(SF\) gives the upper bound.
This uses just the trace calculation in C134.

Only a free abelian summand of finite rank in the extra center occurs in each window.
Fourier transformation there gives a bounded Laurent matrix over \(M_{H_I}\) with its faithful normal tracial state.
C12 v2 bounds the rank at the identity character by its integrated rank, with equality automatic if the summand is empty.
Consequently
\[
 |F|\operatorname{rk}_{\Gamma_I}B_I
 \le \operatorname{rk}_{H_I} B_{I,F}
 \le \operatorname{rk}_{H_J} B_{J,F}
 \le |SF|\operatorname{rk}_{\Gamma_J}B_J .
\]
The Følner sets are needed only in the solvable group \(Q\).
Neither regularity of the subgroup division closure nor amenability of \(P\) enters (3).

### The strictly increasing rank

Apply C96 part 2 contrapositively to the failing power \(H^m\).
Its \(j\)-th power is \(H^{mj}\), so the rational witness still fits a finite block of lamps.
If every nonzero scalar of the rational division closure were an affiliated unit, elimination there would force integral matrix ranks.
For a nonzero nonunit \(x\), equal traces of the two supports and faithfulness give \(0<\delta=\nu(x)<1\).
The function \(t/(1+t)\) of \(x^*x\) retains precisely this kernel and gives a bounded weight in that closure.
The block shift embeds the required wreath product because the translates of the block are disjoint and the shift has nonzero height.
The inclusion in \(P\) preserves the trace and actual inverses by right coset decomposition.

Product trace on distinct blocks and zero trace at nonzero height give the random representation on the operators in (5).
Their joint moments also determine the kernel trace by bounded spectral calculus on the Gram matrix.
The shift convention gives \(s_{j-1}\) in the second row and \(a_{j+1}\) in the first.
Every ray has probability zero of being entirely open.
On a component of \(l\) edges, propagation by \(u^l\) leaves the compatibility equation
\[
 (Y_l y-yY_l)A_1=0 .
\]
For \(l\in I\) the coefficient is \((d_l-1)yY_l\), injective since an invariant square-summable vector on each infinite \(d_l\)-orbit vanishes.
Otherwise \(A_1\) is free.
Exactly two left auxiliary entries and two right ones are free, also at \(l=0\).
All other coordinates are recovered by bounded maps on that particular finite component.

Stationarity sums the possible origin positions into the full block trace, with starting probability \(\delta^2\beta^l\).
The kernel projection is bounded and the contributions are nonnegative, so small nonzero weights require no uniform inverse estimate.
The resulting nullity equals
\[
 \sum_{l\ge0}\delta^2\beta^l(4+\mathbf1_{\{l\notin I\}})
       =5\delta-\delta^2\sum_{l\in I}\beta^l.
\]
The Schur block stays invertible over the affiliated ring for all parameters because its inverse gates come from the same lamp.
Triangular elimination preserves nullity on affiliated columns, whose dimension agrees with the trace of the Hilbert kernel projection.
Integer scaling and taking the adjoint square preserve that kernel.
The width is fixed, and each nonempty interval \([\xi,\eta)\) contains a rational adding a strictly positive term in (7).
No interval-filling hypothesis on \(\beta\) is needed.

### Avoidance and the two closures

For fixed words the entries before taking any adjoint are linear in ordinary complex parameters, so C128 applies even with repeated labels.
The sets \(Z_\xi\) are closed in the same finite-dimensional affine space.
If equality holds at \(z\) for \(\xi\), then for every \(\eta>\xi\) the very same \(z\) fails the inequality by (3), (7) and \(m>0\).
Thus \(Z_\eta\subsetneq Z_\xi\) even if some other coefficients realize equality at \(\eta\).
A strictly increasing sequence of equality parameters would give a strictly increasing chain of vanishing ideals in a Noetherian polynomial ring.
Each equality parameter therefore has an open interval immediately to its left free of equality parameters.
These intervals are pairwise disjoint, so rational points count the parameters.
Taking the countable union over word lists, sizes, multipliers and targets proves the simultaneous assertion for arbitrary complex coefficients.

For a listed factor \(K\), C1985 gives each free product residue as a sum of two factor residues.
An opposite would force \(r(\xi)+\operatorname{rk}B\) into \(\mathbb Z-\operatorname{rk}C\) for some matrix \(C\) on \(K\).
The union of these targets is countable by C248 v2, including across the prescribed list.
The trivial factor adds only residue zero.
The exceptional set may depend on the list and the fixed overgroup.

For any group-ring matrix \(A\), the projection \(p=1-A^\dagger A\) has entries in the actual regular closure by matrix regularity.
If all entries lie in the division closure, the Schur border for \(p\) realizes its rank modulo integers over the same group ring.
This supplies precisely \([-\operatorname{rk}A]\), which (8) excludes for the constructed matrix outside the exceptional set.
For the offending entry C131 v1 gives the stated equation with both fractions.
I checked the tensor step using [JZ19, Propositions 4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) for the regular closure and its inclusion in the affiliated ring.
Balancing \(vX_j\otimes w-v\otimes X_jw\) corresponds to the commutator with right multiplication under \(v\otimes w\mapsto vP_e w\) on bounded factors.
Clearing on the outer left and right and negating the resulting finite-rank operators gives \(sP_e b-aP_e t\) for the same \(u=s^{-1}a=bt^{-1}\).
Conversely finite-rank tensors in \(L^2\otimes_{\mathbb C}L^2\) give the balanced identity after cancelling the two units.

Integrality forces each nonzero scalar of \(D_J\) to have rank one by the same Schur border, hence to be a unit.
Thus \(D_J=R_J\), which supplies the opposites by projection ranks.
Any failure of integrality on a torsion-free group restricts to the subgroup generated by the finite support, and taking \(P=W\) contradicts universal existence of opposites.
Subgroups, finite products, directed unions and extensions preserve amenability here.
For the integral alternative, finite support gives integrality on the restricted base.
Proposition 6.5 applies first with cyclic quotient and then with quotient \(L_I\), each time with torsion-free normal kernel and complex coefficients.
This proves the assertion for \(W\times L_I\).

For the unrestricted class, taking width minus nullity in C248 v2 gives either zero or the whole circle as pooled monoid.
Thus C2060 (4) makes the universal test on the given generator positions equivalent to complete deletion.
This step pools groups only for the marking criterion.
C447 supplies the comparison with the earlier implication assuming integrality on finitely presented groups.

### Source coverage

I found the recorded sources sufficient for these uses.
I checked the cited decisions and the scopes of their selected reviews, including the [self-review of C131 v1](Yin_R_A0165_v1.md#group-algebra-criterion).
The other selected Claim reviews for the mathematical inputs are independent.
I used the primary-source checks recorded for Stacks tag 00FM in F91 and for Jaikin-Zapirain and López-Álvarez, arXiv:1810.12135v4, Proposition 6.5, pp. 31–32, in JZLA20 U001.
I did not re-audit the original publications or unrelated parts of the input Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2090_v1.md#decision-initial) | Fixed proposal dated 2026-12-27T14:32 UTC and its declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2090_v1.md#statement) | All equivalences, both classes, original markings, fixed overgroups, direct powers, simultaneous avoidance and free products. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2090_v1.md#argument) | Whole proof (1)–(8), central specializations, trace bounds, random intervals, Schur realization, changing coefficients, witnesses and integral alternative. |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur borders preserve rank residues and the free product monoid is the sum of the factor monoids. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular closure and the unrestricted equation for all affiliated inputs with both fractions. |
| [Finding](#finding) | [C2060](../../claims/Yin_C_A2060_v1.md#decision-reviewed-original-generators) | Universal criterion (4) for all finite markings and its pooled subgroup condition for deletion. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Pooled nullities, countability on a fixed group, the endpoint equations, stationary trace and integral Schur realization. |
| [Finding](#finding) | [C134](../../claims/Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Trace domination for finite input and output coset sets. |
| [Finding](#finding) | [C12 v2](../../claims/Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Integrated bounded Laurent rank dominates rank at the identity character. |
| [Finding](#finding) | [C248 v4](../../claims/Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) | Nonunit in a finite power, disjoint lamp blocks and the two extension steps. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Contrapositive of part 2 on a failing direct power. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed rank sublevels at each fixed group. |
| [Finding](#finding) | [F91](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Stacks tag 00FM for the polynomial ring in finitely many template variables. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Matrix regularity and kernel projections in the actual regular closure. |
| [Finding](#finding) | [JZLA20 U001](../literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 with the shift and locally indicable solvable quotients. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Comparison only with the extra finitely presented hypothesis in (1). |
