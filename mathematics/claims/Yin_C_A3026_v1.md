---
author: Yin
---

# Separating central lamps by inverse words in a single coset

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#next-discriminating-step-and-decision-conditions), I asked on 2 January 2027 UTC how much choice is needed within the cosets used in the [central equations](Yin_C_A2995_v1.md#rows-over-the-center-of-the-base).
One can choose the rows and their common translation together.
It suffices to count images of one point at a time, even if the successful coset changes with the point.

## Statement

### Counting within a coset

Use [C2995](Yin_C_A2995_v1.md#shifts-and-the-normalized-matrix), keeping its matrix assumptions, the torsion-free center of the lamp group and any action of \(J\) commuting with the shifts.
Replace its inverse generation hypothesis by the condition below.
Write \(M\) for the monoid of words in \(a^{-1},b^{-1}\), including the identity, in \(\Gamma=\langle a,b\rangle\).
Fix a finite set \(F\) of sites of infinite orbit containing all supports of the \(m\) positions.
Write \(\Omega_0\) for the sites whose stabilizers have finitely many conjugates in \(\Gamma\), and \(\Omega_1\) for the rest.
Take \(\Gamma_0\) to be the intersection of the permutation kernels on the coefficient tuple orbit and on the finite set of stabilizers of sites in \(\Gamma(F\cap\Omega_0)\).
Thus \(\Gamma_0\) is normal of finite index.
Put \(M_0=M\cap\Gamma_0\).

For each \(D\subseteq F\cap\Omega_0\), let
\[
  L=\Gamma_0\cap\bigcap_{v\in D}\Gamma_v,\qquad
  E=\{v\in F\cap\Omega_1:|Lv|=\infty\}.
\]
In particular \(L\) is normal in \(\Gamma_0\).
Suppose that
\[
      \sup_{g\in\Gamma_0}|(M_0\cap gL)zv|=\infty
                      \qquad(v\in E,\ z\in M_0).                     \tag{1}
\]
It even suffices for the supremum in (1) to exceed
\[
       4(m+1)(|F|+1)^2 [L:L'],\qquad
       L'= L\cap\bigcap_{\substack{v\in F\\ |Lv|<\infty}}\Gamma_v .    \tag{2}
\]
The index is at most \(\prod_{v\in F,\ |Lv|<\infty}|Lv|\).

Then [all conclusions of C2995](Yin_C_A2995_v1.md#original-matrices) hold with its uniformity at fixed marked site action and \(F\).
In particular its normalized positive contraction has
\[
          \tau\mathbf1_{[0,e^{-t}]}(P)
              \le C\exp(-c t^\epsilon)\qquad(t\ge1)
\]
for some \(C,c,\epsilon>0\), with the regular trace divided by the row count after summation.
The original forms retain the common kernel, moment comparison and finite relative logarithmic loss under the quadratic inequality, including the integral formula and polar exclusion with their respective hypotheses.

There are actions satisfying (1) for which both the [tuple intersection test](Yin_C_A3025_v1.md#a-condition-on-the-orbit-of-a-tuple) and the [site growth hypothesis](Yin_C_A2997_v1.md#a-condition-on-the-original-positions) fail.
Condition (1) itself can fail even with a single site in \(E\).

### Simultaneous distributions

For fixed \(D\), (1) is equivalent to the following assertion.
For any finite list of points from \(M_0 E\) and any \(\delta>0\), there is a probability distribution of finite support on \(M_0\), contained in one left coset of \(L\), such that each listed point has image distribution with all masses at most \(\delta\).
For a particular \(0<\delta<1\) the forward implication only requires that the supremum in (1) exceed \(2/\delta\) for all the indicated \(v,z\).

## Argument

### Reducing all large masses

The converse follows by taking a list of one point and arbitrarily small \(\delta\).
For the forward implication start with the point mass at the identity.
Take \(0<\delta<1\) since any word suffices otherwise.
Write \(\nu_y\) for the current distribution of the image of the listed point \(y\).
If \(\nu_y(x)>\delta\), then \(x=zv\) with \(v\in E,\ z\in M_0\).
Choose \(r>2/\delta\) words \(u_i\in M_0\) in one left coset of \(L\) with all \(x_i=u_i x\) distinct.
Left multiply the current random word by an independent uniform choice of the \(u_i\).
The products belong to \(M_0\) and still lie in a single coset, since \(L\) is normal in \(\Gamma_0\).

For any marginal \(\nu\) the new law is \(\bar\nu=r^{-1}\sum_i u_i\nu\), using the actions by permutations.
Thus
\[
    \|\nu\|_2^2-\|\bar\nu\|_2^2
       =r^{-1}\sum_i\|u_i\nu-\bar\nu\|_2^2\ge0.
\]
For \(\nu=\nu_y\), keeping just the coordinate \(x_i\) in term \(i\) gives the lower bound
\[
    r^{-1}\sum_i(\nu_y(x)-\bar\nu(x_i))^2
       \ge\left(\nu_y(x)-r^{-1}\sum_i\bar\nu(x_i)\right)^2
       >\delta^2/4
\]
since \(\sum_i\bar\nu(x_i)\le1\).
The sum of the squared norms over the list starts at its length, so only finitely many steps are possible.
All choices use finite supports.

### Choosing the translated rows

Use the [initial restriction in C2995](Yin_C_A2995_v1.md#keeping-the-centers-on-the-sites-with-infinitely-many-conjugate-stabilizers).
It increases neither the site set nor the number of positions and preserves the action of the original permutation kernel fixing the coefficients.
Keep the original \(\Gamma_0\) throughout.
For each set of ratios \(T\) in the [two restrictions](Yin_C_A2995_v1.md#two-restrictions-of-the-same-matrix), use \(D=F_W\) there.
These are the only choices of \(D\) actually needed.
Our \(L'\) fixes every ratio inside any one subblock \(C\).
Indeed the union of the supports of the finite \(L\)-orbit of such a ratio is finite.
The index estimate in (2) follows by mapping the cosets to the tuple of images of the indicated points.
Since the index is finite, sites of infinite \(L\)-orbit still have infinite \(L'\)-orbit.

Set \(\delta=(2(m+1)(|F|+1)^2[L:L'])^{-1}\) and use the simultaneous assertion on \(E\).
Within the resulting coset of \(L\), condition on a left coset of \(L'\) of greatest mass.
This multiplies the upper bound on the atom sizes by at most \([L:L']\).
Choose \(m\) words \(w_j\) from this support successively with
\[
                       w_j E\cap\bigcup_{i<j} w_i F=\varnothing .
\]
Indeed at each stage the probability of the forbidden event is at most \(m|F|^2\delta[L:L']<1\).
If \(E\) is empty we can take all the words equal to the identity.
Put \(u=w_1\) and \(h_j=u^{-1}w_j\).
All \(h_j\) lie in \(L'\), \(h_1=e\), and the disjointness holds with \(h_j\) in place of \(w_j\).

In every block with \(r\le m\) subblocks, use the first \(r\) of these \(h_j\).
The central labels of distinct subblocks differ on \(E\) by [C2995 before (5)](Yin_C_A2995_v1.md#rows-over-the-center-of-the-base).
Thus the last row where two permutations differ separates their determinant terms, and the same power estimate (5) holds.
The inverse words satisfy \(w_j=u h_j\) in the group with the **same** \(u\in\Gamma_0\) for every block.
This gives exactly [C3025 (2)](Yin_C_A3025_v1.md#the-same-translation-for-all-selected-rows) and the rest of that argument requires no tuple intersection assumption.
In particular, first discard the terms across blocks against the cut of \(Y_W\), and then use the common pullback of that cut to sum the estimates against \(Y_L\).
This gives C2995 (3) for the induction in [C2994](Yin_C_A2994_v1.md#a-finite-family-of-subgroups).

At fixed marked action and \(F\), only finitely many kernels of the tuple action are possible with bounded orbit size, since there are just two generators.
All choices of \(D,L,L',E\) then range over finite lists.
One choice of words per occurring set of data, with \(m\) fixed, gives a uniform length bound, without a prescribed rate in (1).
The [normalization and the remaining transfer](Yin_C_A2995_v1.md#uniformity-and-the-original-loss) use the original tuple kernel and give the claimed conclusions.

### An example with no common translate even at one point

Take \(\Gamma=(\bigoplus_{\mathbb Z}\mathbb Z)\rtimes\mathbb Z\), with \(a\) the shift, \(c=c_0\) the generator of the copy at zero and \(b=c a\).
Write \(c_i=a^i c a^{-i}\) and \(\chi\) for the shift exponent, with kernel \(N\).
Let \(H\) consist of the elements of \(N\) supported on the nonnegative indices with sum of coordinates zero.
The group \(aHa^{-1}\) has infinite index in \(H\) by evaluation at zero, and the successive conjugates by powers of \(a\) are strictly nested.

Use disjoint actions on \(\mathbb Z\) by \(\chi\) and on \(\Gamma/H\) by left multiplication, with \(F=\{0,H\}\).
The first site has normal stabilizer \(N\), the second infinitely many conjugate stabilizers.
For positions take the identity, a noncentral lamp at zero and a nontrivial central lamp at \(H\), as in [C3025](Yin_C_A3025_v1.md#an-action-with-a-slow-orbit-and-a-strict-inclusion).
One may again use \(B_0=\mathbb F_2\times\mathbb Z\) with \(\mathbb F_2\) free of rank two and add a regular orbit, letting \(J=\mathbb Z\) add the sums of central coordinates over the fibers of \(\Gamma\to\Gamma/H\) to the central coordinates on the coset orbit.
The equivariance of that map and subtraction as inverse verify the action assumptions.

A word of length \(n\) in \(a^{-1},b^{-1}\) has height \(-n\) and adds either zero or \(-1\) at each index \(-1,\ldots,-n\), since \(b^{-1}=c_{-1}^{-1}a^{-1}\).
There are \(n+1\) images of zero through length \(n\), ruling out the required growth at this noncentral site.
At length exactly \(n\), images of \(H\) are distinguished precisely by the sum of the added coordinates, since equality of the images tests the difference of the two base functions in \(a^{-n}Ha^n\).
Here the images are written \(uH\), so explicitly \(uH=wH\) means \(w^{-1}u\in H\).
For \(g=c_{-1}\), equality \(ugH=wH\) with \(u,w\in M\) would force both words to have the same length \(n\).
The added entry \(+1\) at \(-n-1\) on the left cannot be matched on the right, even modulo \(a^{-n}Ha^n\).
This disproves C3025 (1) with trivial finite quotient.

Nevertheless, for any such \(\Gamma_0\), \(L\) is either \(\Gamma_0\) or \(\Gamma_0\cap N\).
Take \(q\ge1\) with \(a^q,b^q\in\Gamma_0\).
For \(0\le i\le n\) the words \(a^{-q(n-i)}b^{-qi}\) have the same height and belong to \(M_0\), hence lie in one coset of \(L\).
They send \(zH\) to distinct points for every \(z\in M_0\), since the sum of coordinates is a homomorphism on \(\Gamma\), vanishes on \(H\) and takes the distinct values \(-qi\) on these words.
This proves (1).

In contrast, replace \(H\) by \(H_+\) consisting of all elements of \(N\) supported on the nonnegative indices.
For \(D=\{0\}\) and \(\Gamma_0=\Gamma\), \(L=N\) has infinite orbit at \(H_+\) by the negative coordinates, and the stabilizer still has infinitely many conjugates.
All words of a given height now have the same image of \(H_+\), since \(a^{-n}H_+a^n\) contains all differences at that height.
Thus the supremum for \(z=e\) is one.
These examples concern the site and position hypotheses alone.

## Current assessment

[Selected decision](#decision-reviewed-coset-distributions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T05:11 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Counting images of individual sites in a coset, including a finite threshold, the simultaneous distribution criterion, the spectral and original bounds with fixed site data and the two examples. |
| argument | [Argument](#argument) | Decrease of the sum of squared marginal norms, conditioning on a coset of a finite-index subgroup and simultaneous disjoint translates for all rows, with exact height and coordinate counts. |
| dependency | [C2995](Yin_C_A2995_v1.md#decision-reviewed-central-returns) | Initial restriction and subblock selection, abelian power estimate and normalized and original conclusions. |
| dependency | [C3025](Yin_C_A3025_v1.md#decision-reviewed-left-translates) | Comparison after (2) using one common translation, and the tuple intersection condition for comparison. |
| dependency | [C2994](Yin_C_A2994_v1.md#decision-reviewed-comparison-count) | Induction using the comparison of restrictions. |
| support | [C2997](Yin_C_A2997_v1.md#decision-reviewed-site-growth) | Site growth hypothesis compared in the example. |

### Decision reviewed-coset-distributions

| Field | Value |
| --- | --- |
| date | 2027-01-02T05:16 |
| status | proved |
| reason | R3020 checks the quantitative decrease, the passage to a single coset fixing the required ratios and the common trace comparison. Both examples distinguish exactly the stated action hypotheses and the bounds have the asserted fixed-data scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Counting images of individual sites in a coset, including a finite threshold, the simultaneous distribution criterion, the spectral and original bounds with fixed site data and the two examples. |
| argument | [Argument](#argument) | Decrease of the sum of squared marginal norms, conditioning on a coset of a finite-index subgroup and simultaneous disjoint translates for all rows, with exact height and coordinate counts. |
| dependency | [C2995](Yin_C_A2995_v1.md#decision-reviewed-central-returns) | Initial restriction and subblock selection, abelian power estimate and normalized and original conclusions. |
| dependency | [C3025](Yin_C_A3025_v1.md#decision-reviewed-left-translates) | Comparison after (2) using one common translation, and the tuple intersection condition for comparison. |
| dependency | [C2994](Yin_C_A2994_v1.md#decision-reviewed-comparison-count) | Induction using the comparison of restrictions. |
| support | [C2997](Yin_C_A2997_v1.md#decision-reviewed-site-growth) | Site growth hypothesis compared in the example. |
| review | [R3020](../audits/reviews/Yin_R_A3020_v1.md#finding) | Independent review of the statement and argument including the finite threshold, the two examples and the uniformity of the transfers. |
