---
author: Yin
---

# Rank complements with a cyclic center and a prescribed word problem degree

## Finding

At 2026-12-27T14:56 UTC I independently reviewed the full [statement](../../claims/Yin_C_A2093_v1.md#statement) and [argument](../../claims/Yin_C_A2093_v1.md#argument) of [C2093 v1 as proposed](../../claims/Yin_C_A2093_v1.md#decision-initial) for Yin.
I was a separate agent outside proof development.
I formed my mathematical judgment from the fixed proposal, the two Task contracts and the necessary mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I received no prior finding on this proposition, development discussion or author defense.

The argument proves the statement for both choices of center.
The word problem degree and individual computability at \(\xi_X\) hold unconditionally under the group hypotheses.
The proof of the missing opposite and the failure of projection recovery on the original group assumes a nonintegral rank on a finite power of \(H\).
This gives neither such a rank for [A0001](../../tasks/Yin_T_A0001_v1.md#contract) nor an unconditional counterexample for [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).

### The common matrix and the comparison

The map on \(C_I\) sending \(d\) to \(1\) and \(d_i\) to \(M_i\) in additive \(\mathbb Z\) is onto.
Quotienting by its kernel leaves the shift and array coordinates intact, so the kernel in (11) is infinite cyclic.
The successive projections onto the shift, array and central groups give torsion-freeness and local indicability, and the trivial center of \(Q\) forces the asserted center.
In (2) the word at index \(i\) is nontrivial precisely on \(I\) since \(M_i>0\).
On each orbit of \(d^{M_i}\) an invariant square-summable vector vanishes.
Thus in (5) there are still four free auxiliary coordinates per interval and one more parameter exactly when \(i\notin I\), including at length zero.
The lamps and the invertible Schur blocks are unchanged.
Summing the interval weights gives \(4\delta+\delta^2\sum_{i\notin I}\beta^i=5\delta-\delta^2\sum_{i\in I}\beta^i\) for the nullity, hence (7) for the same positive integral matrix.

For fixed \(w\), C12 v2 bounds the total deficit on the \(M\) distinct roots by \(2D\rho(w)\).
Dividing by \(M\) gives both bounds of (12) after integration, since inverse branches of the power map with equal weights recover Haar measure and \(\int\rho(w)\,dw=R\) for normalized Haar measure.
The trace limits in (9) ensure measurability, with a uniform norm bound from the finite Laurent sum.
The remaining independent variables and \(P\) give a finite tracial coefficient algebra.

The search for \(F_l\) terminates by amenability of \(Q\) and its decidable array law.
Only finitely many central exponents occur in the indicated products of representatives with projected words, all computable before choosing \(H,P\) or coefficients.
The common representatives descend under every specialization.
After substituting the common indices below the first difference \(l\), setting the extra independent variables on the \(J\) side to the identity gives the \(I\) window.
The maximum rank on the torus therefore bounds the latter rank from above.
Each subsequent substitution at \(i\) costs at most
\[
  \frac{2D_l(1+\sum_{j<i}M_j)}{M_i}\,h|F_l|
       \le \epsilon_i h|F_l|
\]
by (12), (13) and \(D_l\le D_i\).
The \(I\) window can only lose rank, so the lower bound for the difference needs only the losses on the \(J\) side.
Writing \(W_I,W_J\) for the completed ranks divided by \(|F_l|\), (4) gives
\[
 \widehat r_J(B)\ge W_J-h\epsilon_l
 \ge W_I-h\left(\epsilon_l+\sum_{i\ge l}\epsilon_i\right)
 \ge \widehat r_I(B)-h\left(\epsilon_l+\sum_{i\ge l}\epsilon_i\right).
\]
Here the full rank is at most \(h\) and the projected support lies in \(S_l\).
This verifies the sign and the single boundary term in (14).

### Avoidance and effective detection

Successive \(\epsilon_i\) have ratio at most \(1/8\), so the entire error is \(o(\beta^l)\) for fixed \(0<\beta<1\).
The gain for \(m\) copies of \(A\) is at least \(m\delta^2\beta^l\).
One cutoff \(N\) thus works for all coefficient tuples of the template and all \(m\ge1\).
Within each cell of the finite partition the sum strictly increases pointwise.
For independent centers (3) and (7) give this on the full interval.
C128 applies to the polynomial family with bounded operator coefficients at each fixed group, even when some words coincide.
At a parameter of equality a witnessing tuple disappears from every later sublevel in the cell.
An increasing sequence of such parameters would give a strictly descending chain of algebraic sets.
Hence each has a left neighborhood free of others in that cell, giving countability by disjoint left intervals and rational points.
Taking countable unions gives the simultaneous avoidance, including the countable lists of free factors as in C2090.

For a fixed equality at \(\xi\), rational parameters can approach it from the left in its cell because \(q_i<\xi\) assigns each interior dividing point to the cell on its left.
Every word test eventually stabilizes, including at a rational \(\xi\).
At fixed coefficients (9) is a supremum of traces determined by finitely many such tests at each stage, using a common bound for the squared norm.
Lower semicontinuity and the increasing sum therefore give convergence to the sum at \(\xi\).
The decreasing sublevels intersect in \(Z_\xi\), so Noetherianity gives \(Z_\xi=Z_{s_0}\) at a rational parameter in the cell below \(\xi\).

For rational \(s\) the word tests are uniform in \(X\).
On bounded boxes the moment polynomials of \(A^{\oplus m}\oplus B(z)\) have computable rational data.
A strict excess above \(k\) is detected by some moment exceeding some decreasing rational upper bound for \(k\), and persists on a small box certified by interval bounds.
Thus C446 supplies a uniformly \(X\)-computable Zariski-dense sequence in the nonempty \(Z_{s_0}\), with its finite choices fixed.
Inside the cell no point of this sequence exceeds the target for \(s\le\xi\).
For \(s>\xi\) in the same cell the proper closed subset \(Z_s\) misses some sequence point.
Dovetailing the strict tests and including all admissible rationals above the right endpoint enumerates exactly the upper cut.
The proof needs no algorithm for selecting \(N,s_0\), the witnessing template or the charts.

For a nontrivial free factor \(K\), C1985 would turn an opposite into \(m r(\xi)+\operatorname{rk}B=z-\operatorname{rk}_K C\) for an integer \(z\).
C446 makes the right side individually upper semicomputable in \(X\) whenever \(B_K\le_T X\).
This is excluded for every such \(K\), with integer targets alone covering the trivial factor.

### The two degree assertions and projection recovery

The tail after each base-four weight is one third of that weight, so a real name determines the digits by separated comparisons.
Enumeration of \(X'\) in \(X\) gives lower approximations to \(\xi_X\).
Upper cut enumeration as well would compute its digits in \(X\), contradicting the diagonal program that halts precisely on a negative prediction about itself.
Thus \(\xi_X\) is irrational.
The lower cut as an oracle computes a real name by bisection, and \(X'\) decides strict rational comparisons by approximation and irrationality.
The commutator test reads that cut, while the array algorithm and \(B_P\le_T X\le_T X'\) decide the product word problem.
For \(Y>_T B_P\) the same digit argument gives degree \(Y\) to the cuts of both reflected choices.
Upper enumerations for both would give a name for the original real in \(B_P\), which is impossible.

For integral tests on the indicated products, the amenable quotient has word problem decidable in \(X'\).
Finite Følner sets can be found by enumeration, and the direct product gives integral coset matrices over \(P^d\).
Their rational moments are computable in \(X\), so \(X'\) decides whether any moment rank bound exceeds a given rational.
Bisection between zero and the width computes each window rank.
The error after normalization in (4) is at most the original width times the relative boundary, which can be made arbitrarily small.
Subtracting from the width computes the nullities needed in C449 (2).
That reduction is individual and supplies no uniform choice of integral test from arbitrary complex coefficients.

If all entries of the kernel projection were in the original division closure, Schur realization would supply its residue \([n-r(\xi_X)]\) in the original monoid, contrary to (10).
The computed nullity and C446 (1) recover the entire projection in a finitely generated torsion-free overgroup of word problem bounded by \(X'\).
The reverse reduction follows by writing the finitely many original generators as words in the overgroup.

### Source scope

I found the direct inputs sufficient at the scopes below.
I checked the cited arguments and their selected review scopes, reusing the existing independent coverage of the underlying results.
For Noetherianity I used the recorded primary-source check of Stacks, Lemma 10.31.3, tag 00FM, since the template has finitely many complex variables.
I did not re-audit the external proofs or extend the earlier findings to the new cyclic specialization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2093_v1.md#decision-initial) | Fixed proposal of 2026-12-27T14:53 UTC and the declared inputs below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2093_v1.md#statement) | Both centers, all multipliers and upper semicomputable targets, countable avoidance, free products, projection recovery, degrees and individual computability with the stated hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2093_v1.md#argument) | Whole proof through (9)–(14), including left limits and endpoints, dense sequences, oracle reductions, cyclic specialization and uniform error for each template. |
| [Finding](#finding) | [C2090](../../claims/Yin_C_A2090_v1.md#decision-reviewed-universal-deletion) | Array law, commutators, independent monotonicity, coset bounds, the matrix and interval calculation, countable avoidance and the projection obstruction. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Algebraicity of rank sublevels at fixed groups and finite complex word templates. |
| [Finding](#finding) | [F91](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Stacks 00FM for termination of descending chains of closed algebraic sets. |
| [Finding](#finding) | [C446](../../claims/Yin_C_A0446_v1.md#decision-reviewed-computable-traces) | Effective singleton sections and dense sequences, lower semicomputability on free factors and the overgroup direction of (1). |
| [Finding](#finding) | [C1985](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Sum of rank monoids for nontrivial factors and invariance of residues under Schur realization. |
| [Finding](#finding) | [C449](../../claims/Yin_C_A0449_v1.md#decision-reviewed-products-with-the-limit) | Individual reduction (2) from complex nullity to the word oracle and one integral test on a power with extra cyclic coordinates. |
| [Finding](#finding) | [C12 v2](../../claims/Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Maximum torus rank and the one-variable summed loss bound for rectangular Laurent matrices over finite tracial coefficient algebras. |
