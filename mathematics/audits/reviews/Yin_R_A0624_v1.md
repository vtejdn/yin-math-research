---
author: Yin
---

# Independent review of additive prime contributions on the actual rational closure

## Finding

At 2026-12-15T19:32 UTC I independently checked for Yin the entire [C673 v1 candidate](../../claims/Yin_C_A0673_v1.md#decision-initial) at Git blob `ea3d96148b33902fb156530627592776049d87b8`.
I worked as a separate reviewing agent with no part in development.
My isolated context contained the fixed text, the [A0008 v2 contract](../../tasks/Yin_T_A0008_v2.md#contract) for scope, applicable rules, mathematical inputs and original sources.
I formed initial findings before consulting the earlier independent reviews and then checked the applicable overlap and additional attributions below.
No proposer discussion, drafts, strategy records or author defenses entered the review.

All three assertions hold for any one family satisfying C663 (1)–(2) with the stated Sylvester axioms.
Neither adjoint invariance nor faithfulness of the modular ranks is needed.
The extensions are unique for that family and take real values, potentially negative on inverses.
The argument uses \(D(G)\) on one arbitrary discrete group and proves neither permanence under products nor sufficiency of the weaker conditions in A0008.
This finding covers the Claim alone and makes no priority assessment.

### Integral comparisons

At fixed \(p\) write \(\delta_d(T)=d r(T)-f_d(T)\).
By [C663 (2)](../../claims/Yin_C_A0663_v1.md#statement) these are nondecreasing partial sums of nonnegative losses with finite limit \(v(T)\), including on singular rectangles by zero padding.
All rank operations in the proof take place at one precision until the use of (7), whose endpoint \(i=d\) follows from the zero matrix.

In the product lower bound the pivot \(I_n\) leaves \(-LM\) after eliminating the other two blocks.
In (5) the column order \(2,3,1\) leaves diagonal blocks \((B\ A)\) and \(\binom C{-A}\), with zero upper right block.
For (6) placing the second copy of the \(J\)-columns last gives diagonal blocks \((J,J',V)\) and \(J\) after the stated operations.
Thus all three estimates follow from invertible operations, block additivity and the triangular axiom for rectangular blocks.
At \(d=a+b\) the complementary ranks of \(P,Q\) are \(bn,an\).
Erasing \(PB\) costs at most \(f_d(PB)=f_b(B)\), while the excess over \(f_d(P)\) of the stacked column rank is at most \(f_d(AQ)=f_a(A)\).
This proves (1).
Under exactly the three full rank equalities of (2) the bounds give
\[
  \delta_{2a}(AB)\ge\delta_a(A)+\delta_a(B)\ge\delta_a(AB).
\]
Both outside terms have the same limit.
At a single precision the second inequality can be strict, as for \(A=B=p\) at \(a=1\).

### Two precisions and equal regular ranks

For the convexity calculation the transformed rows are
\[
 (X,0),\quad (0,p^jZ),\quad (0,X),\quad (-p^{j+2}Z,0).
\]
This gives \(2g(j+1)\le g(j)+g(j+2)\), and a diagonal left multiplier gives monotonicity.
The equal regular ranks at the endpoints bound \(g(0)-g(d)\) by \(\delta_d(X)\).
Thus the chord estimate (8) tends to zero with \(a\) fixed, without uniformity in \(a\).

In (9), \(f_d(P_0)=an+dm\) and \(f_d(V_0)=(d-a)n\).
The product lower bound with \(P_0\) gives the upper estimate since \(P_0V_0=0\).
Stacking that product above \((U_0,V_0)\) leaves the rank unchanged by projection back and gives diagonal blocks \(P_0U_0,V_0\).
The first has value \(f_a\binom X Z\), giving equality.
Apply (6) with \(J=\binom A{qC}\), \(J'=\binom B{qD}\) and \(V=V_0\).
Both extra column terms in (9) use the same \(n\), so they cancel.
Restriction gives the lower bound \(f_d(J)\ge f_d(A)\).
As \(r(A)=r(W)\), restriction equates all four regular ranks.
By (8) the excess \(f_a(W)-f_a(Y)\) is therefore at most \(\delta_d(A)-\delta_d(X)+(a/d)v(X)\).
Taking \(d\) to infinity first gives the asserted bound.
By (5) the same excess is at least \(f_a(X)-f_a(A)\), whose limit is the upper bound.
This proves the identity in (3), including rank zero.
Transposition to the opposite ring transports the ranks, reverses products and preserves the triangular axiom after block reversal.
This yields the row assertion for the original family.

### Affiliated equality and the extension

Jaikin-Zapirain uses right action on rows in [§1.1, pp. 466–467](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) and presents the affiliated rank for countable groups in [§3.2, pp. 476–477](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
For the left action on columns, taking adjoints of rows gives the left action of the adjoint matrix, with equal support traces by polar decomposition.
The support calculation works directly for every \(G\).
In the finite tracial matrix algebra the relative inverse identifies the affiliated image with the range projection module.
An invertible row operation restricts to an isomorphism of these modules, whose polar partial isometry equates the two projection traces.
An invertible column operation preserves the image.
For a square matrix, full trace of either support forces both supports to be the identity by faithfulness, so the relative inverse is a two-sided inverse.
This checks the use of the affiliated rank without countability or a bounded inverse.

In (10) the top row has regular rank \(n\) and subtraction of its \(H\)-multiple kills the bottom row.
For either column, subtracting the identities (3) at its two corners leaves the same difference \(v(B,B')-v(A,A')\).
For the test shear, right multiplication of \(B'\) by the integral lower shear with entry \(-C\) restores \(\operatorname{diag}(L,I)\).
The integral triangular comparison uses (2) only with full factors and full product.
For the two enlarged presentations, adding \((-CB^{-1},C'B'^{-1})\) times the pivot rows to the last row gives last entry \(D-CB^{-1}A+C'B'^{-1}A'=D'\).
The test shear therefore gives (13) independently of presentation even when the two pivot sizes differ.

The class (11) includes rational constants by integer pivots and is closed under block assembly and addition by direct sums of pivots.
For a full value, eliminating the pivot gives \(\operatorname{diag}(B,X)\), so \(X^{-1}\) is the bottom right block of \(W_X^{-1}\).
Taking \(W_X\) as a new pivot with the corresponding inclusion, negative projection and zero constant term represents this inverse in (11).
In (12), on last input \(t\), the second variable is \(-B_Y^{-1}A_Yt\), the third is \(Yt\), and the first is \(-B_X^{-1}A_XYt\).
The output is \(XYt\) in the required order.
This proves closure under products and verifies the actual ring used in (11).
For square units the stated permutations give diagonal blocks \(\operatorname{diag}(I,-I)W_Y,W_X\), while the pivot in order \(2,3,1\) is lower triangular with diagonal \(B_Y,I,B_X\).
The signs and permutations are integral units and have value zero.
This proves product additivity after pivot subtraction.
Direct sums use the same subtraction, with an empty pivot contributing zero.
Conjugacy to the inverse forces zero on shears for a real additive function, and elimination of \(W_X\) then forces (13).

### Logarithms and vanishing

I checked [Haagerup and Schultz, author edition pp. 3–7](../literature/HS07/Yin_U001.md#affiliated-logarithms), including the inverse law, fraction identities and Propositions 2.5–2.6.
The bound on p. 6 uses \(-2\log\Delta(B)\) by the preceding equality, and the fractions on p. 7 are available for both summands in \(M^\Delta\) by Lemma 2.4.
These are the two corrections recorded in the source unit.
I accept bounded multiplicativity at its recorded scope without re-auditing its foundations.
Multiplying the normalized log determinant by the matrix size gives the summed trace convention, and cutting by matrix units tests integrability of the positive logarithm entrywise.
On a full integral pivot the kernel is zero and \(D(G)\) gives a finite logarithm.
The reciprocal spectral law puts its inverse in the logarithmic ring, hence (11) puts both a full value and its inverse there.
The ordinary logarithm on these units is finite, is additive on products and block sums and vanishes on shears by sign conjugation.

For a fixed presentation (13) gives
\[
  \sum_p |v_p(X)|\log p\le\mathcal P(W_X)+\mathcal P(B)<\infty
\]
by the two nonnegative series for integral matrices.
Thus subtraction in (4) respects both additivities.
At \(p\) the rank at height \(d\) of the scalar \(p\) is \((d-1)/d\), and other primes are units there.
Prime factorization and the integral sign unit give \(w=0\) on nonzero rational scalars, hence also on their scalar matrices.
Every listed zero-logarithm pivot has all its prime contributions zero.
Those pivots and rational denominators have \(w=0\), a condition preserved on the pivots of sums, assemblies and (12) by triangular additivity.
Consequently \(w(X)=w(W_X)\ge0\) for full matrices over the indicated generated subring.
An inverse over the same subring gives the reverse inequality.
This includes all units over \(\mathbb QG\) and does not assume that every affiliated inverse stays in the smaller subring.

### Reuse and attribution

Removing later assessments and restoring the initial selectors in memory reproduced the candidate blobs of [R614](Yin_R_A0614_v1.md#finding) for C663 v1 and [R456](Yin_R_A0456_v1.md#finding) for C513 v1.
I reuse their independent coverage of C663 (1)–(2) and the general logarithmic ring argument of C513, respectively.
The latter requires no local indicability.
The proof uses the estimates in C663 (1)–(2), which C663 does not assert for every witness to its coefficient test.
The C662 v1 blob `d6a71c39967dcb94ee49734d4353b2dffcb4d3a6` matches the input identified in R614.
Only its rectangular axioms are needed, as checked also in [R613](Yin_R_A0613_v1.md#finding) and directly against [Hung and Li, Definition 2.7](../../literature/pdf/HL23--arxiv-v4.pdf#page=7).

For the elementary comparisons I checked [Jaikin-Zapirain, Proposition 5.1(1),(3)](../literature/JZ19/Yin_U001.md#epic-rank-linearization) on pp. 482–483 for sums and the scalar product bound, and [Jaikin-Zapirain and López-Álvarez, Lemma 1.1](../../literature/pdf/JL20--arxiv-v1.pdf#page=3) for convexity of ranks of powers of one element.
The rectangular product bound and convexity with fixed top block are proved directly here.
For (11) compare Jaikin-Zapirain §4.2 on p. 480 and [Mai, Speicher and Yin, §4.3](../literature/MSY23/Yin_U003.md#complete-division-closure-and-proposition-411) on published pp. 24–26.
The latter treats complex subalgebras and its scalar border on p. 26 needs the inverse and sign correction recorded in the source unit.
The integral construction and the equality of prime contributions for different presentations follow from the checked local operations.
These comparisons concern the specified passages only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C673 v1 statement](../../claims/Yin_C_A0673_v1.md#statement) | All quantifiers, (1)–(4), row and column assertions, uniqueness, convergence and the precise vanishing domains. |
| [Finding](#finding) | [C673 v1 argument](../../claims/Yin_C_A0673_v1.md#argument) | Whole proof, including (5)–(13), the two limits, actual affiliated equality, integral presentations, products and the logarithmic decomposition. |
| [Finding](#finding) | [C663 v1](../../claims/Yin_C_A0663_v1.md#statement) | Simultaneous existence and (1)–(2) for all integral rectangles, including finite precision bounds and summability. |
| [Finding](#finding) | [C662 v1](../../claims/Yin_C_A0662_v1.md#statement) | Sylvester axioms with rectangular diagonal blocks. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Support rank, units, row and column operations and actual rational closure. |
| [Finding](#finding) | [C513 v1](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Logarithmic ring, matrix entries, inverse law, summed trace and shears. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Definition 2.1, Lemmas 2.3–2.4 and Propositions 2.5–2.6 in the finite tracial case. |
| [Finding](#finding) | [Hung and Li](../../literature/pdf/HL23--arxiv-v4.pdf#page=7) | Definition 2.7 for rectangular matrices over unital rings. |
| [Finding](#finding) | [JZ19, Proposition 5.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Sum inequality and scalar instance of the product lower bound. |
| [Finding](#finding) | [Jaikin-Zapirain and López-Álvarez](../../literature/pdf/JL20--arxiv-v1.pdf#page=3) | Lemma 1.1 for powers, compared with the calculation leading to (8). |
| [Finding](#finding) | [MSY23](../literature/MSY23/Yin_U003.md#complete-division-closure-and-proposition-411) | Matrix inverse closure and the corrected Schur representation as a comparison over complex subalgebras. |
