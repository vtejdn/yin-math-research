---
author: Yin
---

# DoS on recovering derivatives from two families of star changes for bounded alphabets

<a id="scope"></a>
## The obstruction on the original input laws

In the [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the [several-level estimate](../claims/Yin_C_F0681_v1.md#remaining) still needs a growing number of conditional values.
For strict upper entries with only two values, the open issue here is whether the probability bound for an exceptional set can be made summable without this condition, or whether the actual Moore–Penrose spectrum obstructs such a bound.

The proposed test uses a primary star variation and a corrected derivative directly on the secondary stars.
It allows an asymmetric matching condition and uses only the original member's inverse.
It would avoid prescribing responses at the changed leaves after choosing them from a large alphabet.
The results below are working arguments for this test.
They give no counterexample to Brown convergence and no general almost sure conclusion.

<a id="linear"></a>
## A first derivative with no common exclusions

Use the [Boolean estimate and notation](../claims/Yin_C_F0570_v1.md#statement) with square-free quadratic map \(B\), linear map \(T\), and polynomial \(P(b,t)\) of bounded weighted degree.
If \(D_bP(0,0)=0\), its estimate (1) holds after boundedly many deletions **on every surviving axis**, without imposing any equations \(\Lambda y=0\).
In particular this applies if a genuine, possibly nonsquare-free quadratic is substituted for \(b\).
In that case move its diagonal on the Boolean cube to a further list of linear forms, replacing \(P(b,t)\) by \(P(b+a,t)\).
The derivative in \(a\) at zero vanishes by the hypothesis.
The bound on the deletion count still depends only on the indicated fixed dimensions and degrees.

To see this, repeat [the descent in weighted degree](../claims/Yin_C_F0570_v1.md#lower) without imposing the final equations.
At each step \(d\ge 2\) it replaces \(P\) by \(P'(b,t,a)=P(b,t)-Q(b+a,t)\), where \(Q\) is the top weighted homogeneous part of degree \(d\).
The bound on \(P'\) at the remaining corners, after substituting the linear diagonal map for \(a\), uses only the coordinate deletions and the square-free coefficient estimates.
For \(d>2\), \(Q\) contains no terms of ordinary degree one.
At \(d=2\) its only possible such term is exactly \(D_b P(0,0)b\), which is zero.
Thus each step preserves the derivative in the quadratic argument and the derivative in the old linear arguments, and gives zero derivative in the new linear arguments.
The degree-one estimate at the end proves the assertion.
More generally, without the hypothesis, the first derivative recovered by this procedure for a square-free \(B\) is
\[
                D_tP(0,0)T y-D_bP(0,0)D_H(y),
\]
where \(D_H\) is the diagonal correction chosen in the last step from weight two to weight one.
The earlier diagonal corrections contribute no linear terms.

<a id="asymmetric"></a>
## Matching one of the two orientations

Use the full inverse \(G=L^{-1}\) at one member, a fixed finite collection of columns \(f_j\) and rows \(g_j\), and a polynomial \(p\) of fixed degree \(a\ge 1\) in the pairings \(N_j=g_jG f_j\).
Write \(p_j=(\partial_jp)(N)\).
The two disjoint lists of axes give changes
\[
          D_x=E_H\alpha_x+\beta_x R_H,\qquad
          D_y=E_i u_y+v_yR_i .
\]
Here \(H\) is a fixed finite list of primary sites and \(i\) is the secondary center.
All four varying maps are complex linear on the corresponding variables, with no conjugation of the parameters.
Use arbitrary fixed widths at the sites.
For a fixed marked coefficient \(A\), one may take \(E_i=I_i A,\ R_i=A\pi_i\), and \(u_y,v_y\) to be the unweighted channel extraction and insertion with the two scalar lists of oriented edge increments.
Use \(G(X,Y)=(L+D_X+D_Y)^{-1}\) near zero and put
\[
  F(X,Y)=\frac{\det(L+D_X+D_Y)}{\det L},\qquad
  P(X,Y)=F(X,Y)^a\big(p((g_jG(X,Y)f_j)_j)-p(N)\big).
\]
These are polynomials by the adjugate formula.
At the base define
\[
 \begin{aligned}
  \gamma_{ji}&=g_jG E_i, & \delta_{ji}&=R_iG f_j,\\
  \gamma'_{ji}(x)&=g_jG D_x G E_i, &
  \delta'_{ji}(x)&=R_iG D_x G f_j .
 \end{aligned}
\]
Use analogous symbols at \(H\).
Primes denote the displayed products with a positive sign.

For \(\xi=(\xi_0,x)\) require
\[
   \alpha_x G f_j=0,\qquad g_jG\beta_x=0,\qquad
      \alpha_x G E_H=R_H G\beta_x=0 .
                                                               \tag{1}
\]
These give \(\partial_xN_j=\partial_x F=0\) at zero and
\[
     \gamma'_{ji}(x)=\gamma_{jH}\alpha_x G E_i,\qquad
     \delta'_{ji}(x)=R_i G\beta_x\delta_{jH}.
\]
For the mixed test impose at \(i\)
\[
         \gamma'_{ji}(x)=\xi_0\gamma_{ji},\qquad
         \delta'_{ji}(x)=0\qquad\text{for all }j.                      \tag{2}
\]
Assume the following bounds on the secondary Boolean cube for these directions, for a given \(M>0\),
\[
       |P(0,Y)|\le M,\qquad
       |\partial_x P(0,Y)|\le M\|x\| .                                \tag{3}
\]
Then, after a bounded number of secondary axis deletions, every remaining direction satisfies
\[
 \left|\sum_j p_j\left[
      (\xi_0 g_j-\gamma_{jH}\alpha_x)G v_y\delta_{ji}
                   -\gamma_{ji}u_yG\beta_x\delta_{jH}\right]\right|
                   \le C M\|\xi\|\|y\| .                              \tag{4}
\]
The number of deletions depends only on the fixed channel widths, probe counts, and polynomial degree.
It is independent of the number of primary axes.
The constant may also depend on the numbers of axes.
There is a transposed version exchanging the two matching equations.

To prove (4) apply [the preceding derivative estimate](#linear) to
\[
                  Q(Y)=\xi_0 P(0,Y)+\partial_x P(0,Y).
\]
In its small determinant representation the only quadratic in \(Y\) is \(B(Y)=u_Y G v_Y\).
Indeed use rows \((\alpha_X,R_H,u_Y,R_i,g_j)\) and columns \((E_H,\beta_X,E_i,v_Y,f_j)\) paired through \(G\), with a rank-one parameter for the last pair, as in [the cofactor formula](../claims/Yin_C_F0624_v1.md#derivative).
At \(X=0\) and after one derivative in \(x\), all the other entries involve only a bounded number of constant and linear terms in \(Y\).
Treat \(B\) as a free argument before the substitution.
The derivative in \(B\) at \(Y=0,B=0\) of \(P(X,Y)\) in direction \(T\) is
\[
  F(X,0)^a \left[
    \sum_j p_j(X)\,g_jG(X,0)E_i T R_iG(X,0) f_j
     -a\,\operatorname{Tr}\big(R_iG(X,0) E_i T\big)
               \big(p(N(X,0))-p(N)\big)\right].                      \tag{5}
\]
Here \(p_j(X)=(\partial_jp)(N(X,0))\).
For this identity eliminate the primary changes first in the small determinant near the origin.
On the two secondary slots the block at \(Y=0\), with a free upper right entry \(B\), is
\[
           \begin{pmatrix}I&B\\ R_iG(X,0)E_i&I\end{pmatrix}.
\]
With the rank-one term \(\lambda f_j g_j\) also eliminated first, replace \(G(X,0)\) by the inverse with this term added.
Taking the determinant of the displayed block gives the factor \(\det(I-R_iG(X,0)E_i B)\).
The derivative of the logarithm in \(\lambda\) at zero gives the pairing, so its derivative in \(B\) is \(g_jG(X,0)E_i T R_iG(X,0)f_j\) by the inverse derivative.
This proves (5) with the indicated signs.

By (1) both the last term of (5) and its \(x\)-derivative vanish at \(X=0\).
The derivatives in \(x\) of the prefactor and all \(p_j(X)\) vanish there too.
Consequently the free quadratic derivative of \(Q\) equals
\[
    \sum_j p_j\big((\xi_0\gamma_{ji}-\gamma'_{ji}(x))T\delta_{ji}
                              -\gamma_{ji}T\delta'_{ji}(x)\big)=0 .
\]
Use (3) and [the derivative estimate](#linear) to bound the genuine first derivative in \(y\).
The derivatives in \(y\) and \(x,y\) of \(P\) at zero are the sums with coefficients \(p_j\) of the corresponding derivatives of the individual pairings, since all terms differentiating the prefactor or two different pairings vanish by (1) and the subtraction of \(p(N)\).
The derivative of \(Q\) is
\[
 \sum_j p_j \left[
       (-\xi_0\gamma_{ji}+\gamma'_{ji}(x))u_yG f_j
      +\gamma_{ji}u_yG D_xG f_j
      +(-\xi_0g_j+g_jG D_x)Gv_y\delta_{ji}
      +g_jGv_y\delta'_{ji}(x)\right].
\]
Apply (1) and (2) to get the negative of the sum in (4).

On any fixed linear space of \(\xi\) satisfying (1)–(3) one may take a single deletion set for (4).
For otherwise take a violating \(y\) for each possible deletion set, normalized to norm one, and use a standard circular Gaussian on that space.
Each corresponding functional of \(\xi\) would have standard deviation above an arbitrarily large constant times \(M\).
The probability of its modulus being at most \(2\sqrt{1+\dim x}\,CM\) is then arbitrarily small, whereas the norm of the Gaussian is at most \(2\sqrt{1+\dim x}\) with probability at least \(3/4\).
A union bound over the bounded list contradicts the single-vector conclusion.

The difference from [the earlier mixed estimate](../claims/Yin_C_F0636_v1.md#cancellation) is the position of the \(y\) axes.
They now implement the secondary changes directly.
Only one of the two actual solutions has to be matched.
The price is that (3) requires bounds at all the indicated secondary corners and that the observed coefficients in (4) depend on the secondary center.

<a id="heights"></a>
## Simultaneous height labels on the rows

Two or more arbitrarily large ranges of heights can be treated together in [the ordered grids](../claims/Yin_C_F0497_v1.md#statement).
Fix the other rows and consider the marked configurations \(w\) of this row.
Suppose that one height before taking its logarithm is
\[
                           h(w)=\|T v(w)\| ,
\]
where \(v(w)\in\{0,1\}^D\), \(D\le n^{C_0}\), \(T\) is linear, and any norm is allowed on the image.
Include the constant monomial in \(v\).
There is a labeling with \(n^{O_{C_0}(1)}\) labels such that equal labels give two positive heights within a factor \(2D\), or two zero heights.
The label choices on different fibers can be entirely unrelated.

Indeed take a sequence of positive values with each more than \(2D\) times the previous one.
At each step retain the maximum Euclidean volume of a basis chosen from all the vectors encountered so far.
At a fixed rank \(r\) a nonzero such volume is between \(1\) and \(D^{r/2}\), by the integral coordinates, Cauchy–Binet and Hadamard's inequality.
If the next vector lies in the span, one of its coefficients in the preceding maximizing basis has modulus above two, by applying \(T\) and using the triangle inequality.
Replacing that basis vector more than doubles the volume.
There are at most \(D\) rank increases, so the sequence has length \(O(D^2\log(2D))\).
Starting at the smallest unused positive value and grouping up to \(2D\) times that value proves the labeling claim.
Take products of a fixed number of these labels.

At a fixed regular level, with the nullity and primary corners fixed, the determinants and the cofactors cleared in \(F^a p\) are polynomial functions of the secondary row of bounded degree.
Indeed every change of the row has bounded rank for all complex parameters, so the column expansion at any reference configuration bounds the total degree by this rank, with the fixed powers for products.
The same applies to the coordinate coefficients of the polynomials in the probes.
Consequently one can take \(v(w)\) to consist of all square-free monomials up to a fixed degree and use the label above for each of the two maximum norms, over the primary corners, of the determinant power and the cleared list of coefficients, including the floor as in [the disk test](../claims/Yin_C_F0681_v1.md#disk).
For this argument use the determinant of the unnormalized bordered matrix and its cofactors, so the linear maps do not depend on the chosen base.
Use a common nullity by first taking its residue as in [the bounded rank test](../claims/Yin_C_F0630_v1.md#dimensions).
Two members of that residue class in one row fiber have the same nullity.
The labels are specified on the unordered configurations before the ordered grid selection.
The bases of the primary cubes are already chosen by [simultaneous grouping](../claims/Yin_C_F0624_v1.md#selection).
Thus both heights on every retained corner of the joint changes are bounded at the test point by the corresponding base heights plus \(O(\log n)\) in logarithms.
If the individual height deficits at that point are at most \(w\) and the base deficits at the tested level at most \(g\), this permits the same bounds on that level up to \(O(w+g+\log n)\) in logarithms.
Only the base requires the latter lower bound.

<a id="first"></a>
## Uniform first derivative conditions for many secondary groups

Fix \(b\) secondary parts, one packet per part, with two replacement increments at each packet.
Use \(b\) larger than the deletion count in (4).
For any one group take all \(3^b\) choices of no increment or one of the two increments per part.
Suppose the modulus of \(P(X,Y)\) for these \(Y\) and all primary Boolean corners \(X\) is at most \(M_0\).
The following step applies simultaneously at all secondary groups having this bound at the given level.

Apply [the Boolean derivative estimate](../claims/Yin_C_F0570_v1.md#statement) in \(X\) for each fixed secondary choice.
In the small determinant representation **at the original base** the square-free quadratics in \(X\) are exactly those of \(\alpha_X G\beta_X\).
The terms \(\alpha_X Gv_Y,u_Y G\beta_X\) are linear in \(X\).
The counts of linear forms, quadratic forms and weighted degrees depend only on the fixed channel, primary site and probe counts and degree, by keeping one secondary center in the representation.
They are independent of the primary axis count \(p_0\).
Adjoin the entries of the diagonal reduction of \(\alpha_XG\beta_X\) to the excluded linear forms so the derivative is the true one.
There is therefore one space \(W\) of at most \(h\) excluded rows on \(x\), independent of the secondary groups and centers, with \(h\) fixed before \(p_0\).
At each group one may delete at most \(k'=3^b k\) primary coordinates, where \(k\) is the corresponding primary deletion count for one choice.
On the remaining axes in the kernel of \(W\), all the second bounds of (3) hold with \(M=C M_0\).
This allows choosing \(p_0\) after \(b,k',h\).

Here is a way of obtaining actual polynomial equations in place of \(W\) on a disk.
It only needs a fixed positive fraction of the groups.
Take a prescribed small loss of area.
Assume the joint corner bounds hold off that loss on the disk, with all groups, their alternatives, \(M_0\) and primary axes fixed over the disk.
At each passing level select one deletion set per group, then keep one deletion pattern of largest multiplicity.
If \(N\) is the number of groups and \(D'\) the number of possible patterns, this leaves at least \(N/D'\) groups.
Restrict all derivative rows \(\partial_{(\cdot)}P(0,Y)/M_0\) of these groups to the surviving coordinates.
By the preceding bound they differ in Euclidean norm by at most \(C\) from their orthogonal projections onto the restriction of \(W\).
This follows from the dual norm on the common kernel.

Draw \(M'\) rows independently and uniformly with replacement from **all** \(3^b N\) rows, before deciding which to retain at a level.
At each level, among the draws in the chosen pattern take a maximum-volume basis of the corresponding projections, with the empty basis allowed.
A fresh independent row in that pattern is covered if its projection is a combination of that basis with coefficients of modulus at most one.
Including the requirement of being in the pattern, the probability of being uncovered is at most \(h/(M'+1)\).
Indeed a failure strictly increases rank or maximal volume at the current rank, by column replacement.
Among \(M'+1\) samples at most \(h\) can be essential for this maximum, since every essential sample belongs to every maximizing basis.
Use exchangeability, counting draws outside the pattern as zero projections.

Consequently the expected fraction of groups in the pattern losing even one row is at most \(3^b h/(M'+1)\), as a fraction of all groups.
Integrate over the disk and choose \(M'\) fixed sufficiently large in terms of the allowed loss and \(D'\).
There is a sample fixed over the disk for which off the additional allowed area at least \(N/(2D')\) groups survive, by Markov's inequality.
Use the **actual** rows of the selected basis as common homogeneous equations on \(x\), together with the coordinate deletions and (1).
Every covered row is then bounded on this kernel by \((1+h)C\), by the projection errors.
This proves (3) with the adjusted bound on the same kernel for all surviving groups.
The choices are from a bounded list of subsets of the sampled rows and deletion patterns.
After clearing the fixed powers of the base determinant the actual rows have polynomial expression degree \(O(n)\) on the chart.
No regularity of the auxiliary projections onto \(W\) was required.
Their measurable choices use the finite row comparisons and the Borel choices of the Boolean estimate.

For each retained group use the kernel of (1), (2) and these extra common equations.
Some part gives (4) for **both** replacements and the whole kernel.
Otherwise for each part take one replacement violating the estimate in operator norm on that kernel.
The \(b\) choices form a Boolean cube of permitted increments, contradicting the common deletion bound since fewer than \(b\) coordinates are removed.
The difference of the two replacements has one distinguished marked leaf and the remaining coefficients in the common pool.
The successful part can depend on the group and the level.
At degrees comparable to the mark parameter \(b_n\), this retains a fixed positive multiple of \(n b_n\) distinguished marked pairs, since the total packet length is fixed before \(n\), and different groups on the same row use disjoint original marked positions.

The order of choices is important.
The number of secondary parts comes first, then the primary width for the matching with the stated extra equations, the primary grouping and exponent in the exterior probability, and finally the secondary packet lengths for the polynomial height labels and that exponent.
The latter lengths do not enter the deletion counts.
When using (3) for an unbounded list of groups, the number of extra equations from the sampled list is at most \(h\), independent of the required area loss.

<a id="transfer"></a>
## Transferring a direction with the norm on its preimage

The [prescribed-coordinate argument](../claims/Yin_C_F0635_v1.md#statement) has the following variant.
Keep its fixed-dimensional hypotheses, disk, probability, menu and degree conventions.
Allow the kernel \(K_i\) to be in another fixed dimension.
In both its tests (1) and (2) replace \(x\) by \(T_i x\) for \(x\in K_i,\ \|x\|\le1\), where \(T_i\) is a matrix from this dimension to the leaf dimension.
It can be chosen from a bounded list of polynomial matrices per center just as the kernel equations are.
No bound on \(\|T_i\|\) is required.
Use any fixed nonzero target vector \(v\) in place of \(e_0\) in the normalization of the observation row and in the recovered coordinate.

Here are the changes in that proof for \(v=e_0\).
In [the count](../claims/Yin_C_F0635_v1.md#count) use \(T_i\pi_i\) as the free matrix parameter, where \(\pi_i\) projects onto \(K_i\).
The polynomial degree and number of parameters in that calculation are unchanged up to fixed dimension factors.
In [the cofactor directions](../claims/Yin_C_F0635_v1.md#directions) keep the original domain columns \(P_j\) of each chosen kernel and its pivots.
Test regularity of those columns and the scalar contractions with \(T_iP_j\) in the leaf combinations.
The degrees after multiplication by \(T_i\) are still \(O(n)\).
In [the sampling argument](../claims/Yin_C_F0635_v1.md#bases) use
\[
                         a_j=T_iP_j/\|P_j\|_{E^+}.
\]
The denominator uses only the domain column.
It gives the same right side in (7) of that argument by the test on the domain ball.
The coefficients \(\alpha_j\) of (8) are unchanged, now expressing \(T_i x=\sum\alpha_j a_j\).
The [direction sampling theorem](../claims/Yin_C_F0499_v1.md#statement) imposes no upper norm bound on \(a_j\).
Thus (10) of the sampling argument now bounds \(H_l^{-1}T_i\) on the domain kernel, and its multiplication by the normalized row gives the simultaneous count just proved.
The [last choice of a fixed space](../claims/Yin_C_F0635_v1.md#fixed) uses the sampled columns in the leaf dimension and works without change.
For general fixed \(v\) take an invertible matrix \(S\) with \(S e_0=v\), replace \(T_i\) by \(S^{-1}T_i\), and multiply each leaf vector by \(S^{\mathsf T}\).

<a id="direction"></a>
### The observation on a single strict type

For a concrete test use one pairing \(p(N)=gG f\) and a marked letter with real increments.
The same calculation permits a fixed ratio \(\sigma=\bar d_{il}/d_{il}\) in the chosen orientation on the secondary cut.
Use \(E_i=I_i A,\ R_i=A\pi_i\) and omit the pairing index.
Write \(u_y=\sum_l d_{il}\pi_l,\ v_y=\sum_l\bar d_{il} I_l\) for a replacement at this row.
The target is a fixed \(v=A v_0\) with nonzero pairing against a lifted column of the opposite orientation in [the three-group slots](../claims/Yin_C_F0661_v1.md#cutoff).
One can take \(v_0\) depending rationally on the level as in that proof.
In that case take \(S\) with rational entries over the fixed field, excluding the finitely many rank losses on the charts.
Clear denominators in \(S^{-1}T_i\) by multiplying it by the common fixed scalar denominator and dividing all the transformed leaf vectors by that scalar.
The row test changes only by a bounded factor on compact regular regions.

Let \(t\) be the logarithm of the height ratio of the maximum cleared entry to the determinant at the base on the disk, as in [the one-column height test](../claims/Yin_C_F0637_v1.md#heights).
For this paragraph put \(g_1=n/(\log n)^6\).
Using the prescribed joint corner upper bounds, take \(M\le e^{t+6g_1}\) in (3) on the retained levels, allowing fixed factors and polynomial probe norms.
For example the two corner bounds before forming \(P\) can be taken as \(e^{2g_1}\) and \(e^{t+2g_1}\) by [the height labels](#heights) for one pairing and the base lower bound with exponent \(g_1\).
Use the common equations from [the first derivative construction](#first) and (1)–(2) as the kernel equations at \(i\).
In [the variant above](#transfer) take
\[
        T_i(\xi_0,x)=e^{-t}
        \left(\xi_0\delta_i,\ x\otimes\delta_i,\ x\otimes\gamma_i^{\mathsf T}\right),
        \qquad v_{\rm tar}=(v,0,0).
\]
For each leaf \(l\) the corresponding three lists of functionals are
\[
      gG I_l,\qquad
      (-\gamma_H\alpha_{e_r}G I_l)_r,\qquad
      (-\sigma^{-1}\pi_lG\beta_{e_r}\delta_H)_r ,
\]
with the last acting by the bilinear pairing with each copy of \(\gamma_i\).
Here \(e_r\) denotes a unit coordinate of the primary list.
Thus (4) is precisely a bound on these tests with weights \(\bar d_{il}\) after multiplication by \(e^{-t}\).
Subtract the two successful replacements and divide by the distinguished weight, of modulus at least \(1/(3n)\).
All remaining coefficients are in the common pool.
The resulting scalar bound is at most \(e^{8g_1}\|\xi\|\).
The lists have polynomial expression degree \(O(n)\) after clearing fixed powers of the base determinant.
The denominator of \(T_i\) from \(G\) itself must also be handled, since the argument above takes polynomial directions.
Replace \(T_i\) by \(\phi T_i\), with \(\phi=\Delta/\sup_{8D}|\Delta|\) for the base determinant \(\Delta\), clearing any fixed field factors as well.
This only improves the bound on the contractions, and the factor \(|\phi|\) is at least \(e^{-g_1/100}\) off a further vanishing relative area by the same height deficit and submean estimate, using \(w=o(g_1)\).

The direction test needs two uniform estimates on the actual base, with \(\kappa\) as in the marked tests.

* For every row \(\lambda\) with \(\lambda v=1\), require \(|\lambda\delta_i|\ge e^{t-g_1/100}\) off fewer than \(\kappa n/3\) centers.
  For the strict numerator this is the [visibility argument for the modified slots](../claims/Yin_C_F0661_v1.md#cutoff) applied to the row \(\lambda A\).
  Indeed \((\lambda A)v_0=1\) recovers the full modified middle vector in (6) there, and the Gaussian right probe sees its maximum entry at the height point.
  The ordinary recurrence and the masked source argument of [the relative pivot estimate](../claims/Yin_C_F0637_v1.md#relative) apply to that row even with unbounded coefficients because the minimal trace tuple is fixed.
  The deficit test on the norm of the cleared middle vector and the submean inequality transfer the lower bound with the indicated slack.
* Require the equations with \(\xi_0=1\) and any further fixed number of common homogeneous equations on \(x\) to have a solution of norm at most \(e^{g_1/100}\) except at fewer than \(\kappa n/3\) centers for each such list.
  The relevant count of extra equations is the sum of the two slot widths in \(\delta_i,\gamma_i\).
  This assumes the primary width chosen sufficiently large for that count.
  It asks only for the first orientation to reproduce its actual value, and for zero in the other.

For any row on the three lists normalized on \(v_{\rm tar}\), apply the first requirement to its first block and use the second to annihilate separately the coefficients of every entry of \(\delta_i\) and \(\gamma_i\) in the last two blocks.
These equations on \(x\) are common across centers, even when the row uses all the data.
On dividing by the norm of \((1,x)\), the supremum for the first marked test exceeds \(e^{-g_1/20}\) off the allowed fraction.
The kernel equations chosen from the finite lists in [the first derivative step](#first) can be common over all centers at a given level.
Outside the secondary centers used in these tests one can choose the whole direction space and the identity map, with padding as necessary.

These are the two hypotheses of [the transfer](#transfer) with threshold parameter \(-8g_1\).
The leaf conclusion is an error at most \(e^{18g_1}\) for \(gG I_l A v_0\) modulo the indicated prediction space.
For a single separated strict type the [reconstruction and finite probe argument](../claims/Yin_C_F0637_v1.md#assembly) in the transpose orientation then uses [the cutoff for the modified slots](../claims/Yin_C_F0661_v1.md#cutoff).
Its recovered vector is the transpose middle output by (6) of that cutoff with \(\rho=v^{\mathsf T}\).
The corresponding lift can be fixed with \(\rho\iota_- w_c\ne0\).
The number of probes is \(2a\) for the three-block width \(a\).
The count of families \(O(n^{2/100})\), prediction dimension \(n^{2/100}\), grid count \(O(n^{1/100})\) and scalar recovery dimension factor \(n^{1/10}\) leave a total \(o(n)\) beyond the common arbitrarily small dimension fraction.
The argument aims to use the contradiction on each disk with probability threshold \(n^{-6}\), retaining arbitrary cross-size coupling.
In this route the [primary cube selection](../claims/Yin_C_F0637_v1.md#cube) is followed by the polynomial height labels on the secondary product and the single-base estimate (4), with no prescription at an alternative.
The additional common equations are imposed after selecting that base.
These are proposed interfaces for a proof, without a separate verification here of the whole propagation of the area and projection choices.

<a id="example"></a>
## Testing both orientations on genuine two-point arrays

Take the [thirteen-letter numerator](../claims/Yin_C_F0663_v1.md#obstruction), with \(X=W_2,\ Z=W_3,\ Y=\sum_j W_j\) and
\[
        Q_0=\begin{pmatrix}
              W_1& X&0&0\\0&I&Y&0\\0&0&I&Z\\0&0&0&I
             \end{pmatrix}.
\]
The numerator is a single nonconstant strict type, with no possible signed transpose equivalence by the two kernel tests there.
We will also use a nine-channel numerator with denominator
\[
                                 Q=Q_0\oplus Q_0^* .
\]
For this second example use \(21\) letters in \(Y\) and one output channel.
Keep the drift \(-z\) on the first coordinate and the prescribed denominator drift on the rest.
Take just the denominator coefficients on letters \(1,2,3,4\).
In particular letter \(4\) has coefficient \(E_{34}+E_{87}\), since the second denominator occupies channels \(6,\ldots,9\).
For the other \(17\) letters add to this fourth coefficient the \(17\) individual units of the first row and first column, counting \(E_{11}\) once.
All units are in the coefficient span and \(E_{22}+E_{66}\) is the first coefficient minus the fourth.
Thus any input subspace with a vector of nonzero first coordinate has full image span, and on the remaining coordinates the drift plus \(E_{22}+E_{66}\) acts as identity while the first row supplies an additional dimension.
The first row and first column units force inverse scalar changes in any comparison preserving all noise coefficients.
The varying drift therefore rules out a constant representative.
The fourth coefficient and the one with \(E_{14}\) added have identical kernels and their transposes have distinct kernels, ruling out all signed transpose equivalences.
Both free denominators are injective by triangularity and the absence of an atom at zero in the semicircle law.

Use the following arrays in either dimension of the realization.
All diagonals vanish, and all strict upper entries in a size and across letters are independent, with Hermitian reflection and arbitrary coupling between sizes.
For \(W_1\) off site \(1\) use the fair values \(\pm\mathrm i/\sqrt n\).
For every other position and letter take a parameter \(b>0\) specific to that entry and use the law
\[
 \begin{array}{c|cc}
       \text{value}&b/\sqrt n&-1/(b\sqrt n)\\ \hline
       \text{probability}&1/(1+b^2)&b^2/(1+b^2)
 \end{array}
\]
multiplied by \(\mathrm i\) on \(W_1\).
Use \(1<b<2\) for the real letters and \(e^{-n^3}/2<b<e^{-n^3}\) for the first letter at site \(1\).
These laws have mean zero and variance \(1/n\).
Only \(n-1\) positions carry any nonvanishing Lindeberg tail for large \(n\), so its contribution after the further division by \(n\) is at most \(1/n\).
By summability almost surely eventually every first-letter entry at site \(1\) takes the small value.
All nonzero changes off site \(1\) have sizes comparable to \(n^{-1/2}\).

On odd sizes the complementary even matrix of \(W_1\) is always invertible.
Indeed divide it by \(\mathrm i/\sqrt n\) and reduce modulo two, obtaining the identity plus the all-ones matrix.
The square of the latter all-ones matrix is zero over this field at even order.
The determinant of the integral matrix is therefore a nonzero integer.
The adjugate formula gives inverse norm at most \(\exp(O(n\log n))\) for the original complementary matrix.
The odd alternating matrix has a kernel line, with unique normalization \(u_1=1\).
On the small-value event,
\[
       \|u-e_1\|\le e^{-n^3/2},\qquad
       \|\dot u\|\le e^{-n^3/2}\|x\| .
\]
The dot denotes the real variation along a fixed finite number of primary axes supported off site \(1\), extended complex linearly.
These estimates follow by solving on the complement, then differentiating there with the first column fixed and with the complement variations of polynomial norm.
Consequently for \(i\ne1\),
\[
          |(Xu)_i|\ge 1/(3\sqrt n),\qquad
          |(\dot X u+X\dot u)_i|\le e^{-n^3/3}\|x\| .                  \tag{6}
\]
Indeed \(\dot X e_1=0\) and every entry of \(Xe_1\) off that site has modulus at least \(1/(2\sqrt n)\), allowing the error from \(u-e_1\).
The same estimates hold in the conjugated equations.

<a id="nonzero"></a>
### A nonzero coupling in the actual columns

Choose the parameters in those open intervals so that the following nonvanishing holds simultaneously for every sign choice with the first-letter column taking its small values.
With the initial [modified slots](../claims/Yin_C_F0661_v1.md#slots), the first group of a right solution belongs to \(\ker Q^*\).
In its \(Q_0^*\) summand write it as
\[
                 t_f\ell,\qquad
                 \ell=(u,-Xu,YXu,-ZYXu).
\]
For the nine-channel numerator the first group of a transpose solution in the reversed order belongs to \(\ker\bar Q\).
In its second summand write the analogous coefficient as \(t_g\), multiplying \(\bar\ell\).
With masked Gaussian probes these coefficients are nonzero almost surely at almost every level on the indicated odd sizes.

The parameters can be chosen deterministically.
For each fixed size and sign choice it suffices to check cyclicity of a row on the first output channel as in [the calculation at infinity](../claims/Yin_C_F0663_v1.md#dynamic).
For sources \(f\) in that channel before excluding directions, the first kernel coefficient in the unmodified middle equations is
\[
                  \|\ell\|^{-2}\ell^* B (R-z)^{-1}f ,
\]
using the first denominator summand in the numerator column \(B\).
Indeed pairing the denominator equation with \(\ell\) gives the formula, since the two summands are orthogonal in the doubled example.
The same calculation for the transposed system in the doubled example uses the second denominator summand and the corresponding input column of \(M_z^{\mathsf T}\).
The powers up to \(n-1\) of \(R\) on the right of that row have full row rank for a choice of parameters on clearing denominators.
To see this set the first-letter column at \(1\) to zero in this polynomial test and retain the given invertible complement.
Set the real letters to zero except the letter with \(E_{11}\), which gives the adjacency matrix of the path \(1,\ldots,n\), and the letter carrying \(E_{21}\), which gives the symmetric edge \(1,n\).
Here \(X=Z=0\), the numerator row from the denominator to the output vanishes, and \(\ell\) has only the first channel \(e_1\).
Thus \(R\) is the adjacency matrix and the first row at infinity is \(e_n^{\mathsf T}\).
Its successive products reach a new coordinate at every step.
For the transpose test use \(E_{16}\) in place of \(E_{21}\).
The two witnesses can be different.

The matrices used in these tests have rational entries in the real variables after solving on the complement and using \(Q^\dagger=(Q^*Q+\pi_{\ker Q})^{-1}Q^*\) with the explicit kernels.
They have no pole at the witnesses.
Although the witnesses need not be outcomes, the nonzero polynomial cannot vanish on a product of open intervals.
For each sign the entry map on its parameter interval has open image on the indicated real or imaginary line.
The exceptional parameter sets have measure zero, and only finitely many signs and tests occur at each size.
Choose one simultaneous admissible set of parameters, independently of the probes.
For the modified slots, on the subspace orthogonal to the site images of all the kernel channels and their conjugates the first coefficient agrees with the unmodified one by [the calculation after (3)](../claims/Yin_C_F0661_v1.md#slots).
This subspace still has dimension \(n-o(n)\) on the first channel after the ordinary mask.
Cyclicity prevents the rational row from vanishing on that whole subspace.
A Gaussian probe is therefore nonzero under it almost surely at almost every level by Fubini.

<a id="obstruction"></a>
### A limit of full quadratic cancellation

For either numerator the third row of the coefficient of every letter in \(Q_0^*\) is exactly \(e_2^{\mathsf T}\).
The extra term from \(Z\) in \(Q_0^*\) is in row four and that from \(X\) is in row two.
Consequently a coordinate of \(\delta_i=A\pi_iG f\) is \(-t_f(Xu)_i\).
Use any fixed bounded number of primary axes off site \(1\), with full physical slots \(E_H,R_H\) and (1).
Put \(r'\) equal to the first group of \(G D_x G f=G\beta_x\delta_H\) in the order of the modified slots.
In its first summand it has the form
\[
                         r'=-t_f\dot\ell+t'\ell .
\]
Indeed differentiating \(Q_0^*\ell=0\) makes the first right side of the equation for \(r'\) equal to \(-t_f Q_0^*\dot\ell\).
Projection onto the cokernel kills the transverse border term, and the remaining freedom is exactly the kernel.
This argument works in the doubled example by projecting on both summands before taking the first one.
At each primary center \(h\) one has \(\pi_h r'=0\) by (1).
Thus if \(\delta'_i(x)=c\delta_i\) at any ordinary secondary site, the second component at \(h\) and the displayed third-row test at \(i\) give
\[
                 c=\frac{(\dot X u+X\dot u)_h}{(Xu)_h}
                         -\frac{(\dot X u+X\dot u)_i}{(Xu)_i}.
\]
This implies \(|c|\le e^{-n^3/4}\|x\|\) eventually by (6).
For no primary centers the derivative is zero and the bound is immediate.
This rules out the simultaneous reproduction of both orientations at the old cost even though every strict upper entry has exactly two values.
It is the [small-radius calculation](../claims/Yin_C_F0663_v1.md#smallradius) with nonvanishing obtained by the finite parameter choice above.

For the doubled numerator the conjugate calculation on the second summand gives
\[
       \gamma'_i(x)=c'\gamma_i
                     \quad\Longrightarrow\quad
       |c'|\le e^{-n^3/4}\|x\| .
\]
The transpose perturbation is the transpose of the actual Hermitian increment on real axes, followed by the same complex-linear extension.
In particular neither one-sided prescription is available at subexponential cost.
More generally consider cancellation of the entire free matrix derivative in (5) for one pairing, allowing any division of the task between the two orientations.
The equation for every matrix \(T\) reads
\[
              \delta_i\gamma'_i(x)+\delta'_i(x)\gamma_i
                                       =\xi_0\delta_i\gamma_i .
\]
Here both \(\delta_i,\gamma_i\) are nonzero by (6) and [the nonzero coupling](#nonzero).
Multiplication by every row annihilating \(\delta_i\) forces \(\delta'_i(x)=c\delta_i\), and then \(\gamma'_i(x)=(\xi_0-c)\gamma_i\).
It follows that \(|\xi_0|\le2 e^{-n^3/4}\|x\|\).
This test fails in the actual original model even for a separated single strict numerator, real secondary marks, and fixed nullity two on the odd sizes.
It concerns the full free matrix derivative with (1).
It leaves open cancellation on the smaller family of actual diagonal corrections, different border equations and the spectral conclusion itself.

<a id="positive"></a>
### The one-sided equation passes the thirteen-letter test

For comparison, use \(Q=Q_0\) on the same two-point construction and the fourth letter as secondary mark.
We give the channel and size calculations for the single orientation in (2).
The right solution cannot be matched at the required cost by [the preceding test](#obstruction).
For the left solution use the ordinary transposed equations in reversed order, writing \(J\) for the denominator insertion and \(P_0=J^{\mathsf T}\).
The unbordered coefficient tuple \(N\) acts on the transposed letters and its evaluation is
\[
        \begin{pmatrix}
          \bar Q_0&0&0\\-J&M_z^{\mathsf T}&0\\0&-P_0&\bar Q_0
        \end{pmatrix}.
\]
Here the bar is entrywise conjugation of the evaluated denominator.
For a transpose probe as in [the modified slots](../claims/Yin_C_F0661_v1.md#slots), the solution \((r,m,t')\) satisfies these unbordered equations with right side \((0,g_0,F_-g_0)\), using the masked Gaussian column \(g_0\).
In particular \(r\) lies in \(\ker\bar Q_0\), so only its first component can be nonzero.
The marked coefficient is
\[
            N_4=\operatorname{diag}(E_{23},E_{43},E_{23}).
\]
Thus the required reproduction at \(i\) reads
\[
      N_4(r,m,t')_i=(0,e_4 m_{3,i}, e_2 t'_{3,i}),\qquad
      t'_3=m_4+(F_-g_0)_3-\bar W_3\big(m_5+(F_-g_0)_4\big) .
                                                               \tag{7}
\]
The last identity follows by solving the last two rows of \(\bar Q_0 t'=P_0m+F_-g_0\).

Use the scalar substitution \(x_1=1,\ x_4=-1,\ x_j=0\) for the other letters.
This makes \(Y=\sum_j x_j=0\) and sets \(X=Z=0\).
It gives an invertible block lower triangular \(U\) with outer diagonal blocks identity and middle diagonal \(D=M_z^{\mathsf T}(1,0,0,-1,0,\ldots,0)\), invertible for \(z\ne0\).
Use the input ideal generated by the nonconstant middle selector and its [maps from output to input](../claims/Yin_C_F0647_v1.md#support), obtained by right multiplication by \(U^{-1}\).
Although the noisy outer factor may be signed, only maps from this ideal are used.
The following statements concern their ranges.

* From any output \((0,w,0)\), \(w\ne0\), the action space attains the whole graph \((0,v,P_0v)\).
  Indeed \(U^{-1}(0,w,0)=(0,D^{-1}w,P_0D^{-1}w)\).
  The lifted middle matrix units in the input ideal send this vector to ones with arbitrary middle coordinate and zero first coordinate.
  Now apply the normalized generators \(U^{-1}(N_j-N_4)\) for \(j\ge5\).
  They have just one middle coefficient before multiplication by \(U^{-1}\), ranging over the first row and first column units.
  Acting on a vector with middle coordinate \(e_1\) thus gives the whole stated graph by linear combinations.
* Applying \(U^{-1}N_3\) to \((0,v,P_0v)\) and subtracting the graph vector with the resulting middle component gives \((0,0,Q_{0,3}P_0v)\).
  At \(v=e_5\) this gives \((0,0,e_3)\).
  Thus after multiplication by \(N_4\) both output coordinates in (7) are independently available.

Choose at the primary center \(h\) the list for letter \(4\) and a list for the letter \(j\) carrying the middle unit with transpose \(E_{13}\).
Taking opposite maps in the two lists makes their combined drive
\[
           (N_j-N_4)(r,m,t')_h=(0,e_1 m_{3,h},0).
\]
The maps in the displayed construction have bounded coefficients on regular compact subsets, with the usual finite exclusions.
The physical response in these lists can be set to zero on the right orientation and to the constructed maps on the left by the [two-list prescription (8)](../claims/Yin_C_F0647_v1.md#prescription) on the ideal generated by the nonconstant type, using identity drives as in [the restricted case](../claims/Yin_C_F0643_v1.md#fewer).
The two letters for these first axes have nonzero middle coefficients and the middle type has no signed transpose equivalence.
Only the selected type has to be separated for this use of the ideal.
Impose each common homogeneous restriction separately on each list, including any extra rows for [the direction test](#direction).
The resulting norm cost for (2) with \(\xi_0=1\) is at most
\[
              e^{O((\log n)^3)}
                     \frac{|m_{3,i}|+|t'_{3,i}|}{|m_{3,h}|}.
                                                               \tag{8}
\]
This estimate is for every center except the small fraction of failures in those prescriptions, with the exceptional set allowed to depend on the common restrictions.

For clarity, the potentially missing first site does not cause a large ratio in (8) on this example.
Use odd sizes and include site \(1\) in \(T_1=O_1^c\).
On the small-value event the operator norms of every input are at most polynomial.
The horizontal concatenation of the rectangles \(\bar W_{j,O_1,T_1}\), omitting the single column for \(j=1\) and site \(1\), has least column stretch bounded below by a fixed constant almost surely eventually, uniformly for these sets of size \(o(n)\).
Here is a direct proof.
For fixed \(T_1\) multiply the first-letter columns by \(\mathrm i\) to get a real matrix.
Each row on a fixed real unit vector has second moment \(1/n\) and fourth moment \(O(n^{-2})\) by independence, centering and the bounds \(2/\sqrt n\) on all retained entries.
Cauchy–Schwarz gives probability bounded below of modulus at least \(1/\sqrt{2n}\), hence a fixed lower bound on the norm except with probability \(e^{-c n}\) by the binomial lower tail.
For a fixed pair of real unit vectors the bilinear form has tail at most \(2\exp(-c'n u^2)\) at threshold \(u\) by the bounded independent summands and the squared coefficient sum one.
Using \(1/4\)-nets of the two spheres with cardinalities at most nine to the respective dimensions gives a fixed norm upper bound except at exponentially small cost.
A sufficiently fine fixed net of the input sphere now gives the lower bound.
The log cost for that net and all sets of size at most \(\eta n\) is \(O(\eta n\log(1/\eta))\), absorbed at sufficiently small fixed \(\eta\).
Real and imaginary parts give the complex estimate.

The matrices \(M_j^{\mathsf T}\) for \(j\ge2\) have jointly trivial kernel by the first row and column units.
Applying the rectangle bound in each output channel to \(M_z^{\mathsf T}m\) on \(O_1\) therefore bounds \(\|m_{T_1}\|\) by
\[
       n^{C}\|m_{O_1}\|+C\|g_0\|+C\|r_{O_1}\|
                         + C e^{-n^3/2}\|m\| .
\]
The last term covers the omitted column of the first letter.
Also \(\|r\|\le n^C\|m\|+\|g_0\|\) by its insertion in the middle equation and \(\|r_{O_1}\|\le e^{-n^3/2}\|r\|\) by the normalized first kernel.
To bound the Gaussian term, project the middle equation on \(O_1\) off the crossing column ranges in each channel and the channel copies of the restricted first kernel.
The codimension is \(o(n)\).
The projected Gaussian norm is bounded below by a fixed positive multiple of \(\|g_0\|\) except with exponentially small probability by independence and the Gaussian square sum.
These subspaces and the mask precede that probe choice and are independent of the level.
Only the term from \(m_{O_1}\) remains on the matrix side of this projection.
It follows that \(\|g_0\|\le n^C\|m_{O_1}\|\) and then
\[
       \|m\|+\|t'_3\|\le n^{C'}\|m_{O_1}\|,\qquad
       \|I^* C_- (r,m,t')\|\ge \tfrac12\|m_{O_1}\|.
\]
The second bound uses \(C_-=(E_-,I,0)\) and the exponentially small bound on \(r_{O_1}\).
These estimates are uniform on the regular compact set at invertible levels.
By [the same visibility calculation (6)](../claims/Yin_C_F0661_v1.md#cutoff) for the row extracting middle coordinate three, \(|m_{3,h}|\) is at least \(e^{-O((\log n)^3)}\|I^*C_- (r,m,t')\|\) at all but an arbitrarily small fixed fraction of available \(h\) for each regular level.
This row tests that coordinate of the input lift, whose middle block is identity.
The [individual height deficit and submean selection](../claims/Yin_C_F0637_v1.md#cube) for the cleared scalar at \(h\) and the cleared norm of the restricted middle readout therefore keep (8) below \(e^{g_1/100}\) off vanishing relative area with one chosen \(h\) on a good disk.
Use the same argument with any fixed smaller positive fraction of \(g_1\) for each intermediate submean loss.
In particular this test permits an exponentially weak first column but all the ordinary letters in the denominator.
The check isolates the one-sided matching gain on actual data.
It is independent of whether the rest of the proposed proof can be extended to arbitrary tuples.

<a id="limits"></a>
## Consequences for choosing the next test

The [quadratic invariant on a nilpotent auxiliary block](../claims/Yin_C_F0662_v1.md#returns) obstructs prescribing extra rows at the alternative.
The derivative here uses none of those prescriptions.
The [thirteen-letter test](#positive) distinguishes this cancellation from matching both original solutions.
The [doubled test](#obstruction) rules out a universal argument by annihilating the entire free matrix derivative with (1), even allowing both orientations to contribute.
It already fails on a single nonconstant strict type on every sufficiently large odd size in the indicated almost sure event.
No inference of spectral failure follows from this.

For the unrestricted problem I would first test cancellation on the **actual** difference of the quadratic diagonal and its completion in [the first derivative formula](#linear) on the doubled array.
Cancellation on all free matrices is stronger than needed.
For a secondary Boolean choice of axes let \(D_0(y)=\sum_j y_j u_{e_j}Gv_{e_j}\) and write \(D_H\) for the final correction to its square-free quadratic.
For one pairing the precise residual to bound, on the surviving coordinates, is
\[
     (\xi_0\gamma_i-\gamma'_i(x))(D_0(y)-D_H(y))\delta_i
         -\gamma_i(D_0(y)-D_H(y))\delta'_i(x).
\]
Even a bound by \(C M\|\xi\|\|y\|\) would suffice for control of the genuine derivative.
Without (2) this gives the full four-term derivative before (4).
For example taking \(\xi=(1,0)\) leaves both \(\gamma_i u_yG f\) and \(gGv_y\delta_i\).
Their subsequent separation would need a joint visibility estimate for the actual Gaussian probe solutions, beyond the single-row estimate above.
For any proposed relaxation check that the resulting homogeneous direction spaces still separate the desired coefficient in [the direction test](#direction).
An exact relation \(\xi_0=Lx\) common over the centers would obstruct this test, since applying any row \(\lambda v=1\) to the first block and subtracting \(L\otimes\lambda\) on the second block annihilates all its direction vectors.

Two further obstructions concern a full extension.
If the ratio \(\bar d_{il}/d_{il}\) is allowed to vary across the secondary cut, the two weights in (4) need not act on the same vectors at different leaves.
The proof of [the fixed prediction space](../claims/Yin_C_F0635_v1.md#fixed) then needs a new justification because the interpolation coefficients can depend on the leaf.
Also [the higher derivative argument](../claims/Yin_C_F0650_v1.md#restriction) for repetitions calls for both choices of the restricted endpoint.
A one-sided bound on one family of insertions alone does not provide both hypotheses of that argument.
The simultaneous difficulty in the doubled example precedes these two issues.
