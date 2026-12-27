---
author: Yin
---

# Exact comparison by compressed ranks on a product with a free product

For a fixed matrix, [C2071](Yin_C_A2071_v1.md#statement) tests the missing rank at all input projections at once.
The test gives an infimum, with a possible failure of finite attainment.
On a direct product with a nontrivial free product as specified below, one needs just the projections in the **other factor**.
With these projections the test is exact.
It also characterizes comparison and isomorphism of finitely generated projective modules over the actual division closure.

I obtained the result for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
We use the single-copy formula of [C2009 (1)](Yin_C_A2009_v1.md#a-finite-set-of-translations).
Adding identity coordinates pays for the boundary error and removing them uses rational operations.
For a conjugation gap in the other factor this gives the comparison for arbitrary rational matrices **without** the scalar coverage assumption C2009 (3).
The conclusion concerns rational comparison matrices.

## Statement

Let \(J_1,J_2\) be nontrivial countable groups with at least one of order greater than two.
Let \(K\) be any finitely generated group.
Write
\[
    L=J_1*J_2,\qquad G=L\times K,\qquad
    M=\mathcal N(G),\quad N=\mathcal N(K),\quad U=L^0(M).
\]
Use left convolution, regular trace \(\tau\) and its sum \(\mathrm t\) on matrix diagonals.
Use rank of the range projection and nullity \(\nu\) given by this sum, and write \(D_G,R_G\) for the actual division and star-regular closures of \(\mathbb CG\) in \(U\).
A rational matrix has entries in \(D_G\).
Use right modules of affiliated columns for images and kernels unless the coefficient ring is specified.

Take \(S\) consisting of the identity and a finite generating set of \(K\).
On the projections \(e\in N\), for \(A\) of width \(n\), put
\[
   e_F=\bigvee_{s\in F}s e s^*,\qquad b(e)=\tau(e_S)-\tau(e),
             \qquad f_A(e)=\operatorname{rk}(A(I_n\otimes e)).
\]
Write \(f\preceq g\) if \(f(e)\le g(e)+c b(e)\) for all these \(e\) with one finite \(c\ge0\), and \(f\sim g\) for comparison in both directions.
Use \([f]\) for the class modulo \(\sim\), with the resulting order and addition.
The space of real functions modulo those bounded in absolute value by some multiple of \(b\) is an ordered real vector space with positive cone defined by \(0\preceq f\).
The class \(u=[\tau]\) has value one at the identity projection.
The comparison is independent of the marking by the commutator calculation in [C2071](Yin_C_A2071_v1.md#one-bound-at-all-projections).

### Comparison on an actual kernel

For rational \(A,C\) with \(n,h\) columns respectively, there is a rational \(n\)-by-\(h\) matrix \(V\) for which \(AV\) has the specified property on \(\ker C\) exactly under the condition in the same row of (1).
\[
\begin{array}{c|c}
    \text{property on }\ker C & \text{necessary and sufficient condition}\\
    \hline
    \text{injective} & h u\le [f_A]+[f_C]\\
    \text{onto the image of } A & [f_A]+[f_C]\le h u\\
    \text{both} & [f_A]+[f_C]=h u .
\end{array}                                                          \tag{1}
\]
Neither support projection is assumed rational.
The two matrices may use both direct factors.

Define the additive monoid
\[
       \mathcal B=\{[f_X]-j u : X\text{ a finite matrix over }\mathbb CG,
                                               \ j\in\mathbb Z\}.
\]
It contains all integer multiples of \(u\).
Then
\[
       \boxed{\quad \pi_{\ker A}\text{ rational}
           \quad\Longleftrightarrow\quad -[f_A]\in\mathcal B.\quad}    \tag{2}
\]
Equivalently the inverse between the supports extended by zero, \(A^\dagger\), is rational.
In particular \(D_G=R_G\) if and only if \(\mathcal B\) is a group.
For matrices over \(\mathbb CK\), (2) tests rationality in the product and allows the complementary matrix over \(\mathbb CG\).

### Projective modules and the case of a gap

The classes \([f_p]\) of rational projections \(p\) classify finitely generated projective right \(D_G\)-modules, with addition by direct sum and comparison by inclusion as a direct summand.
Their ordered monoid is
\[
         \{a\in\mathcal B : -a\in\mathcal B,\ 0\le a\}.              \tag{3}
\]
In particular a class is determined by the scalar trace if the following gap holds.
Suppose a finite \(F\subseteq K\) and \(\gamma>0\) satisfy
\[
      \max_{s\in F}\|s\xi s^{-1}-\xi\|_2\ge\gamma\|\xi\|_2
                  \qquad(\xi\in\ell^2 K,\ \xi\perp\delta_e).
                                                                         \tag{4}
\]
Here \(\delta_e\) is the identity vector.
Then in (1) one can attain
\[
          \operatorname{rk}(A V\pi_{\ker C})
                              =\min(\operatorname{rk} A,\nu C).     \tag{5}
\]
In (2) the test becomes existence of a single group-ring matrix \(B\) over \(G\) with \(\operatorname{rk}A+\operatorname{rk}B\) integral.
In particular it succeeds for every rational numerical rank by using a direct sum of copies and clearing rational expressions.
For a matrix over \(\mathbb CK\) of integer rank, no complementary block is needed in the construction apart from identity coordinates.
This last assertion concerns rationality over \(G\) and leaves descent to \(K\) open.

## Argument

### Operations on the functions

Use [C2071 (2)](Yin_C_A2071_v1.md#necessity) and its proof with \(e\in N\).
Although \(L\) need not be finitely generated, every fixed calculation uses only finitely many group elements and the letters from \(L\) commute with \(e\).
Thus the same commutator proof works with \(b(e)\) on \(K\).
In particular, for fixed matrices \(X,Y\) over \(R_G\), writing \(\operatorname{lp}X\) for the range projection, we have
\[
 \begin{split}
     [f_{XY}]&\le [f_X],\qquad [f_{XY}]\le[f_Y],\\
     [f_X]&=[f_{X^\dagger X}]=[f_{\operatorname{lp}X}],\\
     f_X(e)+f_X(1-e)&=\operatorname{rk}X+O(b(e)).                    \tag{6}
 \end{split}
\]
Indeed the bound by \(f_Y\) is pointwise and the other follows by commuting the cut through \(Y\) at cost \(O(b(e))\) in rank.
Use \(X=X(X^\dagger X)=(XX^\dagger)X\) and both support formulas for equality.
The last line follows by comparison with the trace of the initial support times the cut, and \(b(1-e)\le |S|b(e)\).
Consequently invertible row and column transformations over \(R_G\) preserve the class.
A rational matrix becomes a group-ring matrix after adding an identity block and such transformations over \(D_G\) by [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic), so its class belongs to \(\mathcal B\).

We will vary rational matrices on a scalar line to make one square subblock invertible while retaining another maximal rank.
The [generic rank argument of C22](Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) applies also to an affine matrix \(T_0+zT_1\) over \(U\).
Indeed the affiliated unit \((I+T_0T_0^*+T_1T_1^*)^{-1/2}\) on the left makes both coefficients bounded without changing any ranks.
Along a line joining two choices the ranks are therefore at least their prescribed endpoint values simultaneously outside a countable set, for any finite list of these matrices.
A rational square block of full rank has rational inverse by [Gram elimination](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).

### Filling an integer number of columns

For a rational matrix \(A\) and integer \(k\ge0\), there exists a rational \(Y\) of width \(k\) with \(AY\) injective exactly when \(ku\le[f_A]\).
There exists such a \(Y\) with \(AY\) having the full image of \(A\) exactly when \([f_A]\le ku\).
Necessity follows from (6) by comparing the initial or final supports.
If equality holds, either construction gives both because the evaluation at the identity gives \(\operatorname{rk} A=k\).

First suppose \(A\) is over the group ring and \(ku\le[f_A]\).
Choose an integer \(j\ge1\) at least as large as the implied comparison constant.
For \(A'=A\oplus I_j,\ k'=k+j\) one has
\[
                f_{A'}(e_S)=f_A(e_S)+j\tau(e_S)
                         \ge f_A(e)+j\tau(e)+j b(e)
                         \ge k'\tau(e).
\]
Use the [single-copy version of C2009 (1)](Yin_C_A2009_v1.md#a-finite-set-of-translations) with the finite set \(S\) and bound \(k'\).
This gives a rational \(Y'\) with \(A'Y'\) injective.

If \([f_A]\le ku\), apply the inequality at \(1-e\).
Since \(f_A(e)+f_A(1-e)\ge\operatorname{rk} A\) by splitting all inputs, we obtain
\[
            f_A(e)\ge \operatorname{rk} A-k(1-\tau(e))-c b(e)
\]
for a fixed \(c\).
Choose \(j\ge\max(1,c)\) integral.
Then \(k'(1-\tau(e))+f_{A'}(e_S)\ge\operatorname{rk} A+j\), so the same comparison gives \(Y'\) with \(A'Y'\) having the full image of \(A'\).

In either case vary the lower right \(j\)-square block of \(Y'\) on the line to the identity.
Retain the achieved rank and make this block invertible as above.
Writing \(Y'=\left(\begin{smallmatrix}E&F\\ H&J\end{smallmatrix}\right)\), Schur elimination gives
\[
       \operatorname{rk}(A'Y')=j+\operatorname{rk}\big(A(E-FJ^{-1}H)\big).
\]
This removes the identity coordinates.
For rational \(A\) take a group-ring presentation equivalent to \(A\oplus I_l\) and use the assertion just proved with width \(k+l\).
The comparison is unchanged by (6) and adding \(lu\) to both sides.
Absorb the invertible transformations into the choice of columns and an invertible output map, then remove the \(l\) coordinates by the same argument.
The result includes \(k=0\) by the empty map.

### Passing to the prescribed kernel

Apply the column result with \(C\oplus A\) and \(h\) columns.
Arrange the first \(h\) rows of the comparison matrix to be an invertible square matrix, by varying to the identity while preserving the achieved rank.
Right multiplication by its inverse gives a stack
\[
                                \binom C{AV}.
\]
It is injective exactly when \(AV\) is injective on \(\ker C\).
Its image is \(\operatorname{im} C\oplus\operatorname{im}A\) exactly when \(AV(\ker C)=\operatorname{im} A\), since a lift of the first output may be changed by any element of the kernel.
Here we use the actual images of affiliated columns, equal to the corresponding support modules by relative inversion.
Conversely any such \(V\) supplies the indicated column map for \(C\oplus A\).
This proves (1).

If the kernel projection of \(A\) is rational, (6) gives \(-[f_A]=[f_{\pi_{\ker A}}]-nu\in\mathcal B\).
If \(-[f_A]\in\mathcal B\), choose a group-ring matrix \(B\) with \([f_A]+[f_B]=m u\).
Evaluation at the identity gives a nonnegative integer \(m\).
The column result on \(A\oplus B\) supplies a rational injection \(Z\) of width \(m\) with the same image as \(A\oplus B\).
Its range projection \(Z(Z^*Z)^{-1}Z^*\) is rational, with the zero projection understood when \(m=0\).
Thus \(Q=\operatorname{lp}A\) is rational, and so are
\[
                A^\dagger=A^*(AA^*+I-Q)^{-1},\qquad
                        \pi_{\ker A}=I-A^\dagger A .
\]
This gives (2) and the equivalence on all matrices, since closure under relative inverses makes \(D_G\) star-regular inside \(U\).

### The projective modules

Every finitely generated projective right module over \(D_G\) is represented by an idempotent matrix \(a\).
It can be represented by an orthogonal projection over \(D_G\).
Indeed the stack of \(a\) and \(I-a\) is injective and its image on affiliated columns is the direct sum of their images, since the two input parts can be added.
Its Gram projection is rational and the first diagonal block \(p\) projects onto \(\operatorname{im}a\).
The identities \(pa=a\), \(ap=p\) show equality of the two images on \(D_G\)-columns as well.

Suppose \(p,q\) are rational projections.
If the module of \(q\) is a direct summand of that of \(p\), write its embedding and left inverse as rational matrices between these corners by extending by zero on their complements.
Their composite is \(q\), so (6) gives \([f_q]\le [f_p]\).
Conversely under this inequality (1) with \(A=p,\ C=I-q\) gives a rational matrix \(Y=p V q\) injective on the image of \(q\).
The rational left inverse on this module is
\[
                        (Y^*Y+I-q)^{-1}Y^* .
\]
The product with \(Y\) on the right is \(q\), proving splitting on rational columns.
If the two classes coincide, the range is the full image of \(p\) by (1), so the other product is \(p\), giving an isomorphism.
Direct sums add the classes.

Every class thus obtained belongs to (3) by (2).
For the converse take \(a=[f_X]-j u\) as in (3).
If \(j<0\), add \(-j\) identity coordinates to \(X\) and use \(j=0\).
Since \(ju\le[f_X]\), choose \(j\) rational columns after applying \(X\) whose stack as a matrix \(Z\) is injective.
Let \(q\) be its rational Gram range projection, allowing \(q=0\) at \(j=0\).
Then \(q\le\operatorname{lp}X\), and the matrix \((I-q)X\) has final support \(\operatorname{lp}X-q\) and class \(a\).
For the class subtraction, the two complementary pieces of \(\operatorname{lp}X\) have additive classes by the trace comparison in (6), and \([f_q]=j u\) by the initial support of \(Z\).
Since \(-a\in\mathcal B\), (2) makes this last final support rational.
This proves (3).

Under (4), enlarge \(S\) by \(F\).
The [spectral gap estimate in C2071](Yin_C_A2071_v1.md#where-to-test-the-mechanism) gives \(2 b(e)\ge\gamma^2\tau(e)(1-\tau(e))\) for the enlarged set.
For every \(A\) of width \(n\),
\[
         |f_A(e)-\operatorname{rk} A\,\tau(e)|
                           \le n\min(\tau(e),1-\tau(e))
\]
by splitting off the two inputs and bounding each image by the corresponding input dimension.
So all the order comparisons reduce to ordinary numerical ones.
This proves (5) and the assertions about the opposite rank.
Clearing a rational expression adds an integer to the rank by its Schur presentation.
When \(G\) is finitely generated and torsion-free, (2) gives the criterion for complete deletion through [C131 v1](Yin_C_A0131_v1.md#statement).
This does not settle the existence of all the opposites on the indicated products, or recover the projection on \(K\) alone.

## Current assessment

[Selected decision](#decision-reviewed-compressed-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:17 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact comparison (1) on an arbitrary rational kernel, opposite classes (2), projective modules (3) and numerical reduction under (4) without scalar coverage. |
| argument | [Argument](#argument) | The compressed ranks on the second factor, stabilization for the single-copy formula, removal by a rational Schur complement, passage to a kernel, comparison of projections and realization of the ordered monoid. |
| dependency | [C2071](Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Boundary estimates, compressed ranks before taking a limit, comparison of complementary inputs and the consequence of a conjugation gap. |
| dependency | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | The single-copy rank comparison (1) with a finite set of translations for the specified direct product. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational linearizations and inversion over the actual division closure. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic rank along one scalar line, after a common bounded normalization. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The link between equality of the two closures and complete deletion. |

### Decision reviewed-compressed-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:25 |
| status | proved |
| reason | I accept the equivalences for actual rational maps on the prescribed kernel, the description of projectives and the consequence of a gap. The comparison uses the free product in the first factor and does not descend to the second factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact comparison (1) on an arbitrary rational kernel, opposite classes (2), projective modules (3) and numerical reduction under (4) without scalar coverage. |
| argument | [Argument](#argument) | The compressed ranks on the second factor, stabilization for the single-copy formula, removal by a rational Schur complement, passage to a kernel, comparison of projections and realization of the ordered monoid. |
| dependency | [C2071](Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Boundary estimates, compressed ranks before taking a limit, comparison of complementary inputs and the consequence of a conjugation gap. |
| dependency | [C2009](Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | The single-copy rank comparison (1) with a finite set of translations for the specified direct product. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational linearizations and inversion over the actual division closure. |
| dependency | [C22](Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic rank along one scalar line, after a common bounded normalization. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | The link between equality of the two closures and complete deletion. |
| review | [R2039](../audits/reviews/Yin_R_A2039_v1.md#finding) | Independent verification of the full statement and argument, including the scope of the single-copy formula, removal of identity coordinates and both directions for projectives. |
