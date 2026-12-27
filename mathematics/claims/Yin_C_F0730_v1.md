---
author: Yin
---

# Recovery on both orders of a vector of real upper entries

<a id="statement"></a>
## A common space on the interior sites

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) take the [ordered equations and bounded product convention](Yin_C_F0726_v1.md#scope) with one change to the input law.
Write \(X_1,\ldots,X_g\) for the real symmetric arrays with zero diagonals, centered upper entries of variance \(1/n\) and marginal (L-off).
The real vectors \((X_{j,il})_j\) for \(i<l\) are independent at different pairs, with full independent records there and with covariance at least \(c I_g/n\) outside \(o(n^2)\) deterministic pairs.
Use arbitrary coupling across sizes and independent auxiliary data.
The individual entries of a vector may be dependent.

Keep the doubled coefficients
\[
  N_0=\operatorname{diag}(A_0,A_0^{\mathsf T}),\qquad
  N_j^+=\operatorname{diag}(\chi_j A_j,\bar\chi_j A_j^{\mathsf T}),
   \quad N_j^-=\operatorname{diag}(\bar\chi_j A_j,\chi_j A_j^{\mathsf T}),
                         \quad |\chi_j|=1 ,
\]
the full substitution, both one-direction substitutions and their uniform bounds as there.
All channel and auxiliary orders are fixed or taken from fixed finite sets.
Use \(\mathscr R,\mathscr T\) for the normalized input algebra and terminal list space of the combined tuple.
Use an orientation-preserving input idempotent \(e\) with bounded positive expression and write \(\mathscr I=\mathscr R e\mathscr R,\ \mathscr F=\mathscr R e\mathscr T\).
Tests in these two spaces use bounded expressions with a displayed occurrence of \(e\).
Use the same end intervals \(A_L,A_R\), ordinary sites \(O=T^c\), \(O_1=O\setminus(A_L\cup A_R)\), translations \(\mathcal E\), available probes, observation sites \(J\subseteq O\) of size at least \(\eta n\) and sparse support \(S\subseteq O_1\) of size at most \(m_n\), with the schedules specified below.

For a fixed number of solution columns \(x^r\) on \(O\) write
\[
  f_i^r=N_0x_i^r+\sum_{j>0,\,l\in O,\ l\ne i}X_{j,il}N_j^{[i,l]}x_l^r,
     \qquad [i,l]=+\text{ if }i<l,\quad [i,l]=-\text{ if }i>l .
\]
For arbitrary scalar rows \(\rho_r\) put
\[
        \phi_i(P)=\sum_r\rho_r P x_i^r,\quad
          \psi_i(H)=\sum_r\rho_r H f_i^r,\quad b_i=\phi_i(I).
\]
For an **arbitrary** subspace \(Z\subseteq\mathbb C^J\) let
\[
       \Delta=\operatorname{dist}(b|_J,Z)
                 +\max_H\operatorname{dist}(\psi(H),\mathcal E+\mathbb C^S)
\]
where the maximum is on the full terminal list.
For fixed bounds, almost surely eventually, for each \(J,S,Z\) there is a site space \(V'\) on \(O_1\) with
\[
 \begin{split}
        \dim V'&\le C(1+\log n)^C\dim Z,\\
        \operatorname{dist}(\phi(P)|_{O_1},V')
                   &\le e^{C(\log n)^{5/2}}\Delta
                                      \qquad (P\in\mathscr I).         \tag{1}
 \end{split}
\]
It is independent of all numerical channel choices, the rows and the columns, including a spectral level used in any of them.
For \(Z=0\) we also have \(\|\psi(H')|_{O_1}\|\le e^{C(\log n)^{5/2}}\Delta\) for \(H'\in\mathscr F\).
We prove the [operator consequence](#operator) with a space independent also of the sparse minor.
The fixed data in \(\mathcal E\) can be used in the choice of these spaces.
The omissions use only auxiliary data and records incident to the two end intervals, and can be the same with and without independent additional probes vanishing there.
The switching size \(m_n=o(n)\) can be required to dominate any prescribed sublinear schedule.
The estimates apply along deterministic subsequences.

For later use the proof includes [an estimate for all positive coordinates observed between two sets](#full) on the full square, without making the ordinary omissions.
That estimate requires \(Z=0\) and a positive fraction of observations inside the receiving interval.
It will only use detections of fixed positive fractions, so a common inverse is not needed in it.

<a id="argument"></a>
<a id="vectors"></a>
## Two uses of independent vectors

We first check that the [finite auxiliary inverse](Yin_C_F0729_v1.md#inverse) on the discrete systems and the [single-direction interpolation argument](Yin_C_F0726_v1.md#interpolation) for ordered equations work with these real vectors.
The estimates in this proof are almost surely eventual.
Use \(h=(\log n)^{3/2}\).

For the rank argument with additional Gaussian rows, the scalar clipping, large singular value counts and the bound inside small intervals in [the ordered input tests](Yin_C_F0717_v1.md#cap) use only marginal tests or a sum over a fixed number of letters.
For the [fresh column comparison](Yin_C_F0717_v1.md#cross) on a fixed bounded net point, use a single summand for every column site, with its vector of noises.
The row covariance lower bound uses the factor \(c\) in the hypothesis, since a matrix of coefficients applied to a good real vector has complex covariance at least \(c/n\) times the product of that matrix and its adjoint.
There are \(o(n)\) exceptional positions in every row outside \(o(n)\) exceptional rows after a deterministic choice of these rows, and the scaled coefficients there are bounded by the fixed cap constant.
Discarding those positions in the covariance lower bound thus costs \(o(1)\) in norm, with all constants of the comparison already fixed.
The uniform Lindeberg condition off a further \(o(n)\) rows holds by [the entry vector argument](Yin_C_F0710_v1.md#rectangular).
The independent Gaussian rows in [the source rank test](Yin_C_F0729_v1.md#source) are unchanged.
All net replacement bounds apply first to the scalar letters, before the bounded channel maps.
Thus the same rank margins and summable conditional counts hold with adjusted constants.

For the interpolation on fresh rows use [the scalar concentration estimate for vector coefficients](Yin_C_F0710_v1.md#linear) on each group of resampled positions.
If the maximum coefficient modulus over the \(j\)'s is at least a given threshold, the coefficient row has norm at least that threshold.
One can freeze and replace whole vectors within each group, independently at different positions.
This is the only change in [the proof of the two fresh estimates](Yin_C_F0626_v1.md#fresh).
It also works for the zero-radius argument and the \(e^{-40h}\) scalar precision of the ordered interpolation.
The table comparison uses the same fixed number of coefficient coordinates per fresh column.
No estimate conditional on the other components at one fresh position is made.
Together these observations prove the asserted extension of the auxiliary inverse and the interpolation step.

<a id="directional"></a>
## What one observation interval recovers

Use the [finite transfer with an extra observed scalar](Yin_C_F0729_v1.md#inputs).
We need a variant of its specialization.
In that notation assume the following two facts.

* A **combined** auxiliary substitution with independent matrices at both orders \(+,-\) is invertible at both labels, with the same auxiliary choice and the displayed intertwining of the two labels.
* Condition (1) there spans using that combined inverse and all its normalized noises at each step, with either order at every occurrence.

Use a compact family having these properties throughout.
No assumption of injectivity for either separate ordinary stack is made in this variant.
We show that from observations contained in an interval one recovers on sites outside it, except for an arbitrarily small fixed fraction, the noise images of an input sent **towards** the interval.
The bound and common dimensions are those of (R) there, with the finite system chosen for a fixed required observation fraction.

Indeed [the polynomial minimum](Yin_C_F0729_v1.md#minimum), dual dimension inequality and [uniformity over the observation distribution](Yin_C_F0729_v1.md#uniform) impose no numerical relations until specialization.
Use the same finite list of systems.
In [the numerical transfer proof](Yin_C_F0729_v1.md#transfer) the rank inequality (8) uses the combined substitution on the amplification of the kernel.
The input and output classes at a single interval have both orders in (3) there.
Thus the proof of (9) yields a class \(a=(I,p)\) with equality of ranks and with \(u_{(I,o)}\ne0\).
On \(K'=\ker Y_I\), each combined inverse block followed on its right by a single noise of either order preserves \(K'\).
For the observed class, solve the combined substitution equation for one such noise inserted in one auxiliary coordinate, exactly as there.
After the quotient, the components of its solution belong to \(K'\).
The noise terms for **both** orders are then killed by \(Z_{(I,o)}\).
The same drift and observation argument gives annihilation by each initial observed row in the spanning condition.
It follows that \(Y_I,Z_a\) are injective.
This conclusion uses no property of either separate stack.

For some such observed interval we can use \(Z_a\) with a uniformly bounded left inverse.
Indeed for each fixed transfer system maximize the least stretch of \(Z_a\) over all intervals having the observed label.
This finite maximum is positive on the compact set of normalized solutions and the numerical compact family, so its minimum is positive.
There are only finitely many systems including the label patterns.
Every interval with the observed label is in the convex hull of the available observations, up to the widths of their site cells, by the splitting at support extrema in the minimum construction.
One may drop boundary sites here.
For every column interval outside that hull and the sign directed towards it, (3) there gives
\[
           B^\sigma_{a,j,J'}Y_{J'}=Z_a A^\sigma_{p,j}.
\]
Thus one recovers \(A^\sigma_{p,j}\) on these inputs by using only the common inverse in the auxiliary system followed by the corresponding noise map and the left inverse on the output class.
One does not invert \(Y_{J'}\).
Take the sum of all the maps on a basis of the channel matrix units for each class and choice of receiving class, as in [the return to numerical inputs](Yin_C_F0729_v1.md#return).
Consequently this estimate uses a common set of excluded sites and a common site space of dimension \(O(\dim Z)\) for arbitrary additional errors, even when the successful receiving interval depends on the numerical coefficients.
As there, any prescribed translations on the equations are handled before the auxiliary inverse by taking their images under the classwise matrix units.

<a id="interior"></a>
## Application to the cyclic dual

Use [the padded cyclic construction](Yin_C_F0726_v1.md#transfer) in the full terminal and input list norms, with the separate identity coordinate.
Write its maps as \(D,B_j^\pm,b_*\), with input \(V\), output \(H_0\) and \(K=\bigcap\ker B_j^\pm\) the identity coordinate line.
Here \(H_0\) denotes the output space only.
Use \(V,H_0\) at the observed label.
At the ordinary label use \(K^\perp,(DK)^\perp\), with the ordinary equation maps induced by orthogonal projection.
The full scalar observation \(b_*\) reads the last coordinate.
If \(K^\perp=0\) the positive input actions are zero and the through estimates are empty, so take \(\dim K^\perp>0\) in this step.
These systems have the numerical compatibility, and the same combined substitution is invertible on both labels since the full substitution maps the amplified \(K\) onto the amplified \(DK\).
The inverses are uniformly bounded on the quotient.
All these statements persist on the compact closure by the positive list and the uniform lower bound on the joint noise stack on \(K^\perp\).

For the spanning assertion, the observed row acted on by the inverse blocks and noises reads the first positive input words in the full dual, [by multiplication on rows](Yin_C_F0695_v1.md#orbit).
These rows annihilate \(K\).
All subsequent actions factor through the ordinary quotient, since the quotient intertwines the combined substitutions and the noises.
Thus all positive words occur as rows on \(K^\perp\), with uniform lower spanning bound by the choice of the quotient list norm, including at a change of rank.
This verifies the two hypotheses of the directional transfer.

Choose a fixed stage with end sizes \(\lfloor a n\rfloor\) as in [the two observation steps](Yin_C_F0726_v1.md#most).
Use \(\phi_i\) as full input and its quotient as ordinary input.
For the first test use observations outside one of these end intervals and recover values within it.
Both signs may be tested with separate choices of the observation set.
The actual scalar observation is known modulo \(Z\), and the force is known modulo the translations and the sparse support at cost \(C\Delta\).
Indeed the full list embeds the terminal dual by an isometry, and the drift and noise maps on the observed and projected systems give exactly these equations by direct multiplication.
Use the fixed class copies of \(\mathcal E+\mathbb C^S\) for the equation translations including the omitted columns.
For a fixed choice of the omitted sites these are prescribed given the independent data and incident records.
Take the union over all such choices before selecting the successful omission.
The only arbitrary additional error space used here is the image of \(Z\) on the observed slots.
For each fixed desired first fraction the direction estimate therefore recovers
\[
           \pi_{(DK)^\perp} B_j^\sigma \phi_i
\]
on the end interval outside that fraction, modulo a common space lifting from \(Z\), to error \(e^{C h}\Delta\).
Every bounded positive terminal annihilates \(DK\) [by the normalized drift identity](Yin_C_F0695_v1.md#lists).
Thus on those same sites one recovers each \(\phi_i(HN_j^\sigma)\) with \(H\) a bounded positive terminal, with the corresponding error and space bound.

Use the intermediate observations and the phase identity (6) of the two observation steps.
For each product ending in plus, expand additional copies of \(e\) after a retained copy until there is a minus and still at least two letters following that minus.
One may switch one or two of the **same color** to do this with bounded coefficients by (6) there.
All products commute with the block scalars of this identity, since each factor is block diagonal in orientation.
The first recovery on the left end uses the prefix ending in that minus.
Use its recovered sites there, at least \(a n/2\) by choosing the first fraction small enough, as the observation set in a second test with the row multiplied by the prefix.
The terminal forces after multiplication are still bounded combinations of the original terminal forces modulo the same equation translations.
The additional observation space in the second test is now the common site space of the first test on that interval.
The arbitrary-space conclusion applies even though this space may depend on all the entries.
The final plus therefore gives the required coordinate at all sites outside the left interval except for the second small fraction.
For products ending in minus reverse the order and use the right interval first.
The test for the changed rows uses the remaining positive terminal prefix before the final noise.
All spaces here can be made common by summing their coordinate projections for the fixed lists and the bounded dimensions.
The selected observation subsets and exceptional sites can be chosen independently of the numerical parameter, since the finite inverse on each fixed pair of sets is common.
Use a fixed taking of the first available indices if a subset needs to be cut down.

In particular, for the scalar coordinates retained in [the interior and two ends (10)](Yin_C_F0726_v1.md#ends), the first estimate gives the following.
Off any sufficiently small prescribed fraction there is a **common** site space of dimension \(C_a\dim Z\) modulo which each retained coordinate has error norm at most \(e^{C h}\Delta\).
At a fixed stage the starting size can absorb any of the fixed constants here.
The common input list with displayed \(e\)'s is supplied by the [finite polynomial module argument](Yin_C_F0695_v1.md#lists), so the count of coordinate slots is bounded independently of the end fractions.

<a id="ends"></a>
## A common exterior inverse with two size thresholds

We need [the end tests (8)–(9)](Yin_C_F0726_v1.md#polynomial) almost surely for each fixed stage, allowing the indicated dependence within pairs.
Here are the changes.

For the restriction \(U_j\) of each strict upper triangle to the left interval, truncate and recenter **the whole vector** on each unordered pair.
Use the same slowly decreasing cutoff, possible by the finite sum of the marginal tails.
The loss in summed second moments is \(o(n)\).
The centered covariance on every pair is bounded above by \(C I/n\), and is bounded below by \(c I/(2n)\) outside \(o(n^2)\) pairs by the covariance assumption and the summed loss.
In the normalized trace against the adjoint, distinct increasing paths of different lengths or different site sequences have zero expectation.
For equal paths the block of expectations over the words of length \(k\) is the tensor product of the covariances on those edges.
There are \(\binom{\lfloor an\rfloor}{k+1}\) paths and only \(o(n^{k+1})\) with an exceptional edge for \(k\ge1\).
Thus the expected normalized Gram matrix for these words has a positive uniform lower bound at fixed \(a\).
The empty word and its cross terms are unchanged.
In the fourth moment and two-walk variance bounds use distinct unordered edges without the color label.
A single occurrence still has mean zero and the contribution from at least two occurrences on one pair is \(O(1/n)\) by the bound on the truncated vector and Cauchy–Schwarz.
This proves the same estimates in probability as in that proof, including the return from the truncation by small norm and small rank.

For each fixed unit coefficient vector the singular count in (8) changes by at most a fixed number on changing all vectors on a single upper row, by telescoping the word products and rank interlacing.
Thus it concentrates around its mean with exponentially small failure at any fixed normalized tolerance by [the row concentration argument](Yin_C_F0697_v1.md#shift).
The preceding lower bound in probability gives a uniform positive lower bound on the normalized expectation.
Use a polynomial-size net at accuracy \(n^{-C'}\) for a sufficiently large fixed \(C'\).
The norms of the strict triangles are at most \(n^3\) almost surely eventually by the Frobenius estimate.
Thus the uniform lower bound with a smaller threshold holds almost surely eventually by the norm perturbation inequality.
The same reasoning applies to the other end.

For (9) use the vector interpolation already justified.
The products on the end are old and independent of all whole vectors on the cross rectangle.
The conditional bound absorbs the fixed exponential cost, so this test too is almost surely eventual.
Use it with an upper allowance \((K_*+2)m_2\) as in [the common omission argument](Yin_C_F0726_v1.md#omission), \(m_2=\lfloor\theta_2 n\rfloor\) chosen small for the rank gap of that end.
Here \(D_*,K_*\) have the meanings there, bounding the number of equations and the support factor.
One may require this test when the number of large sites is only a fixed multiple of \(m_1=\lfloor\theta_1 n\rfloor\) for **any** sufficiently small fixed \(\theta_1>0\) below \(\theta_2\).
Indeed the old variable count and the rank gap use \(m_2\), while the smaller fraction only limits the final cross column choice in the interpolation proof.

Choose \(\theta_2\) first at fixed \(a\), then take the first recovery above with a final exceptional fraction below \(\theta_2/2\).
Choose \(\theta_1\) small afterwards for the initial deletions and the translation dimensions in both uses of the finite inverse.
Such a positive choice is possible.
For fixed fractions the proof of that inverse first fixes the margin, then allows a sufficiently small upper fraction of deleted sites and of extra old free parameters.
Equivalently, if no fixed fraction worked uniformly over large sizes, a sequence with bounds tending to zero would contradict that proof for \(o(n)\) deletions and translations.
Use \(m_1\) for the crossing of disjoint violations in choosing a single \(T\), and for the switching size limiting sparse supports, with the original independent counts at most \(m_1/2\) for the initial omissions and sufficiently small for the translations.
In particular \(|T|\le 2m_1\) eventually.
The combined Gaussian witness argument at this crossing is unchanged and uses a positive fixed multiple of \(m_1\) large sites.
For every \(m_1<l\le m_2\) the very same order statistic test holds directly by (9) with the larger support allowance and \(l\) large coefficients.
No second omission or restriction on the support of the sparse forces is needed beyond \(S\subseteq O_1\).
The choices of \(T\) use only the permitted records before the individual tests.

Use the [end elimination (11)–(12)](Yin_C_F0726_v1.md#ends) on both sides.
At a step with unrecovered set \(F_0\) and \(l=\lceil |F_0|/(2D_*)\rceil\), the exterior map after projection off the prescribed end space has its \(l\)-th site norm bounded by \(e^{70h}\) times its output norm, by the preceding tests.
This refers to the maximum over its coefficient slots at a site of \(F_0\) in the complement of the tested end, with arbitrary coefficient values allowed on the omitted sites.
We need the bound on common linear inverse rows.
Stack the pseudoinverse and an arbitrary multiple of the kernel projection as in [the Gaussian inverse argument](Yin_C_F0700_v1.md#inverse).
The output has expected squared norm \(O(n)\) on standard Gaussian inputs.
If at least \(8l\) of the relevant site blocks have Hilbert–Schmidt norm above \(n^2 e^{70h}\), with probability at least a constant times \(l/n\) at least \(l\) blocks reach half that size.
This uses the fourth moment argument there and the upper bound \(n\) on their count.
The maximum over a fixed number of coordinates in each such block then forces output norm at least \(c n^2\), contradicting that expectation even at \(l=1\).
One can avoid the factor eight entirely by using the test at a smaller order.
More explicitly, set \(K_*=\max(4,32D_*)\) from the start in all the preceding support allowances and use
\[
                        l=\left\lceil |F_0|/(32D_*)\right\rceil .
\]
When \(|F_0|<32D_*\), use the order-one bound directly on every required coordinate, including on the kernel.
Otherwise the union of the exceptions over the \(D_*\) equations has size below \(8D_*l\le |F_0|/2\).
The pseudoinverse therefore gives common recovery rows of norm at most a polynomial times \(e^{70h}\) outside this set, after taking the kernel multiplier sufficiently large.

The remaining site coefficients in those equations are precisely the already recovered coordinates and the translations specified in the end elimination.
Use the fixed finite lists of the scalar coefficients, including the signs and the bounded conversion coefficients in that elimination.
At each step the old error is multiplied by at most \(n^C e^{70h}\).
The known additional space from the initial recovery occurs here linearly, with maps polynomial of bounded degree per step in a bounded number of scalar channel coefficients.
Indeed the scalar site matrices in (12), restrictions and chosen inverse rows are fixed independently of those coefficients.
The same finite list of expressions and choices of branches can be used at every step, treating the coefficients of their finite expansions as separate parameters.
Use the same coefficients on every occurrence of each fixed expression.
After \(O(\log n)\) steps the [monomial count](Yin_C_F0693_v2.md#array) gives a common site space of dimension \(C_a(1+\log n)^C\dim Z\).
The exponent of the polynomial in \(\log n\) depends only on the channel orders and list lengths, not on \(a\).
The norm bound is \(e^{C(\log n)^{5/2}}\Delta\) by the same iteration.
The last-noise identities then give (1) on \(O_1\), and for \(Z=0\) the original equations there use only the retained coordinates, giving also the force bound.

Take sufficiently late deterministic stage starts with \(a,\theta_2,\theta_1\) decreasing to zero.
Use the usual summable selection for any fixed countable list of positive observation fractions and fixed bounds.
Take the constants \(C_a\) in the dimension bound below \(\log n\) on each stage and absorb the fixed norm constants at the starts as well.
Include the prescribed sublinear lower schedules for \(m_n=m_1\).
This gives the almost sure common choices in the statement, including the same \(T\) with and without the additional independent probes masked to vanish at the ends.

<a id="operator"></a>
## Application to arbitrary inputs

Use [the identity and operator conventions on the interior](Yin_C_F0726_v1.md#uses).
In particular \(p\) is the output idempotent and \(H p\) is a bounded through terminal for every full terminal list element.
Use the same constant source coefficients in its range and input groups on \(O_1\).
Assume \(\|b(x)|_J\|\le M\|x\|\) on a subspace of codimension at most \(k\) in these input groups, with \(k+1\le\min(m_n,|O_1|-\dim\mathcal E)\).
The sparse minor argument there uses \(Z=0\) on the support of \(k+1\) sites in \(O_1\), hence has no additional error space.
It bounds the full terminal coefficients on the input groups at the cost \(e^{C(\log n)^{5/2}}\binom n{k+1}^{1/2}M\).
Then (1) with empty sparse support gives, for every input and \(P\in\mathscr I\),
\[
 \operatorname{dist}(\phi(P;x)|_{O_1},V')
    \le e^{C'(\log n)^{5/2}}
       \left[\binom n{k+1}^{1/2} M\|x\|
                             +\operatorname{dist}(b(x)|_J,Z)\right].
\]
The space \(V'\) depends only on the ordinary data, \(J,Z\), and the fixed bounds and schedules.
In particular it is independent of \(k\), the successful subspace, the selected minor and the numerical tuple.
The proof of that operator bound also gives the identity drive estimate with the stated change of exponent.

<a id="full"></a>
## Observing inside the source interval

Here is a different use of the rank argument, keeping every site, including the ends.
Use the same padded dual and the maps \(D,B_j^\pm,b_*\) above.
Take an observation set \(J_0\) of at least \(\eta_0 n\) sites at a fixed \(\eta_0>0\), and a set \(U_*\) entirely on one side of it.
Use equations at all sites, arbitrary inputs \(y_l\in V\), and the scalar observation \(b_*y_i\) on \(J_0\).
Use only prescribed equation translations of dimension \(o(n)\) determined by the independent data, permitting also a bounded sparse support chosen anywhere.
Let \(\Delta_0\) be the sum of the distance of the equations to these translations and the observation norm.
Write \(\sigma\) for the direction from a row in \(J_0\) to a column in \(U_*\).
Then almost surely eventually, for every fixed \(\xi>0\) with the threshold allowed to depend on \(\xi\), simultaneously over these choices and the numerical coefficients, off fewer than \(\xi n\) sites of \(U_*\),
\[
                         \max_j\|B_j^\sigma y_l\|
                                      \le e^{80h}\Delta_0 .           \tag{2}
\]
Here one can use any prescribed fixed exponential number of translation choices for each pair of sets.
There is no projection off \(DK\) on the left of (2).
The conclusion permits exceptional sites depending on the data and input.

Indeed split an ordered subset of \(J_0\) into three successive sets \(J_l<I<J_r\) of fixed positive fractions.
Apply [the augmented rank proof](Yin_C_F0726_v1.md#transfer) with the scalar observation present on **all three sets**, including the middle source rows \(I\).
Use any unit \(u\in H_0\) in the source, without excluding \(DK\).
For the limiting equality argument, the range at an observed point projects injectively onto the observation coordinate, since the argument with \(E^0\) in that proof applies there even at a point in \(I\).
As there, the left and right observed groups force the original input components of the planes in \(I\) to lie in \(K\), by their noise images in both directions.
At equality the projection onto the added source coordinate there is onto.
Taking a vector in that plane with source coordinate one, one can subtract from it a vector of \(E^0\) to make its observation zero, since the observed image of \(E^0\) already has the full range dimension.
The resulting original component is in \(K\) and has zero observation, hence is zero by the padded identity convention.
This would leave the nonzero vector \((u,0)\) in the range, a contradiction.
On the other rows the argument is unchanged.
The resulting rank margin is uniform for all compact limits of these padded maps, as the cyclicity and the lower bounds on the joint noise stack on \(K^\perp\) persist there.

The Gaussian augmentation and net argument for this source therefore give the same rank bound, with summable failures as in the vector argument above.
Here the channel maps themselves can be included in fixed-dimensional nets of sufficiently small inverse polynomial mesh.
Indeed eventually \(\|X_{j,\pm}\|\le n^3\) and the difference in the two augmented matrices is at most \(C n^3\) times the mesh.
Use centers within the admissible sets, decrease the singular threshold by a fixed factor and take the union over polynomially many centers.
All inputs to this rank test are on the full square.

Use [the interpolation proof of (5)](Yin_C_F0726_v1.md#most) with the unprojected norm to select the column set, and with these three sets of observed rows retained.
The correction now acts along the actual selected unit vector, without any absorption into \(DK\), and the full singular count still loses only \(O(|U|)\) upon deleting the selected cross columns \(U\).
The old scalar variables for the translations include any columns supported on the bounded sparse set.
After the changes of coordinates regard all entries of the actual channel maps in bounded dimensions as free **common** parameters in the pivot formulas.
Their degrees after elimination are \(O(n)\) by determinants.
If the translations have also been transformed by those maps, take the fixed span of their channel copies before using the argument.
Thus the conditional interpolation cost is unchanged and no approximation of unknown unbounded inputs is made.
The vector form of interpolation proved above gives (2) with summable failure after the exponential union.

## Current assessment

[Selected decision](#decision-interior-orders-reviewed)

## Assessment history

### Decision interior-orders-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:13 |
| status | open |
| reason | A proposed use of the transfer at one interval would give a common interior estimate with arbitrary additional errors and a separate unprojected test for the full equations. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform interior recovery](#statement) | Recover the through products for all numerical tuples and arbitrary predicted spaces, including [the operator estimate](#operator) and [the separate full-square test](#full). |
| argument | [Vectors](#vectors) | Retain conditional estimates and almost sure rank counts with one real vector on each independent pair. |
| argument | [One direction](#directional) | Recover outgoing images using the transfer at one interval of rank equality. |
| argument | [Two consecutive tests](#interior) | Recover each terminal sign off a common small fraction by a change of row. |
| argument | [End equations](#ends) | Use two thresholds in the common omission and a single linear inverse for each exterior step. |
| argument | [Operator](#operator) | Estimate the coefficients before using the additional space. |
| argument | [Full rows](#full) | Add sources only in the observed part to obtain the unprojected directional bound. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular comparison problem. |
| dependency | [ordered equations and bounded product convention](Yin_C_F0726_v1.md#scope) | Keep the two end intervals and the ordered coefficients. |
| dependency | [finite auxiliary inverse](Yin_C_F0729_v1.md#inverse) | Use the auxiliary inverse on the finite systems. |
| dependency | [single-direction interpolation argument](Yin_C_F0726_v1.md#interpolation) | Use interpolation with one corrected direction. |
| dependency | [the ordered input tests](Yin_C_F0717_v1.md#cap) | Impose the triangle estimates one scalar letter at a time. |
| dependency | [fresh column comparison](Yin_C_F0717_v1.md#cross) | Adapt the projected covariance of the independent rows. |
| dependency | [the entry vector argument](Yin_C_F0710_v1.md#rectangular) | Check the Lindeberg condition for full entry vectors. |
| dependency | [the source rank test](Yin_C_F0729_v1.md#source) | Use the augmented Gaussian comparison for the source. |
| dependency | [the scalar concentration estimate for vector coefficients](Yin_C_F0710_v1.md#linear) | Obtain the scalar test after the vector changes on each resampled group. |
| dependency | [the proof of the two fresh estimates](Yin_C_F0626_v1.md#fresh) | Keep the two counts on the independent fresh rectangle. |
| dependency | [finite transfer with an extra observed scalar](Yin_C_F0729_v1.md#inputs) | Use the two numerical labels with the extra scalar. |
| dependency | [the polynomial minimum](Yin_C_F0729_v1.md#minimum) | Use the marked minimum before specializing the input tuple. |
| dependency | [uniformity over the observation distribution](Yin_C_F0729_v1.md#uniform) | Keep the finite patterns with their limiting integrated gain. |
| dependency | [the numerical transfer proof](Yin_C_F0729_v1.md#transfer) | Require rank equality at one interval and use a joint substitution. |
| dependency | [the return to numerical inputs](Yin_C_F0729_v1.md#return) | Recover a numerical image with the same error space. |
| dependency | [the augmented rank proof](Yin_C_F0726_v1.md#transfer) | Apply the padded cyclic transfer and its variant with observed source rows. |
| dependency | [by multiplication on rows](Yin_C_F0695_v1.md#orbit) | Read the positive input words with the observed scalar beside them. |
| dependency | [the interpolation proof of (5)](Yin_C_F0726_v1.md#most) | Use the two-step row test and the phase identity. |
| dependency | [finite polynomial module argument](Yin_C_F0695_v1.md#lists) | Keep uniform through expansions and use the last noise. |
| dependency | [end elimination (11)–(12)](Yin_C_F0726_v1.md#ends) | Stop every triangular substitution on a repeat of a color. |
| dependency | [the end tests (8)–(9)](Yin_C_F0726_v1.md#polynomial) | Pass the polynomial tests to a vector of dependent letters. |
| dependency | [the row concentration argument](Yin_C_F0697_v1.md#shift) | Use the row rank perturbation and a net to obtain summable failure. |
| dependency | [the common omission argument](Yin_C_F0726_v1.md#omission) | Choose the omission on the two end records only. |
| dependency | [the Gaussian inverse argument](Yin_C_F0700_v1.md#inverse) | Use common inverse rows also during exterior recovery. |
| dependency | [monomial count](Yin_C_F0693_v2.md#array) | Track the additional space by polynomials of logarithmic degree. |
| dependency | [the identity and operator conventions on the interior](Yin_C_F0726_v1.md#uses) | Choose the supported input inside the two reserved ends. |

### Decision interior-orders-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:21 |
| status | proved |
| reason | The independent review verifies the common maps on the ordinary interior, the end estimates with two thresholds, the operator consequence, and the separate argument with the source observed on the full square. The unprojected estimate there uses zero extra observation space and allows the exceptional sites to depend on the input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform interior recovery](#statement) | Recover the through products for all numerical tuples and arbitrary predicted spaces, including [the operator estimate](#operator) and [the separate full-square test](#full). |
| argument | [Vectors](#vectors) | Retain conditional estimates and almost sure rank counts with one real vector on each independent pair. |
| argument | [One direction](#directional) | Recover outgoing images using the transfer at one interval of rank equality. |
| argument | [Two consecutive tests](#interior) | Recover each terminal sign off a common small fraction by a change of row. |
| argument | [End equations](#ends) | Use two thresholds in the common omission and a single linear inverse for each exterior step. |
| argument | [Operator](#operator) | Estimate the coefficients before using the additional space. |
| argument | [Full rows](#full) | Add sources only in the observed part to obtain the unprojected directional bound. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular comparison problem. |
| dependency | [ordered equations and bounded product convention](Yin_C_F0726_v1.md#scope) | Keep the two end intervals and the ordered coefficients. |
| dependency | [finite auxiliary inverse](Yin_C_F0729_v1.md#inverse) | Use the auxiliary inverse on the finite systems. |
| dependency | [single-direction interpolation argument](Yin_C_F0726_v1.md#interpolation) | Use interpolation with one corrected direction. |
| dependency | [the ordered input tests](Yin_C_F0717_v1.md#cap) | Impose the triangle estimates one scalar letter at a time. |
| dependency | [fresh column comparison](Yin_C_F0717_v1.md#cross) | Adapt the projected covariance of the independent rows. |
| dependency | [the entry vector argument](Yin_C_F0710_v1.md#rectangular) | Check the Lindeberg condition for full entry vectors. |
| dependency | [the source rank test](Yin_C_F0729_v1.md#source) | Use the augmented Gaussian comparison for the source. |
| dependency | [the scalar concentration estimate for vector coefficients](Yin_C_F0710_v1.md#linear) | Obtain the scalar test after the vector changes on each resampled group. |
| dependency | [the proof of the two fresh estimates](Yin_C_F0626_v1.md#fresh) | Keep the two counts on the independent fresh rectangle. |
| dependency | [finite transfer with an extra observed scalar](Yin_C_F0729_v1.md#inputs) | Use the two numerical labels with the extra scalar. |
| dependency | [the polynomial minimum](Yin_C_F0729_v1.md#minimum) | Use the marked minimum before specializing the input tuple. |
| dependency | [uniformity over the observation distribution](Yin_C_F0729_v1.md#uniform) | Keep the finite patterns with their limiting integrated gain. |
| dependency | [the numerical transfer proof](Yin_C_F0729_v1.md#transfer) | Require rank equality at one interval and use a joint substitution. |
| dependency | [the return to numerical inputs](Yin_C_F0729_v1.md#return) | Recover a numerical image with the same error space. |
| dependency | [the augmented rank proof](Yin_C_F0726_v1.md#transfer) | Apply the padded cyclic transfer and its variant with observed source rows. |
| dependency | [by multiplication on rows](Yin_C_F0695_v1.md#orbit) | Read the positive input words with the observed scalar beside them. |
| dependency | [the interpolation proof of (5)](Yin_C_F0726_v1.md#most) | Use the two-step row test and the phase identity. |
| dependency | [finite polynomial module argument](Yin_C_F0695_v1.md#lists) | Keep uniform through expansions and use the last noise. |
| dependency | [end elimination (11)–(12)](Yin_C_F0726_v1.md#ends) | Stop every triangular substitution on a repeat of a color. |
| dependency | [the end tests (8)–(9)](Yin_C_F0726_v1.md#polynomial) | Pass the polynomial tests to a vector of dependent letters. |
| dependency | [the row concentration argument](Yin_C_F0697_v1.md#shift) | Use the row rank perturbation and a net to obtain summable failure. |
| dependency | [the common omission argument](Yin_C_F0726_v1.md#omission) | Choose the omission on the two end records only. |
| dependency | [the Gaussian inverse argument](Yin_C_F0700_v1.md#inverse) | Use common inverse rows also during exterior recovery. |
| dependency | [monomial count](Yin_C_F0693_v2.md#array) | Track the additional space by polynomials of logarithmic degree. |
| dependency | [the identity and operator conventions on the interior](Yin_C_F0726_v1.md#uses) | Choose the supported input inside the two reserved ends. |
| review | [Independent review](../audits/reviews/Yin_R_F0734_v1.md#finding) | Independent review of the common interior recovery and full-square test with both orders of real entry vectors. |
