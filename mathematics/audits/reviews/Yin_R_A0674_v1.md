---
author: Yin
---

# Independent review of recovery from a fixed equation and a second approximation

## Finding

At 2026-12-16T00:57 UTC I independently reviewed for Yin the [initial C723 v1](../../claims/Yin_C_A0723_v1.md#decision-initial) of 2026-12-16T00:54 UTC, Git blob `034cd772af6a2147a6e98e6f5b57093f60b9c9a8`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed proposal, scope and applicable rules without development discussions, drafts, defenses or earlier verdicts.
I formed my first findings from the Claim, the three relevant contracts, the necessary mathematical inputs and the primitive element statement before reading the earlier independent findings on those inputs.
I then checked their applicability and the additional sources below.

**The argument proves (1) with the stated constant and with \(g\) in the indicated subalgebra of the actual regular closure.**
The hypothesis is \(D(G)\) on the original group with left convolution, canonical trace, unnormalized matrix trace and zero singular values omitted.
The level for \(b\) can vary provided that on each use the fixed coefficients remain algebraic over the corresponding component fields and all the stated commutations hold.
No generation of the coefficients by the base algebra itself is required.
The estimate supplies no denominator lattice for general complex matrices, implication from hyperlinearity, direct product permanence or modular characterization.
This finding concerns the Claim alone and makes no Task completion assessment.

### The two decompositions

The phased orbit sums in [C718 with R669](Yin_R_A0669_v1.md#finding) span the invariants over \(k\) by averaging, since all phases are roots of unity.
The specified labels put their lifts and the component units in \(kK\).
A nonzero Laurent polynomial vanishes on a Haar null set by induction using a nonzero coefficient in the last variable and the finite root bound on each remaining fiber.
In dimension zero it is a nonzero constant.
Thus each nonzero denominator has full support \(e\) on the component, and its relative inverse realizes the inverse in that corner of \(R_k(K)\).

On right cosets of \(K\) the subgroup operators act by identical copies, preserving spectral supports and relative inverses as in [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Construction by relative inverses therefore gives \(R_k(K)\subseteq R_k(G)\).
The three-term identity (8) of [C417 with R359](Yin_R_A0359_v1.md#rank-limits-and-extrema) costs at most three times the rank of the difference and uses only products, sums, adjoints and relative inverses.
It applies over the conjugation-stable \(k\), so \(p=1-P(f)^\dagger P(f)\) belongs to \(E_k(G)\).
Commuting spectral resolutions put all the operators in a common measurable function model.
Even for uncountable \(G\), the countable orbit basis and the rational spectral rectangles of the finite tuple generate a separable cyclic trace representation.
Idempotents there are indicators and the rank of a scalar difference is the trace of its nonzero set.

At each adjunction, the monic generator of the kernel of evaluation over a current field is square-free.
Otherwise the product of its distinct monic irreducible factors would give a nonzero nilpotent in the quotient.
The coprime factors split the quotient into fields by Bézout, with the factor indicators obtained inside the generated algebra.
This proves the first decomposition with units \(u\) in \(R_k(K)\).
The restriction \(L\to qL\) for \(q=up\ne0\) is injective since each nonzero member has an inverse on \(u\).
The common zero assumption excludes a zero coefficient tuple on any such \(u\), and a nonzero constant equation would force \(q=0\).
The minimal relation of \(qf\) divides the restricted \(P\).
The same decomposition thus gives projections \(v\) in \(E_k(G)\) for distinct irreducible factors of that relation, summing to \(q\), even if \(P\) has repeated or unused factors.

### Specialization and weights

For \(L/F\) the power basis of a primitive element evaluates invertibly at the \(N\) simple roots of its minimal polynomial outside a base null set.
For each nonzero field element needed in the calculation its multiplication matrix is invertible over \(F\).
At these evaluations the matrix is conjugate to the diagonal of its values, whose product is therefore nonzero almost everywhere.
Discarding the finitely many exceptional sets suffices for all denominators, discriminants and the identities for divisibility by \(R_v\) and pairwise coprimality.
For each fixed coefficient evaluation this gives \(n_v\) distinct roots of \(R_v\), disjoint across \(v\) and all satisfying the same evaluated \(P\).

The tower basis consists of powers of the primitive element of \(L/F\) times powers of the root of \(R_v\).
If a linear combination vanishes under all \(Nn_v\) specializations, inversion at the \(n_v\) roots for each first choice kills its coefficients in the second variable there.
Inversion at the \(N\) first choices then kills all scalar coefficients.
The change to a primitive basis of \(L_v/F\) remains invertible off a further null set by its determinant over \(F\).
In the new basis each evaluation row consists of successive powers of a root of the specialized primitive equation.
Invertibility forces all \(Nn_v\) roots to occur, and the coefficient tuple and root of \(R_v\) distinguish the rows since they generate \(L_v\).
This argument only specializes finitely many polynomial identities.

On \(v\) the restricted tuple consists of normal elements with commuting spectral resolutions that commute with the base.
It generates \(L_v\) over the restricted \(F\) in \(vE_k(G)v\).
The tuple formula in [C721 with R672](Yin_R_A0672_v1.md#recovering-all-weights) gives mass \(\tau(v)/(Nn_v)\) against the same Haar probability for each evaluation.
Summing over \(v\) and dividing by \(\tau(q)\) therefore gives weight \(1/N\) to each first choice and conditional weight \(c_v/n_v\) to each of its roots from \(v\).
The \(c_v\) sum to one and need no equality across factors.
This calculation imposes no claim that every possible vector of weights is realized in a given group.

### The separation test and rank loss

The degree strata and the successive nonzero leading coefficients of the Euclidean algorithm give measurable tests for removing repeated factors.
The remaining simple roots admit local continuous labels, since roots stay bounded under convergence of monic coefficients and every limiting list factors the limiting polynomial.
Hence \(\Delta_P\) is measurable and positive almost everywhere, including the convention of infinity for fewer than two distinct roots.
By continuity of finite trace from above, the separation exception tends to zero as \(\eta\downarrow0\) for the fixed polynomial alone.

The base function \(b\) has a single value at almost every base point.
Completed measurable representatives suffice because the marginals above are all proportional to the same base measure.
At each fixed first evaluation two distinct roots at distance strictly less than \(\eta\) from this value would have distance less than \(2\eta\) from each other.
Thus on the good event \(S\) at most one root contributes, and averaging gives (2) with \(M=\max_v c_v/n_v\).
If \(M>1/2\), the maximizing degree is one since \(c_v\le1\).
The linear root lifts from the restricted copy of \(L\) to all of \(u\) and agrees with \(f\) throughout \(v\).
The loss on \(q\) is at most \(\tau(q)(1-M)\le\tau(q1_{S^c})\).
For \(M\le1/2\), including equality, (2) gives \(\tau(q)\le2\tau(q1_{S^c})\), so zero suffices.
Zero also works on each \(u\) with \(up=0\).
Summing the chosen elements in the first decomposition gives \(g\) without adjoining \(p\) or any \(v\) to the target algebra.
The \(q\)'s partition \(p\), so charging the remaining \(1-p\) once proves (1) independently of the degrees and number of components.

### Source coverage and limits

I checked the relationships and versioned bindings of [R672](Yin_R_A0672_v1.md#finding), [R669](Yin_R_A0669_v1.md#finding) and [R359](Yin_R_A0359_v1.md#rank-filtrations) against the arguments used here.
The C721 candidate hash matched R672.
For C718 I reproduced the R669 candidate hash with LF endings by restoring the initial decision, omitting the later decision and restoring the former reference to (2) before (9), outside the component and lifting arguments used here.
For C417 I checked the actual subgroup and relative inverse arguments and the extension to \(k\) above.
I reuse only the unchanged coverage at those inputs.

I checked and accept the following primary statements for these uses without re-auditing the external proofs.

* Hungerford, [remark (ii) after V.3.10, p. 261](../../literature/pdf/Hun74.pdf#page=287) and [V.6.15(i), pp. 287–288](../../literature/pdf/Hun74.pdf#page=313), give separability and primitive elements for the finite extensions in characteristic zero.
* The splitting by Bézout is the polynomial case of [Hungerford III.2.25 and III.2.27, pp. 131–132](../../literature/pdf/Hun74.pdf#page=157).
  The polynomial ring is unital, the distinct factor ideals are pairwise comaximal and their intersection is generated by their product.
* Anantharaman and Popa, [Corollary 3.2.2, p. 53](../../literature/pdf/AP18.pdf#page=59), applies in the separable trace representation above.
  [Theorem 7.2.8 and Example 7.2.9, pp. 105–106](../../literature/pdf/AP18.pdf#page=111), give the affiliated operations and measurable model.

I also used the source inspections of [Hungerford III.3.9 and III.3.11](../literature/Hun74/Yin_U006.md#hun74-principal-ideals) for the polynomial ideals and Bézout identities over fields and [JZ19, §§3–4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and the actual regular closure.
I found no unresolved mathematical dependency or substantive attribution gap at these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0723_v1.md#decision-initial) | Fixed proposal and inputs at the stated Git blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0723_v1.md#statement) | All hypotheses and quantifiers, measurability, exceptions, target algebra and estimate (1). |
| [Finding](#finding) | [Extensions](../../claims/Yin_C_A0723_v1.md#finite-extensions-on-a-component) | Both decompositions, membership of the projections, specialization of the tower and distinctness. |
| [Finding](#finding) | [Value](../../claims/Yin_C_A0723_v1.md#choosing-a-value-in-the-smaller-field) | Full weighting argument, (2), both threshold cases, choice on each first component and rank loss. |
| [Finding](#finding) | [C718](../../claims/Yin_C_A0718_v1.md#statement-at-one-level) | Fixed level, component algebras and Haar probabilities in (1). |
| [Finding](#finding) | [C718 lifts](../../claims/Yin_C_A0718_v1.md#uniform-denominators-and-coefficient-conjugation) | Orbit basis and component units over the algebraic numbers with labels in the subgroup. |
| [Finding](#finding) | [C721](../../claims/Yin_C_A0721_v1.md#statement) | Equation (1), base measure, completion and allowed normal elements. |
| [Finding](#finding) | [C721 tuples](../../claims/Yin_C_A0721_v1.md#recovering-the-measures-and-finite-tuples) | Equal weights on the specialized evaluations of a field generated on each projection. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Relative inversion, rank closure and subgroup inclusion over the conjugation-stable field. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated inclusion on right cosets. |
| [Finding](#finding) | [Hungerford](../../literature/pdf/Hun74.pdf#page=313) | Proposition V.6.15(i) through PDF p. 314. |
| [Finding](#finding) | [Separability](../../literature/pdf/Hun74.pdf#page=287) | Remark (ii) after V.3.10. |
| [Finding](#finding) | [Coprime factors](../../literature/pdf/Hun74.pdf#page=157) | III.2.25 and III.2.27 through PDF p. 158. |
| [Finding](#finding) | [Polynomial ideals](../literature/Hun74/Yin_U006.md#hun74-principal-ideals) | III.3.9 and III.3.11 for Bézout. |
| [Finding](#finding) | [Regular closure](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses and their adjunction. |
| [Finding](#finding) | [Abelian model](../../literature/pdf/AP18.pdf#page=59) | Corollary 3.2.2 with a faithful normal tracial state. |
| [Finding](#finding) | [Affiliated operations](../../literature/pdf/AP18.pdf#page=111) | Theorem 7.2.8 and Example 7.2.9. |
| [Finding](#finding) | [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract) | Comparison with the bounded torsion rank question only. |
| [Finding](#finding) | [A0007 v4](../../tasks/Yin_T_A0007_v4.md#contract) | Determinant convention and conditional scope only. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Single-group hypothesis and limits for both branches only. |
