---
author: Yin
---

# Common channel coordinates on noisy layers

## Finding

At 2026-12-27T13:28 UTC an isolated agent for Yin independently reviewed the complete deterministic statement and both parts of the argument of Yin_C_F0759_v1, dated 2026-12-27T13:23.
The reviewer had no part in development and received the fixed candidate, the specified input scopes and the review instructions, without proposer discussion or earlier findings.
I checked the linked definitions and source facts needed for those scopes.

**Verdict.** The argument establishes all three assertions on the indicated regular compact sets and sheets.
I found no mathematical gap requiring repair.
The conclusion concerns the deterministic changes and the hypotheses on them in the stack estimate.
It leaves the probabilistic comparison in Yin_C_F0758_v1, the numerical stack bound and convergence for the singular evaluations outside this review.

### Simultaneous prescriptions and the successive kernels

At zero shifts, strict expansion gives irreducibility of the amplified normalized action.
Indeed, for an invariant space whose channel columns span \(U\), its substitution image contains the coefficient span of \(U\) tensored with the auxiliary space, whereas the invariant space lies in \(U\) tensored with that space.
For a nonzero invariant space the dimension inequalities force both spaces to be full.
The auxiliary units force any input intertwiner to be \(C\otimes I\).
Conjugating between the two substitutions gives an output intertwiner of the same form since the coefficient images jointly span.
Thus inequivalent strict tuples give inequivalent simple actions.
The [simultaneous interpolation argument](../../claims/Yin_C_F0490_v1.md#density) applies over the algebraic closure to bases of these actions, whose endomorphisms are scalar.
Multiplying on the right by the inverse substitution then realizes arbitrary terminal maps on one representative of each type, including constants.

For equivalent layers with \(N'_k C=D N_k\) at zero shifts, the earlier kernel intersection and the preceding projection transport by \(C\) and conjugation by \(C\), respectively.
A chosen terminal right inverse \(T\) on the restricted image extends to the other layer as \(CTD^{-1}\).
This is precisely the prescription realized by the same words, also for equivalent copies in opposite orientations.
The choices of complements, ranks and word coefficients use finitely many linear systems over the fixed splitting field, so the exceptional pivots can be excluded before taking compact sets.
No equivalence at nonzero shifts is required.

Write \(K_j=\bigcap_{k\le j}\ker N_k\) on one diagonal layer.
Given \(\operatorname{im}Q_{j-1}=K_{j-1}\), the rank of the compressed \(H\) is at most \(\dim K_{j-1}-\dim K_j\).
At zero shift it is a projection of that rank, so the same number of eigenvalues stay near one uniformly.
The rank bound forces every other eigenvalue to vanish.
Triangularity gives the exact power of the variable to remove from the full characteristic polynomial, even in the presence of nilpotent off-diagonal terms.
The Bézout polynomial vanishes at zero and selects the entire cluster near one.
Hence \(P'_j=Q_{j-1}P'_jQ_{j-1}\), and on this layer \(Q_j\) fixes \(K_j\) and has its dimension as rank.
The empty cluster gives zero and an extra factor of the variable handles the opposite extreme.

Every noisy strict layer has \(K_g=0\), since a nonzero proper common noise kernel could expand only by the drift and a full kernel would mean no noise.
The strictly triangular idempotent \(Q_g\) therefore vanishes.
The nested corners give mutual annihilation of the \(P'_j\) in both orders.
At zero shift, on each layer and for \(x\in K_{j-1}\),
\[
 P'_j Mx=P'_j T'_jN_jx=P'_j Q_{j-1}T'_jN_jQ_{j-1}x=P'_j x.
\]
Thus \(Mx=0\) forces successive membership in all \(K_j\).
Compactness gives uniform invertibility for small shifts, and \(M^{-1}P'_jM\) gives exactly (23).

### Paths, profiles and degree

The reciprocal weights invert (24) because the idempotents sum to identity and annihilate one another.
The reverse path constructed at \(i\) gives a bounded inverse path by the characteristic polynomial of the reference loop, whose inverse norm is bounded by the product of the two individual inverse bounds.
Write \(D_i=\Phi(L_i)\) and suppress auxiliary identities.
The transported substitution is \(D_i^{-1}\mathcal U_i L_i^{-1}\), with inverse \(L_i\mathcal U_i^{-1}D_i\).
Left multiplication of the transported substitution by \(\mathcal U_o^{-1}\) gives a ratio in the augmented normalized input algebra.
Both the ratio and its inverse are uniformly bounded, so the characteristic polynomial gives bounded terminal expressions for the inverse blocks.
The endpoint changes cancel at every composition, giving both directions of (25)–(26) and the other two endomorphism spaces.
Reversal of products gives the stated flip.

For each family in (25), restrict the scalar profile matrix to a basis of its columns and maximize the absolute determinant over square row selections.
Replacing a selected row gives a determinant ratio of modulus at most one for each interpolation coefficient.
The selection uses only deterministic site data.
Each two-index coefficient is linear in a fixed number of separated profiles, so its matrix has bounded rank even when the interpolation system is poorly conditioned.
Applying the row selection again to this bounded matrix gives bounded factors on both sides.
A zero family requires no rows.
The polynomial module argument now has a fixed number of variables, allowing padding and zero auxiliary coefficients for additional generators.
For bounded word lengths only finitely many polynomial expansions are needed.

The explicit inverse of (24) uses the same reference idempotents.
Thus the reference substitution, projections, \(M^{-1}\), selector and fixed polynomial lists need only finitely many denominators nonvanishing at zero shifts on the regular sets.
The profiles introduce no spectral denominators.
A fixed power of their common denominator suffices also for triangular inversion in (36), since the active diagonal inverses use (24).
This degree conclusion uses the explicit matrices, independently of the local inverse substitutions used to witness path membership.

### Active changes and sources

The shifted individual spaces are unchanged because the drift changes by a linear combination of noises and the substitution ratio is invertible in the original normalized algebra.
Consequently the idempotents in (23) and both \(L_i\) and \(L_i^{-1}\) in (24) lie componentwise in the individual input algebras.
The pure selector \(\Pi\) belongs there in the fixed coordinates, as does the moving selector.
Formula (36) preserves the group filtration and the finer flags, using the reversed order on the minus side.
Flipping puts the output changes in the individual output algebras.
The diagonal changes are identity on constant layers and reciprocal weighted decompositions on active layers.
The latter have determinant of modulus one by the direct sum of the idempotent ranges, without orthogonality.

From \(e S_o=S_o\Pi\), multiplication by \(S_i\) verifies \(\Pi S_i^{-1}=\Pi S_o^{-1} L_i\).
Since \(L_i^+=I\), extraction is constant and the transpose of insertion is \(J^{\mathsf T}(S_o^-)^{-1}L_i^-\).
The numerical injection is real, so this also gives the extraction convention using \(J^*\).
The site profiles are the constant function and the unit phases and their conjugates, with uniformly bounded matrix coefficients common to all sites.
This same list covers the adjoint sources.
These formulas hold on omitted sites for matrix changes alone.
If there are no active channels the last assertion is vacuous.

### Source check

I verified the statement of [Hungerford, IX.1.12, p. 420](../../literature/pdf/Hun74.pdf#page=446) for the faithful simple module over each image algebra and checked the simultaneous extension by the interpolation argument above.
I accept [The Stacks Project, Lemma 10.31.3](../../literature/pdf/The26b/00FM--20261101.html#00FO) for the finite type polynomial ring over \(\mathbb C\), with the passage to submodules by coordinate induction as in the linked finite list argument.
These checks cover the source uses here without a separate audit of the original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common coordinates](../../claims/Yin_C_F0759_v1.md#statement) | All three deterministic assertions with noisy strict layers and uniform bounds. |
| [Finding](#finding) | [Input identifications](../../claims/Yin_C_F0759_v1.md#argument) | Entire construction (23)–(26), both directions of transport, finite lists and separated coefficients. |
| [Finding](#finding) | [Active coordinates](../../claims/Yin_C_F0759_v1.md#changes) | Entire argument (36), degree, determinants, algebra membership and sources. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Signed orientations](../../claims/Yin_C_F0758_v1.md#statement) | Deterministic tuple, phases and site assumptions only. |
| [Finding](#finding) | [Paired generators](../../claims/Yin_C_F0758_v1.md#paths) | Definitions (16), substitution, flip and bounded paths only. |
| [Finding](#finding) | [Stack hypotheses](../../claims/Yin_C_F0757_v1.md#statement) | Conditions on the changes and insertion and extraction profiles. |
| [Finding](#finding) | [Diagonal actions](../../claims/Yin_C_F0628_v1.md#actions) | Amplified irreducibility, equivalence and density before selector restriction. |
| [Finding](#finding) | [Moving selector](../../claims/Yin_C_F0694_v1.md#selectors) | Bézout projection, shifted selector, flip and reference change. |
| [Finding](#finding) | [Finite lists](../../claims/Yin_C_F0695_v1.md#lists) | Bounded polynomial reductions with the reference substitution. |
| [Finding](#finding) | [Individual spaces](../../claims/Yin_C_F0694_v1.md#fixed) | Shift invariance and membership under changes. |
