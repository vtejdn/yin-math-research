---
author: Yin
---

# Independent review of integer rank from the support of a kernel projection

## Finding

At 2026-12-27T08:33 UTC I independently checked for Yin the whole statement and argument of [C2052 v1](../../claims/Yin_C_A2052_v1.md#decision-initial), fixed at 2026-12-27T08:31 UTC.
I was an isolated reviewing agent outside proof development.
I formed my mathematical judgment from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the necessary mathematical inputs before consulting the selected decisions and review findings for the dependencies.
I received no development discussion, draft, defense or earlier verdict on C2052.

I find the integrality, linear form and formal lift correct under (1), (3) and the exclusion of (2).
This is a sufficient condition for the summed regular trace in A0001.
It leaves open the unrestricted question and whether (1) alone excludes (2).
There is one attribution omission in the supplied text, identified below, with no missing proof step.

### Reduction and recovery on the fibers

Include \(Z\) itself in the countable subgroup even when the list is empty.
Convolution on each right coset is a copy of the subgroup operator, so the projection, its identity coefficient and evaluation of the forward formal lift are compatible with inclusion.
The quotient of the subgroup embeds in \(Q\), with the same \(B_i\) and their products.
Selfadjointness makes the union of entry supports invariant under inversion.
An intersection through \(q\) is \(B_iq\cap qB_j=(B_i\cap qB_jq^{-1})q\), which in the exceptional case of (1) equals \(B_i\).
This gives (5) for either orientation of the initial cover.

The sum of absolute coefficients bounds the norms before and after central specialization.
The powers in the argument thus give uniformly bounded measurable matrix coefficients converging to the corresponding projection coefficients.
Orthogonality of characters extracts the coefficient at \(zv_q\) using \(\overline{w(z)}\), and bounded convergence passes this identity to the limit.
Outside the quotient cover every Fourier coefficient in \(z\) vanishes, so completeness and countability give one conull set for (6).
This also works on the singleton dual.

Compression to the subgroup retains the full coefficients there since each outside translation sends that subspace into an orthogonal coset.
The compressed polynomial limits give bounded subgroup operators, which extend by the regular copies on right cosets with the same norms.
The overlap corrections in (7) are finite by (1).
In \(P(w)A_w^*=0\), two output right cosets of different indices meet, if at all, in a translate of a finite intersection.
Consequently \(F_i A_w^*\) has polynomial entries.

The averaged rational projection in C2049 supplies a \(J_i\)-invariant complement whose lattice, together with \(Z\), has full rank in the normal abelian core enlarged by \(Z\).
This works without primitivity of \(Z\).
It gives finite \(Y_i\)-coset lists and invariance of the lifted Laurent field under \(J_i\), hence closure of \(L_i\) under multiplication and adjoints.
In the coordinates \(f u_x\), right multiplication sends the representative to a scalar times a lifted monomial times the new representative, leaving \(f\) on the left.
The row operator is therefore Laurent, and all its outputs are retained.

Adjunction takes any extended kernel row to a column killed by \(A_w\) and preserves orthogonality.
Since \(P(w)^*=P(w)\), its identity input column restricts under adjunction to the corresponding row of \(F_i\).
This proves the orthogonality of \(d-v\) against the restricted row kernel, as required for the adaptation of C2039 (7).
With \(M=M_i\), multiplication on the right by \(I-MM^\dagger\) projects onto this kernel, and \(vMM^\dagger=bM^\dagger\).
The pointwise projection is measurable and bounded, so applying it to \(d-v\) gives a square-integrable kernel section and hence zero.
This gives (8) even at generic rank zero.
At positive generic rank, a maximal nonzero minor supplies a generalized inverse away from its Haar-null zero set.
The Gram projections onto the ranges of \(M^*\) and \(M\) on the left and right of that inverse give \(M^\dagger\), rational since adjoints preserve Laurent polynomials on the torus.
Thus the recovered entries evaluate to the bounded \(F_i\), with no separate boundedness requirement on the inverse factors.

### Mixed products

For the first array assertion, restriction to the minimal column space after choosing the minimal row space preserves the row minimality property.
Indeed on a proper row subspace the support was already in a strip before the column restriction.
Each new row nonzero on the remaining columns has a proper annihilator in the chosen column space, and the same holds with the roles reversed.
Removing the zeros and the used positions costs a finite union of strips at each finite stage.
The remainder cannot be supported on a strip, so alternating choices give the full infinite rectangle.

For the second assertion, the two ordered membership patterns give at most \(2^{2d}\) colors on unordered pairs for \(d\) exceptional sets.
The nested infinite tails and selection of vertices with the same outgoing color give homogeneity.
Each strict triangle then contains arbitrarily large finite squares, excluding every set bounded along either axis.
Splitting the homogeneous indices avoids the diagonal.
The homogeneous set step is the \(r=2\) case of [Ramsey, Theorem A, p. 264](../../literature/pdf/Ram30--umd.pdf#page=1).
I verified the statement in the journal scan for attribution.
The supplied argument proves this case directly and should credit the theorem.
No external proof of this step is needed.

For (9), write \(u_{xe^{-1}}u_e=c_e u_x\) and \(u_e^{-1}u_{ey}=d_e u_y\).
Associativity gives
\[
 c_e d_e\alpha(x,y)=\alpha(xe^{-1},ey).
\]
As \(e\) runs through \(B_i\cap B_j\), the pairs \((xe^{-1},ey)\) run once through all representations of \(xy\).
Thus the averaged array has finite rank and satisfies exactly (10), also when the intersection is trivial.
Bounded factors allow coefficient computation by \(L^2\) approximation, and each such convolution sum has only finitely many contributing pairs.

A nonzero averaged entry must be canceled in the projection identity by another ordered product, a single coset or a point.
For \(xy\in B_a v\), fixing \(y\) leaves at most \(\lvert B_i\cap B_a\rvert\) choices when \(a\ne i\).
For \(a=i\) one needs \(y\in B_j\cap B_i v\), a finite set.
For \(xy\in vB_a\), fixing \(x\) gives the bound \(\lvert B_j\cap B_a\rvert\) when \(a\ne j\), and otherwise \(x\in B_i\cap v B_j\).
Hence both array assertions apply and absence of strip support would force (2).
Finite subgroup axes already give strip support.

### Formal identities and scope

Linear evaluation in C2050 embeds the bounded part of each \(L_i\) into the functions on \(B_i\) by Fourier coefficients.
On each finite span the coordinate evaluations span its dual, so paired evaluations separate algebraic tensors.
Truncating first to the finite rows and then to the finite columns on the complementary rows therefore recovers (9) in the tensor product itself.
Multiplication gives the original formal product because the inserted units cancel, and each remaining summand has a polynomial factor.
This avoids assuming evaluation is injective on arbitrary products.

Moving a left group label to the right conjugates the lifted field.
For conjugators \(s,t\) in \(Q\), (1) applied to \(s^{-1}t\) gives finite intersection unless the indices agree and \(s^{-1}t\in B_i\).
In the exceptional case the lifts differ on the right by an element of \(J_i\), preserving \(Y_i\).
Otherwise the intersection is trivial since each lattice is torsion-free.
After combining equal fields and absorbing trivial lattices into the polynomial, the conjugates have actual group lifts and their denominators are inverted by conjugation.
These are exactly the conditions used in C2050's linear injectivity argument, including for the adjoint expression.
It follows that both identities hold formally.
The original expression still belongs to \(V_w\) and evaluates to the full kernel projection on one conull set.
C2050 (3) therefore gives the stated lift and integer trace without choosing measurable lifts or requiring a determinant bound.

For the free product test, finite kernels permit nonidentity images on both axes, and reduced words of length two distinguish the ordered pair of factors.
In the amalgam the retraction embeds \(D\), the common \(Z\) is central, and killing it gives precisely the indicated free product.
Each direct product embeds since its quotient factor embeds and \(Z\) embeds.
Each factor preimage is then the corresponding subgroup since it contains the whole kernel \(Z\).
Cyclic reduction puts every finite-order image into a conjugate of a factor, so torsion-freeness of the preimages suffices.
Distinct conjugate factors intersect trivially outside the stated exception by reduced words.
This also allows torsion in \(D/Z\).

I checked the selected decisions below and the applicable independent coverage of [R2016](Yin_R_A2016_v1.md#finding), [R2017](Yin_R_A2017_v1.md#finding) and [R2006](Yin_R_A2006_v1.md#finding).
I use their unchanged inputs at those scopes without a new audit of the underlying external proofs.
The conditional trace assertion of C2039 is unused.
In L172 the diagonal equation forces \(B^{-1}\), whose positive words cover the quadrant after abelianization.
The independent lamp differences force a bounded coset sum to vanish off the union, and the commutator determinant puts each virtually abelian coset image in an affine line or point.
This confirms the motivation only.
Apart from the Ramsey attribution above I found no missing source at the reviewed interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2052 v1 statement](../../claims/Yin_C_A2052_v1.md#statement) | All hypotheses and conclusions (1)–(4), both coset orientations, linear form and formal lift. |
| [Finding](#finding) | [C2052 v1 argument](../../claims/Yin_C_A2052_v1.md#argument) | Whole argument (5)–(10), both array assertions, formal reduction, descent and examples. |
| [Finding](#finding) | [C2049 v1](../../claims/Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Normal finite-index lattices and invariant free complements. |
| [Finding](#finding) | [C2050 v1](../../claims/Yin_C_A2050_v1.md#decision-reviewed-character-descent) | Twisted evaluation, linear injectivity including the conjugated lattices, and full-measure descent under (3). |
| [Finding](#finding) | [C2039 v1](../../claims/Yin_C_A2039_v1.md#decision-reviewed-cyclic-remainders) | Extension by zero and kernel orthogonality in (7), checked here for twisted rows and several Laurent variables. |
| [Finding](#finding) | [L172 v1](../../ledger/Yin_L_A0172_v1.md#keeping-the-original-matrix) | Motivation concerning the original matrix and inverse equation only. |
| [Finding](#finding) | [Ramsey, Theorem A](../../literature/pdf/Ram30--umd.pdf#page=1) | Attribution for the finite coloring of pairs in the second array argument, proved locally. |
