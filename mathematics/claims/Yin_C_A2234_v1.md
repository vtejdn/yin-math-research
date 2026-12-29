---
author: Yin
---

# Sparse powers on a spectral interval and small rank differences in nearby groups

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In [C2200](Yin_C_A2200_v1.md#statement) a global commutation permits separation of group labels even when the prescribed functions are known on a short interval only.
Here the commutation is needed only on that interval.
The price is an alternative involving a matrix with a very small nonzero kernel.
For the conditional laws on signed Gram strings we also get a finite test throughout a marked neighborhood, including for runs consisting entirely of two-point laws.

## Statement

### A test in the given group

Use left convolution in the regular representation of a torsion-free group \(G\), with the unnormalized matrix trace over the group trace, denoted by \(\mathrm t\).
Use this trace for dimensions of closed right invariant spaces, for rank (dimension of the closed range) and for nullity \(\nu\).
Fix positive integers \(k,b,s\), and a subfield \(F\) of \(\mathbb C\).
Count group labels across all entries of a matrix.
Let \(X\ge0\) in \(M_k(FG)\) have at most \(s\) labels and suppose
\[
           \mathrm t\,\mathbf1_{(0,u]}(X)
                  \text{ is not }O(u^\beta)\text{ for any }\beta>0
                  \quad(u\downarrow0).
\]
Let \(Z_j\in M_k(FG)\) each have at most \(b\) labels and satisfy
\[
    Z_j P=f_j(X)P,\qquad P=\mathbf1_{(0,\epsilon]}(X)                \tag{1}
\]
on a common interval, with the bounded Borel functions of either option of [C2200 (1)](Yin_C_A2200_v1.md#a-local-spectral-test).
Thus their absolute values are comparable near zero to distinct nonnegative powers, or their convergent Puiseux germs in nonnegative powers are linearly independent over \(\mathbb C\).
There is no other commutation hypothesis.

There is a width bound depending only on \(k,b,s\).
For any sufficiently large prescribed integer \(N\), sufficiently many such \(Z_j\), in terms of \(k,b,s,N\) only, force an \(N\)-row matrix \(Y\) of at most this width with
\[
  Y_{j,(c,l)}=g_{c,j} a_{jl},\quad
  1\le c\le m,\quad 1\le l\le d,\qquad
  0<\nu(Y)\le m(m-1)d^2/N<1 .                                    \tag{2}
\]
The labels \(g_{c,j}\in G\) satisfy
\[
           g_{c,j}^{-1}g_{e,j}\quad\text{are pairwise distinct in }j
                                   \quad(c\ne e).                  \tag{3}
\]
The scalar array \(a\in F^{N\times d}\) has every \(d\)-row minor nonzero.
When the lists of numerical coefficient matrices of the \(Z_j\) have at most \(p\) possible values, allowing the threshold on the number of matrices to depend also on \(p\), one can take \(d=1\) and \(a_{j1}=1\).
In this case **each entry of \(Y\) is a single group element**.

### A test throughout a neighborhood

Use a finite marking and fixed word representatives, with \(X\) positive also at the nearby markings in question.
A prime denotes the same words on any sequence of markings converging to the given one by eventual agreement on each finite word ball.
Assume in addition that along every such sequence
\[
 P'=\mathbf1_{(0,\epsilon]}(X'),\qquad
           \operatorname{rk}((Z_j'-f_j(X'))P')\longrightarrow0       \tag{4}
\]
for each \(j\), shrinking the common interval beforehand if necessary.
One can also work relative to a class of markings containing the given marking.

For any \(0<\eta\le1\) and any sufficiently large \(N\) in terms of \(k,b,s,\eta\), sufficiently many matrices as in (1), with the same dependencies as before and also \(\eta\), force the following.
There are a finite list of tests and a number \(\delta>0\) such that at **every** sufficiently close marking one of the tested quantities lies in
\[
                            [\delta,\eta-\delta].                    \tag{5}
\]
The index of the successful test can vary.
The quantities are of two types.

* Use \(\nu(Y')\) with the form and separation in (2)–(3), with the upper bound there strictly below \(\eta\).
  The width bound here can depend also on \(\eta\).
  The same option of using single group elements applies.
* Measure the rank increase on adding one row to a stack of at most \(h=\lfloor k/\eta\rfloor\) rows with \(k\) columns, allowing the empty stack.
  The rows, including the added one, are individual rows of
  \[
               [X,Z_j] W,\qquad
         W\text{ a product of at most }h\text{ letters from }X,Z_i . \tag{6}
  \]
  The commutator is the difference of the two products.

All matrices use \(F\) and the given group words.
For \(F=\mathbb Q\) one may make the tests integral by clearing denominators.
Only the small rank **difference** is asserted in the second case.
In particular at least one matrix in the list has nonintegral rank at each of these markings.

### Application to signed Gram strings

Consider any infinite string of [C2074](Yin_C_A2074_v1.md#a-fixed-negative-factor-at-every-step) with its fixed data \(k,q,K,D\).
Suppose a finite run satisfies the nondegenerate finite rational conditional moment hypotheses of [C2190 (2)](Yin_C_A2190_v1.md#a-single-gram-comparison) at every transition, with subgroups allowed to vary.
For every \(\eta,N\) as in the neighborhood test with \(b=s=1+K^2\), a sufficiently long run in terms of \(k,q,K,\eta,N\) forces both tests, (2) in the original group and (5) throughout a marked neighborhood, with single group elements in the first type of matrix.
The second type uses only integral matrices after clearing.
There is no restriction on the orders or degrees of these laws.
Even a run with only two points per step is covered.

In particular, for fixed \(k,q,K\) a sufficiently long such run would refute [A0004](../tasks/Yin_T_A0004_v2.md#contract) by integral matrices in the fixed finitely presented torsion-free group of [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
This complements [C2193](Yin_C_A2193_v1.md#a-consequence-for-gram-strings), which gives a much shorter test when there are at least \(k\) steps with more than two points.
We do not construct a string or decide either Task.

## Argument

### Separating sums of translates

For an array of the form (2) with \(N>d\), first rescale the rows by positive numbers and change coordinates on the \(d\) columns of \(a\) to make its columns orthonormal and every squared row norm \(d/N\).
Use the logarithmic determinant objective as in [C733](Yin_C_A0733_v1.md#an-average-intersection-estimate), where the attribution of the real objective is given.
Here the nonvanishing minors give attainment directly.
Indeed minimize
\[
          \log\det(a^*\operatorname{diag}(e^{x_j})a)
                              \quad\text{on }\sum_j x_j=0.
\]
By Cauchy–Binet the determinant is a positive sum of exponentials of all \(d\)-subset sums.
The maximum subset sum is strictly positive on the unit sphere of this hyperplane, since their average is zero and equality of all of them would force the coordinates equal.
Compactness gives coercivity.
At a minimum all derivatives agree and sum to \(d\).
By logarithmic differentiation they are the squared row norms after scaling by \(e^{x_j/2}\) and multiplying on the right by the inverse square root of the new column Gram matrix.
These operations, with the column change repeated in every block, preserve nullity over the complex group von Neumann algebra.

With this normalization, the diagonal blocks of \(Y^*Y\) are identities.
In each off-diagonal block orthogonality of the labels in (3) gives squared trace norm in \(L^2\) equal to the sum of the fourth powers of the row norms, namely \(d^2/N\).
Thus
\[
              \nu(Y)\le \mathrm t((Y^*Y-I)^2)=m(m-1)d^2/N.          \tag{7}
\]
This holds unchanged at every marking preserving (3).

Here is how we use this bound.
Suppose a list of equations indexed by \(j\) has, in one output row, terms with labels \(w_{i,j}\) and fixed numerical matrix coefficients linear in a numerical tuple \(v_j\).
A common right projection may follow the sum.
Take a sublist on which each \(w_{i,j}^{-1}w_{l,j}\) is constant or takes pairwise distinct values.
Constant ratio partitions the terms into classes.
In one class factor the representative \(g_{c,j}\) on the left, leaving fixed right labels.
On a list where the \(v_j\) span dimension \(d\) and every \(d\) are independent, take \(d\) coordinate entries giving coordinates \(a_{jl}\) on that span.
Thus the equations together are
\[
           (Y\otimes I)\,(B_{cl})_{c,l}\,E,                          \tag{8}
\]
where the \(B_{cl}\) are fixed matrices over the group ring and \(E\) is the common right projection.
The identity accounts for numerical output coordinates.
For constant tuples use \(d=1,\ a_{j1}=1\), absorbing the coefficients into the \(B_{c1}\).

If (8) vanishes and \(Y\) is injective, each class vanishes separately on \(E\) at each index.
The same separation holds for ranks tending to zero if (8) has rank tending to zero and \(\nu(Y)\to0\), using rank and nullity on the closed range of the second factor including \(E\).
All constant ratios and all distinctness tests involve only finitely many words and persist along a converging sequence of markings.
One can use any \(N\) indices of a longer list having the same patterns and independent minors, since the common coordinates are recovered from those equations.

### Short rows for the neighborhood test

Use \(h=\lfloor k/\eta\rfloor\) in the neighborhood case.
For the given group alone take \(h=0,\ \eta=1\) and omit the extra row tests and this construction.
The bounds below will use
\[
  D_0=b k^2,\quad L=b^{b+1},\quad
  S=2sb\max(b,s)^h,\quad H=bL(2s+hS),\qquad N>(HD_0)^2/\eta.       \tag{9}
\]
Use \(1\le m\le H,\ 1\le d\le D_0\).
For a finite input list take all the tests of the indicated row type and all arrays of the first type satisfying (3) with representative labels products of at most \(h+b+4\) input labels, allowing the identity.
Take the entries of \(a\) from the finite set of numerical entries of the group coefficients of the \(Z_j\), together with zero and one, and require the indicated minors.
Use only all-ones single columns for \(a\) in the constant tuple option, after thinning by the palette.
These are finite lists.

Suppose (5) fails for this list.
Taking successively larger word balls and smaller positive margins, then a subsequence, we obtain a sequence along which all tested quantities converge with limits outside \((0,\eta)\).
By (7) and (9) every tested array has nullity tending to zero.
Write \(U'\simeq0\) when the rank tends to zero.
This convention allows multiplication on either side by compatible operators and finite sums, by rank subadditivity.
For the finite input lists all ranks in question are bounded by the fixed input or output sizes.

Start with an empty stack \(C\).
At each stage consider all rows of the commutators and all rows \(cZ_i,cX\) for \(c\) already in the stack.
Add any row with strictly positive limiting rank increase.
Every such increase is at least \(\eta\), so there are at most \(h\) additions.
Even in the final check every candidate belongs to (6), since the first addition has word length zero after the commutator and each addition increases that length by at most one.
Each row has at most \(S\) terms before collection.
For the resulting stack put \(E'=\pi_{\ker C'}\).
By the rank difference formula at the stop,
\[
           [X',Z_j']E'\simeq0,\qquad
           C'Z_j'E'\simeq0,\qquad C'X'E'\simeq0 .                    \tag{10}
\]
Indeed the increase equals the rank of the new row restricted to the old kernel.

Also \(C'P'\simeq0\).
In a word acting on \(P'\), replace the letters from right to left by their functions of \(X'\) on this interval.
All errors have rank tending to zero by (4), because the functional factors on the right preserve the cut.
This applies to each commutator word and the resulting functions cancel.
Thus
\[
                          (I-E')P'\simeq0                            \tag{11}
\]
since \(C'\) is injective on the complement of its kernel.

### Amplifying the relations

Use the simultaneous action of [C2200](Yin_C_A2200_v1.md#lifting-through-an-action) on the regular space tensored with \(\ell^2(\Omega)\) for a left \(G\)-set \(\Omega\), with numerical matrix indices understood.
Use subscript \(\Omega\) for this representation, including for rectangular matrices.
It is an amplification conjugated by the basis permutation \((g,p)\mapsto(g,gp)\).
For a bounded column \(B\) of finitely many group-ring matrix rows \(B_p\), use the convention
\[
              (Z_\Omega B)_p=\sum_g g Z_g B_{g^{-1}p}.
\]
In changing groups the actions below are evaluated anew, using products of conjugation actions on finite tuples.
Every finite row list occurring in a formula has the same equality pattern eventually, since testing its entries uses just finite words.

We need the following care with (10).
If \(D'E'\simeq0\) for a fixed word matrix \(D\) and \(V'\) is a column on a bounded number of action rows with \(C'_{\Omega'}V'\simeq0\), then
\[
                            D'_{\Omega'}V'\simeq0 .                   \tag{12}
\]
Here and below the columns have fixed finite input size.
Restrict the input first to the kernel of \(C'_{\Omega'}V'\), losing dimension tending to zero.
The range of \(V'\) there lies in the range of \(E'_{\Omega'}\) by the unitary identification of the representation.
Its image under \(D'_{\Omega'}\) therefore lies in the amplification of the closed range of \(D'E'\) and also in a bounded number of action rows, by finite support.
If \(Q'\) is the original range projection, the trace of the compression of \(Q'_{\Omega'}\) to \(r\) action rows equals \(r\mathrm t(Q')\).
Indeed the basis permutation fixes every vector at the group identity and the trace sums those diagonal entries.
The projection onto the intersection has trace at most this compression trace, proving (12).
This uses no finite trace estimate for the entire amplification.

We carry two relations through a sequence of splittings in the neighborhood case,
\[
         C'_{\Omega'}B'E'\simeq0,\qquad
            (X'_{\Omega'}B'-B'X')E'\simeq0 .                         \tag{13}
\]
Start with the singleton action and \(B=I\).
Both relations hold for the unsplit column \(Z'_{j,\Omega'} B'\) in place of \(B'\).
For the first apply (12) with \(D=C Z_j\) and \(V'=B'E'\).
For the second use the commutator in (10) by (12) and left multiply the second relation of (13) by \(Z'_{j,\Omega'}\).

Each time (13) holds, in the original group we have
\[
                         (X_\Omega B-BX)P=0 .                         \tag{14}
\]
Indeed by (11) the corresponding primed difference applied to \(P'\) has rank tending to zero.
Its norm is uniformly bounded.
Multiplying on the right by any continuous function of \(X'\) supported inside \((0,\epsilon)\), the squared \(L^2\) norm therefore tends to zero.
These traces converge to their unprimed values by polynomial approximation on a common compact interval and eventual agreement on each finite word test, after collecting the finite output rows.
This proves (14) on a slightly shorter interval, sufficient throughout.

For the given group test use (14) alone, starting with the same singleton.
For both tests (14) implies
\[
              Z_{j,\Omega}BP=B f_j(X)P .                             \tag{15}
\]
In fact the map \(BP\) intertwines the selfadjoint operators, so also their bounded Borel functional calculi.
Its image lies in the amplified cut, where (1) holds by unitary conjugacy.
In particular \(Z_{j,\Omega}B\) satisfies (14), without global commutation.
In this test on the given group assume for contradiction that all the arrays in our finite list are injective.

### Splitting the action rows

We describe the change to the selection in [C2200](Yin_C_A2200_v1.md#selecting-labels-and-separating-rows).
The aim is to retain (13) or (14), respectively, for each new column.
Write \(Z_j=\sum_{i=1}^b g_{i,j}A_{i,j}\), padding by zeros.
At a call take the current column \(B\), target action row \(p\) and list \(J\).
After at most \(b+1\) splittings there are at most \(L\) terms in the entire column before collection, since a split multiplication uses each input term at most \(b\) times.
Initially \(g_{i,j}^{-1}p\) is constant in \(j\) for each position \(i\).
At a general call at most \(a\) positions are constant and for each other position the preimages are pairwise distinct.
Start with \(a=b\).
Discard at most \(bL\) indices to make the nonconstant positions avoid the support of \(B\) in the action.
When \(a=0\), (15) then gives \(B_pP=0\) on a sufficiently short interval by the dense range of each nonvanishing germ on the cut.

When \(a>0\), expand (13) for the unsplit \(Z_{j,\Omega}B\), omitting the primes for the pattern selection, or just (14) for the given group test.
The right projection in these equations is common.
Apart from it there are at most \(H\) terms, with labels
\[
                              x g_{i,j} u,                            \tag{16}
\]
where \(x\) comes from \(C,X\) or is one and \(u\) comes from \(B,BX\).
The number of input labels in each product is at most \(h+b+4\) by (6) and the splitting depth.
The numerical coefficients are linear in the tuple \(v_j\) of the \(D_0\) entries of the \(A_{i,j}\).
The tuples are nonzero by (1) and the hypothesis on the spectral mass.
Thin so that the partition into equal old output rows within each equation is fixed across indices.
Those old rows themselves can vary.
Thin also so that every ratio of the form \(w_{i,j}^{-1}w_{l,j}\) for two labels in (16) is constant or takes pairwise distinct values.
Finally arrange that the numerical tuples span dimension \(d\) with every \(d\) independent, or use the constant tuples already selected.

All these selections permit any prescribed remaining size, uniformly in the input.
For the first use at most \(2^{H^2}\) colors.
For each ratio, from \((n+1)^2\) indices one can retain \(n\), since some fiber has that size or there are at least \(n\) distinct values.
For the tuple selection one may argue by induction on the ambient dimension.
Greedily choose \(n\) vectors with every subset of size at most the dimension independent.
If stuck, the remaining vectors are covered by the spans of at most \(2^n\) subsets of smaller size, all proper subspaces.
Use the induction in one of these containing sufficiently many vectors.
In dimension one all nonzero vectors qualify.
Request \(n>D_0\) throughout.
These properties persist under further restrictions of size greater than \(D_0\).

Here are precise size requirements for the remaining selection.
Use \(M_{-1}=1\) and for \(0\le a\le b\) take
\[
 R_a=N+D_0+2+\lambda^{\circ b}(M_{a-1}),\qquad \lambda(n)=(n+1)^2 .
\]
Choose \(M_a\) large enough for the discards and thinnings just described to leave at least \(R_a^{b^2+1}\) indices.
Thus \(M_b\) inputs suffice, or \(p M_b\) before the initial choice from a palette of size \(p\).

On a sublist use \(K_i\) generated by \(g_{i,j}g_{i,l}^{-1}\) over its indices.
If some pair of such groups, including a self-pair, does not commute elementwise but does so after restriction retaining at least a \(1/R_a\) fraction, restrict.
Commutations persist and at most \(b^2\) restrictions occur.
The final list \(J'\) has size at least \(R_a\).
Fix \(j_0\in J'\) and use new rows with the conjugation action on the extra tuple coordinate,
\[
  c_i=(g_{i,j}g_{i,j_0}^{-1})_{j\in J'},\qquad
  B^{(j)}_{r,c}=\sum_{i:c_i=c}g_{i,j} A_{i,j} B_{g_{i,j}^{-1}r}
                    \quad\text{on }\Omega\times G^{J'}.             \tag{17}
\]
Here \(J'\) denotes the selected list, independently of primes used for varying groups.

Each term (16) acquires tuple \(x c_i x^{-1}\), since \(x\) acts after the split multiplication.
This tuple consists of its labels multiplied on the right by the inverse of its label at \(j_0\).
Two terms therefore acquire the same tuple exactly when their ratio, first label inverted and multiplied by the second, is constant over the list.
Apply (8) in each old row pattern to \(N\) indices of \(J'\).
There are at most \(H\) classes and the coordinate entries used for \(a\) are among the allowed coefficients.
The resulting array is one of our tests.
In the neighborhood case use the primed equations on their respective rows and project on the right by \(E'\).
The constant ratios, old row patterns and tuple comparisons all persist eventually.
Equation (8) shows that the terms in each new row together have rank tending to zero there, for every \(j\in J'\).
This gives (13) for each column (17).
For the given group use (8) on \(P\) and exact injectivity to give (14) for the new columns.
This proves the required splitting even when the unsplit identities hold only after right projection.

### The end of the recursion

Use the [reduction of constant positions](Yin_C_A2200_v1.md#reducing-the-number-of-constant-positions) and [elimination at the cut](Yin_C_A2200_v1.md#elimination-at-the-cut) of C2200.
We detail the interface because (14) is restricted.
Keep a constant position \(i\) if its \(K_i\) commutes elementwise with all the constant groups, including itself.
The kept groups generate a finitely generated abelian group.
Equal tuples have the same group and the same constant status since constancy means all entries of the tuple fix \(p\).
Thus the discarded constant contributions are whole rows of (17).

For each discarded constant position \(i\) take a violating constant \(l\).
In the new action each fiber of \(j\mapsto g_{l,j}^{-1}(p,c_i)\) has size less than \(|J'|/R_a\).
Otherwise on that fiber all differences for \(l\) centralize every coordinate of \(c_i\), hence all differences for \(i\), contrary to the stopping rule.
Take \(R_a\) distinct preimages and thin for the other positions by the same constant or distinct selection.
The previously distinct positions remain distinct by projection to the old action.
Thus at each such target for each fixed new column one may recur on at least \(M_{a-1}\) indices with at most \(a-1\) constant positions.

At every call (15) is available in the given group.
With \(U_j\) the sum at \(p\) of the discarded constant contributions, it yields
\[
 B_p f_j(X)P-U_j P
   =\sum_{i\text{ kept}}(g_{i,j}g_{i,j_0}^{-1})
                          g_{i,j_0} A_{i,j} B_{g_{i,j}^{-1}p}P .
\]
The right side has at most \(bk^2\) fixed matrix terms after expansion in numerical matrix units, with left coefficients in the abelian group ring.
There are more indices than this.
This is exactly the identity used before C2200 (10).
Its elimination gives \(B_pP=C_m X^mP\) for all integers \(m\ge1\) with \(C_m\) having a power bound at infinity, by induction from the discarded rows.
In detail, after the left dependence over the abelian fraction field, a change of basis for Puiseux germs if needed and division on the right by the least order germ, each residual right ratio decays by a positive power.
Iterating gives any prescribed power of \(X\), using the child statement at a larger exponent to handle the division.
The bounded multipliers and the left fractions lie in the class closed under sums and products in [C2200](Yin_C_A2200_v1.md#operators-with-a-power-bound-at-infinity).
Torsion-freeness is used here in the original group.
Only finitely many calls occur, so the positive endpoint can be made common.
At the singleton \(P=C_1XP\) gives a power bound for the inverse of \(X\) on this cut and hence the excluded estimate on its spectral mass.
This contradiction proves the two tests.

### Transfer of a conditional run

Use \(X_i=I-T_i^2\) along the run, renumbered \(0,\ldots,n\), and take \(X=X_0,\ Z_j=X_j\) for \(1\le j\le n\).
Mark the subgroup generated by the finite data of the run and the next Gram identity so all the \(X_i\) remain positive nearby.
Indeed each Gram factor is a square of the form \(B^*B\) repeated on the diagonal, and the finite word identities persist.
The regular traces in the original group are unchanged by restriction to the subgroup by right cosets.
By [C2200 (11)](Yin_C_A2200_v1.md#reading-later-squares-on-an-earlier-cut), \(X_0\) fails every power bound and (1) holds with orders \(2^{-j}\).
The denominators and coefficient bounds give the stated label counts and a finite palette depending only on \(k,q,K\).

We verify (4), for which norm convergence in place of rank convergence would not suffice.
At a step put \(U=X_i,\ V=X_{i-1}\).
By [C2193](Yin_C_A2193_v1.md#conditional-laws-supply-the-relations), there is a polynomial \(R(x,y)=\sum r_{ab}x^a y^b\) with
\[
     \sum r_{ab}U^a V^b=0,\qquad
     x\in\operatorname{spec}(U),\quad R(x,0)=0\ \Longrightarrow\ x=0 .
\]
By [C2190](Yin_C_A2190_v1.md#locating-the-least-point) the simple root at zero extends to an analytic branch \(y=\phi(x)\) of order two, strictly increasing for small nonnegative \(x\).
All zeros in a small rectangle at the origin belong to that branch by simplicity and the denominator being nonzero there.
Write \(\psi_i\) for its local inverse on the nonnegative side, including zero.

The ordered polynomial equation persists on nearby groups.
Use [C2193 (4)–(5)](Yin_C_A2193_v1.md#what-passes-to-a-nearby-group) for the joint measure of left \(U'\) and right \(V'\) at the identity.
It is supported on \(R=0\).
For a sufficiently small upper cut \(Q_i'=\mathbf1_{[0,t_i]}(U')\), choose \(t_{i-1}>0\) small enough for \(Q_{i-1}'=\mathbf1_{[0,t_{i-1}]}(V')\) so that
\[
                       (I-Q_i')Q_{i-1}'\simeq0,\qquad
            \psi_i([0,t_{i-1}])\subset[0,t_i].
\]
The first assertion uses the absence of other limiting spectral points over zero and weak convergence, as in C2193.
Choose cuts backwards through the finite run.
On the small rectangle the joint measure gives, for any bounded Borel \(g\),
\[
             Q_i'(g(U')-g(\psi_i(V')))Q_{i-1}'=0
\]
by integrating the squared difference, extending functions arbitrarily and boundedly off the relevant intervals.
Removing \(Q_i'\) leaves an error of rank tending to zero.
Indeed \(g(U')\) commutes with \(Q_i'\), and \(g(\psi_i(V'))\) with \(Q_{i-1}'\).
The product \((I-Q_i')Q_0'\) has rank tending to zero by telescoping over successive cuts.
Thus one can replace \(g(X_i')\) on \(Q_0'\) by \((g\circ\psi_i)(X_{i-1}')\) up to rank tending to zero.
Iterating, starting with the identity function on the common bounded spectral range, gives (4) on the smaller projection \(P'\) with the same compositions as in (1).

Finally apply [C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) to the finite word conditions for (5).
Impose the equalities and take the recursive torsion-free quotient mapping onto the original marked group, so all required inequalities remain.
Its embedding in the fixed finitely presented torsion-free group preserves all these ranks by right cosets.
This proves the application.

## Current assessment

[Selected decision](#decision-reviewed-cut-separation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:17 |
| status | open |
| reason | The proposed tests and their application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Small kernels in the given group, small differences of ranks throughout a neighborhood and the signed Gram consequence. |
| argument | [Argument](#argument) | Scaling and separation, short rows, trace on finite action rows, recursive elimination and transfer of the local inverse. |
| dependency | [C2200](Yin_C_A2200_v1.md#decision-reviewed-local-powers) | Function hypotheses, action, reduction and elimination at the cut, failure of a power bound and the local orders. |
| dependency | [C2193](Yin_C_A2193_v1.md#decision-reviewed-local-rank-increases) | Ordered polynomial identities and rank estimates outside the prescribed spectral cuts, including the comparison for runs with many larger laws. |
| dependency | [C2190](Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Simple analytic least root increasing from zero and the nondegenerate law hypotheses. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed Gram data and the infinite string setting. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Recursive torsion-free realization of a finite word pattern and embedding in a fixed finitely presented torsion-free group. |
| support | [C733](Yin_C_A0733_v1.md#decision-reviewed-descent) | Attribution and comparison for the logarithmic determinant objective. |

### Decision reviewed-cut-separation

| Field | Value |
| --- | --- |
| date | 2026-12-29T03:21 |
| status | proved |
| reason | Distinct ratios separate the projected equations up to the stated nullity cost. Short stacks and finite row compressions preserve the needed ranks at nearby markings. The inverse branch transfers on both cuts even for two-point laws. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Small kernels in the given group, small differences of ranks throughout a neighborhood and the signed Gram consequence. |
| argument | [Argument](#argument) | Scaling and separation, short rows, trace on finite action rows, recursive elimination and transfer of the local inverse. |
| dependency | [C2200](Yin_C_A2200_v1.md#decision-reviewed-local-powers) | Function hypotheses, action, reduction and elimination at the cut, failure of a power bound and the local orders. |
| dependency | [C2193](Yin_C_A2193_v1.md#decision-reviewed-local-rank-increases) | Ordered polynomial identities and rank estimates outside the prescribed spectral cuts, including the comparison for runs with many larger laws. |
| dependency | [C2190](Yin_C_A2190_v1.md#decision-reviewed-conditional-half) | Simple analytic least root increasing from zero and the nondegenerate law hypotheses. |
| dependency | [C2074](Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed Gram data and the infinite string setting. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Recursive torsion-free realization of a finite word pattern and embedding in a fixed finitely presented torsion-free group. |
| support | [C733](Yin_C_A0733_v1.md#decision-reviewed-descent) | Attribution and comparison for the logarithmic determinant objective. |
| review | [R2199](../audits/reviews/Yin_R_A2199_v1.md#finding) | Independent check of both tests, uniform bounds, conditional application and the stated input interfaces. |
