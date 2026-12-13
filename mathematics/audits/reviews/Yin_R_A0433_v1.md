---
author: Yin
---

# Independent review of the circuit construction over torsion-free groups

## Finding

At 2026-12-13T20:41 UTC I concluded for Yin that the whole [argument](../../claims/Yin_C_A0491_v1.md#argument) establishes the [statement](../../claims/Yin_C_A0491_v1.md#statement) of the [initial candidate](../../claims/Yin_C_A0491_v1.md#decision-initial) dated 2026-12-13T20:38 UTC.
Its unfiltered worktree file had Git blob hash `c37926b0c1ebe074a6e9ddc83b7d6fb8ae5dce3a`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed candidate, review instructions and scope without the development discussion, an author defense or a prior verdict.
I formed my first findings from the candidate and the mathematical inputs before consulting the earlier reviews of those inputs.
Parts 1 and 2 use the half projection, and part 3 assumes both that projection and \(\mathsf{DC}_{\rm tf}\).
Only the two final field equivalences discharge that hypothesis, retaining \(\mathsf{DC}_{\rm tf}\).
This finding decides no Task.

### The projection, the bit operators and their trace

I checked the selected branch of C414 against [R356](Yin_R_A0356_v1.md#fixed-word-problem).
Any complex failure gives a successful index, including for irrational initial nullity.
At the first such index the seven copies with nullity \(1/14\) each and the complementary free factors give the actual rational projection of trace \(1/2\) in a finitely generated torsion-free group.
Conversely the auxiliary system of C347 adds its integral pivot size to rank, so clearing denominators gives an integral matrix of nonintegral rank.
One can fix the projection expression before any circuit or marking is given.

In the free product the centered symmetries have alternating moments zero by the reduced words and separate normality.
Thus \(rs\) has Haar law and \(B^2=(2-(rs)^2-(rs)^{-2})/4\).
The lower tail of \(|B|\) at \(x\in[0,1]\) is \(2\arcsin(x)/\pi\le x\), with no atom at zero.
Anticommutation with \(r\) makes \(U\) interchange \(p\) and \(1-p\), whereas \(R\) commutes with both projections and \(U\).
On the two respective input projections the conjugate of \(U\) in (2) acts by \(RU\) and \(UR^{-1}\).
This gives an actual rational flip with only \(B^{-1}\) required beyond the two projection expressions.

The union bound costs at most \(1/16\) in trace.
On \(E\) the product \(D_*\) has lower bound \((16d)^{-d}\) and upper bound one.
For distinct strings \(i,l\) some bit is flipped once in \(p_0 U^i U^l p_0\), making this product zero.
For equal strings it equals \(p_0\).
Thus the indicated units have orthogonal equivalent diagonal projections summing to \(E\).
Independence of the input group gives exactly \(\tau(E)/D\) times the summed trace on the original matrix algebra.
The spectral cutoff, the signs of the operators and the similarity are used for comparison only.

### Lists and instructions

I checked the unchanged reductions in C482 against [R424](Yin_R_A0424_v1.md#fixed-word-matrix-finding).
Counting each use separately gives at most \(2s+k\) copies, including repeated outputs and doublings.
The triangular defining equations preserve nullity and the graph over the original spectral subspace preserves dimension without decreasing input norm.
Each edge conflicts with at most four others.
Completion by zero weights and identity padding give the five terms in the required order, also for \(n=1\).

At each use of the list construction, equal-length distinct words leave nonidentity separators between successive runs of \(x\) or \(x'\).
Projection to the free factor detects both free bases in the original direct product and kills the prescribed fixed subgroup.
All the labels centralize that subgroup, which is \(K\times\langle z\rangle\) first and trivial second.
Thus the subgroups are isomorphic with the required orientation, even for identity labels and repeated labels.
Each further HNN extension still contains that original base.
A cyclic pinch would shorten a conjugate, so powers of a shortest conjugate of positive stable-letter length stay reduced and nontrivial.
Projection onto the torsion-free acting group also excludes new torsion in each semidirect product, including the commuting row and column shifts with acting group \(\mathbb Z^2\).
All subgroup inclusions preserve the regular laws by replication on right cosets.

The first lists commute with \(E,D_*\), and \(z\) remains central in \(H_1\).
After the unsigned list and copying, the difference of the two Boolean list outputs divided by two already cancels the two identity subtractions.
It gives \(h_z\) times the signed diagonal, vanishing on unused edges.
On a selected pair the layer formula returns \(h_z F_j u\), and elsewhere it returns \(h_z u\).
The masks commute with the corresponding flip since they are constant on the pairs.
Alternation on the even cycles gives two smaller permutations in the same bit order, down to one layer at \(d=1\).
The exponent of \(h_z\) is therefore \(1+(2d-1)=2d\).
With one simultaneous copy and one recombination per stage, at most
\[
        3(4d+4)+2+(2d-1)(4d+6)\le 10(d+1)^2
\]
steps suffice per color.
The layer recombination may include the subtraction and division by two directly.
Rotations of the data bits require only a group label and its adjoint around the fixed first-bit expression.

### Time orbits and the two uses of (4)

For each prime the valuation of a binomial coefficient of order \(l\) is a sum of floor differences, each zero or one, over powers at most \(l\).
Removing the maximal power of two from the least common multiple therefore leaves at least \(2^l/(l(l+1))\ge T_0\) for the stated \(l\) and \(T_0\ge4\).
The missing factor at the last prefix is at most the next odd prime power, hence at most \(l\).
Rounding it up to a power of two gives \(T<2T_0\) and adds at most \(2l\) sites.
The lengths are pairwise coprime.
On a cycle of length \(b=p_1^a\), a least positive period shorter than \(b\) divides \(b/p_1\), giving precisely the stated failure probability.
The independent success probabilities have product at least \(c_0>0\) because \(\sum_{b\ge2}2^{-b/2}<\infty\).
Each full orbit contributes one start, giving trace at least \(c_0/T\) among all strings.

For either shift write \(X=VC(1-Q_0)\).
The degree character fixes \(Q_0,C\) and scales \(X\) by any unit scalar.
In the second use it fixes \(W_0\) because the column shift \(\rho\) has row degree zero.
For any finite list of distinct eigenvalues \(\lambda_i\) of an affiliated \(X\), their kernel projections \(p_i\) satisfy \(p_i q_i(X)p_j=\delta_{ij}p_j\) with the scalar interpolation polynomials \(q_i\).
Factoring the block diagonal through the output size bounds the sum of their traces even for nonorthogonal kernels.
Thus the character orbit excludes a kernel of \(1-X\).
Polar decomposition and finiteness give a global affiliated inverse, even when \(W_0^*W_0\) is only known to be a projection on \(\Pi_0\).

Within the reducing corner where the marker identities hold, the sum of the sectors with one marker commutes with the shift and the coefficients.
The truncated advance on that sum has zero \(b\)-th power.
Only degree \(b-1\) reaches the last position from the first, and \(V^{1-b}\) removes the translation.
The other starting positions are killed by the rightmost \(P_0\), so the first sector reduces the evaluated expression.
This also works for \(b=1\).
In the first use the product of the \(r_0\) rotated projections on row zero remains after taking \(W_0^*W_0\) on \(\Pi_0\).
The row marks there are independent, and \(\delta^2(1-\delta)^{m-1}\ge 1/(32m^2)\) by \(\delta>1/(4m)\) and \((m-1)\delta<1/2\).
In the second use the successive tests visit every bit once.
The reversed reading order still distinguishes all strings, and \(\sigma^m\) commutes with each \(f_y\) and cancels in the conjugation of \(x'\).

### One word matrix and the dimension comparison

On \(\Pi_1\) the second commutator yields the prescribed label on each \(f_y\) and its adjoint yields the inverse label.
Infinite order of \(z\) gives the global affiliated inverse of \(z-1\).
After evaluation the Boolean list difference is exactly the required mask times \(z-1\), so right multiplication by that inverse recovers the mask even without centrality of \(z\) in the final data group.
Unused labels disappear on each masked sector.
The resulting instructions on \(\Pi_1 E_t\) preserve \(E\) together with their adjoints, even though the second stable letters individually need not do so.
The sum \(E_t\) is invariant under \(S\).
Thus \(E\Pi_1 E_t\) reduces (6).

On this corner the five lower diagonal blocks are invertible by truncation at the last time.
Only the geometric term of degree \(T-1\) reaches \(Q_{\rm last}\) from a start.
The last instruction and the final shift give \(S^T\) times the ordered product, canceled exactly by \(S^{-T}\).
This proves (7), with zero output on the nonstarting strings.
The block size is \(1+5\cdot3=16\).
The number of instruction types and label positions per type is bounded independently of the input.
Each such list needs just one second stable letter, including the lists selecting types and starts.
The changing powers \(V_0^{1-r_0},V_1^{1-m},S^{-T}\) are single marked elements.
The inverse gates inside the fixed bit expressions are evaluated before selection.
No inverse of an instruction sum or global inverse of the lower block of (6) is used in the formula.
Consequently the auxiliary equations of C347 have fixed size and fixed rational coefficients, with one common positive integer denominator \(a\).
That algebraic construction requires neither soficity nor a bounded output.

On the image by \(D_*\) of the spectral subspace up to \(u\), the norm bound in (3) is \((16d)^d u\) since \(h_z\) is contractive.
Injectivity of \(h_z\) gives equal nullities under this similarity and multiplication.
The bounded graph for (7) inside (6) also preserves nullity.
Subtracting those zero masses gives the product of \(\tau(E)/D\), the start trace and the marker trace in (8), without normalizing any corner.
For the final auxiliary equations the affiliated graph column has right support \(P'\) by its top entry and right multiplication by \(P'\).
On its domain the bounded matrix \(Y/a\) gives the restriction of \((\mathcal B P',0)^{\mathsf T}\), bounded by \(v\) times the input graph norm.
The estimate extends to the closed image, whose dimension is \(\operatorname{tr}P'\).
The spectral projection up to \(v\) is injective there by the strict reverse inequality above \(v\).
Affiliated pivot elimination preserves nullity, giving the positive mass comparison at \(av\), including threshold atoms.
Now \(DTm^2=O(H(n))\), and only the law of \(Y\) must survive passage to the subgroup generated by its marking.

### Consequences and source coverage

Integrating below \(1/(a(16d)^d)\) costs at most \(k(\log a+d\log(16d))=O(H(n))\) on the discarded interval.
The positive logarithmic part is finite for each integral matrix.
Unbounded ratios thus give evaluations of one fixed \(Y\) with losses at least \(4^j\).
By C448 and [R390](Yin_R_A0390_v1.md#injective-determinants), the failure of \(\mathsf A\) allows these evaluations to be combined with weights \(2^{-j-2}\) and one fixed rescaling.
This forces individual divergence even for singular evaluations.
The exact supplement of C461 and [R403](Yin_R_A0403_v1.md#uniform-nullities) brings the total nullity to the original input size \(N\).
The \(N\) new rows remove it while costing at most \(N\) dimensions on the enlarged spectral subspace, retaining the positive mass through the Gram comparison for \(u\le1\).
The converse uses existence of a finite circuit for every integral input.

I checked C488 against [R430](Yin_R_A0430_v1.md#transcendental-rank-finding) up to the construction of the circuits.
Restriction of scalars preserves a drop in one summand since all conjugate suprema are simultaneously attained off a countable set.
The companion perturbation leaves a fixed positive mass after subtracting the generic kernel and the vanishing total losses on the selected roots.
With \(l\) copies the loss is at least a constant times \(l^3\), while the new \(H\) is \(O(l^{\log_2 7}\log^3(2l)(1+\log\log(4+l))^4)\).
All these inputs stay on the torsion-free group.
This contradiction uses part 2 here in place of the unrestricted determinant implication of C488.

For C489 I checked the hypotheses against [R431](Yin_R_A0431_v1.md#finding).
All required finite direct powers and their products with free abelian groups are torsion-free.
Thus the one-parameter statement supplies the entire induction, with actual inverse gates tested by full pivot rank and no adjoint on transported scalars.
One fixed integral circuit works through all marked specializations, giving uniform positive mass at most \(C_Y/|\log\epsilon|\) below \(\epsilon<1\).
Moment convergence and cutoffs give convergence at zero.
For conjugate algebraic ranks, lower semicontinuity of each and convergence of the sum give convergence separately.
The finite algebraic evaluation averages in C489 approximate the complex ranks uniformly in the group.
Finally the algebraic rank approximations keep the same group and sizes, hence preserve finite presentability when required.
Subtracting from the column count transfers integrality by closedness.
If \(\mathsf A\) holds already, both coefficient assertions for each class follow by inclusion.

I reused the source checks in [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding) and R424 for Diekert and Weiß, arXiv:1307.8297v3, pp. 22–25, including Example 3.12 and Remark 3.13, and in R424 for Leiserson's Lecture 17, Theorem 4 on permutation routing.
I used R390 for the group case of the spectral comparison and R430 and R431 for the unchanged polynomial, circuit and field inputs at their recorded scopes.
I accepted established source results at statement and applicability level without a new audit of their original proofs.
I found no missing substantive source or unresolved mathematical step in the stated implications.
Neither individual determinant class nor failure of strong Atiyah follows here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0491_v1.md#decision-initial) | Fixed candidate of 2026-12-13T20:38 UTC and selected dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0491_v1.md#statement) | Both choices of size, fixed template, logarithmic bound and divergence, conditional complex ranks, marked limits and both field equivalences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0491_v1.md#argument) | Whole proof including (1)–(9), all group constructions, inverses, restrictions, size and trace estimates and hypothesis changes. |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#a-computable-list-of-expressions-for-projections) | The selected case of (4) under failure of complex strong Atiyah. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Circuit elimination, five matchings, free lists, alternating routing and the block computation with the new time shifts checked here. |
| [Finding](#finding) | [C377](../../claims/Yin_C_A0377_v3.md#normal-form-source) | HNN embedding, both pinch orientations and powers of cyclically reduced words. |
| [Finding](#finding) | [C347](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual auxiliary systems and rank elimination in the affiliated algebra. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral comparison and the uniformity implication of (1) and (7) under failure of strong Atiyah. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Exact supplement and fresh rows for the injective Gram implication on torsion-free groups. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Restriction of scalars, companion loss and gate count before applying any determinant hypothesis. |
| [Finding](#finding) | [C489](../../claims/Yin_C_A0489_v1.md#decision-reviewed-complex-induction) | Direct power induction, field assertions and marked convergence with the torsion-free integral estimate. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention and scope comparison only. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | All torsion-free groups and rectangular matrices. |
| [Finding](#finding) | [A0004](../../tasks/Yin_T_A0004_v1.md#contract) | Finitely presented torsion-free groups and the same-group transfer. |
