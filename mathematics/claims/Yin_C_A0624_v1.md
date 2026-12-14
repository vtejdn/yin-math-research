---
author: Yin
---

# Cyclic coefficient stages on the convex hull of a jump stabilizer

The main researcher for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#finite-matrices-over-the-right-group).
The [path argument of C622](Yin_C_A0622_v1.md#the-matrices-for-arbitrary-right-actions) keeps track of the right orbits that occur in a fixed determinant comparison.
We keep the degrees **inside** the sites as well.
After cutting by the convex hull of the stabilizer, all relevant words belong to a finitely generated subgroup of that hull.
We use the power identity of [C620](Yin_C_A0620_v1.md#one-denominator-for-all-powers) at a single power at a time.
The rational direction and its coefficient ring are allowed to change with the power, but the costs of both systems stay fixed.

## Statement

Let \(K\) be torsion-free abelian, \(B\) bi-ordered and
\[
                       1\to K\to G\xrightarrow{\pi} B\to1
\]
a group extension, with no splitting assumption.
Use the notation of [C568](Yin_C_A0568_v1.md#statement) for the actual division rings, the ordinary logarithmic Fuglede–Kadison determinant \(\ell\) on their invertible matrices, the omitted-zero logarithm \(\mathcal P\) and the first coefficient \(c(A)\) of the determinant in the ordered series on \(B\).
Use left convolution and the regular trace summed on matrix diagonals.
For a convex jump \(N_0<H_0\) in \(B\) use the ordered quotient and its map
\[
             \chi_0:H_0\to\Lambda=H_0/N_0\ \subseteq\ \mathbb R .
\]
Let \(J_0\) be the subgroup of the normalizer of \(H_0\) acting identically on \(\Lambda\), and \(W_0\) the smallest convex subgroup of \(B\) containing \(J_0\).

Allow the following alternative at any jump in [C623 v2](Yin_C_A0623_v2.md#statement).
For every finitely generated subgroup \(\Delta\le W_0\), require
\[
    \text{the homomorphisms }\chi_0(\Delta\cap H_0)\longrightarrow
                   \mathbb Z\text{ to separate points}.              \tag{1}
\]
In (1) the group \(\Delta\cap H_0\) need not itself be finitely generated.
For example (1) holds if the image is always finitely generated.
There is no order condition on \(J_0/H_0\) in this alternative.

Keep the other alternatives of C623 v2 at the remaining jumps and its provisions for restrictions to finitely generated subgroups and equivariant quotients of \(K\).
Then
\[
 \begin{split}
       \ell_G(A)&\ge\ell_K(c(A)),\\
       \mathcal P_G(T)&\ge\ell_K(c(A))
                    \ge\sum_{p\ \mathrm{prime}}(r-r_p(T))\log p\ge0.    \tag{2}
 \end{split}
\]
The first claim holds for every full square matrix \(A\) over the finite crossed sums \(\mathbb C(K)*B\).
The second applies to every rectangular integral group-ring matrix \(T\) of positive rank \(r\) and any full square submatrix \(A\) of size \(r\), using the residue ranks of [C567](Yin_C_A0567_v1.md#statement).
Nonnegativity includes rank zero and holds on every finite extension of \(G\).

More specifically, in the countable case one may impose (1) just on the convex hull of \(\pi(J_{[P]})\) for each class \(P\) used in the proof, with \(J_{[P]}\) as in [C572 (4)](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup).
The order of the normalizer in the example below has a finitely generated subgroup with infinitely decreasing convex subgroups.
The general case of an arbitrary action of a bi-ordered quotient on an abelian kernel remains open here.

## Argument

### One coefficient stage

First work in a countable group at one jump treated by (1).
Write
\[
      H=\pi^{-1}H_0,\quad N=\pi^{-1}N_0,\quad
      \chi=\chi_0\pi|_H,\quad J=N_G(H),\quad \widehat J_0=\pi^{-1}J_0,
            \quad E=\mathbb C(K),\quad F=D_{\mathbb C}(H).
\]
Use the series over \(B\) with coefficients in \(E\) from [C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters).
In particular \(F\) is represented on \(H_0\).
For a rational direction \(\varphi:\Lambda\to\mathbb Q\) as in [C572](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup), put
\[
       \phi=\varphi\chi,\quad M=\ker\phi,\quad D'=D_{\mathbb C}(M),
       \quad\Xi=\phi(H),\quad T_C=D'*C,\quad F_C=\operatorname{Frac}T_C
\]
for a nonzero cyclic \(C\le\Xi\).
The subscript on \(F_C\) here refers to \(\phi\), not to \(\chi\).
We use \(T_\Xi=\bigcup_C T_C\) and \(F=\bigcup_C F_C\) by [C572](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup).
In particular a nonzero homogeneous basis element of \(T_\Xi\) can be taken to be a group lift with the required \(\phi\)-degree.

Use a weight \(v:F^\times\to\mathbb R\) given by a positive finite combination of the weights (5) of C572 in this same direction at the same initial lattice.
Write \(C_0=\mathbb Z\subseteq\Xi\) for the initial cyclic stage.
We always use stages \(C\) containing \(C_0\).
Let \(S'\) be the localization of \(T_\Xi\) at its nonzero elements of value zero.
The [right denominator and matrix calculation of C572 (9)](Yin_C_A0572_v1.md#positive-matrices-and-their-reductions) applies to \(v\).
Indeed the nonnegative additive weights on the finite cyclic stages are added with the same coefficients, so the injection for the denominator calculation and the triangular matrix formula still apply.
Thus full square matrices over \(S'\) have nonnegative determinant value, with equality exactly for matrices invertible over \(S'\).
On each \(F_C\) we will use positive **rational** coefficients in the finite combination, so the values lie in a discrete subgroup of \(\mathbb R\) by the fixed index in C572 (5).

Two facts identify the smaller rings needed below.
\[
 \begin{split}
         F_C&=\{x\in F:\operatorname{supp}_B x
                   \subseteq\chi_0^{-1}(\varphi^{-1}(C))\},\\
        S_C'&:=S'\cap F_C
          =T_C\{d\in T_C\setminus\{0\}:v(d)=0\}^{-1}.                \tag{3}
 \end{split}
\]
The support restriction in the first equality is automatic on \(F_C\) by series inversion on a subgroup.
In the opposite direction take \(x d=a\) with \(a,d\in T_\Xi,\ d\ne0\).
By right multiplication by a homogeneous unit we may give \(d\) a term of degree zero.
Restrict both sides to \(\phi\)-degrees in \(C\).
Since all degrees of \(x\) lie in \(C\), only the \(C\)-part of \(d\) enters and it is nonzero.
Thus \(x\in F_C\).
This use of the support does not order series by \(\phi\).
It uses only the finite coset decompositions of \(a,d\) and finite coefficient sums in the original order.

For \(x\in S'\cap F_C\) use \(x d=a\) with \(v(d)=0\).
The right ideal
\[
                           \{r\in T_C:xr\in T_C\}
\]
has a nonzero generator \(z\) by skew Laurent division, since \(x\in F_C\).
Decompose \(d=\sum d_i h_i\) on distinct cosets of \(C\) in \(\Xi\), using \(d_i\in T_C\) and group lifts \(h_i\).
Every \(x d_i\) belongs to \(T_C\) by restricting \(a\) to the same coset and removing \(h_i\).
It follows that \(d=z d'\) for some \(d'\in T_\Xi\).
Both values are nonnegative, so \(v(z)=0\).
Now \(x=(xz)z^{-1}\), proving (3).

Every finitely generated right ideal of \(S_C'\) is principal by replacing the generators by their numerators and using the same fact over \(T_C\).
The right fractions of \(S_C'\) give \(F_C\), with the Ore property by common right multiples in \(T_C\) after removing invertible denominators.
For a full matrix over \(S_C'\) the zero value criterion for invertibility holds because the inverse over \(F\) is over \(F_C\) by elimination and one can use (3).
The discrete values therefore allow the [series comparison of C549](Yin_C_A0549_v1.md#use-in-ordered-series) over **any** bi-ordered group preserving the data.
Here is a short direct proof of precisely that finite matrix input.

### A discrete coefficient calculation

Let \(A\subseteq L\) be a unital right Ore domain and its division ring of fractions, with every finitely generated right ideal principal.
Suppose \(v\) has discrete image on \(L^\times\), is nonnegative on determinants of all full matrices over \(A\), and value zero there implies invertibility over \(A\).
Take any bi-ordered group with conjugations preserving \(A,v\) and factors units of \(A\).
We claim the first-coefficient value is nonnegative on determinants of full square matrices over its crossed series ring with coefficients in \(A\).
This is a noncommutative variant of the [reduction in C517](Yin_C_A0517_v1.md#reduction-of-coefficients).

For a full matrix process the columns from left to right, retaining columns \(C\) with nonnegative degrees and linearly independent constant columns over \(L\).
The first is normalized by right multiplication by a lift of the inverse least degree, at no cost.
With \(k\) retained columns choose a set of \(k\) rows on which \(C_e\) is invertible.
Let \(J'\) be the corresponding row selection, \(a\) the next column, and put
\[
                    y=(J'C)^{-1}J'a,\qquad z=a-C y .
\]
Then \(J'z=0\) and \(z\ne0\) by fullness.
Use coefficients to the left of the lifts.
Let \(g\) be the first degree where \(z\) is nonzero or \(y\) has a coefficient outside \(A\).
Subtract \(C y_{<g}\) from \(a\) and multiply the resulting column on the right by the inverse of the lift of \(g\).
The new column has nonnegative degrees and constant \(z_g+C_e y_g\), by the order of the product.
If \(z_g\ne0\), the constant is independent of \(C_e\) by the choice of rows, and we retain this column.

Otherwise the constant belongs to the \(L\)-span but is outside the right \(A\)-span of the preceding constants.
The enlarged right \(A\)-module of constants is free of rank \(k\).
Indeed project to a coordinate, split off a generator of a nonzero image and proceed on the kernel, a finitely generated direct summand, as in [C571](Yin_C_A0571_v1.md#length-on-torsion-modules-over-the-coefficient-domain).
Independence and spanning over \(L\) follow by common right denominators.
An invertible column change over \(A\) takes the \(k+1\) constant columns to a basis of that module and a zero column.
To see this, split the surjection onto the free module by lifting the basis.
The kernel is a finitely generated direct summand of \(A^{k+1}\) and is free of rank one by the same argument.
The resulting change of basis is invertible over \(A\), of determinant value zero.

Apply this change to the whole series columns.
On the original row set the new \(k\)-square constant minor has strictly smaller value.
Indeed the previous \(k\) columns are the new basis times a full matrix over \(A\) which is not invertible there, by strict enlargement.
Its determinant value is strictly positive.
The new minor remains full since the \(L\)-span did not change.
Repeat with the remaining column.
All these minor values are nonnegative and discrete, so for each \(k\) only finitely many restarts occur.
At full size the constant matrix is invertible over \(L\).
Its determinant value gives the required bound by [C621 v2 (4)](Yin_C_A0621_v2.md#series-operations).
Every operation preserved the determinant value, which proves the claim.

### A weight and a finite list independent of the direction

Fix one positive-presentation computation for a full matrix as in [C572 (10)–(12)](Yin_C_A0572_v1.md#applying-the-comparison-only-to-the-required-maps).
All the positive matrices used for the pivots and shears, after removing the indicated row translations, have finite \(B\)-support and invertible constant over \(E\).
At a site \(sH\) the diagonal \(L_+(sH)\) retains and conjugates back just the terms in \(sHs^{-1}\).
We need nonzero counts on only finitely many \(J/H\)-orbits of sites for all these matrices.
Indeed each nonidentity degree lies at exactly one convex jump, so can contribute outside \(D_{\mathbb C}(N)\) only at the sites of one such orbit by [C525](Yin_C_A0525_v1.md#the-relative-index-of-a-full-matrix).
All counts vanish on \(D_{\mathbb C}(N)^\times\).
At representatives of these finitely many orbits form the list of determinants of the diagonal matrices, using any representatives of their multiplicative classes in \(F^\times\).
Include also the product \(X\) for the jump in [C572 (12)](Yin_C_A0572_v1.md#applying-the-comparison-only-to-the-required-maps).

Use one finite lattice \(L_0\le\Lambda\) for the entire list.
By the [finite divisor calculation of C568](Yin_C_A0568_v1.md#division-rings-along-a-jump-of-the-quotient) each divisor is a finite signed sum of simple classes.
Their nonnegative ratios of logarithmic weight to width are preserved by induction to a larger lattice, and divided by the positive dilation \(r_j\) on transport by \(j\in J\).
Take the union of the positive ratios in this list.
As in [C551 (11)](Yin_C_A0551_v1.md#summing-the-integer-inequalities), for one class of ratios modulo dilation fix a target \(a_*>0\) in the class.
For every ratio \(a\) in this class choose \(j_a\) with \(r_{j_a}=a/a_*\), and take a finite lattice \(L\) containing \(L_0\) and each \(r_{j_a}L_0\).
Transport the terms with ratio \(a\) by \(j_a\) and induce to \(L\).
The resulting signed sum for \(X\) is the corresponding sum in C551 (11).
If it has empty support its contribution to the logarithm is zero.

Fix a simple class \(P\) in this sum and put
\[
             J_* = J_{[P]}=\{j\in\widehat J_0:\beta_j P\in H\cdot P\},
                           \qquad \Gamma=J_*/H .
\]
Here \(\beta_j\) is conjugation or the induced transport, and \(\Gamma\) has the induced bi-order.
Fix a primitive direction \(\psi:L\to\mathbb Z\) at which \(P\) survives, as in C572.
For **any** extension \(\varphi:\Lambda\to\mathbb Q\) take the weight of [C572 (5)](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup) for one constituent of the indicated image of \(P\).
By [C572 (6)–(8)](Yin_C_A0572_v1.md#which-classes-the-weight-detects) it has finitely many translates under \(J_*\).
Sum the distinct translated weights and divide by the positive value of the sum on \(P\).
This gives a \(J_*\)-invariant weight \(v\) of the kind used in (3).
All translates still use the same direction since \(\widehat J_0\) acts identically on \(\Lambda\).
The normalizing factor is positive rational by the counts in C572.
On the classes at \(L\) the normalized weight is exactly the indicator of \(H\cdot P\).
At every larger lattice all detected classes have ratio \(a_*\), by C572 (6).

Consequently for every element \(x\) on the list the entire function
\[
                           J_* j\longmapsto v(\beta_j x)
                             \quad\text{on }J_*\backslash J           \tag{4}
\]
is independent of the extension \(\varphi\) and has finite support.
Indeed contributions require \(r_j=a/a_*\) for one of the chosen ratios in the list.
In that case \(j=k j_a\) for \(k\in\widehat J_0\).
The transported lattice lies in \(L\) and the weight reads precisely the signed multiplicity in \(H\cdot P\).
Each fixed source class at \(L\) moves into this orbit on at most one left coset of \(J_*\).
This also proves the assertion if different contributions cancel.

In particular for each positive matrix the exceptional orbits where its site diagonal has nonzero value are a finite fixed set of right \(\Gamma\)-orbits on \(\Omega=B/H_0\), independent of the extension.
The exceptional orbits are exactly those with diagonal not invertible over \(S'\) by the matrix criterion above.
Their determinant values are independent of the extension too.
The ring \(S'\) may depend on the direction.

### Testing one power

Use the full space of series \(W\) on \(\Omega\) with coefficients in \(F\) and its submodule \(V\) with coefficients in \(S'\) as in [C572](Yin_C_A0572_v1.md#positive-matrices-and-their-reductions).
The right rings are the crossed series on \(\Gamma\) with these coefficients, using lifts in \(J_*\).
In the notation of C620, use the name \(P_{\rm tot}\) for the combined auxiliary system and \(Q_{\rm tot}\) for the combined full system of the Gaussian factors.
Their Schur complement is the full input matrix acting on the site spaces and preserves \(V\).
The shears, the separate pivots, and their combined systems use exactly the [formulas in C572](Yin_C_A0572_v1.md#applying-the-comparison-only-to-the-required-maps) and [C620](Yin_C_A0620_v1.md#the-comparison-of-two-systems).

Fix comparisons as in [C622 (9)](Yin_C_A0622_v1.md#the-matrices-for-arbitrary-right-actions).
For each positive system replace its Schur block on the exceptional orbits by the identity, keeping the other three blocks in the original coordinates.
This uses the inverse on the complementary sites, a pair isomorphism by the site criterion.
Use the same row translations for the comparisons as for the systems.
On triangular systems keep all off-diagonal blocks.
The differences factor by admissible maps through the indicated finite orbits, with fixed choices of representatives.
All the actual maps and factorizations between ambient spaces are independent of \(\varphi\), by the fixed exceptional sets just proved.
In particular the inverse on the complementary sites is taken over \(F\), which is fixed.

Let \(w_P,w_Q\) be the values of \(\delta\) from [C620 (5)](Yin_C_A0620_v1.md#finite-rank-differences) on each system times its chosen comparison inverse, using the leading \(v\) on the series division ring.
This definition for two specified comparisons uses no positivity on finite matrices over the smaller series ring.
By [elimination at the exceptional orbits in C622 (8)](Yin_C_A0622_v1.md#elimination-at-the-exceptional-orbits) the value for each positive system is the sum of the exceptional site values.
That calculation uses only (4) above and the finite determinant identity, since conjugating the difference by the elimination maps leaves its \(\delta\) unchanged.
The triangular rule for these choices follows from the finite-rank differences on the diagonal and the unchanged off-diagonal blocks, exactly as in C620.
Thus \(w_P,w_Q\) are independent of \(\varphi\).
By [C572 (11)–(12)](Yin_C_A0572_v1.md#applying-the-comparison-only-to-the-required-maps) we have the identity
\[
                         w_Q-w_P=\sum_{J_*j\in J_*\backslash J}
                                                  v(\beta_j X).       \tag{5}
\]
Only the equality by Schur elimination at each site is used here.
In particular a shear contributes the same value to both systems, since the auxiliary block on its diagonal is the same.

For each positive integer \(m\) we claim there is a fixed finite square matrix \(D_m\) over the smaller series ring, invertible over the ambient series division ring, such that
\[
                  \widehat v(\operatorname{Det}D_m)
                              =w_P+m(w_Q-w_P).                       \tag{6}
\]
Here \(\widehat v\) takes \(v\) of the first coefficient, and the same matrix works for every extension \(\varphi\).
Indeed in [C620 (8)](Yin_C_A0620_v1.md#the-comparison-of-two-systems) the sole nonidentity denominator needed is \(D=I+ZP_0^{-1}U\) from the difference \(P_{\rm tot}-P_0=UZ\) with its chosen comparison \(P_0\).
Its determinant value is \(w_P\) by C620 (5).
It is needed only once, in \(-B'P_{\rm tot}^{-1} C'\).
The other terms of the finite factorization of \(TJ_0^{-1}-I\) there need identity denominators only, where \(T,J_0\) in this sentence denote the two block maps of C620.
Thus the block diagonal denominator \(D_1'\) for that factorization has value \(w_P\).
The product \(TJ_0^{-1}\) is admissible and has \(\delta=w_Q-w_P\) by the two finite-rank shears in that proof, without using (9) there.
Take \(D_m=D_1'+M_m\) in the equality of [C620 (7)](Yin_C_A0620_v1.md#one-denominator-for-all-powers).
This proves (6) before using any inequality on these series matrices.
Every forward power in \(M_m\) is admissible, so \(D_m\) is over the smaller series ring for each choice of \(\varphi\).

### Supports before grouping into sites

Identify elements of \(W\) with series on \(B\) over \(E\) by expanding the coefficients at each site.
The supports within a site are well ordered and the sites are convex intervals, so this is the embedding of [C572](Yin_C_A0572_v1.md#applying-the-comparison-only-to-the-required-maps).
The right series on \(\Gamma\) expand inside the subgroup \(\pi(J_*)\) of \(B\).
Use representatives in \(G\) when placing a single orbit into the site space.

For a fixed \(m\), all the entries of \(D_m\), expanded in this way, have supports contained in a finite union of sets
\[
                             P_1^* b\ \cap\ \pi(J_*),                 \tag{7}
\]
where \(P_1\) is a finite alphabet of strictly positive elements of \(B\), \(P_1^*\) denotes all their finite products and \(b\in B\).
To check this, repeat [C622 (9)](Yin_C_A0622_v1.md#the-matrices-for-arbitrary-right-actions) with full supports on \(B\) before taking sites.
Left multiplication by a fixed group element translates the support and elements of \(E\) have just identity degree when nonzero.
Site projections restrict the support.
A full or compressed positive inverse enlarges it on the left by a positive monoid with finite alphabet.
Indeed the compression to a union of sites acts there with the same invertible degree-zero matrix as the uncompressed operator.
After removing that constant, its geometric series uses only positive steps with projections between them, with finite sums at each degree by [C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters).
This computes the actual inverse used on the site space.
For instance multiplication by the original operator verifies the identity in the larger space of series on \(B\), where the compressed inverse is unique by considering the least term.
The inverse on \(W\) already exists by the site calculation and agrees there.

The property of enlarging the support by a finite union of left products \(P_1^*b\) is closed under composition, by conjugating a finite positive alphabet by \(b\), and under sums.
Orbit projections, insertions and coordinate changes by the fixed representatives respect it, using a fixed left translation to or from the representative of each of the finitely many selected orbits.
Every comparison, its inverse and the factors of the finite differences therefore respect it by their block formulas.
This applies to the actual maps in (6), without an arbitrary choice of a matrix expression for the rational inverse.
In particular the denominator \(D\) there uses \(P_0^{-1}\), and the forward map in (7) of C620 uses the Schur complement and the comparison inverse.
A fixed power uses only finitely many compositions.
Applying to the single-coordinate identity series gives (7).

Put \(W_0\) equal to the convex hull of \(\pi(J_*)\) for the more precise assertion, or use the hull in the statement.
Each set (7) lies in a finitely generated subgroup of \(W_0\).
Indeed follow the word from \(bW_0\) to \(W_0\) in the ordered coset set \(B/W_0\).
Every step stays at its current coset or moves strictly forward.
Only finitely many strict itineraries are possible by [the subsequence argument in C622](Yin_C_A0622_v1.md#paths-between-two-classes), since a proper subsequence of a strict itinerary cannot have the same endpoints.
Here the left action on \(B/W_0\) has the required order property by convexity and the bi-order.
Thus altogether there are only finitely many visited cosets.
Choose a representative \(s_C\) for each, using one for \(W_0\).
A step \(a:C\to C'\) contributes \(s_{C'}^{-1}a s_C\in W_0\), and the initial factor is \(s_{bW_0}^{-1}b\).
There are only finitely many factors and their products include every target element, by cancellation of the intermediate representatives.
Taking all the sets (7) gives one finitely generated subgroup \(\Delta_m\le W_0\) containing all supports.
It has been chosen without using \(\varphi\).

### Choosing the direction after the power

Write \(A_m=\chi_0(\Delta_m\cap H_0)\).
There is an extension \(\varphi\) of \(\psi\) for which \(\varphi(A_m)\) is cyclic, allowing the zero group.
To see this use rational spans inside the reals.
On the finite dimensional space \(\mathbb Q A_m\cap\mathbb Q L\) the rational extensions of integer characters on \(A_m\) separate points, since multiples of each vector by a suitable positive integer lie in \(A_m\).
Thus their restrictions span the dual of the intersection.
By (1) a finite rational combination realizes the prescribed extension of \(\psi\) on this intersection.
On \(A_m\) its image has bounded denominators.
Combining with the given function on \(\mathbb Q L\) and extending linearly to \(\mathbb Q\Lambda\) gives the desired \(\varphi\).
This is the finite dimensional separation argument in [C568](Yin_C_A0568_v1.md#the-count-at-a-rational-direction) applied only on the intersection.

Take \(C\le\Xi\) generated by \(\mathbb Z\) and \(\varphi(A_m)\).
For the outer degrees restrict to
\[
          \Gamma_m=\text{image of }\Delta_m\cap\pi(J_*)
                                     \text{ in }\pi(J_*)/H_0 .
\]
This need not be finitely generated.
Choose lifts of \(\Gamma_m\) inside \(J_*\) with \(B\)-degrees in \(\Delta_m\cap\pi(J_*)\).
Their factors are in \(H\) and have \(\phi\)-degree in \(C\).
They therefore belong to \(T_C^\times\).
The conjugations preserve \(F_C,T_C\) since \(J_*\) acts trivially on \(\Lambda\), and preserve \(S_C'\) by (3) and invariance of \(S'\).
The value of the first coefficient is unchanged by the lift choices, with all lift changes given by elements of \(H\) of value zero.

In the resulting coordinates, \(D_m\) has all its entries in \(S_C'((\Gamma_m))\).
Indeed they are over \(S'((\Gamma))\) by (6).
In the full \(B\)-support every term lies in \(\Delta_m\cap\pi(J_*)\).
After grouping by an outer degree and removing its new lift, every inner support element therefore belongs to \(\Delta_m\cap H_0\).
The coefficient belongs to \(F_C\) by (3), proving the claim.
The matrix is full over \(F_C((\Gamma_m))\) by Gaussian elimination in that division subring of definition.
The determinant value there agrees with that in (6) by the same calculation of pivots.
The discrete coefficient calculation with \(A=S_C'\), \(L=F_C\) now gives
\[
                             w_P+m(w_Q-w_P)\ge0 .
\]
This holds for every \(m\ge1\).
Although we chose the direction separately for each \(m\), both numbers on the left are fixed by (4).
We conclude \(w_Q-w_P\ge0\).

By the orbit count in [C551 (12)](Yin_C_A0551_v1.md#summing-the-integer-inequalities), (5) with this normalization is precisely the sum of the signed multiplicities on \(\widehat J_0\cdot P\) of the transported sum for \(X\).
Indeed the denominator subgroup for (4) is \(J_*\) itself and the detected value on \(P\) is one.
Thus that signed multiplicity is nonnegative.
All classes on that orbit have the same nonnegative logarithmic weight.
Sum over the finitely many relevant orbits and then over the dilation classes as in C551.
This proves the jump comparison under (1), including the smaller convex hull in the countable formulation.

The [summation of C572](Yin_C_A0572_v1.md#summation-and-the-example) and [C623 v2](Yin_C_A0623_v2.md#passage-to-the-regular-logarithm) now give (2).
For the general formulation, (1) passes to subgroups with the induced order.
A jump after restriction is obtained by intersection with an ambient jump, and an element of its normalizer acting identically on the quotient normalizes the original jump and acts identically there.
This follows as in [C568](Yin_C_A0568_v1.md#equivariant-quotients-of-the-kernel), since preserving the jump of one element and its nonzero image fixes the jump and its dilation.
The smaller hull is therefore contained in the old one.
The separated subgroup condition is inherited by restricting the same integer characters, identifying the ordered jump quotient with its image before any real rescaling.
The same proofs as there apply to the equivariant approximation and finite extensions.
The condition on the hull of \(\pi(J_*)\) is imposed only at the actual countable comparisons using that variant.

### A free group in the normalizer

Let \(D_*=\mathbb Z[1/2]\), \(F_2\) a free group on \(x,y\), and
\[
               B=(D_*\rtimes_2\mathbb Z)\times F_2 .
\]
Order first by the exponent of doubling, then by a Magnus order of \(F_2\), then by the real coordinate in \(D_*\).
This gives a bi-order since doubling preserves the order of the last coordinate.
Use the [Magnus expansion as in C568](Yin_C_A0568_v1.md#scope-of-the-action-hypothesis), sending \(x,y\) to \(1+X,1+Y\) and comparing the coefficients by degree and then lexicographically.
In each jump of \(F_2\) the first nonzero coefficient after subtracting one gives a cyclic quotient.
Indeed it is additive at its fixed position on series vanishing in all earlier positive positions, and positive elements with this same position bound one another by powers.
A later first nonzero position gives an infinitesimal relative to that jump.
There are infinitely many strictly decreasing convex subgroups.
Starting with \(y\) and repeatedly taking the commutator with \(x\) gives successive lowest positive homogeneous parts \(Y,[X,Y],[X,[X,Y]],\ldots\), with the ring commutator \(UV-VU\) and group commutator \(aba^{-1}b^{-1}\).
This follows by expanding \((ab-ba)a^{-1}b^{-1}\) for the group commutator minus one.
The degree \(i+1\) expression contains \(X^iY\) with coefficient one, so each new element gives a strictly smaller jump.

Only the bottom jump \(1<D_*\) can require the new condition.
There \(J_0=W_0=D_*\times F_2\), and every finitely generated subgroup of this group has finitely generated projection to \(D_*\).
The image of its intersection with \(D_*\) is thus cyclic, giving (1).
The right group \(J_0/H_0=F_2\) itself fails the local chain condition of C623 v2.
In contrast, (2) holds here for every torsion-free abelian kernel and every action and twisting of the extension with this quotient.

As a specific action take \(C=\mathbb Z\le D_*\), \(K=\mathbb Z^{(B/C)}\) with its left permutation action and \(G=K\rtimes B\).
There is no nonzero integer character of \(D_*\) by divisibility by all powers of two.
The class of the linear polynomial \(1-2t_1\) for translation by one at the bottom jump has positive logarithmic weight \(\log 2\).
It is fixed by the copy of \(F_2\), since that copy commutes with the translation and preserves \(E\).
Consequently \(J_*/H=F_2\) for this class, by the [one-dimensional calculation in C623 v2](Yin_C_A0623_v2.md#an-example-with-an-infinite-decreasing-chain-in-every-order).
The generator \(e_C\) has period \(2^i\) under \(t_{2^{-i}}\).
As in [C572](Yin_C_A0572_v1.md#summation-and-the-example), a common period multiple in any equivariant quotient satisfying the period alternative forces \(t_{1/2}\) to fix the image of \(e_C\).
This quotient cannot separate \(e_C\) and \(e_{t_{1/2}C}\).
The example distinguishes the hypotheses for the given order, without excluding different orders or methods for this particular group.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-stages)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T15:49 |
| status | open |
| reason | Keeping the original degrees through the site projection confines each finite power to a finitely generated subgroup of the convex hull. Matching the weights before choosing the direction enables a separate cyclic stage for each power. The proof awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Alternative (1), both inequalities (2), subgroup, quotient and finite extension provisions and the more precise stabilizer variant. |
| argument | [Argument](#argument) | Whole proof including (3)–(7), the discrete calculation, fixed exceptional orbits and comparisons, the direction depending on the power and the free group example. |
| dependency | [C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) | Actual rings in the crossed series, rational presentations and residue ranks. |
| dependency | [C568](Yin_C_A0568_v1.md#division-rings-along-a-jump-of-the-quotient) | Divisors, real weights, choice of rational directions, jump summation, restriction, approximation and finite extensions. |
| dependency | [C572](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup) | Restriction weights and finite stabilizers through (9), site systems and the equality in the derivation of (12) there. |
| dependency | [C551](Yin_C_A0551_v1.md#summing-the-integer-inequalities) | Matching the transported classes at a single finite lattice, and the final signed divisor sum. |
| dependency | [C525](Yin_C_A0525_v1.md#the-relative-index-of-a-full-matrix) | Finite orbits of jumps met by positive letters, site inverses and elimination. |
| dependency | [C571](Yin_C_A0571_v1.md#length-on-torsion-modules-over-the-coefficient-domain) | Freeness and the rank of finitely generated submodules over the right coefficient ring. |
| dependency | [C620](Yin_C_A0620_v1.md#statement) | Finite-rank differences, the Schur systems and the fixed-denominator identity, used before the positivity inference. |
| dependency | [C621 v2](Yin_C_A0621_v2.md#series-operations) | Orbit constant matrix calculation (4) in the crossed series with the condition on units. |
| dependency | [C622](Yin_C_A0622_v1.md#paths-between-two-classes) | Finite strict itineraries, [exceptional orbit elimination](Yin_C_A0622_v1.md#elimination-at-the-exceptional-orbits) and the maps used in the full matrix test, with support before grouping justified here. |
| dependency | [C623 v2](Yin_C_A0623_v2.md#passage-to-the-regular-logarithm) | The other jump conditions and the scalar skew Laurent class in the example. |
| support | [C517](Yin_C_A0517_v1.md#reduction-of-coefficients) | Discrete leading column argument adapted here to a right principal coefficient domain. |
| support | [C549](Yin_C_A0549_v1.md#use-in-ordered-series) | Earlier series comparison via torsion modules. |
| support | [C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) | Magnus expansion with the source attribution there, as used in the example in C568. |

### Decision reviewed-cyclic-stages

| Field | Value |
| --- | --- |
| date | 2026-12-14T15:59 |
| status | proved |
| reason | A common lattice fixes both comparison costs and every exceptional orbit before the choice of direction. Each finite power uses degrees in a finitely generated subgroup of the convex hull. One can choose the direction for that power to put its coefficients at a discrete cyclic stage. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Alternative (1), both inequalities (2), subgroup, quotient and finite extension provisions and the more precise stabilizer variant. |
| argument | [Argument](#argument) | Whole proof including (3)–(7), the discrete calculation, fixed exceptional orbits and comparisons, the direction depending on the power and the free group example. |
| dependency | [C567](Yin_C_A0567_v1.md#series-ranks-and-positive-letters) | Actual rings in the crossed series, rational presentations and residue ranks. |
| dependency | [C568](Yin_C_A0568_v1.md#division-rings-along-a-jump-of-the-quotient) | Divisors, real weights, choice of rational directions, jump summation, restriction, approximation and finite extensions. |
| dependency | [C572](Yin_C_A0572_v1.md#multiplicities-measured-at-a-fixed-cyclic-subgroup) | Restriction weights and finite stabilizers through (9), site systems and the equality in the derivation of (12) there. |
| dependency | [C551](Yin_C_A0551_v1.md#summing-the-integer-inequalities) | Matching the transported classes at a single finite lattice, and the final signed divisor sum. |
| dependency | [C525](Yin_C_A0525_v1.md#the-relative-index-of-a-full-matrix) | Finite orbits of jumps met by positive letters, site inverses and elimination. |
| dependency | [C571](Yin_C_A0571_v1.md#length-on-torsion-modules-over-the-coefficient-domain) | Freeness and the rank of finitely generated submodules over the right coefficient ring. |
| dependency | [C620](Yin_C_A0620_v1.md#statement) | Finite-rank differences, the Schur systems and the fixed-denominator identity, used before the positivity inference. |
| dependency | [C621 v2](Yin_C_A0621_v2.md#series-operations) | Orbit constant matrix calculation (4) in the crossed series with the condition on units. |
| dependency | [C622](Yin_C_A0622_v1.md#paths-between-two-classes) | Finite strict itineraries, [exceptional orbit elimination](Yin_C_A0622_v1.md#elimination-at-the-exceptional-orbits) and the maps used in the full matrix test, with support before grouping justified here. |
| dependency | [C623 v2](Yin_C_A0623_v2.md#passage-to-the-regular-logarithm) | The other jump conditions and the scalar skew Laurent class in the example. |
| support | [C517](Yin_C_A0517_v1.md#reduction-of-coefficients) | Discrete leading column argument adapted here to a right principal coefficient domain. |
| support | [C549](Yin_C_A0549_v1.md#use-in-ordered-series) | Earlier series comparison via torsion modules. |
| support | [C393](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) | Magnus expansion with the source attribution there, as used in the example in C568. |
| review | [Independent finding R575](../audits/reviews/Yin_R_A0575_v1.md#finding) | The full proof of (1)–(7), including the smaller convex hull in the countable case, the support calculation on the original group, the choice of direction, the provisions on subgroups, quotients and finite extensions, and the example. |
