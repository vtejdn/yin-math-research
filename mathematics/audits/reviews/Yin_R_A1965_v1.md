---
author: Yin
---

# Independent review of the common algebra and simultaneous inversion in C1998 v1

## Finding

At 2026-12-26T19:45 UTC I found the full statement and argument of [C1998 v1](../../claims/Yin_C_A1998_v1.md#decision-initial), dated 2026-12-26T19:43 UTC, correct at the stated scope.
I reviewed for Yin as an isolated agent with no role in the proof's development.
I formed my findings from the fixed mathematics, the relevant contract and the necessary source passages, without development discussions, drafts, defenses or prior verdicts on C1998.
I then checked the selected decisions and review coverage of the three direct dependencies.
The [C541 comparison](../../claims/Yin_C_A0541_v1.md#scope-of-the-comparison) and [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) give context only.
The result constrains the actions on a selected list and leaves both an upper bound on the original list length and the deletion question unresolved.

### Pair estimates for the entire algebra

In [C1996](../../claims/Yin_C_A1996_v1.md#enlarging-the-test-projections-while-keeping-the-maximizers) the maximization takes place with the original kernel fixed in the two free enlargements.
The largest maximizer is fixed by both shifts and lies in the original factors.
Passing to least supports preserves the kernel and retains maximality.
Comparison with the full pair loses at most \(2/m\) in product trace, which leaves positive trace by \(m>2/\delta\).
In particular (6) of C1996 holds on all enlarged subprojections of the two supports, independently of any later choice of actions.

For any compatible family, applying \(1-P_{ij}\) on the opposite leg to the equality on \(q_{ij}\) shows that the kernel of \((1-P_{ij})x\) contains \(P_{ij}\) by minimality.
The target calculation is identical, and vanishing on one support forces vanishing on the other.
Joins are invariant by kernel containment, and meets by range containment.
The opposite action reverses products, so commuting the two legs gives (3) for ordinary products of families.
For \(P=\pi^{\rm op}\) the source map is the quotient \(v\mapsto\pi v\), since \(\pi X(1-\pi)=0\), whereas the target map is inclusion.
This proves compatibility under repeated restriction and embeds intertwiners of the cuts into the original kernel by composition.
It preserves individual matrix ranks in the scalar case and rules out any diagonal solution other than zero.

For nonzero corresponding actions of normalized ranks \(r_x,r_y\), relative inversion on their initial supports and the two cut estimates bound the rank on \(q_{ij}\) below by \(\max(r_x,r_y)/m\).
The product of final supports has trace \(r_xr_y\), giving both lower bounds \(1/m\).
These traces use the original sizes, so the summed ranks are at least \(d_j/m,e_i/m\).

For an invariant \(D\le S_{ij}\), lift any \(k\) independent restrictions on \(S_{ij}\) killing \(D\).
Their opposite restrictions are independent by equality of the two kernels of restriction on the family algebra.
The [small free projection test](../../claims/Yin_C_A1996_v1.md#separating-independent-actions) applies to these affiliated entries.
The common left factor with affiliated inverse preserves independence and makes the entries bounded.
The positive definite scalar Gram matrix then gives a column with initial support of trace \(kt\) under \(P_{ij}\) for some sufficiently small \(t>0\).
On \(q_{ij}\) the column has rank at least \(kt/m\) and factors through \((S_{ij}-D)\otimes p_t\), where \(p_t\) is the single free projection of trace \(t\).
Canceling \(t\) proves (8), first giving finiteness at \(D=0\).
For a previous join \(S\), the kernel of restriction from the enlarged join to \(S\) injects on \(S_{ij}\) into the actions vanishing on \(S\wedge S_{ij}\).
The resulting trace differences telescope by the projection dimension formula, giving the vertex bound \(m\) on either leg.
A nonzero restriction on the join is nonzero on some constituent, so the rank bound survives.

### Uniform choice and extension

The four components of the color of an \((m+1)\)-set record the trace intervals at the first and last vertices on both legs.
Consequently on the homogeneous list all \(m\)-fold joins on a fixed side of a fixed vertex have trace oscillation below \(1/(m(m+1))\).
Among \(m+1\) neighbors the sum of the losses on single deletions is at most one by diminishing increments of the trace of joins.
Every loss is therefore strictly below \(1/(m+1)+1/(m(m+1))=1/m\).
If the action kills the join of \(m\) supports, its rank on a further support is bounded above by that loss, since it kills the meet with the join.
The rank bound forces zero, uniformly for all families on all sublists.

If restriction vanishes on \(2m\) vertices, the top \(m\) have zero edges in both directions to all lower vertices, and the bottom \(m\) have zero edges to all higher vertices.
For \(i<j\), either the top \(m\) all exceed \(i\) or the bottom \(m\) all lie below \(j\).
Propagation at \(i\) or \(j\) kills both edges.
The joins now force the whole family to vanish.
The \(2m\) source actions determine all target actions there, giving \(2m^2\) as an upper bound on dimension.
The [finite coloring proof](../../claims/Yin_C_A1918_v1.md#counting-at-one-point) allows successive thinning for the finitely many subset sizes with the required final length prescribed in advance.
Thus the common dimensions decrease weakly with size by injectivity, and the \(2m^2+2\) geometric sizes force equality on a consecutive pair.
The larger size \(s\) satisfies (1), and the intervening dimensions agree, so all maps in (5) are isomorphisms.
The required initial length depends only on \(m,K,L\).

### Rectangular tests and choice in a linear family

Choose \(s/K\) qualifying indices.
On the further source quotient any element of the new \(r\)-image lifts into the old \(r\)-image by applying \(r\) to a lift.
On a smaller target the new \(p\)-image is the intersection with the old one.
Thus the one-sided hypotheses persist.
For a possibly nonselfadjoint idempotent let its range projection denote the orthogonal projection generating the same affiliated column module.
With \(E,F\) the range projections of \(p,r\), the map \(TE\) between these summands has initial projection \(E\) under injectivity and final projection \(F\) under surjectivity.
Its relative inverse gives the corresponding one-sided inverse, which can be precomposed with \(r\) on the codomain.
These matrix identities persist on the tensor legs.

For a source column in the kernel on the \(p\)-image, applying \(Z\) componentwise gives a column killed on the target \(p\)-image.
Target injectivity forces zero.
For each component \(\xi\), the transposed opposite row kills every outgoing \(q_{ij}\), so its kernel contains their joined source support and \(\xi=0\) on the quotient.
For a target row \(\eta=\eta r\) killing \(T\), the row \(\eta Z_b\) is fixed on the right by the source \(r\) and kills the source \(T\).
Multiplication by the source right inverse makes this row zero, and the incoming least supports force \(\eta=0\).
Indeed a proper target image with range projection \(H<F\) would give a nonzero such row from \((F-H)r\), since \((F-H)rF=F-H\).
These arguments also cover zero summands.

Extending each inverse by \(r\) gives \(U=pUr\).
Using \(r_j=T_jU_j\), \(Z_bT_j=T_iZ_a\) and \(U_iT_i=p_i\) gives \(U_iZ_b=Z_aU_j\), since \(p_jU_j=U_j\).
Hence each entry belongs to the full family algebra on the smaller list, and (5) lifts both inverse identities to \(B_I\) in arbitrary sizes.

Along a line through a successful test, composition with a fixed one-sided inverse yields \(I+\lambda A\) on the corresponding finite summand.
Distinct eigenspaces of \(A\) form a direct sum for any finite selection by scalar polynomial interpolation.
For every positive integer \(h\) only finitely many can have trace dimension at least \(1/h\), since their sum has dimension at most that of the summand.
Faithfulness and the relative inverse identities therefore exclude at most countably many parameters, and injectivity in the finite square corner implies invertibility by equality of initial and final traces.
The line joining the old common choice to a new witness works from both endpoints, so finite induction combines even separate witnesses for each direction at a given index.

### Dependency and source scope

I checked the applicable arguments against the independent bindings in [R1963](Yin_R_A1963_v1.md#review-bindings), [R1883](Yin_R_A1883_v1.md#review-bindings) and [R791](Yin_R_A0791_v1.md#review-bindings).
The uses above fall within those fixed inputs.
In particular the coloring argument uses no fiber size assumption from the application in C1918.
The [Ram30 source record](../literature/Ram30/readme.md#yin) identifies Theorem B on printed page 267 for the finite coloring assertion proved locally in C1918.
I used that attribution record and did not re-audit Ramsey's original proof.
I found no missing substantive source or unresolved dependency for this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1998 v1 initial decision](../../claims/Yin_C_A1998_v1.md#decision-initial) | Fixed mathematical inputs dated 2026-12-26T19:43 UTC. |
| [Finding](#finding) | [C1998 v1 statement](../../claims/Yin_C_A1998_v1.md#statement) | All hypotheses and conclusions, including trace conventions, full algebras, uniform choices, idempotent images and separately feasible tests. |
| [Finding](#finding) | [C1998 v1 argument](../../claims/Yin_C_A1998_v1.md#argument) | Whole proof of (1)–(8), pair and vertex estimates, both thinnings, restriction and extension, inversion and simultaneous feasibility. |
| [Finding](#finding) | [C1996 v1](../../claims/Yin_C_A1996_v1.md#decision-reviewed-tracial-actions) | Two-sided optimization, least supports, enlarged cuts, free projection separation and the use of (6) and (8)–(9) for new actions. |
| [Finding](#finding) | [C1918 v1](../../claims/Yin_C_A1918_v1.md#decision-reviewed-tensor-intersections) | Local proof of finite homogeneous selection for finitely many prescribed subset sizes. |
| [Finding](#finding) | [C837 v1](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated column operations, supports and relative inverses applied to projective tests. |
| [Finding](#finding) | [Ram30](../literature/Ram30/readme.md#yin) | Attribution only for the finite coloring result, Theorem B on printed page 267. |
