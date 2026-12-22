---
author: Yin
---

# Independent review of bounded coordinates for normal weights relative to a trace

## Finding

At 2026-12-22T08:17 UTC I found that the [argument of C1256 v1](../../claims/Yin_C_A1256_v1.md#argument) establishes the full [statement](../../claims/Yin_C_A1256_v1.md#statement) for a fixed faithful normal semifinite reference trace.
The inspected file had Git blob hash `3778b97665a1fcf90b58043bc9ef34874156a828`.
I reviewed it for Yin as an isolated agent with no role in developing the proof.
I formed my initial findings from the statement, argument and necessary inputs before consulting assessment rows and the earlier findings [R1206](Yin_R_A1206_v1.md#finding) and [R1204](Yin_R_A1204_v1.md#finding) on the inputs.
This review makes no Task completion judgment.

### Representation and inverse

In C1255 the distance to the closed subspace gives a bounded form even when the allowed fitting vectors have nondense first components.
The finite vector tests recover each right square by taking a supremum, and \(h^{1/2}e_i^{1/2}\) for finite reference approximants \(e_i\uparrow1\) recovers the value at \(h\) by normality.
Thus order reflection applies without a semifiniteness assumption on \(\psi\).
In the trace GNS space adjunction is already isometric on the entire initial ideal, so its extension is the modular conjugation.
Right multiplication by \(u\) is \(J\pi_\tau(u^*)J\).
It preserves the cost under the simultaneous substitution because \((au)(au)^*=aa^*\), with traciality needed only on the reference side.
Polarization and density therefore put the representing contraction in the commutant of all right multiplications.
The commutant theorem identifies this algebra with \(\pi_\tau(\mathcal M)\), and faithfulness transfers the order in both directions.

Each regularized map in (2) is a normal weight by the trace identity.
Monotonicity in \(n\) allows a common index in sums, and the supremum over \(n\) commutes with the supremum over an increasing net of positive inputs.
At each fixed \(n\), completing the square leaves the coefficient \(d_n(1+d_n)^{-1}=d/(1+1/n)\).
This bounds every cost from below before the infimum is taken.
For \(a=(1-d)y\) the regularized penalties increase to \(\tau(y^*d(1-d)y)\), since \((1-s)^2g_n(s)\uparrow s(1-s)\) even at \(s=1\).
The residual supplies \(d^2\), giving equality for this single admissible \(a\).
This checks surjectivity without interchanging an infimum and a supremum.

### Endpoints, covariance and the centralizer

All \(d_n\) have kernel projection \(z\), so faithfulness of \(\tau\) gives the asserted vanishing projections.
The bound \(d_n\ge n q\) forces infinite value when \(qhq\ne0\) and thus forces \(aq=0\) in the finite left ideal.
Conversely \(p_n d_j p_n\le n p_n\) uniformly in \(j\) puts \(E p_n\) in that ideal.
Separate ultraweak continuity gives \(\mathcal M p_n\) in its ultraweak closure, and bounded strong convergence gives \(\mathcal M(1-q)\).
The condition \(aq=0\) is weak operator closed, so both closures have this value.
Here weak means weak operator.
The density and zero tests of C1253 consequently give semifiniteness and faithfulness, including the extreme cases \(d=0,1\).

The two positive constants bounding \(1+(c-1)s\) yield cofinal decreasing regularization parameters, also at \(s=1\).
Pulling the trace back through \(\alpha\) accounts for the factor \(c\) and puts \(\alpha^{-1}d\) in its argument.
Inner conjugations then detect centrality of \(d\) for traces, and central \(d_n\) give the converse termwise.
For a faithful normal semifinite weight, right invariance of the finite left ideal under \(u,u^*\) gives both multiplier inclusions on the span of \(y^*x\).
The cyclic equality there follows from conjugation invariance.
In reverse, the multiplier conditions make that span invariant under both conjugations, so positive elements of infinite value stay outside it.
This verifies the unitary test, and the two von Neumann algebras with these same unitaries coincide.

In the example the two densities have the same commutant and both dominate the identity.
A nonzero finite-dimensional reducing subspace would give an eigenvalue of multiplication by \(1+t\), impossible since every level set has measure zero.
Thus every nonzero positive element of the common centralizer dominates a positive multiple of an infinite-rank projection.
Both restrictions agree there, and C1253 (3) evaluates all systems over that algebra using only those restricted values.
Averaging \(1+t\) and \(2-t\) on the first half interval gives the distinct rank-one values \(5/4\) and \(7/4\).

### Sources and comparisons

I verified the cited statements and their applicability and found no unresolved attribution at this scope.
I accepted established external inputs without re-auditing their foundational proofs.
Hiai's lectures, arXiv v1, pp. 3–5 and 63–64, give the representation and weight conventions, finite approximants and vector decomposition used here.
Finite subsums in Theorem 7.2 work simultaneously on the finitely many diagonal entries in C1253.
The first identity in (B) on p. 64 agrees with Blackadar's author revision of 8 February 2017, III.4.3.2, and is unaffected by the exponents in the next identity.
Blackadar III.2.2.22 gives the finite ideal criterion, and III.4.6.1–2 gives the multiplier test under exactly the stated hypotheses.
Hiai's [Lemma 9.1(2)](../../literature/pdf/Hia20--arxiv-v1.pdf#page=81) also states the unitary characterization derived here.

For \(q=0\), \(A=d/(1-d)\) is densely defined and affiliated, and \(g_n(d)=\frac{n}{n+1}A(1+A/(n+1))^{-1}\).
This matches Hiai (9.3) and Proposition 9.3 for a trace, whose centralizer is the entire algebra.
The trace discussion following Theorem 9.7 on pp. 87–88 and Lemma 11.2(1) on pp. 102–103 concern semifinite normal weights.
The latter is stated on the semifinite crossed product in that section.
Neither comparison supplies the case \(q\ne0\).
For the finite tracial state, \(C(I+C^*C)^{-1}C^*=CC^*(I+CC^*)^{-1}\) verifies the factor of two in C1078 (2) at empty background.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1256_v1.md#statement) | All normal weights relative to the given trace, order, inverse, endpoints, trace and centralizer criteria, example and covariance. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1256_v1.md#argument) | Whole argument including both fitting bounds, finite left ideal closures, scaling, automorphisms, centralizer and restricted observations. |
| [Finding](#finding) | [C1255](../../claims/Yin_C_A1255_v1.md#decision-reviewed-bounded-weight) | Bounded fitting form, inverse and order reflection for arbitrary normal weights. |
| [Finding](#finding) | [C1253](../../claims/Yin_C_A1253_v1.md#decision-reviewed-weights) | Finite ideals, density and faithfulness criteria, normal approximation and the two observation formulas on the centralizer. |
| [Finding](#finding) | [Hia20 U002](../literature/Hia20/Yin_U002.md#hia20-u002) | Trace GNS space, faithful normal left action, Tomita core and polar decomposition. |
| [Finding](#finding) | [Blackadar III.4.3.2](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=322) | Modular conjugation and the commutant, printed p. 314. |
| [Finding](#finding) | [Blackadar III.4.6.1–2](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=329) | Fixed-point algebra and both conditions on the finite span, printed p. 321. |
| [Finding](#finding) | [Hiai (B)](../../literature/pdf/Hia20--arxiv-v1.pdf#page=64) | First identity in the commutant theorem and the trace GNS setting. |
| [Finding](#finding) | [Hiai (9.3)](../../literature/pdf/Hia20--arxiv-v1.pdf#page=83) | Comparison of regularizers and Proposition 9.3 when the spectral mass at one vanishes. |
| [Finding](#finding) | [Hiai Lemma 11.2(1)](../../literature/pdf/Hia20--arxiv-v1.pdf#page=102) | Semifinite trace density comparison on pp. 102–103. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#what-the-points-are) | Empty-background normalization in the bounded finite tracial case. |
