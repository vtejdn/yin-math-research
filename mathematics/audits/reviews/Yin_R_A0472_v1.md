---
author: Yin
---

# Independent review of locally finite lamps in rational corners of torsion-free groups

## Finding

At 2026-12-14T00:54 UTC I independently reviewed for Yin the entire [C529 candidate](../../claims/Yin_C_A0529_v1.md#decision-initial) of 2026-12-14T00:51 UTC.
Its unfiltered Git blob hash was `f3ed670cc0fea55ebe019c396099f94d787a33de`.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed locator, hash and review scope without the proposer's dialogue, defenses or prior conclusions on C529.
I formed my findings from the candidate, the relevant Task contracts and the mathematical inputs before consulting the reviews of the supporting claims.

**Verdict.** The proof establishes the representation including (2a), the simultaneous matrix units and all three consequences under their stated hypotheses.
Failure of complex strong Atiyah for torsion-free groups is assumed throughout.
Both uniformity and marked rank convergence in part 3 use individual integral determinant class for all torsion-free groups in addition.
The construction covers finite iterations of (1) and restrictions to subgroups.
It gives neither a divergent example nor a resolution of the full [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract).

### The first return

Failure of complex integrality selects an index in C414, giving the required rational projection even if the original witness had irrational nullity.
Separate copies of its group give commuting bits with product trace by evaluation at the identity.
On the event \(c\), the two reserved positions force a nonconstant block at the origin on every line, including a line of prime length two.
The strictly positive blocks of distinct lines are disjoint.
The shifts can move the reserved positions in different ways because their free generators satisfy no mutual relations.

If \(D\xi=0\), equality of the norms before and after projection by \(1-E\) forces \(S\xi=\xi\).
Every orbit of left translation by \(S\) is infinite, so the kernel vanishes and polar decomposition in the finite algebra gives dense range.
For \(0<j<n\) one has \(ES^j f_n=0\), whereas \(ES^n f_n=S^n f_n\).
Thus applying \(D\) to the proposed finite sum gives \(f_n\), proving the inverse identity on the entire range of \(f_n\).
The range projection of \(S^n f_n\) is \(E E_{-n}\prod_{-n<j<0}(1-E_j)\).
The initial and final projections each form an orthogonal family with sum \(E\), since the missed trace after \(N\) trials is \(\tau(E)(1-\tau(E))^N\).
Their partial isometries therefore sum strongly to a unitary on \(E\).
The closed affiliated expression in (4) agrees with that bounded sum on the dense span of the initial spaces and the complement of \(E\), hence everywhere.

The final projections commute with \(b_a\), so distinct return times contribute no mixed terms in (5).
On \(c\), the probability of a first return at time \(n\) with the indicated orientation is \((1-\tau(E))^{n-1}\tau(E)/l\), since prime length gives full rotation orbits on nonconstant words.
The sum is \(1/l\), and products over lines factor under the normalized trace on \(c\).
Formula (5) also proves covariance under rotations of nonzero blocks without requiring a rotation to commute with the shift.

### Matrix units, degrees and iteration

The right cosets give unique expressions \(ar\) even if \(H_{n-1}\) is nonnormal in \(H_n\).
Each diagonal projection in (6) prescribes its successive digits and has trace \(\tau(c)/|H_n|\).
The empty digit list preserves the previous stage.
The common initial projection and orthogonal final projections give the adjoint and multiplication rules.
In (7), conjugating \(P_n\) by \(t_{n,r}\) gives \(P_{n-1}Q_{n,r}\) before applying either old lift.
Left multiplication by \(h\in H_{n-1}\) takes \(ar\) to \((ha)r\), so the left regular matrices agree across the inclusions.
At distinct sites the actors commute and fix one another's projections.
Products of matrix units at finitely many sites have diagonal sum \(c\) and equal diagonal traces, giving the normalized product trace.
Extra cyclic sites may be permuted in parallel and forgotten by the quotient.

The map \(\sigma\) respects every relation because the bit subgroup and shifts map to the identity and the images at different sites commute.
Successive coset decompositions prove surjectivity.
The acting group is torsion-free by free product reduction and coordinatewise torsion-freeness, and the semidirect product adds a torsion-free kernel.
No faithfulness of the permutation action is needed.
Formula (4) puts each \(P_n\) in \(D_{\mathbb Q}(\ker\sigma)\).
Conjugation preserves this ring, so each matrix unit is a coefficient in it times a lift of \(xy^{-1}\).
Changing the lift multiplies the coefficient by a kernel element.
Products retain this description since \((d k)(d' k')=d(kd'k^{-1})kk'\).
This proves (8) for every lift, including the empty configuration with value \(c\).
Fourier support follows by subgroup inclusion and right translation of the coefficient vector.

The common choices on each orbit make relabeling equivariant, including at the reserved positions.
In \(J\), the groups \(K\) and \(\ker\rho_0\) generate their direct product.
Thus \(e_0\) commutes with the new units and the trace of \(ce_0\) is \(\tau(e_0)/4\).
The bounded coefficient \(d:=U_\gamma^0 j^{-1}\) commutes with \(\mathcal N(K)\), and \(j\) implements the prescribed permutation.
This proves covariance, the product law and the adjoint law in the new corner.
For every lift \(kj\) the coefficient \((V(f)k^{-1})d\) belongs to the division closure of the new kernel by inclusion of both kernel subgroups.
This gives (2a) inductively from the identity quotient, with trace \(4^{-m}\) also for empty site sets and \(m=0\).

### Regular representation and transfers

The support condition maps the identity fiber into the \(g\)-fiber, and the inverse maps back onto the identity fiber after compression by \(e\).
The resulting orthogonal decomposition gives a normal faithful amplification of the regular representation.
The vector \(e\delta_1\) gives the trace multiplier \(\tau(e)>0\).
Restriction replicates the subgroup representation on right cosets, and (2a) realizes each restricted unitary over the preimage subgroup.
Here C373 v3 gives inclusion of division closures and reflection of actual inverses, with no descent equality needed.

The corner embedding multiplies the positive singular measure by \(\tau(e)\), and extending by zero outside the corner adds mass only at zero.
Each integral input uses finitely many rational expressions, so their group letters generate a finitely generated torsion-free subgroup preserving every inverse.
Actual inverses are relative inverses of units, putting the entries in the rational regular closure.
C516 (1) supplies an integral matrix \(B\) with \(L_-(B)\ge L_-(\widetilde A)=\tau(e)L_-(A)\), including infinite values.
The exact nullity supplement of C461 gives the injective Gram implication in the torsion-free class, possibly on a different group.

An inverse in the corner extends by the identity off it before compression back by \(e\).
Consequently both \(\lambda e\) and \(e\) have rational realizations for each scalar in the stated division closure.
By C12 the bordered rank for their pencil equals the fixed pivot size plus \(\tau(e)\) away from \(\lambda\), and equals the pivot size at \(\lambda\).
C497 (2) therefore defines this singleton over \(F_{\rm tf}\).
The monic greatest common divisor has next coefficient \(-a\lambda\) for a positive integer \(a\), proving membership in the field itself.
C497 part 3 applies to a transcendental member under the standing failure hypothesis.

With the additional determinant hypothesis, C491 part 3 applies to the polynomial realization over the torsion-free group.
The variable coefficients can be placed in the output rows, so the same positive rank multiplier and additive pivot size work at every parameter.
Both extrema in C489 (1) transfer.
Finite direct products preserve torsion-freeness and rationality of the representing coefficients by subgroup inclusion and multiplication.
They supply every power required for C489 part 2, with its restrictions on field embeddings and expressions.
For bounded torsion the algebraic approximations take place on the same group, so the lattice with denominator \(\ell(G)\) stays fixed and closed.

### Fixed formulas and marked limits

For the padded image \(Z\) and its bordered matrix \(W\), C448 (5) gives \(b_Z(u)\le b_{aW}(au)\) after clearing denominators by \(a\ge1\).
The pivot may have an unbounded affiliated inverse.
For \(N\) input columns, integration gives \(L_-(Z)\le L_-(aW)+N\log a\).
C448 (7) covers singular evaluations too, and division by the common corner trace gives uniformity.

Every subsequence admits a further limit of the finite ambient markings by diagonal selection.
The implications excluding torsion survive each fixed word test.
C491 gives rank convergence of the bordered word matrices on that subsequence.
Induction from the innermost inverse uses C12 to subtract a fixed pivot size, preserving full rank of each square operand and hence its actual inverse.
Ranks of all resulting expressions converge, including the differences testing projection and corner unitary identities.
These identities imply boundedness and preserve the positive corner trace.

For the graph equations of a word \(X\), C516 identifies \(s(RPR^*)\) with the full graph projection even when auxiliary solutions are nonunique.
For a continuous cutoff \(h\) between zero and one with \(h(0)=1\), the trace norm error for \(P\) is \(\operatorname{Tr}h(D^*D)-\operatorname{Tr}P\).
At fixed cutoff this converges by moments and nullity convergence, and the limiting error tends to zero as the support shrinks to zero.
Uniform norm bounds permit replacement in mixed moments with all coordinate matrices.
The second cutoff for \(RPR^*\) works because its support has trace one in two coordinates at every marking, including the limit.
The lower left block of the graph projection is \(X/2\) since \(X^*X=e\) and \(X=Xe\).
Thus each limiting normalized word trace is the limiting identity indicator in the original markings.
The resulting moments identify the positive singular measures of every complex word matrix up to the fixed multiplier.
Rank convergence was already obtained by elimination, so this identification requires no continuity of an atom under weak convergence.
The identified rank is independent of the extracted subsequence.

For the one-step example, one can choose stages containing the entire finite list of designated elements of each type.
Coincident sites can use repeated ambient letters in the same formulas.
No uniform estimate for unrestricted growing lamp data follows.
Under the standing failure assumption, either failure in part 3 contradicts torsion-free individual determinant class and C461 gives the stated obstruction.

### Source coverage

I checked the division closure convention against the MSY23 source unit and the direct inputs against their arguments and the prior findings linked below.
C395 (8) and the earlier bit operations of C491 explain the construction's provenance.
The first return and the exact matrix units are proved directly here.
I found no missing source input at these scopes.
I did not repeat the underlying literature proofs or assess novelty.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0529_v1.md#decision-initial) | Fixed proposal of 2026-12-14T00:51 UTC and its nine declared dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0529_v1.md#statement) | All quantifiers in (1)–(3), including (2a), matrix units, restrictions, all three consequences and the one-step example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0529_v1.md#argument) | Whole argument through (4)–(8), iteration, normal embedding, transfers and both limiting cutoffs. |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | Selected half projection in (4) under failure of complex integrality, with [R356](Yin_R_A0356_v1.md#fixed-word-problem). |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Right coset replication, inverse reflection and one-sided inclusion, with [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring). |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral lower-tail comparison and graph support in (1), (3) and (4), with [R459](Yin_R_A0459_v1.md#finding). |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Reduction to an injective positive integral Gram matrix in the same class, with [R403](Yin_R_A0403_v1.md#uniform-nullities). |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant inverse gates and rank by triangular elimination (13)–(19), with [R38](Yin_R_A0038_v1.md#whole-argument-finding). |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#decision-reviewed-scalar-recovery) | Torsion-free field of definition and conditional transcendental consequence, with [R439](Yin_R_A0439_v1.md#finding). |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Part 3 for polynomial ranks and marked limits under both hypotheses, with [R433](Yin_R_A0433_v1.md#finding). |
| [Finding](#finding) | [C489](../../claims/Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | Equation (1), power hypotheses, field conclusions and lattice argument, with [R431](Yin_R_A0431_v1.md#finding). |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Bounded Schur complement and fixed integral template including singular evaluations, with [R390](Yin_R_A0390_v1.md#injective-determinants). |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) | Definitions 4.7 and 4.10 for closure under actual inverses in the ambient algebra. |
| [Finding](#finding) | [C395](../../claims/Yin_C_A0395_v1.md#a-rational-unitary-from-one-projection) | Earlier first-return expression (8) as a comparison. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Exact standing failure assumption for torsion-free groups and complex coefficients. |
| [Finding](#finding) | [A0005](../../tasks/Yin_T_A0005_v1.md#contract) | Denominator of the bounded-torsion lattice. |
| [Finding](#finding) | [A0006](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, class quantifiers and extent of the conditional transfers. |
