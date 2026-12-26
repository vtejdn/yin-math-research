---
author: Yin
---
# Independent review of separations, complementary matrices and tree cuts in C1927

## Finding

At 2026-12-26T08:48 UTC I found the full [statement](../../claims/Yin_C_A1927_v1.md#statement) and [argument](../../claims/Yin_C_A1927_v1.md#argument) of the [initial decision of C1927 v1](../../claims/Yin_C_A1927_v1.md#decision-initial) correct under all three stated minima.
I reviewed this version in a separate agent context for Yin, with no role in its development.
I first checked the fixed mathematics, the relevant [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../../tasks/Yin_T_A0006_v2.md#contract) contracts and the parts of C1920 used in the proof, without development discussions, drafts or prior findings on C1927.
After forming my judgment I checked the [selected decision of C1920 v1](../../claims/Yin_C_A1920_v1.md#decision-reviewed-completions) and the scope and relationship declared in [R1885](Yin_R_A1885_v1.md#review-bindings).
They cover the unchanged reduction, completions, complementary pencils, forests and tail bounds used here.
I checked their application here without repeating the separate audits of the inputs to C1920.
The conclusions restrict a smallest failure and leave its existence open.

### Rank, loss and omission rows

For either pencil the block reduction of C1920 counts a constant rank-one coefficient times a translation as one occurrence, even in a rectangular matrix with additional constant columns.
Thus below \(d\) the rank is integral and in the two loss tests the relative inverse is controlled.
For a square unit equivalent by controlled units to \(\operatorname{diag}(I,S)\), its inverse and \(\operatorname{diag}(I,S^{-1})\) are related by controlled multiplications in both directions.
Applying C1920 (4) twice bounds \(L\) since the identity contributes nothing above \(e^s\) for \(s\ge0\).
This preserves divergence even for infinite logarithmic integrals.
All ranks here use the sum of the diagonal traces.

Extending a proper sublist to \(d-1\) columns and adjoining a fixed nonzero constant gives a basis by C1920 (1).
Consequently each projected endpoint has rank one, and the two at a remaining position span rank two by using \(Z_p,a_p\) together with \(Z_R\).
Adding constants after \(Z_R\) gives integral rank increments.
The relative inverse identifies each image with its range projection module, so zero increments preserve the image and a unit increment adds a free summand.
The same selection works on rows by taking adjoints.

For the two omissions, multiplying the row difference by \(Z_j(c)\) leaves just \(f_i^c Z_i\) at \(i\).
The other scalar in its value on \(b\), namely \(u=e_i^*Z_j(c)^{-1}b\), vanishes exactly on \([Z_R,c]U^{d-1}\).
Replacing column \(i\) of \(Z_j(c)\) by \(b\) gives rank \(d-1+\operatorname{rk}u\), so a nonzero \(u\) is a unit with controlled inverse in the loss cases by the shorter change of basis.
The pivot \(f_i^c Z_i\) in \(Z_i(c)^{-1}Z\) has rank \(1-\theta\) or has inverse at bounded \(L\) from \(Z^{-1}\), respectively.
Right multiplication by \(u\ne0\) preserves the applicable conclusion.
This proves both directions, including \(b=0\), and excludes distinct nonzero weighted translations by the length-one test.

### Separation and the occurrence count

The integral dimension of the combined projected spans exceeds \(m-1\), hence equals \(m\).
Without a crossing, each part with \(t\) pairs would have dimension at least \(t+1\) by constant completion, impossible for a direct sum.
Choosing bases at unit increments gives \([Z_R,C_P,C_Q]\) invertible.
Replacing \(Z_k\) there by any endpoint tests its coordinate in (1) by the same scalar pivot argument as for \(u\).
Clearing the first block leaves (3), unchanged even if an unused \(Z_k\) is replaced by a constant basis completion.
The latter would realize the failure with fewer than \(d\) occurrences.

For a shared \(k\), a unit coordinate in each part recovers \(Z_k\) modulo the other deleted columns.
Independence of \(Z_k,C_P,C_Q\) there makes the intersection exactly its line.
In quotient coordinates completed over the subgroup \(K\) of the other deleted labels, the two image projections and their meet extend from \(K\) by right cosets.
With \(A,B\) as in the proof, \(H=(I+AA^*+BB^*)^{-1/2}\) is injective and \(HA,HB\) are contractions since \(H(AA^*+BB^*)H=I-H^2\).
If \(g_k\notin K\), disjoint Fourier supports force both products to vanish.
Both endpoints would lie in the intersection line, contradicting their rank two before deleting \(k\).

For (2), a relation \(C_A z\in\operatorname{im}W_A\) projects into the prescribed zero intersection, forcing \(z=0\).
Replacing each discarded \(Z_k\) by its two constants preserves the representations with the same \(C_A\) coordinates.
Selecting independent columns of \(W_A\) and then independent rows of the enlarged matrix therefore gives \(F_A T_A^{-1}L'_A=V_A\).
The two diagonal pivots \(T_A\) in (4) leave (3) by substitution, with controlled changes in the loss cases.
The auxiliary columns cost at most \(|R|+|\Sigma\setminus(B_P\cup B_Q)|\) occurrences.
For a most frequent oriented translation \(g\), the choice \(h_P=1,h_Q=g^{-1}\) cancels both a forward \(g\) and a backward \(g^{-1}\).
Thus at most \(m-n\) further occurrences remain, proving (2).
If \(S V_P D\) is fixed constant, its submatrix on the basis columns is \(S\) times a diagonal unitary, giving control in both directions.
Using those constant rows with the column multipliers absorbed into the endpoint labels costs no auxiliary occurrences for \(P\).
Normalizing at each initial endpoint and canceling one crossing would then cost at most \(|R|+m-1\).

Each shared line meets a part in dimension zero or one by integrality.
If each lay in a part, assigning all to the opposite parts would contradict (2).
Two distinct lines can both be assigned to the opposite part when contained in the same part, and otherwise to different parts that they meet trivially.
All copies of the assigned lines may be included.
Together with the single-line case, (2) forces at least three distinct lines and at least \(n+2\) shared positions.

### Complementary matrices and cycles

The projected maps \(A,B\) are onto by the combined span calculation.
In \(AB^*\), the \(V_R V_R^*\) term vanishes by \(U_X X_R=0\) and the \(W_R W_R^*\) term by \(U_Y Y_R=0\).
Both kernels have dimension \(m\) in \(U^{2m}\), giving \(\ker A=\operatorname{im}B^*=(\ker B)^\perp\).
Restriction of relations to the \(P\) slots is a selfadjoint coordinate projection, so it preserves one kernel exactly when it preserves the other.
Slot reversal with label inversion preserves each oriented crossing.

Subtracting the basis expansion in (1) detects precisely the nonzero \(k\) coordinates of lifts \(M_T z=X_R t\) for relations supported in \(P\).
With \(z=B^*w\), the condition on \(w\) is \(w\perp E_Q^Y\).
The surviving term gives \(t_k=-u_0^*w\) because \(u_1=u_0g_k^{-1}\) gives \(u_0+u_1g_k=2u_0\).
In reverse, \(u_0=-u_1g_k\) gives \(-u_0g_k^{-1}+u_1=2u_1\).
Taking orthogonal complements proves both usage criteria.
Assigning the contained lines of \(\Sigma_X\) to their opposite parts leaves precisely \(\Sigma_X\cap\Sigma_Y\) in (2).

A proper cycle would exhaust the sum of its vertex lines by its edge columns and prevent a constant completion.
For a spanning cycle the vertex representatives complete \(Z_R\) by integrality, also after replacing one by the other endpoint on that line.
This gives the controlled changes defining \(v_p\).
Substitution in (5) leaves \(1-v_m g_m\cdots v_1g_1\) in that order, with the claimed rank or inverse tail.
A monomial \(v_p=\lambda h\) would make the vertex block constant after multiplying its second column by \(h^{-1}\).
For parallel edges, membership from the two omission tests is equality of lines by rank one.
Such a cycle requires at least three shared positions in \(R\), each with a redundant label.

### Tree cuts and uniformity

Projecting \(\ker M\) onto the slots of a cut has kernel of dimension \(|A^c|-r_M(A^c)\), giving the stated equality of cut costs for \(M,N\).
In (6) each head-side sum of a zero-sum tuple lies in both side spans since each incident intersection lies in the span of the side containing its vertex.
At a vertex the signed contributions are the negatives of the sums on its neighboring branches, hence recover the tuple there.
Leaf elimination proves injectivity and the slots give surjectivity.
The lifted matrix therefore adds an identity block of size \(\sum_e\lambda_e\) up to a bounded basis change and shear.
After the vertex multiplications, each changed edge costs at most \(\lambda_e\) rank-one translations, each unchanged edge costs zero and each canceled original column saves one.
Minimality gives (T).

In the star indexed by the vertex values all \(d\) original translations cancel.
The total cut cost is bounded above by the number of nonroot lines off the center, at most \(d\).
Equality forces every nonroot line off the center and every leaf span to have full line count and lie in the complementary span.
Rooting at the start of a path gives its terminal value as the inverse of the ordered translation product.
I also checked both examples.
The sum-zero plane and the relation \((1,1,-1)\) give the complementary star in the first.
In the second the four distinct lines form a circuit, so every nonempty proper slot cut costs at least one, while exponents \(1,2,-3\) permit at most one cancellation across a cut and have zero sum.

Removing empty leaves and suppressing empty degree-two vertices preserves the left side of (T) and cannot increase its right side.
Reduced trees have bounded size for \(2d\) slots.
Together with the finite basis, orientation and subset choices, this allows fixed coefficient patterns on a violating subsequence, with varying group elements throughout.
The constant matrix in the exclusion and each scalar multiplier tested for a monomial are fixed in the sequence assertions.
No bound uniform in their heights is required.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1927_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T08:46 UTC and its selected mathematical inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1927_v1.md#statement) | All three minima, omission rows, separation and usage in both matrices, cycles, tree and path bounds, and fixed-data sequence quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1927_v1.md#argument) | Complete proof including (1)–(6), (T), subgroup and tail comparisons, both examples and the uniformity argument. |
| [Finding](#finding) | [C1920](../../claims/Yin_C_A1920_v1.md#decision-reviewed-completions) | Shorter rank-one reductions, length one, both complementary pencils, constant completions and forests, subgroup coordinates and two-sided use of (4). |
