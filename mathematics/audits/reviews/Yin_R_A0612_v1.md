---
author: Yin
---

# Independent review of the Sylow norm test for modular ranks

## Finding

At 2026-12-15T17:43 UTC a separate agent for Yin independently checked the full [statement](../../claims/Yin_C_A0661_v1.md#statement) and [argument](../../claims/Yin_C_A0661_v1.md#argument) of C661 v1, Git blob `394f3ef6654bfe2d03a3cb2f3dea4ec9b9a09da2`.
I had no part in development and used an isolated context with the fixed claim, the [A0008 v2 contract](../../tasks/Yin_T_A0008_v2.md#contract) for scope, applicable rules, the necessary upstream mathematics and original sources.
I formed my initial findings before reading the upstream review conclusions and excluded the proposer's discussions, working drafts and defenses.
I then checked the exact inputs of [R602](Yin_R_A0602_v1.md#finding) and [R611](Yin_R_A0611_v1.md#finding).
Removing the later assessment and restoring the initial decision link in memory reproduces the C651 v1 blob in R602.
The C660 v1 file inspected here matches the blob in R611.
I reuse their independent coverage of the quotient family's cyclic values and the finite group calculations specified below.

The estimates (1) and (2) and the equivalence using (3) and the cyclic tests hold with the stated quantifiers.
The uniformity in (1) concerns the error per row for \(m>0\), since the displayed absolute bound grows linearly in \(m\).
The result applies to every abstract Sylvester rank in the indicated coefficient setting.
It leaves open whether the hypotheses of C651 yield the norm values in (3) and supplies no Task completion assessment.

### The two inequalities for a finite \(p\)-group

Write \(q=|P|\).
The induction in C660 works over any field of characteristic \(p\).
For \(P\ne1\) the class equation gives a central element \(c\) of order \(p\) after taking a power.
If the augmentation ideal of the quotient has \(s\)-th power zero, then \(J^s\subseteq(c-1)kP\) by differencing within cosets, so centrality gives \(J^{sp}=0\).
Thus \(g-1\) strictly raises the filtration on the left regular module.
With deeper layers first and the input and output copies grouped by basis vector, the diagonal action produces an upper block triangular matrix with \(q\) diagonal blocks equal to \(X\).
The map \(h\otimes u\mapsto h\otimes hu\) has inverse \(h\otimes u\mapsto h\otimes h^{-1}u\), both right linear in the second coordinate.
It intertwines \(L_g\otimes 1\) with \(L_g\otimes g\) simultaneously, so invertible changes on the input and output copies reduce the rank to that of a scalar matrix.
Elimination and normalization give \(q r_P(X)\ge q r(X)\).
Since \(N_P kP=kN_P\), this gives \(r(N_P)\le1/q\), and nonnegativity supplies the other endpoint for \(\epsilon\).

For the right column module \(V\), each prefix of the chosen basis spans a submodule since \(v_i(g-1)\) belongs to a deeper layer.
In \(F_i(vx)\) substitution \(g=h x\) for \(x\in P\) gives \(F_i(v)x\).
Thus appending this row is multiplication by a matrix with a left inverse, preserving rank.
The functional \(\lambda_i\) vanishes on the preceding submodule and has value one on every \(v_i g^{-1}\), giving the last row \((0,\ldots,0,N_P)\) on the first \(i\) basis columns.
The triangular bound adds at least \(r(N_P)\) to the preceding rank, starting with the projection onto \(N_P\) for \(i=1\).
Equality of right column modules gives both factorizations even when their generating lists differ in length.
As \(\dim_k V=q r_P(X)\), this proves the lower bound with equality at \(N_P\).
Zero images and \(q=1\) give the asserted equalities directly.

### Defect of additivity

Changing the generating list of relations preserves its rank by mutual factorization.
For a redundant generator the relation expressing it has coefficient one there and the old relations have coefficient zero there.
Clearing its other entries gives the required identity summand, proving presentation independence by passing to the combined generator list.
In a short exact sequence the lifted quotient relations generate all relations modulo those of the submodule, giving the claimed sign of the defect by the triangular axiom.
The displayed involution conjugates \(\operatorname{diag}(1,0)\) to \(\operatorname{diag}(e,1-e)\), so the presentation by \(1-e\) gives \(D(eA)=r(e)\).

For \(d=\dim_k W\), the relations on a scalar basis have normalized regular rank \(d-d/q\).
Hence (2) puts \(D_P(W)-d/q\) between zero and \(\epsilon(d-d/q)\).
Inducing the presentation keeps its matrix and gives the same dimension for the rank on \(A\).
The left \(kP\)-module \(A\) is free on representatives of \(P\backslash B\).
Replacing \(x\) by \(u x\) with \(u\in P\) in (5) transfers \(u^{-1}\) across the tensor sign and cancels \(u\).
Replacing \(x\) by \(x y\) for \(y\in B\) in the sum for \(v y\) proves right linearity.
Multiplication after (5) is the identity since the number of terms is the invertible index.
The section commutes with module maps, splitting the induced sequence as the original and a complementary exact sequence.
Direct sum additivity and the nonnegative defect of that complement bound the original defect by the induced one.
The scalar dimensions cancel, leaving at most \(\epsilon(\dim_k L+\dim_k T)\), as in (6).

### Cyclic characters and constants

Inversion identifies the opposite algebra with the same group algebra and permutes the cyclic tests by \(\chi\mapsto\chi^{-1}\).
The simultaneous matrix quotient in C651 applies because \(k\) is algebraically closed.
Its kernel lowers a composition series of the regular module, hence \(I^b=0\).
Each layer \(MI^j/MI^{j+1}\) is semisimple over the quotient by the matrix unit decomposition.
Summing (6) on the successive submodules costs at most \(\epsilon\sum_{j=0}^{b-1}\dim_k MI^j\le b\epsilon\dim_k M\).

The prime-to-\(p\) roots used for lifting form cyclic groups of the required size by separability, splitting and the exponent argument.
Right multiplication by a \(p\)-regular element is diagonalizable, and the eigenvalue multiplicities on a cyclic subgroup are the dimensions of the images of its character idempotents.
Fourier inversion after the common lift therefore recovers these integers from \(\Phi\).
The full matrix quotient supplies every trace coordinate by a diagonal matrix unit, even if a simple dimension vanishes in \(k\).
Removing the commuting \(p\)-part changes the action by a nilpotent operator of trace zero.
Consequently the idempotent traces span in characteristic \(p\), so a full integer minor is nonzero modulo \(p\) and remains nonzero over \(\mathbb C\).
Independence of the simple characters and additivity now justify the composition multiplicities in (7) and the linear transfer to \(D_0\).

In the basis \(e_\chi h\) a cycle of length \(l>1\) for \(y\) has characteristic polynomial \(t^l-\alpha\) for the nonzero product of its weights.
As \(l\) divides the order of \(y\), its eigenvalues lift to a coset of the \(l\)-th roots, with sum zero.
A fixed coset has weight \(\chi(hyh^{-1})\), and each coset contributes \(|C|\) representatives.
Summing with coefficients \(\widetilde\chi(x)^{-1}\) cancels \(1/|C|\) and counts exactly the conjugators sending \(y\) to \(x\).
Each \(h\in B\) contributes once to the outer sum, with \(\Phi_M(hyh^{-1})=\Phi_M(y)\).
This proves (8) and the corresponding formula for normalized dimension by evaluation at the identity.

For \(E_\chi\) of dimension \(b/|C|\), (7) and the cyclic error bound the difference between \(D_0(E_\chi)\) and \(1/|C|\) by \((b^2\epsilon+\eta)/|C|\).
The inner sum has \(|C|\) terms, and the outer sum has at most \(b\) terms with \(|\Phi_M(x)|\le\dim_k M\).
Adding the error in (7) yields \((\eta+(b^2+b)\epsilon)\dim_k M\).
On \(M=\operatorname{coker}X\) the two dimensions are \(m-r(X)\) and \(m-r_B(X)\), with \(\dim_k M\le bm\).
This proves (1), and disjoint cosets give the converse tests for \(N_P\) and \(e_\chi\).

### Products and boundary cases

For every finite \(B\le Q^a\), the product of its projections is finite and the product of their Sylow subgroups has the full \(p\)-part of its order.
The norm there is the external product of the individual norms.
For the cyclic test the Fourier expansion on the projected cyclic groups selects precisely the tuples of characters restricting to \(\chi\), including trivial projections.
Their orthogonal image sum is direct, and multiplicativity assigns every summand the regular value.
Restriction from the product to \(B\) repeats its left regular action on right cosets with the same normalized rank.
Taking \(a=1\) proves necessity.
For the C651 family under its stable finiteness hypothesis at the fixed prime the cyclic values already hold on the quotient.

When \(q>1\) is a power of \(p\), the polynomial identity \((t-1)^q=t^q-1\) gives \(N_P=(x-1)^{q-1}\) for a cyclic generator.
Pivoting on the indicated unit gives the block \(-UV\) in that order.
Iteration yields \(r((x-1)^{q-1})\ge 1-(q-1)/q\) under the generator hypothesis.
For any nontrivial finite \(p\)-group, \(N_P\) is nonzero in the augmentation ideal and C660 (3) together with faithfulness gives \(0<r_{P,z}(N_P)\le z/q<1/q\) for \(0<z<1\), with the split substitutions preserved.
In the cyclic case C660 (4) gives \(z^{q-1}/q\).
The trivial group always has norm rank one.

### Source scope

I accept the existence of Sylow subgroups from Robinson's second edition for the finite groups and prime used here.
I checked its statement and applicability without reviewing its proof.
The remaining cited results identify established steps or comparisons for which the claim gives the needed arguments.
Jaikin-Zapirain and López-Álvarez explain the real-valued extension of Malcolmson's integer-valued correspondence for left modules.
Passing to the opposite ring and transposing the presentation gives the right module convention, with a block permutation restoring upper triangular form.
Webb's Chapter 4 exercise concerns ordinary complex characters.
His Chapter 10 exercise gives the modular induction formula itself, with \(t=h^{-1}\) matching the right coset convention.
The explicit coefficients and error estimate in (8) are checked above.
I checked the following passages for attribution and scope without a full external proof audit or a priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C661 v1 statement](../../claims/Yin_C_A0661_v1.md#statement) | All quantifiers, fields, normalizations, inequalities, equality tests and the application on all powers. |
| [Finding](#finding) | [C661 v1 argument](../../claims/Yin_C_A0661_v1.md#argument) | Whole proof through (1)–(8), the cyclic example, the positivity limitation and source comparisons. |
| [Finding](#finding) | [C650 v1 statement](../../claims/Yin_C_A0650_v1.md#statement) | Rectangular rank axioms, consistency, symmetry and external products. |
| [Finding](#finding) | [C651 v1 statement](../../claims/Yin_C_A0651_v1.md#statement) | Fixed prime, quotient family and regular cyclic values from assertion 1. |
| [Finding](#finding) | [C651 v1 finite groups](../../claims/Yin_C_A0651_v1.md#from-cyclic-idempotents-to-all-finite-groups) | Simultaneous matrix quotient, nilpotent kernel and trace spanning transferred to right modules. |
| [Finding](#finding) | [R602](Yin_R_A0602_v1.md#finding) | Unchanged C651 quotient and finite subgroup inputs. |
| [Finding](#finding) | [C660 v1 filtration](../../claims/Yin_C_A0660_v1.md#filtered-regular-matrices) | Nilpotence over arbitrary fields of characteristic \(p\). |
| [Finding](#finding) | [C660 v1 statement](../../claims/Yin_C_A0660_v1.md#statement) | Finite group faithfulness, split substitutions, the augmentation bound (3) and the cyclic value (4). |
| [Finding](#finding) | [R611](Yin_R_A0611_v1.md#finding) | Unchanged finite group bounds and substitutions in C660. |
| [Finding](#finding) | [Robinson, 1.6.16(i)](../../literature/pdf/Rob96.pdf#page=56) | Second edition, p. 39, existence of a subgroup of order the full \(p\)-part. |
| [Finding](#finding) | [Jaikin-Zapirain and López-Álvarez, Section 1](../../literature/pdf/JL20--arxiv-v1.pdf#page=3) | arXiv:2012.15844v1, pp. 3–4, rank axioms, power inequalities in Lemma 1.1 and orthogonal additivity in Lemma 1.2. |
| [Finding](#finding) | [Proposition 1.3(ii)](../../literature/pdf/JL20--arxiv-v1.pdf#page=4) | Same edition, pp. 4–5, module rank from matrix rank and attribution to Malcolmson. |
| [Finding](#finding) | [Webb, Corollary 4.3.8](../../literature/pdf/Web16--author.pdf#page=66) | Author text of 23 February 2016, pp. 59–60, parts (4)–(5) for the tensor conjugation and induction versus coinduction at the trivial subgroup. |
| [Finding](#finding) | [Webb, Chapter 4, Exercise 18](../../literature/pdf/Web16--author.pdf#page=78) | Pages 71–72, ordinary Artin induction as a comparison. |
| [Finding](#finding) | [Webb, Proposition 6.3.3(3)](../../literature/pdf/Web16--author.pdf#page=99) | Page 92, nilpotent augmentation ideal for a finite \(p\)-group in characteristic \(p\). |
| [Finding](#finding) | [Webb, Proposition 6.3.8](../../literature/pdf/Web16--author.pdf#page=101) | Page 94, semisimple radical layers for a finite dimensional algebra. |
| [Finding](#finding) | [Webb, Proposition 10.1.3](../../literature/pdf/Web16--author.pdf#page=177) | Pages 170–171, lifted eigenvalues and additivity in a modular system, realized locally by a common root identification. |
| [Finding](#finding) | [Webb, Theorem 10.2.2](../../literature/pdf/Web16--author.pdf#page=183) | Pages 176–177, Brauer character basis over a splitting field and recovery of composition multiplicities. |
| [Finding](#finding) | [Webb, Chapter 10, Exercise 4(a)](../../literature/pdf/Web16--author.pdf#page=192) | Page 185, induction of Brauer characters from finite dimensional subgroup modules in characteristic \(p\). |
| [Finding](#finding) | [Webb, Propositions 11.3.4–5](../../literature/pdf/Web16--author.pdf#page=205) | Pages 198–200, relative projectivity and splitting for invertible index. |
