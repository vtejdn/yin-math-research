---
author: Yin
---

# Independent review of the reduced graph law and the scaling groups

## Finding

At 2026-12-20T02:02 UTC I independently reviewed for Yin the [C839 v1 proposal](../../claims/Yin_C_A0839_v1.md#decision-initial) registered at 2026-12-20T01:55 UTC.
I worked in a separate agent context and took no part in development or repair.
I received the fixed statement and argument, their mathematical inputs, the applicable rules and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my findings from the argument and its inputs before consulting the earlier reviews of those inputs.
I saw no prior verdict on C839, development discussion or author defense.

**All three parts follow at the stated scopes.**
The graph assertion specifies the reduced law, and the smaller algebraic presentations require the stated qualification about the image.
All three group models have integral regular ranks over \(\mathbb C\).
The finite omitted logarithms and their full-output limits hold over \(\mathbb C\) for the two Baumslag–Solitar families and over \(\overline{\mathbb Q}\) for \(G_{\rm sc}\).
This verifies a graph construction and applications for (A6).
It leaves the general integrality problem and the completion criteria of A0009 outside the finding.

### The algebraic presentation and the trace

The \(L^2\)-projection respects both \(D\)-actions and the involution.
Testing on spectral projections below zero and above \(K\) gives the claimed bounds, also in matrix amplifications.
The trace pairing detects each element and preserves bounded increasing limits, giving the faithful normal expectations.

On a fixed sequence of vertices the positive Gram form is balanced over \(D\).
Inserting \(a^*a\le\|a\|^2 I\) in the Gram matrix proves the action bound.
The elementary matrix coefficients are normal by induction through the expectations, and boundedness extends this to the completed space.
If the form vanishes, normality on the shorter space gives \(s(G)\xi=0\).
Faithfulness of the matrix expectation gives \(x(I-s(G))=0\).
Thus the same projection can be transferred from the row to the column by algebraic balancing, where each resulting component vanishes by the shorter-length assertion.
This proves definiteness before completion, including the empty word with its faithful trace.

The two decompositions with first factor \(N_i\) give the same left \(D\)-action.
A generator at either end of a centered word of length at least two can absorb at most one letter, leaving a nonempty centered word in each term.
The remaining lengths give cyclicity by the vertex traces.
Applying a sum in reduced form to the empty word recovers its algebraic tensors, so zero norm implies zero in the presentation.
The commuting right action has cyclic trace vector, which gives faithfulness on the closure.
Each trace-preserving vertex representation is normal, also seen by comparing the trace of the supremum of an increasing bounded net with that of its image supremum.
At each subsequent edge the previous algebraic image contains the entire incident von Neumann edge algebra.
The same is true of the common diagonal in the matrix construction, so the support projections used in balancing remain available at every step.

In the corner, \(e_{12}f_{21}\) has both supports \(p\) and carries the first diagonal incidence to the second.
The normalized trace of \(p\) is \(1/2\).
The two off-diagonal \(f\)'s are recovered from the \(e\)'s and the corner unitary, while conjugation by \(\operatorname{diag}(1,v)\) sends the formal second matrix factor to one with the required common diagonal and sends \(e_{12}f_{21}\) back to \(v\).
This checks both directions of the algebraic identification.
For signs \(+,-\) the intervening diagonal block uses \(\theta_0\), and for \(-,+\) it uses \(\theta_1\).
Equal signs give off-diagonal blocks.
Absorbing diagonal expectations at the ends leaves at least one centered letter of the second factor, even after testing against an arbitrary vertex element.

Between consecutive crossings of the removed edge in opposite directions a nonempty intervening path is closed at the incident vertex.
Its zero vertex expectation implies zero edge expectation by the trace pairing.
An empty intervening path uses exactly the required centering.
For a separating tree edge, a closed path crossing it has at least one excursion in the other component which survives both end expansions.
This proves the induction, including loops and paths avoiding the removed edge.
At a reversal the expectation term shortens the path and the centered term removes that centering obligation, proving uniqueness.
The tree change telescopes on paths and recovers \(w_x w_y^*\) along the old tree, hence each \(w_x\) and all original generators.
For group elements the expectation is the subgroup indicator times the element.
A positive-length reduced word has zero trace and cannot represent the identity, so the resulting group trace is canonical.

### Smaller algebras and recovery of the law

The nonzero square-zero matrix and zero have identical squares and cubes, so the two polynomial representations agree on both edge generators as algebra maps.
In any bounded star representation the two selfadjoint elements have equal cubes and hence equal real cube roots of that common cube.
In the mixed traces the regular component retains positive weight for every \(0\le t<1\).
There \(a^{-1}b\) is Haar and \(\log|1-z|\) has integral zero by the integrable sine double-angle calculation.
The diagonal component gives only a zero singular value.
Thus the nullity is \(t\) and the omitted logarithm after scaling by \(\exp(1)\) is \(1-t\), also for the commuting example.

The regularized logarithm has a convergent expansion for \(\epsilon>\|L\|\).
In the specified coefficient of the \(k\)-th Gram moment each conjugated diagonal variable forces its own forward variable, then the next row.
There are \(k\) starts under summed trace, including one when the two entries coincide at \(k=1\).
Distinct variables allow repeated letters and identities, so every word in every finite selection of marked elements is recovered.
The resulting tracial isomorphism preserves spectral projections, kernels and the compressed perturbations, hence the normal variations as well as the singular laws and potentials.

For complex-linear derivations into a given bimodule, the edge equalities and the two inverse relations give exactly the displayed compatibility and inverse formulas.
The Leibniz rule then annihilates the ideal of relations.
The universal differential bimodule represents these maps, and descent to an image requires annihilating the additional kernel for coefficients in an image bimodule.

### Rank, integrability and the order of the limits

In \(\mathrm{BS}(1,2)\) the translation realizes an infinite-order \(b\), giving Haar law in the regular trace.
Doubling preserves that law and height gives the canonical vanishing at nonzero degree.
For positive generic rank a nonzero maximal minor has only finitely many circle zeros.
Its integrable logarithm bounds the logarithm of the product of the positive singular values below almost everywhere.
Rank zero contributes zero.

For every \(m\ge1\) the incident subgroup for edges leaving a fixed coset is \(\langle a^{2m}\rangle\), and at the other end it is \(\langle a^m\rangle\), since \(a^{2m}u=ua^m\).
Thus immediate backtracking is exactly an HNN reduction.
A reduced circuit would give a positive-length word in the vertex group, contrary to zero vertex expectation.
The kernel of the affine action meets every conjugate vertex stabilizer trivially.
A nontrivial subgroup of that kernel acts freely without inversions, so path lifting identifies it with the loop group of the quotient graph.
An edge outside a spanning tree gives signed traversal number one on a loop closed along the tree.
The other cases give a nonzero slope exponent or a nonzero finitely generated dyadic translation group, each with infinite cyclic image.
This proves local indicability, so [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) with [R456](Yin_R_A0456_v1.md#finding) supplies the actual division ring and determinant class including singular rectangles.
Elimination over that ring preserves affiliated rank.

For \(G_{\rm sc}\), \(t=u^{-1}\) gives exactly \(r=1,s=2\) in [C382 v9](../../claims/Yin_C_A0382_v9.md#scaling) with [R316 v2](Yin_R_A0316_v2.md#separable-graph-kernel-finding).
The two cyclic subgroups are separated by congruence reductions and \(\operatorname{diag}(2,1,1)\) induces the required commensuration.
This gives regular integer ranks independently of the cyclic intersection calculation.
In [C454](../../claims/Yin_C_A0454_v1.md#statement) with [R396](Yin_R_A0396_v1.md#sofic-descent), the rank closure contains \(D_V\), and its intersection with the cyclic affiliated algebra is \(\mathbb C(b)\).
The reverse inclusion for \(D_V\) follows since nonzero Laurent polynomials have affiliated inverses there.
The element \(I+3E_{13}\) lies outside the first cyclic copy, so conjugation by \(u\) gives zero vertex expectation and cannot preserve all of \(V\).

The same change of letter matches [L88 v2](../../ledger/Yin_L_A0088_v2.md#soficity) and [R313 v2](Yin_R_A0313_v2.md#positive-comparison-finding).
The congruence quotients separate \(V\), intervals tile the infinite cyclic subgroup, and squaring is injective there.
For each fixed algebraic matrix the permutation models therefore give moment convergence with a common norm bound.
After clearing denominators the lowest nonzero characteristic coefficient of each Gram matrix has absolute value equal to the product of positive eigenvalues, including the empty product.
Every conjugated matrix has bounded norm by the finite expression, even when the embedding does not commute with the adjoint.
Degree \(O(h)\) then bounds every conjugate coefficient by \(\exp(O(h))\).
The nonzero integer field norm gives the opposite exponential bound, so square roots and removal of the fixed denominator cost only a bounded amount after dividing the sum trace by \(h\).
The continuous majorants decrease to the omitted logarithm because \(\log(c)/c\) increases on \((0,1)\).
Weak convergence at fixed \(c\), then monotone convergence after subtraction from a common upper bound, give finiteness without assuming convergence of unregularized model determinants.

For all \(\mathrm{BS}(m,2m)\) and for \(G_{\rm sc}\) the split height map gives the cyclic extension of its full kernel.
Conjugation and the common unitary shifts preserve the indicated coefficient fields.
Kernel matrices have the same spectral laws in the group by trace-preserving inclusion, so the window ranks are integral and the required window logarithms are finite at each fixed size.
In [C836](../../claims/Yin_C_A0836_v1.md#decision-reviewed-two-windows) with [R790](Yin_R_A0790_v1.md#finding), (2) bounds the nonnegative integer difference of rank increments by \(d\,r(M)/n\).
For \(n>d\min(p,q)\) both increments must therefore equal \(r(M)\).
Equation (7) transfers finiteness from the Laurent base in the ascending case, and (6) applies to all three cases with a finite preceding full-output value.
This includes zero matrices and \(d=0\).
The proof needs no prior uniform logarithmic lower bound as the window size grows.

### Source coverage

I found the source identifications adequate at these uses.
I checked [Fima and Freslon, Section 6](../../literature/pdf/FF14--arxiv.pdf#page=32), pp. 31–35, including the reversal condition, Example 6.5 and Propositions 6.6, 6.8 and 6.9.
The modular compatibility is automatic for traces.
In [Ueda, arXiv v4, Proposition 2.1](../../literature/pdf/Ued08--arxiv-v4.pdf#page=3), pp. 2–4, identify \(D\) with \(\theta_0(D)\) and use \(\theta_1\theta_0^{-1}\).
The source unitary \(f_{12}e_{21}\) is the adjoint of the one here.
These sources identify the reduced constructions, with algebraic faithfulness checked separately above.

I compared the tree argument with [DW13, Section 3.3](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) and [Corollary 3.20](../../literature/pdf/DW13--arxiv-v3.pdf#page=31), the arithmetic vertex with [JZ19, Corollary 1.2(4)](../../literature/pdf/JZ19.pdf#page=5), and the soficity application with [CD11, Corollary 3.6](../../literature/pdf/CD11.pdf#page=14) and its [endpoint correction](../literature/CD11/Yin_U001.md#hnn-soficity).
I checked the determinant attribution in [C347](../../claims/Yin_C_A0347_v1.md#logarithmic-tails-for-roots-of-all-powers) against [Knebusch, arXiv v2, Definitions 2.3 and 2.5 and Theorem 4.4](https://arxiv.org/pdf/0804.0530#page=6), pp. 3 and 6.
Only the first-power finiteness bound enters here, proved directly in C839.
I used [R786](Yin_R_A0786_v1.md#finding) for the unchanged cyclic coefficient comparison in C832.
I reused the other indicated findings at their checked scopes and accepted their established external inputs without a fresh audit of the underlying source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0839_v1.md#statement) | All three parts, tree and image qualifications, all matrix sizes, groups and coefficient fields. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0839_v1.md#argument) | Whole proof, including algebraic faithfulness, path reductions, examples, differential maps, rank inputs, sofic estimate and full-output limits. |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Trace inclusions, canonical height law, shifts and (1), (2), (6), (7) at the integral grid. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Actual complex division closure and finite omitted logarithms in the locally indicable case. |
| [Finding](#finding) | [C382 v9](../../claims/Yin_C_A0382_v9.md#decision-reviewed-separable-graph-kernel) | Regular complex ranks in the scaling specialization with exponents one and two. |
| [Finding](#finding) | [L88 v2](../../ledger/Yin_L_A0088_v2.md#soficity) | Soficity of this HNN group, with the reversed stable letter. |
| [Finding](#finding) | [R313 v2](Yin_R_A0313_v2.md#positive-comparison-finding) | Independent coverage of the CD11 application only. |
| [Finding](#finding) | [C454](../../claims/Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Descent at the infinite cyclic subgroup of the sofic vertex and the fraction field identification. |
| [Finding](#finding) | [C347](../../claims/Yin_C_A0347_v1.md#logarithmic-tails-for-roots-of-all-powers) | First-power determinant bound as comparison, with zero padding and summed trace. |
| [Finding](#finding) | [C832](../../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Finite cyclic coefficients and identification of the generated tracial algebras. |
| [Finding](#finding) | [Ueda](../literature/Ued08/Yin_U001.md#ued08-u001) | Proposition 2.1, the amplified model, normalization and incidence convention. |
| [Finding](#finding) | [Fima and Freslon](../../literature/pdf/FF14--arxiv.pdf#page=35) | Section 6, the reduced trace prescription and the decomposition by edge steps. |
