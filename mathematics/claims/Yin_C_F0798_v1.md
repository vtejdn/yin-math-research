---
author: Yin
---

# Completing a rectangular graph without changing any of its outputs

<a id="statement"></a>
## Reduction of nested Moore–Penrose expressions to one affine denominator injective at the free tuple

For [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) let \(F\) be a fixed rectangular expression in the selfadjoint letters, complex matrix constants, sums, products, adjoints and Moore–Penrose inverses of any fixed nesting depth.
Inverse nodes can have rectangular inputs and nonzero kernels both at finite tuples and at the free standard semicirculars.
Use the affiliated Moore–Penrose inverse on the free side, zero off the singular support.
There is one affine square pencil \(Q\) in the original letters and a fixed number of further selfadjoint letters, and there are affine rectangular \(B,C\), with the following properties.

1. With \(s,g\) a free standard semicircular family at all the letters, \(Q(s,g)\) is injective and
   \[
                         F(s)=-C(s,g)Q(s,g)^{-1}B(s,g).                \tag{1}
   \]
2. At every sufficiently large size and **every fixed Hermitian tuple** \(X\) of that size, take the auxiliary letters \(G\) independently of \(X\) as [specified below](#auxiliary).
   Then with probability one in \(G\),
   \[
                         F(X)=-C(X,G)Q(X,G)^\dagger B(X,G).            \tag{2}
   \]
   The auxiliary letters have zero diagonal and bounded raw components, each letter real symmetric or purely imaginary Hermitian.
   One can also choose independent complex auxiliary laws with two real directions as [described below](#complex).
   The same assertions hold for any distribution of \(X\) independent of \(G\), with simultaneous equality through all sufficiently large sizes under arbitrary coupling.
   The probability-one assertion at fixed size for fixed \(X\) need not use one set of good \(G\)'s for every \(X\).
3. There is a rectangular affine graph pencil \(A\) of free rank \(r\) in unnormalized channel units such that, in (2), almost surely
   \[
                    \dim\ker Q(X,G)=rn-\operatorname{rank}A(X).
                                                                     \tag{3}
   \]
   In particular the right side is always nonnegative and **no** equality between the actual and free ranks of \(A\) is required in (2).
4. For a square output the additional letters may be confined to [strict constant diagonal blocks](#flags) of the denominator and the shifted numerator.
   Their coefficient matrices then satisfy the stated joint rank identities, including in the two orientations.

The construction uses [the finite graph equations](Yin_C_F0619_v1.md#argument) and keeps the whole output even at rank drops of that system.
The completion by independent zero-diagonal letters and its transversality proof were developed for Yin on 2026-12-27.

<a id="argument"></a>
<a id="graph"></a>
## The finite and affiliated graph

Use \(A\) of size \(a\)-by-\(b\), a constant matrix \(B_0\) and a constant output selector \(C_0\) from the graph equations.
They take the form
\[
                         A u=B_0 v,\qquad y=C_0u.                     \tag{4}
\]
For each input there is a solution, and every solution gives \(y=Fv\).
We recall the argument to include the free evaluations.
Give the input its own copy variable by an identity equation so that the right side is constant in the letters.
Use one variable for each output, joining systems for sums and for products by their output and input variables.
Push adjoints to the leaves using \((H^\dagger)^*=(H^*)^\dagger\).
For \(H^\dagger v\) impose
\[
                        Hw=v-r_0,\qquad H^*r_0=0,\qquad H^*b_0=w.
\]
Use independent internal variables in the three child systems.
This keeps the combined system affine.
Over the [division ring in the affiliated algebra](Yin_C_F0477_v1.md#proof) these same equations have solution
\(w=H^\dagger v,\ r_0=(I-HH^\dagger)v,\ b_0=(H^\dagger)^* w\)
by the Penrose equations.
Conversely \(H^\dagger r_0=0\), since \(HH^\dagger=(H^\dagger)^* H^*\), and \(H^\dagger H w=w\), since \(H^\dagger H H^*=H^*\).
Applying \(H^\dagger\) proves uniqueness of \(w\).
This works also on the finite matrices, including at a zero child.
Thus (4) has the claimed interpretation in both models.
One can add an identity equation with a new zero variable if a trivial system has no internal variable.

Write \(r\) for the free rank of \(A\) with the unnormalized matrix trace on channels.
It is an integer by the same division ring argument.
For every Hermitian tuple \(X\) of size \(n\),
\[
                             \operatorname{rank}A(X)\le rn .           \tag{5}
\]
Here is a proof using the rank identity and the affine comparison.
Apply [the finite list rank identity with a nullity error](Yin_C_F0477_v1.md#statement) to the expression \(A\).
Every square affine pencil of that finite list is injective at the free tuple.
It has no shrunk subspace by [the dimension estimate](Yin_C_F0385_v15.md#blocks).
Thus at all sufficiently large even sizes there exist Hermitian tuples where **all** the listed pencils are invertible, by [the even-size determinant limit](Yin_C_F0385_v15.md#statement) on the same fixed-law sample and a finite union.
Their product determinant is a nonzero polynomial in the real Hermitian coordinates at that size.
Its nonvanishing locus is dense.
On this locus \(A\) has rank exactly \(rn\) at size \(n\) by the rank identity.
Hence it has rank at most \(rn\) everywhere at such sizes by continuity of the minors.
For an arbitrary smaller or odd size take enough identical direct summands to reach one of those even sizes.
The rank and the dimension multiply by the same positive integer, proving (5).
This proof also gives finite tuples with equality in (5) at arbitrarily large sizes.

<a id="subspaces"></a>
## Two extremal subspaces of the graph equations

We can arrange that all auxiliary noise coefficients occur exclusively in specified strict diagonal blocks, both for \(Q\) and for the pencil computing the output.
We give details since arbitrary auxiliary columns in the completion would not give this assertion.

For a rectangular affine \(A=\sum_{j\ge0} A_j x_j\), \(x_0=1\), put
\[
       \mathcal A(S)=\sum_{j\ge0} A_j S,\qquad
       \delta=b-r,\qquad \alpha=a-r .
\]
Then
\[
       \max_{S\subset\mathbb C^b}
                 \big(\dim S-\dim\mathcal A(S)\big)=\delta.           \tag{6}
\]
Indeed the upper bound follows by restricting \(A(s)\) to the columns in \(S\), using rank over the division ring.
For \(\delta=0\) take the zero space.
For \(\alpha=0\) the whole input attains the upper bound since the image span has dimension at least \(r=a\).
If both are positive, form the square pencil
\[
                    \begin{pmatrix}A&U'\\ V'&0\end{pmatrix}
\]
with \(\alpha-1\) additional columns and \(\delta-1\) additional rows, using a distinct new selfadjoint letter at every entry of \(U',V'\).
Its rank over the enlarged division ring is at most \(r+\alpha-1+\delta-1=a+b-r-2\), less than its order by one.
The old elimination still gives rank \(r\) on the original corner.
By [the affine criterion](Yin_C_F0385_v15.md#statement) there is a shrunk subspace of its input.
It must lie in the original \(\mathbb C^b\).
In fact if a vector has a nonzero component in the extra columns, the corresponding image span contains all \(a\) original output coordinates.
If any vector also has nonzero original component, the image span contains all the additional rows, precluding shrinkage.
Otherwise the input space under consideration has dimension at most \(\alpha-1\le a\).
Thus the shrunk subspace is an original nonzero \(S\), with image span of dimension \(\dim\mathcal A(S)+\delta-1\).
This gives (6) by integrality.
The same proof applies to every constant restriction and to the adjoint pencil.

For comparison, [Garg, Gurvits, Oliveira and Wigderson, Section 1.3, Theorem 1.17, p. 232](../literature/pdf/GGOW20.pdf#page=10) state the square linear-form characterization and attribute the decomposability characterization to Fortin and Reutenauer.
For a square of order \(b\), a zero block of size \(i\)-by-\(j\) in suitable bases means that a \(j\)-dimensional input has image span of dimension at most \(b-i\).
Thus the maximal deficiency is the maximal \(i+j-b\), giving the same formula in that setting.
The proof of (6) above handles the rectangular affine pencil and its affiliated rank directly.

Choose \(S\) of smallest dimension attaining (6) and put \(T=\mathcal A(S)\).
For \(A^*\) use the corresponding minimizing choice \(S'\), with \(T'=\mathcal A^*(S')=\sum_j A_j^* S'\).
Then \(\dim S' -\dim T'=\alpha\).
Every maximizing space of (6) contains \(S\).
Indeed intersections and sums of maximizing spaces are again maximizing by the dimension formula, since the image of the intersection lies in the intersection of the images and the image of a sum is the sum of the images.
Use the minimal dimension on intersection with \(S\).
Now \(\mathcal A((T')^\perp)\subset (S')^\perp\) and
\[
             \dim (T')^\perp-\dim (S')^\perp=\delta .
\]
Consequently \(S\perp T'\) and \(T\perp S'\).

In (4) recall that both \(B_0,C_0\) are constant, since the input has its own variable.
Then
\[
                         C_0 S=0,\qquad I_{S'}^* B_0=0,                \tag{7}
\]
where \(I_{S'}\) includes an orthonormal basis of \(S'\).
Indeed over the division ring the entire right kernel of \(A(s)\) is contained in the extension of \(S\), since the restriction there already has nullity at least \(\dim S-\dim T=\delta\).
The graph property at input zero puts it in the extension of \(\ker C_0\) as well.
These two constant restrictions have intersection the extension of \(S\cap\ker C_0\), by ordinary elimination over the constants.
Applying (6) to \(A\) restricted to that intersection therefore gives a maximizing subspace of deficit \(\delta\) inside it.
Minimality gives \(C_0 S=0\).
For the other assertion use solvability of (4), which gives \(B_0^*\ker A(s)^*=0\) by writing \(B_0=A(s)J_0\) over the division ring, and apply the same proof to \(A^*\).

<a id="auxiliary"></a>
## Auxiliary letters with zero diagonal suffice

Use the affine matrices
\[
           Q=\begin{pmatrix}A&U\\ V&0\end{pmatrix},
      \qquad B=\binom{B_0}{0},\qquad C=-(C_0,\ 0),                   \tag{8}
\]
with \(U\) of channel size \(a\)-by-\(\alpha\) and \(V\) of size \(\delta\)-by-\(b\).
The order of \(Q\) is \(a+b-r\).
Take the empty rows or columns literally when either extra dimension is zero.

Require \(U\) to take values in \(S'\), and \(V\) to vanish on \(S^\perp\).
Thus with constant orthonormal inclusions \(I_{S'},I_S\) take
\[
                        U=I_{S'}U_0,\qquad V=V_0 I_S^* .
\]
In each entry of \(U_0,V_0\) take the sum \(g_1+{\rm i}g_2\) of two fresh letters with these scalar coefficients, using separate letters for different entries.
At finite size let \(G_1\) be real symmetric and \(G_2\) purely imaginary Hermitian.
Both have zero diagonal.
For \(i<k\) put \(G_{1,ik}=\xi_{ik}/\sqrt n,\ G_{2,ik}={\rm i}\eta_{ik}/\sqrt n\) with all raw variables independent and uniform on \([-\sqrt3,\sqrt3]\).
The two ordered real entries of \(G_1+{\rm i}G_2\) are
\((\xi_{ik}-\eta_{ik})/\sqrt n,(\xi_{ik}+\eta_{ik})/\sqrt n\).
Their joint law has a density in the real plane.
Thus the combined law of the matrices \(U_0,V_0\) has a density in all real coordinates with distinct site indices, with the same-site entries zero.
Independence of the two orders within the resulting matrix is unnecessary.
Each individual new Hermitian letter has the required centered variance and independence.

We prove the elementary transversality assertion we need.
For any surjective linear map from \(\mathbb C^{cn}\) onto a space of dimension at least \(s_0 n\), compose on the right with a \(cn\)-by-\(s_0 n\) matrix of the above form, for positive integers \(c,s_0\) and \(n>c\).
The composition has full column rank almost surely.
Indeed choose \(s_0 n\) coordinate vectors with independent images.
At each site at most \(c\) of them were selected.
Match the \(s_0 n\) source columns to these coordinates, forbidding every same-site match.
To see existence, a set of columns at a single site has at least \(s_0 n-c\ge s_0\) allowed targets.
A set meeting at least two sites has all the targets in its union.
These inequalities suffice by [Hall, Theorem 1, p. 27](../literature/pdf/Hal35.pdf#page=2), applied to the sets of allowed targets of the source columns.
For completeness, in a maximum matching, if a source remains unmatched, follow allowed edges from all such sources and follow matched edges back from reached targets.
An unmatched reached target would give an augmenting path.
Otherwise the reached sources strictly outnumber their full set of neighbors, contrary to the inequalities.
Take the resulting coordinate insertion as a real value for the matrix.
At least one full minor of the composition is then a nonzero polynomial in its real coordinates, possibly with complex coefficients.
Its zero set has Lebesgue measure zero by induction on the number of variables and the one-variable root bound.
Hence the assertion follows by absolute continuity, even if the insertion itself is not in the support.

For fixed \(X\) apply this argument first to the quotient of \(S'\otimes\mathbb C^n\) by the projection of \(\operatorname{ran}A(X)\) onto this space, in the chosen coordinates.
This projected range has dimension at most \(n\dim T'\), since the projection of \(A(X)\) is zero on \((T')^\perp\otimes\mathbb C^n\).
The quotient therefore has dimension at least \(\alpha n\).
Thus \(U_0\) is injective modulo the projected range, so \(U\) is injective modulo \(\operatorname{ran}A(X)\).
Next project \(S\otimes\mathbb C^n\) onto its intersection with \(\ker A(X)\), of dimension at least \(\delta n\) since the image of the restriction lies in \(T\otimes\mathbb C^n\).
Apply the argument with \(V_0^*\).
Its allowed coordinates have the same absolute continuity by transposition.
Taking adjoints gives surjectivity of \(V\) on this intersection and hence on \(\ker A(X)\).
Both properties hold almost surely for \(n>\max(a,b)\), with a vacuous assertion for zero additional dimension.

<a id="equality"></a>
## Solving the completed system

Given \(v\), first solve (4) and adjust \(u\) by a member of \(\ker A(X)\) to impose \(V u=0\).
The output does not change, since \(C_0\ker A(X)=0\) by (4) at input zero.
This gives a solution of
\[
                     A u+U t=B_0 v,\qquad V u=0.                     \tag{9}
\]
Conversely every solution has \(U t\in\operatorname{ran}A(X)\), since \(B_0 v\) belongs to that range.
Hence \(t=0\) and that solution gives exactly the original output.
The minimum norm solution in particular proves (2).
For the kernel in (9) the remaining freedom is precisely \(\ker A(X)\cap\ker V\), of dimension
\(bn-\operatorname{rank}A(X)-\delta n\).
This gives (3).
Integration and countable intersection prove the assertions for random \(X\) and across sizes.

Choose a sufficiently large size with a tuple realizing equality in (5).
By (3) the square affine pencil \(Q\) then has an invertible evaluation at Hermitian matrices in the enlarged list of letters.
It therefore has no shrunk subspace, and the [affine determinant criterion](Yin_C_F0385_v15.md#statement) gives injectivity at the free standard semicircular tuple.
In the division ring for that enlarged tuple, \(A(s)\) still has rank \(r\).
Indeed the original elimination and its inverse changes remain valid in the larger ring, since the free law on the original letters is unchanged.
Now \([A(s)\ U(g)]\) is onto by invertibility of \(Q(s,g)\).
Its image modulo the image of \(A(s)\) has dimension \(a-r=\alpha\).
Thus the map given by \(U(g)\) into this quotient is injective over the division ring, since the source has the same dimension.
Every solution of (9) again has \(t=0\), and (4) gives (1).
All calculations in the division ring can be made on right vector spaces by left matrix multiplication.
This proves (1)–(3).

<a id="complex"></a>
## A second choice of entry laws

In the same formula \(g_1+{\rm i}g_2\) one may instead take both auxiliary letters to have independent complex strict upper entries \((\xi+{\rm i}\eta)/\sqrt{2n}\), with independent real variables uniform as above, and zero diagonals.
For two corresponding upper values \(z_1,z_2\) the resulting upper and lower values are \(z_1+{\rm i}z_2,\bar z_1+{\rm i}\bar z_2\).
They form an invertible real-linear transform of the two complex inputs, since conjugating the second gives \(z_1-{\rm i}z_2\).
The resulting joint law has a density in all allowed complex coordinates.
The same nonzero minors used in the real proof remain nonzero polynomials in the real and imaginary parts.
Thus (2)–(3) still hold, and (1) uses exactly the same enlarged free tuple.

<a id="flags"></a>
## Location of the auxiliary letters

Use constant orthonormal bases to order the rows and columns of (8) as follows.
\[
 \begin{array}{c|ccc}
 &\text{first}&\text{middle}&\text{last}\\ \hline
 \text{rows}&T\oplus\mathbb C^\delta&(T\oplus S')^\perp&S'\\
 \text{columns}&S&(S\oplus T')^\perp&T'\oplus\mathbb C^\alpha .
 \end{array}
\]
The three groups are square separately, by the dimension equalities in (6) and its adjoint.
An empty group is omitted.
The pencil is upper triangular in these groups since \(\mathcal A(S)=T\) and \(\mathcal A((T')^\perp)\subset(S')^\perp\).
All the new letters occur only in the first or last diagonal group.
Both nonempty end groups are strict, meaning the coefficient images of every nonzero proper input subspace span a space of strictly larger dimension.
In fact the first group when present has \(\delta>0\).
For \(0\ne E\subsetneq S\) its image span has dimension \(\dim\mathcal A(E)+\delta>\dim E\) by minimality and the independent coefficient units of \(V\).
The adjoint of the last group has the same property by the choice of \(S'\) and \(U\).
This gives strictness in the original order as well.
Indeed for a square tuple with full total image and zero common kernel, a nonzero proper input with image of at most its own dimension gives a nonzero proper input of the adjoint tuple by taking the orthogonal complement of that image.
The nonzero full-rank evaluation proved above supplies the total image and common kernel conditions.

For a square output put \(M_z=\left(\begin{smallmatrix}-zI&C\\ B&Q\end{smallmatrix}\right)\), using (8).
Insert its additional rows and columns in the middle group.
The same upper triangular structure holds by (7).
The two end groups and the location of all auxiliary letters are unchanged.
These strict constant groups remain strict over the level field.
For example a failure over a finite extension would give a basis of a violating subspace and vanishing minors for its coefficient images.
Specializing at a regular point where a nonzero basis minor remains nonzero would contradict strictness over the constants.
The middle group can be refined separately to a strict flag as in [the joint flag construction](Yin_C_F0628_v1.md#statement).
For \(Q\) use the constant flag in the middle.
Indeed the finite witness for \(Q\) in the preceding proof also gives a nonsingular \(M_z\) over the level field, by the Schur complement and the nonzero characteristic polynomial of the output at that witness.
Hence neither middle group can have a shrunk subspace, even over that field.
One can split repeatedly at a proper subspace whose image span has the same dimension, until every block is strict.
Each split uses bases beginning with that space and its image and leaves the witness upper triangular with invertible diagonal blocks.
Refining inside the middle group introduces no new occurrences of the auxiliary letters.

Thus in these flags, for any finite list of linear combinations of the auxiliary letter coefficients, the rank of their horizontal concatenation equals the sum of those ranks on the individual strict diagonal copies.
Indeed before separate changes inside the diagonal groups the concatenated maps have disjoint input and output blocks at the two ends and zero entries elsewhere.
The same identity holds for adjoints, for signed transposes, and for direct sums of these systems with intergroup couplings only in the drift.
One can keep the indicated flags for the calculation.
Later invertible changes respecting them preserve the total ranks and the diagonal ranks.

## Current assessment

[Selected decision](#decision-rectangular-completion-reviewed)

## Assessment history

### Decision rectangular-completion-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:30 |
| status | open |
| reason | The candidate uses two extremal coefficient subspaces so that the completed graph preserves every output and confines the auxiliary letters to strict constant factors. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One affine denominator](#statement) | Reduction at the free tuple and every fixed finite Hermitian tuple with probability one in the independent auxiliary letters, including exact nullity. |
| argument | [Equations](#argument) | Solvability and uniqueness of the output in the finite and free graph systems and the universal affine rank bound. |
| argument | [Extremal spaces](#subspaces) | Rectangular rank deficit, minimal coefficient spaces and the two boundary identities for the graph. |
| argument | [Transversality](#auxiliary) | Matching outside the prescribed zero diagonal and surjectivity on the actual kernel. |
| argument | [Completed graph](#equality) | Every compatible completion has the original output, finite nullity, free injectivity and the free identity. |
| argument | [Complex inputs](#complex) | Two-dimensional upper laws and the same transversality conclusion. |
| argument | [Location of the auxiliary letters](#flags) | Two strict diagonal groups containing the new noise coefficients, their role in the shifted pencil and the joint rank assertion. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the affiliated free model. |
| dependency | [the finite graph equations](Yin_C_F0619_v1.md#argument) | Graph of an arbitrary nested rectangular expression, solved at each finite input. |
| dependency | [division ring in the affiliated algebra](Yin_C_F0477_v1.md#proof) | Division ring realization with integral ranks and the Penrose equations. |
| dependency | [the finite list rank identity with a nullity error](Yin_C_F0477_v1.md#statement) | Exact rank on common nonsingular finite evaluations of finitely many injective free pencils. |
| dependency | [the dimension estimate](Yin_C_F0385_v15.md#blocks) | Shrunk subspaces force free nullity and singularity at all finite tuples. |
| dependency | [affine determinant criterion](Yin_C_F0385_v15.md#statement) | Existence of common invertible evaluations at large even sizes, detection of a shrunk subspace in the rectangular argument and free injectivity from a full finite witness. |
| dependency | [the joint flag construction](Yin_C_F0628_v1.md#statement) | Conventions on strict copies and on the level field for the shifted numerator. |

### Decision rectangular-completion-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:46 |
| status | proved |
| reason | The independent review verifies all four assertions at fixed inputs, with joint ranks on the specified strict copies. Hall's original criterion and the square linear-form comparison and attribution in GGOW20 were checked at the linked pages. Neither is needed as an unproved step of the rectangular argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One affine denominator](#statement) | Reduction at the free tuple and every fixed finite Hermitian tuple with probability one in the independent auxiliary letters, including exact nullity. |
| argument | [Equations](#argument) | Solvability and uniqueness of the output in the finite and free graph systems and the universal affine rank bound. |
| argument | [Extremal spaces](#subspaces) | Rectangular rank deficit, minimal coefficient spaces and the two boundary identities for the graph. |
| argument | [Transversality](#auxiliary) | Matching outside the prescribed zero diagonal and surjectivity on the actual kernel. |
| argument | [Completed graph](#equality) | Every compatible completion has the original output, finite nullity, free injectivity and the free identity. |
| argument | [Complex inputs](#complex) | Two-dimensional upper laws and the same transversality conclusion. |
| argument | [Location of the auxiliary letters](#flags) | Two strict diagonal groups containing the new noise coefficients, their role in the shifted pencil and the joint rank assertion. |
| support | [Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations and the affiliated free model. |
| dependency | [the finite graph equations](Yin_C_F0619_v1.md#argument) | Graph of an arbitrary nested rectangular expression, solved at each finite input. |
| dependency | [division ring in the affiliated algebra](Yin_C_F0477_v1.md#proof) | Division ring realization with integral ranks and the Penrose equations. |
| dependency | [the finite list rank identity with a nullity error](Yin_C_F0477_v1.md#statement) | Exact rank on common nonsingular finite evaluations of finitely many injective free pencils. |
| dependency | [the dimension estimate](Yin_C_F0385_v15.md#blocks) | Shrunk subspaces force free nullity and singularity at all finite tuples. |
| dependency | [affine determinant criterion](Yin_C_F0385_v15.md#statement) | Existence of common invertible evaluations at large even sizes, detection of a shrunk subspace in the rectangular argument and free injectivity from a full finite witness. |
| support | [GGOW20, Theorem 1.17](../literature/pdf/GGOW20.pdf#page=10) | Inspected comparison and secondary attribution of the square linear-form decomposability characterization only. Formula (6) is proved locally. |
| support | [Hall, Theorem 1](../literature/pdf/Hal35.pdf#page=2) | Finite distinct representatives criterion on the admissible coordinate targets, also proved locally. |
| dependency | [the joint flag construction](Yin_C_F0628_v1.md#statement) | Conventions on strict copies and on the level field for the shifted numerator. |
| review | [Independent review](../audits/reviews/Yin_R_F0802_v1.md#finding) | Independent review of the completion of a nested rectangular graph and the auxiliary coefficient ranks. |
