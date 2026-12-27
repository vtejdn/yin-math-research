---
author: Yin
---

# Missing rank complements on a cyclic central extension and the word problem of the group

The missing complement in [C2090](Yin_C_A2090_v1.md#statement) can occur even though **every** complex matrix rank is individually computable in the word problem of the resulting group.
A single computable sequence of powers of just one central generator suffices in the solvable factor.
This does not require the exact monotonicity of each separate rank to survive the substitution.

A delegated researcher obtained these refinements for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
I extended the upper cut test to all upper semicomputable targets and the resulting free products.
The nonintegral starting rank is still hypothetical.

## Statement

Use the notation and numbering (1)–(8) of [C2090](Yin_C_A2090_v1.md#argument).
Thus \(H\) is finitely generated torsion-free, \(W=H\wr\mathbb Z\) and \(P\) is a finitely generated torsion-free group containing \(W\).
For \(0<\xi<1\), put \(I_\xi=\{l:q_l<\xi\}\) for the computably enumerated rationals in the interval.
Use \(\Gamma(\xi)=P\times L_{I_\xi}\) with independent central coordinates, or \(P\times\widehat L_{I_\xi}\) with just one central generator in the second factor as in (11)–(13) below.
Write \(B_J\) for the word problem of a marked group \(J\).
Ranks are for left convolution with the group trace summed on matrix diagonals.
Let \(\mathcal S_J\) denote all ranks over \(\mathbb CJ\) modulo the integers.

Assume that some finite power of \(H\) has a nonintegral complex group-ring rank.
Use the same positive integral matrix \(A\) and rank \(r(\xi)\) as in C2090 (7).
For both families the following conclusions hold.

* The same rank formula and countable avoidance of C2090 hold, with the comparison (14) sufficient for the cyclic center.
* Let \(X\) be any oracle deciding \(B_P\).
  Suppose the upper rational cut of \(\xi\) is not computably enumerable in \(X\).
  Then for every positive integer \(m\) and every finite matrix \(B\) over \(\mathbb C\Gamma(\xi)\), the number \(m r(\xi)+\operatorname{rk}B\) is not upper semicomputable in \(X\).
  In particular \([m r(\xi)]\) has no opposite even on \(\Gamma(\xi)*K\) for any finitely generated torsion-free \(K\) whose word problem is decidable in \(X\).
* At the explicit parameter \(\xi_X\) used in (10) below, \(B_{\Gamma(\xi_X)}\) has Turing degree \(X'\), the jump of \(X\), and every complex group-ring rank there is individually computable in that word problem.
  Nevertheless the kernel projection of \(A\) has an entry outside the actual complex division closure.
  The entries of the entire projection belong to the division closure over a finitely generated torsion-free overgroup of that same word problem degree.
* For every degree strictly above that of \(B_P\) there is a parameter giving a missing opposite with word problem of that degree.

Without a fractional rank assumption, the degree and individual computability assertions at \(\xi_X\) still hold for the same two choices of group.
Individual computability permits the algorithm to depend on the particular matrix and gives no uniform procedure from complex coefficients.

## Argument

### Choosing a parameter and computing ranks

The exceptional set in (8) has a stronger restriction.
Let \(X\) be an oracle deciding the word problem of \(P\).
If \(m r(\xi)+\operatorname{rk}B=k\) for a positive integer \(m\) and a real \(k\) upper semicomputable in \(X\), then the upper cut
\[
                        \{s\in\mathbb Q\cap(0,1):s>\xi\}
\]
is computably enumerable in \(X\).

To prove this, fix the witnessing template \(B(z)\), the multiplier and the target, and use the sets \(Z_\xi\) of [C2090](Yin_C_A2090_v1.md#excluding-all-complex-complements).
They are Zariski closed by [C128](Yin_C_A0128_v1.md#statement).
For rational \(s\) increasing to \(\xi\) from below, membership of each index in \(I_s\) eventually agrees with membership in \(I_\xi\), also when \(\xi\) is rational.
Each word test uses just finitely many indices by the explicit array law.
At fixed coefficients, rank is lower semicontinuous in this convergence of markings.
Indeed for a word matrix \(T\) of width \(h\) and a common strict upper bound \(D\) on the squared norms, the quantities
\[
             h-\mathrm t\big((1-T^*T/D)^j\big)
                    \ \uparrow\ \operatorname{rk}T                  \tag{9}
\]
are determined at every fixed \(j\) by finitely many word tests, with \(\mathrm t\) the summed trace.
Together with (3), this proves convergence of both ranks from below.
Thus \(Z_\xi\) is the intersection of the decreasing sets in any such rational sequence.
By [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) it equals \(Z_{s_0}\) at one rational \(s_0<\xi\).

For rational \(s\) the word problem on \(\Gamma(s)\) is uniformly decidable in \(X\).
The set \(Z_{s_0}\) is effectively closed in \(X\) since (9) detects strict inequality above \(k\) for the block sum \(A^{\oplus m}\oplus B(z)\).
On each bounded box use a bound \(D\) valid on that box and enumerate rational open boxes of strict inequality by polynomial interval bounds and a decreasing rational approximation of \(k\).
By [C446, the chart argument](Yin_C_A0446_v1.md#an-algebraic-set-given-by-its-open-complement) there exists a uniformly \(X\)-computable Zariski-dense sequence in this nonempty algebraic set, allowing fixed finite chart data.
For any rational \(s\le\xi\) every point of the sequence lies in \(Z_s\).
For \(s>\xi\), the strict inclusion \(Z_s\subsetneq Z_\xi\) makes some point of the sequence fail the inequality defining \(Z_s\).
Using (9) on that sequence therefore enumerates the indicated upper cut in \(X\).
This is an existence argument with \(s_0\), the template, the multiplier, the approximation program and the chart data fixed.

For \(X'\) the diagonal halting set relative to \(X\), put
\[
              \xi_X=\sum_{e\in X'}4^{-e-1}.
\]
It lies in \((0,1)\) and has an increasing rational approximation computable in \(X\).
Its upper cut is not enumerable in \(X\).
Otherwise dovetailing the two approximations would compute the real and hence the digits, since each weight is three times the full following tail.
This contradicts the diagonal halting argument, for an \(X\)-decider would allow a program to halt on its own index precisely when predicted to diverge.
In particular \(\xi_X\) is irrational.
The lower cut \(I_{\xi_X}\) has degree \(X'\) by this digit recovery and comparison with rationals using \(X'\).
Equation (2) reads this cut in the word problem, and the group law gives the converse.
Consequently
\[
           B_{\Gamma(\xi_X)}\equiv_T X',\qquad
           [-r(\xi_X)]\notin\mathcal S_{\Gamma(\xi_X)}               \tag{10}
\]
when the fractional input for (7) exists.
For any finitely generated torsion-free \(K\) of word problem decidable in \(X\), each rank on \(K\) is individually lower semicomputable in \(X\) by [C446, part 2](Yin_C_A0446_v1.md#statement).
Thus each integer minus such a rank is upper semicomputable in \(X\).
By [C1985 (4)](Yin_C_A1985_v1.md#matrices-on-the-whole-group) an opposite to \([m r(\xi)]\) on \(\Gamma(\xi)*K\) would give an excluded equality whenever the upper cut of \(\xi\) is not enumerable in \(X\).
This uses the sum of the two rank monoids, with the trivial \(K\) case given directly by the integer target.

Every complex group-ring matrix rank on \(\Gamma(\xi_X)\) is individually computable in the word problem of that group, even under (10).
Indeed consider integral word matrices on
\[
      \Gamma(\xi_X)^d\times\mathbb Z^b
                =P^d\times (L_{I_{\xi_X}}^d\times\mathbb Z^b),
           \qquad d\ge1,\quad b\ge0 .
\]
Use (4) with subgroup \(P^d\) and the displayed amenable second factor as quotient.
One can search in \(X'\) for finite Følner sets of any prescribed relative error by testing the quotient word equalities.
The finite coset matrices are integral over \(P^d\).
Their ranks are uniformly computable in \(X'\), since (9) gives increasing rational approximations in \(X\) and the jump decides whether any term exceeds a given rational.
After division by \(|F|\) the error of (4) is at most the original width times \(|SF\setminus F|/|F|\).
Thus every integral test on these powers is computable in \(X'\).
Apply [C449 (2)](Yin_C_A0449_v1.md#statement) with the word oracle \(X'\) to obtain the individual assertion for arbitrary complex coefficients.
By [C446 (1)](Yin_C_A0446_v1.md#statement) the missing projection in (10) can even be recovered in a finitely generated torsion-free overgroup of the same word problem degree.
Thus computability of these ranks leaves a genuine distinction between recovery in the group and recovery in some overgroup if there is any fractional rank to start the construction.

More generally, every degree strictly above the word problem of \(P\) can be the degree of a group in (8).
Let \(X=B_P\) and \(Y>_T X\).
For \(\theta=\sum_{e\in Y}4^{-e-1}\), at least one of \(\theta,1-\theta\) has upper cut not enumerable in \(X\), since the two enumerations together would compute \(\theta\) in \(X\).
Both cuts have degree \(Y\) by the same separated digits argument.
Using that choice for \(\xi\) in (8) gives the desired exclusion and word problem degree.
The proof of individual rank computability here uses the jump computation.

### A cyclic center suffices

The construction of C2090 allows an infinite independent central family to compare all matrices simultaneously.
We now keep just the center generated by \(d\).
There is a single computable sequence of positive integers \(M_l\), independent of \(H,P\) and the matrix, with the following property.
Define \(\widehat L_I\) by quotienting \(L_I\) by \(d_l=d^{M_l}\) for \(l\in I\).
The array law is unchanged except for this substitution in \(f_I\), and \(d\) retains infinite order.
In particular \(\widehat L_I\) remains torsion-free and locally indicable, and
\[
           1\longrightarrow\langle d\rangle
            \longrightarrow\widehat L_I
            \longrightarrow\mathbb Z\wr\mathbb Z
            \longrightarrow1                                      \tag{11}
\]
is central.
The quotient \(\mathbb Z\wr\mathbb Z\) has trivial center since a nontrivial shift moves an array basis element and a shift-invariant finite array vanishes.
Thus \(\langle d\rangle=Z(\widehat L_I)\).

With \(\widehat L_I\) in place of \(L_I\), the rank (7) of the same matrix and both exclusions (8), (10) still hold.
We do not claim (3) for these quotients.
The remaining comparison is strict increase of the **sum** of the two ranks on each of finitely many parameter intervals depending on the complementary template.

#### Loss from substituting a large power

For a rectangular Laurent matrix \(B(v,w)\) over a finite tracial von Neumann algebra, suppose the exponents in \(v\) lie in \([-D,D]\).
Write \(R\) for its rank with two independent Haar circle variables and \(R_M\) for its rank with \(w=v^M\) and \(v\) Haar.
For \(M\ge1\),
\[
                       (1-2D/M)R\le R_M\le R .                     \tag{12}
\]
Indeed fix \(w\) on the circle and let \(\rho(w)\) be the almost everywhere maximal rank in \(v\).
After multiplication by \(v^D\), [C12 v2, the sum of rank losses](Yin_C_A0012_v2.md#statement) bounds the sum of the drops from \(\rho(w)\) on the \(M\) distinct roots of \(v^M=w\) by \(2D\rho(w)\).
Averaging over the roots and then over Haar \(w\) amounts to averaging over Haar \(v\) with \(w=v^M\), by the equal arcs of the power map.
The fiber ranks are measurable by (9), giving (12).
Extra independent central variables can stay in the coefficient algebra.

#### Choosing the powers before the matrix

Let \(S_l\) be the radius \(l\) ball of \(Q\) on the two generators and their inverses, and put \(\epsilon_l=2^{-(l+1)^2}\).
Choose finite nonempty \(F_l\subset Q\) with
\[
                    |S_l F_l|/|F_l|\le1+\epsilon_l .
\]
The word problem in \(Q\) is decidable by moving the shift past the array elements, so an exhaustive search terminates by amenability.
In the fully independent group \(L_{\mathbb N_0}\), for all words \(g\) of length at most \(l\) in \(u,y\) and their inverses list the central exponents in
\[
               \widetilde w^{-1}g\widetilde v,\qquad
                   v\in F_l,\quad w=g v\text{ in }Q ,
\]
using the same representatives as in (4).
Let \(D_l\ge1\) bound the absolute values of all these integers, also including the lists for the earlier indices so that \(D_l\) is nondecreasing.
They are computable by the array law.
Only the projections of words in \(P\times L_I\) to the last factor affect these exponents.
Choose \(M_i\) recursively so large that
\[
                  2D_i\left(1+\sum_{j<i}M_j\right)
                              \le \epsilon_i M_i.                   \tag{13}
\]

For \(I\subsetneq J\) let \(l\) be the first index at which they differ.
Consider a matrix template of width \(h\) whose words have length at most \(l\).
In the two coset matrices on \(F_l\), first make the substitutions for indices below \(l\) and leave all remaining central coordinates independent.
Indeed the quotient maps preserve the coset representatives, so they specialize each window entry by these substitutions alone.
The two matrices now have a common choice for the previously specialized coordinates.
The rank on the \(J\) side is at least that on the \(I\) side by the same maximal torus rank of C12 v2 as in (3).
Finish the substitutions in increasing index order in each matrix, using only the finitely many indices that occur.
At step \(i\ge l\) the exponent in \(d\) is bounded in absolute value by \(D_l(1+\sum_{j<i}M_j)\).
Apply (12) with \(v=d,\ w=d_i\) in the Fourier representation, treating all other direct factors of the subgroup as coefficients.
By (13) the rank cannot increase and the loss is at most \(\epsilon_i h|F_l|\).
These bounds are uniform in all complex coefficients.
Consequently, writing \(\widehat r_I(B)\) for the full group rank on \(P\times\widehat L_I\), (4) gives
\[
       \widehat r_J(B)
            \ \ge\ \widehat r_I(B)
                  -h\left(\epsilon_l+\sum_{i\ge l}\epsilon_i\right). \tag{14}
\]
Indeed the completed \(J\) window loses at most \(h|F_l|\sum_{i\ge l}\epsilon_i\) compared with the completed \(I\) window.
The normalized window rank differs from the full rank by a nonnegative amount at most \(h\epsilon_l\) on the \(J\) side.

For the special matrix (5), \(d_l-1\) becomes \(d^{M_l}-1\), again injective.
Hence the rank gain in (7) is at least \(\delta^2\beta^l\) for the two sets.
For any one template \(B\) choose \(N\) at least its maximum word length and so large that the error in (14) is strictly smaller than this gain for every \(l\ge N\).
This is possible since the error decays faster than any exponential.
Partition \((0,1)\) by the finitely many comparisons \(q_i<\xi\) for \(i<N\).
Within each resulting interval the sum in the definition of \(Z_\xi\) is strictly increasing at every coefficient tuple.
Thus the descending chain argument applies on each interval and proves the full countable avoidance assertion of C2090, including (8).

For the upper cut argument, indices of membership still stabilize from the left and the power sequence is computable.
The sum of ranks is lower semicontinuous by (9) and increasing on the interval, so it converges from below along an increasing rational sequence there.
Every parameter admits such a sequence because a separating rational endpoint belongs to the interval on its left.
Use the same effective chart argument on that interval, adjoining all rationals above its right endpoint to the enumeration.
This proves (10) for the cyclic center, since (2) still reads the cut by testing commutation.
The computability proof after (10) uses only amenability and the word algorithm of the second factor and also applies here, as do the free product consequence, the recovery in an overgroup and the choices at other degrees.

## Current assessment

[Selected decision](#decision-reviewed-cyclic-center)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:53 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two choices of center, countable avoidance, arbitrary upper semicomputable targets, all free factors with the given word bound, projection recovery and the degrees and individual computability with their stated assumptions. |
| argument | [Argument](#argument) | Left convergence, effective dense points, coding the word problem, rank computation on powers, cyclic substitution (11)–(14), uniformity in coefficients, partition endpoints and strict gain. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | The group family, rank monotonicity on the independent centers, (4)–(8), the kernel projection obstruction and avoidance proof. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels at fixed groups are Zariski closed. |
| dependency | [F91](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Only Noetherianity from Stacks 00FM for the complex polynomial ring. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | The effective chart for a Zariski closed set, individual lower semicomputability and projection recovery in a bounded word problem degree. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | The sum of rank monoids on nontrivial free products. |
| dependency | [C449](Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Individual rank computation with an integral test on a power with extra cyclic coordinates. |
| dependency | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | The summed bound for rank drops in one central unitary variable, and maximum rank on a torus. |

### Decision reviewed-cyclic-center

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:59 |
| status | proved |
| reason | I accept the proof after R2061. The error bound for each fixed template is uniform in its complex coefficients. The jump parameter gives individually computable ranks irrespective of integrality. The missing opposite and failure of recovery in the original group require a noninteger rank on some finite power. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two choices of center, countable avoidance, arbitrary upper semicomputable targets, all free factors with the given word bound, projection recovery and the degrees and individual computability with their stated assumptions. |
| argument | [Argument](#argument) | Left convergence, effective dense points, coding the word problem, rank computation on powers, cyclic substitution (11)–(14), uniformity in coefficients, partition endpoints and strict gain. |
| dependency | [C2090](Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | The group family, rank monotonicity on the independent centers, (4)–(8), the kernel projection obstruction and avoidance proof. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Rank sublevels at fixed groups are Zariski closed. |
| dependency | [F91](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Only Noetherianity from Stacks 00FM for the complex polynomial ring. |
| dependency | [C446](Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | The effective chart for a Zariski closed set, individual lower semicomputability and projection recovery in a bounded word problem degree. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | The sum of rank monoids on nontrivial free products. |
| dependency | [C449](Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Individual rank computation with an integral test on a power with extra cyclic coordinates. |
| dependency | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | The summed bound for rank drops in one central unitary variable, and maximum rank on a torus. |
| review | [R2061](../audits/reviews/Yin_R_A2061_v1.md#finding) | Independent verification of the full statement and argument, uniform power substitution, upper cut argument, word problem degrees, projection recovery and direct dependencies. |
