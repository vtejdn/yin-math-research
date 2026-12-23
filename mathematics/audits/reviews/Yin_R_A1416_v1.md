---
author: Yin
---
# Common reachable positions and logarithmic bounds

## Finding

At 2026-12-23T18:32 UTC I independently checked for Yin the [initial submission of C1460 v1](../../claims/Yin_C_A1460_v1.md#decision-initial) dated 2026-12-23T18:30 UTC.
The full proof passes, including the uniformity assertions and both examples.
I worked in a separate agent context outside proof development.
I read the statement and argument, then checked the invoked mathematics and the relevant findings on the prerequisites.
I received no development discussions, defenses or prior findings on this submission.

### Recovering the scalar

Right invariance gives \(F_i(r)\le z\) exactly when \(r\le\min_s zs^{-1}\), with equality of the outputs at the endpoint.
At a largest support point outside \(R_i\) the unique maximizing letter would have to contribute at a point of \(\operatorname{supp}B_i\) or cancel against a strictly larger input.
Either case gives a path to the point.
Each start belongs to the indicated left coset and every step multiplies on the right by some \(s t^{-1}\in L(p_i)\).
This also permits stationary steps.

Above the cut, cancellation away from the original rational cosets and the possible leading singleton puts each surviving position of each fraction in a pairwise overlap.
The trivial member covers the singleton.
The omitted inputs map into \(F_i(D)\), so the entire \(Y_i\) satisfies part 3 of C1459.
Right translation pulls each subsequent cut back to an interval on the subgroup.
Thus each summand of the lower part can separately satisfy the strict bound even when the cosets intersect infinitely.
Part 1 of C1459 carries the finite equalities to the actual affiliated algebra and respects multiplication by \(p_i\).
No projection needs to commute with a cut.

If \(\xi=0\) the identities give \(y_i p_i=B_i\) and vanishing of the evaluated sum.
For \(\xi\ne0\) the same substitution leaves the lower polynomial remainder minus the lower part of \(Y_i p_i\) before \(p_i^{-1}\).
Widening their output labels to \(F_i(x)\) gives zero coefficients there.
The unique maximizing term gives \(p_i\) a nonzero coefficient from \(x\) to \(F_i(x)\), so the inverse rule for \(p_i\) brings the common output back to \(x\).
The only surviving coefficient is \(\alpha\), also when \(G\) is trivial and the nonzero case has empty cut.
The scalar Schur complement in C1452 therefore gives determinant \(\alpha\det P^\circ\), the logarithmic unit and (6).
This argument uses the order on each coefficient subgroup separately.

### Uniformity

For (3) the subgroup \(H^{(d)}\) is normal and the quotient has derived length at most \(d\).
In the extension argument the lifted kernel sets are disjoint over distinct quotient labels.
For each output label \(z\) their translates fit in \(t_z C B\), where \(C\) is the finite correction set and \(B\) the chosen kernel set.
This proves the factor \((1+\delta)^2\).
The abelian growth estimate starts the induction, giving the strict ratio below two needed for the right common multiples in C1459 over the parameter field as well.

The meet of all names of \(H\) is its least name \(i\).
For any actual child \(J\), meeting a name of \(J\) with \(i\) gives a proper predecessor with value \(J\).
Extend it to a maximal proper predecessor of \(i\).
Its value is still \(J\) by minimality of \(i\) and maximality of \(J\).
Distinct children therefore require distinct such predecessors, which proves (3) on the distinct groups even after restriction to the marked group.
Restriction preserves meets and the derived inclusions at the original indices.
For \(d=0\) a genuine branch is excluded, as required.

A nonempty predicate with witness \(b\) lies in \(H b\) by the test \(a b^{-1}\in H\).
Conversely the covering cosets themselves give predicates, padded by empty sets.
Every shared endpoint has two finite paths, including paths of length zero.
This proves exactness also for \(q=0\).
After collecting supports, each failed path test, subgroup axiom, derived inclusion or reversed opposite order criterion has a finite witness.

For a relation in \(W\) the common member on a part of the partition is the meet of the participating indices.
It can equal a participating member, as in a relation within a single subgroup.
With representative \(t\) the translation back to the original coset \(Hh\) uses \(t h^{-1}\in H\).
The coefficient reassembly in \(D_H\) and cancellation in the meet ring are finite rational identities checked by C1456.
This certifies the required equations without computing any retraction.
The generated subfield suffices for the witnesses, and the analytic comparison takes place over \(\mathbb C\).

Compactness gives a finite cover of the closed space by certificate cylinders.
The complement of this finite cover is compact too, so finitely many enumerated exclusions certify coverage.
With the same base record, two choices of auxiliary data can use the same marked group and complex realization.
Every specified inversion then has the same affiliated value, including the zero convention, so two conflicting answers are excluded by a finite stage.
For a common denominator \(b\) of an auxiliary matrix of size \(h\), the cost \(-\ell_G(P)\) contributes \(h\log|b|-\ell_G(bP)\).
The polynomial norm estimate bounds the last logarithm above.
Additional nonvanishing factors on a row cost at most the sum of their polynomial growth exponents.
This gives (4) and permits the empty product.

### Matrices and examples

For two rows the complement is \(c_2-c_1p_1^{-1}p_2=-S p_2\), giving rank one or two according to the zero test.
In the border argument maximal minors over the individual division rings leave a zero interior.
The last row and column then give a triangular minor of size two when both off-corner parts are nonzero.
Otherwise a nonzero entry suffices if one exists, and the zero rectangle needs the empty minor.
Adjoining eliminated rows and columns gives the full minor for the deletion comparison.
Its logarithm adds the pivot logarithms by the summed trace convention.
Inserting its inverse gives an inner inverse, so the [support and Moore–Penrose formulas](../../claims/Yin_C_A1420_v1.md#projections-and-the-moorepenrose-inverse) apply in the adjoint-closed ring.
Only finitely many elimination patterns and scalar descriptions occur at fixed dimensions and term count.
The families may differ because each residual scalar is checked separately.
At integral coefficients every selected nonzero polynomial value has modulus at least one, and the largest collected coefficient in modulus is bounded by the total absolute sum.
This proves (5).

An intersection through \(y\) is \(y L\) for \(L=L(p_1)\cap L(p_2)\), hence \((y L y^{-1})y\).
At most two such groups together with their meet and \(1\) give only single children, including coincident, nested and trivial cases.
For the second example replacing \(u_i\) by \(u_i h\) with \(h\in H\) preserves the conjugate subgroup.
The displayed conjugation of \(b_i p^{-1}\) places its coefficient in that subgroup and leaves the right factor \(u_i g\).
Checking the conjugated letters suffices for the identity.
The initial pivot uses just its polynomial leading term, and zero \(a\) or \(b\) leaves only \(c\).
Thus \(f=4,d=0\) suffice with \(q=2\) in the first example and \(q=0\) in the second.
The latter needs no separate Conradian condition on \(H\) itself.

### Sources and limits

The cited interfaces suffice.
For attribution of the solvable quotient argument, [the source check in R715](Yin_R_A0715_v1.md#sources-and-limits) identifies Bekka, de la Harpe and Valette, draft of 23 February 2007, Theorem G.2.1, Proposition G.2.2 and Corollary G.2.3 on pp. 450–452, and Theorem G.5.1 on p. 466.
The discrete case uses finite test sets and counting measure.
C1460 gives its own finite set proof.
I checked the subgroup and field conventions against [Gräter](../literature/Gra20/Yin_U001.md#identification-over-the-group-algebra) and [JZLA20, Corollary 6.3](../literature/JZLA20/Yin_U001.md#atiyah-proof), and the logarithmic unit and product rules against [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms).
I used the recorded source inspections and prerequisite reviews at the scopes below without reauditing the external proofs.
This review covers existence and termination of the finite search, with no implementation, practical complexity bound or assessment of a wider Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1460_v1.md#statement) | All scalar and matrix hypotheses, finite tests, bounds (4) and (5), and both examples. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1460_v1.md#argument) | Whole proof from joint recovery through the closed description, certificates, removal of choices, elimination and examples. |
| [Finding](#finding) | [C1459](../../claims/Yin_C_A1459_v1.md#decision-reviewed-compatible-projections) | Family hypotheses, right common multiples, finite partition identities and upper recovery with [R1415](Yin_R_A1415_v1.md#finding). |
| [Finding](#finding) | [C1457](../../claims/Yin_C_A1457_v1.md#decision-reviewed-mixed-borders) | Identity (8), logarithm, elimination, projections, compact search and polynomial estimates with [R1413](Yin_R_A1413_v1.md#finding). |
| [Finding](#finding) | [C1456](../../claims/Yin_C_A1456_v1.md#decision-reviewed-hughes-tests) | Rational tests on finite tuples and restriction to the generated subfield with [R1412](Yin_R_A1412_v1.md#finding). |
| [Finding](#finding) | [C1452](../../claims/Yin_C_A1452_v1.md#decision-reviewed-conradian-subgroups) | Schur realization and determinant comparison for finite leading expressions with [R1408](Yin_R_A1408_v1.md#finding). |
| [Finding](#finding) | [C1451](../../claims/Yin_C_A1451_v1.md#decision-reviewed-conradian-cuts) | Restricted actions, order criterion, cuts and finite arithmetic rules with [R1407](Yin_R_A1407_v1.md#finding). |
| [Finding](#finding) | [C1450](../../claims/Yin_C_A1450_v1.md#decision-reviewed-coset-recovery) | Largest exceptional point argument for reachable support with [R1406](Yin_R_A1406_v1.md#recovery-and-the-cut). |
| [Finding](#finding) | [C1446](../../claims/Yin_C_A1446_v1.md#decision-reviewed-coset-cancellation) | Inverse leading map and containment of reachable positions in left cosets with [R1402](Yin_R_A1402_v1.md#division-and-descent). |
