---
author: Yin
---

# Simultaneous tracial embeddings for all choices in C1299 v1

## Finding

I find the full [statement](../../claims/Yin_C_A1299_v1.md#statement) proved by the [argument](../../claims/Yin_C_A1299_v1.md#argument) in the revision registered at 2026-12-22T19:25 UTC.
I performed this initial independent review for Yin at 2026-12-22T19:29 UTC as an isolated agent with no role in developing the proof.
I read the statement and argument, the specified inputs and their source passages, and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I received no development discussion, author defense or prior review finding on this claim.
This finding addresses the comparison theorem alone and gives no determinant bound or Task completion verdict.

### Trace and free products

In [C1279](../../claims/Yin_C_A1279_v1.md#inclusions-and-a-repeated-diagonal) the tracial Hilbert space argument uses only trace preservation on the generating star algebras.
Here the block carrying \(\mathcal B_j\) occurs just once.
Even for an arbitrary bounded sequence on that entire block and the unchanged positions, the trace against products on the remaining positions factors at each index and hence in the ultralimit.
The commuting copies thus have exactly the tensor product Gram matrices.
The resulting unitary on the cyclic spaces intertwines left multiplication, and faithfulness and normality identify the generated von Neumann algebras.
This gives the natural maps in (1) without requiring any lift of the given inclusions of \(\mathcal N\).

Write \(D\) for the common base, \(P_s\) for a factor, \(E\) for the expectation to \(D\) and \(E_s'\) for the expectation to \(P_s\).
At each induction step the base maps are normal unital trace-preserving inclusions by the preceding instance of (2), so the factor expectations onto \(D\) are faithful and normal.
For \(a\in P_s\) and arbitrary bounded \(x\) in the free product, \(EE_s'=E\) and bimodularity give
\[
   \tau_D E(ax)=\tau_{P_s}(aE_s'(x))
      =\tau_{P_s}(E_s'(x)a)=\tau_D E(xa).
\]
Generation and normality extend this trace identity to all \(a\).
Faithfulness and normalization follow from those of \(E\) and \(\tau_D\).
Under the stated inclusions into larger factors, adjacent letters in the same factor can first be multiplied.
For an alternating word the fully centered term has zero expectation in both products, and each other term shortens by absorbing a base coefficient.
The expectations therefore agree under the base embedding on all words, giving equality of scalar moments and a normal embedding by the same cyclic space argument.
Normality then gives the identity of expectations on the whole smaller product.

### Induction and the expectation square

At \(p=0\) each finite collection belongs to one stage of the directed union.
The consistent vector trace extends normally, remains tracial by separate weak operator continuity of the vector pairings, and is faithful since right multiplication has a cyclic vector and commutes with the left action.
Relabeling preserves finite joint moments, and the factored trace with a fresh position extends by normality.

At step \(p\) the finite approximants in the square exist by generation and the tensor description on the left.
One can swap the finitely many used positions of \(T\setminus V\) with distinct matching positions of \(V\) unused by either approximant.
The induced unitary fixes \(\xi_0\) and takes \(\eta_0\) into the upper left space.
It need not fix \(\xi\).
The displayed bound in the argument tends to zero since the approximants to \(\eta\) have bounded norms.
Consequently the component of the upper right space orthogonal to the upper left is orthogonal to the lower left.
The upper left lies in both spaces, so the two projections agree on the upper right.

This supplies the required expectation identity for each factor before passing to step \(p+1\).
Every injection factors through a bijection onto its image followed by an inclusion, and the image still contains infinitely many positions of each type.
Generation gives compatibility of the maps under composition.
For a fresh \(h\), (2) at step \(p\) applies with each alternative label already present, so \(\mathcal N_h\) commutes with both embedded factors.
The larger base expectation takes the smaller product into the smaller base, where the trace against \(\mathcal N_h\) factors by (2) at step \(p\) and the separate new tensor factor.
Bimodularity therefore gives the same factorization for the smaller product, establishing (2) at the next step.

Changing the newest choice identifies the full old block tensored with \(\mathcal N\) by amalgamation.
Changing an earlier choice keeps the newest position as a fixed position in the selected factor.
At each change outside \(E\), the algebra in (1) is contained in the algebra identified for that single change, by the natural tensor inclusions.
This proves simultaneous agreement, including \(E=\varnothing\), and the starting construction also covers \(F=\varnothing\).

### Affiliated operators

Normality preserves the polar and spectral data used for the extensions.
To check the convergence on cuts in C1279, let \(x_n,y_n\) denote truncations by the spectral projections of their absolute values on the right at \(n\).
The traces of the right supports of \(x-x_n,y-y_n\) tend to zero.
Left and right supports have equal trace, so the support trace of
\[
       xy-x_ny_n=(x-x_n)y+x_n(y-y_n)
\]
is bounded by the sum of those two tail traces, using the left support for the first term and the right support for the second.
The bound for sums is immediate.
Comparison with the truncations of the result thus costs vanishing support trace also after embedding, since the bounded differences retain their support traces.
This verifies preservation of the affiliated operations and agreement on (1).
The alternating sum cancels in pairs differing at the specified position, with no expectation applied to an unbounded term.

### Source completeness

I found the source support adequate for these uses.
I checked the undated 338-page Anantharaman–Popa draft at [Theorem 9.1.2 and Remark 9.1.3](../literature/AP18/readme.md#expectation-as-orthogonal-projection), printed pp. 139–140, including the identification of the trace-preserving expectation with orthogonal projection on bounded inputs.
I also checked the tracial background in that edition at [Theorem 2.6.1](../../literature/pdf/AP18.pdf#page=52), [Propositions 5.1.3–5.1.4](../../literature/pdf/AP18.pdf#page=72), [Proposition 5.4.1](../literature/AP18/readme.md#tracial-ultraproducts) and [Proposition 7.2.3 through Theorem 7.2.8](../../literature/pdf/AP18.pdf#page=109) for the normal representations, product trace, tracial ultraproduct and affiliated operations used here.
I checked [Giorgetti–Yuan, arXiv:1712.09311v1, Appendix A](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra), pp. 30–32, specifically Definition A.1, the existence conclusion after Proposition A.2 and Proposition A.3.
These allow arbitrary von Neumann algebras with the common unital base and faithful normal conditional expectations and give the factor expectations used above.
I accept these external statements at their checked scope without a full review of the original proofs.
The inclusions of smaller free products were checked in the local argument independently of the isomorphism assertion of Lemma A.1.
C1290 and C1006 serve as comparisons only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1299_v1.md#statement) | All finite assignments with the common additional sequence, agreement on (1), affiliated operations and cancellation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1299_v1.md#argument) | Whole proof, including amalgamation and the inclusions of smaller products, the expectation square, induction, relabeling and affiliated extensions. |
| [Finding](#finding) | [C1279](../../claims/Yin_C_A1279_v1.md#inclusions-and-a-repeated-diagonal) | Tracial representations, normal tensor inclusions and passage to affiliated operators only. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#expectation-as-orthogonal-projection) | Theorem 9.1.2 and Remark 9.1.3 for unital tracial inclusions and the square of projections. |
| [Finding](#finding) | [GY19](../literature/GY19/readme.md#the-two-factors-and-the-common-algebra) | Appendix A of arXiv v1, construction, freeness, generation, normal inclusions and compatible expectations. |
