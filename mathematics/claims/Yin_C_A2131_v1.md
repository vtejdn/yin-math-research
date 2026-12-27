---
author: Yin
---

# Lifting the Fourier support of a kernel and measuring the loss in the logarithm

Fix any lift of a group-ring matrix to a free group.
We test the actual support of each column of its kernel projection downstairs.
When two input sites contribute to the same output site, they prescribe a transition between their lifts.
If these transitions agree on closed walks in the support, the matrix has the free rank and its kernel projection belongs to the actual division closure.
We quantify the loss when the test fails.
The same walks give a variational formula for the difference between two omitted-zero logarithms, allowing one to choose a different support at every scale.

I obtained the proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The [block method of C2103](Yin_C_A2103_v1.md#statement) tests a forest on the whole incidence structure.
Here we may delete all the input sites outside a single observed column support, with different deletions for different columns.
The matrix can be singular, the group can have torsion and the supports can be infinite.

## Statement

Take a countable group \(G\), a free group \(F\) of at most countable rank and an epimorphism \(\pi:F\to G\).
Use finite rectangular complex group-ring matrices
\[
           A_F\in M_{a,b}(\mathbb CF),\qquad A_G=\pi A_F .
\]
Use the collected term list of \(A_G\), lifting each of its nonzero terms once with unchanged coefficient to form \(A_F\).
Thus within any one position distinct listed terms have distinct projected labels.
A term of label \(w\in F\) in position \((i,j)\) acts by left translation by \(w\) upstairs and \(g=\pi w\) downstairs.
Use the regular trace \(\mathrm t\) summed on matrix diagonals, rank of the closed image, and \(D_H\) the division closure of \(\mathbb CH\) in the affiliated algebra for \(H=F,G\).
For \(b\)-square matrices use
\[
       \|Y\|_2^2=\mathrm t(Y^*Y)
                  =\sum_{j,\alpha=1}^b\sum_{x\in H}|Y_{j\alpha}(x)|^2
\]
on the corresponding Hilbert space of Fourier coefficients.
The identity matrix \(I\) represents the trace functional there.
Write \(E_H=\pi_{\ker A_H}\), \(h_H=\mathrm t E_H\) and
\[
       \delta=h_G-h_F
               =\operatorname{rk}_F A_F-\operatorname{rk}_G A_G .
\]

### The closed walks

For each column \(\alpha\) of a \(b\)-square matrix specify an arbitrary subset \(S_\alpha\) of the input sites \((j,x)\), with \(1\le j\le b\) and \(x\in G\).
Use a separate graph for this column.
Join sites \((j,x),(l,y)\) in \(S_\alpha\) for each pair of terms \(w,w'\) at \((i,j),(i,l)\) such that
\[
          (\pi w)x=(\pi w')y .
\]
Include loops, multiple edges and the reverse direction.
A step in this order acts by left multiplication by \(w'^{-1}w\) in \(F\).
Require the composite multiplier on **every finite closed walk** to be the identity in \(F\).
We call the list \(S=(S_\alpha)\) admissible for this lift if this holds for every column.

For each such list there are lifts of its sites
\[
     (j,x)\longmapsto(j,\widetilde x),\qquad
           \pi\widetilde x=x,\qquad
               w\widetilde x=w'\widetilde y                          \tag{1}
\]
on every indicated pair.
The choices can depend on \(j,\alpha\).
Require \(\widetilde e=e\) for the site \((\alpha,e)\) if it is included in column \(\alpha\).
Let \(\widetilde S\) denote any such choices.
When a matrix is said to have admissible support we mean its actual Fourier support by column, which is equivalent to containment in an admissible list.

### Kernel and logarithm

For \(H=G,F\) put \(R_H(s)=(I+e^{2s}A_H^*A_H)^{-1}\), \(s\in\mathbb R\).
Consider the following errors in a positive quadratic form,
\[
  \eta_H(s)=\inf_Y
        \left(\|Y-R_H(s)\|_2^2
            +e^{2s}\|A_H(Y-R_H(s))\|_2^2\right).                    \tag{2}
\]
On \(G\) use every square summable \(b\)-square matrix with admissible support.
On \(F\) use all square summable matrices supported on any \(\widetilde S\) from (1).
The support can be chosen separately at each \(s\).
Equivalently in (2) one can use only finite supports.
Then
\[
 \begin{split}
 \lim_{s\to\infty}\eta_G(s)
    &=\min_{\substack{A_GY=0\\Y\ \mathrm{of\ admissible\ support}}}
                                     \|E_G-Y\|_2^2\\
    &\ge\delta\ge
          \lceil\operatorname{rk}_G A_G\rceil-\operatorname{rk}_G A_G .
                                                                    \tag{3}
 \end{split}
\]
The minimum is on square summable matrices.
In particular if \(E_G\) has admissible support then the ranks are equal integers, and both support projections of \(A_G\), its kernel projection and the relative inverse \(A_G^\dagger\) have entries in \(D_G\).
Thus if either integrality or rationality fails, **every** choice of free lift has a finite closed walk with a nonidentity multiplier in at least one column support.
If \(A_F\) is injective there cannot even be a nonzero square summable kernel column of \(A_G\) on such an admissible support.

Write \(\mathcal P_H\) for the logarithmic Fuglede–Kadison determinant omitting zero.
One has the equivalence
\[
 \int_{\mathbb R}\eta_G(s)\,ds<\infty
   \quad\Longleftrightarrow\quad
 \left\{\begin{array}{l}
  E_G\text{ has admissible support},\\
  \mathcal P_G(A_G)>-\infty .
 \end{array}\right.                                                 \tag{4}
\]
In fact whenever \(E_G\) has admissible support, including every injective input,
\[
 \int_{\mathbb R}\eta_F(s)\,ds<\infty,\qquad
 \mathcal P_G(A_G)=\mathcal P_F(A_F)
                 +\int_{\mathbb R}\eta_F(s)\,ds
                 -\int_{\mathbb R}\eta_G(s)\,ds .                    \tag{5}
\]
This is an extended identity with only the final integral possibly infinite.
In particular if \(A_F\) is integral then
\[
                   \mathcal P_G(A_G)\ge
                             -\int_{\mathbb R}\eta_G(s)\,ds          \tag{6}
\]
without needing any separate rank test.
In using this lower bound, a choice of \(Y\) on each scale supplies an upper bound on the cost in (2).
It suffices to bound the cost by a measurable integrable function of the scale, even if the choices are not measurable.
Zero cost follows if \(R_G(s)\) has admissible support at every scale.
These assertions give no automatic estimate on the cost of the deletions.

### A choice using one free letter per term

One can always choose distinct free basis letters for all the terms of a group-ring matrix, allowing extra letters to ensure surjectivity.
For that lift form for each \(\alpha\) the ordinary bipartite graph between \(S_\alpha\) and its output neighbors, with one edge for each term at each site.
Then admissibility means exactly that these graphs are forests.
Parallel edges count as a cycle.
In this case (2) uses only deletion of input sites to leave forests.

## Argument

### Lifting and rank

On each connected component choose a preimage in \(F\) of the group label of one site, starting with \((\alpha,e)\) and the identity if present.
Use the prescribed multipliers on paths to define all the other preimages.
They project correctly, and the closed walk condition gives path independence.
Conversely (1) forces the closed walk condition by cancellation on the right.
This works also on infinite components since connectivity uses finite paths.
In particular admissibility is inherited by subsets, and it suffices to check all finite subsets.

Transport \(Y\) to \(\widetilde Y\) on the lifted sites with identical coefficients.
For finite support this gives
\[
  \mathrm t \widetilde Y=\mathrm tY,\qquad
  \|\widetilde Y\|_2=\|Y\|_2,\qquad
                    \|A_F\widetilde Y\|_2=\|A_GY\|_2 .              \tag{7}
\]
Indeed on any fixed output row of a given column, terms at lifted sites have the same output position exactly when their projections have the same output position.
The forward implication follows by projection and the reverse is (1).
The trace equality uses the normalized site at the identity and the impossibility of projecting \(e\) elsewhere.
All three equalities pass to square summable matrices by truncation, since \(A_H\) is bounded.
Conversely any coefficients on these lifted sites can be used downstairs.
This proves the assertion on an injective \(A_F\), taking one nonzero column in a square matrix with all other columns zero if necessary.

The free integer upper bound
\[
                \operatorname{rk}_G A_G\le\operatorname{rk}_F A_F
                                    \in\mathbb Z                    \tag{8}
\]
and the rationality conclusion at equality are the [algebraic argument of C2126 (7)–(8)](Yin_C_A2126_v1.md#the-algebraic-upper-bound-and-equality).
Here it uses no random presentation.
Indeed use only the finitely many basis letters occurring in \(A_F\) and their projections, preserving ranks and rational operations on right cosets.
Realize the Laurent word matrix by a polynomial border with an invertible pivot of size \(l\) in both evaluations, using [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
The border factors over the polynomial algebra through \(l+\operatorname{rk}_F A_F\) columns, so its substituted rank gives (8) after subtracting \(l\).
Equality makes the first factor injective and the second \(V\) surjective on affiliated columns in the substituted border.
The kernel projection is \(I-V^*(VV^*)^{-1}V\), interpreted as \(I\) for zero intermediate size.
Use [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic) for rational Gram inversion, invariance under the rational elimination operations on the border and recovery of the relative inverse and both support projections.
The conclusion holds in the actual \(D_G\) by the same coset inclusion.

### The variational maximum

Use the real functional
\[
      J_{H,s}(Y)=2\Re\mathrm t Y-\|Y\|_2^2-e^{2s}\|A_HY\|_2^2 .
\]
Completing the square at \(R_H(s)\), whose image by \(I+e^{2s}A_H^*A_H\) is \(I\), gives
\[
                \mathrm t R_H(s)-\eta_H(s)
                         =\sup_Y J_{H,s}(Y)=:m(s),                 \tag{9}
\]
using the respective supports in (2).
By (7) the two suprema are the same.
Finite restrictions suffice by continuity.
In particular \(\eta_H\) is measurable since \(m(s)\) is a decreasing function, bounded between zero and \(b\).
For \(s\le0\) the identity is allowed on both sides.
At each column its only input site is \((\alpha,e)\).
It has no inconsistent loop because terms in the same position have distinct projected labels.
Testing the identity in (9) gives
\[
           0\le\eta_H(s)\le b-J_{H,s}(I)=e^{2s}\|A_H\|_2^2 .
                                                                    \tag{10}
\]

Put \(J_0(Y)=2\Re\mathrm t Y-\|Y\|_2^2\).
As \(s\to+\infty\), \(m(s)\) tends to the **maximum** of \(J_0\) on admissibly supported \(Y\) with \(A_GY=0\).
Testing any such \(Y\) gives the lower bound on the limit.
For the other direction choose \(s_j\to+\infty\) and matrices \(Y_j\) on the \(G\) side within \(1/j\) of the supremum.
From \(J_{G,s_j}(Y_j)\ge-1\) and
\[
       J_{G,s_j}(Y_j)=b-\|Y_j-I\|_2^2-e^{2s_j}\|A_GY_j\|_2^2
\]
these matrices are bounded in Hilbert norm and \(A_GY_j\to0\).
Take a weakly convergent subsequence with limit \(Y\).
Then \(A_GY=0\).
Every finite subset of its nonzero Fourier positions occurs eventually among the nonzero positions of the subsequence, by coordinatewise convergence.
Thus its supports pass every closed walk test.
Weak upper semicontinuity of \(J_0\) gives \(J_0(Y)\ge\lim_{s\to\infty}m(s)\), proving the claim.

On these kernel matrices \(E_GY=Y\), so
\[
                        J_0(Y)=h_G-\|E_G-Y\|_2^2 .
\]
The right sides of (9) are bounded above by \(\mathrm t R_F(s)\) since \(\eta_F\ge0\).
The traces \(\mathrm t R_H(s)\) decrease to \(h_H\) by the spectral theorem.
Hence (9) gives (3) by (8).
Vanishing of the limit in (3) is equivalent to admissibility of the support of \(E_G\), since the minimum is attained.
In this case equality holds in (8) and the matrix consequences follow.

### Integrating across scales

If the support of \(E_G\) is admissible, \(m(s)\ge h_G=h_F\) for all \(s\) by testing \(E_G\).
Thus
\[
        0\le \eta_F(s)\le \mathrm t R_F(s)-h_F .
\]
The right side is integrable over \(s\ge0\).
Indeed the contribution of a positive singular value \(x\) to its integral is
\(\tfrac12\log(1+x^{-2})\), integrable by the [free group power estimate of C1740 (1)](Yin_C_A1740_v1.md#statement), including the vacuous case of rank zero.
Together with (10) this gives the first assertion of (5).

Put \(L_H(s)=\tfrac12\mathrm t\log(I+e^{2s}A_H^*A_H)\).
It tends to zero as \(s\to-\infty\), and its derivative is \(b-\mathrm t R_H(s)\) by scalar differentiation with bounded derivative.
Thus (9) and (10) give
\[
                 L_G(s)-L_F(s)
                   =\int_{-\infty}^s(\eta_F(v)-\eta_G(v))\,dv .
\]
Subtract \(s\operatorname{rk}_H A_H\) on the respective sides, which does not change the difference under the present rank equality.
Each corrected value is the integral over **positive** singular values of \(\tfrac12\log(x^2+e^{-2s})\).
It decreases to \(\mathcal P_H(A_H)\) by monotone convergence after subtraction from its value at zero.
This proves (5), and then (4) follows since a nonadmissible kernel has positive limiting cost by (3).
Use [the free determinant sign](Yin_C_A2111_v1.md#the-three-matrix-questions) in (5) for integral data.
If the cost on \(G\) is infinite, (6) holds in the extended sense without using (5).

### The incidence forest

For a distinct free letter per term, expand each graph step into its two bipartite edges.
A closed walk in a forest reduces to the empty walk by deleting adjacent backtracks, so its multiplier is trivial.
Conversely a cycle without backtracking gives a nonempty reduced word.
Indeed at any site the same term can be traversed in reverse at the next step only by reversing the very edge just used, since translation at that term is bijective.
Thus the alternating positive and negative letters cannot cancel.
This proves the last assertion and applies independently to each observed column.

## Current assessment

[Selected decision](#decision-reviewed-support-walks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:25 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The closed walk and forest tests, support lifts (1), the limit and minimum in (3), the kernel and relative inverse implications, (4)–(6) and their exact quantifiers. |
| argument | [Argument](#argument) | Componentwise lifts, free upper rank and equality, Hilbert space comparison, weak limit, integration and the independent letter case. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | The argument of (7)–(8) for an arbitrary free matrix and its substitution, including the equality case only. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free integer ranks and polynomial factorization with Laurent pivots. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational kernel transport, Gram inverses and relative inverse recovery. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Free positive singular tail of power type for a fixed complex matrix. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | The integral determinant sign over free groups. |
| support | [C2103](Yin_C_A2103_v1.md#statement) | Comparison with a forest of blocks imposed on the whole operator. |

### Decision reviewed-support-walks

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:29 |
| status | proved |
| reason | I accept the support test, the minimum and the extended logarithmic comparison. The choices in the quadratic form may change with the scale, and the identity test there uses the collected list downstairs. The free side supplies an upper rank and the actual rationality assertion at equality. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The closed walk and forest tests, support lifts (1), the limit and minimum in (3), the kernel and relative inverse implications, (4)–(6) and their exact quantifiers. |
| argument | [Argument](#argument) | Componentwise lifts, free upper rank and equality, Hilbert space comparison, weak limit, integration and the independent letter case. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | The argument of (7)–(8) for an arbitrary free matrix and its substitution, including the equality case only. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free integer ranks and polynomial factorization with Laurent pivots. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational kernel transport, Gram inverses and relative inverse recovery. |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Free positive singular tail of power type for a fixed complex matrix. |
| dependency | [C2111](Yin_C_A2111_v1.md#decision-reviewed-adaptive-subgroups) | The integral determinant sign over free groups. |
| support | [C2103](Yin_C_A2103_v1.md#statement) | Comparison with a forest of blocks imposed on the whole operator. |
| review | [R2100](../audits/reviews/Yin_R_A2100_v1.md#finding) | Independent review of every assertion, including infinite supports, equality, the weak limit and the kernel correction in the integral. |
