---
author: Yin
---

# Limits of complex type weights in the signed incidence construction

## Scope and the necessary loss of the inverse identity

This comparison was developed for Yin on 2 December 2026 within the [all-torsion-free complex-domain question A0002](../tasks/Yin_T_A0002_v1.md#contract).
It asks whether complex type weights can replace the characteristic-p cancellation for the AC product in the actual MD26/Mia26 construction.
The underlying torsion-free realization and protection of both roots must still be supplied at their actual source scope.
The [MD26 source unit](../audits/literature/MD26/Yin_U001.md#the-rank-obstruction-in-theorem-81) owns the complete Corollary 8.2 rank-obstruction inspection in arXiv v1, pages 32–33.
The [Mia26 finite-input source interface](../audits/literature/Mia26/Yin_U001.md#finite-population-turn-interface) owns the newly read conditions (F2)–(F4), turn normalization and signed-dart identity; its [realization boundary](../audits/literature/Mia26/Yin_U001.md#realization-boundary) retains the missing selected matching and group-ring tuple.
The source theorems are reused at those precise scopes.
The new full-type applicability comparison, finite-population calculation and component-weight formulation below remain unreviewed exploration, with no selected Claim adopting them.
They are retained to delimit this attempted mechanism, not as a substitute for a fixed Claim argument if a later proof needs one of these deductions.
Neither geometric existence proof nor a third-party verifier was audited in this investigation.

One cannot retain all of \(AB=1\), \(AC=0\), and \(C\ne0\) over \(\mathbb C[G]\).
The existing [direct-finiteness argument in C26](../claims/Yin_C_A0026_v2.md#multiplicative-lifts-and-the-reverse-identity) gives \(AB=1\Rightarrow BA=1\), hence \(C=BAC=0\).
Its finite von Neumann algebra proof is reused rather than repeated.
The same obstruction applies if AB is any nonzero scalar multiple of one group element, since rescaling and translation give a right inverse.
A complex AC-only search must therefore relinquish the source inverse identity for its reweighted A; retaining the same graph and protected roots does not retain AB=1 in a new coefficient field.

## What the actual signed handshake cancels

Let A' and B' be complete root components in a selected source graph.
For \(x\in A'\), \(y\in B'\), let a(x), b(y) be their vertex types, let \(g_x,h_y\) be their actual group path labels, and let \(\sigma(x)\in\{1,-1\}\) reverse across every A-edge.
Type indices may include the color and distinguish repeated incidence rows; the incidence matrices then simply have duplicate rows.
The actual edge equalities are
\[
        g_{x\cdot t}=g_xt,\qquad h_{y\cdot t}=h_yt.
\]
The [signed-dart identity](../audits/literature/Mia26/Yin_U001.md#finite-population-turn-interface) pairs \((x,y,t)\) with \((x\cdot t,y\cdot t,\bar t)\), preserving the product label and reversing the sign.
It concerns this dart multiset, not one-for-one pairing of the unweighted product terms, and gives the integer identity
\[
       \sum_{x\in A',y\in B'}|S_x\cap S_y|\sigma(x)g_xh_y^{-1}=0.
                                                               \tag{1}
\]
The congruence \(|S_x\cap S_y|\equiv1\pmod p\) turns (1) into the original AC=0 in characteristic p.
A complex replacement must satisfy all shared dart/vertex constraints; assigning roots of unity independently to p occurrences in each alleged output does not provide that compatibility.
Different simultaneous-step components can represent the same group element, and different vertices can have the same label.
Neither distinctness is assumed here.

## An explicit obstruction for the full-type letter-weight certificate

Let \(X_A,X_B\) be the incidence matrices of the full two type families on the signed letter alphabet T.
Choose complex letter weights \(c=(c_t)_{t\in T}\).
The same dart pairing cancels the c-weighted identity when
\[
                         c_t=c_{\bar t}\quad(t\in T).
\]
Its vertex-pair multiplier is
\[
 K(c)_{ab}=\sum_{t\in S_a\cap S_b}c_t,
                     \qquad K(c)=X_A\operatorname{diag}(c)X_B^{\mathsf T}.       \tag{2}
\]
To extract a single product with type-dependent factors
\[
 A_u=\sum_{x\in A'}\sigma(x)u_{a(x)}g_x,
                   \qquad C_v=\sum_{y\in B'}v_{b(y)}h_y^{-1},                  \tag{3}
\]
from this universal weighted handshake, the full-type certificate requires
\[
                              K(c)=uv^{\mathsf T}.            \tag{4}
\]
The root coordinates \(u_{a(r_A)}\) and \(v_{b(r_B)}\) must be nonzero, but all other type coordinates are allowed to be zero.
Hence the right side of (4) has rank exactly one.

MD26 Corollary 8.2 states that, when both full type families satisfy the inverse-pool and squared-turn hypotheses of Theorem 8.1,
\[
                      \operatorname{rank}_{\mathbb C}K(c)\ge2               \tag{5}
\]
for every vector c whose support is nonempty and closed under the letter involution.
Here nonzero means that c is not the zero vector, not that every coordinate is nonzero.
Zero letter weights are permitted outside that inverse-closed support; the diagonal matrix is invertible only after restricting to the support.
The usable symmetric weights in (2) automatically have inverse-closed support.
For c=0, equation (4) is also impossible because its right side is nonzero.
Thus (4) has no solution in this certificate model, including arbitrary complex phases and including zeros in either type-weight vector away from the protected roots.
This conclusion is stronger than an exclusion only of unit-modulus weights, but it does not exclude every possible complex type weighting of a selected matching.

The complete rank proof is already retained in the cited MD26 source unit.
Taking linear combinations of symmetric-letter handshake identities merely replaces c by another symmetric-letter vector, so it does not evade this obstruction.
A higher-rank decomposition of K(c) gives a sum of products, not the single scalar zero product required by A0002.
Nonsymmetric letter weights require new endpoint-transport equations; the original paired identity cannot be invoked for them without checking those equations.

The full-type qualification is essential.
A selected root component may omit types, and restricting the vertex-type population does not automatically preserve its conditional turn bounds.
Equation (5) is not asserted here for an arbitrary such restriction.

## Conditional application to the finite Mia26 populations

The following applicability calculation is a new candidate deduction from the source's stated finite-input hypotheses, not a verification of its entire construction.
In Mia26 Definition 2.1, write \(n=mN_0\), \(f=F_0/N_0\), so \(nf=mF_0\), and put \(C=C_{\mathrm{aff}}\).
For each of the three classes \(A_m^+,A_m^-,B_m\), condition (F2) gives every letter pool at least \(mF_0-C\), while (F3) bounds each reduced two-letter candidate count by \(mF_0\Theta(t,u)\).
Condition (F4) supplies a positive vector \(\phi\) and \(0<\Lambda<1\) with \(\Theta^{\circ2}\phi\le\Lambda\phi\).
For the actual finite-population conditional turn matrix \(\theta_m\), therefore,
\[
 \theta_m(t,u)\le r_m\Theta(t,u),\qquad
       r_m=\frac{mF_0}{mF_0-C},\qquad mF_0>C.                 \tag{6}
\]
For the A-side combine both colors: the numerator bounds add and the pool lower bounds add, leaving the same ratio r_m.
The exact matching balances of (F2) make the combined A letter pools inverse symmetric; B has that symmetry directly.
All types present at that finite m have positive probabilities, including root or reservoir types whose limiting frequencies may be zero.

Consequently the actual squared-turn matrices satisfy
\[
           M_{A,m}\phi\le r_m^2\Lambda\phi,
                    \qquad M_{B,m}\phi\le r_m^2\Lambda\phi.                 \tag{7}
\]
If, in addition to the stated finite-input thresholds,
\[
                         mF_0>\frac{C}{1-\sqrt\Lambda},                    \tag{8}
\]
then \(r_m^2\Lambda<1\).
The full finite populations satisfy exactly the hypotheses needed in the preceding rank obstruction.
This argument uses the actual pool denominator; (F3)'s numerator normalization by mF0 alone would not justify dropping the factor r_m.
It applies only to actual finite matching models satisfying (F2)–(F4), and for the stated sufficiently large m.
No claim is made that every smaller realization satisfies it, or that the source's finite data, probability estimates or geometry have been fully audited.

## Matching-dependent planned components give a different finite system

Form the simultaneous-step graph on \(A'\times B'\), joining \((x,y)\) to \((x\cdot t,y\cdot t)\) for each common outgoing letter t.
Let \(\Omega\) range over its connected components.
The actual group product \(g_xh_y^{-1}\) is constant on each \(\Omega\); call that value \(q_\Omega\).
Distinct components need not have distinct values.
Define the finite integer matrices
\[
 (M_\Omega)_{ab}
      =\sum_{\substack{(x,y)\in\Omega\\a(x)=a,\ b(y)=b}}\sigma(x).
\]
Then the genuine group-ring product of (3) is
\[
                    A_uC_v=\sum_\Omega
                              (u^{\mathsf T}M_\Omega v)q_\Omega.            \tag{9}
\]
Thus the finite equations
\[
              u^{\mathsf T}M_\Omega v=0\quad\hbox{for every }\Omega,
             \qquad u_{a(r_A)}v_{b(r_B)}\ne0                              \tag{10}
\]
are sufficient for an actual nonzero complex zero product in a valid protected realization.
They need not be necessary, because additional cancellation may occur between components sharing q-values.
Normalize the root path labels by \(g_{r_A}=h_{r_B}=1\).
The required root-protection hypothesis says that no other vertex of either root component has group label one.
Therefore the identity coefficients of the two factors are exactly
\(\sigma(r_A)u_{a(r_A)}\) and \(v_{b(r_B)}\), respectively.
This proves nonvanishing despite arbitrary collisions among the other labels.
It is not a claim that the incidence letters or vertex occurrences are the collected group-algebra support.
The two root weights may be normalized to one by rescaling the two factors.

The known signed handshakes only imply
\[
             \sum_{a,b}(M_\Omega)_{ab}K(c)_{ab}=0
\]
for their usable symmetric c.
The matrices \(M_\Omega\) depend on the actual selected matching and its complete root components; incidence data and modular intersection residues do not specify them.
No such final matching or matrices are supplied by the prepared source packages at their inspected scope.
A solution of (10) would be a sufficient certificate without deciding all coincidences among q-values, but no solution or compatible structural construction is obtained here.
If the missing matrices are simply postulated and all their bilinear equations handed to a solver, this is another finite-product-pattern feasibility problem, not an additional mechanism resolving the missing input behind C93.

## A separate obstruction to character phases

One particularly coherent phase choice is induced by a group character \(\chi:G\to\mathbb C^\times\): take occurrence weights \(u_x=\chi(g_x)\) and \(v_y=\chi(h_y)^{-1}\).
They implement the group-algebra automorphism \(\Phi_\chi(g)=\chi(g)g\), so
\[
                    A_\chi C_\chi=\Phi_\chi(A_{\mathbb Z}C_{\mathbb Z}).
\]
The existing [C26 occurrence-lift obstruction](../claims/Yin_C_A0026_v2.md#the-witnesses-in-mghirbi-douglas-section-75) gives \(A_{\mathbb Z}C_{\mathbb Z}\ne0\).
Its augmentation argument uses the modular identity ab=1 and the positive original C-occurrence sum, so Mia26's opposite sign convention for B does not alter this application.
Therefore character phases, including root-of-unity characters, cannot make these original occurrence products zero over the complex numbers.
Arbitrary type weights are not assumed to be induced by such a character, so this is a separate restricted obstruction.

## Relation to the other retained source mechanism

The [L89 shear comparison](Yin_L_A0089_v1.md#consequence-for-proposition-b1-and-a0002) concerns MD26b Proposition B.1 and excludes its infinite-central-commutator hypothesis inside the actual positive-characteristic linear Gardam model.
The present comparison concerns the signed-incidence groups of MD26/Mia26, for which that Gardam model is not an input.
No shear lemma or renewed search for shear words is needed here; L89 remains the responsible home for its distinct obstruction.

## Bounded conclusion

Dropping the AB identity is necessary, but it does not rescue the full-type symmetric-letter weighting scheme: the source already rules out its required rank-one factorization, with the precise zero-coordinate scope above.
The finite-population calculation shows how that obstruction applies conditionally to Mia26's stated finite interface while retaining rare types.
The remaining component-dependent equations require actual matching information or a new theorem about those component matrices, together with the original torsion-free and root-protection provenance.
Neither is produced by replacing p equal terms with roots of unity or by renaming incidence letters as support labels.
No matching enumeration, geometric proof audit, group-word search or coefficient solver was run.
This unit supplies no actual complex zero-divisor pair and no completion of the all-torsion-free-group task.
