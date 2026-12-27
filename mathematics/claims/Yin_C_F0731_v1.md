---
author: Yin
---

# Prescribing both responses when the upper directions rotate

<a id="statement"></a>
## The ordered component model

For the [singular evaluation convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take [the dependent components with conditional fluctuations](Yin_C_F0727_v1.md#statement), including all the normalized covariance, independence, zero diagonal, (L-off), coupling and full record assumptions on the real variables.
We allow the physical axes of each letter to be rotated by an arbitrary deterministic angle, common over its strict upper positions at each size.
Thus, possibly after the allowed common diagonal unitary change on sites, write
\[
           W_{j,il}=\chi_j(a_j X_{j1,il}+{\rm i} b_j X_{j2,il}),
            \qquad |\chi_j|=1,\quad a_j^2+b_j^2=1,\quad
                                      |a_j|\ge1/\sqrt2\quad(i<l).
\]
Here \(a_j,b_j\) are deterministic real numbers and \(X_{j\lambda,il}\) is the corresponding real raw component divided by \(\sqrt n\).
One component is allowed with \(b_j=0\), omitting the second variable.
All the phases and weights can vary with size.
Use symmetric zero-diagonal arrays \(X\) for the components and Hermitian reflection with zero diagonals for the physical letters.
All strict flags are allowed.
Use \(g\) for the total number of components.

For each letter choose the reference sign from the larger of \(|\Re\chi_j|,|\Im\chi_j|\), taking positive in a tie.
Use deterministic subsequences with fixed signs and component counts.
On each individual compact regular chart and sheet use the [ordered coefficients and signed reference](Yin_C_F0722_v1.md#coefficients) at zero shift.
For component \(\lambda\) take the corresponding phase \(\zeta_\lambda=\chi_j\) or \({\rm i}\chi_j\), and the matrix \(A_\lambda=a_j A_j\) or \(b_j A_j\) in
\[
      N_\lambda^+=\operatorname{diag}
           (\zeta_\lambda A_\lambda,\bar\zeta_\lambda A_\lambda^{\mathsf T}),
           \qquad N_\lambda^-=\Phi(N_\lambda^+),
              \qquad N_0=\operatorname{diag}(A_0,A_0^{\mathsf T}).
\]
We use the single component index \(\lambda\) when the original letter \(j\) is understood.
Use the supports, solution matrices, parameters, constraints and targets in the [simultaneous prescription and cost (2)](Yin_C_F0727_v1.md#prescription) on disks of radius at least \(n^{-1/4}\).
Use [the interior ordinary sites and translations](Yin_C_F0730_v1.md#statement).
Require the primary supports, tested centers and their extra leaf supports to be inside \([n/4,3n/4]\).
Use the original full equations with the ordered coefficients on these arrays and their Gaussian border correction lists.
Use the same reference middle matrices, placed on the one or two drives, with the same scalar axis parameters and support and width hypotheses.
Then that prescription holds, with the same almost sure and simultaneous quantifiers.
In particular it allows arbitrarily small phase differences and arbitrarily small transverse coefficients.
We prove the statement for the prescribed physical matrices, without a lower bound for all directions in the span of their coefficient images.

<a id="argument"></a>
<a id="reference"></a>
## The joint reference and the scalar observation to be proved

Keep \(d=m+3q\) and take a tuple of \(h\) levels as in [the joint actions of the disk prescription](Yin_C_F0727_v1.md#actions).
The ordinary reference noise \(\operatorname{diag}(A_j,\sigma_j A_j^{\mathsf T})\) is a bounded linear combination of the two orders of component 1.
Indeed divide the sum or difference by \(2 a_j\Re\chi_j\) or \(2{\rm i}a_j\Im\chi_j\) according to its reference.
This gives a common bounded substitution and the same uniform idempotent \(e\) on the noisy factors of the reference flag.
Also each individual direction has a boundedly invertible substitution by the [one-direction argument](Yin_C_F0726_v1.md#application), using component 1 only.
For the tuple use a common auxiliary order and intersect the finitely many determinant open sets at each numerical choice.
Continuity and compactness give fixed bounds and finite choices.
There is no need to change the reference matrices in the determinant argument.

Every normalized word with at least \(d\) noises of either order and fixed upper length has a bounded expansion through \(e\).
The assertion follows by inserting \(e+(I-e)\) at the first \(d\) positions in each word as in the joint actions, since all component noises are zero on the noiseless diagonal blocks.
The [single-level middle maps supported at different levels](Yin_C_F0727_v1.md#levels) have the same polynomial cost outside the indicated deterministic product area \(o(n^{-h})\).
This assertion uses just the signed reference, including its nonconstant ideals and signs, and the conversion on component 1 above.

Write \(x_i\) for the stacked inputs to the full equations and \(\mathbb N_\lambda^\pm\) for the repeated left actions of the two orders, with \(\mathbb N_0\) the drift.
The columns are the two matrix blocks on each drive of each primary axis as in [the full equations (3)](Yin_C_F0727_v1.md#full).
Let \(P\) denote the bounded primary source support and \(G_0\) the unmasked independent Gaussian lists there.
Use \(\phi_i(L),\psi_i(H)\) for scalar evaluations by any row on these stacked columns, retaining the notation of that argument.
Fix any required positive observation fraction \(\eta\).
For a set \(J\subseteq[n]\setminus P\) of size at least \(\eta n\) suppose
\[
                         |\phi_i(I)|\le 1\quad (i\in J).
\]
Let \(L_n=n^2 e^{n^\nu}\), with \(\nu\) from the conditional fluctuations.
We claim that almost surely eventually, on every such test,
\[
 \begin{aligned}
   |\phi_i(L)|+|\psi_i(H)|&\le L_n^{C_h}\exp(C_h(\log n)^2)
                      &&(L\in\mathscr I,\ H\in\mathscr F,\ i\in[n]),\\
                      \phi_i(I)&=s Y_i^\circ+e_i',\qquad
                   |e_i'|\le L_n^{C_h}\exp(C_h(\log n)^2)
                      &&(i\in[n]).                                  \tag{1}
\end{aligned}
\]
Here the first line uses bounded through expressions with the indicated \(e\) and the finite list convention of the joint actions and \(Y_i^\circ\) is the common column of values at \(i\) of all products of at most \(d\) **strict triangles** \(X_{\lambda,\pm}\) on site units of \(P\), including the empty product.
The coefficients \(s\) are unrestricted.
Its length is bounded by \(|P|\sum_{j=0}^d(2g)^j\), independently of \(h\).
This test allows observations all in a single short interval, with the constants depending on \(\eta\).

<a id="gaussian"></a>
## Detecting the full Gaussian coefficients on an observed part

For a terminal \(H\), at all sites the full system gives
\[
  \phi_i(HN_0)+\sum_{\lambda,\,l\ne i}X_{\lambda,il}
                    \phi_l(HN_\lambda^{[i,l]})=\psi_i(H).
                                                                         \tag{2}
\]
On \(P^c\) the right side is a scalar column from \(G_0\).
Use \(h_*=(\log n)^{3/2}\).
We prove that the coefficients of this Gaussian column in the full terminal list are bounded by \(e^{C h_*}\), simultaneously under the scalar hypothesis before (1).
The count of columns of \(G_0\) is deterministically \(o(n)\).

Divide the observations into three ordered groups \(J_l<J_c<J_r\), each of size at least \(\eta n/4\).
Use [the full-square estimate (2)](Yin_C_F0730_v1.md#full) with \(J_l\) to control the plus noise images on all sites to its right, and with \(J_r\) to control the minus noise images on all sites to its left.
Use the padded cyclic dual on the combined \(h\) levels.
The Gaussian forces are prescribed translations in that estimate, with the remaining support in \(P\).
The observation norm is at most \(\sqrt n\), so the tested images have norm at most \(e^{C h_*}\) outside an arbitrarily small fixed fraction on the respective sides, **without** projecting off the drift of the common noise kernel.
In particular on \(J_c\) both images and the scalar observation are bounded off these exceptions.
The input list consists of the empty word and positive words, each positive word ending in a noise with a bounded terminal prefix.
Thus the drift term in (2) is bounded by the same type of estimate at those good observed sites.

Write \(F\) for the union of the exceptions from the two tests with \(P\).
On \(J_c\setminus F\) the contributions to (2) from all \(l\notin F\) cost \(e^{C h_*}\), using the polynomial norm bounds of the triangles.
Indeed every \(l\) to the left of such a row uses a minus image covered by the right test, and conversely.
Project off all the triangle columns on \(F\).
The remaining restriction of \(G_0\) has least stretch at least a fixed \(c_*>0\) almost surely eventually, uniformly in the chosen sets.
To check this, choose \(|F|/n\) sufficiently small relative to \(\eta,g\), so the projected dimension on any such \(J_c\setminus F\) is at least \(\eta n/8\).
For fixed sets condition only on the scalar letters.
For any unit coefficient column the squared norm after projection is a sum of at least \(\eta n/8\) independent exponentials of mean \(1/n\).
Its lower tail below a sufficiently small fixed constant has an arbitrarily large fixed exponential rate by its Laplace transform.
The unprojected Gaussian operator has bounded norm off summable probability by the fixed sphere net argument of [the bounded letter estimate](Yin_C_F0715_v1.md#cap).
Thus a fixed fine net on \(o(n)\) coefficient coordinates, followed by the exponential set union, proves the assertion.
This proves the claimed Gaussian bound.
No data-dependent selection of the good rows is conditioned upon in the proof.
Consequently \(\psi_i(H)\) is bounded at this cost on all sites off \(P\), for all bounded terminal expressions.

<a id="shrink"></a>
## Shrinking the exceptional set in both directions

We give details of the ordered version of [the two full exterior tests](Yin_C_F0724_v1.md#exterior), using [the vector difference argument](Yin_C_F0727_v1.md#full).
Consider a fixed interval \(I_0\) of relative size bounded below by \(c_0>0\).
For a set \(F\) of \(s\) column sites use outputs
\[
           \sum_{l\in F,\lambda}X_{\lambda,il} a_{\lambda l}^{[i,l]},
                                              \qquad i\in I_0\setminus F.
\]
Use either one of the following tests.
If every output has modulus at most \(H_*\), then on the sites of \(F\) **to the right of** \(I_0\) count a site as large when its plus vector has Euclidean norm above \(L_n H_*\).
On the sites **to the left of** \(I_0\) use the minus vector instead.

* If \(s\le\Delta n\) for sufficiently small fixed \(\Delta>0\), there are at most \(O(n^{1-\delta})\) large sites.
* If \(1\le s\le C_0 n^{1-\delta}\) for fixed \(C_0\), there are fewer than \(s/n^{\delta/2}\) large sites eventually.

Indeed a large site gives the same large coefficient at every tested row.
The independent conditional copies of the vector on that pair and the swap of the first qualifying pair give the failure lower bound \(c'\min(1,m n^{-1+\delta})\) for \(m\) large sites and relaxed output bounds, exactly as in the vector test.
The other terms, including any sites inside \(I_0\), use the direction required at the row being tested.
The real hyperplane counts still have \(O(g s)\) parameters for the two lists of coefficients.
There are at least \(c_0 n/2\) output rows.
Thus in the first test use \(m=\lceil n^{1-\delta}\rceil\) and absorb the patterns and set choices by small \(\Delta\).
In the second the failure exponent on the copied rows is at least \(c'' s n^{\delta/2}\), absorbing \(O(s\log n)\) as before.
Both conclusions are simultaneous in the coefficients and sets with summable exceptions.
Only a fixed number of intervals is needed.

Let \(b_*=1+\lceil3/\delta\rceil\).
Choose \(a>0\) sufficiently small that \((b_*+3)a<\min(1/8,\eta/8)\).
Use bands of \(\lfloor a n\rfloor\) sites in succession from both ends.
After the first \(k\) bands on each side, say a plus image at \(l\) is retained if \(l\) is outside the first \(k\) left bands, and a minus image is retained if \(l\) is outside the first \(k\) right bands.
We estimate the images \(\phi_l(HN_\lambda^\pm)\) for a fixed finite through terminal list generating \(\mathscr F\).
Use the same bounded expansion convention as in [the two end argument](Yin_C_F0730_v1.md#interior).

After the first band on each side, the retained images cost \(e^{C h_*}\) outside at most \(\Delta n\) sites for arbitrarily small fixed \(\Delta>0\).
Indeed apply the full-square estimate first with observations from \(J\) to obtain the outward direction on the first end band, except on a small fixed fraction.
Take observations strictly outside that band, possible by its size.
To read a terminal product ending in plus outside the left band, use the [two-step word construction and phase identity (6)](Yin_C_F0726_v1.md#most).
The first step reads the prefix ending in minus on the left band, using the full-square estimate from observations above the band.
It supplies observations on at least \(a n/2\) sites there for the remaining word.
The second use of the full-square estimate is on the changed rows with the same full Gaussian and sparse translation spaces, since multiplying the coefficient row by an input product preserves the form of all terminal forces.
It reads the plus image at all but the prescribed small fraction to the right.
Reverse the argument for the other end.
These tests use no prescribed upper bound on the Gaussian correction before making the first recovery.
The argument uses the full square with no omitted internal sites.

Assume that after \(k\) bands the retained images are bounded by \(H_*\) off a set \(F\) of size \(s\), taking \(H_*\) at least the Gaussian term bound and one.
Use (2) for each through terminal on the \((k+1)\)-st left and right bands, off \(F\).
The primary source \(P\) misses these bands.
The drift is bounded by a fixed multiple of \(H_*\) by [the last-noise identities](Yin_C_F0695_v1.md#lists), since both images are retained at each tested row.
Every input from outside \(F\) occurs with a retained sign, since the transmitting site lies on the relevant side of a row in the remaining middle interval.
With the polynomial norm bound on the triangles, the contribution from \(F\) at each tested row is at most \(n^5 H_*\) eventually.
Apply the two band tests above.
On the left this recovers plus images at sites to its right.
On the right it recovers minus images at sites to its left.
After the next pair of bands all the newly retained images therefore cost at most \(n^5 L_n H_*\), outside \(O_h(n^{1-\delta})\) sites after the first step, and outside at most \(C_h s/n^{\delta/2}\) sites at each subsequent step.
Choose the initial \(\Delta\) after \(a\).
Increasing the constant in \(C_0\) if needed and taking \(n\) large, the second count decreases a nonzero exceptional size by at least the factor \(n^{\delta/3}\).
After at most \(b_*+1\) steps there are no exceptions.
The resulting bound on the retained images is \(L_n^{C_h}\exp(C_h h_*)\).

We still have to restore the missing images **at the ends themselves**.
The union of the left bands used above has no primary sources.
For any through input product \(L\) use [equation (11) on the left end](Yin_C_F0726_v1.md#ends) with a diagonal inverse block of the minus substitution.
Solve it directly for \(\phi_i(L)\).
All minus inputs on this interval, all further plus inputs from outside it, and all its terminal forces are already bounded.
Substitute the equation again on each remaining plus input on the interval.
At the first repeat of a color in an appended run, switch the last occurrence in both terms of the phase identity, stopping this branch on a retained minus input.
The prefix through \(e\) is unchanged and the two inverse conventions have bounded conversions.
At most \(g+1\) steps are necessary and the site matrices cost only a fixed power of \(n\).
The reverse construction uses the plus substitution on the right bands.
There are no omitted sites whose actual values might be needed in these recursions.
On the remaining interior use the last-noise identities directly.
This proves the input part of (1), and (2) gives the force part also on the original support \(P\).
Finally restore the empty word by [the recursion on terminal inverse blocks](Yin_C_F0727_v1.md#full) with each triangle acting separately.
After \(d\) steps all the input products are through \(e\) with bounded expressions.
The Gaussian forces in this recursion are bounded by the first step on \(J_c\), and the terms on \(P\) give exactly the asserted list of strict-triangle words.
This proves (1).

<a id="columns"></a>
## Cross columns to both sides of the old rows

Use the joint target list with its reference ideal enlargement as in [the directional test for the actual images](Yin_C_F0727_v1.md#images).
For each listed target placed on an individual drive, axis and level take its images by \(\mathbb N_0,\mathbb N_\lambda^+,\mathbb N_\lambda^-\), giving a fixed-length list \(\mathcal U_0\).
The drift image is a bounded sum of reference noise images by the first-noise inclusion there.
The reference noises are bounded linear combinations of the two orders on the first component.
Consequently for any row \(\lambda'\) on the stacked outputs one can choose an order \(\sigma\) and a component \(\lambda\) for which the maximum on the corresponding images is at least a constant times \(M_0=\max_{v\in\mathcal U_0}|\lambda' v|\).

Apply (1) with row \(\lambda'\mathbb N_\lambda^\sigma\) and the permitted observations at any fixed positive fraction.
As in that directional test, recover the individual source coefficients on \(P\) by subtracting the Gaussian part and using the joint polynomial least stretch.
The individual level actions through \(e\) have at most polynomial cost off the deterministic exceptional set.
This gives, outside fewer than any fixed \(\beta n\) sites for that choice of \(\lambda,\sigma\),
\[
             |\lambda'\mathbb N_\lambda^\sigma x_l|
                        \ge e^{-B_n} M_0,\qquad
                   B_n=C_h(n^\nu+(\log n)^2).                         \tag{3}
\]
Indeed if \(M_0>0\), use the violating sites off \(P\) as observations at fraction \(\beta/2\), normalizing the row by the positive threshold in (3).
The upper bound in (1), even with the polynomial loss, contradicts the choice of the image for sufficiently large \(C_h\).
Use the same argument for all rows, with constants allowed to depend on the fixed fractions.

Choose the level count as in [the selection by failed site and level pairs](Yin_C_F0727_v1.md#columns) at the given tolerances, now taking
\[
           K_0=2g |P|_{\max}\sum_{s=0}^d(2g)^s .
\]
This choice precedes the small interval and cross-column fractions.
Test for the indicated positive fraction of sites each failing at a fixed positive fraction of the \(h\) levels, with the same leaf assignment and primary support across the levels.
Use the same \(\kappa',a,\tau\) as in that count, with \(a\) now the positive sampling exponent.
Take the initial and final \(\lfloor\lambda_0 n\rfloor\) sites, for a small fixed \(\lambda_0<1/8\), as a combined pool \(U\).
Retain only columns in the pool with the minus image on the left and plus image on the right, writing \(\sigma(l)\) for that assignment and
\[
                        w_{l\lambda}=\mathbb N_\lambda^{\sigma(l)}x_l.
\]
Every old row outside \(U\) sees exactly that image.
Take \(\beta<\lambda_0/8\) in (3), so that some component supplies its lower bound on at least \(\lambda_0 n/2\) of the pool sites for every row functional.

Use [the quantile and projection construction](Yin_C_F0725_v1.md#columns) on this pool.
First delete sites supporting a nonzero functional on fewer than \(\delta_0 n\) sites of the current span at each step, where \((D+1)\delta_0<\lambda_0/8\).
As usual there are at most \(D\) steps.
By (3) the remaining span \(B\) contains \(\mathcal U_0\).
One can use strict or weak deletion at this threshold by decreasing the subsequent quantile fraction by a factor two.
Take a maximal determinant basis \(A_0\) of rows under the quantile bound on \(\max_\lambda |\lambda' w_{l\lambda}|\) there, using the \((\lfloor\delta_0 n/2\rfloor+1)\)-st largest value.
We have \(\max_{v\in\mathcal U_0}\|A_0 v\|\le e^{2B_n}\).
Replacement of one row gives the lower Gram bound on the columns \(A_0 w_{l\lambda}\) even after \(o(n)\) further deletions.

For each row of \(A_0\) extended to the full stack and fixed component, the scalar evaluation on the minus noise images is at most one on at least \(\lambda_0 n/2\) sites in the left interval.
The corresponding assertion holds on the right for the plus images.
Use (1) separately on these two intervals.
This is the reason for requiring it for observations of any fixed positive fraction.
In the notation of (4) of the projected construction, we obtain
\[
              A_0 w_{l\lambda}=T_{\lambda,\sigma(l)}Y_l^\circ+e_{l\lambda}'',
                        \qquad \|e_{l\lambda}''\|\le e^{C B_n}.
\]
Thus the dimension lost on projecting away all the coefficient ranges is at most \(K_0\), independently of \(h\).
The remaining span has positive dimension for a nonzero reference target because the image list has at least \(h b_0\) independent directions as in the original construction.
Use the same leverage deletion at threshold \(n^{-1+\kappa'}\).
It costs \(o(n)\) sites since \(B_n=o(n^{\kappa'})\).
Take the remaining pool columns as \(J_1\) and normalize their Gram sum to \(n I_r\) on the projected \(r\)-dimensional space.
This is (7) of the failed pair construction for the \(w_{l\lambda}\) just defined, with target image bound \(e^{C' B_n}\).
All choices of fixed fractions can be made before the use of (1) for the observation bounds.
The resulting constants enter only the stated exponents and the starting size.

<a id="count"></a>
## Corrections on the retained rows

Select \(S\) of \(\lfloor\tau n\rfloor\) failed centers as in the failed pair construction, avoiding all its own extra supports and \(P\).
The tested centers, primary positions and all possible assigned leaves are in the middle interval.
Thus none of them meet \(U\).
Retain exactly the [corrections at failed pairs of sites and levels](Yin_C_F0725_v1.md#count), using the two matrix responses as one output where appropriate.
Every corrected image in the old equation is a combination of the entries of \(\mathcal U_0\) with coefficients at most \(n^{O_h(1)}\exp(-n/(\log n)^7)\).
The through-product argument gave (3) on the actual finite directions, so after the projected change of coordinates and division by \(\eta_n\) the error is smaller than every inverse polynomial.
Unbounded components in the kernel of the projection have the same \(K_0\) variable allowance per row.

We specify the difference in the old equation count.
Use [the conditional vector tables](Yin_C_F0727_v1.md#table) with fresh rows \(I=[n]\setminus U\) and cross columns \(J_1\).
First fix every set, level, leaf assignment and discrete choice, then expose all records outside these fresh pairs and just the offset records on the pairs.
The new scalar fluctuation multiplying \(w_{l\lambda}\) is the same real variable on both orientations of that entry, since both phases have already been put into the ordered coefficient matrices.
Every row of \(I\) has the same choice of order at each \(l\in J_1\).
The whole-vector covariance, occupancy and perturbation estimates therefore apply unchanged.
The full unbordered rank estimate holds by [the ordinary singular bounds](Yin_C_F0626_v1.md#variables) applied on the actual letters and their transposes.
Indeed the real components are perpendicular in each physical upper entry, so the variances add and the same finite sum tail estimate gives (L-off).
The actual letters are independent as assumed in the input model.

Use all \(D n\) site variables in the old equations, including the \(D|J_1|\) variables needed in the exposed offsets.
The other discarded pool columns use their actual old coefficients.
On the good rows \(I_0\subseteq I\) in the table, the rank in the old inputs is at least \(D|I_0|-D|J_1|-o(n)\), since deleting just the fresh input columns from the full old test leaves an entirely exposed matrix.
The correction variations at the failed pairs still give the additional \(b_0|\mathcal F|\) independent differentials as in [the projected table count](Yin_C_F0727_v1.md#count), since their images lie in \(B\).
Use the original sources on \(P\) and the Gaussian coefficients with the same \(o(n)\) parameter count.
The cost in addition to the unrestricted kernel terms, the multipliers at failed pairs and the real list coordinates viewed as complex variables is therefore at most
\[
           D(n-|I_0|)+D|J_1|+o(n)
                    \le D\delta_1 n+2D|U|+o(n),
\]
where \(\delta_1 n\) is the allowed number of bad table rows.
The list parameters still cost at most \(R g|J_1|\), with \(R\le 2D\) the real retained width.
The old channel matrices are known at the prescribed tuple, with orientations selected by order only.
All correction records are old.
The same degree, diagonal evaluation and norm bounds of that table count apply.

Choose \(\delta_1,\lambda_0\) sufficiently small after the level count to absorb these two linear overheads in the rank gap of the failed pair calculation.
Then choose the fractions for (3) and the quantile, so \(\tau\) is unaffected.
The projected count thus gives the same uniform \(\exp(-c_h n\log n)\) probability bound for the relaxed witnesses, after the discrete unions.
The fixed common coefficients with possible small numerical rank are not counted by a condition number.
The numerical error is needed only in the image estimates on the actual list.
All the input tests used to obtain these relaxed witnesses hold almost surely eventually on the original samples.
Integrate the exponential estimate exactly as in the projected table count, excluding also the deterministic product area \(o(n^{-h})\).
The resulting \(O(n^{-h})\) loss on the full product is \(o(1)\) relative to every \(h\)-fold product of a disk of radius at least \(n^{-1/4}\).
The failed pair argument proves the asserted simultaneous prescription.

## Current assessment

[Selected decision](#decision-rotated-responses-reviewed)

## Assessment history

### Decision rotated-responses-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:22 |
| status | open |
| reason | The proposed argument combines observation on the full square with successive bands at both ends, interpolation on the interior rows and a uniform area estimate. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered component model](#statement) | Simultaneous prescription on the original samples and shrinking disks with arbitrary common rotations and all flags. |
| argument | [Reference and observations](#argument) | Uniform through expressions, unprojected Gaussian recovery, successive end intervals and the correction count. |
| support | [Two exterior pools](#columns) | Removing the unbounded site terms at a cost independent of the number of levels. |
| support | [Relative area](#count) | Old variables and projected table bound for the full input with fixed leaf assignments. |
| support | [singular evaluation convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention and fixed affine data. |
| dependency | [the dependent components with conditional fluctuations](Yin_C_F0727_v1.md#statement) | Marginal laws, full conditional record bounds and orientations of the real drives. |
| dependency | [ordered coefficients and signed reference](Yin_C_F0722_v1.md#coefficients) | Doubled coefficients read from each end of an edge. |
| dependency | [simultaneous prescription and cost (2)](Yin_C_F0727_v1.md#prescription) | Quantifiers, widths, allowed constraints, targets and exponential budget. |
| dependency | [the interior ordinary sites and translations](Yin_C_F0730_v1.md#statement) | Choice of common ordinary sites and the allowed sparse and Gaussian lists. |
| dependency | [the joint actions of the disk prescription](Yin_C_F0727_v1.md#actions) | Combined level actions with the fixed signed reference. |
| dependency | [one-direction argument](Yin_C_F0726_v1.md#application) | Individual auxiliary substitutions by compactness, including noiseless parts. |
| dependency | [single-level middle maps supported at different levels](Yin_C_F0727_v1.md#levels) | Separating the middle maps at different levels by the fixed reference and excluding the product sublevel set. |
| dependency | [the recursion on terminal inverse blocks](Yin_C_F0727_v1.md#full) | Full site equations and restoration of the empty word with arbitrary coefficients on sparse sources. |
| dependency | [the full-square estimate (2)](Yin_C_F0730_v1.md#full) | Directional bounds at all but arbitrarily small fractions with the scalar observed inside the source interval. |
| dependency | [the bounded letter estimate](Yin_C_F0715_v1.md#cap) | Summable Gaussian norm control by fixed nets. |
| dependency | [the two full exterior tests](Yin_C_F0724_v1.md#exterior) | Whole copied records and the two size thresholds for exceptional columns. |
| dependency | [the two end argument](Yin_C_F0730_v1.md#interior) | Choice of a bounded list of positive products, first observations and their iteration. |
| dependency | [two-step word construction and phase identity (6)](Yin_C_F0726_v1.md#most) | Repeated phases and the two orders even at exact equality of the phases. |
| dependency | [the last-noise identities](Yin_C_F0695_v1.md#lists) | Converting bounded through products to terminal images of the noises. |
| dependency | [equation (11) on the left end](Yin_C_F0726_v1.md#ends) | Solving for inputs inside an end interval by a diagonal inverse block and switching a repeated last color. |
| dependency | [the directional test for the actual images](Yin_C_F0727_v1.md#images) | The first-noise inclusion and the source coefficients detected by each row. |
| dependency | [the selection by failed site and level pairs](Yin_C_F0727_v1.md#columns) | Choice of the level count and allowed rank cost for the lost coordinates. |
| dependency | [the quantile and projection construction](Yin_C_F0725_v1.md#columns) | Quantile normalization, deletion by leverage and lower Gram control. |
| dependency | [corrections at failed pairs of sites and levels](Yin_C_F0725_v1.md#count) | Failed pair corrections with common homogeneous conditions and designated leaves. |
| dependency | [the conditional vector tables](Yin_C_F0727_v1.md#table) | Occupancy, truncation and the complex projected row equations. |
| dependency | [the ordinary singular bounds](Yin_C_F0626_v1.md#variables) | Uniform nullity bound for the unbordered square and transpose. |
| dependency | [the projected table count](Yin_C_F0727_v1.md#count) | Independent differential count, evaluation ranks and integrated exceptional area. |

### Decision rotated-responses-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:29 |
| status | proved |
| reason | The independent review verifies Gaussian coefficient recovery from the full equations, removal of exceptional columns by successive end intervals, the two opposite pools and the corrected rank and relative area estimates. The tested centers and supports stay in the middle half and the full forces outside the primary support use the prescribed Gaussian lists. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ordered component model](#statement) | Simultaneous prescription on the original samples and shrinking disks with arbitrary common rotations and all flags. |
| argument | [Reference and observations](#argument) | Uniform through expressions, unprojected Gaussian recovery, successive end intervals and the correction count. |
| support | [Two exterior pools](#columns) | Removing the unbounded site terms at a cost independent of the number of levels. |
| support | [Relative area](#count) | Old variables and projected table bound for the full input with fixed leaf assignments. |
| support | [singular evaluation convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose convention and fixed affine data. |
| dependency | [the dependent components with conditional fluctuations](Yin_C_F0727_v1.md#statement) | Marginal laws, full conditional record bounds and orientations of the real drives. |
| dependency | [ordered coefficients and signed reference](Yin_C_F0722_v1.md#coefficients) | Doubled coefficients read from each end of an edge. |
| dependency | [simultaneous prescription and cost (2)](Yin_C_F0727_v1.md#prescription) | Quantifiers, widths, allowed constraints, targets and exponential budget. |
| dependency | [the interior ordinary sites and translations](Yin_C_F0730_v1.md#statement) | Choice of common ordinary sites and the allowed sparse and Gaussian lists. |
| dependency | [the joint actions of the disk prescription](Yin_C_F0727_v1.md#actions) | Combined level actions with the fixed signed reference. |
| dependency | [one-direction argument](Yin_C_F0726_v1.md#application) | Individual auxiliary substitutions by compactness, including noiseless parts. |
| dependency | [single-level middle maps supported at different levels](Yin_C_F0727_v1.md#levels) | Separating the middle maps at different levels by the fixed reference and excluding the product sublevel set. |
| dependency | [the recursion on terminal inverse blocks](Yin_C_F0727_v1.md#full) | Full site equations and restoration of the empty word with arbitrary coefficients on sparse sources. |
| dependency | [the full-square estimate (2)](Yin_C_F0730_v1.md#full) | Directional bounds at all but arbitrarily small fractions with the scalar observed inside the source interval. |
| dependency | [the bounded letter estimate](Yin_C_F0715_v1.md#cap) | Summable Gaussian norm control by fixed nets. |
| dependency | [the two full exterior tests](Yin_C_F0724_v1.md#exterior) | Whole copied records and the two size thresholds for exceptional columns. |
| dependency | [the two end argument](Yin_C_F0730_v1.md#interior) | Choice of a bounded list of positive products, first observations and their iteration. |
| dependency | [two-step word construction and phase identity (6)](Yin_C_F0726_v1.md#most) | Repeated phases and the two orders even at exact equality of the phases. |
| dependency | [the last-noise identities](Yin_C_F0695_v1.md#lists) | Converting bounded through products to terminal images of the noises. |
| dependency | [equation (11) on the left end](Yin_C_F0726_v1.md#ends) | Solving for inputs inside an end interval by a diagonal inverse block and switching a repeated last color. |
| dependency | [the directional test for the actual images](Yin_C_F0727_v1.md#images) | The first-noise inclusion and the source coefficients detected by each row. |
| dependency | [the selection by failed site and level pairs](Yin_C_F0727_v1.md#columns) | Choice of the level count and allowed rank cost for the lost coordinates. |
| dependency | [the quantile and projection construction](Yin_C_F0725_v1.md#columns) | Quantile normalization, deletion by leverage and lower Gram control. |
| dependency | [corrections at failed pairs of sites and levels](Yin_C_F0725_v1.md#count) | Failed pair corrections with common homogeneous conditions and designated leaves. |
| dependency | [the conditional vector tables](Yin_C_F0727_v1.md#table) | Occupancy, truncation and the complex projected row equations. |
| dependency | [the ordinary singular bounds](Yin_C_F0626_v1.md#variables) | Uniform nullity bound for the unbordered square and transpose. |
| dependency | [the projected table count](Yin_C_F0727_v1.md#count) | Independent differential count, evaluation ranks and integrated exceptional area. |
| review | [Independent review](../audits/reviews/Yin_R_F0735_v1.md#finding) | Independent review of the simultaneous disk prescription for both orders with rotating components. |
