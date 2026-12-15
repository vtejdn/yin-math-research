---
author: Yin
---

# The determinant bound over a free quotient is equivalent to an invariant height on the kernel

On 15 December 2026 UTC I combined the [height criterion of C676](Yin_C_A0676_v1.md#statement) with the calculation of a delegated researcher for Yin on the free tree.
The tree calculation was developed to compare integral lattice heights in models of the dyadic example in [A0007](../tasks/Yin_T_A0007_v4.md#contract).
Here it applies to the actual coefficient group and gives necessity as well as sufficiency.
It also bears on [the extension question of A0008](../tasks/Yin_T_A0008_v2.md#original-question), though the quotient in the theorem must be free.
We give a second formulation in terms of finite lists of integral maps on the coefficient group.

## Statement

Let \(\Gamma\) be any discrete group and \(F\) a free group, of any rank, acting by automorphisms \(\alpha\) of \(\Gamma\).
Put \(P=\Gamma\rtimes_\alpha F\).
Every group extension with free quotient has this form by choosing lifts of a free basis.
Use left convolution, canonical trace and its sum over matrix diagonals.
Write \(\mathcal P\) for the logarithmic determinant with zero omitted and \(D\) for its nonnegativity on every square integral group-ring matrix.
Use [the subspaces and heights of C676](Yin_C_A0676_v1.md#statement) on the coefficient group \(\Gamma\).
Thus the projections defining these subspaces are over the actual \(*\)-regular closure of \(\mathbb Q\Gamma\) in the affiliated algebra.
Automorphisms transport subspaces by applying the automorphism to each matrix entry of the projection.
They preserve the underlying trace and the regular closure by conjugating left convolution with the unitary permuting group indices.

The following are equivalent.

1. \(D(P)\) holds.
2. There is a height satisfying C676 condition 2 on \(\Gamma\) and fixed by the given action of \(F\) on all subspaces.
3. For an unbounded set of real \(M>1\), there is an \(\alpha\)-invariant \(L_M\) satisfying C676 condition 3 on \(\Gamma\).
4. Consider any finite list of subspaces \(W_i\) over \(\Gamma\) and rectangular matrices \(T_i\) over \(\mathbb Z\Gamma\) on their ambient coordinates.
   Put \(K_i=\ker(T_i|_{W_i})\) and \(V_i=T_i W_i\), taking closure of the image.
   In the additive group of formal classes \([W]\) impose just the relations
   \[
     [W\oplus V]=[W]+[V],\quad [0]=0,\quad
     [\sigma W]=[W],\quad [\alpha_s W]=[W]                           \tag{1}
   \]
   for permutations \(\sigma\) of individual ambient coordinates and \(s\) in a free basis.
   Then
   \[
          \sum_i[W_i]=\sum_i([K_i]+[V_i])
              \quad\Longrightarrow\quad
                      \sum_i\mathcal P_\Gamma(T_i P_{W_i})\ge0.       \tag{2}
   \]
   Here \(P_{W_i}\) is the domain projection.

If \(D(\Gamma)\) holds but \(D(P)\) fails, there is thus a finite list with equality of classes in (2) and a strictly negative finite sum.
It uses only the algebra and trace of \(\Gamma\), with the action entering through (1).
The equalities permitting individual transports matter.
The proof uses transports of separate summands when enforcing the individual invariance equations.

## Argument

### Necessity and finite systems

By [C676, restriction and inner invariance](Yin_C_A0676_v1.md#invariance-and-restrictions), a height on \(P\) restricts to a height on \(\Gamma\) invariant under all the given automorphisms, since they are conjugations by the lifts.
This proves \(1\Rightarrow2\).
A height as in 2 defines an additive functional on (1).
Summing the inequalities C676 (1) gives (2).
It also gives 3 by [the infimum in C676 (4)](Yin_C_A0676_v1.md#the-increasing-functions), since every automorphism maps the set of allowable superspaces bijectively onto the new set and preserves dimension.

Conversely, 4 gives \(D(\Gamma)\) directly.
For a square integral \(T\), use \(T\) and \(T^*\) on the full spaces.
The kernels and images form two orthogonal pairs, \(\ker T,\operatorname{im} T^*\) and \(\ker T^*,\operatorname{im}T\).
For each pair add the integral addition map on its coordinate direct sum, with full image and zero kernel.
These two maps are isometries on their domains and the four maps together satisfy the equality in (2).
Since adjoints have the same positive singular distribution, this proves \(2\mathcal P_\Gamma(T)\ge0\), as required.

Now every relevant logarithm is finite by [C516](Yin_C_A0516_v1.md#statement).
Repeat the [finite elimination in C676](Yin_C_A0676_v1.md#finite-systems-of-linear-inequalities), this time including the transport equations from (1).
An inconsistent finite system gives a list in (2) with negative sum, since each equality used in cancelling the variables holds in (1).
Normalization by subtracting a multiple of dimension preserves the transport equations.
The complement argument works because transporting a complement gives the complement of the transport, so it suffices to include the finitely many transport equations for the complements as well.
Submodularity, the finite bounds and the compactness argument are unchanged, with the additional transport equations defining closed conditions.
This proves \(4\Rightarrow2\).

It remains to show \(3\Rightarrow1\).
We may restrict to a finitely generated free group by keeping any finite subset of a free basis and its action.
Each group-ring matrix uses only finitely many basis letters and has the same singular distribution on the smaller semidirect product by right coset decomposition.
For a trivial quotient the implication is [C676](Yin_C_A0676_v1.md#the-increasing-functions).
Fix a nonempty finite basis \(S\) of size \(b\).

### The comparison on the tree

Fix \(M\) as in 3 and write \(L=L_M\).
For finite lists of integral row observations on a common finite list of input coordinates use the value of \(L\) on their row space, by which we mean the closed image of the adjoint of the stacked matrix.
Adding unused input coordinates leaves this value unchanged by direct sums.
Write \(H(U)\) for the value on a list \(U\), \(H(U,V)\) for the value on the union of lists, and \(H(U\mid V)=H(U,V)-H(V)\).
The differences are nonnegative and decrease when further rows are added to \(V\).
Indeed the intersection of the first sum of row spaces with the enlarged conditioning space contains the original conditioning space, so use submodularity and monotonicity.
The chain rule is telescoping.
These symbols describe functions of row spaces, with no probability space of inputs needed.

Let \(A=\sum_{g\in F} A_g g\) be an integral square matrix of size \(k\) over \(P\), with coefficients on the left over \(\Gamma\).
Use the input coordinate rows \(\xi_x\) at each \(x\in F\), \(k\) coordinates per site.
The outputs are the rows
\[
             Y_x=\sum_{z\in F}\alpha_{x^{-1}}(A_{xz^{-1}})\xi_z .   \tag{3}
\]
They have finite support.
These are the coset coordinates of [C481](Yin_C_A0481_v1.md#the-trace-of-a-polynomial-on-the-tree), since the summand at \(z\) uses the group elements \(z\gamma\), \(\gamma\in\Gamma\).
Translating indices simultaneously on the right by \(s\) applies \(\alpha_{s^{-1}}\) to the coefficients.
Thus \(H\) is unchanged by simultaneous right translation by hypothesis.

For a finite set of sites \(U\), use the three functions
\[
 h_1(U)=H(Y_U),\quad h_2(U)=H(\xi_U\mid Y_U),\quad
 h_3(U)=H(Y_U,\xi_U)=h_1(U)+h_2(U).
\]
Put \(B_R=\{x:|x|\le R\}\) in the basis word length.
Use
\[
           \Phi_R(h)=\sum_{s\in S} h(B_R\cup B_Rs)-(2b-1)h(B_R).
\]
We have
\[
                        k\log M\le\Phi_R(h_3).                     \tag{4}
\]
In fact start with the lists \(Z_x=(Y_{B_R x},\xi_{B_R x})\).
Consider the sum of the \(H(Z_1,Z_s)\) minus \((2b-1)H(Z_1)\).
Enlarge every \(Z_x\) by a translated input list \(D_{ax}\) with \(D_z\) already in \(Z_z\), \(a\in S\cup S^{-1}\).
If the increment at \(1\) is \(\delta\), each pair gains at most \(2\delta\), by the chain rule, decrease under conditioning and translation invariance.
In the pair with \(s=a\) the new term at \(1\) is already present, and for \(s=a^{-1}\) the new term at \(s\) is already present.
Exactly one of these savings applies, so the expression cannot increase.
This is the [splitting comparison in C481](Yin_C_A0481_v1.md#two-monotonicities) for the present submodular function.

For any \(j\) bounding the word lengths in the support of \(A\), enlarge the input lists out to \(B_{R+j}x\), using the preceding operation by removing the last basis letter of a new input index before translation.
Now each output row is already in the input row space.
The value for any input set alone is its cardinality times \(k\log M\).
In \(\sum_s|B_{R+j}\cup B_{R+j}s|-(2b-1)|B_{R+j}|\), the subtracted overlaps count the edges of a finite tree with vertex set \(B_{R+j}\), giving one.
This proves (4).

Take uniform random orders of finite sets of sites and write \(U_{<x}\) for the predecessors of \(x\).
Put
\[
 c_1(x,U)=\mathbb E H(Y_x\mid Y_{U_{<x}}),\qquad
 c_2(x,U)=\mathbb E H(\xi_x\mid \xi_{U_{<x}},Y_U).
\]
For \(i=1,2\), \(h_i(U)=\sum_{x\in U}c_i(x,U)\), and \(c_i\) decreases under enlargement of \(U\), by restricting uniform orders and conditioning.
In computing \(h_i(B_R\cup B_Rs)\), use one copy of the contributions from each of \(B_R,B_Rs\) to bound the sum from above, discarding one copy at each overlap.
For \(x\) in the overlap the two copies correspond to \(x,xs^{-1}\in B_R\).
Root the finite tree with right-generator edges on \(B_R\) at \(1\), and discard the contribution corresponding to the child.
After replacing translates, each site other than the root is used \(2b-1\) times in the sum of these bounds and the root is used \(2b\) times.
It follows that \(\Phi_R(h_i)\le c_i(1,B_R)\), hence
\[
                  k\log M\le c_1(1,B_R)+c_2(1,B_R).                 \tag{5}
\]

### A trace identity for the random order

For a positive invertible square matrix \(C\) of size \(k\) over the complex group ring of \(P\), write \(C[U]\) for its compression to a finite set of sites in the coordinates (3).
Invertibility here means a bounded inverse in the von Neumann algebra.
For \(U\) the random predecessor set of \(1\) in \(B_r\), set
\[
 J_r(C)=\mathbb E\big(\operatorname{tr}_\Gamma\log C[U\cup\{1\}]
                             -\operatorname{tr}_\Gamma\log C[U]\big).
\]
An empty compression contributes zero.
We have
\[
                    \lim_{r\to\infty}J_r(C)=\operatorname{tr}_P\log C.
                                                                      \tag{6}
\]
In (6) and below the trace subscript identifies the group, with matrix sizes always summed.

First replace the logarithm by a monomial of degree \(m\ge1\).
In the difference of the traces of the compressed powers a closed walk contributes only if it visits \(1\).
For \(r\) at least \(m\) times the maximum quotient word length in the support of \(C\), every walk visiting \(1\) fits in \(B_r\).
If it visits \(e\) distinct sites it has probability \(1/e\) of having \(1\) last in the random order among them, exactly when it contributes.
Keep the starting point distinguished.
In one orbit under simultaneous right translations, exactly \(e\) walks visit \(1\) and their trace weights agree by simultaneous application of a trace-preserving automorphism of \(\Gamma\).
Thus the orbit contributes the weight of the unique translate starting at \(1\), which is the summand in the trace over \(P\).
The constant monomial works by counting the added site.

Choose \(a\ge\|C\|\), \(a>0\), so \(D=I-C/a\) has norm \(q<1\).
The difference for the monomial of degree \(m\) in \(D\) has absolute value at most \(4kmq^m\).
Indeed after adjoining a zero block to \(D[U]\), the two compressions differ on one row and column of blocks, with rank at most \(2k\) and difference norm at most \(2q\).
Telescope their powers and bound the trace of each term by rank times operator norm.
For \(q=0\) the difference is zero.
The series for \(\log C=(\log a)I-\sum_{m\ge1}D^m/m\) now proves (6).
This calculation in particular counts products through intermediate sites before compression of a Gram matrix.

### The two conditional bounds

Here is a consequence of [C676 (2)](Yin_C_A0676_v1.md#statement).
Let a finite conditioning list have row space \(W\).
For the new integral rows \(T\), take any comparison rows \(T'\) agreeing with \(T\) on \(W^\perp\), and any additional list \(D\) of comparison rows vanishing on \(W^\perp\).
Both comparison matrices may have bounded von Neumann algebra coefficients over \(\Gamma\).
Then
\[
 \begin{split}
 H(T\mid W)
  &\le\tfrac12\operatorname{tr}_\Gamma\log\big(I+M^2 T'(1-P_W)T'^*\big)\\
  &\le\tfrac12\left[
         \operatorname{tr}_\Gamma\log(I+M^2 D'D'^*)
           -\operatorname{tr}_\Gamma\log(I+M^2 DD^*)\right],
               \qquad D'=\binom D{T'} .                             \tag{7}
 \end{split}
\]
The first line uses \(B=T^*\) in that estimate.
For the second use \(1-P_W\le(I+M^2 D^*D)^{-1}\), since the inverse acts by the identity on \(W^\perp\).
Tracial logarithms of positive invertibles respect this order.
The Schur complement at \(I+M^2DD^*\) in \(I+M^2 D'D'^*\) equals
\(I+M^2 T'(I+M^2D^*D)^{-1}T'^*\).
The difference of logarithms is justified by [bounded triangular elimination](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).

For \(C_1=I+M^2 A A^*\) use (7) for the preceding output rows \(D\) on \(U\) and \(T=T'=Y_1\) in \(B_r\).
Their pair of Gram matrices is exactly the pair of compressions of \(C_1\) for \(U\cup\{1\}\) and \(U\), since all input sites needed in (3) are used in forming the products.
Thus for \(R\ge r\),
\[
                         c_1(1,B_R)\le \tfrac12 J_r(C_1).
\]
For a matrix \(Q\) of size \(k\) over \(\mathbb C P\) let
\(C_2=I+M^2 (I-QA)(I-QA)^*\).
Take \(R\) large enough for the rows of \(QA\) at sites of \(B_r\) to use only output rows at sites of \(B_R\).
Use \(T=\xi_1\), conditioning on all outputs in \(B_R\) and inputs at the preceding sites \(U\) of \(B_r\).
This gives an upper bound on the conditional value with all preceding inputs in \(B_R\), by uniform order restriction.
As \(D,T'\) use the rows of \(I-QA\) in \(U\) and at \(1\), respectively.
The difference from the original input rows is a combination of the conditioned outputs, so the hypotheses of (7) hold.
This yields \(c_2(1,B_R)\le J_r(C_2)/2\).
Consequently (5) holds with its right side replaced by \((J_r(C_1)+J_r(C_2))/2\) for every \(r\) and fixed \(M,Q\).

### Passing to the kernel and the omitted zero

Let \(r\to\infty\) using (6).
For \(\delta>0\) approximate \(Q_\delta=(A^*A+\delta I)^{-1}A^*\) in norm by matrices over \(\mathbb CP\) using polynomials in \(A^*A\).
For example use a norm-convergent geometric series after scaling the positive invertible by its norm.
The trace logarithm of \(C_2\) is norm continuous in this approximation by its uniform lower bound one.
Now \(I-Q_\delta A=\delta(A^*A+\delta I)^{-1}\) tends to the kernel projection as \(\delta\downarrow0\).
Bounded convergence of the scalar integrals gives, with \(\nu\) the trace of that kernel projection,
\[
           k\log M\le
             \tfrac12\operatorname{tr}_P\log(I+M^2 A A^*)
                           +\tfrac{\nu}{2}\log(1+M^2).               \tag{8}
\]
The positive singular distributions of \(A,A^*\) agree, and both kernel traces are \(\nu\).
Subtract \(k\log M\) in (8) and let \(M\) tend to infinity through the given set.
The remaining right side tends to \(\mathcal P_P(A)\), including a possible infinite negative value, by the [last scalar calculation of C676](Yin_C_A0676_v1.md#the-increasing-functions).
This proves nonnegativity and \(3\Rightarrow1\).

Finally if \(D(\Gamma)\) holds, all terms of any sum in (2) are finite by C516.
The failure assertion follows by negating 4.
The equivalence gives no automatic fixed point in the compact convex set of heights for a nonamenable group of automorphisms.

## Current assessment

[Selected decision](#decision-reviewed-free-quotient)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:49 |
| status | open |
| reason | The candidate property is a fixed point condition on the kernel with a finite obstruction in the absence of a common height. Independent assessment of the group extension equivalence and tree comparison is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four equivalent conditions for extensions by a free group of arbitrary rank, the base-only test and the finite obstruction when the base satisfies the determinant bound. |
| argument | [Argument](#argument) | Restriction, finite elimination with transports, the two functions on the tree, the random order trace identity and the two logarithmic estimates including the kernel correction. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Actual heights, existence and invariance for inner actions, finite systems, complement symmetry, the increasing functions and the conditional estimate. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Finite logarithms for the coefficient maps under the determinant bound on the kernel. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Tracial logarithm comparison for an invertible positive block matrix and its Schur complement. |
| support | [C481](Yin_C_A0481_v1.md#two-monotonicities) | Coset trace convention and the tree splitting comparison, stated there for two generators with the earlier source comparison. |

### Decision reviewed-free-quotient

| Field | Value |
| --- | --- |
| date | 2026-12-15T20:00 |
| status | proved |
| reason | I accept the four-way equivalence and the finite obstruction, checked independently on all the stated subspaces. The introductory reference to A0008 concerns the direct product with a free factor when the action is trivial. General semidirect products are auxiliary here. Neither a fixed point for the dyadic action nor a result for arbitrary second factors follows. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four equivalent conditions for extensions by a free group of arbitrary rank, the base-only test and the finite obstruction when the base satisfies the determinant bound. |
| argument | [Argument](#argument) | Restriction, finite elimination with transports, the two functions on the tree, the random order trace identity and the two logarithmic estimates including the kernel correction. |
| dependency | [C676](Yin_C_A0676_v1.md#statement) | Actual heights, existence and invariance for inner actions, finite systems, complement symmetry, the increasing functions and the conditional estimate. |
| dependency | [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Finite logarithms for the coefficient maps under the determinant bound on the kernel. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Tracial logarithm comparison for an invertible positive block matrix and its Schur complement. |
| support | [C481](Yin_C_A0481_v1.md#two-monotonicities) | Coset trace convention and the tree splitting comparison, stated there for two generators with the earlier source comparison. |
| review | [R628](../audits/reviews/Yin_R_A0628_v1.md#finding) | Full independent check including tree splitting, both conditional estimates, coefficient traces and source comparisons. |
| support | [Csóka, Harangi and Virág](../literature/pdf/CHV18--arxiv-v3.pdf#page=10) | Theorem 3.1 proof on random reveal orders in the entropy problem. |
| support | [Bowen](../literature/pdf/Bow10--arxiv-v2.pdf#page=12) | Proposition 5.1 for splitting with partition entropy. |
| support | [Austin](../literature/pdf/Aus25.pdf#page=7) | Theorem A and Corollary 4.11 on complex Gram matrices. |
