---
author: Yin
---

# Polynomial frequencies with two orientations and a polynomial part

A real direction of an oblique entry can disappear from a combination of the original and reflected letters on a whole half of the matrix.
We adapt the [frequency estimate](Yin_C_F0395_v1.md#statement) for the [last-site comparison](../tasks/Yin_T_F0012_v4.md#axis-b-operators) by observing both orientations on an interval and retaining a different one at each end.

<a id="statement"></a>
## The frequency estimate

Use the [Schur system and fixed laws](Yin_C_F0607_v1.md#statement), [polynomial splitting](Yin_C_F0607_v1.md#polynomial), [scaled matrices and projections](Yin_C_F0607_v1.md#gscale) and [even prefix](Yin_C_F0608_v1.md#statement) of \(n=N-1\) old sites.
Put \(M=M_\delta,\ M'=M'_\delta\), \(\delta=N^{-1/2}\).
Here \(\Pi,\Pi_o\) project off the polynomial domain and target respectively, and \(r_*\ge1\) is the common vanishing length of normalized polynomial-block noise products.
Use \(+\) for an upper block, so it acts from a later site to an earlier one.
Write \(A^{\prime\pm}=A^{\prime\pm}(\delta)\) for the stacked maps of both signs separately.
For an interval \([a,b]\subset[0,1]\) let \(T_{a,b}\) act on states \(y\) by the following list of channels, with site \(i\) at \(i/n\),
\[
        T_{a,b} y=
          \big(\mathbf1_{[a,1]} A^{\prime +}\Pi y,\quad
                       \mathbf1_{[0,b]} A^{\prime -}\Pi y\big).           \tag{1}
\]
The entries in this list on \([a,b]\) control \(P_H\Pi y\) there with a fixed constant.

Take any fixed finite list of rational nested interval pairs \(0\le a<a'<b'<b\le1\).
Write \(l=\lceil 4B_1\rceil+1,\ r_0=r_*+2\) for fixed \(A,B_1\ge1\), and take any
\(0<\epsilon<10^{-5}(l+1)^{-2}\).
There is an \(\alpha>0\) which may be chosen before the period below.
Let \(\mathcal H\) be a subspace of the full target, of fixed bounded dimension, independent of the old inputs and supported on at most \(\alpha n\) sites in total.
Use any fixed periodic residue class \(I\), with \(C_I=\pi_I(c\otimes I_n)\).
For every \(D_1>0\), there are tests on the old inputs alone which hold almost surely eventually in each coupling and on which, outside additional probability \(O(n^{-D_1})\) jointly over old inputs and the subspace, the following holds simultaneously.
For every pair on the list and every state \(y\) with
\[
  My\in\mathcal H,\qquad
  \|T_{a',b'}y\|=1,\qquad
  \|T_{a,b}y\|\le n^\epsilon,\qquad \|y\|\le n^A                        \tag{2}
\]
we have
\[
        \operatorname{dist}(r C_I y,\mathbb Z^I)>\log n
                         \qquad(n^{r_0}\le r\le n^{B_1}).              \tag{3}
\]
The distance is the Euclidean distance in complex coordinates to the real integer lattice.
In particular the lower power \(r_0\) is independent of \(A,B_1,D_1\).
There is no uniform assertion over subspaces selected using the old inputs.

<a id="argument"></a>
<a id="spread"></a>
## Spread between two intervals

It suffices to treat a single pair at a time.
Use the [simultaneous row restriction](Yin_C_F0385_v11.md#regularization) for the old letters at a sufficiently small fixed deletion fraction, as justified by the [decision for the sitewise drift](Yin_C_F0385_v12.md#decision-sitewise-drift-reviewed).
The same restricted row norm bound holds for the conjugates.
These tests hold eventually by restriction from the original sample, starting at a smaller fraction.

For oblique colors an individual orientation on the quotient can have a kernel.
For example a combination of the two formal letters of an oblique color can eliminate its whole lower triangle.
It is important here to allow a large state at an endpoint when its coefficient pointing into the interior is zero.
For \(M_\delta y\in\mathcal H\) and fixed rational \(0\le a<a'<b'<b\le1\) we claim a simultaneous spread bound
\[
      \|\pi_{F^c}T_{a,b}y\|\ \ge\ c\|T_{a',b'}y\|
                  \qquad(|F|\le c n).                                  \tag{4}
\]
The source support fraction \(\alpha\) is taken sufficiently small for these intervals.
The exceptional probability is exponentially small on the row restriction, with a fixed additional deletion fraction as small as needed.
There is no bound on the ratio between the two whole norms in this assertion.

To prove (4), use \(u=P_H\Pi y\) and the site equations of \(M'_\delta\) on \([a,b]\), projected at the outputs by \(Q_i\) from (13) of the scaled construction.
These equations depend only on \(u\) because the noise kills \(K_H\) and the remaining shift on \(K_H\) is removed on each row.
The contribution of a state \(u\) to these rows has norm bounded by a fixed constant times the norm in (1) after the old row deletion.
For the part supported in \([a,b]\) use the old restricted rows of the whole letters and their conjugates and the bounded shifted coefficients where \(Q_i\ne0\).
Outside the interval only one orientation enters each side.
For a fixed color the needed crossing matrices of the real raw coordinates divided by \(\sqrt N\) are restrictions of fixed combinations of \(W_j,\bar W_j\).
On a line just remove the phase, and on the plane take real and imaginary parts.
The same row restriction thus bounds their action on the corresponding components of (1).
This argument uses no norm bound for an entire triangular truncation.

Here is the sparse lower estimate for these same projected equations.
Take states supported on a prescribed small set \(F\) and normalize their inner norm in (1), for \([a',b']\), to be at least \(1/2\).
Either the plus features at sites in \([a',1]\) or the minus features at sites in \([0,b']\) have a fixed positive norm.
In the first case use output rows in \((a,a')\setminus F\), and in the second use \((b',b)\setminus F\).
Each row receives the indicated features in the appropriate orientation.
For each fixed state the norm of the projected row exceeds \(c/\sqrt n\) with probability at least \(c>0\), uniformly even if the remaining features are arbitrarily large.
Indeed by (13) of the scaled construction the expected squared norm of the indicated features after projection by this row's \(Q_i\) is at least \(c\) times their total squared norm and is bounded above by that total.
With fixed positive probability in the diagonal draw the projected coefficient norm thus has a fixed floor.
On this event use the [two-copy truncated row proof](Yin_C_F0396_v1.md#spread) after dividing all incident coefficients by their total Euclidean norm.
The finite list of supported coordinate laws has positive definite covariance.
All rows used in this argument are independent for the prescribed \(F\).

For uniformity use the [two-sample hyperplane count](Yin_C_F0399_v2.md#proof) instead of a bounded-state net.
For fixed \(F\) and each of the two row intervals the test is that some real or imaginary output component exceeds a fixed smaller threshold in absolute value.
For a given row realization it is described by a fixed number of affine half spaces in at most \(C|F|\) real variables, since \(Q_i\) is fixed at that realization.
If some rational input with the indicated feature floor has fewer than a small fixed fraction of successes, choose the first such witness.
On an independent second set of rows its success count is at least twice that fraction with probability at least \(1/2\) by the independent row lower bound.
Random swaps of the paired rows give this discrepancy probability \(O(e^{-c' n})\) for any specified pattern by the signed sum bound.
There are at most \(\exp(O(|F|\log(en/|F|)))\) patterns on both samples by the affine hyperplane count there, with ties handled by a small contraction as the threshold is positive.
Choosing \(|F|\le c'' n\) sufficiently small pays for this cost and the support choices.
Pass from rational to arbitrary states with inner norm at least \(3/4\) by approximation and a smaller threshold.
The resulting norm floor survives the deletion of a small fixed fraction of rows.

Now normalize the right side norm of (4) before its scalar factor to one.
If (4) failed with a small enough \(c\), the restriction to \(F\) would have inner norm at least \(3/4\) since the two smaller lists are restrictions of the larger one.
Outside the support of the source and the old row deletion the full projected equation is zero.
Its sparse contribution there has a fixed positive norm by the preceding estimate, whereas the rest has arbitrarily small norm by the upper estimate.
Choose the two deletion fractions after the sparse floor and the final constant \(c\) after the row bound.
This proves (4).
Here one may take \(\alpha\) after the spread proof for the finite interval list, independently of the period.
If the inner norm is zero the spread assertion holds automatically.

<a id="base"></a>
## A base inverse respecting the polynomial block

Use the sparse masks in the [base construction](Yin_C_F0395_v1.md#proof) with the following permitted edges in each group \(s\).
Take a short interval \(U_s^+\) starting at \(a\) with \(V_s^+\) all sites later than this interval.
Also take \(U_s^-\) ending at \(b\) with \(V_s^-\) all sites earlier than this interval.
Use rational positive lengths small enough that both \(U_s^\pm\) are inside \([a,b]\).
Choose these lengths successively before generating the masks, with the sum at each step less than one quarter of the preceding deletion allowance for every induction using this step.
For step one use the retained spread allowance from (4).
The inverse tests are available at every fixed positive length, so only finitely many deterministic tests are needed.
Use half-open endpoints when needed so \(V_s^+\) contains only sites strictly after \(U_s^+\), and \(V_s^-\) only sites strictly before \(U_s^-\).
Mark at most one group and orientation for each edge and color, with the same probability \(n^{-1/2}\) for each eligible choice.
The extra finite factor is harmless.
For fixed group, orientation and color the corresponding rectangular mask has independent entries, and all its active coordinate differences have the given bounded conditional block laws.
Together the two orientations form one independent change \(E_s\).
All bounds (4) of the cited construction hold on each rectangle separately, also for the individual real coordinate arrays and the independent difference versions as used below.
The proof uses the same centered walk bound, adding only fixed factors.
More explicitly, a mark is active when its entire raw coordinate block lies in a fixed ball on which the conditional covariance is positive definite.
This has a fixed positive probability \(p_j\) in each color by second-moment convergence on its real span.
Reveal the marks and the ball indicators, inactive values, independent base draws from those conditional balls at active positions, all diagonal labels and \(\mathcal H\).
Let \(W_*\) denote this base tuple and \(M_*\) its scaled matrix.
With independent fresh conditional draws we have
\[
                         M=M_*+n^{-1/4}\sum_{s=1}^l E_s .
\]
Each summand on a rectangle has scale \(\sqrt{n/N}/\sqrt d\) in its raw differences, \(d=\sqrt n\).
The active mask \(J_{sj}\) on either rectangle has row degrees at most \(3d\) and
\(\|J_{sj}-(p_jd/n)\mathbf1\mathbf1^{\mathsf T}\|\le n^\epsilon\sqrt d\).
Use the norm tests \(\|E_s\|\le n^\epsilon\), and this same bound on each individual normalized coordinate matrix before combining channels, allowing a fixed constant in these estimates.
All these tests have unconditional failure \(O(n^{-D_1})\) by the cited sparse changes argument.
The full base perturbation is \(O(n^{-1/4+\epsilon})\) in norm, also for the quotient and each letter.

Take \(\epsilon'>0\) sufficiently small in terms of \(\epsilon\) and the symbols, and \(\eta>0\) sufficiently small at the end.
The remaining old tests are the following.

* Use the [positive inverse counts](Yin_C_F0608_v1.md#statement) for the finitely many interior input intervals used in the induction, with inverse cutoffs \(n^{-\epsilon}\), and the [low counts](Yin_C_F0608_v1.md#counts) for \(M,M'\) below \(2n^{-\epsilon'}\), each count at most \(\eta n/\log n\).
  The low counts can also be taken at \(n^{-\epsilon}\).
* Use the counts above \(n^{\epsilon'}/2\) for the singular values of all old letters and the absolute raw diagonals in the third group, with the same bound \(\eta n/\log n\).
  For the letters use the [sample power bound](Yin_C_F0393_v1.md#paths).
  For the diagonals use the finite second moment and the binomial tail, since the expected fraction is \(O(n^{-2\epsilon'})\).

These are eventually valid tests on the original old data, independently of any chosen subspace.
The upper counts pass to the base at \(n^{\epsilon'}\) and the lower counts at \(n^{-\epsilon'}\) by the perturbation norm on the indicated tests.

In the block form of \(M_*\) with the polynomial channel space first, call the two top blocks \(B,D\) and the lower right block \(M'_*\).
Write \(G'\) for the inverse of \(M'_*\) retaining singular values at least \(n^{-\epsilon'}\).
Use
\[
              G_*=
      \begin{pmatrix}
          \widehat B^{-1}&-\widehat B^{-1}\widehat D G'\\
          0&G'
      \end{pmatrix}.                                                      \tag{5}
\]
Truncate the first-family letters and the second-group reflected letters above \(n^{\epsilon'}\) in singular values, and the raw diagonals from the third group at this same bound in absolute value.
In the hatted blocks reconstruct the third-group letters by \(\widehat Y_j=\widehat X_j-2\delta\widehat H_j\).
This preserves the bounded scaled coefficients and costs only the sum of the discarded ranks up to fixed factors.
The polynomial block inverse still has a uniform polynomial bound in the norms of the hatted letters and raw diagonals.
Its constant coefficient at all letters and diagonals zero is uniformly invertible by the invertibility of \(B_0\) and its triangular splitting for the two spaces killed by specialization.
All normalized noise products of length \(r_*\) still vanish since the transformations are constant two-sided basis changes at each positive \(\delta\), and the noises are linear combinations of the original noises.
The geometric inverse therefore terminates uniformly, including the raw diagonal terms.
Products of \(r_*\) hatted inverses alternating with arbitrary edge changes likewise vanish in that block.
Since \(B^{-1}\) is polynomial, \(\|G_*\|\le n^\epsilon\) by choosing \(\epsilon'\) small.
Both \(I-G_*M_*\) and \(I-M_*G_*\) have rank \(O(\eta n/\log n)\).
Indeed first replace \(B,D\) in \(M_*\) by their hatted versions at that rank cost, then use the two defects of \(G'\).
Write \(G_M,G_{M'}\) for the original inverses retaining singular values at least \(n^{-\epsilon}\).
In passing the positive inverse tests to this base, subtract \(G_*\) from \(G_M\) by
\[
          G_M-G_*=G_M(M_*-M)G_*+
                  G_M(I-M_*G_*)-(I-G_M M)G_* .
\]
The norm of the first term is \(O(n^{-1/4+3\epsilon})\), and the rest have rank \(O(\eta n/\log n)\).
The corresponding identity works for \(G_{M'}\) and \(G'\).
Thus the positive inverse tests hold with \(G_*,G'\) at the base with half the margins.
We now restrict the revealed data just to these base bounds and transferred margins and the good masks.
When working conditionally we impose the new norm tests inside the events being estimated.
We never condition the fresh product law on them.

<a id="difference"></a>
## Mixed differences on a finite net

For each such change, and also for a difference of two versions, its quotient action on \(\Pi y\) depends only on \(T_{a,b}y\).
Indeed a plus mark uses the plus feature at its later endpoint and the minus feature at the earlier endpoint, and the same ordering holds on a minus rectangle with input and injection sites exchanged.
All selected features are present in (1).
Thus the norm of this quotient action is at most \(C n^\epsilon\|T_{a,b}y\|\) on the individual coordinate norm tests.
Using (5) in the scaled system gives
\[
     \|T_{a,b}(w-y)\|
          \le C n^{-1/4+2\epsilon}\|T_{a,b}y\|=o(1)
\]
for the base vector \(w=(I+n^{-1/4}G_*\sum_s E_s)y\).
If (2) holds then
\[
     w\in G_* \mathcal H+\operatorname{ran}(I-G_*M_*),\qquad
                       \|w\|\le2 n^A .
\]
This follows from \(w=G_* M y+(I-G_*M_*)y\).
The revealed subspace has dimension \(O(1+\eta n/\log n)\).
In its ball of this radius take a net of mesh \(n^{-B_1-3}\).
Keep net points \(v\) with \(\|T_{a,b}v\|\le2 n^\epsilon\) and the lower bound (4) for this outer list with a fixed positive right side, allowing a factor two loss.
Such points cover (2) on the spread event.
For each point \(v\) put \(Y(v)=(I+n^{-1/4}G_*\sum_s E_s)^{-1}v\).
Under the norm tests this inverse has norm at most two.
Mesh the frequencies to accuracy \(n^{-A-3}\) in each of the ranges
\[
         r=n^{k/4+\xi},\qquad 1/8\le\xi\le3/8,\qquad
                                  r_*+1\le k\le l .
\]
They cover (3) whenever its frequency interval is nonempty.
Together these nets have at most \(\exp(O_{A,B_1}((1+\eta n/\log n)\log n))\) pairs, allowing dependence of the constant on the fixed dimension data.
The approximation costs \(o(1)\) after scaling.
It suffices to bound the conditional event of lattice distance at most \(2\log n\) for \(r C_I Y(v)\) at a fixed net pair together with the norm tests.

As in the [mixed difference proof](Yin_C_F0395_v1.md#difference), take two independent versions of each of the first \(k\) groups and one of every other group.
The intersection over all \(2^k\) choices has probability at least the original conditional probability to power \(2^k\) by successive Cauchy–Schwarz and Jensen.
Use the signed sum of \(Y(v)\) over the choices, positive on all first versions.
Put \(D_i=E_i^{(1)}-E_i^{(0)}\) and let \(D'_i\) denote its quotient.
All active differences in these maps use fresh differences of bounded conditional draws with the base draws cancelled.
The geometric expansion loses all terms missing one of the first \(k\) groups.

The first application of any changed matrix in every surviving product may be replaced by its quotient action followed by the coordinate inclusion \(\Pi_o^*\), before applying \(G_*\).
The discarded part lands in the polynomial block after the first inverse, so it vanishes after the next \(r_*\) factors.
This also applies to every longer term in the geometric series.
Consequently one may start the recursion with the feature vector \(v_\varnothing=T_{a,b}v\).
At a singleton use
\[
          v_{\{i\}}=G_*\Pi_o^* D'_i\Pi v ,
\]
where \(D'_i\) is the quotient of the difference \(D_i\), evaluated by extraction from \(v_\varnothing\).
For larger sets put
\[
                           v_S=\sum_{i\in S}G_* D_i v_{S\setminus\{i\}} .
\]
Indeed after the first application all terms can be estimated in the full norm, and every ordered product of length \(h\ge1\) after this replacement has norm at most \(C_l^h n^{(2h+1)\epsilon}\) before its small power prefactor.
Thus the signed sum is
\[
              (-n^{-1/4})^k v_{[k]}+
                        O_l(n^{-(k+1)/4+(2k+3)\epsilon})
\]
by summing the norm-convergent remainder, with \(\|v_S\|\le C_l n^{(2|S|+1)\epsilon}\) for nonempty \(S\).
The integer lattice is closed under signed sums.
On the intersection the distance from \(n^\xi C_I v_{[k]}\) to the lattice is at most \(O_l(\log n+n^{\xi-1/4+(2k+3)\epsilon})=o(n^\xi)\).
Its squared norm is \(O_l(n^{2\xi+(4k+2)\epsilon})=o(n)\).
Thus a nearest lattice vector is supported on only \(o(n)\) sites.

<a id="induction"></a>
## Spread after repeated differences

Following the [induction on differences](Yin_C_F0395_v1.md#induction), use coefficient bounds \(n^{L_s}\) where \(L_s=100(l+1)(l+1-s)\epsilon\).
At step \(1\le s<k\) observe \(P_H\Pi v_{[s]}\) on \([a,b]\), and at \(s=k\) observe \(C_I v_{[k]}\).
At each step add arbitrary constant channel maps of norms at most \(n^{L_s}\) applied to \(v_T\) for \(T\subsetneq[s]\) on the same output sites.
Include \(v_\varnothing\) in its own channel dimension.
We prove a fixed positive lower norm after every deletion of a sufficiently small fixed fraction of output sites, with conditional failure \(O(e^{-c_s n})\) on the difference norm tests through that step.
At step zero use just the retained net point's lower bound on \(v_\varnothing\) after small deletions.
The preliminary lengths of \(U_s^\pm\) are chosen after the previous deletion fraction, as specified above.

Condition on all earlier differences, with their norm and spread tests.
For fixed added maps and proposed output deletions, multiply the resulting output by \(\sqrt n\) and use the site features
\[
           (x_b^0,x_b')=\sqrt n\,(v_{[s-1]}(b),
                              (v_T(b))_{T\subsetneq[s-1]}) .
\]
Here and in column estimates \(b\) as a site subscript denotes an index, distinct from the upper endpoint of the outer interval.
Ignore both \(U_s^\pm\) and the \(o(n)\) sites whose feature norm exceeds \(n^{3(l+1)\epsilon}\) when choosing weights.
The last count follows from the norm estimates on the finite list of previous vectors.
For \(s\ge2\) take weights supported only on the remaining interior sites of \([a,b]\).
They may be chosen of modulus at most one with
\[
    n^{-1}\sum_b w_b(x_b^0,x_b')=(z,e),\qquad
          \|P_H\Pi z\|\ge c_1,\qquad
          \|e\|\le C n^{(2l+1)\epsilon-L_{s-1}} .                      \tag{6}
\]
Indeed, for every matrix \(T\) of Hilbert–Schmidt norm at most \(n^{L_{s-1}}\) the sum of norms of \(P_H\Pi x_b^0+T x_b'\) on these sites divided by \(n\) has a fixed positive floor.
Otherwise delete another half of the previous deletion allowance to make every norm small by the average, contradicting the preceding squared norm floor.
Use separation from a smaller ball in the average of Euclidean norms, with the coefficient ball taken in Hilbert–Schmidt norm.
The resulting dual vectors \(u_b\) have norms at most one and satisfy
\[
   \Re n^{-1}\sum_b u_b^*P_H\Pi x_b^0
        - n^{L_{s-1}}\left\|n^{-1}\sum_b u_b(x_b')^*\right\|_{\rm HS}
             \ge c_2>0 .
\]
Take \(w_b\) to be the conjugate of one component of \(u_b\) giving a positive constant contribution to the first sum.
The whole first sum has size \(O(n^{(2l+1)\epsilon})\), giving the bound on the same component of the matrix in the second term.
This proves (6).

At step one the same average argument gives a fixed positive average for the modulus of one component of \(x_b^0\) on the remaining sites, using the whole list (1).
Choose the plus or minus rectangle according to that component.
Its \(V_s^\pm\) contains every remaining site where this component can be nonzero.
Align the phases on those sites and extend the weights by zero.
Then the mean \(z\) of the first feature has a fixed lower bound on its corresponding color and direction component, and there are no earlier features.

<a id="compression"></a>
### The two rectangles

For step one use this component in the quotient and observe \(P_H\) after \(G'\) on the outer interval.
This is a nonfinal step since \(k\ge r_*+1\ge2\).
For \(s\ge2\), the joint lower bound from the scaled matrices gives a sign, color and direction for which
\[
                    \|A^{\prime\pm}_{j\nu}(\delta)\Pi z\|\ge c_2>0.
\]
Use that rectangle.
The weights in (6) are supported in its \(V_s^\pm\).
At a nonfinal step the leading column uses the quotient inverse \(G'\) on that input with observation \(P_H\) on \([a,b]\).
At the final step the full input \(A^\pm_{j\nu}(\delta) z\) has at least the norm of its quotient component, and the observation is \(C_I\) on \(G_*\).
For the indicated inputs use the [scaled inverse tests](Yin_C_F0608_v1.md#statement) transferred to \(G_*,G'\), taking any fixed interior rational subinterval of \(U_s^\pm\).
They yield a fixed positive fraction of singular values above a fixed positive floor for the columns over those injection sites before the small deletion losses.

We verify that these columns are detected on the original map.
Use the [two-orientation compression](Yin_C_F0395_v1.md#compression) with injection site \(u\in U_s^\pm\) and input site \(b\in V_s^\pm\).
For the selected coordinate in an active block the column of the scaled output has the form
\[
             \frac{\sqrt{n/N}}{\sqrt d}\big(H^+_u x_b+H^-_b x_u\big),
           \qquad x_b=(x_b^0,x_b'),
\]
using \(+\) here for the map into \(U_s^\pm\) and \(-\) for the returning one, with their physical order interchanged on the minus rectangle.
When the right-hand feature is \(v_\varnothing\), the corresponding injection extracts the relevant oriented coordinate and includes it by \(\Pi_o^*\).
These are fixed maps of bounded norm for each rectangle.
All other injections are the actual oriented coefficient matrices.
The ordered product expansion splits at its unique \(D_s\).
Only the term having all earlier indices on the right contributes to the leading feature.
For a unit feature coordinate the entire matrix of injection columns has norm bounded by \(C_l n^{2l\epsilon+L_s}\), from at most \(l\) base inverses and \(l-1\) difference maps together with the output map.
For clarity, whenever the changed factor has no previously applied factor on its right it acts on \(v_\varnothing\) by the singleton rule.
If there are already factors on its right, they sum to the full earlier \(v_T\) for the corresponding nonempty index set, including its own singleton rule at the first application.
Every factor on the left of the changed one uses the ordinary full operator.
Thus no omitted component of the original net point occurs in these columns.

For each injection site combine the columns with coefficients \(w_b/\sqrt d\), a right multiplication of norm at most \(\sqrt3\) by the degree bound and disjointness of columns.
The forward argument of \(H^+_u\) becomes
\[
            d^{-1}\sum_b J_{sj}(u,b) w_b x_b ,
\]
up to the common factor \(\sqrt{n/N}\).
Its root mean square deviation from \(p_j(z,e)\), using denominator \(n\), is \(O_l(n^{-1/4+(2l+2)\epsilon})\) by the mask norm bound and the feature norms.
Drop the \(o(n)\) columns with error above \(n^{-1/8}\) and those with large injection-site features as in the earlier cutoff.
The injection matrix operator bound makes the first error \(o(1)\) in norm, by diagonal multiplication on each of the fixed feature coordinates.
The term from \(e\) costs \(o(1)\) by \(L_{s-1}-L_s=100(l+1)\epsilon\).
The reflected columns have the same formula as in the cited compression, namely a sum over feature coordinates \(f\) of
\[
            H^-_f\operatorname{diag}(w_b) J_{sj}^{\mathsf T}
                                      \operatorname{diag}(x_{u,f})/d ,
\]
where the columns of \(H^-_f\) are the injections of that feature at \(b\).
The mean of the mask gives bounded rank.
The centered remainder on retained columns has norm \(O_l(n^{2l\epsilon+L_s-1/4+\epsilon+3(l+1)\epsilon})=o(1)\).
This accounts for both orientations of each physical input.
Consequently a positive fraction of singular values retain a positive floor after small enough fixed output deletions, since each deleted site costs at most the fixed number of output channels in rank.
The bound passes to the real input map by stacking real and imaginary parts, whose complexification gives the complex matrix after a left map of norm at most \(\sqrt2\).
Although a single direction was selected to bound singular values, the probability estimate uses whole independent bounded coordinate blocks.

<a id="return"></a>
## Restoring the original draw

Use the [projection and net estimate](Yin_C_F0395_v1.md#probability) on the real map just obtained.
The terms without \(D_s\) give a fixed translation.
A small norm would require the orthogonal projection of the active inputs onto a subspace of dimension at least \(c n\) to be within a sufficiently small fixed multiple of \(\sqrt n\) of a fixed vector.
Bounded independent blocks with positive covariance on the actual coordinates give probability \(O(e^{-c' n})\) uniformly in that vector.
Choose the deletion fraction small enough to cover the union over deletions, and use a mesh of width \(n^{-2}\) in the fixed-dimensional balls for the added maps.
It has polynomial size and costs \(o(1)\) on the norm tests.
This proves the induction, estimating the joint failure with the new norm tests before any conditioning on those tests.
The interval choices preceding each step depend only on the constants already fixed.

Taking the added maps zero at the last step contradicts the lattice estimate after deleting the \(o(n)\) sites supporting the nearest lattice vector, outside the stated exponential failure.
Taking the \(2^k\)-th root retains exponential decay uniformly for the finite list of \(k\)'s.
Choose \(\eta\) small enough to absorb the net of source states and frequencies.
Include the original unconditional norm and mask failures and the spread exceptions.
This gives the claimed \(O(n^{-D_1})\) bound jointly with the old tests, uniformly for the independent source as stated.

## Current assessment

[Selected decision](#decision-frequencies-reviewed)

## Assessment history

### Decision frequencies-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:51 |
| status | open |
| reason | The proof uses two overlapping interval observations and mixed differences of the polynomial part. Independent review of the simultaneous frequency assertion is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Frequency estimate](#statement) | All states satisfying both interval bounds on the indicated old tests, polynomial frequency range and joint probability over an independent source. |
| argument | [Spread between intervals](#argument) | Whole proof beginning with the row tests and simultaneous sparse estimates. |
| support | [Base](#base) | Two oriented rectangles, conditional masks, polynomial inverse and quotient truncation. |
| support | [Differences](#difference) | Choice of nets, disappearance of the polynomial part and integer lattice sparsity. |
| support | [Induction](#induction) | Spread after small site deletions and separation from earlier feature maps. |
| support | [Compression](#compression) | Observations at the first and later stages, ordered columns and reflected errors. |
| support | [Return](#return) | Projection estimate, meshes, all versions and joint probability bound. |
| dependency | [frequency estimate](Yin_C_F0395_v1.md#statement) | Earlier one-orientation observation and the distance convention. |
| support | [last-site comparison](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation for concentration of the last-site determinant. |
| dependency | [Schur system and fixed laws](Yin_C_F0607_v1.md#statement) | Fixed entry laws and the observation row. |
| dependency | [polynomial splitting](Yin_C_F0607_v1.md#polynomial) | Normalized noise products on the polynomial block. |
| dependency | [scaled matrices and projections](Yin_C_F0607_v1.md#gscale) | The scaled system, two oriented maps, their kernel and the site projections. |
| dependency | [scaled inverse tests](Yin_C_F0608_v1.md#statement) | Finite margins at interval and periodic outputs. |
| dependency | [simultaneous row restriction](Yin_C_F0385_v11.md#regularization) | Simultaneous restriction of row norms. |
| dependency | [decision for the sitewise drift](Yin_C_F0385_v12.md#decision-sitewise-drift-reviewed) | Decision covering the mixed-domain comparison. |
| dependency | [two-copy truncated row proof](Yin_C_F0396_v1.md#spread) | Conditional row lower bound at finite second moments. |
| dependency | [two-sample hyperplane count](Yin_C_F0399_v2.md#proof) | Pattern estimate without an upper bound on the state norm. |
| dependency | [base construction](Yin_C_F0395_v1.md#proof) | Sparse changes, conditioning and operator norm estimates. |
| dependency | [low counts](Yin_C_F0608_v1.md#counts) | The small-rank losses at the base cutoffs. |
| dependency | [sample power bound](Yin_C_F0393_v1.md#paths) | Large-value counts for the input letters. |
| dependency | [mixed difference proof](Yin_C_F0395_v1.md#difference) | Differences over independent versions and the lattice argument. |
| dependency | [induction on differences](Yin_C_F0395_v1.md#induction) | Earlier features, coefficient budgets and choice of intervals. |
| dependency | [two-orientation compression](Yin_C_F0395_v1.md#compression) | Oriented column expansion and rank cost of the reflected edges. |
| dependency | [projection and net estimate](Yin_C_F0395_v1.md#probability) | Independent bounded-block projection, concentration and the final nets. |

### Decision frequencies-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:01 |
| status | proved |
| reason | The independent review verifies the covering of the polynomial frequencies, the lattice exponents and the conditional draws on the two rectangles. The exceptional probability is joint with the old tests, for each independent source law as stated. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Frequency estimate](#statement) | All states satisfying both interval bounds on the indicated old tests, polynomial frequency range and joint probability over an independent source. |
| argument | [Spread between intervals](#argument) | Whole proof beginning with the row tests and simultaneous sparse estimates. |
| support | [Base](#base) | Two oriented rectangles, conditional masks, polynomial inverse and quotient truncation. |
| support | [Differences](#difference) | Choice of nets, disappearance of the polynomial part and integer lattice sparsity. |
| support | [Induction](#induction) | Spread after small site deletions and separation from earlier feature maps. |
| support | [Compression](#compression) | Observations at the first and later stages, ordered columns and reflected errors. |
| support | [Return](#return) | Projection estimate, meshes, all versions and joint probability bound. |
| dependency | [frequency estimate](Yin_C_F0395_v1.md#statement) | Earlier one-orientation observation and the distance convention. |
| support | [last-site comparison](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation for concentration of the last-site determinant. |
| dependency | [Schur system and fixed laws](Yin_C_F0607_v1.md#statement) | Fixed entry laws and the observation row. |
| dependency | [polynomial splitting](Yin_C_F0607_v1.md#polynomial) | Normalized noise products on the polynomial block. |
| dependency | [scaled matrices and projections](Yin_C_F0607_v1.md#gscale) | The scaled system, two oriented maps, their kernel and the site projections. |
| dependency | [scaled inverse tests](Yin_C_F0608_v1.md#statement) | Finite margins at interval and periodic outputs. |
| dependency | [simultaneous row restriction](Yin_C_F0385_v11.md#regularization) | Simultaneous restriction of row norms. |
| dependency | [decision for the sitewise drift](Yin_C_F0385_v12.md#decision-sitewise-drift-reviewed) | Decision covering the mixed-domain comparison. |
| dependency | [two-copy truncated row proof](Yin_C_F0396_v1.md#spread) | Conditional row lower bound at finite second moments. |
| dependency | [two-sample hyperplane count](Yin_C_F0399_v2.md#proof) | Pattern estimate without an upper bound on the state norm. |
| dependency | [base construction](Yin_C_F0395_v1.md#proof) | Sparse changes, conditioning and operator norm estimates. |
| dependency | [low counts](Yin_C_F0608_v1.md#counts) | The small-rank losses at the base cutoffs. |
| dependency | [sample power bound](Yin_C_F0393_v1.md#paths) | Large-value counts for the input letters. |
| dependency | [mixed difference proof](Yin_C_F0395_v1.md#difference) | Differences over independent versions and the lattice argument. |
| dependency | [induction on differences](Yin_C_F0395_v1.md#induction) | Earlier features, coefficient budgets and choice of intervals. |
| dependency | [two-orientation compression](Yin_C_F0395_v1.md#compression) | Oriented column expansion and rank cost of the reflected edges. |
| dependency | [projection and net estimate](Yin_C_F0395_v1.md#probability) | Independent bounded-block projection, concentration and the final nets. |
| review | [Independent review](../audits/reviews/Yin_R_F0615_v1.md#finding) | Independent review of the simultaneous frequency estimate with two orientations, mixed differences and polynomial terms. |
