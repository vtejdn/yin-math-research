---
author: Yin
---
# Independent review of the integral matrix controlling small singular values

## Finding

At 2026-12-21T13:40 UTC I found that the [argument](../../claims/Yin_C_A1093_v1.md#argument) proves the entire [statement](../../claims/Yin_C_A1093_v1.md#statement) of C1093 v1, working file with Git blob ID `14d78345783ccd32f22f17fea08d36b5f31173ed`.
The comparison (1) holds without an Atiyah hypothesis.
The single matrix in (4) and its computability consequences are conditional on failure of the complex assertion for finitely presented torsion-free groups.
This review makes no Task completion judgment.

I reviewed the proof for Yin in a separate agent context with no role in its development or repair.
I received the objective, fixed input and scope without proposer discussion, defenses or prior findings on C1093.
I formed my initial findings from the proof and its mathematical inputs before consulting the C1093 assessment or the earlier reviews of the dependencies.
I checked each selected decision against its cited mathematics and the portions of the independent findings used below.
I reused the recorded source inspections at those scopes without auditing the original source proofs anew.

### Keeping the auxiliary kernel in both counts

The [relative inverse convention](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and the [matrix and graph checks](Yin_R_A0791_v1.md#finding) apply over the involutive ring \(\mathbb QG\).
Orthogonalizing the columns uses only scalar relative inverses and ring operations.
The two equations for \(F^\dagger\) give the prescribed output for every affiliated input, even when the witness in the first equation is nonunique.
Clearing denominators in \(S\) leaves the output rows unchanged, so there is no rescaling of \(s\).
For the [two-scale limit](Yin_R_A1033_v1.md#finding) the equation and observation matrices are \(A,P\) in the group trace representation, with independent parameters as required.

On the solution summand \(q\) the image of \(P\) is exactly the summand \(E\).
The zero-input solutions already have zero output, hence contribute \(\nu(B)\) both here and in \(\ker A\).
The identity for \(Aq\) involves the bounded product \(XE\), so the bound on the whole Hilbert subspace follows without a bounded choice of witnesses.
The [spectral comparison](Yin_R_A0390_v1.md#injective-determinants) includes an atom at \(s\).
Subtracting the full nullity of \(A\) therefore leaves the claimed punctured inequality.
The substitution \(t=s^2\) gives the factor two for the Gram matrix even for a divergent integral.

### The projection and the ambient groups

In the [integral test](Yin_R_A0731_v1.md#finding) the least common multiple is one and finite direct powers preserve finite presentation and torsion-freeness.
Thus failure gives an integral matrix with nonintegral nullity, while a half projection forces at least one of the two nullities in (1) to be nonintegral.
The [free row calculation](Yin_R_A0201_v2.md#all-real-nullities) covers bounded rectangular inputs and gives injectivity on the kernel once its dimension is at most one, including equality.
For such \(T\) over the regular closure the range projection of \(V(1-T^\dagger T)\) then has trace \(\nu(T)\) and lies in the enlarged scalar regular closure.

The chosen direct power makes every product trace at most \(1/2\), and their sum is one.
For each complementary input, the [free intersection law](../literature/CK14/Yin_U001.md#ck14-u001) gives zero intersection even at the upper endpoint.
The [halving calculation](Yin_R_A0371_v1.md#recovery-in-overgroups) uses a bounded contraction after the affiliated inversion and works for each input in the same extension.
Only addition of the diagonal nullities is needed, so dependence among the outputs causes no problem.
The free, product and shift constructions retain torsion-freeness and enumerable presentations.
The [universal embedding](Yin_R_A0355_v1.md#conjugacy-orbit) covers countably generated recursive presentations, and replication on right cosets preserves traces and relative inverses.
No effective choice of embedding or membership of the half projection in the division closure is required.

### The two random matrices

The separate coefficient factor commutes with the lamps and shifts.
At zero net shift the same lamp site contributes the same bit on every visit, while distinct lamp factors give independent bits.
Uniform boundedness and spectral approximation extend the moment identity to both interval projections and the atom at zero.
Disjoint output coordinates make the input blocks reduce the Gram operator.
Summing origin positions gives each full block trace once, as confirmed by \(\sum_j(j+1)2^{-j-2}=1\) and \(\sum_{m,n\ge1}mn2^{-m-n-2}=1\).

The [odd-distance embeddings](Yin_R_A0389_v1.md#rank-jumps) use injective edge maps and free retracts.
Listing their presentations requires no word test, and the triangular equations for inverse letters still have unit pivots.
In the [interval system](Yin_R_A0390_v1.md#injective-determinants) the two boundary rows come from opposite cuts even for \(j=0\).
The propagated graph has the stated norm and only the output \(M_j a\) remains.
For the enumerable set example, the infinite cyclic generator has no fixed vector in its regular representation, whereas the trivial group gives nullity one.
Doubling the series keeps it within the scalar range.

In the [rectangle system](Yin_R_A0403_v1.md#uniform-nullities) the left cut fixes the first partial sum and the right cut tests the total.
This works also for width or height one.
The two cut events and the independent plane indices give exactly \(w_{mn}\), counting repeated letters by index.
Both block lifts and the signed-word expansion retain the input coordinates and identify the entire kernels.
Thus comparison on \([0,s]\) survives subtraction of the atom in each application.
Keeping the term of (3) for the chosen expansion and integrating gives (4).
Subgroup inclusion and (1) yield both finiteness equivalences, with the reverse implications furnished by \(Z\) itself.

### Computability in the word problem

Upper moment estimates apply uniformly to \(B\) and to every pattern.
The geometric tail after summing indices bounds the unexamined nullities independently of their values.
Subtracting both the auxiliary nullity and the remaining weighted sum from lower approximations to \(\nu(Z)\) gives convergent lower bounds after division by the selected weight.
The fixed words for \(A,B\) suffice for one algorithm, and specialization to \(Z\) gives both converses.
When \(L(Z)\) is finite the fixed integer bound controls the small positive spectrum by integration from \(s\) to one, and the other moment error decays geometrically at fixed \(s\).
Finally [individual trace computability](Yin_R_A0388_v1.md#computable-traces) applies in each indicated overgroup even with arbitrary complex constants, since its word problem is decidable in the given oracle and the included projection retains trace \(\nu(Z)\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1093_v1.md#statement) | All hypotheses, (1)–(4), half projection equivalence, enumerable sets, finiteness and oracle conclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1093_v1.md#argument) | All six proof sections, including the trace norm limit, recursive presentations, both block calculations, estimates and exclusions. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Matrix relative inverses and affiliated graph equations over the rational group ring. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Projected image, rank difference and trace norm limit with independent scales. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Closed spectral threshold and the two boundary rows of the bounded interval system. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality for countably generated recursively presented torsion-free groups. |
| [Finding](#finding) | [C779](../../claims/Yin_C_A0779_v1.md#decision-reviewed-corner-transfer) | Detection by integral matrices in the finitely presented torsion-free class. |
| [Finding](#finding) | [C248 v2](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Free row formula (8) for bounded operators, including nullity one. |
| [Finding](#finding) | [C429](../../claims/Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Halving bounded scalar nullities up to one half in a common extension. |
| [Finding](#finding) | [C447](../../claims/Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Markings at odd distances, embeddings and triangular linearization. |
| [Finding](#finding) | [C461](../../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities) | Rectangle equations and trace, effective letter expansion and weighted subtraction. |
| [Finding](#finding) | [C446](../../claims/Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Individual trace computability for projections over the complex division closure. |
