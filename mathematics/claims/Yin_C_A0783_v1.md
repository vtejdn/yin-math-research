---
author: Yin
---

# Scalar extension from a finite denominator over an algebraically closed field

On 16 December 2026 UTC I considered the coefficient question in [S24](../strategies/Yin_S_A0024.md#route) and the closure question in [S13](../strategies/Yin_S_A0013.md#route).
The [comparison by central scalars in C778](Yin_C_A0778_v1.md#statement) uses a finite denominator over the complex numbers to make a finite collection of translates span a block.
Here we assume a finite denominator only over the smaller field.
If the scalar comparison is faithful but the translates do not suffice, one finite set of extra coefficients gives infinitely many orthogonal projections whose central supports have a common nonzero part.

## Statement

Use the left regular representation of a discrete group \(G\), the group von Neumann algebra \(M\), its affiliated algebra \(U\), the group trace \(\tau\) and the sum \(\operatorname{tr}\) of this trace on matrix diagonals.
Use \(\operatorname{rk}\) for the trace of the range projection and \(z(p)\) for the least central projection of \(M\) above a projection \(p\in M\).
For a conjugation-stable subfield \(F\subseteq\mathbb C\) write \(D_F,R_F\) for the division and \(*\)-regular closures of \(FG\) in \(U\).
Use \(d_F\) for the denominator of the additive group of matrix ranks on \(FG\), meaning \(d_F=d\) if the group is \(d^{-1}\mathbb Z\), and \(d_F=\infty\) otherwise.

Let \(k\) be algebraically closed and stable under conjugation, for instance \(\overline{\mathbb Q}\).
Assume \(d_k<\infty\).
Write
\[
          R_k=\prod_f S_f,\qquad S_f=fR_k=M_{n_f}(L_f),\qquad
                         F_f=Z(S_f),                               \tag{1}
\]
where \(f\) runs over the block identities and \(L_f\) are division rings.
The \(f\) are central projections of \(M\).
Consider the following condition on each field \(F_f\).

* For any list \(u_1,\ldots,u_m\in F_f\) linearly independent over \(k\) and any nonzero coefficient vector \(a\in\mathbb C^m\),
  \[
                   \sum_i a_i u_i \text{ is a unit in }fU.          \tag{2}
  \]
  The identity here is \(f\).

For \(a\in\mathbb C^m\), let \(V_a\) be the common zero set of all polynomials over \(k\) vanishing at \(a\).
The following four conditions are equivalent.

1. Every rectangular polynomial matrix \(X\) over \(kG\) in any number of commuting variables satisfies
   \[
           \operatorname{rk}X(a)=
              \max_{b\in V_a\cap k^m}\operatorname{rk}X(b)
                       \quad\text{for every }a\in\mathbb C^m.       \tag{3}
   \]
2. Condition (2) holds and the nilpotence indices of scalar elements of \(R_{\mathbb C}\) are bounded.
3. Condition (2) holds and there is no finitely generated conjugation-stable extension \(E/k\) in \(\mathbb C\) for which \(R_E\) contains pairwise orthogonal projections \(p_j\), \(j\ge1\), with
   \[
                       \bigwedge_{j\ge1} z(p_j)\ne0.                 \tag{4}
   \]
4. On each block the actual map \(S_f\otimes_k\mathbb C\to fU\) identifies the tensor product with a subring and extends by fractions to
   \[
              fR_{\mathbb C}
                =M_{n_f}\big(\operatorname{Frac}(L_f\otimes_k\mathbb C)\big).
                                                                       \tag{5}
   \]
   Here the fractions are left and right Ore fractions in a domain.

When these conditions hold, the rank vectors on the blocks are the same for complex group-ring matrices as for matrices over \(kG\) of the same size.
In particular
\[
                 d_{\mathbb C}=d_k,\qquad
               D_{\mathbb C}=R_{\mathbb C}
                       \quad\Longleftrightarrow\quad D_k=R_k.       \tag{6}
\]
The resulting lattice transfer applies to [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0004](../tasks/Yin_T_A0004_v1.md#contract) and [A0005](../tasks/Yin_T_A0005_v1.md#contract) on this group.
The second equivalence concerns [A0003](../tasks/Yin_T_A0003_v3.md#contract).

There are two useful ways to locate (2).

* If \(G\) is torsion-free and every \(F_f\) is algebraic over the image of \(\operatorname{Frac}(k\Delta)^G\), where \(\Delta\) is the subgroup of elements with finite conjugacy class, (2) holds.
  If every nonidentity conjugacy class is infinite, (2) simply says \(R_k\cap\mathbb C=k\).
* If (2) fails for a list of length \(m\), then at least one of the following occurs.
  There is a central projection different from zero and one in \(R_{\mathbb C}(G)\) or in \(R_k(G^j)\) for some \(1\le j<m\), or \(R_k(G^j)\cap\mathbb C\) contains a scalar transcendental over \(k\) for some \(1\le j<m\).
  For torsion-free \(G\), the projection alternative yields an injective integral Gram matrix of logarithm \(-\infty\) on a finitely generated torsion-free group by [C694](Yin_C_A0694_v1.md#statement).
  Here and in (1) the word central for a projection of a regular closure also gives centrality in the corresponding group von Neumann algebra.

No bounded nilpotence hypothesis is asserted for arbitrary groups.
In particular the criterion does not prove the rank lattice by knowing the algebraic coefficient case alone.

## Argument

### Traces and scalar specializations

The [calculation of C399 v4 (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) applies with the input ring \(kG\), and identifies the matrix rank group of \(R_k\) with that of \(kG\).
Finite trace length gives (1).
As in [C778](Yin_C_A0778_v1.md#the-two-regular-closures), elements of \(F_f\) are central affiliated operators on \(f\).

We use the elementary form of the [Nullstellensatz](https://stacks.math.columbia.edu/tag/00FV).
Given a finitely generated \(k\)-subalgebra of \(\mathbb C\), a homomorphism to \(k\) fixing \(k\) can be chosen to keep a given finite list of nonzero elements nonzero.
Adjoin their inverses and take a maximal ideal.
To recall why the residue field is \(k\), take a transcendence basis from the finitely many algebra generators of that field.
After inverting one nonzero polynomial in these basis elements, the remaining generators are integral over the resulting localized polynomial ring by clearing the denominators of monic equations.
The field is integral over that ring, forcing the ring itself to be a field by the monic equation for the inverse of each nonzero element.
With any variables left, a linear polynomial in the first variable not dividing the inverted polynomial is a nonunit.
There are no variables left, and \(k\) is algebraically closed.

This proves that \(B=L_f\otimes_k\mathbb C\) is a domain.
For any two nonzero elements retain one nonzero complex coefficient of each in expressions on a \(k\)-basis of \(L_f\).
Specialize their finitely generated coefficient algebra to \(k\), keeping both coefficients nonzero.
A zero product would specialize to a zero product of nonzero elements of \(L_f\).
The same argument applies to \(F_f\otimes_k\mathbb C\).

We give the common multiple argument for \(B\).
For two nonzero elements \(p,q\), let \(W_h\) be the left \(L_f\)-span of the monomials of degree at most \(h\) in their finitely many complex coefficients.
The coefficients commute with \(L_f\), so the same monomials can be used on the right.
The left dimensions grow at most polynomially in \(h\), starting at one, so some \(h\) satisfies \(2\dim W_h>\dim W_{h+1}\).
The map \((u,v)\mapsto up-vq\) from \(W_h^2\) into \(W_{h+1}\) is left linear and has nonzero kernel.
Both components are nonzero since \(B\) is a domain.
The right version follows by using right dimensions.
These are the two Ore conditions, giving the fraction division ring as in [C96](Yin_C_A0096_v1.md#finite-coefficient-extensions-inside-the-affiliated-algebra).
In particular common denominators can be taken for any finite list.

### From maximal ranks to the two obstructions

Assume (3).
Each complex group-ring matrix is a specialization of a polynomial matrix at the tuple of its coefficients, so each rank occurs already over \(kG\).
Thus \(d_{\mathbb C}=d_k\).
The decomposition as in (1) over \(\mathbb C\) bounds the index of any scalar nilpotent by the maximum matrix size of the blocks.

Suppose that (2) fails.
Encode the graphs \(v_i=u_i w\) on affiliated columns by finite systems over \(kG\) with auxiliary variables, as in [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
For every \(w\) a solution exists and the \(v_i\) are unique.
Adjoin the equation \(\sum X_i v_i=0\).
The projection of the solution module to \(w\) is exactly the kernel of \(\sum X_i u_i\).
The ambiguity over \(w=0\) has fixed dimension independent of the parameters, since then all \(v_i=0\).
Hence the rank of the entire equation matrix differs from the rank of \(\sum X_i u_i\) by a constant.
At the chosen \(a\) the latter rank is strictly below \(\tau(f)\).
Some point of \(V_a\cap k^m\) has at least one nonzero coordinate by the specialization argument.
At such a point the element is nonzero in \(F_f\), giving rank \(\tau(f)\), contrary to (3).
This proves \(1\Rightarrow2\).

By [C409 (1)–(3)](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) for \(H=G\), a finite family of orthogonal projections of \(R_{\mathbb C}\) with mutually overlapping central supports in the sense of a common nonzero part has cardinality bounded by the scalar nilpotence index.
Applying this to all finite initial segments in (4) proves \(2\Rightarrow3\).

### Translates on a central part

Now assume condition 3.
Fix \(f\), let \(F=F_f,\ S=S_f,\ n=n_f\), and use \(B=L_f\otimes_k\mathbb C\).
For every nonzero central projection \(z\le f\) of \(M\), multiplication on that cut is injective on the abstract ring
\[
                      S\otimes_k\mathbb C=M_n(B).
\]
Indeed by (2) every nonzero element of \(F\otimes_k\mathbb C\) is invertible on \(z\).
Its fraction field \(K\) is then represented centrally in \(zU\).
The unital map \(S\otimes_F K\to zU\) is injective by the [minimal length argument in C778 (4)](Yin_C_A0778_v1.md#central-variables-and-common-denominators).
The displayed ring is a subring by extending a basis of \(S\) over \(F\).

For \(0\ne v\in B\), consider \(P=vI_n\) in this matrix notation, on \(f\).
Suppose its kernel projection \(p\le f\) is nonzero.
Then \(p\in R_E\) for a conjugation-stable field \(E\) obtained by adjoining just the finitely many complex coefficients of \(v\) and their conjugates to \(k\).
For each finite \(A\subseteq G\) put
\[
                   q_A=\bigvee_{g\in A} g p g^{-1}\in R_E ,
                \qquad z_0=z(p)=\bigvee_{g\in G}g p g^{-1}.
\]
The last join is central by invariance, hence is the stated central support.
For every finite \(A\), the remaining projection \(z_0-q_A\) has central support \(z_0\).
Otherwise there is a nonzero central \(z\le z_0\) with \(z q_A=z\).
In \(M_n(\operatorname{Frac}(B))\) take a common nonzero left denominator \(w\in B\) for the entries of all \((fg)P^{-1}\) with \(g\in A\).
Then
\[
                  (w I_n)(fg)=C_g P,\qquad C_g\in M_n(B).
\]
The actual \(w I_n\) kills \(g p\) for all \(g\in A\), hence kills \(q_A\), which makes it zero on \(z\).
This contradicts injectivity there.
Only the equations after clearing denominators were evaluated in \(U\).

Starting with \(A_0=\varnothing\), choose finite sets \(A_j\supseteq A_{j-1}\) so that
\[
           \tau\big(z_0-z(q_{A_j}-q_{A_{j-1}})\big)
                                   < 2^{-j-1}\tau(z_0).
\]
For a fixed preceding set the increasing differences have supremum \(z_0-q_{A_{j-1}}\), so the supremum of their central supports is \(z_0\).
Normality of the trace gives the choice, also for uncountable groups.
The differences are orthogonal projections of \(R_E\), and by subadditivity the meet of their central supports has trace at least \(\tau(z_0)/2\).
This contradicts condition 3.
We conclude that all the \(v I_n\) above are affiliated units on \(f\).

They are therefore units of \(fR_{\mathbb C}\), by relative inversion.
The resulting embedded ring \(M_n(\operatorname{Frac}(B))\) is closed under the involution.
Indeed the original tensor image is \(*\)-closed, and the adjoint of each inverted diagonal is invertible in the affiliated algebra.
It is then invertible already in the embedded simple Artinian ring, since a singular matrix over a division ring has a nonzero annihilator.
This \(*\)-closed regular ring is closed under relative inversion as in the [regular closure convention](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
Explicitly, choose an idempotent \(b\) generating the kernel right ideal for a scalar \(X\).
Then \(b^*b+(1-b)^*(1-b)\) is a unit in the ring, since its affiliated kernel is zero.
The projection onto the image of \(b\) is
\[
                   b\big(b^*b+(1-b)^*(1-b)\big)^{-1}b^* .
\]
Indeed with \(T=b^*b+(1-b)^*(1-b)\) we have \(Tb=b^*b\), so the selfadjoint expression fixes \(b\) and has range in its image.
The algebraic diagonalization giving the kernel idempotent also gives the same kernel on extending coefficients to \(fU\), by the same invertible row and column changes or a split generalized inverse.
Adding the kernel projection to \(X^*X\) now recovers \(X^\dagger\) by inversion and multiplication by \(X^*\).
Taking the finite product over \(f\) gives a regular \(*\)-subring containing \(\mathbb CG\), so minimality proves (5).

### Specializing a full minor

Assume (5).
Fix \(a,X\) as in (3).
On each block use the displayed matrix units in (1), so the matrix becomes a rectangular array over \(B=L_f\otimes_k\mathbb C\).
The rank normalized to be one on \(f\) is the rank over \(\operatorname{Frac}(B)\) divided by \(n_f\), by equivalence of the diagonal idempotents as in [C778](Yin_C_A0778_v1.md#central-variables-and-common-denominators).

At any \(b\in V_a\cap k^m\) this rank cannot increase.
Indeed suppose a square submatrix invertible over \(L_f\) at \(b\) has a nonzero kernel column over the fraction ring at \(a\).
Clear the common right denominator.
Write the resulting nonzero column over \(B\) as a complex linear combination of vectors over \(L_f\).
On their finite \(k\)-span, multiplication by the polynomial submatrix has output in a fixed finite \(k\)-space after scalar extension, using products by its coefficient matrices.
Thus a matrix over \(k[X_1,\ldots,X_m]\) has a nonzero kernel there at \(a\) but full column rank at \(b\).
A maximal column minor contradicts the definition of \(V_a\).

To attain the rank on each block, select at \(a\) an invertible square submatrix \(Y\) of size equal to the division-ring rank, skipping zero ranks.
Clear a common right denominator in its inverse to obtain
\[
                        Y Z=v I,\qquad Z\text{ over }B,\quad
                                      0\ne v\in B .
\]
Specialize simultaneously the algebra generated by \(a\) and all scalar coefficients in these finitely many equations to \(k\), keeping one nonzero coefficient of each \(v\) nonzero in a \(k\)-basis expansion.
The equations survive, and each specialized \(v\) is a unit in its \(L_f\).
The chosen tuple belongs to \(V_a\) and realizes the original rank on every block at once.
This gives (3) and equality of rank vectors.

To see the last equivalence in (6), the [strict minimum criterion of C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) works over \(k\) as well.
Indeed the compression proof there only requires trace \(L^2\) approximation of a partial isometry by group polynomials, and \(k\) contains the dense field \(\overline{\mathbb Q}\).
The remaining construction from strict minima uses integral amplification, group polynomial multipliers, adjoints and actual matrix inverses in the division closure.
For the converse each block projection in the division closure gives the strict minimum for its complement by Schur realization, with the same shift in rank on all blocks.
Thus equality of the two sets of rank vectors gives the same test on both rings.

### Central failures

Suppose first \(G\) is torsion-free.
Write \(F_0=\operatorname{Frac}(k\Delta)^G\).
The argument of [C778 on finite conjugacy classes](Yin_C_A0778_v1.md#smaller-fields-and-finite-conjugacy-classes) embeds \(F_0\) in each \(F_f\).
Moreover all nonzero elements of the abstract \(F_0\otimes_k\mathbb C\) are units on every nonzero central cut.
Indeed after clearing a common denominator in \(k\Delta\), linear independence of a finite list of numerators in \(k\Delta\) persists over \(\mathbb C\) by an ordinary nonzero minor of the coefficient matrix.
A nonzero Laurent polynomial on a finitely generated subgroup of \(\Delta\) is an affiliated unit.
If \(F_f/F_0\) is algebraic, localize the domain \(F_f\otimes_k\mathbb C\) at the nonzero elements of \(F_0\otimes_k\mathbb C\).
It becomes a domain algebraic over a field and hence a field.
Its unital evaluation in \(fU\) proves (2).
When \(M\) is a factor the sole block center is \(R_k\cap\mathbb C\).
Each scalar in that field outside \(k\) gives a dependence over \(\mathbb C\) of the two elements consisting of it and one, proving the criterion in that case.

Finally suppose (2) fails.
If \(f\ne1\), it already gives the required central projection.
If the offending sum is nonzero but not an affiliated unit, its kernel projection is central, nonzero and proper in \(R_{\mathbb C}\).
Otherwise choose a minimal complex dependence in the list, say
\[
                 u_{j+1}=\sum_{i=1}^j c_i u_i,\qquad j<m.
\]
At least one \(c_i\notin k\).
In \(R_k(G^j)\) form the central determinant of the \(j\)-by-\(j\) matrix with row \(b\) the \(b\)-th coordinate copies of \(u_1,\ldots,u_j\).
It is nonzero by the [affiliated alternation of C96](Yin_C_A0096_v1.md#alternation-in-actual-affiliated-rings), which uses complex independence for this nonvanishing alone.
If it is not a unit, its kernel projection has the stated properties.
If it is a unit, Cramer's rule at the central determinant puts every \(c_i\) in \(R_k(G^j)\).
Indeed replacing a column by the copies of \(u_{j+1}\) gives \(c_i\) times that determinant.
Since \(k\) is algebraically closed, the scalar outside it is transcendental.

For a nontrivial central projection on a torsion-free group or power, some nonidentity group element has a nonzero Fourier coefficient there.
It has infinite order and commutes with the projection.
This verifies precisely [C694 (1)](Yin_C_A0694_v1.md#statement) and gives the asserted determinant consequence.

## Current assessment

[Selected decision](#decision-reviewed-scalar-extension)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T12:55 |
| status | open |
| reason | The proposed obstruction on a common central support and the fixed-group coefficient test await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the four conditions, (6), the two center tests and the alternatives at a failed central comparison. |
| argument | [Specializations](#traces-and-scalar-specializations) | Trace group, elementary field specialization, domain and Ore conditions. |
| argument | [Obstructions](#from-maximal-ranks-to-the-two-obstructions) | Finite systems for a scalar relation and bounded nilpotence. |
| argument | [Translates](#translates-on-a-central-part) | Clearing fractions on arbitrary central cuts, construction of (4) in one coefficient field and regularity. |
| argument | [Full minor](#specializing-a-full-minor) | Rank comparison on every block, simultaneous specialization and closure equivalence. |
| argument | [Central failures](#central-failures) | The abelian finite-conjugacy subgroup, scalar relations on powers and the torsion-free logarithmic consequence. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | The cut form of the finite-system calculation, affiliated modules and finite trace length over the smaller field. |
| dependency | [C778](Yin_C_A0778_v1.md#decision-reviewed-central-comparison) | Central tensor simplicity, normalization and the invariant subfield argument, each used at its algebraic scope. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Ore fraction operations and the nonvanishing part of the spatial tensor alternation. |
| dependency | [C409](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Finite common overlap implies the lower bound on scalar nilpotence index. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Block criterion and its polynomial compression, with the density check for the smaller field. |
| dependency | [C694](Yin_C_A0694_v1.md#statement) | Cyclic Fourier coefficient criterion for divergence of a single integral Gram matrix. |
| support | [Regular closures](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses in a regular subring closed under the involution. |

### Decision reviewed-scalar-extension

| Field | Value |
| --- | --- |
| date | 2026-12-16T13:07 |
| status | proved |
| reason | The block comparison needs a finite denominator only on the smaller field. A nonunit in the actual tensor ring either violates the central test or produces arbitrarily many orthogonal projections with a common part of their central supports over one finitely generated coefficient extension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equivalence of the four conditions, (6), the two center tests and the alternatives at a failed central comparison. |
| argument | [Specializations](#traces-and-scalar-specializations) | Trace group, elementary field specialization, domain and Ore conditions. |
| argument | [Obstructions](#from-maximal-ranks-to-the-two-obstructions) | Finite systems for a scalar relation and bounded nilpotence. |
| argument | [Translates](#translates-on-a-central-part) | Clearing fractions on arbitrary central cuts, construction of (4) in one coefficient field and regularity. |
| argument | [Full minor](#specializing-a-full-minor) | Rank comparison on every block, simultaneous specialization and closure equivalence. |
| argument | [Central failures](#central-failures) | The abelian finite-conjugacy subgroup, scalar relations on powers and the torsion-free logarithmic consequence. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | The cut form of the finite-system calculation, affiliated modules and finite trace length over the smaller field. |
| dependency | [C778](Yin_C_A0778_v1.md#decision-reviewed-central-comparison) | Central tensor simplicity, normalization and the invariant subfield argument, each used at its algebraic scope. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Ore fraction operations and the nonvanishing part of the spatial tensor alternation. |
| dependency | [C409](Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index) | Finite common overlap implies the lower bound on scalar nilpotence index. |
| dependency | [C412](Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Block criterion and its polynomial compression, with the density check for the smaller field. |
| dependency | [C694](Yin_C_A0694_v1.md#statement) | Cyclic Fourier coefficient criterion for divergence of a single integral Gram matrix. |
| support | [Regular closures](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Relative inverses in a regular subring closed under the involution. |
| review | [R735](../audits/reviews/Yin_R_A0735_v1.md#finding) | Independent review of the specialization maximum, common central support, Ore fractions, closure comparison, localization of the central obstruction and divergence implication. |
