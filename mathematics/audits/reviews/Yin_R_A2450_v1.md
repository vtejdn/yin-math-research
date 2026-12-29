---
author: Yin
---

# Independent review of the common rank field on finite direct products

## Finding

At 2026-12-29T23:09 UTC a separate agent for Yin independently checked the entire statement and argument of [C2478 v1, initial decision](../../claims/Yin_C_A2478_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal and its necessary inputs without development discussions, defenses or prior findings on the proposal.
The argument establishes the stated conclusions at the cited interfaces.

**Exceptional points.**
Padding and clearing denominators preserve rank, so C488 bounds the cardinality of a sublevel below the supremum by the padded size divided by the positive gap.
Countably many positive gap thresholds suffice for all drops of one pencil, giving the stated countability for a countable supply of pencils.
Conjugation fixes each finite set as a set, hence fixes its polynomial coefficients.
In the simultaneous C516 graphs, setting the common input to zero forces every output to zero.
This leaves a parameter-independent kernel of the projection to the input, so both this construction and the subsequent linearization change rank by constants.
C2476 transports a drop after specialization at finitely many witnessed points to the product with the corresponding squares.
The cleared denominator is a nonzero scalar at that specialization.
Applying the transport to the roots of scalar polynomials over \(\mathbb Q(k)\), including linear polynomials, proves closure under field operations and algebraic extensions.
Every generator of \(F\) then belongs to \(k\), and each member of \(k\) is algebraic over \(F\) by its witness.

**The kernel quotient.**
The complement in C2476 (6) has dimension \(b_{\beta,j}\) for any selected length \(j\) with positive difference.
Removing the split chain decreases the increments for that eigenvalue by this dimension through \(j\), changing only the selected difference.
Splitting finitely many such chains therefore gives all corresponding tensor blocks with product dimensions under the summed traces of C453.
Distinct eigenvalues give an invertible scalar plus a nilpotent.
For lengths \(s,t\) at the same eigenvalue the right kernel has constant antidiagonals beginning at index \(\max(s,t)-1\), while the annihilating rows end at \(\min(s,t)-1\).
Only equal lengths leave a common antidiagonal, paired by the nonzero factor \(s\), and the first shift moves it out of that pairing.
Thus precisely one tensor multiplicity space survives in the quotient for each equal pair.
Since \(d_{\beta,j}=\sum_{s\ge j}b_{\beta,s}\), expansion of the nonnegative sum in C453 (1) counts the entire kernel by the \(\min(s,t)\) copies on the finite chain pairs in the limit.
The remaining quotient has dimension bounded by the omitted kernel dimension.
This verifies both equalities in (4), including exhaustion without orthogonality and positive weight at every eigenvalue.

**Recovering tuples.**
Each \(a_i\) can be rational because the sublevel at the witnessed rank is finite.
The restriction by \(1-P_i\) removes all artificial zeros from extension outside the corner.
The one-variable tests fix the weights at \(y_i\) and \(\sigma y_i\), as all coefficients of these systems belong to the rational regular closure.
On a finite sum of tuple spaces the nullity in (5) adds blockwise, and intersecting its kernel with this sum costs at most \(n\) times the omitted dimension.
This yields (6) with no assumption that the summands reduce the operators orthogonally.
For every other tuple the collision polynomial is nonzero of degree at most \(m-1\), so there are at most \(m-1\) rational collisions and none when \(m=1\).
Summing the nonnegative errors gives (7) for each of the two specified tuples, so both errors tend to zero along any sequence of distinct rationals.
The compared nullities agree term by term, the two weights agree and are positive, and the cleared powers at both tuples are nonzero.
This proves (8).

**Descent and logarithms.**
All the direct powers of \(H\) needed in C489 belong to \(\mathcal D\).
For the additional torus factors, C128 applies after clearing Laurent monomials, giving the fiber supremum both as the Haar average and as the supremum over nonzero \(k\)-coordinates.
The latter specializations have the one-variable property.
For uncountable \(k\), the real subfield \(k\cap\mathbb R\) is uncountable since \(k=(k\cap\mathbb R)(i)\).
Translating the independent real tuple by vectors over this subfield preserves independence and permits avoidance of the countably many exceptional sets as in C497.
Thus (9) transfers (8) to arbitrary tuples.
The invariant reduced bases descend to \(F\), specialization gives \(LF\), and singleton tests and finite pencil sublevels force both fields into any simultaneous field of definition.
C496 identifies that same minimum for rational coefficients under integer ranks on all powers of a torsion-free group.

For a fixed template only finitely many witnesses are needed, independent of the labels and target product.
Hence C2476 gives both the individual and uniform implications with zero omitted, since the rank multiplying a denominator correction is bounded by the shape.
Restriction gives both converses.
Right cosets preserve the spectral trace and hence the invariance required for subgroups under automorphisms fixing \(k\).
This use does not require the exact stabilizer of an individual subgroup to equal the simultaneous stabilizer.
C515 transfers invariance alone and transfers determinant class with invariance under the stated finite-edge hypotheses.
Trivial edges and the iterated embeddings of powers give the two specializations.

The nine fixed inputs below cover the substantive uses inspected.
No additional source dependency was identified.
The review accepts the inputs at those interfaces and does not re-audit their upstream proofs or assess completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2478_v1.md#statement) | All field, rank, determinant class and graph conclusions with their stated quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2478_v1.md#argument) | Whole proof, including (4)–(9), descent, both uniform implications and the graph application. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#pencils-and-the-total-size-of-their-rank-drops) | Unconditional finite deficit bound (2). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite systems for graphs of regular matrices. |
| [Finding](#finding) | [C2476](../../claims/Yin_C_A2476_v1.md#decision-reviewed-scalar-summand) | Chain splitting, quotient, singular pencils, transport of drops and logarithmic comparison for fixed templates. |
| [Finding](#finding) | [C453](../../claims/Yin_C_A0453_v1.md#decision-reviewed-tensor-differences) | Affiliated tensor splittings and full kernel dimension with summed traces. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#statement) | Closed sublevels for bounded polynomial matrices. |
| [Finding](#finding) | [C489](../../claims/Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | Circle extension and the precise powers needed in the induction. |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition) | General constant field in (8) and descent by reduced bases. |
| [Finding](#finding) | [C496](../../claims/Yin_C_A0496_v1.md#statement) | Identification (3) under integer ranks on all powers. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Separate rank and joint determinant conclusions for graphs with finite edge groups. |
