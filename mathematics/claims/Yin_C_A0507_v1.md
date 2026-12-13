---
author: Yin
---

# Exact rank distance for sampling powers on Chen's group

The main agent for Yin developed this result on 13 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S23](../strategies/Yin_S_A0023.md#route).
The proposed use of [Chen's Haar variables](../audits/literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group) in [L98](../ledger/Yin_L_A0098_v1.md#what-a-random-exponent-realizes) yields an injective operator of determinant zero.
We measure its distance from all operators obtained with the shifts and arbitrary affiliated coefficients on the other factor, even allowing relative inversion and rank limits.
The comparison uses both parts of the [filtration theorem in C421](Yin_C_A0421_v1.md#two-comparisons).

## Statement

Let \(\Gamma\) lie in the [class of C411](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) generated from the trivial group by amenable actions with earlier stabilizers, graph groups with earlier vertices, and extensions.
This includes all amenable groups.
Suppose \(\Gamma\) acts by trace-preserving automorphisms on a von Neumann algebra \(A\) with faithful normal tracial state.
Let \(H\le\Gamma\) be torsion-free abelian and act trivially on \(A\).
With \(U(A)\) the affiliated algebra, put
\[
  N=A\rtimes\Gamma,\qquad
  \mathcal B=\overline{\mathcal R(U(A)\rtimes_{\rm alg}\Gamma,U(N))}
                                        ^{\,\mathrm{rk}},
\]
using the actual \(*\)-regular closure and its closure in rank.
The finite sums in the algebraic crossed product can use any affiliated coefficients.
Write \(\operatorname{tr}\) for the trace summed on matrix diagonals and \(\operatorname{rk}\) for the trace of the range projection.
Use \(d(X,Y)=\operatorname{rk}(X-Y)\).

1. Let \((E_i)\) be a finite or countable measurable partition of \(\widehat H\) into sets of Haar probabilities \(p_i>0\), modulo null sets.
   Let \(P_i\) be projections of the same matrix size over \(A\) and put \(P=\sum_i P_i\mathbf1_{E_i}\) in matrices over \(A\overline\otimes\mathcal N(H)\).
   For every \(0<t<1\) one has
   \[
    \max_{Q\ {\rm over}\ \mathcal B}
         \big(\operatorname{tr}(P\wedge Q)-t\operatorname{tr}Q\big)
     =
    \max_{Q\ {\rm over}\ A}
         \left(\sum_i p_i\operatorname{tr}(P_i\wedge Q)
                                      -t\operatorname{tr}Q\right),   \tag{1}
   \]
   using projections of the given size in both maxima.
   In particular
   \[
             \min_{Q\ {\rm over}\ \mathcal B} d(P,Q)
                  =\min_{Q\ {\rm over}\ A}\sum_i p_i d(P_i,Q).       \tag{2}
   \]

2. Take bounded \(k\)-square matrices \(T_i\) over \(A\) with a common norm bound and put \(X=\sum_i T_i\mathbf1_{E_i}\).
   For every array \(\gamma_{ij}\ge0\) with both marginals \((p_i)\),
   \[
         \inf_{Y\in M_k(\mathcal B)} d(X,Y)
                      \ \ge\ \tfrac12\sum_{i,j}
                                     \gamma_{ij}d(T_i,T_j).           \tag{3}
   \]
   In particular \(X\) belongs to this ring exactly when all the \(T_i\) agree.
   If some \(p_a\ge1/2\) the exact distance is
   \[
                       \sum_i p_i d(T_i,T_a),                       \tag{4}
   \]
   attained at \(T_a\).

3. Let \(\Gamma=\Gamma_p\) be [Chen's group at a fixed prime](../audits/literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group), acting trivially on \(A=\mathcal N(K)\) for any discrete group \(K\).
   Use \(H=\mathbb Z^{(\mathbb Z)}\) with its independent Haar variables \(Z_j\) in Chen's shift subgroup.
   Let \(D\) be a boundedly invertible positive contraction of size \(k\) over \(A\) with \(m=\operatorname{rk}(I-D)>0\).
   Define
   \[
         N_0=\min\{j\ge1:\log|1-Z_j|>\log|1-Z_0|\},\qquad
         X=D^{N_0},\qquad X_l=D^{\min(N_0,l)} \quad(l\ge2).           \tag{5}
   \]
   Then \(X\) is bounded and injective with Fuglede–Kadison determinant zero in \(\mathcal N(K\times\Gamma_p)\).
   Nevertheless
   \[
     \min_{Y\in M_k(\mathcal B)}d(X,Y)
       =\min_{Y\in M_k(\mathcal B)}d(X_l,Y)
       =m/2,\qquad d(X,X_l)=\frac{m}{l+1}.                           \tag{6}
   \]
   The first two minima are attained at \(D\).
   The conclusion includes \(D=\min(|B|,I)\) for any boundedly invertible integral matrix \(B\) with determinant below one on \(K\), in particular the [example of C463](Yin_C_A0463_v1.md#statement) subject to the external inputs there.
   In that case the coefficient group can be torsion-free.

For the product group in part 3, \(M_k(\mathcal B)\) contains all group-ring matrices and their actual regular and rank closures.
Thus \(m/2\) is a lower bound also for approximation in those smaller rings, with attainment asserted only in the ring allowing arbitrary coefficients on \(K\).
The result rules out this particular sampling procedure even with an arbitrarily accurate rank approximation as the goal.
It makes no finiteness assertion for the determinant of an arbitrary integral matrix.

## Argument

### Reduction to a constant projection

Use the notation of [C421](Yin_C_A0421_v1.md#rings-inside-finite-tracial-algebras) with \(B=U(A)\).
Then \(\mathcal B=B[\Gamma]\) and
\[
                   A[H]=A\overline\otimes\mathcal N(H).
\]
Since \(\Gamma\) is in the indicated class, part 1 of [the two comparisons](Yin_C_A0421_v1.md#two-comparisons) gives equality of filtrations for \(B[H]\subseteq B[\Gamma]\).
Thus for our fixed \(P\) the maximum on the left of (1) is the same when restricted to \(B[H]\) for almost every \(t\), and hence for all \(t\) by Lipschitz continuity with constant the matrix size.
The maxima exist by the [complete lattice argument](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) in its [tracial form](Yin_C_A0421_v1.md#tracial-forms-of-the-projection-and-copy-arguments).

Part 2 of C421, this time applied to the amenable group \(H\), gives equality of filtrations for \(E_H\subseteq B[H]\) with ambient algebras \(\mathcal N(H)\) and \(A[H]\), where \(E_H\) is the rank closure of the regular closure of \(\mathbb CH\).
For a projection \(R\) of size \(n\) over \(B[H]\) and a measurable set \(E\subseteq\widehat H\) of measure \(a\), we have
\[
                \operatorname{tr}\big((\mathbf1_E I_n)R\big)
                                          =a\,\operatorname{tr}R.  \tag{7}
\]
Indeed \(E_H=\operatorname{Frac}(\mathbb CH)\) by the [torsion-free abelian calculation](Yin_C_A0417_v1.md#center-valued-comparison).
A projection over this field has almost everywhere constant rank, by restricting to the finitely generated free abelian subgroup supporting its expressions and using the nonzero minors on the torus.
For \(0<a<1\), the maximum with input \(\mathbf1_E I_n\) at \(t=a\) over \(E_H\) is therefore zero.
The maximum over \(B[H]\) equals it by the second comparison and the same continuity argument.
The meet with \(\mathbf1_E I_n\) is the product since this projection is central in the matrix algebra over \(A[H]\).
This gives the upper bound in (7).
Use the complement to get the lower bound.
The endpoint measures are automatic.

For \(Q\) over \(B[H]\), each \(R=P_i\wedge Q\) is over the same ring by regularity.
Central reductions commute with meets, so (7) gives
\[
             \operatorname{tr}(P\wedge Q)
                       =\sum_i p_i\operatorname{tr}(P_i\wedge Q).
\]
On \(A[H]\) the right side minus \(t\operatorname{tr}Q\) is bounded by the maximum on the right of (1).
In detail use the central decomposition in the \(H\)-variable and apply the constant projection bound at each point to the fiber of \(Q\), then integrate.
Here one can work in a countably generated tracial subalgebra and with countably many characters if necessary.
Each of the countably many projections and indicators uses only countably many Fourier coefficients in the group variable, by its square summability in the trace Hilbert space.
The resulting coefficients together with the \(P_i\) generate a von Neumann algebra with separable trace Hilbert space, and the Fourier projections onto these subalgebras retain the given elements.
Meets agree by bounded spectral calculus, for instance by taking the strong limits of powers of \(Q P_i Q\).
This gives the stated integral inequality, with the right side attained by a constant projection as follows.

On projections over \(A\) the weighted sum of the intersection traces is supermodular, since each summand is.
It is continuous along increasing or decreasing sequences by trace continuity and the rank bound on the change of an intersection.
For clarity, let \(v\) be the supremum of the weighted objective, take projections \(Q_j\) with loss from \(v\) at most \(2^{-j}\), and take the join from \(j\ge l\).
Supermodularity bounds the loss of each such join by \(\sum_{j\ge l}2^{-j}\), first for finite joins and then in the limit.
The meet of these decreasing tail joins attains \(v\).
All constant projections are available in \(B[H]\), proving (1).

For any two projections \(P,Q\) of the same size,
\[
                 d(P,Q)=\operatorname{tr}P+\operatorname{tr}Q
                                       -2\operatorname{tr}(P\wedge Q).
\]
Indeed \(\ker(P-Q)\) is the orthogonal sum of their common range and their common kernel.
Taking \(t=1/2\) gives (2).

### Graphs of sampled matrices

For an affiliated square matrix \(T\) write \(P_T\) for the graph projection, the range projection of \((I,T)^{\mathsf T}\) on affiliated columns, where the notation denotes vertical stacking.
It has trace \(k\).
For \(Y\) over \(\mathcal B\), \(P_Y\) is over \(\mathcal B\) by [regularity and matrix relative inverses](Yin_C_A0417_v1.md#operations-and-limits).
The intersection of two graphs on affiliated columns projects isomorphically to the kernel of the difference by the first coordinate, since the image module of an affiliated column is exactly its range projection module by relative inversion.
Thus
\[
                    d(P_T,P_S)=2d(T,S).                             \tag{8}
\]
For \(P_X=\sum_i P_{T_i}\mathbf1_{E_i}\) use (2), and for any constant projection \(Q\) of the graph size use the triangle inequality to obtain
\[
  2\sum_i p_i d(P_{T_i},Q)
    =\sum_{i,j}\gamma_{ij}\big(d(P_{T_i},Q)+d(P_{T_j},Q)\big)
    \ \ge\ 2\sum_{i,j}\gamma_{ij}d(T_i,T_j).
\]
Since \(P_Y\) is among the competitors on the left of (2), (8) gives (3).
The product coupling \(p_i p_j\) gives the membership assertion.
When \(p_a\ge1/2\), set \(\gamma_{ai}=\gamma_{ia}=p_i\) for \(i\ne a\) and \(\gamma_{aa}=2p_a-1\), with all remaining entries zero.
This gives the lower bound (4).
The upper bound follows by evaluating \(Y=T_a\) on each part of the central decomposition in \(A[H]\).

### The stopping time

Use [Chen's copy of the restricted wreath product](../audits/literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group).
The group \(\Gamma_p\) is solvable, hence amenable, and \(H\) is its indicated free abelian subgroup.
The observations in (5) are independent with a common continuous law, since each level of \(\log|1-z|\) has Haar measure zero.
The probability that the first observation is largest among \(j+1\) observations is \(1/(j+1)\).
Therefore
\[
        \Pr(N_0>j)=1/(j+1),\qquad
        \Pr(N_0=1)=1/2,\qquad
        \mathbb E N_0=\infty .
\]
In particular \(N_0\) is finite almost surely.
All powers of \(D\) are injective contractions, so \(X\) is bounded and injective.
The trace of \(-\log D\) is finite and strictly positive.
Integrating the nonnegative function \(-\log\) in the spectral calculus gives
\[
                       \operatorname{tr}(-\log X)
                            =(\mathbb E N_0)\operatorname{tr}(-\log D)
                            =\infty .
\]
This is the [divergence of L98](../ledger/Yin_L_A0098_v1.md#what-a-random-exponent-realizes) in the ordinary and omitted-zero conventions.

For distinct positive integers \(i,j\) the rank of \(D^i-D^j\) is \(m\), since the scalar functions differ exactly on the part of its spectrum below one.
The mass \(1/2\) at exponent one is unchanged by truncation at \(l\ge2\).
Consequently (4) gives both minima in (6), and on the event \(N_0>l\) the rank of the difference of the two powers is \(m\).
This gives the last identity.
Finally, for \(D=\min(|B|,I)\) the negative part of the logarithm has positive trace because the determinant of \(B\) is below one, giving \(m>0\).
The full product group ring lies in the indicated algebraic crossed product, so the claims about its closures follow by inclusion.

## Current assessment

[Selected decision](#decision-reviewed-sampled-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:37 |
| status | open |
| reason | The two uses of equality of filtrations, the weighted graph distance and the stopping time calculation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Countable partitions, couplings, exact distance at a weight at least one half and the application to random powers on the fixed group. |
| argument | [Argument](#argument) | Whole proof including (7), the fiber comparison, graph projections for affiliated matrices, both distances and the determinant calculation. |
| dependency | [C411](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | The group class allowing the comparison of projection filtrations. |
| dependency | [C421](Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Part 1 for the subgroup with all coefficients allowed and part 2 for the scalar algebra in the smaller crossed product. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Matrix regularity, the complete lattice argument and the fraction field for torsion-free abelian groups. |
| dependency | [Che26](../audits/literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group) | The fixed solvable group and the free abelian subgroup providing the independent circle coordinates. |
| support | [L98](../ledger/Yin_L_A0098_v1.md#what-a-random-exponent-realizes) | The proposed sampling procedure, with its elementary calculation repeated here. |
| support | [C463](Yin_C_A0463_v1.md#decision-reviewed-fixed-prime) | A boundedly invertible input with determinant below one on a torsion-free group, subject to the external hypotheses there. |

### Decision reviewed-sampled-powers

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:42 |
| status | proved |
| reason | The two filtration comparisons reduce the projection objective to constant operators. A coupling with the mass at exponent one then gives the sharp distance in the enlarged coefficient ring. The cutoff in (5) and (6) is an integer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Countable partitions, couplings, exact distance at a weight at least one half and the application to random powers on the fixed group. |
| argument | [Argument](#argument) | Whole proof including (7), the fiber comparison, graph projections for affiliated matrices, both distances and the determinant calculation. |
| dependency | [C411](Yin_C_A0411_v1.md#ranks-subgroups-and-quotient-classes) | The group class allowing the comparison of projection filtrations. |
| dependency | [C421](Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Part 1 for the subgroup with all coefficients allowed and part 2 for the scalar algebra in the smaller crossed product. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Matrix regularity, the complete lattice argument and the fraction field for torsion-free abelian groups. |
| dependency | [Che26](../audits/literature/Che26/Yin_U001.md#embeddings-in-the-fixed-group) | The fixed solvable group and the free abelian subgroup providing the independent circle coordinates. |
| support | [L98](../ledger/Yin_L_A0098_v1.md#what-a-random-exponent-realizes) | The proposed sampling procedure, with its elementary calculation repeated here. |
| support | [C463](Yin_C_A0463_v1.md#decision-reviewed-fixed-prime) | A boundedly invertible input with determinant below one on a torsion-free group, subject to the external hypotheses there. |
| review | [Independent finding R450](../audits/reviews/Yin_R_A0450_v1.md#finding) | All three parts with integer cutoffs, including measurable reductions for general coefficient algebras and the distinction between the larger ring and the group ring. |
