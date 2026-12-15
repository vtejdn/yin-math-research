---
author: Yin
---

# Independent review of faithful ranks on a common quotient

## Finding

At 2026-12-15T16:30 UTC a separate agent for Yin independently checked the full [statement](../../claims/Yin_C_A0651_v1.md#statement) and [argument](../../claims/Yin_C_A0651_v1.md#argument) of C651 v1, Git blob `8964832a6b65d278f399357c94845e3907794606`.
The reviewer had no part in development and worked in isolation from the researchers' discussions, drafts, strategies and defenses.
The initial inputs were the fixed mathematics, the [A0008 v2 contract](../../tasks/Yin_T_A0008_v2.md#contract) for scope, applicable rules and the relevant mathematical dependencies and comparisons.
I formed my findings before consulting the independent [R601](Yin_R_A0601_v1.md#finding) and then checked its applicability and the original source passages below.

All three assertions hold simultaneously for one fixed prime, every group satisfying (1) and, when requested, one specified \(D\) with the stated generation hypothesis.
The same \(H\) and family work in all degrees and for every finite index subgroup in assertion 3.
The projective proof gives (2) on the original powers with possibly different kernel \(H_*\), retaining assertion 2, containment in every finite index subgroup and invariance under the indicated virtual endomorphisms.
It requires no rank extension.
The arguments leave open whether the kernel can always be trivial and give no comparison with complex regular ranks on arbitrary matrices.
I make no Task completion assessment.

### Input and descent

The coefficients of a proposed finite one-sided inverse failure over \(k\) lie in a single finite extension of \(\mathbb F_p\).
Acting by multiplication on that field gives a unital injection into matrices and preserves a nonzero coefficient of the defect.
Thus stable finiteness passes to \(k[G^n]=(kG)^{\otimes_k n}\) for every \(n\).
For the specified \(D\), normality gives the two-sided ideal \(I\), nonzero since \(D\ne1\).
The word identities give every \(x-1\) for \(x\in D\) in the sum of the indicated right ideals because the generators generate \(D\) as a group.
Each \(s_{g_i}\) belongs to \((g_i-1)R\) by the geometric sum and fixes \(g_i-1\) by left multiplication.
The abstract direct sum \(E\) of these idempotent summands is projective, maps onto \(I\), and satisfies \(E=EI\) since \(s_{g_i}r=s_{g_i}(s_{g_i}r)\) with the second factor in \(I\).
Trivial generators contribute zero, and \(I=E=R\) covers the case without \(D\).

I checked these hypotheses against [C650 v1](../../claims/Yin_C_A0650_v1.md#decision-reviewed-tensor-ranks) and reuse R601 for its compactness argument, projective bounds (3)–(4) and direct extension to (11) on rectangular matrices.
In memory, omitting the later assessment and restoring the initial decision selection reproduces the C650 blob recorded by R601, with unchanged statement and proof.
The alternative spectral extension there is unnecessary.

For \(T\) the denominator \(d^n\) cancels the multiplicity of the unit and respects disjoint tensor products.
The telescoping estimate for a pair of basis tuples is bounded after normalization by the sum of the \(n\) individual errors, since the remaining factors have normalized rank at most one.
Entry extraction, insertion and subadditivity give a finite sum of these bounds for fixed rectangular products.
The rank difference bound therefore passes the product inequality to the limit.
Linearity and the block axioms give the other rank properties directly.
The zero-error section is compact in the product topology, with no countability requirement.
The zero-rank ideal of each limiting rank determines its zero matrices entrywise and hence permits descent through any ideal it contains.
Symmetry and consistency put every coordinate difference for \(H\) in that ideal, and those differences generate the entire quotient kernel.
The identity test belongs to the family, so \(D\subseteq H\) would make every \(s_{g_i}\) vanish for the original rank, contradicting the bound on \(E\).

### Joint limits and separation

For finitely many families take the product of their approximating nets.
Each fixed ordered list of slots has the same error estimate with a separate dimension in each slot.
Taking one cluster point for all lists and matrices preserves every disjoint product identity, including those for repeated indices, since the initial family already satisfies (11).
The one-slot restrictions are the prescribed ranks, and adjoining other slots with unit entries leaves those values unchanged.
Thus descent works also on the mixed lists.
Before taking this limit, the single direct sum over all bit strings has normalized error bounded by the sum of the slot errors.
Tensoring \(n\) copies expands into equally weighted blocks indexed by independent strings in all coordinates.
This proves membership in \(\mathcal K\) for the averaged pullback and hence for its limit, a fact needed again in assertion 3.

For each fixed nonzero \(x\) only \(t-1\) separating choices are needed.
Even if several choices use the same coordinate and family, distinct copies exist on a tail.
With the other bits fixed, the right multipliers in (15) replace a disabled slot by the unwanted group element.
The alternating sum then annihilates each unwanted term in its own slot, also in characteristic two.
The surviving tensor has rank \(\prod_{i>1}F^{l_i}_1(D_i)\) by multiplicativity, since its scalar and remaining group factor are units.
Dividing the sum bound by \(2^{t-1}\) gives (16) uniformly in all further slots.
For \(t=1\) the term is a unit.
The lower bound survives every tail limit, and entry extraction proves matrix faithfulness.
If \(AB=I\), then \(A(BA)B=I\), so the idempotent \(BA\) has full rank.
Its complement has rank zero by the split direct sum of the images and must vanish.

### Finite subgroups

For a finite cyclic \(p'\)-group \(C\), \(k\) contains all its character values and \(|C|\) is invertible.
The orthogonal character idempotents give probabilities, including zero masses under noninjective projections.
Multiplication by \(x-1\) on each component gives its scalar \(\chi(x)-1\), so the positive characters detect exactly the asserted kernel.
The expansion on separate slots assigns the idempotent for \(\chi\) the probability that the product character equals \(\chi\).
For \(C\le Q^n\) a fixed finite set of families separates all nonidentity elements.
The fair bits allow every supported individual character to occur alone and put positive mass at the identity.
Trivial annihilator implies generation of the full cyclic dual.
Some fixed convolution power therefore dominates a positive multiple of uniform probability.
The residual mass decays geometrically in the repetition number, uniformly under convolution with arbitrary extra laws.
This includes the trivial group and gives \(1/|C|\) at every character.

For finite \(B\) the tuple of basis vectors in the sum of simple left modules is cyclic, since any simple quotient killing it would give a scalar dependence in a single basis.
This yields the simultaneous full matrix image of \(kB\) with nilpotent kernel \(T\) by the composition series argument.
Over the image ring the integers \(v(a)\) determine the conjugacy class after padding.
Units lift through the nilpotent matrix ideal, and the final intertwiner \(ba+(1-b)(1-a)\) is a unit reducing to the identity.
Thus equal vectors give isomorphic right projectives.
The trace map on the product of matrix algebras is onto componentwise, even when a simple dimension is divisible by \(p\), by using a single diagonal matrix unit.
For \(x=yu=uy\) the nilpotent \(y(u-1)\) has trace zero on every simple module.
Expanding \(y\) in cyclic idempotents gives spanning by their rank vectors modulo \(p\), so a full minor survives over \(\mathbb Q\).
Clearing denominators gives actual direct sums on both sides, allowing comparison of any two additive evaluations agreeing on the cyclic tests.
Right cosets give the same normalized regular values after inclusion into \(B\) or its image.
This establishes (2) for idempotents even when \(p\mid |B|\).

### Approximate representations and the projective alternative

Failure of convergence for one \(u\) gives a subnet with a fixed positive lower bound.
After selecting a finite set of pairs and a tolerance, one fixes a single \(S,n,d\) and consistent entry lifts, including the test at \(u\).
Descent gives the exact \(f_n\) values on the lifted errors.
One approximant \(T\) simultaneously controls those finitely many values and the multiplicative errors on the lifted products.
After division by \(d d_T^n\), the two errors can be made smaller in sum than the tolerance while retaining half the lower bound at \(u\).
Thus shrinking tolerances and enlarging finite sets would produce a member of \(\mathcal K\) detecting \(u\).
This argument never needs uniform approximation in the varying sizes.
Constant nets and faithfulness give the exact case, and field matrices have their usual rank by invertible elimination.
The finite coset permutation representation now forces \(H\subseteq U\).
For index \(s\), the induced normalized product error is the average of \(s\) fixed-pair errors, and the first diagonal block at \(u\) bounds the original normalized distance by \(s\) times the induced one.
Composition with the inclusion of \(Q\) into the units of \(kQ\) yields the virtual endomorphism conclusion.

For projective states the factorization \(f=UeV\) gives \((fUe)(eVf)=f\), so an idempotent with entries in \(J_r\) has zero value and \(J_r\) is proper.
The natural map detects the specified \(D\) by the bound on \(E\).
For each representation \(\psi\), dividing by its size normalizes the state, and the same character calculation identifies the annihilator with its kernel modulo \(J_r\).
For each fixed finite list, as the number of independent diagonal repetitions grows, the law converges to uniform probability on the characters trivial on the common coordinate kernel.
These are precisely the cyclic quotient values.
The finite group calculation then applies to states, and the kernel on each fixed finite \(B\) stabilizes because only finitely many coordinates need witnesses.
Including the natural map keeps \(H_*\subseteq H\) for the initial projective kernel.
Permutation matrices remain distinct modulo a proper ideal.
Inducing each \(\psi\circ\theta\) from \(U\) gives a test whose first diagonal block at \(g\in H_*\) is \(\psi(\theta(g))\), hence the identity modulo \(J_r\).
Intersecting proves \(\theta(H_*)\subseteq H_*\).

### Source scope

I verified the cited comparisons and supplement the attribution here.
[Jaikin-Zapirain, v1, Propositions 2.3–2.4](../../literature/pdf/JZ26.pdf#page=4) cover coefficient descent and stable finiteness from a faithful rank.
The incidence group and split surjection in §3 and the [C464 comparison](../../claims/Yin_C_A0464_v1.md#the-incidence-group-before-the-character-construction) motivate the question.
[Arzhantseva and Păunescu](../../literature/pdf/AP17.pdf#page=16) and [C473 (5)](../../claims/Yin_C_A0473_v1.md#separating-one-quotient-value) give the tensor separation precedents in matrix models.
In the author manuscript on p. 18 the last term of (3) prints \(\Theta(u_2)\) in the middle, where the tensor cube and subtraction yielding (5) require \(\Theta(u_3)\).
The local alternating sum is independently valid.

In Webb's 23 February 2016 text, [Schur's lemma](../../literature/pdf/Web16--author.pdf#page=21) and [Proposition 6.3.2](../../literature/pdf/Web16--author.pdf#page=98) apply to the finite dimensional algebra \(kB\) over the algebraically closed field \(k\).
The semisimple structure comparison applies to the quotient by \(T\), and the projective cover comparison uses the opposite algebra for right modules.
The ordinary induction formula in [Proposition 4.3.1](../../literature/pdf/Web16--author.pdf#page=61) explains the coset blocks, with the finite index error estimate proved locally.
The Brauer character basis is a comparison only.
These passages establish attribution without a full review of the external works or a priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C651 v1 statement](../../claims/Yin_C_A0651_v1.md#statement) | All quantifiers, simultaneous assertions 1–3, formula (2) and the separate projective conclusion. |
| [Finding](#finding) | [C651 v1 argument](../../claims/Yin_C_A0651_v1.md#argument) | Both complete arguments, including joint limits, (15)–(16), finite subgroups, arbitrary nets, induction and the intersection defining the projective kernel. |
| [Finding](#finding) | [C650 v1 statement](../../claims/Yin_C_A0650_v1.md#statement) | Assertion 3, one ideal and module, normalized ranks multiplicative on rectangular matrices over all powers. |
| [Finding](#finding) | [C650 v1 argument](../../claims/Yin_C_A0650_v1.md#argument) | Product compactness, (3)–(4) and the direct extension to (11) at the scope of R601. |
| [Finding](#finding) | [R601](Yin_R_A0601_v1.md#finding) | Independent coverage of the unchanged C650 inputs after checking the initial blob and the present application. |
| [Finding](#finding) | [JZ26, Proposition 2.3](../../literature/pdf/JZ26.pdf#page=4) | Coefficient descent in characteristic \(p\), pp. 4–5. |
| [Finding](#finding) | [JZ26, Proposition 2.4](../../literature/pdf/JZ26.pdf#page=5) | Faithful Sylvester ranks imply stable finiteness. |
| [Finding](#finding) | [AP17](../../literature/pdf/AP17.pdf#page=16) | Theorem 7.4 and Claim 7.5, pp. 16–18, including the middle factor of (3). |
| [Finding](#finding) | [C473 v1 (5)](../../claims/Yin_C_A0473_v1.md#separating-one-quotient-value) | Finite tensor compression as a comparison only. |
| [Finding](#finding) | [Web16, Theorem 2.1.1](../../literature/pdf/Web16--author.pdf#page=21) | Scalar endomorphisms of simple modules, p. 14. |
| [Finding](#finding) | [Web16, Theorem 2.1.3](../../literature/pdf/Web16--author.pdf#page=22) | Semisimple structure, p. 15. |
| [Finding](#finding) | [Web16, Proposition 4.3.1](../../literature/pdf/Web16--author.pdf#page=61) | Ordinary coset induction, pp. 54–55. |
| [Finding](#finding) | [Web16, Proposition 6.3.2](../../literature/pdf/Web16--author.pdf#page=98) | Annihilator of the simples and nilpotence, p. 91. |
| [Finding](#finding) | [Web16, Theorems 7.3.8–9](../../literature/pdf/Web16--author.pdf#page=121) | Projective covers, pp. 114–115. |
| [Finding](#finding) | [Web16, Lemma 9.3.4](../../literature/pdf/Web16--author.pdf#page=153) | Commuting parts of a finite group element, p. 146. |
| [Finding](#finding) | [Web16, Theorem 10.2.2](../../literature/pdf/Web16--author.pdf#page=183) | Brauer character bases over a splitting field, pp. 176–177, for comparison. |
