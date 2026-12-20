---
author: Yin
---

# The largest tensor rank and trace-class commutator cycles

With coefficients in any finite tracial algebra the kernel of a free pencil determines a projection in the coefficient algebra alone.
It is the smallest maximizer of an explicit dimension difference.
We give a test for preservation of every such rank by another tuple.
A loss of rank produces a trace-class cycle with a specified factorization through the two kernels of a pencil.

## Statement

### A projection in the coefficient algebra

Let \((\mathcal M,\tau),(\mathcal N,\sigma)\) be von Neumann algebras with faithful normal tracial states, \(\mathcal U=L^0(\mathcal M)\), and let \(x_1,\ldots,x_d\in\mathcal N\), \(d\ge1\).
We use the product trace and sum the diagonal entries at matrix levels, writing \(\mathrm t\) for the corresponding trace, \(r\) for range dimension and \(\nu\) for kernel dimension.
Let \(A_i\in M_{m,n}(\mathcal U)\), \(0\le i\le d\), and set
\[
           L_x=A_0\otimes I+\sum_{i=1}^d A_i\otimes x_i,\qquad
           B_e=[A_0 e,\ldots,A_d e]
\]
for a projection \(e\in M_n(\mathcal M)\).
The number
\[
              \beta=\max_e\big(\mathrm t(e)-r(B_e)\big)               \tag{1}
\]
is well-defined and is a lower bound for \(\nu(L_x)\).
For a standard free semicircular tuple \(s\) one has \(\nu(L_s)=\beta\).
The same holds for any tuple \(x\) satisfying the following condition, in the left representation on \(H=L^2(\mathcal N,\sigma)\):
\[
       T_i\in\mathcal S_1(H),\quad
       \sum_i[T_i,x_i]=0 \quad\Longrightarrow\quad T_i=0
                                     \quad\text{for all }i.          \tag{2}
\]
Here \(\mathcal S_1\) is ordinary Hilbert space trace class.
This is the [maximal \(\Delta_1\) condition](../audits/literature/AMTS26/Yin_U001.md#meromorphic-evaluation).
Besides the semicirculars, the standard free circular tuples and free Haar unitaries in their generated tracial algebras satisfy (2).
No condition on trace-class operators on \(L^2(\mathcal M)\) is required.

Write \(E={\rm id}\otimes\sigma\), acting entrywise, and
\[
                  K=\pi_{\ker L_x},\qquad q=s(E(K)),
\]
using \(s(\cdot)\) for support of a positive operator.
For \(x\) satisfying (2), \(q\) is the smallest maximizer in (1).
Write \(q_0\) for this intrinsic smallest maximizer, also given by the semicircular calculation.

### Exact obstruction for a given tuple

For any \(x\) and coefficient list one has
\[
    \nu(L_x)-\beta=\min_e
       \left\{r((I-e)K)+r(B_e)-r(L_x e)\right\}.                    \tag{3}
\]
Here and below coefficient matrices acting in the product are amplified by the identity.
Both \(r((I-e)K)\) and \(r(B_e)-r(L_x e)\) are nonnegative.

For the next test use **bounded** coefficient lists.
Let \(C\) be the projection onto the kernel of \((L_x q)^*\) in the output.
For vectors \(\xi,\eta\) in the input and output Hilbert spaces, respectively, define \(T_i\in\mathcal S_1(H)\) by
\[
          \operatorname{Tr}_H(T_i D)
                   =\langle \eta,C(A_i q\otimes D)K\xi\rangle
                       \qquad(D\in B(H)),\quad 1\le i\le d ,         \tag{4}
\]
with Hilbert pairing linear in the second variable.
The input and output are the \(n\) and \(m\) copies of \(L^2(\mathcal M)\otimes H\).
All these tuples solve the homogeneous commutator equation of (2).
For the given pencil they vanish for every \(\xi,\eta\) exactly when
\[
                         \nu(L_x)=\beta,\qquad q=q_0.                \tag{5}
\]
If they do not all vanish, there is a choice giving a nonzero pairing in (4) already at the vacuum projection \(D=P_\Omega\) for some \(i\), with \(\Omega\) the trace vector.

For **all** bounded lists over \(\mathcal M\) at every size, the vanishing in (4) is equivalent simply to preservation of all the semicircular ranks.
Thus (2) is a sufficient condition.
We make no claim that arbitrary trace-class cycles have the form (4).

### Polynomial ranks and coefficient restrictions

On the ordinary algebraic tensor product
\[
                    \mathcal U\otimes_{\mathbb C}
                            \mathbb C\langle z_1,\ldots,z_d\rangle
\]
consider all Sylvester matrix ranks agreeing with tracial rank on \(\mathcal U\).
The variables commute with the coefficients and have no relations among themselves.
The semicircular evaluation gives a **greatest** rank on every matrix, and the same rank is obtained by every tuple satisfying (2).
For any fixed tuple this full equality of matrix ranks is equivalent to the vanishing test for all bounded lists above.
The statement concerns unstarred variables.
For a circular tuple one may additionally use both the variables and their adjoints as free letters by the invertible linear change to twice as many semicircular variables.

If \(E_0\subseteq\mathcal U\) is a unital star-regular complex subalgebra and the tracial matrix rank on it takes values in \(b^{-1}\mathbb Z\) for a fixed positive integer \(b\), the same greatest-rank assertion holds with \(E_0\) in place of \(\mathcal U\) for semicirculars and all tuples satisfying (2).
In that case \(q_0\) for a pencil over \(E_0\) belongs to \(M_n(E_0)\), and every evaluated polynomial matrix rank is in \(b^{-1}\mathbb Z\) for these tuples.

## Argument

### Dimension difference

The [affiliated columns of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) compute ranks and kernels by relative inverses.
The image of \(L_x e\) is contained in the amplified range of \(B_e\) since
\[
                  L_x e=(B_e\otimes I)
                           \begin{pmatrix}I_n\otimes I\\
                                I_n\otimes x_1\\ \vdots\\ I_n\otimes x_d
                           \end{pmatrix}.
\]
Inside \(e\) the kernel has dimension \(\mathrm t(e)-r(L_x e)=\mathrm t(e\wedge K)\).
Also \(r((I-e)K)=\mathrm t(K)-\mathrm t(e\wedge K)\) by the same restriction argument.
Hence for every \(e\)
\[
      \nu(L_x)-(\mathrm t(e)-r(B_e))
                      =r((I-e)K)+r(B_e)-r(L_x e).
\]
This proves the bound and (3) once attainment is shown.

The projection \(q\) is the least coefficient projection carrying \(K\).
Indeed \(K\le e\) is equivalent to \(\mathrm t((I-e)K)=0\), hence by trace preservation to \(\mathrm t((I-e)E(K))=0\), which is equivalent to \(q\le e\) by positivity and faithfulness.
In particular \(qK=K\).
For unbounded lists left multiplication of all the coefficients by the same affiliated unit \((I+BB^*)^{-1/2}\), \(B=[A_0,\ldots,A_d]\), makes them bounded by polar decomposition.
This leaves all the kernels, \(q\) and all the ranks in the displayed dimension identity unchanged.
The unit is used on the product algebra via the natural inclusion by spectral truncation.
We can therefore work with bounded lists.

### Tracial contractions of the two kernels

For the trace-class representation (4) expand
\[
                    (A_i q\otimes I)K\xi,\qquad C\eta
\]
along a common orthonormal basis of the output coefficient Hilbert space.
With component vectors \(u_l,v_l\) of the latter two expansions in \(H\), the pairing is \(\sum_l\langle v_l,D u_l\rangle\).
The operators \(u_l\langle v_l,\cdot\rangle\) have summable trace norms by Cauchy–Schwarz, so their sum gives (4), uniquely by testing matrix units.
Only countably many components are used by each pair of vectors.

For any \(D\in B(H)\),
\[
         C\sum_{i=1}^d (A_i q\otimes[x_i,D]) K=0 .
\]
The two products vanish separately after summation and including the constant term, since \(C L_x q=0\) and \(L_x q K=0\).
The constant contributions cancel.
Pairing gives \(\sum_i\operatorname{Tr}_H(T_i[x_i,D])=0\), so
\(\sum_i[T_i,x_i]=0\) by cyclicity against a trace-class factor.
Thus (2) implies the vanishing for every pair of vectors.

Suppose just that (4) vanishes at \(P_\Omega\) for all \(i,\xi,\eta\).
Compress \(C(A_i q\otimes P_\Omega)K=0\) to the vacuum on both outside legs of the second factor.
The compression of a product-algebra operator is its coefficient expectation by the trace vector formula.
Because the middle projection has rank one on \(H\), this gives
\[
                         E(C) A_i q E(K)=0 .
\]
Passing to supports by density of the image in its closure gives \(s(E(C))A_i q=0\).
The same least-projection argument as for \(q\) gives \(C\le s(E(C))\otimes I\).
Consequently \(C(A_i q\otimes I)=0\) for \(i>0\), and \(C L_x q=0\) now implies it also for \(i=0\).
Thus the range projection of \(L_x q\) is the amplified range projection of \(B_q\), by the two inclusions.
This also forces (4) to vanish for all \(D\).

Taking \(e=q\) makes both losses in (3) zero.
In particular the maximum is attained under (2).
Every other maximizing projection contains \(K\) and hence \(q\), proving minimality.

### Free inputs and the converse test

On the tracial Fock space for [standard semicirculars](../audits/literature/Miy22/Yin_U001.md#miy22-u001), \(s_i=\ell(e_i)+\ell(e_i)^*\).
Right creation \(D_j\) appending \(e_j\) satisfies \([s_i,D_j]=\delta_{ij}P_\Omega\), by cancellation on nonempty words and evaluation at the vacuum.
For [circulars](../audits/literature/Miy26/Yin_U005.md#miy26-u005), with \(c_i=\ell(u_i)+\ell(u_{\bar i})^*\), append \(u_{\bar j}\) instead.
For free Haar unitaries \(x_i\) in the free group model take \(D_j\) equal to minus terminal deletion of the positive generator \(j\), using the [sign check of MSY23](../audits/literature/MSY23/Yin_U005.md#msy23-u005).
Each dual operator is bounded and satisfies \([x_i,D_j]=\delta_{ij}P_\Omega\).

Such a bounded dual system implies (2).
Pair the cycle with \(V D_j W\) for arbitrary \(V,W\in\mathcal N'\).
Cyclicity gives \(\operatorname{Tr}_H(T_j V P_\Omega W)=0\).
Since both \(V\Omega\) and \(W^*\Omega\) range over dense sets by right multiplication, all matrix elements of \(T_j\) vanish.
This proves the free assertions, in particular existence of \(\beta,q_0\) for every coefficient list.
The maximization concerns only the coefficients, so (1) and (3) are now justified for every tuple.

We have proved the forward implication to (5).
If (5) holds then in (3) both losses vanish at \(q=q_0\).
Range containment with equal trace gives equality of the two range projections there.
Consequently \(C(A_i q\otimes I)=0\) for each \(i\), proving the converse.
The vacuum calculation proves the stated nonzero test by contraposition.

Suppose now that all bounded pencils have the same ranks as their semicircular evaluations.
For each pencil the two losses vanish at \(q_0\), so \(q\le q_0\).
Also
\[
                      \nu(L_x q)=n-\mathrm t(q)+\nu(L_x)
\]
because \(K\le q\).
Apply rank equality to the bounded pencil with coefficients \(A_i q\).
We obtain \(\nu(L_s q)=n-\mathrm t(q)+\nu(L_s)\), forcing \(\pi_{\ker L_s}\le q\) by restriction to \(q\).
Therefore \(q_0\le q\).
This proves (5) for every pencil from equality of ranks alone.
The reverse implication was proved above.

### The algebraic upper bound

We use the [Sylvester rank conventions of C844](Yin_C_A0844_v1.md#ranks-and-rational-charts).
In the tensor polynomial ring, or after any evaluation in a ranked algebra preserving the coefficient ranks and commutations, the factorization of \(L e\) through \(B_e\) gives
\[
                r(L)\le r(B_e)+n-\mathrm t(e)
\]
by writing \(L=L e+L(I-e)\).
For the full coefficient ring \(\mathcal U\) take \(e=q_0\).
The bound is attained by \(L_s\), proving the claim on affine matrices with no hypothesis of positivity on the competing Sylvester rank beyond its axioms.

To pass to polynomials, adjoin an unknown for every nonempty suffix of every word acting on the input column \(v\).
Start with \(v_\varnothing=v\) and impose \(v_{i w}=z_i v_w\) for each suffix.
Replace the original output by its coefficient combination of the new unknowns and \(v\).
The block of defining equations on the added unknowns is unitriangular in order of length.
Elimination with invertible block matrices gives the direct sum of the original polynomial matrix and an identity of the added size.
Every Sylvester rank therefore increases by exactly that size.
The enlarged system is affine.
This proves the greatest-rank assertion and the equivalence with the bounded-list test, using the common left unit for arbitrary affiliated coefficients in the tracial evaluations.
For circular variables the usual complex linear transformation between the two semicircular letters per index and \(c_i,c_i^*\) is invertible.
It transports the full polynomial assertion by a change of free generators.

Finally apply [C408](Yin_C_A0408_v1.md#a-uniform-formula) with all automorphisms equal to the identity and denominator bound \(b\) to \(E_0\subseteq\mathcal U\).
These rings have positive definite involution, and the tracial rank on the larger ring is faithful.
The comparison with the larger ring gives the same smallest maximizing projection in \(M_n(E_0)\).
This step does not require the coefficient normalization by a square root inside \(E_0\).
The algebraic upper bound at this projection and the same linearization give the greatest rank over \(E_0\).
Formula (1) and subtraction of the added identity sizes prove the denominator assertion.
For a group extension by a free group the more general twisted formula is already in [C408](Yin_C_A0408_v1.md#a-free-quotient).
No formula for arbitrary group relations follows from (2).

## Current assessment

[Selected decision](#decision-reviewed-largest-tensor-rank)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:41 |
| status | open |
| reason | Check the two kernel compressions, precise range of the cycle obstruction and greatest-rank comparison over both coefficient rings. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All tracial coefficient algebras, affine rank defects, trace-class cycle slices, free instances, polynomial Sylvester maximality and the discrete coefficient restriction. |
| argument | [Argument](#argument) | Affiliated supports, vacuum slices of the two kernels, bounded dual examples, a second application to the restricted pencil, block elimination and the comparison of maximizing projections. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support summands and ranks of affiliated columns. |
| dependency | [C844](Yin_C_A0844_v1.md#ranks-and-rational-charts) | Sylvester axioms and tracial matrix rank. |
| dependency | [Miy22](../audits/literature/Miy22/Yin_U001.md#miy22-u001) | Left and right creation on the full tracial Fock model. |
| dependency | [Miy26](../audits/literature/Miy26/Yin_U005.md#miy26-u005) | Circular Fock coordinates and the annihilation label. |
| dependency | [MSY23](../audits/literature/MSY23/Yin_U005.md#msy23-u005) | Bounded dual convention, tracial pairing and terminal deletion sign for the Haar generators. |
| dependency | [C408](Yin_C_A0408_v1.md#decision-reviewed-simultaneous-ranks) | Comparison with the larger ring for the additional discrete coefficient conclusion. |
| support | [AMTS26](../audits/literature/AMTS26/Yin_U001.md#amts26-u001) | Maximal trace-class cycle condition, distinguished from the finite-rank condition. |

### Decision reviewed-largest-tensor-rank

| Field | Value |
| --- | --- |
| date | 2026-12-20T06:46 |
| status | proved |
| reason | The trace-class slices of both kernel projections detect exactly the joint condition on rank and coefficient support. Testing the coefficient restriction a second time gives support equality from equality for all pencils. The resulting Sylvester upper bound works even for nontracial competitors with fixed coefficient ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All tracial coefficient algebras, affine rank defects, trace-class cycle slices, free instances, polynomial Sylvester maximality and the discrete coefficient restriction. |
| argument | [Argument](#argument) | Affiliated supports, vacuum slices of the two kernels, bounded dual examples, a second application to the restricted pencil, block elimination and the comparison of maximizing projections. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Support summands and ranks of affiliated columns. |
| dependency | [C844](Yin_C_A0844_v1.md#ranks-and-rational-charts) | Sylvester axioms and tracial matrix rank. |
| dependency | [Miy22](../audits/literature/Miy22/Yin_U001.md#miy22-u001) | Left and right creation on the full tracial Fock model. |
| dependency | [Miy26](../audits/literature/Miy26/Yin_U005.md#miy26-u005) | Circular Fock coordinates and the annihilation label. |
| dependency | [MSY23](../audits/literature/MSY23/Yin_U005.md#msy23-u005) | Bounded dual convention, tracial pairing and terminal deletion sign for the Haar generators. |
| dependency | [C408](Yin_C_A0408_v1.md#decision-reviewed-simultaneous-ranks) | Comparison with the larger ring for the additional discrete coefficient conclusion. |
| support | [AMTS26](../audits/literature/AMTS26/Yin_U001.md#amts26-u001) | Maximal trace-class cycle condition, distinguished from the finite-rank condition. |
| review | [R840](../audits/reviews/Yin_R_A0840_v1.md#finding) | Independent full check of the cycle contraction and order, trace and rank conventions, attainment, quantifiers, dual systems, linearization and discrete coefficient comparison. |
