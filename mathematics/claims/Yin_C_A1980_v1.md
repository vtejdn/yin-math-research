---
author: Yin
---

# Which kernels have rational projections after adjoining one free cyclic factor?

Write down the ranks of the group-ring matrices on \(J\), modulo integers, and allow block sums.
After adjoining a free cyclic generator, a rational matrix has rational kernel projection exactly when **the negative of its rank** occurs on this list.
This applies to matrices using the new generator as well.
In particular, rational values of all matrix ranks on \(J\) suffice for complete deletion on \(J*\mathbb Z\), with no common denominator required.

I obtained the result for Yin on 26 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The key is a replacement of arbitrarily many additional free generators by actual words in the given group.
The replacement preserves any prescribed finite list of rank calculations, even uniformly in the complex coefficients.
It permits use of [the Gram argument of C124 v2](Yin_C_A0124_v2.md#a-single-gram-inverse) without a further extension of the group.
I also determine all the dimensions in the single-copy test of [C1970](Yin_C_A1970_v1.md#four-optima) for a rational range.

## Statement

Let \(J\) be a nontrivial countable discrete group and set \(G=J*\langle t\rangle\) with \(t\) of infinite order.
Use the left regular representation, group von Neumann algebra \(M\), affiliated algebra \(U\), division closure \(D\) and star-regular closure \(R\) of the complex group ring in \(U\), with subscripts for the group.
Call entries in \(D\) rational.
The rank \(\operatorname{rk}\) is the group trace of the range projection, summed on matrix diagonals.
Use \(\nu\) for the corresponding nullity, \(\pi_{\ker A}\) for the kernel projection, \(\operatorname{lp} A\) for the range projection and \(A^\dagger\) for the inverse between the supports extended by zero.

### Preserving ranks with words

For \(b\ge1\) take the free product \(G*F_b\) with additional free generators \(z_1,\ldots,z_b\).
Fix \(a\in J\setminus\{1\}\).
Keep \(G\) fixed and substitute
\[
           z_i\ \longmapsto\
            (t^{2iN}a t^{-2iN})(t^{(2i+1)N}a t^{-(2i+1)N}).
                                                                    \tag{1}
\]
For every finite list of finite complex group-ring matrices, **every sufficiently large integer** \(N\) preserves the ranks, uniformly for all changes of the complex coefficients on the same lists of labels.
The same is true of any finite list of matrix expressions in these inputs using arithmetic, blocks, adjoints, relative inverses and ordinary square inverses, including preservation of definedness.
No one fixed \(N\) works for all lists.

In particular, let \(C,A\) be matrices over \(R_G\), with \(l,n\) columns respectively, and put \(K=\pi_{\ker C}\).
There is an \(n\)-by-\(l\) matrix \(V\) of group elements with
\[
               \operatorname{rk}(A V K)
                       =\min(\operatorname{rk} A,\nu C).            \tag{2}
\]
One may use (1) with a different letter at each position.
One can use the same \(V\) for any prescribed finite list of pairs in these sizes.

### The arithmetic and the finite-rank test

Write \([x]=x+\mathbb Z\) and define the additive monoid
\[
 \mathcal S_H=\{[\operatorname{rk} B]: B\text{ a finite matrix over }\mathbb CH\}
               \subseteq\mathbb R/\mathbb Z .
\]
Block sums give addition.
The definition does not include subtraction.
Put \(\mathcal S=\mathcal S_J\).
Then \(\mathcal S_G=\mathcal S\).
For every rectangular \(A\) over \(D_G\) of rank \(r\),
\[
 \boxed{
 \begin{aligned}
   \pi_{\ker A}\text{ rational}
     &\ \Longleftrightarrow\ \operatorname{lp} A\text{ rational}
       \ \Longleftrightarrow\ A^\dagger\text{ rational}\\
     &\ \Longleftrightarrow\ [-r]\in\mathcal S .
 \end{aligned}}                                                     \tag{3}
\]
The last test asks for just one matrix \(B\) over \(\mathbb CJ\) with \(r+\operatorname{rk} B\in\mathbb Z\).
In particular
\[
             D_G=R_G\quad\Longleftrightarrow\quad
                          \mathcal S\text{ is a subgroup}.           \tag{4}
\]
It suffices that every group-ring matrix rank on \(J\) be rational as a real number.
No common denominator or assumption on \(D_J\) is used.

For finitely generated torsion-free \(J\), take any finite marking of \(G\).
In [the equation of A0003](../tasks/Yin_T_A0003_v3.md#contract) form the relation matrix \(K_0\) of [C131 v4](Yin_C_A0131_v4.md#statement) for the particular witnesses, including its first column.
For every \(u\in U_G\) the following are equivalent.

1. \(u\in D_G\).
2. The equation with both fractions has a solution with \(\operatorname{rk} K_0\in\mathbb Q\).
3. It has a solution with \([-\operatorname{rk} K_0]\in\mathcal S\).

Thus one can replace full row rank by rationality of the **number** \(\operatorname{rk}K_0\).
The equivalence is existential in the solutions.
The sufficiency assertions apply to each individual solution meeting the corresponding test.
In particular a counterexample to deletion on this \(G\) requires irrational rank with unavailable negative for every such solution.

For the universal question it suffices and is necessary that both of the following hold for every nontrivial finitely generated torsion-free \(J\).
\[
      \mathcal S_J\text{ is a subgroup},\qquad
                  D_{J*\mathbb Z}\cap U_J=D_J .                     \tag{5}
\]
Neither assertion for arbitrary such \(J\) is assumed in (3).

### Dimensions before and after rank closure

For \(A\) as in (3), take \(p=\operatorname{lp} A\).
As \(C\) ranges over rational matrices of the appropriate input width, the possible sizes of rational kernels in this projection are exactly
\[
  \boxed{\quad \{\nu C:\pi_{\ker C}\le p\}
       =\{h:0\le h\le r,\ [-h]\in\mathcal S\}.\quad}               \tag{6}
\]
A rational kernel means one defined by rational equations.
Its projection need not be assumed rational.
The supremum is always \(r\), and is attained precisely in (3).
In fact the rank closures of \(D_G\) and \(R_G\) are equal and every matrix projection over \(R_G\) has rational kernels inside it of dimensions arbitrarily close to its trace.

The ranks of all finite rational matrices, allowing arbitrary sizes, form
\[
                  \{x\ge0:[x]\in\mathcal S\}.                       \tag{7}
\]
The isomorphism classes of finitely generated projective right modules over \(D_G\), under direct sum, are classified by rank and form
\[
                 \{x\ge0:[x]\in\mathcal S\cap(-\mathcal S)\}.       \tag{8}
\]
Consequently the ordered group \(K_0(D_G)\) with distinguished unit identifies with the preimage of \(\mathcal S\cap(-\mathcal S)\) in \(\mathbb R\), with the usual order and unit one.
The results for \(G\) do not imply descent of rationality in (5).

## Argument

### Replacing the added letters

First work in \(\Delta=J*(\langle t\rangle\times\langle y\rangle)\) with \(t,y\) independent infinite cyclic generators.
The old \(G\) and the subgroups \(y^j J y^{-j}\) for \(j\ge1\) generate their free product.
Indeed \(t\) and the conjugate groups for \(j\ge0\) have that property.
Between consecutive nonidentity \(J\) syllables of indices \(j,k\), the middle factor is \(t^d y^{k-j}\).
It is nonidentity unless \(d=0\) and the indices coincide, excluded in a reduced word.
Pure words in \(t\) pose no further relation.
Thus the products
\[
       (y^{2i}a y^{-2i})(y^{2i+1}a y^{-(2i+1)})
\]
generate independent infinite cyclic factors free from \(G\), including when \(a\) has finite order.
The subgroup inclusion of \(G*F_b\) preserves ranks, since regular convolution decomposes over right cosets as copies of subgroup convolution.

It remains to substitute \(y=t^N\) in \(\Delta\).
Apply [the two-factor linearization in C1330](Yin_C_A1330_v1.md#ranks-under-free-products-and-inversion) to each matrix.
For clarity, split any product term \(uv\) into an added column with entry \(u\), an added row with entry \(-v\) and a pivot one, removing the product from the old position.
Elimination increases rank by one.
Iterating gives a sum \(M_1+M_2\) of matrices from the two factors, with any scalar coefficients treated in fixed positions, even at zero.
Passing to the stack of \(L_1=(M_1,-I)\), \(L_2=(M_2,I)\) adds another identity summand by elimination.
For stack width \(m\), its rank is
\[
       \min_{P=P^2=P^*\in M_m(\mathbb C)}
       \left(m-\operatorname{Tr}P+
           \operatorname{rk}(L_1P)+\operatorname{rk}(L_2P)\right).   \tag{9}
\]
This is the free sum formula there applied to the two positive Gram matrices.
It applies before and after substitution, with the same first factor.

The second rank in the sum is ordinary rank over the rational function field in the commuting variables.
Indeed Fourier transformation gives the integral of the fiber rank, constant off the null set of a nonzero maximal minor if the rank is positive.
A nonzero Laurent polynomial vanishes on a Haar null set by induction using Fubini and the one-variable assertion.
All minors of \(L_2P\) have support in a common finite box \([-d,d]^2\) for all scalar coefficients and all \(P\).
The map \((j,k)\mapsto j+Nk\) is injective there for \(N>2d\).
Thus the zero tests of all minors, hence (9) and the original ranks, are preserved simultaneously.
For a fixed \(N\), subtracting its proposed word from \(z_1\) shows why the assertion needs a bound on the list.

By [C837](Yin_C_A0837_v1.md#the-algebraic-operations) any specified regular expression has rank determined by finitely many group-ring ranks.
Indeed form its graph by finite homogeneous systems and project to the output, taking the difference of the nullities before and after imposing zero output.
These are fixed templates independent of scalar values, since the relative inverse uses the graph between the two supports with the complementary kernel and range equations.
Ordinary inverses can be replaced by relative inverses while testing full rank for each of their square arguments in order.
This proves the assertion for expressions.

To obtain (2), first use independent free generators \(z_{ij}\) as entries of \(V\).
The rank of \(\binom C{AV}\) follows from [C976 (1)](Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left).
Its constant matrix is \(\binom C0\), and the other coefficients are \(\binom 0{A e_i e_j^*}\).
On a nonzero complex subspace \(L\subseteq\mathbb C^l\) with projection \(P_L\), the combined coefficient range has rank \(\operatorname{rk}(CP_L)+\operatorname{rk} A\).
Indeed some coordinate is nonzero on \(L\), so all columns of \(A\) occur on the bottom, separately from the top.
The minimum of \(l-\dim L+\operatorname{rk}(CP_L)\) over nonzero \(L\) is \(\operatorname{rk} C\), by the rank bound on the complementary columns and equality on the whole space.
The zero subspace contributes \(l\) to the pencil test.
Subtracting the rank of the first row block now gives (2), since the extra rank is the dimension of the image of its kernel under \(AV\).
Zero widths give the result directly.
Apply (1) to the finite collection of these stacks, with fixed expressions for their coefficients.

### Rank residues and relative inverses

By [C977](Yin_C_A0977_v1.md#greatest-rank-with-the-coefficient-algebra-fixed) for \(B=\mathbb CJ\) and a single free Haar unitary, each rank over \(\mathbb CG\) is an integer plus the rank of one matrix over \(\mathbb CJ\).
This gives \(\mathcal S_G=\mathcal S\) since the reverse inclusion holds by restriction.
For any group \(H\), passing from \(\mathbb CH\) to \(D_H\) does not change \(\mathcal S_H\).
In fact [the pencil construction and Gram elimination in C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) give a realization \(\alpha L^{-1}\beta\) with \(L\) a group-ring matrix invertible over \(U_H\).
Use the finitely generated subgroup of an expression and combine entries by block sums.
The bordered matrix with blocks \(L,\beta,-\alpha,0\) in row order has rank \(\operatorname{rk}L+\operatorname{rk}(\alpha L^{-1}\beta)\).
Also an injective rectangular rational matrix \(F\) has rational left inverse \((F^*F)^{-1}F^*\).
The same Gram elimination applies to affiliated entries, since the Gram matrix of each initial segment of the columns is an affiliated unit by injectivity.
Here and below we use the calculus of [affiliated columns in C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut).
An image on these columns is the module of its range projection and a relative inverse maps that module back onto the module of the initial projection.

If the kernel projection of \(A\) is rational, then
\[
             A^\dagger=(A^* A+\pi_{\ker A})^{-1}A^*
\]
is rational by the same calculation.
This gives rationality of the range projection and the analogous argument on \(A^*\) gives the converse.
Rationality of the kernel projection requires \([-r]\in\mathcal S\) since its rank is the input width minus \(r\).

Conversely choose \(B\) as in (3), put \(T=A\oplus B\) and write \(c=\nu T\in\mathbb Z_{\ge0}\).
Use (2) with \(C=T\) and the other matrix equal to \(I_c\).
It gives \(V\) with \(c\) rows mapping \(\ker T\) isomorphically onto \(U_G^c\).
Indeed the initial projection of \(V\pi_{\ker T}\) has the full dimension of the kernel and its final projection the full target dimension, so faithfulness gives both equalities of projections.
For \(c=0\) take the empty matrix.
The stack \(\binom TV\) is injective.
As in [C124 v2](Yin_C_A0124_v2.md#a-single-gram-inverse),
\[
                T(T^*T+V^*V)^{-1}T^*=\operatorname{lp}T .          \tag{10}
\]
For \(z=Tx\), subtract from \(x\) the unique kernel column with the same \(V\)-image.
The resulting column solves the Gram equation with right side \(T^*z\).
Both sides of (10) vanish on \(\ker T^*\).
This proves (10) over the affiliated ring and gives a rational range projection in the \(A\) block.
This proves (3), with no boundedness hypothesis on \(A\).
If all negatives occur, (3) gives closure under relative inverses and hence \(D_G=R_G\).
Conversely equality gives rationality of all kernel projections, proving (4).
Every element of finite additive order in a monoid of residues has its negative there by taking a nonnegative multiple.

### Reading a finite-rank solution

Take a solution of (1) of A0003 with \(s,t_0\) the bounded affiliated units in its two fractions and \(u=s^{-1}a_0=b_0t_0^{-1}\).
Write \(X_0=1\) and \(X_j\) for the left translations at the marking.
Normalize the prescribed space to
\[
             V=s^{-1}\Big(\mathbb C s+\sum_j\operatorname{Ran}T_j\Big)
                       \subseteq U_G,\qquad
             E=\sum_{j\ge0} V X_j ,
\]
where the sum includes just the marking and index zero.
The embedding of the tracial \(L^2\) space into the affiliated ring is used here.
Choose a basis \(v=(1,v_2,\ldots,v_m)\) of \(V\).
The matrix \(K_0\) has first column \(e_1\) and the remaining columns are \((\sum_j c_{ij} X_j)_{i=1}^m\) for a basis of the scalar relations \(\sum_{i,j}c_{ij}v_i X_j=0\).
Left division by \(s\) preserves the relation space, so this is the same construction as in C131 v4.
Changes of basis preserve the rank.

By [the tensor identification of C131 v1](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank), outer division on the two sides gives
\[
       u\otimes1-1\otimes u=
       \sum_i(l_i X_{j_i}\otimes r_i-l_i\otimes X_{j_i} r_i),
       \qquad l_i\in V,\quad r_i\in U_G,                             \tag{11}
\]
with tensors over \(\mathbb C\).
Indeed use the negatives of the tensors for \(T_j\) after multiplying on the left by \(s^{-1}\) and on the right by \(t_0^{-1}\).
The right side belongs to \(E\otimes U_G\), and hence \(u\in E\) by applying the quotient by \(E\) on the first factor.

Suppose now that \([-\operatorname{rk} K_0]\in\mathcal S\).
We have \(vK_0=e_1^*\), with the coordinate row on the column index set of \(K_0\).
The row \(w=e_1^*K_0^\dagger\) is rational by (3) and satisfies \(wK_0=e_1^*\) since \(K_0K_0^\dagger K_0=K_0\).
Thus \(v_iX_j\mapsto w_i X_j\) defines a linear map \(f:E\to D_G\), with \(f(1)=1\) and \(f(l X_j)=f(l)X_j\) on \(V\).
Apply it to the first factor of (11) and multiply the two resulting factors.
Every term on the right cancels, giving \(u=f(u)\in D_G\).
A rational number for the rank meets this hypothesis by finite order.
Finally if \(u\in D_G\), [C131 v4 (3)](Yin_C_A0131_v4.md#statement) gives a solution with full row rank, so the three conditions are equivalent.

By [C131 v1](Yin_C_A0131_v1.md#statement), complete deletion on any finitely generated group means equality of the two algebraic closures there.
By [C158 v2 (2)](Yin_C_A0158_v2.md#statement), \(R_G\cap U_J=R_J\).
If deletion holds universally for finitely generated torsion-free groups it applies both to \(J\) and to its torsion-free free product with \(\mathbb Z\), giving (5) by (4).
Conversely (5) and (4) give \(D_J=R_J\).
The trivial group has this equality directly.

### Fitting the desired dimension

First prove (7).
Necessity follows from the bordering calculation.
Every rank can be increased by an arbitrary nonnegative integer using an identity block.
For a rational matrix \(X\) of rank \(s\) and integer \(0<d\le s\), use (2) with \(C=0\) on \(d\) coordinates and \(A=X\), obtaining \(V\) with \(F=XV\) injective.
The projection \(Q=F(F^*F)^{-1}F^*\) is rational of rank \(d\), under \(\operatorname{lp}X\).
Thus \((I-Q)X\) has rank \(s-d\).
This proves (7).

For (6), necessity again follows from the residue of the defining matrix.
Conversely take \(0\le h\le r\) with \([-h]\in\mathcal S\).
Choose a group-ring matrix of nullity \(h+d\) with \(d\) a nonnegative integer, using the residue and adding zero columns if necessary.
As in (10), append \(d\) rows of group elements surjective on this kernel by (2).
Call the resulting matrix \(C_1\), now of nullity \(h\).
Use (2) once more to find \(V\) such that \(A V\) is injective on its kernel.
Then
\[
           F=\binom {C_1}{A V},\qquad L=(F^*F)^{-1}F^*
\]
are rational and \(L F=I\).
The condition on \(y\) that
\[
                     (I-FL)\binom 0y=0
\]
is rational and says exactly that \(y=AVx\) with \(C_1x=0\).
It defines a kernel of dimension \(h\) in \(p\).
This proves (6).
When \([-r]\) is unavailable, \(r\) is irrational and the nonnegative multiples of \([r]\) are dense modulo integers.
For example two of the first \(k+1\) multiples have distance at most \(1/k\) on the circle, giving a positive multiple with a nonzero step of absolute value at most \(1/k\) in one of the two directions.
Nonnegative multiples of this step approach every point within \(1/k\).
Thus the supremum in (6) is still \(r\).

### All projections over the regular closure

Let \(p\) now be any projection over \(R_G\) of rank \(a_1\).
If \(\mathcal S\) is a subgroup, (4) gives the kernel of \(I-p\) itself.
Otherwise \(\mathcal S\) contains an irrational residue, so (7) gives a dense set in the nonnegative half-line.
Assume \(a_1>0\).
Use [C837](Yin_C_A0837_v1.md#projecting-a-solution-space) to write the module of \(p\) as \(B\ker T\) over \(U_G\), with group-ring matrices \(B,T\).
Put \(b_1=\nu\binom TB\), so \(\nu T=a_1+b_1\).
For \(0<\epsilon<a_1\), choose a rational matrix \(X\) with \(b_1<\operatorname{rk} X<b_1+\epsilon\).
By (2) choose \(V\) with \(XV\) injective on the kernel of \(\binom TB\).
The kernel of \(T_1=\binom T{XV}\) then has dimension at least \(a_1+b_1-\operatorname{rk}X>a_1-\epsilon\), and \(B\) is injective there.
The left inverse argument for \(\binom {T_1}B\) makes its projected space \(B\ker T_1\) a rational kernel in \(p\).

Apply this assertion to the graph projection of any \(Y\) over \(R_G\).
By [C1970 (2)](Yin_C_A1970_v1.md#four-optima) we obtain \(Y=Z+Q C\) with \(Z,C\) rational, \(Q\) over \(R_G\), and \(\operatorname{rk} C\) arbitrarily small.
Thus \(Y\) is arbitrarily close in rank to \(Z\), proving equality of rank closures.

### Projective modules

Represent a finitely generated projective right module by the image of an idempotent \(E\) on finite free columns over \(D_G\).
The complementary idempotent has rank equal to the width minus \(\operatorname{rk} E\), by their direct decomposition on affiliated columns.
Thus both residues belong to \(\mathcal S\).
By (3), \(p=\operatorname{lp} E\) is rational, and \(pE=E,\ Ep=p\) show equality of the images already on rational columns.
Conversely, for a number in (8) use (7) and take the rational range projection by (3).

An isomorphism of projected modules is given by rectangular matrices between the two projections with mutual products the two projections.
These identities persist on affiliated columns and force equality of ranks.
Conversely for rational projections \(p,q\) of equal rank use (2) with \(C=I-p\) and \(A=q\).
Then \(qVp\) has supports \(p,q\) and its relative inverse is rational by (3), giving the isomorphism.
This proves (8).
Taking the group of differences of this cancellative monoid gives the asserted ordered group, with the scalar free module of rank one.

## Current assessment

[Selected decision](#decision-reviewed-free-cyclic-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:24 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform word substitutions, (2)–(8), the finite-rank criterion, rank closures and projective modules. |
| argument | [Argument](#argument) | All arguments from the replacement in the two factors through classification of projectives, including (9)–(11). |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Two-factor rank formula via the free sum, applied before and after the abelian specialization. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Fixed templates for ranks of regular expressions and projection of finite homogeneous systems. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Rank of a pencil in new free Haar unitaries with arbitrary affiliated coefficients. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | The rank in the free cyclic extension is an integer plus the rank of one matrix over the fixed algebra. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Ordinary rational realizations and positive Gram elimination for injective matrices. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated matrix calculus and the description of images and supports. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Recovery of the range projection from a Gram inverse with a complementary set of rows. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equation and regular closure, and the finite-rank tensor identification. |
| dependency | [C131 v4](Yin_C_A0131_v4.md#decision-prescribed-space) | Relation matrix of the prescribed solution space and existence of a full-row-rank solution for each rational element. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Exact intersection with the affiliated algebra of the free factor for the regular closure. |
| dependency | [C1970](Yin_C_A1970_v1.md#decision-reviewed-rectangular-loss) | Graph formula (2) for approximating a regular expression by a rational matrix. |

### Decision reviewed-free-cyclic-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:29 |
| status | proved |
| reason | I accept the proof for the actual group trace, including coefficients and expressions that already use the cyclic generator.
For a fixed finite-rank solution the new hypotheses are sufficient, while the equivalences for membership quantify over the choice of solution.
The two universal requirements in (5) remain open here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform word substitutions, (2)–(8), the finite-rank criterion, rank closures and projective modules. |
| argument | [Argument](#argument) | All arguments from the replacement in the two factors through classification of projectives, including (9)–(11). |
| dependency | [C1330](Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Two-factor rank formula via the free sum, applied before and after the abelian specialization. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Fixed templates for ranks of regular expressions and projection of finite homogeneous systems. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Rank of a pencil in new free Haar unitaries with arbitrary affiliated coefficients. |
| dependency | [C977](Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | The rank in the free cyclic extension is an integer plus the rank of one matrix over the fixed algebra. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Ordinary rational realizations and positive Gram elimination for injective matrices. |
| dependency | [C398](Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Affiliated matrix calculus and the description of images and supports. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Recovery of the range projection from a Gram inverse with a complementary set of rows. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equation and regular closure, and the finite-rank tensor identification. |
| dependency | [C131 v4](Yin_C_A0131_v4.md#decision-prescribed-space) | Relation matrix of the prescribed solution space and existence of a full-row-rank solution for each rational element. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Exact intersection with the affiliated algebra of the free factor for the regular closure. |
| dependency | [C1970](Yin_C_A1970_v1.md#decision-reviewed-rectangular-loss) | Graph formula (2) for approximating a regular expression by a rational matrix. |
| review | [R1947](../audits/reviews/Yin_R_A1947_v1.md#finding) | Independent review of the entire result and proof and the uses of all eleven direct mathematical inputs, with the upstream review boundaries stated there. |
