---
author: Yin
---

# The rank condition and Sylvester matrix ranks on a single ring

On 15 December 2026 UTC I sought a version of [C650](Yin_C_A0650_v1.md#statement) for the single-group question of [A0008](../tasks/Yin_T_A0008_v2.md#contract) and [S40](../strategies/Yin_S_A0040.md#current-question).
The following argument answers [Hung and Li, Questions 3.4 and 3.5](../literature/pdf/HL23--arxiv-v4.pdf#page=9) in the affirmative.
The key is to retain an upper triangular matrix with a long repeated diagonal.
At a step erasing one off-diagonal block, shift one part of the diagonal by half the previous gap.
This allows later changes of rows and columns over the same ring.

## Statement

Let \(R\) be an arbitrary nonzero associative ring with identity.
All modules used for matrix images are right modules on columns.
The rank condition excludes \(I_a=UV\) with \(U,V\) of sizes \(a\times b,b\times a\) for \(a>b\).
Stable finiteness means that in every square size \(UV=I\) implies \(VU=I\).
A Sylvester matrix rank on finite rectangular matrices over \(R\) is nonnegative, vanishes at zero, gives the scalar identity value one, is additive on block direct sums, gives products at most the smaller rank of the factors, and gives block upper triangular matrices at least the sum of the diagonal ranks.
The two diagonal blocks can have different rectangular shapes.
A state on \(K_0(R)\) is a real additive function on the projective class group, nonnegative on classes of finitely generated projectives and taking value one on \([R]\).

1. The rank condition is equivalent to existence of a Sylvester matrix rank on \(R\).
   In particular every nonzero stably finite unital ring has such a rank.
2. Every state on \(K_0(R)\) is the restriction of a Sylvester matrix rank, evaluating a matrix idempotent on its image module.
3. Suppose the rank condition holds.
   For rectangular \(X,Y\), let \(d_n(X,Y)\) be the smallest \(d\ge0\) for which **some** block upper triangular matrix with \(n\) diagonal copies of \(X\) factors through \(Y^{\oplus n}\oplus I_d\).
   A factorization through a matrix \(B\) means a product \(UBV\) with arbitrary compatible matrices over \(R\).
   Then
   \[
        \lim_{n\to\infty}\frac{d_n(X,Y)}n
         =\inf_{n\ge1}\frac{d_n(X,Y)}n
         =\max\{0,\ \max_r(r(X)-r(Y))\},                             \tag{1}
   \]
   where \(r\) ranges over all Sylvester matrix ranks.
   In particular setting \(Y=0\) computes the largest rank of \(X\) by ordinary inner ranks of triangular matrices.

These conclusions make no assertion of faithfulness, integrality, or realization in a von Neumann regular ring.
On the group rings over a field or over the integers in A0008, the augmentation already supplies a rank by composing with ordinary rank over the field or over the rationals.
The purpose of the comparison below is to impose additional values or inequalities on a rank.

## Argument

### Shifting the two parts of the diagonal

Use [Hung and Li's matrix Malcolmson preorder, Definition 3.1](../literature/pdf/HL23--arxiv-v4.pdf#page=8).
Write \(X\preceq Y\) if there is a finite chain from \(Y\) to \(X\) using
\[
  B\ \longmapsto\ U B V,\qquad
  \begin{pmatrix} C & Z\\0&D\end{pmatrix}
         \ \longmapsto\ \begin{pmatrix} C&0\\0&D\end{pmatrix}.           \tag{2}
\]
Suppose the second step occurs \(h\) times in this chain.
For every \(n\ge1\) there is a block upper triangular matrix \(W\) with \(n\) diagonal copies of \(X\) such that
\[
                        W=U'\,Y^{\oplus(n+2^h-1)}\,V' .                 \tag{3}
\]
In particular the extra number of copies does not depend on \(n\).

Indeed when the current matrix in the chain is \(B\) with \(j\) erasures still to come, keep a factorization through the original \(n+2^h-1\) copies of \(Y\).
Its output has \(m=n+2^j-1\) diagonal blocks \(B\).
Its only possible off-diagonal blocks are in positions \((a,b)\) with \(b-a\ge2^j\).
Start with the block direct sum of \(Y\).
For a multiplication step apply direct sums of \(U,V\) on the two sides, preserving the gap.

For an erasure put \(q=2^{j-1}\), so the current gap is \(2q\).
Split the rows and columns within each block according to \(C,D\) in (2).
For each \(i=1,\ldots,m-q\), take the rows of the \(C\) part of old block \(i+q\) and then the rows of the \(D\) part of old block \(i\).
Do the same for the columns, using the corresponding column widths.
These are selections and permutations, so preserve the required factorization.
In position \((i,i)\) the two retained diagonal pieces are \(C,D\).
The old upper block \(Z\) at index \(a\), if retained, now connects row block \(a-q\) to column block \(a\).
The other mixed block of an old diagonal is zero.
An old off-diagonal entry between blocks \(a,b\) with \(b-a\ge 2q\) moves to blocks whose column index exceeds the row index by at least \(q\), since each index changes by zero or by \(-q\).
Thus the new diagonal is exactly \(\operatorname{diag}(C,D)\), the new gap is \(q\), and the number of blocks is \(n+q-1\).
Induction ends with (3), even with zero widths interpreted by deletion.

### Rank condition and projective comparison

If \(I_a\preceq I_b\), the left side in (3) is invertible by the finite geometric series for a strictly upper triangular matrix.
Thus \(I_{na}\) factors through \(b(n+2^h-1)\) columns.
The rank condition gives \(na\le b(n+2^h-1)\) for every \(n\) and hence \(a\le b\).
Conversely an ordinary factorization is already an allowed step.
This proves part 1 by [Hung and Li, Proposition 3.2](../literature/pdf/HL23--arxiv-v4.pdf#page=9), or directly by the order argument below.
Stable finiteness implies the rank condition by padding a shorter factorization with zeros, since the reverse product would have a zero row.
Every Sylvester rank implies the rank condition by applying the product inequality.

If \(P,Q\) are matrix idempotents with \(P\preceq Q\), compress (3) on the left and right by \(P^{\oplus n}\).
As an endomorphism of \((\operatorname{im}P)^{\oplus n}\) the compression has identity diagonal and is invertible by the same finite series.
It still factors through \((\operatorname{im}Q)^{\oplus(n+2^h-1)}\).
Indeed insert \(Q^{\oplus(n+2^h-1)}\) twice in the factorization and restrict the intermediate module to its image.
Composing with the inverse of the compression exhibits a split inclusion.
Consequently any state \(\varphi\) on the projective group satisfies
\[
               n\varphi(\operatorname{im} P)
                  \le (n+2^h-1)\varphi(\operatorname{im} Q),
           \qquad \varphi(\operatorname{im} P)\le\varphi(\operatorname{im} Q).
                                                                        \tag{4}
\]
We have used no commutation of entries and no tensor product.

### Passing to an additive state

Here are details of the order argument, also needed for (1).
Take the monoid of matrices modulo mutual comparison in (2), with block sum as addition.
Comparison is preserved by adding any one matrix since the first step of (2) admits identity summands and the second can group the extra summand into one diagonal block.
Permuting rows and columns gives mutual comparison.
Let \(L\) be the Grothendieck group of this monoid, rationalized by tensoring over \(\mathbb Z\) with \(\mathbb Q\).
Write \([X]\) for a matrix class in this space.
Order by the cone of nonnegative rational multiples of differences \([Y]-[X]\) with \(X\preceq Y\).
Sums reduce to a single such difference by clearing denominators and taking direct sums.
No antisymmetry is required.
The element \(u=[1]\) is an order unit since a matrix lies between zero and the identity on its columns.

If \([X]\le[Y]\), there are an integer \(a\ge1\) and a matrix \(Z\) such that
\[
                        X^{\oplus a}\oplus Z\preceq Y^{\oplus a}\oplus Z .
\]
Indeed clear the rational denominator and multiply out any torsion in the group equality to obtain
\(a([Y]-[X])=[T]-[S]\) before rationalizing with \(S\preceq T\).
In the monoid \(a[Y]+[S]+[W]=a[X]+[T]+[W]\) for a common direct summand \(W\) by the definition of group completion.
Use \(Z=S\oplus W\).
Reusing this \(Z\) for successive comparisons and then discarding it on the left and bounding it on the right by the identity on its \(l\) columns gives
\[
           X^{\oplus at}\preceq Y^{\oplus at}\oplus I_l
                               \qquad(t\ge1).                            \tag{5}
\]
This is the completion argument of [C650](Yin_C_A0650_v1.md#extending-through-the-group-completion).

Under the rank condition, (5) with \(X=1,Y=0\) rules out \(u\le0\) by the identity comparison following (3).
Thus the function sending \(u\) to one on its rational span is positive.
Given a state on \(K_0(R)\), we can start on the entire rational span of the matrix idempotents.
Indeed a rational order comparison there gives, after clearing denominators, \([P]\le[Q]\) for block sums of idempotents.
Use (5) on \(P,Q\), and then (4) at each fixed \(t\), to see that
\[
               at\varphi(\operatorname{im}P)
                   \le at\varphi(\operatorname{im}Q)+l .
\]
Letting \(t\) increase gives monotonicity on the span, including both directions of equality, hence well-definedness.
A state on \(K_0(R)\) alone already implies the rank condition since a shorter factorization of \(I_a\) embeds its free module as a summand of a smaller one.

Extend either positive rational-linear functional \(f\) from its subspace \(V\) containing \(u\) to all of \(L\).
For \(x\notin V\) assign any value in
\[
         \left[
              \sup_{\substack{v\in V\\v\le x}}f(v),
              \ \inf_{\substack{w\in V\\x\le w}}f(w)
         \right].
\]
The order unit ensures finite endpoints and monotonicity orders them.
Dividing by the nonzero rational coefficient of \(x\) in each new inequality proves positivity on the enlarged subspace.
[Zorn's lemma](../literature/pdf/Hun74.pdf#page=39) gives an extension to \(L\), since a chain has an upper bound by union.
Its values on matrices give exactly the rank axioms by (2), proving parts 1 and 2.
In the reverse direction a rank defines a positive normalized rational-linear functional by monotonicity in (2) and additivity, so all ranks occur this way.

### A formula for the largest difference of ranks

Write \(x=[X]-[Y]\) and take the initial space to be \(\mathbb Q u\).
The interval argument shows
\[
                       \max_r(r(X)-r(Y))
                        =\inf\{c\in\mathbb Q:x\le c u\}
                        =:\alpha .
\]
If \(x\in\mathbb Q u\), this follows directly from \(u\not\le0\).
The integers \(d_n=d_n(X,Y)\) are finite by allowing enough identity columns.
Every rank gives \(n(r(X)-r(Y))\le d_n\) by triangular comparison, so \(d_n/n\ge\max(0,\alpha)\).

Take any nonnegative rational \(c=s/t>\max(0,\alpha)\) with \(t\ge1\).
Then \(t[X]\le t[Y]+s u\).
By (5) there are \(a,l\) such that for every \(j\ge1\)
\[
                 X^{\oplus atj}\preceq
                          Y^{\oplus atj}\oplus I_{asj+l}.
\]
Fix \(j\).
Use (3) on this chain, with \(h\) its number of erasures and \(e=2^h-1\).
With \(N\) diagonal repetitions of \(X^{\oplus atj}\), we have \(Natj\) diagonal copies of \(X\).
The right side has \((N+e)atj\) copies of \(Y\) and \((N+e)(asj+l)\) identity columns.
Replace the \(eatj\) surplus copies of \(Y\) by identities on their \(v\) columns.
Thus
\[
                   d_{Natj}\le (N+e)(asj+l)+eatjv .
\]
First let \(N\) tend to infinity at this fixed \(j\), then let \(j\) tend to infinity.
This gives \(\inf_n d_n/n\le c\), and \(c\) can be decreased to \(\max(0,\alpha)\).
Finally \(d_{n+m}\le d_n+d_m\) by direct sums.
Writing any large index as a multiple of \(n\) plus a remainder less than \(n\) proves convergence to the infimum.
This completes (1).

### Relation to the questions on matrix ranks

The single-ring questions and the equivalence using comparisons of identities are from [Hung and Li, arXiv:2201.01432v4, Definition 3.1, Propositions 3.2–3.3 and Questions 3.4–3.5, pp. 8–9](../literature/pdf/HL23--arxiv-v4.pdf#page=8).
We also compared their [Lemmas 2.1–2.2](../literature/pdf/HL23--arxiv-v4.pdf#page=4) and [Theorem A.2](../literature/pdf/HL23--arxiv-v4.pdf#page=33) for completion and extension of states.
For the extension argument on ordered groups compare [Goodearl and Handelman, Theorem 3.2](../literature/pdf/GH76.pdf#page=8).
The proofs above include the required steps.
The earlier [tensor calculation of C650](Yin_C_A0650_v1.md#the-matrix-comparison) gave an actual factorization of an external tensor power through polynomially many copies of another external tensor power.
Formula (3) gives triangular matrices at the original ring.
In turn, (4) applies even when the ring has no field of scalars.
The additional multiplicativity conclusion for prescribed states on tensor powers in C650 remains a separate requirement.

On 15 December 2026 UTC I checked the indicated local sources and searched the public literature and arXiv for the two questions, the rank condition, stable finiteness, projective ranks and matrix Malcolmson comparison.
The numbering used here is that of the specified arXiv version.
These checks do not establish priority.

## Current assessment

[Selected decision](#decision-reviewed-single-ring)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:54 |
| status | open |
| reason | The shifts give the single-ring comparison (3). The proposed answers to the two questions and the extremal formula require independent examination. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence on any nonzero unital ring satisfying the rank condition, extension of every projective state and the formula for the largest difference. |
| argument | [Argument](#argument) | Shift of diagonal parts in (3), splitting, group completion, order extension and both limiting steps of (1). |
| dependency | [Hungerford, p. 13](../literature/pdf/Hun74.pdf#page=39) | Zorn's lemma for the positive extension. |
| support | [Hung and Li, Section 3](../literature/pdf/HL23--arxiv-v4.pdf#page=8) | Definition 3.1, Propositions 3.2–3.3 and Questions 3.4–3.5, in arXiv v4. |
| support | [Hung and Li, Lemmas 2.1–2.2](../literature/pdf/HL23--arxiv-v4.pdf#page=4) | Comparison after group completion. |
| support | [Hung and Li, Theorem A.2](../literature/pdf/HL23--arxiv-v4.pdf#page=33) | Extension interval for states. |
| support | [Goodearl and Handelman, Theorem 3.2](../literature/pdf/GH76.pdf#page=8) | Positive extensions for ordered groups. |
| support | [C650](Yin_C_A0650_v1.md#extending-through-the-group-completion) | Reusing a common stabilizing matrix in a group comparison and comparison with tensor powers. |

### Decision reviewed-single-ring

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:00 |
| status | proved |
| reason | The independent review verifies all three assertions, including the affirmative answers to Questions 3.4 and 3.5 in the stated edition. The application remark makes explicit the field and integer coefficients of A0008, exactly as qualified in the review. No rank by augmentation is asserted over arbitrary coefficient rings. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Existence on any nonzero unital ring satisfying the rank condition, extension of every projective state and the formula for the largest difference. |
| argument | [Argument](#argument) | Shift of diagonal parts in (3), splitting, group completion, order extension and both limiting steps of (1). |
| dependency | [Hungerford, p. 13](../literature/pdf/Hun74.pdf#page=39) | Zorn's lemma for the positive extension. |
| support | [Hung and Li, Section 3](../literature/pdf/HL23--arxiv-v4.pdf#page=8) | Definition 3.1, Propositions 3.2–3.3 and Questions 3.4–3.5, in arXiv v4. |
| support | [Hung and Li, Lemmas 2.1–2.2](../literature/pdf/HL23--arxiv-v4.pdf#page=4) | Comparison after group completion. |
| support | [Hung and Li, Theorem A.2](../literature/pdf/HL23--arxiv-v4.pdf#page=33) | Extension interval for states. |
| support | [Goodearl and Handelman, Theorem 3.2](../literature/pdf/GH76.pdf#page=8) | Positive extensions for ordered groups. |
| support | [C650](Yin_C_A0650_v1.md#extending-through-the-group-completion) | Reusing a common stabilizing matrix in a group comparison and comparison with tensor powers. |
| support | [Hung and Li, Theorem 2.3](../literature/pdf/HL23--arxiv-v4.pdf#page=4) | Positive extension on the ordered group. |
| support | [Zuiddam, Section 1.1](../literature/pdf/Zui19--arxiv-v2.pdf#page=1) | Fekete's lemma applied to the nonnegative superadditive sequence obtained by subtracting each cost from its linear column bound. |
| review | [R613](../audits/reviews/Yin_R_A0613_v1.md#finding) | Independent assessment of the whole statement, the shift and extremal formula, and the intended coefficient scope of the augmentation remark. |
