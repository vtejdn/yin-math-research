---
author: Yin
---

# Do scalar relations between the free subgroup terms survive arbitrary marked limits?

On 31 December 2026 UTC I continued A0006 v2 on S49.
C2742 and the first visit calculation give an elimination between free subgroups by passing pieces on intersections.
For the original continuity problem, it is important to permit the free groups to be free only at the limit.

## Algebraic form of the elimination

For a fixed relation \(\sum g_i x_i=0\) with \(x_i\) square summable and in the division closure of a free subgroup \(F_i\), the nonzero positions of each \(g_i x_i\) are covered by the other cosets.
In the first term use C2743 on \(F_1\) and C2742 with the *intersection* cosets \(F_1\cap g_1^{-1}g_jF_j\).
This gives pieces supported over finitely generated parts of \(F_1\cap F_j\) with fixed representatives taken in both cosets.
C2138 gives actual rational coefficients over these intersections and the pieces are square summable.
Add each piece to the corresponding other term in its own division ring and repeat.
One last subgroup can be arbitrary.

## Transfer

Under integer ranks on the approximating groups, a free subgroup of the limiting marking maps by any lifts of its basis to the quotient of the product of the approximating division rings by eventual equality.
This map extends to the free division closure.
Indeed a full square matrix at the free limit is eventually full by semicontinuity and integrality.
The inner rank theorem C398 for the graph with trivial vertices gives the other inequality for all matrices.
The maps coincide on a shared intersection coefficient because it is a finite rational expression over actual common words.
Thus all additive zero relations as above persist, also with a last term in a group where all word ranks converge.
For a nonzero sum use a bordered matrix and semicontinuity to check the rank at the limit.
The last case needs the sum to be an affiliated unit, as ensured by integer ranks there.
This yields one restriction on the minimal rank loss in C2731, whose Schur complement would have to involve other kinds of summands.

## Mixed families

C2746 treats the free terms even when their inverses are unbounded.
C2747 gives the same single-coset cut against arbitrary lists for amenable subgroups under the global integer rank hypothesis, by adjoints.
A handedness point matters for the application.
In a relation with many left cosets \(a D_L\) of each fixed subgroup, eliminating a single term uses the other cosets even of that subgroup, which is allowed in those two cuts.
Then the two-direction calculation in D316 permits all terms of each of two locally indicable subgroups and one further fixed subgroup with continuous ranks to remain.
When eliminating one term whose group is locally indicable, distinct cosets of the same group are disjoint, but including them as a third direction is unnecessary only if the intersection can be removed before invoking the two-direction result.
To avoid circularity use a single coset of the first locally indicable group or prove the removal separately.

For a polynomial kernel vector certificate, multiplying each coordinate by arbitrary polynomials on the left preserves the span of translates with the same subgroups.
Under the mixed additive transfer a matrix kernel column in that span survives at all sufficiently late markings.
Thus a fixed square injective on the approximating groups yet singular at the limit can have no such nonzero column.
Check the issue of the third direction before asserting the stronger simultaneous case.

## Other cosets of the subgroup being eliminated

Take all left cosets of \(J,H,K\) and eliminate the full \(J\)-list one \(J\)-coset at a time.
Normalize the chosen coset to \(J\).
For \(x\in D_J\) the possible extra terms on the right are \(a U_J\) with \(a\notin J\).
Apply the elimination of the \(H\)-list by the polynomial \(\sum p_l x t^l\) in C2748.
Now \(y\in D_W\), and it lies in the sum of the \(K\)-list enlarged by the free basis and the extra \(a U_W\).
Subtract the extra terms.
The difference belongs simultaneously to the \(K\)-list and a list of \(W\)-cosets including \(W\) itself.
C1931 applies since the nonempty intersections all have the common direction \(W\cap (M\rtimes K)\).
Read the coefficients on \(W\) alone by uniqueness of the decomposition over distinct \(W\)-cosets.
Thus \(y\) has exactly the same membership needed in C2748 (4), and the rest of that proof applies without the other \(J\)-cosets.
At an empty \(H\)-list the same argument applies before adding lamps.
Hence the three final subgroup directions are allowed with arbitrary finite left coefficients over each.
