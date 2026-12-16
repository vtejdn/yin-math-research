---
author: Yin
---

# Modular ranks bounded by the regular ranks of all integral lifts

On 16 December 2026 UTC I investigated [the single-group implication in A0008](../tasks/Yin_T_A0008_v2.md#original-question) along [S37](../strategies/Yin_S_A0037.md#route) and [the product question in S40](../strategies/Yin_S_A0040.md#current-question).
The identity comparison in the [dominated extension argument of C663](Yin_C_A0663_v1.md#ranks-dominated-by-every-integral-lift) needs only a test on matrices invertible after reduction modulo a prime.
Across direct powers the main difficulty is that conditioning a rank on another matrix can change its upper bounds.
A convergent series on several independent groups of coordinates imposes the stronger inequalities that survive conditioning.

## Statement

Fix a prime \(p\), put \(k=\mathbb F_p\) and for each discrete group \(G\) write \(\bar X\) for the reduction of an integral group-ring matrix \(X\) modulo \(p\).
Use \(\operatorname{rk}_G\) for the trace of the projection onto the closure of the range in the left regular representation, with the canonical trace summed over matrix diagonals.
Use the [Sylvester matrix rank axioms in C662](Yin_C_A0662_v1.md#statement) for all finite rectangles.
Consider the condition
\[
  \bar X\text{ is invertible over } kG
                \quad\Longrightarrow\quad \operatorname{rk}_G X=d
                  \qquad(X\in M_d(\mathbb ZG),\ d\ge1).             \tag{1}
\]
It is equivalent to using just \(\bar X=I_d\), by left multiplication by an integral lift of the inverse.
In particular failure can be witnessed by \(I_d+pB\).

1. Condition (1) is equivalent to the existence of a single Sylvester matrix rank \(r\) on \(kG\) with
   \[
                   r(\bar X)\le \operatorname{rk}_G X               \tag{2}
   \]
   for every rectangular integral \(X\).
   One can require \(r(X^*)=r(X)\) for all \(X\), using transposition and group inversion as the adjoint.
2. Condition (1) on every \(G^n\) is equivalent to existence of a consistent symmetric family of ranks \(r_n\) on \(k[G^n]\) satisfying (2) at every \(n\), with
   \[
                 r_{n+m}(X\boxtimes Y)=r_n(X)r_m(Y)               \tag{3}
   \]
   for arbitrary finite rectangular matrices on the respective powers.
   Here \(\boxtimes\) is the external Kronecker product on disjoint lists of group coordinates.
   Consistency means that adjoining trivial coordinates preserves rank, and symmetry refers to permutations of group coordinates.
   We do not require the simultaneous multiplicative family to be invariant under adjoints.
3. Suppose \(D(G^n)\) for every \(n\), meaning the nonnegative omitted-zero logarithmic determinant bound on all square integral matrices on these powers.
   We can require in part 2 that every square integral matrix on any of the powers with full regular rank and logarithm zero still have full rank after reduction.
   In particular the ranks can be chosen faithful when \(G\) has **no element of order \(p\)**.
   In that case the same choice has
   \[
                    r_n(f)\ge 4^{1-s}
                 \quad(0\ne f\in k[G^n],\ s=|\operatorname{supp}f|),
                                                                         \tag{4}
   \]
   and one can replace \(4^{1-s}\) by \(2^{1-s}\) for torsion-free \(G\).
   More generally the same construction gives faithfulness and the bound \(2^{1-s}\) on elements whose distinct support points differ in at least one coordinate by a group element of infinite order.
   This last assertion concerns those individual elements only.
   More precisely the family here has the following two properties even in the presence of arbitrary torsion.

   * In every degree it satisfies the [coset comparisons of C704 (1)](Yin_C_A0704_v1.md#statement) for **all** pairs \(L\le H\le G^n\) for which some homomorphism \(\pi:G^n\to Q\) to a sofic group has \(H\cap\ker\pi\subseteq L\) and \(\pi(L)\) locally finite.
     Different pairs may use different homomorphisms.
   * There is a normal torsion locally \(p\)-indicable subgroup \(N\) in the intersection of kernels of all maps from \(G\) to sofic groups such that the ranks factor through \(k[(G/N)^n]\) and are faithful there.
     Here local \(p\)-indicability means that every nontrivial finitely generated subgroup has a quotient of order \(p\).
     In particular faithfulness on the original group follows if that intersection contains no nontrivial normal subgroup of this type.

Under the hypotheses for (4), for a scalar [rational evaluation of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) on any power whose completed value is nonzero, the regular rank of its affiliated value has the same lower bound, with \(s\) the size of the support of the first nonzero base-\(p\) digit.
This gives a quantitative comparison for the already established [faithfulness under all direct-power signs](Yin_C_A0602_v1.md#statement) at the indicated supports.
The present argument does not prove that (1) alone gives either direction of the equality of rational relations in the two rings.
The absence of a full logarithmic inequality in (2) is material.

## The identity comparison on one group

The direction from (2) to (1) follows from the rank axioms on units and the dimension bound.
Suppose (1).
In the rationalized ordered matrix group \(L\) of [C662](Yin_C_A0662_v1.md#passing-to-an-additive-state) over \(kG\), write \(u=[1]\).
We show
\[
                    b u\le [\bar T]\quad\Longrightarrow\quad
                    b\le\operatorname{rk}_G T                        \tag{5}
\]
for every integral rectangle \(T\) and rational \(b\).
For \(b\le0\) this holds by nonnegativity.
Clear denominators by repeating \(T\) to take \(b\) a positive integer.
By [C662 (5)](Yin_C_A0662_v1.md#passing-to-an-additive-state) there are \(a\ge1,l\ge0\) such that for every \(j\ge1\)
\[
                     I_{baj}\preceq\bar T^{\oplus aj}\oplus I_l .
\]
This is the matrix Malcolmson preorder generated by multiplication on the left and right and erasing the upper off-diagonal block of an upper triangular matrix.
For fixed \(j\) use the [shifted comparison of C662 (3)](Yin_C_A0662_v1.md#shifting-the-two-parts-of-the-diagonal).
For every \(m\ge1\) a triangular matrix with \(m\) diagonal copies of \(I_{baj}\) factors through \(m+e_j\) copies of the right side, with \(e_j\) independent of \(m\).
Lift the two outside multipliers integrally, using \(T^{\oplus aj}\oplus I_l\) in the middle.
The resulting integral product is invertible modulo \(p\), since a strictly upper triangular block matrix is nilpotent.
Hence
\[
                       mbaj\le (m+e_j)(aj\operatorname{rk}_G T+l)
\]
by (1) and the upper bound on rank of a product.
Divide first by \(m\) and pass to infinity, then divide by \(aj\) and pass to infinity in \(j\).
This gives (5) without any uniform bound on the number of erasures.

For \(x\in L\) set
\[
    c(x)=\inf\{(\operatorname{rk}_G T-l)/a:
                a\ge1,\ l\ge0\text{ integers},\
                          ax+lu\le[\bar T]\}.
\]
The proof of [C663 (6)–(8)](Yin_C_A0663_v1.md#ranks-dominated-by-every-integral-lift) now applies exactly.
Indeed domination by an integer multiple of \(u\) gives a trial, and \(x\ge-mu\) gives the finite lower bound \(-m\) by (5).
It also gives \(c(bu)=b\) for rational \(b\) by clearing denominators and testing with identities, allowing the zero matrix.
The function is sublinear by repetition and direct sum, and monotone.
Extend \(bu\mapsto b\) to a rational linear functional dominated by \(c\) by the interval argument in C663.
It is nonnegative on the positive cone since \(x\ge0\) implies \(c(-x)\le0\).
Its matrix values are the desired rank by C662.
The average with the rank on adjoints still satisfies (2) because \(X^*\) and \(X\) have the same regular rank.
This proves part 1.

## Bounds preserved by conditioning

Now assume (1) on every power.
Take the set of symmetric consistent families of Sylvester ranks satisfying (2) on every power.
It is nonempty by part 1 and compactness as in [C650](Yin_C_A0650_v1.md#choice-and-compactness).
For each finite range of degrees choose a rank on the highest power and average over its group coordinate permutations, then restrict to all smaller powers.
The regular bound is preserved because permutation is trace preserving and inclusion of a subgroup preserves regular ranks by the right coset decomposition.
The pointwise rank bounds by the number of columns give compact coordinate intervals, and each required condition is closed.

We give an argument that also permits additional closed convex conditions on the families.
Let \(\mathcal K\) be a compact convex set of symmetric consistent families of Sylvester ranks preserved by every transformation
\[
                 (T_a f)(Y)=\frac{f(a\boxtimes Y)}{f(a)},\qquad
                                 a=1\oplus X,                      \tag{6}
\]
where \(X\) is any matrix on any power and the degrees are understood from the arguments.
Suppose some \(f\in\mathcal K\) satisfies (2) in all degrees, without requiring that (2) be preserved by (6).
Here the scalar identity summand assures \(f(a)\ge1\).
The full set without the upper bounds is such a \(\mathcal K\), since tensoring preserves the matrix comparisons and rank axioms by [C650](Yin_C_A0650_v1.md#the-matrix-comparison).

We claim that \(\mathcal K\) contains a family \(g\) satisfying simultaneously
\[
           g(\bar B\boxtimes Y)\le \operatorname{rk}B\ g(Y)          \tag{7}
\]
for every integral \(B\) and every \(Y\) on disjoint coordinates.
To prove finite satisfiability choose \(B_1,\ldots,B_l\), put \(a_i=1\oplus\bar B_i\), and take \(\lambda_i>1+\operatorname{rk}B_i\).
For \(\mathbf j\in\mathbb Z_{\ge0}^l\) write \(A_{\mathbf j}=\boxtimes_i a_i^{\boxtimes j_i}\), with the empty product acting as the unit.
The external product of integral lifts \(1\oplus B_i\) has rank exactly \(\prod_i(1+\operatorname{rk}B_i)^{j_i}\).
Indeed each image closure is the Hilbert space tensor product of the image closures by density of finite sums of elementary tensors, and the product trace multiplies their dimensions.
Consequently
\[
   Z=\sum_{\mathbf j\ge0}
       f(A_{\mathbf j})\prod_i\lambda_i^{-j_i}<\infty,
       \qquad
   g_\lambda(Y)=Z^{-1}\sum_{\mathbf j\ge0}
                         f(A_{\mathbf j}\boxtimes Y)\prod_i\lambda_i^{-j_i}
\]
is well defined with \(Z\ge1\).
Tensoring with an identity of the column size of \(Y\) and applying the product bound gives an upper bound on each summand before weighting by that column size times \(f(A_{\mathbf j})\).
The family \(g_\lambda\) belongs to \(\mathcal K\), as a limit of normalized convex combinations of iterates of (6), with weights proportional to the summands of \(Z\).
Symmetry permits shifting the index \(j_i\) in the nonnegative series to give
\[
         g_\lambda(Y)+g_\lambda(\bar B_i\boxtimes Y)
                         =g_\lambda(a_i\boxtimes Y)
                         \le\lambda_i g_\lambda(Y).
\]
Taking a cluster point as the \(\lambda_i\) decrease to their respective lower endpoints proves (7) for this finite list and every \(Y\).
Compactness gives (7) for all \(B\) at once.

Inside \(\mathcal K\) the subset imposing (7) is now nonempty, compact, convex and invariant under (6), by using \(a\boxtimes Y\) as trial in (7).
Apply the [simultaneous eigenvector argument of C650 (14)](Yin_C_A0650_v1.md#simultaneous-eigenvectors) to this subset.
For each \(a\), that argument uses only compact convexity, invariance, the commuting maps (6) and \(1\le g(a)\le1+\operatorname{cols}(X)\).
It produces \(g(a\boxtimes Y)=g(a)g(Y)\) simultaneously, hence (3) by subtracting \(g(Y)\).
Taking \(Y=1\) in (7) proves (2).
This gives part 2, including the version with the additional conditions.
The reverse implication follows on each power from part 1.

## Adding the determinant hypotheses

Under the assumptions of part 3, first fix a single power \(P=G^n\).
The construction for [a sofic quotient in C704](Yin_C_A0704_v1.md#a-sofic-quotient) can be used simultaneously for every quotient map \(\pi:P\to Q\) with sofic image.
It suffices to take one map per kernel, since only the image and the kernel are relevant.
Use the diagonal embedding
\[
             P\longrightarrow P\times
                  \prod_\pi (\mathbb Z\wr (Q\times\mathbb Z)),
           \qquad h\longmapsto(h,((\pi(h),0))_\pi),
\]
where each \((\pi(h),0)\) lies in the acting group of its factor.
The product of these auxiliary groups is sofic by the finite-coordinate argument there, so [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) gives the determinant bound on the ambient group.
Apply [C663 (2)](Yin_C_A0663_v1.md#statement) and restrict the rank at the first precision to \(P\).
For each \(\pi\) the lamp calculation of C704 takes place in its own factor, the other factors commuting with the lamps.
This gives every required coset comparison, (2) here, and full rank on reductions of full integral matrices with logarithm zero by subgroup trace preservation.

Require the coset comparisons and these full ranks in \(\mathcal K\) of part 2.
These are closed convex conditions respected under permutations and under restriction to powers with fewer coordinates.
For the latter extend maps by ignoring the added coordinates.
The preceding construction on each power thus gives an initial family satisfying (2) by permutation averaging and compactness.
For invariance under (6), if \(a\) is on \(G^b\), use \(G^b\times H\) and \(G^b\times L\) in the coset test, mapping the first factor trivially to the sofic target.
Use representatives trivial on the first factor.
The matrix between finite sets of cosets is then \(a\boxtimes A_{E,F}\) up to index permutations for the test on \(a\boxtimes A\).
Cancel \(f(a)\).
If \(D\) is a square matrix of size \(d\) with full rank after reduction, then
\[
                        f(a\boxtimes\bar D)=d f(a).
\]
Indeed factor it as \(a\boxtimes I_d\) times a square diagonal sum of \(\bar D\)'s.
The second factor has full rank by consistency, so multiplication leaves rank unchanged by the Sylvester product inequality.
This proves invariance and gives a family \(f\) with (2)–(3) and both additional conditions.

Put \(N=\{g\in G:f_1(1-g)=0\}\).
The kernel of scalar rank is a two-sided ideal by the sum and product inequalities, hence \(N\) is normal and, by consistency, the ranks in each degree pass to \((G/N)^n\).
Indeed the kernel of the quotient map of group rings is generated by the differences in the separate coordinates, and changing a matrix by entries of rank zero does not change rank by subadditivity.
For infinite order \(g\) the [circle integral in C591 v2](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) gives full regular rank and logarithm zero for \(1-g\), so \(f_1(1-g)=1\).
For \(g\) of order \(l>1\) prime to \(p\) let \(e=l^{-1}\sum_{i=0}^{l-1}g^i\) over \(k\).
By (2) on the integral sum, \(f_1(e)\le1/l\).
Since \(1-e\) is a multiple of \(1-g\),
\[
                  f_1(1-g)\ge1-1/l\ge1/2 .                         \tag{8}
\]
Thus \(N\) is torsion of \(p\)-power orders by considering powers of its elements.
It lies in every kernel of a homomorphism to a sofic group.
In fact, for finite-order \(g\) with nontrivial image take \(H=\langle g\rangle\), \(L=H\cap\ker\pi\) in the coset test and take \(E=F=H/L\).
The coset matrix of \(1-g\) has a unit entry since \(g\) moves the identity coset, giving positive rank.

If a nontrivial finitely generated subgroup of \(N\) has no quotient of order \(p\), use [C591 v2 (9)](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates).
For its nonzero integral column \(y\) of generator differences there is an integral square \(V\) with \(Vy=y\) and all entries of \(\bar V\) in the augmentation ideal of that subgroup.
Thus \(f_1(\bar V)=0\) while \(I-V\) has deficient regular rank since it kills the positive-dimensional closed span of the image of \(y\).
This contradicts (2) on \(I-V\), proving local \(p\)-indicability.

## Making the ranks faithful on the quotient

We adapt the [alternating sum in C651](Yin_C_A0651_v1.md#faithfulness), which gives the source and correction for the tensor calculation.
Keep one compulsory slot for each coordinate.
For \(m\ge1\) use the embeddings
\[
  \iota_\epsilon:G^n\to G^{n(m+1)},\qquad
       (g_i)_i\longmapsto
         \big((g_i,g_i^{\epsilon_{i1}},\ldots,g_i^{\epsilon_{im}})\big)_i
\]
with independent fair bits \(\epsilon_{ij}\).
Use the average of \(f_{n(m+1)}\) pulled back by these maps.
It has the rank axioms, consistency and symmetry.
By independence on disjoint lists and (3), these averages satisfy (3).
They keep (2) and the full ranks with logarithm zero because each map is an embedding.
For a coset comparison use the image pair of subgroups with the homomorphism to a sofic group composed with projection onto the compulsory slots.
The matrix of the coset test is transported by the same embedding, so all these comparisons persist.
The embeddings send \(N^n\) into the product of copies of \(N\), so the averaged ranks still factor through the same quotient.

For \(x=\sum_{i=1}^s c_i g_i\) with nonzero coefficients and distinct images of the \(g_i\in G^n\) in \((G/N)^n\), choose for each \(i>1\) a coordinate \(t_i\) distinguishing \(g_i\) from \(g_1\) modulo \(N\).
For \(m\ge s-1\) reserve a different optional slot for each \(i>1\) in coordinate \(t_i\).
Freeze the other bits.
Let \(X_S\) be the image of \(x\) when the reserved bits equal one exactly on \(S\subseteq\{2,\ldots,s\}\).
Multiply \(X_S\) on the right by the group element \(U_S\) inserting \(g_{i,t_i}\) in the reserved slot for each \(i\notin S,\ i>1\), and identity elsewhere.
With the reserved slots first we have
\[
 \sum_S(-1)^{s-1-|S|}X_SU_S
       = c_1\bigboxtimes_{i=2}^s(g_{1,t_i}-g_{i,t_i})\boxtimes W
\]
for a group element \(W\) in the other slots.
Indeed every term indexed by \(i>1\) gives a zero difference in its own slot.
Using the rank sum inequality, unit invariance and (3), the average rank is at least
\[
                 2^{1-s}\prod_{i=2}^s
                      f_1(g_{1,t_i}-g_{i,t_i})>0 .                 \tag{9}
\]
This holds after averaging also over all the frozen bits and the empty product is one.
Take a pointwise cluster point as \(m\to\infty\), preserving all the displayed conditions and (9).
Every nonzero matrix over the quotient has an entry detected by (9), proving faithfulness.
When \(G\) has no element of order \(p\), \(N=1\) and (8) or the infinite-order calculation gives (4).
When the distinguishing relative elements have infinite order, all the factors in (9) are one.
In that case the support points indeed stay distinct modulo \(N\).
This proves part 3.

## The bordered matrix

For any group satisfying (1), fix a rank as in (2).
Consider a scalar expression \(x=BA^{-1}C\) with integral entries and pivot \(A\) of size \(l\) invertible modulo \(p\).
Its evaluations \(x_p,x_\infty\) exist in the completed and affiliated rings by geometric series and (1), respectively.
The triangular elimination of [C663](Yin_C_A0663_v1.md#completed-rational-evaluations) gives
\[
           r(x_p\bmod p)+l
                 =r\begin{pmatrix}\bar A&\bar C\\-\bar B&0\end{pmatrix}
                 \le \operatorname{rk}_G
                        \begin{pmatrix}A&C\\-B&0\end{pmatrix}
                 =\operatorname{rk}_G x_\infty+l .                \tag{10}
\]
Both shears are invertible in their respective rings.
If \(x_p\ne0\), divide by \(p\) down to the first nonzero digit using [C587 (6)](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime).
This uses only (1) for the affiliated inverses, including that of an integral lift of the inverse modulo \(p\).
The new expression has the same analytic rank since scalar multiplication by \(p\) is invertible there.
Apply (10) to the resulting expression on the indicated power and use (4) or (9).
This step does not use well-definedness of evaluation as a map on the completed subring.

## Current assessment

[Selected decision](#decision-reviewed-modular-inverses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:27 |
| status | open |
| reason | The upper bounds are imposed before choosing the common eigenvector. Check their hereditary form, the effect of the compulsory coordinate, and the lack of any sign assumption in parts 1 and 2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both equivalences, auxiliary conditions on all powers, kernel description, support bounds and quantitative evaluation. |
| argument | [Single ring](#the-identity-comparison-on-one-group) | Integer lifts of the shifted triangular comparisons, sublinearity and the dominated state. |
| argument | [Conditioning](#bounds-preserved-by-conditioning) | The stronger tensor inequality, its selection by geometric series and the eigenvector step for a compact convex set. |
| argument | [Determinants](#adding-the-determinant-hypotheses) | All sofic tests, invariance, infinite-order elements, prime-to-p torsion and the common kernel. |
| argument | [Quotient](#making-the-ranks-faithful-on-the-quotient) | Compulsory slots, simultaneous conditions, diagonal averaging and the lower bounds. |
| argument | [Border](#the-bordered-matrix) | The general bound for a single expression and the first nonzero digit. |
| dependency | [C662](Yin_C_A0662_v1.md#statement) | Rank axioms, rational group order and the triangular shift. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | Dominated functional proof and the first-precision rank in the determinant case. |
| dependency | [C650](Yin_C_A0650_v1.md#simultaneous-eigenvectors) | Existence of a simultaneous eigenvector in the indicated invariant compact convex sets. |
| dependency | [C704](Yin_C_A0704_v1.md#a-sofic-quotient) | Simultaneous comparisons using commuting cyclic lamps. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Direct product with a sofic factor. |
| dependency | [C591 v2](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) | The circle logarithm and the augmentation identity (9). |
| dependency | [C651](Yin_C_A0651_v1.md#faithfulness) | The independence and alternation calculation adapted here. |
| dependency | [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Normalization and division of a rational expression. |

### Decision reviewed-modular-inverses

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:35 |
| status | proved |
| reason | The independent review confirms both equivalences, the additional coset and kernel properties under the sign assumptions, and the support estimate after dividing down to the first nonzero digit. No converse from these lower bounds to the determinant sign is inferred. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both equivalences, auxiliary conditions on all powers, kernel description, support bounds and quantitative evaluation. |
| argument | [Single ring](#the-identity-comparison-on-one-group) | Integer lifts of the shifted triangular comparisons, sublinearity and the dominated state. |
| argument | [Conditioning](#bounds-preserved-by-conditioning) | The stronger tensor inequality, its selection by geometric series and the eigenvector step for a compact convex set. |
| argument | [Determinants](#adding-the-determinant-hypotheses) | All sofic tests, invariance, infinite-order elements, prime-to-p torsion and the common kernel. |
| argument | [Quotient](#making-the-ranks-faithful-on-the-quotient) | Compulsory slots, simultaneous conditions, diagonal averaging and the lower bounds. |
| argument | [Border](#the-bordered-matrix) | The general bound for a single expression and the first nonzero digit. |
| dependency | [C662](Yin_C_A0662_v1.md#statement) | Rank axioms, rational group order and the triangular shift. |
| dependency | [C663](Yin_C_A0663_v1.md#statement) | Dominated functional proof and the first-precision rank in the determinant case. |
| dependency | [C650](Yin_C_A0650_v1.md#simultaneous-eigenvectors) | Existence of a simultaneous eigenvector in the indicated invariant compact convex sets. |
| dependency | [C704](Yin_C_A0704_v1.md#a-sofic-quotient) | Simultaneous comparisons using commuting cyclic lamps. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Direct product with a sofic factor. |
| dependency | [C591 v2](Yin_C_A0591_v2.md#products-of-differences-in-separate-coordinates) | The circle logarithm and the augmentation identity (9). |
| dependency | [C651](Yin_C_A0651_v1.md#faithfulness) | The independence and alternation calculation adapted here. |
| dependency | [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) | Normalization and division of a rational expression. |
| review | [R689](../audits/reviews/Yin_R_A0689_v1.md#finding) | All statements, arguments, hypotheses and cited inputs of this version. |
