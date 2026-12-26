---
author: Yin
---

# Comparing bounded-degree relations on a cube of central Schur matrices

<a id="statement"></a>
## A uniform comparison at a specified point

Consider the [central cube](Yin_C_F0542_v1.md#central) for one rank \(r\) noise coefficient, with its first \(r\) channels deleted at a fixed site.
Work at one specified regular evaluation.
We state explicitly the hypotheses used here, allowing an arbitrary height of the second inverse singular value.
Use \(m\) positive axes \(x_1,\ldots,x_m\) with \(x_0=1\).
The corner pencils, with the member of the exterior product denoted by \(s\), have the form
\[
           L_s(x)=\begin{pmatrix}A_*&b(x)\\c(x)&D_s\end{pmatrix},
      \qquad f_s=-D_s^{-1}c,\quad g_s=-bD_s^{-1},\qquad S_s=A_*+b f_s .
\]
The two affine lists \(b,c\) and \(A_*\) are common across members.
The positive axis differences have the disjoint supports, weight bounds and available source sites of that cube.
Use the product on the remaining eligible marked edges, with the [ordered packet hypotheses](Yin_C_F0523_v1.md#selection) for center fraction \(1/2\), including the size and cut requirements.
The members under consideration form any event on that product.
Require on the event that \(D_s\) is invertible, that the coefficients of \(f_s,g_s\) have norms bounded by a deterministic \(e^{o(n)}\), and that the ordinary [force](Yin_C_F0523_v1.md#statement) and [joint polynomial](Yin_C_F0561_v1.md#statement) tests hold at the zero corner for the fixed choices below.
In particular the latter tests are available under separation from both signed transposes, with the original area qualifications.
The [full principal deletion estimate](Yin_C_F0563_v2.md#statement) gives the response bounds at a center passing that estimate at every corner, by taking single differences.
The assertion here assumes the member tests, with no conditioning on success in any input estimate.

Give the members arbitrary scores at each exterior center.
Fix \(d\ge1,\ k\ge1\) and a list of \(k\) polynomials \(P_a(x,Z)\) in the axes and an \(r\)-square matrix, of weighted degree at most \(d\), assigning weight one to each axis and two to each entry of \(Z\).
The polynomials are fixed across the members and centers.
There is no bound on their coefficients.
Take
\[
                         m\ge kd+4r^2d .
\]
Write \(\|\cdot\|_\square\) for the maximum modulus over all \(2^m\) corners.
For each fixed \(\delta>0\), at any prescribed fixed exception exponent \(B\), except on a set of product probability at most \(n^{-B}\) every member \(s\) of the event admits the ordered changes in the packet result, with both alternatives \(t\) at each supplied mark satisfying
\[
     e^{-\delta n}\|P(x,S_s(x))\|_\square
        \le \|P(x,S_t(x))\|_\square
        \le e^{\delta n}\|P(x,S_s(x))\|_\square                         \tag{1}
\]
simultaneously for **every** linear combination \(P\) of the list.
The linear combination may be chosen after the pair is known.
This holds for all sufficiently large sizes.
Use any fixed finite number of lists by using the same argument with their separate \(k,d\) bounds and sufficient axes for each.
The product probability assertion is for the prescribed lists and event.
All the alternatives from one member use the same common pool of the packet result.

For the list of the \(r^2\) entries of \(Z\), with \(d=2\), the changes can also be taken to meet the following implication.
Use
\[
 D_t-D_s=\iota_i u+v\pi_i,\qquad
                   F_i=\pi_i f_s,\qquad G_i=g_s\iota_i
\]
for a chosen mark at center \(i\), with the original \(r\)-channel insertion and extraction.
For any \(a\in\mathbb C^r\) write
\(E_s(a)=\max_{x\ {\rm corner}}\|S_s(x)a\|\).
Except for at most \(4r^3\) positive axes deleted for each comparison, on the remaining variables **homogenized with \(x_0\) free**,
\[
       \|u f_s(x)a\|\le e^{\delta n}E_s(a)
          \quad (\|x\|\le1,\ F_i(x)=0) .                              \tag{2}
\]
A common deletion works for all \(a\) at this comparison.
There is an analogous estimate for \(v^{\mathsf T}g_s(x)^{\mathsf T}\) on the kernel of \(G_i(x)^{\mathsf T}\), with \(S_s\) transposed and possibly a different deletion.
Here take also \(m\ge4r^3+2r^2\).
This controls a common approximate kernel or image at its actual precision.
It does not assert such an approximation for arbitrary nearly singular matrix values at the different corners or give a disk version for the [planar question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="argument"></a>
## Products of affine forms on a Boolean cube

Let \(V_a\) be the space of functions represented by polynomials of degree at most \(a\) on the \(m\)-cube.
Use the unique square-free representatives, with Euclidean coefficient norm, and \(V_a=0\) for \(a<0\).
Uniqueness follows by taking differences on subsets starting at the origin.
Since \(m,d\) are fixed this norm and the maximum over corners are equivalent.
For \(l=2r^2\) affine forms \(R_1,\ldots,R_l\) put
\[
                        W(R)=\sum_{j=1}^l R_j V_{d-1}\subseteq V_d .
\]
For **every** \(k\)-plane \(U\subset V_d\), some choice of forms attains the largest possible dimension \(b_*\) of \(W(R)\) while \(W(R)\cap U=0\).

To show this, first take the \(R_j\) to be sums of variables in disjoint groups of size \(2d\) with no constant terms.
We verify maximal rank.
On the spaces
\[
             \mathcal K_a=V_{d-a}\otimes\wedge^a\mathbb C^l,
                          \quad 0\le a\le\min(l,d),
\]
take the maps to the preceding space given by multiplying by the corresponding \(R_j\) and deleting its exterior coordinate with alternating sign.
Two successive maps compose to zero by commutativity.
They are exact at every positive index for these special forms.

In fact filter by polynomial degree plus exterior index.
At a fixed associated degree the maps multiply in the algebra with each \(x_j^2=0\), since a repeated variable in the Boolean product lowers degree.
In one group of size \(2d\) the multiplication by its variable sum is injective from every degree \(a<d\) to degree \(a+1\).
For the square-free orthonormal monomials its adjoint deletes one variable in all ways.
The commutator of deletion with multiplication is \((2d-2a)I\) on degree \(a\), by cancellation of the terms exchanging two different indices.
The squared norm of the product is therefore at least \((2d-2a)\) times the squared input norm.
Decompose the associated complex by the total degree assigned to each group, counting its exterior index, and by the unused monomial.
Each summand is the tensor product of the corresponding one-group two-term complexes, with the ordinary exterior signs.
Each of those has an injective arrow, allowing a zero source.
Split the target into image and a complement.
This decomposes each tensor product into a space in degree zero and summands with a two-term isomorphism as a factor.
The latter are contractible by applying that inverse on the factor with the tensor sign, since all other differential terms cancel in the homotopy identity.
Thus there is no homology at positive exterior indices.
For the original filtered complex subtract a lift of a boundary for the highest total degree of a cycle.
This lowers the degree until the cycle is exhausted, proving the claimed exactness.

If \(d=1\) or \(l=1\), the first map has full column rank at this choice.
Otherwise its rank plus the rank of the next map is \(\dim\mathcal K_1\).
A larger first rank anywhere would give a nonzero minor polynomial for that larger rank.
A nonzero minor of the next map at the special choice is also polynomial, with the empty minor allowed.
Their product would be nonzero somewhere over \(\mathbb C\), contradicting that consecutive maps compose to zero.
Thus the special choice attains \(b_*\).

Now choose at most \(k\) corner evaluations separating the given plane \(U\), each with support of size at most \(d\).
Indeed these evaluations span the dual of \(V_d\) by square-free differences.
Use the disjoint groups outside those at most \(kd\) positions.
Every element of \(W(R)\) vanishes at those evaluations.
This proves the assertion, also for every dimension at most \(k\).

<a id="test"></a>
## Polynomial minors for the full quotient

Use the square-free coefficient bases.
For a member \(s\) let \(U_s\) be the span in \(V_d\) of the listed \(P_a(x,S_s(x))\).
This space does not depend on the exterior center \(i\).
Choose an orthonormal basis matrix \(Z_s\) for its actual dimension \(k_s\le k\).
Use the matrix \(M(R)\) with columns \(R_j x_I\) for \(|I|\le d-1\), where \(x_I=\prod_{a\in I}x_a\).
For each \(s\), select one minor of
\[
                               [\,M(R),Z_s\,]
\]
of order \(b_*+k_s\) including the last \(k_s\) columns, of maximum polynomial coefficient norm in the entries of the list of affine forms.
There is a uniform positive lower bound for that norm.
Indeed for every orthonormal \(Z_s\) at least one such minor is nonzero by the preceding argument.
The maximum is a continuous positive function on a compact set at each of the finitely many possible dimensions.
The chosen polynomial is homogeneous of degree \(b_*\) in the entries of the forms.
These choices can be made measurably by rank strata and finite ties.

At center \(i\) use the entries of
\[
             F_{s,i}=\pi_i f_s,\qquad G_{t,i}=g_t\iota_i
\]
for the list \(R(s,t)\), in fixed order.
The mixed comparison will use the selected minors for **both** \(Z_s\) and \(Z_t\) evaluated at this same list and also those for the list \(R(t,s)\).
On the diagonal \(t=s\), the absolute value of each required minor is at least \(e^{-o(n)}\) outside an arbitrarily small fixed fraction of centers.
To see this use [joint observation](Yin_C_F0561_v1.md#statement) for the full frame lists
\[
       \binom{I_r}{f_s^0},\quad\binom0{f_s^j}\quad(1\le j\le m)
\]
and their transposed counterparts with \(g_s^{j\,\mathsf T}\), where the superscripts are the constant and linear coefficients.
Each list of \(r(m+1)\) columns has minimum stretch at least \(n^{-6}\) eventually by the [disjoint forces and central coordinate proof](Yin_C_F0542_v1.md#recovery).
In that proof the unforced response has residual only at the central site, and that is sufficient here even when this residual is large.
After separate orthonormalization every observed affine coefficient is a formal variable up to an invertible linear substitution with inverse cost at most \(n^6\) in each orientation.
Indeed the first \(r\) entries at \(i\) of all these columns are exactly the list of coefficients, with transposition of the indicated blocks.
The lower coefficient norm for the normalized polynomial therefore costs at most a fixed power of \(n\), and the resulting lower bound is at least \(e^{-2(\log n)^3}\).
Use the fixed source counts from all primary leaves and the central site, and the finitely many fixed degrees including those for the further determinants below.
Take the exceptional fractions small enough in this argument to retain at least \(n/2\) available centers after all tests, calling these regular.
In particular the basis \(Z_s\) must be common across centers of that member.
The joint observation is simultaneous over all such choices.

<a id="ordered"></a>
## Preserving both norms on the selected comparisons

The product of the selected minors at \(R(s,t),R(t,s)\) just specified has bounded rank as a matrix on each star fiber.
In fact each factor is a polynomial of bounded degree in the two finite lists of response coefficients and basis entries once the minor indices and dimensions are fixed.
There are finitely many index choices, so one can split into finitely many row and column classes and sum the resulting rank bounds.
All entries are bounded above in modulus by \(e^{o(n)}\) by hypothesis and orthonormality.
The independent-variable polynomial coefficients of the original \(P_a\) do not enter this bound.
We also include the mixed determinants of the vectorized positive coefficients on every \(2r^2\)-sublist as in the [mixed determinant selection](Yin_C_F0562_v1.md#mixed), when needed for (2).
Their diagonal bounds follow from the same tests.
Use the regular and exceptional labels at each center, allowing pairs of exceptional members without determinant tests and forbidding comparisons across labels.
Apply the [bounded rank packet rule](Yin_C_F0562_v1.md#argument) with threshold exponent \(0<\delta_0<\delta/20\).
Use the available regular centers of the base member.
For every resulting comparison, each individual mixed minor in the product has modulus at least \(e^{-\delta_0 n-o(n)}\) by the upper bounds for the other factors.
All product and conditioning assertions use the original marks on the remaining edges exactly as in that rule.

In particular the \(b_*\) selected columns of \(M(R(s,t))\) span \(W(R(s,t))\), since their joint rank is \(b_*\) and this rank is maximal.
For either \(Z_s\) or \(Z_t\), the augmented matrix for its selected minor has minimum stretch at least \(e^{-\delta_0 n-o(n)}\) by cofactors.
Consequently for \(z\) in either \(U_s\) or \(U_t\)
\[
                     \operatorname{dist}(z,W(R(s,t)))
                                  \ge e^{-\delta_0 n-o(n)}\|z\| .
\]
Indeed use the coordinates of \(z\) in its orthonormal basis together with arbitrary coefficients of the selected product columns.
This also holds for a zero subspace.

The [inverse identity for two stars](Yin_C_F0542_v1.md#division) gives
\[
                 S_t-S_s=G_{t,i}\,u f_s+g_t v\,F_{s,i} .              \tag{3}
\]
It is an identity of degree at most two, valid before evaluation on the cube.
By telescoping each monomial, \(P(x,S_t)-P(x,S_s)\) belongs to \(W(R(s,t))\) for every indicated combination.
Indeed a changed matrix entry contributes a factor from \(R(s,t)\) times an affine form, and the remaining factors have total degree at most \(d-2\).
The two evaluations therefore have identical quotient norm.
The last distance bound and fixed norm equivalence give (1), even with \(\delta\) replaced there by \(2\delta_0\) for large sizes.
This argument uses the coefficient bases of the two spaces separately and pays for no lower bound on the nonzero singular values of the original lists of functions.

<a id="kernel"></a>
## Common kernel directions

For the entry list, apply (1) with the smaller exponent just obtained to each row acting on the fixed column \(a\).
It follows that \(\max_x\|(S_t(x)-S_s(x))a\|\le e^{2\delta_0 n+o(n)}E_s(a)\) on the corners.
To obtain a deletion independent of \(a\), use the positive form on \(\mathbb C^r\) with quadratic function \(\sum_x\|S_s(x)a\|^2\).
Diagonalize it in an orthonormal basis \(a_j\), with nonnegative square root eigenvalues \(\lambda_j\).
Each column difference on \(a_j\) is bounded by \(e^{2\delta_0 n+o(n)}\lambda_j\).
The [quadratic corner reduction](Yin_C_F0541_v2.md#argument) applies to each of the \(r^2\) entries in this basis with its own bound.
Indeed each is a sum of at most \(2r\) products of linear forms by (3), so has symmetric rank at most \(4r\).
The same diagonal dominance argument works for a zero bound, since after the mixed differences vanish a diagonal matrix of that rank has at most \(4r\) nonzero entries.
Deleting the union of at most \(4r^3\) positive axes leaves the same bounds up to constants on the unit ball with \(x_0\) free.
For arbitrary \(a\) sum in the basis, using
\[
        \sum_j \lambda_j|\langle a,a_j\rangle|
               \le\sqrt r\left(\sum_x\|S_s(x)a\|^2\right)^{1/2}
               \le\sqrt{r 2^m}\, E_s(a) .
\]

On this remaining space \((F_{s,i},G_{t,i})\) has a right inverse costing at most \(e^{\delta_0 n+o(n)}\) by any surviving positive sublist determinant.
Choose \(w\) mapping to \((0,I_r)\) at this cost.
For \(x,w\) in the kernel of \(F_{s,i}\), the other term on the right of (3) vanishes also in polarization.
Evaluating first at \(w\), then polarizing against a unit \(x\) in the kernel as in the [full exponent argument](Yin_C_F0562_v1.md#division), gives
\[
                        \|u f_s(x)a\|\le e^{4\delta_0 n+o(n)} E_s(a) .
\]
For the transposed assertion exchange the two members in (3) and transpose, using the same two-sided comparison (1) on the transposed entries and the other mixed determinants.
The row change is then \(-v^{\mathsf T}\).
The kernel is that of \(G_{s,i}^{\mathsf T}\), giving the stated result.

## Current assessment

[Selected decision](#decision-cube-reviewed)

## Assessment history

### Decision cube-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:33 |
| status | open |
| reason | The bounded-degree comparison at one evaluation and its common-direction application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered changes](#statement) | All prescribed lists, arbitrary subsequent coefficients, common approximate kernels and the transpose assertion at a specified point. |
| argument | [Product space](#argument) | Whole proof, including maximum rank in the Boolean filtration. |
| support | [Minors](#test) | Uniform lower norms in joint frame variables. |
| support | [Order](#ordered) | Bounded rank selection, quotient norm and polynomial differences. |
| support | [Kernels](#kernel) | Common deleted axes, zero directions and polarization. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar problem. |
| dependency | [Central cube](Yin_C_F0542_v1.md#central) | Response and axis conventions. |
| dependency | [Ordered packets](Yin_C_F0523_v1.md#selection) | Product, cuts, available sites, scores and conclusions. |
| dependency | [Force](Yin_C_F0523_v1.md#statement) | Bounds on ordinary solutions. |
| dependency | [Joint visibility](Yin_C_F0561_v1.md#statement) | Tests at one member in both orientations under signed separation. |
| dependency | [Exterior estimate](Yin_C_F0563_v2.md#statement) | Sufficient bound on response coefficients at passing centers. |
| dependency | [Disjoint forces](Yin_C_F0542_v1.md#recovery) | Two full lists with central and leaf sources. |
| dependency | [Mixed determinants](Yin_C_F0562_v1.md#mixed) | Every positive sublist in two orientations. |
| dependency | [Packet rule](Yin_C_F0562_v1.md#argument) | Bounded rank test on two members on the fiber. |
| dependency | [Inverse identity](Yin_C_F0542_v1.md#division) | Full quadratic change under the second star. |
| dependency | [Corner reduction](Yin_C_F0541_v2.md#argument) | From corners to the unit ball after bounded deletions. |
| dependency | [Polarization](Yin_C_F0562_v1.md#division) | Kernel estimate with a right inverse. |

### Decision cube-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T06:37 |
| status | proved |
| reason | The independent review verifies the filtered multiplication complex, the bounded rank tests at two different members and both kernel estimates, including zero errors. The comparison is at one regular evaluation, with fixed list bounds and probabilities on the original exterior product. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered changes](#statement) | All prescribed lists, arbitrary subsequent coefficients, common approximate kernels and the transpose assertion at a specified point. |
| argument | [Product space](#argument) | Whole proof, including maximum rank in the Boolean filtration. |
| support | [Minors](#test) | Uniform lower norms in joint frame variables. |
| support | [Order](#ordered) | Bounded rank selection, quotient norm and polynomial differences. |
| support | [Kernels](#kernel) | Common deleted axes, zero directions and polarization. |
| support | [Task](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Unmodified planar problem. |
| dependency | [Central cube](Yin_C_F0542_v1.md#central) | Response and axis conventions. |
| dependency | [Ordered packets](Yin_C_F0523_v1.md#selection) | Product, cuts, available sites, scores and conclusions. |
| dependency | [Force](Yin_C_F0523_v1.md#statement) | Bounds on ordinary solutions. |
| dependency | [Joint visibility](Yin_C_F0561_v1.md#statement) | Tests at one member in both orientations under signed separation. |
| dependency | [Exterior estimate](Yin_C_F0563_v2.md#statement) | Sufficient bound on response coefficients at passing centers. |
| dependency | [Disjoint forces](Yin_C_F0542_v1.md#recovery) | Two full lists with central and leaf sources. |
| dependency | [Mixed determinants](Yin_C_F0562_v1.md#mixed) | Every positive sublist in two orientations. |
| dependency | [Packet rule](Yin_C_F0562_v1.md#argument) | Bounded rank test on two members on the fiber. |
| dependency | [Inverse identity](Yin_C_F0542_v1.md#division) | Full quadratic change under the second star. |
| dependency | [Corner reduction](Yin_C_F0541_v2.md#argument) | From corners to the unit ball after bounded deletions. |
| dependency | [Polarization](Yin_C_F0562_v1.md#division) | Kernel estimate with a right inverse. |
| review | [Independent review](../audits/reviews/Yin_R_F0567_v1.md#finding) | Independent review of the finite polynomial comparison and the transfer of common kernel estimates across ordered changes. |
