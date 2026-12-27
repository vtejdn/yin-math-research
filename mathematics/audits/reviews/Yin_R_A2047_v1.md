---
author: Yin
---

# Integer ranks under a conjugation gap in a large group

## Finding

At 2026-12-27T12:15 UTC I independently checked the full [statement](../../claims/Yin_C_A2080_v1.md#statement) and [argument](../../claims/Yin_C_A2080_v1.md#argument) of [C2080 v1, initial input](../../claims/Yin_C_A2080_v1.md#decision-initial) for Yin.
I was a separate agent with no role in developing the proof.
I formed my findings from the fixed mathematics, the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary mathematical inputs, without development material or earlier verdicts on C2080.
I then checked the five selected dependency decisions and their descriptions of the scope of the reviews they adopt.
I used the direct results at the scopes below and did not re-audit their entire ancestry or inspect the other reviewers' records.

**Conclusion.**
The argument establishes the stated relations between (1) and the whole-group gap, the comparison (3), the criterion (2), its consequences and the example, with the quantifiers given.
For finitely generated torsion-free groups in this class the deletion question reduces to existence of all opposite rank residues.
Neither that existence nor the unrestricted Task is settled here.

### The subgroup and the coefficient tests

For the permutation action, writing \(a t=t' h_t\) on a finite left transversal bounds the squared displacement of the pointwise root mean square by the average of \(\|h_t\xi-\xi\|_2^2\).
For a cyclic quotient the same estimate holds for each kernel test on the chosen interval of lifts, while shifting the interval costs at most \(2/(2D+1)\) in squared norm.
One first chooses \(D\) for the finitely many powers in the original tests, then the vector for the resulting finite list of conjugates.
These arguments establish both required restrictions of the gap.
For the converse in \(G\), the subgroup on two basis lifts embeds under \(\theta\), so stabilizers outside \(N\) inject into cyclic centralizers.
In C2078 (6) each finite orbit subgraph has at most one independent cycle per component, giving boundary at least twice the vertex count and hence squared energy at least half the squared norm.
Adding the energy on the invariant summand supported inside \(N\) gives the claimed gap.

The image of the finite height-kernel test generates an infinite-index subgroup.
A missing signed edge allows an arbitrarily long new path, with one independent extra loop at each new vertex, also for the single base vertex of the trivial subgroup.
Completing partial permutations preserves the old spanning tree and these chosen basis edges.
Factoring the tests into lifted basis words and residual elements of \(N\) loses at most a fixed word-length factor in the gap.
The invertible change \(b_j\mapsto b_jz\) and the cyclic cover therefore give disjoint lists with a common gap for the conjugated \(b_j,v_j\).
The gap on the zero space requires no nontrivial test.
In the tower through \(G\) the first index is fixed, and the two varying endpoint powers cost \(O(s)\) letters in the fixed intermediate basis.
Recording the edges off the cycle's spanning tree does not increase that length.
The index grows linearly and all auxiliary pencil dimensions are polynomially bounded.

### The two directions of the dimension estimate

In the corner of \(p'\) the Gram element \(H=(1+c^2)p'+2ca\) has spectrum in \([(1-c)^2,(1+c)^2]\) and commutes with \(a\).
Subtracting \(\mathrm t(a)\) from the trace of the compressed involution on the range leaves \(2c\,\mathrm t((p'-a^2)H^{-1})\).
The trace of \(p'-a^2\) is half the squared commutator norm.
The two constant-coefficient tests have the same baseline trace since either lift preserves the traces of all entries of \(p\).
Thus the factor at \(c=1/2\) is \(2/9\).
For the adjoints the new involution is \(W^*XW\) and the unitary is \(W^*\), giving commutator with \(X\) itself.
In the forward direction \(W^*XW=\pm X\).

The nonidentity matrix characters are balanced by nondegeneracy of the binary commutation pairing.
The moment bound and polynomial growth give simultaneous average sign at most \(1/2\) in absolute value, hence squared commutator sum at least \(s\) times the squared norm off the repeated diagonal.
This holds for all projections after the choice is fixed.
Conditional on the translations of the \(X_i\), the shifts of the different \(W\)'s remain independent and uniform.
Two distinct choices of \(W\) have collision probability at most \(4|F|/d\) since \(F-F=F\).
The total failure probability is \(O(1/s)\).
Taking adjoints uses the same coordinate sets, even with \(D(v)\), so the two support bounds hold simultaneously.
The inverse norm bound, the row norm bound and multiplicity two give \(4\cdot4\cdot2=32\) in (9).

If \(\mathrm t(q)<t\), then \(\|P_i-q\|_2^2\le 2\mathrm t(D_0P_i)\).
The support of \(P_i-q\) has trace at most \(2t\), so the sum of the trace norm errors over the \(2s\) pair terms is bounded by \(\sqrt{2t}\sqrt{2s}\sqrt{2Ct}\).
Dividing by \(s\) in (8) gives the bound \(O(t/\sqrt{s})\) in (12), uniformly even for vanishing positive \(t\).
A unitary pair term of squared error at most \(2Ct/s\) transports repeated diagonals to repeated diagonals, giving (13) by least squares.
A whole list with total error at most \(2Ct/s\) then yields (14) for every unitary term.
Conjugating back by the original unitary exchanges \(e,f\) for the reverse test.
Comparison with \(z_i\) detects every \(b_{ij}\), while each half of (7) has weight \(d/2\) and their comparison detects \(v_{ij}\).
Thus the common gap kills the centered part of \(F'\) up to squared error \(o(t/d)\), and a single ordinary term gives the same estimate for \(E\).
Since \(\tau(e)=t/d\), this contradicts \(\|p-(t/d)I\|_2^2=t(1-t/d)\) for \(0<t\le3d/4\).
The strict loss excludes \(t=0\).

### Comparison and descent

For C1003 take all edge algebras equal to \(M_N\) and transport by the basis lifts of \(J/N\).
Reduced nonempty words have zero expectation onto \(M_N\), and the adjoint uses the inverse basis with the coefficients conjugated to the left.
In either orientation, the least containing vertex projection \(p_0\) gives \(\mathrm t(W)=\mathrm t(p_0)-\nu Y\) and \(W=\operatorname{lp}(Yp_0)\) for the full pencil \(Y\).
The subprojection of \(p_0\) killed by the first \(d\) coordinates has trace \(\mathrm t(p_0)-\mathrm t(f)\).
Its image loses at most \(\nu B_0\) and vanishes on the final \(d-n\) output rows.
Consequently the projected range there has trace at most \(\mathrm t(f)-\nu Y+\nu B_0\).
The separate coefficient ranges contain the required tests on those rows because the lower right coefficients vanish there, even when a letter is shared.
Each invertible test loses at most \(n\) dimensions on truncation.
Both strict nullity excesses would therefore put orthogonal projections of total trace greater than \(3d/2-n\) in size \(a+d\), impossible once \(d>6n\).

The resulting rank is maximal under variation of the added square block, so C2079's generic line argument retains it while making the block invertible.
Removing the pivot preserves both nullities.
Equality on the input side gives injectivity on the kernel modulo the lower image, and equality on the adjoint side fills the whole lower quotient.
Schur presentations and identity stabilizations preserve this comparison under rational coordinate changes.
Coset representatives multiply along the tower, scaling both dimensions by \(e=[\Gamma:J]\).
The same covers work eventually for every member of a fixed finite list.

For positive integer nullity \(h\), a zero target matrix with \(h\) rows gives an isomorphism onto \(U_J^{eh}\).
The stacked left inverse in C2079 maps that output block onto the kernel, so its Gram projection is rational.
The identity coset column recovers each bounded projection entry in \(\Gamma\), and nullity zero gives the zero projection.
Appending an opposite residue gives integer nullity, while a rational kernel projection itself realizes the opposite by Schur presentation up to an integer.
For rank of denominator \(m\), \(m-1\) copies suffice.
Closure under relative inversion follows using \(A^*A+\pi_{\ker A}\), and matrix regularity gives the converse.
C131 identifies the existential finite-rank witnesses for the same affiliated \(u\) with membership in \(R_\Gamma\), exactly the required deletion interface.

### The example

The group in C1222 contains a nontrivial embedded group by its C561 construction, and a nontrivial finite quotient would give a nontrivial permutation representation.
The two factors of \(K\) therefore die in every finite quotient.
The choices of \(h_L\) make the bilinear prescription single-valued with zero reversed term.
The cocycle identity follows by bilinearity, so the commutators generate every \(z_{L,gL}\) from translates of the single lift of \(e_1\).
Torsion projects trivially successively in \(P,A,Z\).

The three conjugates of \(b\) are free by the nonzero intervening powers of \(a\) in reduced products.
The two indicated basis changes give a free pair in the kernel of \(K\to W\times W\).
That kernel meets conjugates of each factor trivially.
For hyperbolic elements the axis action of the centralizer is by translations and has trivial kernel by edge freeness.
On \(D\setminus\{1\}\) every nonempty support is finite and the \(K\)-action on each indexing set is free by the graph projection.
A nonidentity element of the torsion-free \(K\) cannot preserve such a support.
This verifies the stabilizer hypothesis of C2078 (6).

Every finite-index subgroup contains \(K\) by its coset action.
Residual finiteness kills its image under any free quotient.
A nontrivial nilpotent normal image of \(D\cap G'\) would have a nontrivial center normal in the free quotient.
This center is cyclic since it lies in the centralizer of any of its nonidentity elements.
Its normalizer acts faithfully on the axis, and a reflection would have square fixing a vertex, contrary to freeness and torsion-freeness.
Thus the normalizer is cyclic and cannot contain the nonabelian free quotient.
Thus the quotient factors through the original \(F\).
Any finite freely projecting family prescribes a homomorphism on its free images in \(F\), giving one of the enumerated graphs.
Its central coordinate is fixed by all lifts, and a nonzero power belongs to \(D\cap G'\), contradicting the free-lift gap for that family.
This excludes every such test without implying a failure of deletion.

### Source scope

For attribution I checked Kapovich and Myasnikov, [KM02, arXiv v1, pp. 23–24](../../literature/pdf/KM02--arxiv-v1.pdf#page=23), Theorem 8.11, Remark 8.12 and Corollary 8.13.
The finite-rank free group and finitely generated subgroup here fit the finite-index free-factor assertion of Marshall Hall's theorem.
The proof ends with \(g\notin L\), whereas item 3 repeats \(g\notin H\) in this edition.
Taking the trivial subgroup and the coset action gives separation by finite quotients.
The local graph proofs establish the needed separation and the additional supply of basis letters directly.
I found no unresolved external proof input at the scope of C2080.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2080_v1.md#statement) | All gap hypotheses, both equivalences, numerical ranks, comparison for finite lists, deletion scope and separating example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2080_v1.md#argument) | Whole proof including both directions of the uniform estimate, simultaneous pencil bounds, descent and every finite-index free quotient in the example. |
| [Finding](#finding) | [C2079](../../claims/Yin_C_A2079_v1.md#decision-reviewed-free-quotients) | Cover construction, polynomial sizes, comparison after stabilization, generic pivot removal, rational operations and recovery of the original projection. |
| [Finding](#finding) | [C2078](../../claims/Yin_C_A2078_v1.md#decision-reviewed-free-lifts) | Cyclic centralizers and the permutation energy estimate (6) in both applications. |
| [Finding](#finding) | [C1003](../../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) | Least vertex projection, nullity and range equality (1)–(3) for the pencil and its adjoint. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Nontrivial finitely generated torsion-free group with no nontrivial finite-dimensional representations, used only to obtain the initial group of the example. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The existential witnesses detect the star-regular closure for every affiliated element of a finitely generated group. |
