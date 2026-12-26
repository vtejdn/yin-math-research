---
author: Yin
---

# Affine edge lines, fixed entries and the rank of the transpose defect

<a id="statement"></a>
## An exact test with prescribed offsets

Let \(D,B_1,\ldots,B_g\) be a [strictly expanding tuple](Yin_C_F0424_v1.md#statement) of complex \(q\)-square matrices, with \(g\ge1\) and every \(B_j\ne0\).
Use \(n\ge100(q+1)^6\) sites.
Fix arbitrary complex \(q\)-square blocks
\[
           M^0_{ii}=D_i\in D+\mathcal B,\qquad
           M^0_{il}\in\mathcal B\quad(i\ne l),\qquad
           \mathcal B=\operatorname{span}_{\mathbb C}\{B_1,\ldots,B_g\}.
\]
Take the matrix \(M(t)\) with these constant blocks and the increments
\[
               M_{il}(t)-M^0_{il}=
               \sum_{j:\,(\{i,l\},j)\in\mathcal P}
                        \alpha_{il,j} t_{\{i,l\},j} B_j\quad(i\ne l).
\]
There are no diagonal increments.
All \(\alpha_{il,j}\) in use are nonzero, the two ordered positions use the same variable, and different unordered pairs and colors use separate variables.
The set \(\mathcal P\) omits at most \(n/20\) unordered pair and color combinations from the full list.
Only the number of omitted variables is restricted.
The offsets can be present at **every** ordered position.

The determinant vanishes identically if and only if \(qn\) is odd and there is a nonzero complex block diagonal matrix \(S=\operatorname{diag}(S_i)\) such that
\[
                       S M(t)+(S M(t))^{\mathsf T}=0                   \tag{1}
\]
as a polynomial identity, including the constant term.
The solution space has dimension at most one, and every nonzero solution is invertible.
In the identically singular case the generic nullity is one.
In that case take a generic kernel vector \(x\) over the rational function field in the variables \(t\) and one free coordinate as in the [kernel calculation](Yin_C_F0595_v1.md#first).
Then **no nonzero constant complex row annihilates \(x\)**.

This extends the [separate direction criterion](Yin_C_F0595_v1.md#statement) for the [rational denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
The important new issue is that the gradient of the constant term need not be diagonal in the site coordinates.
Several distant sites can contribute to one component.
We first control the rank of the entire defect in (1), then show that even a fixed nonzero row of that defect would violate the differential count.

<a id="argument"></a>
## Uniqueness under a rank bound

Work first on any complete subset \(I\) of sites, meaning every pair and color there carries a variable.
Assume \(|I|>4q^6+3\).
Put \(a_{il,j}=\alpha_{li,j}/\alpha_{il,j}\).
For site matrices \(S_i\) on this subset impose **only** the variable equations
\[
                 S_i B_j+a_{il,j}(S_l B_j)^{\mathsf T}=0               \tag{2}
\]
and write
\[
          H(S)=S M^0_{I,I}+(S M^0_{I,I})^{\mathsf T}
\]
using just the block diagonal \(S\) on \(I\).
Among solutions with \(\operatorname{rank} H(S)\le 2q^2\), every nonzero solution is invertible, and any two nonzero solutions are proportional.
We do not assume rank sublevel sets are linear.

Indeed, by the [three-site calculation](Yin_C_F0595_v1.md#argument) the matrices \(S_i B_j\) for one color are fixed nonzero scalar multiples of one another, with multipliers independent of the solution.
For each color these matrices all have the same particular transpose sign, also independent of the solution.
When the equations force the matrices to vanish one may choose either sign.
Since the noise images span \(\mathbb C^q\), a zero site forces the zero family.
The space \(\mathcal A=\operatorname{span}_j S_i B_j\) is independent of \(i\) and stable under transpose.

Every off-diagonal block of \(H(S)\) belongs to \(\mathcal A\).
Apply any complex linear functional \(\varphi\) annihilating \(\mathcal A\) blockwise to \(H(S)\).
The resulting scalar matrix is diagonal and has rank at most \(q^2\operatorname{rank} H(S)\), since it is a sum of at most \(q^2\) multiples of coordinate submatrices of \(H(S)\).
Using a basis of at most \(q^2\) such functionals shows that at most \(2q^6\) sites can have \(H(S)_{ii}\notin\mathcal A\).
Choose a remaining site.
The symmetric block \(H(S)_{ii}\) is a combination of the symmetric \(S_i B_j\), by applying the symmetric part to a representation in \(\mathcal A\).
Thus some \(\widetilde D_i\in D+\mathcal B\) has \(S_i\widetilde D_i\) skew, by subtracting half of that combination from \(S_iD_i\).
Every \(\widetilde D_i,B_j\) maps \(\ker S_i^{\mathsf T}\) to \(\ker S_i\).
Strict expansion is unchanged by the shift of the drift within \(D+\mathcal B\).
Consequently this nonzero site matrix is invertible.
All the others have full range since their products with the noise matrices have the same joint range as at that site.

For two such nonzero families \(S,S'\), put \(L=S_i'S_i^{-1}\) at one site.
The fixed proportionalities show \(S_l' B_j=L S_l B_j\) for all colors at every site, hence \(S_l'=L S_l\).
The common transpose signs give \((S_l' B_j)^{\mathsf T}=L(S_l B_j)^{\mathsf T}\).
The difference
\[
                 H(S')-(I_I\otimes L)H(S)
\]
is therefore block diagonal and has rank at most \(4q^2\), with \(I_I\) the site identity.
At one site \(l\) the block vanishes, giving \((S_l' D_l)^{\mathsf T}=L(S_l D_l)^{\mathsf T}\).
On transposing the last relations we get
\[
                 L S_l A=S_l A L^{\mathsf T}
                              \qquad(A=D_l,B_1,\ldots,B_g).
\]
If \(L\) is nonscalar, take an eigenvalue \(\lambda\).
Its nonzero proper eigenspace for \(L^{\mathsf T}\) is mapped by each \(S_l A\) into the eigenspace of \(L\) of the same dimension.
This contradicts strict expansion.
Thus \(L\) is scalar.

The rank-bound conclusion on \(I\) holds also over a rational function field.
A nonzero solution specializes at complex values away from a proper algebraic set, preserving its nonzero status and the rank upper bound.
A singular site or two nonproportional solutions would likewise specialize with the indicated property, keeping a witnessing nonzero minor for nonproportionality.
In particular, when a nonzero solution over this field exists with the rank bound, it is a common multiple of a complex family, by comparison with one specialization.

For (1) on the full set, take \(I\) to be all sites incident to no omission.
There are at least \(9n/10\) such sites.
Restriction of a solution to \(I\) determines the other matrices, since one site in \(I\) determines all \(S_l B_j\) and these determine \(S_l\).
Invertibility on \(I\) also gives invertibility at any outside \(l\), since the matrices \((S_i B_j)^{\mathsf T}\) at a site \(i\in I\) have full joint range by the transpose signs there.
As (1) gives \(H(S)=0\), this proves the uniqueness and invertibility assertions.
Sufficiency in odd order follows by even rank of an alternating matrix.

<a id="incidence"></a>
## Reference sites avoiding the missing variables

Assume generic nullity \(r\ge1\).
Use the rational function field \(F\) in all present variables and \(r\) extra variables for the free entries of \(x\) in \(M(t)x=0\).
Use formal partial derivatives and let
\[
             A_x v=(M(v)-M^0)x,\qquad
             \mathcal Z=\ker A_x^{\mathsf T},\qquad c=\dim_F\mathcal Z.
\]
Use the [first differential estimate](Yin_C_F0595_v1.md#first).
It still gives
\[
 \operatorname{rank}dx\ge\operatorname{rank} A_x+r,\qquad
              \ker M^{\mathsf T}\subseteq\mathcal Z,                  \tag{3}
\]
by \(M dx+A_x dt=0\) and injectivity of \(d(t,x)\) on variations in all variables.
For \(U=\operatorname{span}_i x_i,\ V=\sum_j B_j U\) let \(s,b\) be their dimensions.
We still have \(DU\subseteq V\), since all offsets other than \(D\) are in \(\mathcal B\).
By the same reference-site argument the full edge map on these particular columns \(x_i\) would have rank at least \(nb-sb\).
Restoring the omissions to this map requires only one extra column per omission, each with arbitrary nonzero multipliers.
Thus
\[
              n b-s b-n/20+r\le\operatorname{rank}dx
                                           \le sq+(n-s)s.
\]
If \(s<q\), strict expansion gives \(b>s\), which is impossible for this \(n\).
Therefore \(s=b=q\), and the row deficit \(a=qn-\operatorname{rank}dx\) is at most \(q^2+n/20\).

The columns at the sites with no incident omissions span \(F^q\).
Indeed if there are \(N_0\) such sites and their span has dimension \(s_0<q\), the rank of their differentials is at most \(qs_0+(N_0-s_0)s_0\), by differentiating the expressions in a basis of \(s_0\) of those columns.
This forces \(a\ge N_0-q^2\), contradicting \(N_0\ge9n/10\).
Choose \(q\) reference sites \(S_0\) with no incident omissions whose columns form a basis.
The annihilator equations are
\[
           z_i^{\mathsf T}B_j x_l
               +a_{il,j} z_l^{\mathsf T} B_j x_i=0
                       \qquad((\{i,l\},j)\in\mathcal P).              \tag{4}
\]
They determine every \(z\in\mathcal Z\) from \(z_{S_0}\) as before, and (3) yields
\[
                     c\le q^2,\qquad 0\le a\le c-r .                 \tag{5}
\]

Apply the [parameter selection and differential enlargement](Yin_C_F0595_v1.md#parameters), including in the initial set all endpoints of omissions.
Indeed use \(q\) independent columns \(B_j x_l,\ l\in S_0\), to determine \(z_i=T_i x_i\) by (4) for \(i\notin S_0\).
The \(T_i\) are linear in the reference entries with coefficients rational in \(x_{S_0}\).
After substitution, at most \(q^2\) independent equations on the reference entries use at most \(2q^2\) further sites.
Take the initial set comprising these sites, \(S_0\) and the at most \(n/10\) endpoints.
Enlarge by at most \(2a\) sites to obtain a set \(E\) with each one or two outside columns algebraically independent over \(\mathbb C(x_E)\).
The proof uses the increase in the differential deficit for each addition, and the derivative of a polynomial relation of least degree.
Write
\[
    I=E^c,\qquad a_E=q|E|-\operatorname{rank}dx_E,\qquad
                |I|\ge9n/10-q-4q^2>4q^6+3 .
\]
This \(I\) is complete and every pair between \(I\) and \(E\) carries all colors.
There is a basis \(z^1,\ldots,z^c\) of \(\mathcal Z\) with both \(z_E^k\) and the matrices \(T_i^k\) on \(I\) rational in \(x_E\).

For \(v\in F^c\) put \(z=\sum_k v_k z^k\), \(S_i=(\sum_k v_k T_i^k)^{\mathsf T}\) on \(I\), so \(z_i=S_i^{\mathsf T}x_i\).
Here \(S_i\) and \(S\) will depend linearly on \(v\).
Applying (4) to the basis first, independence on one and two sites gives (2) on \(I\) and
\[
              S_i B_j x_l+a_{il,j}B_j^{\mathsf T} z_l=0
                                       \qquad(i\in I,\ l\ne i)         \tag{6}
\]
for every color.
In fact the pair equation within \(I\) is bilinear in two free columns and the one with \(l\in E\) is linear in one.
Extend both results by linearity in \(v\).
In particular \(v\mapsto S\) is injective, since \(S=0\) forces \(z_E=0\) by (6) and injectivity of \(w\mapsto(B_j^{\mathsf T} w)_j\).

<a id="gradient"></a>
## The rank cost of a fixed gradient

For \(z\in\mathcal Z\), \(z^{\mathsf T}M^0 x=0\) by \(Mx=0\) and (4).
For each basis vector differentiate this identity on variations with \(dx_E=0\).
In these variations all \(z_E^k,T_i^k\) have zero differential.
Define the \(q|I|\)-by-\(c\) matrix \(G\) by
\[
       Gv=S (M^0 x)_I+((M^0)^{\mathsf T}z)_I
          = H(S)x_I+ S M^0_{I,E}x_E+(M^0_{E,I})^{\mathsf T}z_E .      \tag{7}
\]
Its columns are the resulting gradients in the outside coordinates.
The variations of \(x_I\) with \(dx_E=0\) have dimension \(q|I|-a+a_E\).
They are annihilated by \(G^{\mathsf T}\), so
\[
             \operatorname{rank}G\le a-a_E,\qquad
                        \dim\ker G\ge r+a_E .                          \tag{8}
\]
Also when \(z\) is an actual left kernel vector of \(M\), the variable part of \((M^{\mathsf T}z)_I\) equals \(-S((M-M^0)x)_I\) by (6).
Thus \(Mx=0\) and \(M^{\mathsf T}z=0\) give \(Gv=0\).

Suppose now that \(Gv\) is **any constant complex column**, allowing \(v\) to depend rationally on all the variables.
Differentiate (7) on variations satisfying \(dx_E=0\) and \(dv=0\).
These last restrictions cost at most \(c\) further dimensions.
Every coefficient in (7) apart from \(x_I\) has zero differential on these variations, since \(S,z_E\) are rational in \(x_E,v\).
Consequently
\[
                   \operatorname{rank} H(S)
                                 \le a-a_E+c\le2q^2 .                 \tag{9}
\]
In particular (9) holds for all \(v\in\ker G\).
By injectivity and the uniqueness under the rank bound, (8) now implies
\[
            \dim\ker G=1,\quad r=1,\quad a_E=0,\quad
                          \operatorname{rank}G=a=c-1.                 \tag{10}
\]
Moreover the image of \(G\) contains no nonzero constant column.
In fact any \(v\) with \(Gv\) constant also satisfies (9), so its family is proportional to the one from the kernel or zero, and hence \(v\in\ker G\).

It follows that there is no nonzero fixed complex row \(w^{\mathsf T}\) with \(w^{\mathsf T}x=0\).
Indeed differentiation with \(dx_E=0\) puts \(w_I\) in the image of \(G\), since that image is now the whole annihilator of the resulting variations by (10).
Thus \(w_I=0\).
Then \(w_E=0\) by the full row rank of \(dx_E\).
This explains the need to test (9) also at nonzero constant gradients.

<a id="restoration"></a>
## Recovering the full constant matrix

For a nonzero \(z\in\ker M^{\mathsf T}\), the family \(S_i\) on \(I\) has the rank bound (9).
Rescale \(z\) so that these matrices are constant complex matrices, by the specialization and uniqueness argument.
For \(l\in E\) fix \(i\in I\) in (6).
A constant left inverse of \(w\mapsto (B_j^{\mathsf T}w)_j\) gives \(z_l=S_l^{\mathsf T}x_l\) for another constant matrix \(S_l\).
The full rank of \(dx_E\) and pair independence off \(E\) show that the coordinates on any pair are algebraically independent, by the [least-degree argument](Yin_C_F0595_v1.md#parameters).
Now (4) gives (2) on every variable pair, including those with endpoints in \(E\).

Write \(S\) for the full family.
The variable part of \(S M(t)\) is alternating.
Since \(M x=0\) and \(M^{\mathsf T}S^{\mathsf T}x=0\), we have
\[
                        (S M^0+(M^0)^{\mathsf T}S^{\mathsf T})x=0.
\]
Every row in this expression is constant.
The absence of constant relations on \(x\) proves (1), including on the fixed positions.
The full \(S\) is invertible, so even rank and \(r=1\) force \(qn\) odd.
This completes the proof.

## Current assessment

[Selected decision](#decision-offsets-reviewed)

## Assessment history

### Decision offsets-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:01 |
| status | open |
| reason | The constant terms now give a full matrix in the gradient. A bounded-rank comparison of its solutions is proposed to eliminate every remaining constant row. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shifted criterion](#statement) | All complex shifts, omitted variables, dimensions, uniqueness and the absence of constant relations. |
| argument | [Rank comparison](#argument) | Whole proof beginning with the comparison of two solutions with a bounded-rank symmetric part. |
| support | [Reference sites](#incidence) | Free coordinates of a singular realization, all affected endpoints and the pair equations on present edges. |
| support | [Constant gradients](#gradient) | Gradient rank, fixed vectors in its image and the resulting row deficit. |
| support | [Restoration](#restoration) | Specialization and the full alternating identity including missing edges. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion, definition of the tuple and image spans. |
| dependency | [first differential estimate](Yin_C_F0595_v1.md#first) | Generic kernel vector with free coordinates and differential estimate for the edge map. |
| dependency | [separate direction criterion](Yin_C_F0595_v1.md#statement) | Original complete homogeneous case for comparison. |
| support | [rational denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Domain question for fixed affine realizations. |
| dependency | [three-site calculation](Yin_C_F0595_v1.md#argument) | Proportionalities and transpose signs from the variable equations. |
| dependency | [least-degree argument](Yin_C_F0595_v1.md#parameters) | Bounded selection, enlargement and derivative proof of algebraic independence. |

### Decision offsets-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:07 |
| status | proved |
| reason | The small-rank comparison makes the family of site multipliers unique. Testing all constant images of the gradient excludes fixed relations on the kernel vector and restores the constant entries at omitted positions. Independent review verifies these steps and the dimension bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shifted criterion](#statement) | All complex shifts, omitted variables, dimensions, uniqueness and the absence of constant relations. |
| argument | [Rank comparison](#argument) | Whole proof beginning with the comparison of two solutions with a bounded-rank symmetric part. |
| support | [Reference sites](#incidence) | Free coordinates of a singular realization, all affected endpoints and the pair equations on present edges. |
| support | [Constant gradients](#gradient) | Gradient rank, fixed vectors in its image and the resulting row deficit. |
| support | [Restoration](#restoration) | Specialization and the full alternating identity including missing edges. |
| dependency | [strictly expanding tuple](Yin_C_F0424_v1.md#statement) | Strict expansion, definition of the tuple and image spans. |
| dependency | [first differential estimate](Yin_C_F0595_v1.md#first) | Generic kernel vector with free coordinates and differential estimate for the edge map. |
| dependency | [separate direction criterion](Yin_C_F0595_v1.md#statement) | Original complete homogeneous case for comparison. |
| support | [rational denominator problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Domain question for fixed affine realizations. |
| dependency | [three-site calculation](Yin_C_F0595_v1.md#argument) | Proportionalities and transpose signs from the variable equations. |
| dependency | [least-degree argument](Yin_C_F0595_v1.md#parameters) | Bounded selection, enlargement and derivative proof of algebraic independence. |
| review | [Independent review](../audits/reviews/Yin_R_F0600_v1.md#finding) | Affine edge offsets, omissions, bounded-rank uniqueness, generic nullity and restoration of all fixed entries. |
