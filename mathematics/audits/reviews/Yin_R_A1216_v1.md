---
author: Yin
---

# Independent review of the optimal error of comparison through a trace

## Finding

At 2026-12-22T09:36 UTC I found that the [argument of C1265 v1](../../claims/Yin_C_A1265_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1265_v1.md#statement).
I inspected Git blob `4c1b772c0c53ae833a43dbdfe9f7436964b0f4a0` for Yin as an isolated agent with no role in developing the proof.
I formed my initial findings from the statement, argument and necessary inputs before reading the assessment rows and the earlier reviews of C1256 and C1264.
I make no Task completion judgment.

### Projection tests and the central decomposition

The partial isometry from \(q\) to \(p\) incurs the finite cost \(\psi(q)\).
Each admissible triple bounds the error on all contractions with finite source cost, so an infinite projection supremum already forces both equalities in (1).
On disjoint central summands one can realize any finite collection of pairs simultaneously, preserving orthogonality when required.
This gives the bound on the sum of the local suprema even for an uncountable partition.

A nonzero positive element of finite \(\psi\)-mass in \(1-z\) would have a nonzero spectral projection of finite mass there.
Thus an admissible \(x\) vanishes on \(1-z\), where the trace taking infinite value off zero satisfies both inequalities.
Semifiniteness of \(\psi\) excludes this summand by the finite positive approximants to the unit.
Within \(z\), the join of the central supports of the Murray–von Neumann finite projections gives precisely the stated semifinite summand, since a nonzero central intersection restricts the corresponding projection to a nonzero finite projection.

In the type III part every remaining nonzero central summand of \(z\) meets a finite-\(\psi\) projection and hence contains one by central restriction.
The defect \(a\) of the isometry in that projection has orthogonal equivalent translates, with tail projections \(t_n\downarrow0\) of mass tending to zero by finiteness on \(e\).
On \(w=c(a)\), maximality exhausts \(w-t_n\) because each nonzero remainder admits a nonzero subprojection subequivalent to \(a\).
A finite sum of pieces uses only finitely many distinct translates in \(t_n\), giving an orthogonal partner and hence a unitary exchange.
Normality first gives \(\varphi(w-t_n)\le d_w+\psi(t_n)\), then \(\varphi(w)\le d_w\), including infinite mass.
The converse is immediate from \(p\le w\).
This verifies (3) and boundedness of the correction on the type III part of \(z\) at finite error.

### Joint estimate for the two cuts

The maximal matching argument leaves remainders with disjoint central supports.
Restriction and disjoint sums give the largest central projection of subequivalence.
For equivalent finite-\(\tau\) projections the join has finite trace by the polar decomposition in the argument.
Within that join, the complements have equal trace after every central restriction, so comparison and faithfulness give equivalence.
Extending by the identity outside the join gives a unitary in the prescribed corner.
This justifies placing the larger copy around the smaller projection in either direction of (5).

C1256 applies to both normal weights even if their finite ideals are not dense.
The pairwise minima of its regularizers with the bounded truncations increase to each respective family when the other index tends to infinity, including at the infinite endpoint.
The \(Q_t\) have full combined central support because a central complement would carry only infinite \(B\) and thus no nonzero finite-\(\psi\) projection.
Off the join of the \(z_t\), a nonzero finite-\(\tau\) projection \(q\le Q_t\) would have copies in every \(P_b\) for rational \(b>t\).
The resulting lower bound \((b-t)\tau(q)\) contradicts finite error.
Consequently the increasing rational cuts define a central \(c\) with no infinite spectral part.
The strict inequalities defining each block in (5) avoid any decision about comparison at equality.

After central comparison of \(p,q\), the two matching estimates leave nonnegative margins of at least \((b-a)\tau(q)\) and \((b-a)\tau(p)\), respectively, over the common right side.
The source is always under a bounded cut of \(B\) and has finite trace.
When \(B=LA\) with \(L\ge1\), \(P_s Q_s=0\) at each common threshold, including \(Q_0=0\).
This verifies orthogonality in both estimates and in the preceding contradiction.

For \(p\le P_b\) the compressed spectral identity holds since \(A=b+(A-b)_+\) on that cut, with the finite term \(b\tau(p)\) removable after taking traces.
The identity on \(Q_a\) works in the same way.
Neither calculation needs commutation of the subprojection with the density.
Independent increasing finite-trace approximations thus recover both masses in (6) from a single bound.
The dyadic endpoints approach \(c\) from the required sides even at dyadic values and zero.
Summing on their joint central level sets and using monotone convergence separately with \(A\) and \(B\) gives (7).

Centrality and the absence of an infinite spectral part make \(\tau_c\) a normal semifinite trace by C1256.
The two positive differences have finite mass by (7), so their weights extend to bounded normal positive functionals.
The two scalar comparisons in the respective commuting calculi give the required orders.
The total mass bound on all summands closes (1) with attainment.
Diagonal repetition gives the lower bound in (2) also for infinite error, and summing the trace identities over all matrix entries verifies the upper bound with both masses scaled by \(k\).

### Finite ideals

The tests used here are the four numbered equivalent conditions of C1264.
Its separate requirement of monotone recovery characterizes traces.
Adjoint invariance makes \(x\mapsto\varphi(xx^*)^{1/2}\) finite on the complete ideal with its sum norm.
It is lower semicontinuous there since sum norm convergence implies operator norm convergence of the adjoints.
The closed sublevel bound can be squared using \((s+t)^2\le2(s^2+t^2)\), yielding one finite \(L\ge1\) for both terms.
Equation (1) then supplies (4) with a semifinite trace.
The two bounded corrections give both inclusions of the finite ideals, and equality with a trace ideal implies adjoint invariance.
Semifiniteness gives \(z=1\) in (3) at every such scale.
At scale one and zero error the two orders give equality with the trace, and a trace itself has zero error.

### Inputs and attribution

I found no unresolved source issue in these uses.
I checked the arguments of C1256 and C1264 at the indicated interfaces and their coverage in [R1207](Yin_R_A1207_v1.md#finding) and [R1215](Yin_R_A1215_v1.md#finding).
Restoring each initial assessment selector and omitting the later decision reproduces the respective reviewed blob hash.
The density representation, endpoints, scaling and trace test require only a faithful normal semifinite reference trace.
C1264 gives the ideal criterion without faithfulness or countable decomposability, and its exhaustion result applies in every corner of the reference trace.

I checked [Hiai, arXiv v1, p. 5](../../literature/pdf/Hia20--arxiv-v1.pdf#page=5) and [Definition 7.1 and Theorem 7.2, pp. 63–64](../../literature/pdf/Hia20--arxiv-v1.pdf#page=63) against the stated trace, type, ideal, approximation and normality conventions.
I accept these established inputs at statement and applicability level without a new audit of their original proofs.
For attribution of the projection facts proved locally I also checked Blackadar's author revision of 8 February 2017.
[III.1.1.1–5](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=244) and [III.1.1.10](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=246) give addition, the join identity, central supports and generalized comparability for arbitrary von Neumann algebras.
[III.1.3.2](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=250) gives the defect translates and [III.1.3.8](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=252) gives cancellation inside a finite projection, applicable to the finite-trace join.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1265_v1.md#statement) | Both equalities, finite attainment and semifinite choice, proportional orthogonality, amplification, type III and finite corner criteria. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1265_v1.md#argument) | Whole proof including comparison, central splitting, defect translates, rational thresholds, simultaneous matching, limit passage and ideal implications. |
| [Finding](#finding) | [C1256](../../claims/Yin_C_A1256_v1.md#decision-reviewed-bounded-densities) | Densities including infinite endpoints, scaling, centrality and semifiniteness for the minimizing trace. |
| [Finding](#finding) | [C1264](../../claims/Yin_C_A1264_v1.md#decision-reviewed-corner-convergence) | Exhaustions, completeness, closed sublevels and equivalence of adjoint invariance with the finite corner tests. |
| [Finding](#finding) | [Hia20 U001](../literature/Hia20/Yin_U001.md#dominated-normal-functionals) | Normal weights, finite ideals, lower semicontinuity and increasing finite positive approximants to the unit. |
| [Finding](#finding) | [Hiai, Section 1.4](../../literature/pdf/Hia20--arxiv-v1.pdf#page=5) | Type III, central criterion for semifiniteness and existence of a faithful normal semifinite trace. |
