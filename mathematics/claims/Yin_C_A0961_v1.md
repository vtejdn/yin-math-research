---
author: Yin
---

# Uniform affine slopes classify commuting normal matrix models up to almost unitary similarity in relative rank

For a fixed normal tuple the joint spectral measure records the coordinates and their multiplicities.
In a sequence the eigenvalues can approach moving zero sets at different rates.
The [coalescing examples](Yin_C_A0957_v1.md#statement) have different behavior under perturbation of vanishing relative rank.
The derivative of the regularized spectral logarithm, compared on affine pencils of every fixed size with unrestricted coefficients, gives a complete criterion for identifying these models up to such errors by similarities tending to unitaries.

## Statement

### Equivalence for the original matrices

Let \(X_j,Y_j\) be two commuting normal \(d\)-tuples of complex matrices at each index, with common size \(n_j\ge1\).
Commutation is required within each tuple.
Write \(\mu_j,\nu_j\) for the joint diagonal probabilities on \(\mathbb C^d\), including multiplicities.
Require neither boundedness of the matrices nor convergence of the measures.

The following are equivalent.

1. For every fixed \(s\ge1\), writing \(L(x)=D_0+\sum_{i=1}^d D_i x_i\) for affine pencils with arbitrary coefficients in \(M_s(\mathbb C)\),
   \[
                   \sup_L |r_j(L(X_j))-r_j(L(Y_j))|\to0,\qquad
                   r_j(A)=n_j^{-1}\operatorname{Tr}(I+A^*A)^{-1}. \tag{1}
   \]
   The trace here is the ordinary trace on all \(s n_j\) coordinates.
2. For every fixed degree bound \(l\), using scalar holomorphic polynomials and assigning zero at a common zero,
   \[
                \sup_{\deg p,\deg q\le l}
                    \left|\int\frac{|p|^2}{|p|^2+|q|^2}
                                     \,d(\mu_j-\nu_j)\right|\to0 . \tag{2}
   \]
3. There exist invertible matrices \(S_j\) and unitaries \(U_j\) of sizes \(n_j\) such that
   \[
      \|S_j-U_j\|\to0,\qquad
        \max_i\frac{\operatorname{rank}(X_{j,i} S_j-S_jY_{j,i})}{n_j}
                  \to0 .                                           \tag{3}
   \]

The projection comparisons of [C958](Yin_C_A0958_v1.md#a-uniform-test) and the one common matching of [C959](Yin_C_A0959_v1.md#two-polynomial-values) are further equivalent conditions.
The theorem applies also with the adjoint coordinates adjoined throughout, using polynomials in the coordinates and their conjugates in (2).
It does not replace \(S_j\) in the rank bound by \(U_j\).

### Consequence for joint eigenvalues under perturbations

Under these equivalent conditions, for any sequence of exactly commuting tuples \(B_j\) with
\[
           \max_i \operatorname{rank}(B_{j,i}-X_{j,i})/n_j\to0 ,
\]
there are exactly commuting tuples \(C_j\) satisfying the same bound relative to \(Y_j\), with **exactly the same joint eigenvalue lists** as \(B_j\) at every index.
The reverse assertion holds as well.
If the \(B_j\) are uniformly bounded, then so are the \(C_j\), and the operator norms and normalized traces of fixed star polynomials have differences tending to zero, also for fixed matrix coefficients.
In particular the possible limits with the additional norm and asymptotic commutation requirements of [C955](Yin_C_A0955_v1.md#preserving-the-holomorphic-norms) agree for the two prescribed normal sequences whenever the same target conditions are used on the perturbations \(B_j,C_j\).

## Argument

By [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes), (3) implies (1).
The same result gives (2) from (1), since the image of the polynomial column \((p,q)^{\mathsf T}\) has a projection of the form treated there.
Its first diagonal entry in joint diagonal coordinates is the integrand in (2), including its value at a common zero.
An ordering of monomials fixes the polynomial template before comparison.
We prove (3) from (2).

### Decomposing the matched pairs

Work in joint diagonal coordinates for the two tuples separately.
Write \(x_i,y_i\) for the resulting sites, using the single matching from [C959](Yin_C_A0959_v1.md#decision-reviewed-uniform-matching) and suppressing \(j\) in the sites and in \(n=n_j\).
Fix \(0<\epsilon<1/2\), and choose \(L\ge1\) such that
\[
                     (1+\epsilon)^L>{L+d\choose d}=:D .
\]
Let \(v_i\) and \(w_i\) be the vectors of all monomials of degree at most \(L\) at \(x_i,y_i\), respectively, with the constant coordinate first.
They belong to \(\mathbb C^D\).
For line projections with \(\Pi(0)=0\), the quantity
\[
             \eta_j=\sup_{T:\mathbb C^D\to\mathbb C^2}
                         \frac1n\sum_i\|\Pi(Tv_i)-\Pi(Tw_i)\|        \tag{4}
\]
tends to zero, using complex linear \(T\).

For every linear subspace \(W\) the proportion of indices with just one of \(v_i,w_i\) in \(W\) is at most \(D\eta_j\).
In fact use at most \(D\) linear equations for \(W\) and for each take that equation as the first coordinate of \(T\), with second coordinate zero.
This conclusion is uniform over \(W\).
If \(n\eta_j<1\), each \(x_i=y_i\) since any differing coordinate could be tested by its difference from its value at \(x_i\).
Take the identity in these diagonal coordinates at such indices.
Thus on all remaining indices \(n\to\infty\).

Take a small fixed \(0<\delta<1\) with \(D2^D\delta<\epsilon/2\).
Start with all pairs and repeat the following selection while more than \(\epsilon n\) pairs remain.
Choose a subspace \(W\) maximizing
\[
             \delta^{\dim W}\#\{i\text{ remaining}:v_i\in W\}
\]
and remove all those pairs as one part.
The maximum exists because the possible combinations of dimension and count are finite.
The whole space shows that this part contains at least a fraction \(\delta^D\) of the remaining pairs.
Every proper linear subspace of \(W\) contains at most a fraction \(\delta\) of the \(v_i\) in this part, by the maximizing inequality.
There are boundedly many parts, with bound depending only on \(D,\epsilon,\delta\).

From each removed part discard the pairs with \(w_i\notin W\).
This costs at most \(D\eta_j n\) per part.
Each retained part has size \(N\ge(\epsilon\delta^D-D\eta_j)n\), and in it the empirical law of **each** of \(v_i,w_i\) gives mass at most \(\delta+o(1)\) to any proper subspace of \(W\).
For \(v_i\) this follows by the bound before discarding, and for \(w_i\) use the mismatch bound for the subspace in question, again relative to the original \(n\).
The estimate (4) restricted to the retained part has bound \(n\eta_j/N=o(1)\) with its own normalization, also for all linear maps defined on \(W\), by extending them.
All errors here are uniform over the chosen parts at fixed \(\epsilon,L,\delta\).

### Weighted interpolation on one part

Use the degree filtration of [C956](Yin_C_A0956_v1.md#interpolation-on-the-assigned-pieces), now on this moving \(W\).
Let \(b_a\) be the dimension of the restrictions to \(W\) of the linear forms in the monomial coordinates of degree at most \(a\).
We have \(b_0=1\), since a first coordinate equal to one occurs, and \(b_L\le D\).
Multiplying the consecutive ratios gives some \(1\le a\le L\) with
\[
                        b_a\le(1+\epsilon)b_{a-1}.
\]
Take \(m=b_a\) and choose \(m\) polynomial representatives of a basis in degree at most \(a\).
Their evaluations take \(v_i,w_i\) to rows in \(\mathbb C^m\) by a single surjective linear map on \(W\), since the forms are independent.
The empirical row marginals therefore give mass at most \(\delta+o(1)\) to each proper subspace of the row space.
The mean test bound in (4) for all linear maps of the rows to two coordinates is \(o(1)\).

Sample \(m\) independent pairs uniformly in this retained part.
By [C960](Yin_C_A0960_v1.md#decision-reviewed-interpolation-estimate) except on a set of probability at most
\[
                      m2^m(\delta+o(1))+ C_m\epsilon^{-2m}o(1)
                                 \le\epsilon/2+o(1)
\]
the two evaluation matrices \(V_x,V_y\) on the sample are invertible and for some invertible diagonal \(D_1,D_2\),
\[
                     S=D_1V_x V_y^{-1} D_2,\qquad
                                  \|S-I\|<\epsilon .               \tag{5}
\]
The bound is uniform since \(m\le D\).
Permute the pairs of the part uniformly at random and use successive groups of \(m\), leaving fewer than \(m\) unused.
For any full group its distribution is that of independent draws conditioned on no collision of indices.
The collision probability is at most \(\binom m2/N=o(1)\).
The expected fraction of failing full groups is at most \(\epsilon/2+o(1)\), so choose a permutation with no larger fraction.

On a good group denote by \(p(x)\) and \(p(y)\) the columns of evaluations of any polynomial of degree at most \(a\) at its two lists.
Since all monomial vectors on both sides belong to \(W\), the same basis coefficients express both columns in their respective evaluation matrices.
It follows from (5) that
\[
                         S D_2^{-1}p(y)=D_1 p(x).
\]
For \(p\) of degree at most \(a-1\), multiplication by any one coordinate still gives a polynomial of degree at most \(a\).
As both weights are diagonal, this proves that \(X_{j,l}S-SY_{j,l}\), with the diagonal tuples restricted to this group, kills all the vectors \(D_2^{-1}p(y)\) of the lower degree for every coordinate \(l\).
That space has dimension \(b_{a-1}\), since \(V_y\) is invertible.
The rank cost for each coordinate is therefore at most \(m-b_{a-1}\le\epsilon m\).

### Assembly and transport

Use (5) on the good groups and the identity on every other site.
The latter sites have total proportion at most
\(\epsilon+o(1)+\epsilon/2+o(1)\), from the unselected remainder, the discarded pairs, the failing groups and the bounded number of unused sites.
This direct sum differs from the identity by norm at most \(\epsilon\), with rank cost at most \((5\epsilon/2+o(1))n\) in each coordinate.
Conjugating back with the two diagonalizing unitaries, including their permutations, gives an invertible within \(\epsilon\) of their corresponding unitary change of bases.
Let \(\epsilon\downarrow0\) along a sequence, using increasing index thresholds after which the rank fraction is at most \(3\epsilon\) for the corresponding construction.
This proves (3).
Applying the whole argument to the tuple with adjoints proves the enlarged version.

Finally take \(C_j=S_j^{-1}B_jS_j\) coordinatewise.
Each rank cost relative to \(Y_j\) is bounded by the cost of \(B_j\) relative to \(X_j\) plus the corresponding cost in (3).
Simultaneous similarity preserves all algebraic joint multiplicities by transporting a simultaneous triangularizing basis.
For bounded tuples, \(\|S_j^{-1}-U_j^*\|\to0\) by (3), so \(C_j\) differs in norm by \(o(1)\) from \(U_j^* B_j U_j\).
This gives the assertions about star polynomials by continuity on bounded balls and invariance under unitary changes of basis.
Interchange \(X_j,Y_j\) for the reverse direction.

## Current assessment

[Selected decision](#decision-reviewed-normal-classification)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:17 |
| status | open |
| reason | Test whether the uniform slope comparison is sufficient for simultaneous identification in rank of arbitrary commuting normal matrix models, including pairs with no common limiting law. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three equivalent conditions, projection and matching characterizations, the enlarged alphabet, and transport of individual joint eigenvalue lists and bounded norm constraints. |
| argument | [Argument](#argument) | The two necessary implications, matched monomial vectors, selection of common subspaces, interpolation and weighting on sampled parts, assembly with a single similarity, and transport. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Necessity in (1), uniform comparisons of all projected solutions and the column image giving (2). |
| dependency | [C959](Yin_C_A0959_v1.md#decision-reviewed-uniform-matching) | One matching of the spectral lists uniform at each degree, including zero and varying coefficients. |
| dependency | [C960](Yin_C_A0960_v1.md#decision-reviewed-interpolation-estimate) | Weighted interpolation from independent samples on each retained part. |
| support | [C956](Yin_C_A0956_v1.md#interpolation-on-the-assigned-pieces) | Degree filtration and sampling in bounded groups, proved here on moving subspaces with weights. |
| support | [C957](Yin_C_A0957_v1.md#decision-reviewed-coalescing-labels) | Distinct attainable sets with the same limiting normal law. |
| support | [C955](Yin_C_A0955_v1.md#preserving-the-holomorphic-norms) | Norm and commutation constraints for the consequence. |

### Decision reviewed-normal-classification

| Field | Value |
| --- | --- |
| date | 2026-12-20T14:21 |
| status | proved |
| reason | The common projection matching and the two diagonal weights work on the same polynomial spaces for both lists. The norm tests in the final consequence concern the transported perturbations, as clarified in the sentence and in the review. The original normal matrices can differ in norm on a vanishing fraction of sites. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Three equivalent conditions, projection and matching characterizations, the enlarged alphabet, and transport of individual joint eigenvalue lists and bounded norm constraints. |
| argument | [Argument](#argument) | The two necessary implications, matched monomial vectors, selection of common subspaces, interpolation and weighting on sampled parts, assembly with a single similarity, and transport. |
| dependency | [C958](Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Necessity in (1), uniform comparisons of all projected solutions and the column image giving (2). |
| dependency | [C959](Yin_C_A0959_v1.md#decision-reviewed-uniform-matching) | One matching of the spectral lists uniform at each degree, including zero and varying coefficients. |
| dependency | [C960](Yin_C_A0960_v1.md#decision-reviewed-interpolation-estimate) | Weighted interpolation from independent samples on each retained part. |
| support | [C956](Yin_C_A0956_v1.md#interpolation-on-the-assigned-pieces) | Degree filtration and sampling in bounded groups, proved here on moving subspaces with weights. |
| support | [C957](Yin_C_A0957_v1.md#decision-reviewed-coalescing-labels) | Distinct attainable sets with the same limiting normal law. |
| support | [C955](Yin_C_A0955_v1.md#preserving-the-holomorphic-norms) | Norm and commutation constraints for the consequence. |
| review | [R919](../audits/reviews/Yin_R_A0919_v1.md#finding) | All equivalences for both alphabets and the transport conclusion with the norm tests on the perturbations. See [the scope example](../audits/reviews/Yin_R_A0919_v1.md#transport-and-its-scope) for the original matrices. |
