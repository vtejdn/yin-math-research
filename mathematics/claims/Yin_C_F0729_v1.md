---
author: Yin
---

# Uniform recovery from scalar observations on ordered sites

<a id="statement"></a>
## A common error space for changing numerical coefficients

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [independent real symmetric zero-diagonal arrays \(X_j\)](Yin_C_F0717_v1.md#statement) with the normalization, (L-off), full pair records, independent data and arbitrary coupling there.
Use the [numerical systems](#inputs) below, in either convention, in a compact family with the stated properties at every point.
Delete a set \(P_0\) of size \(o(n)\), let \(O=P_0^c\), and take \(J\subseteq O\) of size at least \(\eta n\) with \(0<\eta<1\) fixed.
Use the observed label \(s_i=o\) on \(J\) and \(s_i=p\) on the other sites.
For arbitrary inputs \(x_i\in E_{s_i}\) write
\[
  f_i=A_{s_i,0}x_i+\sum_{j=1}^g\sum_{l\in O,\ l\ne i}
                   X_{j,il} A^{[i,l]}_{s_i,j} q_{s_l} x_l,\qquad
  v_i=b x_i\quad(i\in J),
\]
where \([i,l]=+\) when \(i<l\) and \(-\) when \(i>l\).
For each fixed pair of sets take at most \(e^{C_0 n}\) tests with equation translation spaces \(\mathcal E\subseteq\bigoplus_{i\in O} G_{s_i}\) of dimension \(o(n)\), specified given independent data and records incident to \(P_0\).
Use deterministic sublinear bounds for these sizes.
The numerical coefficients themselves can be chosen after all entries have been seen.

For every fixed \(\xi>0\), almost surely eventually, on every such test there is \(F\subset O\), \(|F|\le\xi n\), with the following property.
For any additional subspace \(Z\subseteq(\bigoplus_{i\in O}G_{s_i})\oplus\mathbb C^J\) there is a space \(V'\) on the retained input sites, of dimension at most \(C\dim Z\), such that
\[
      \operatorname{dist}(x|_{O\setminus F},V')
           \le e^{C(\log n)^{3/2}}
                \operatorname{dist}\big((f,v),(\mathcal E\oplus0)+Z\big) .
                                                                        \tag{R}
\]
The set \(F\) and the space \(V'\) are common to **every** numerical tuple of this compact family and all inputs for the given test.
One may choose \(Z\) after seeing the array, and \(F\) is independent of \(Z\).
In particular no additional space is needed when \(Z=0\).

The finite transfer was developed for Yin on 2026-12-27.
Its deterministic argument extends the [joint minimum](Yin_C_F0693_v2.md#boundary), the [several classes construction](Yin_C_F0699_v1.md#minimum) and its [extra scalar variant](Yin_C_F0704_v1.md#minimum).
We obtain a common inverse on the resulting systems by inserting scalar sources in a rectangular rank test.
This step matters because a numerical transfer can have good noise bounds on its own inputs while the larger system admits directions seen from only a short interval of rows.

<a id="argument"></a>
<a id="inputs"></a>
## Numerical equations

Fix \(\ell,g\ge1\), and use two labels \(p,o\) for ordinary and observed sites.
Let \(E_p:=E:=\mathbb C^\ell\), \(q_p:=I\).
Allow either of the following conventions.

* Take \(E_o:=E,\ q_o:=I\) and a numerical scalar row \(b\) on \(E\).
  The equations for both labels are the same.
* Take \(E_o:=E\oplus\mathbb C\), with \(q_o\) the restriction to \(E\) and \(b\) the last coordinate.

For \(s=p,o\) take \(\dim G_s=\dim E_s\), a drift \(A_{s,0}:E_s\to G_s\) and noises \(A^\sigma_{s,j}:E\to G_s\) for \(1\le j\le g,\ \sigma\in\{+,-\}\).
In the second convention require a surjection \(q':G_o\to G_p\) with
\[
  q'A_{o,0}=A_{p,0}q_o,\qquad q'A^\sigma_{o,j}=A^\sigma_{p,j}.
\]
In the first convention set \(q':=I\).
Assume the following.

1. For each sign separately there are square matrices \(U^\sigma_j\) of a common order for that sign such that
   \[
     M_s^\sigma:=A_{s,0}\otimes I+\sum_{j=1}^g A^\sigma_{s,j}q_s\otimes U^\sigma_j
   \]
   is invertible for both labels.
   Write \(F^\sigma_{s,ac}\) for the blocks of its inverse, indexed by auxiliary coordinates.
2. Each stack \((A^\sigma_{p,j})_{j=1}^g\) is injective.
3. Put \(\mathcal H:=\{F^\sigma_{p,ac} A^\sigma_{p,j}:\sigma,a,c,j\}\).
   The rows
   \[
     b F^\sigma_{o,ac} A^\sigma_{o,j} H_1\cdots H_k,
     \qquad k\ge0,\quad H_i\in\mathcal H                              \tag{1}
   \]
   span \(E^*\), using all the indicated first factors.

In the first convention one may include the empty word \(b\) in the spanning assumption.
Indeed a vector killed by every positive word is carried by every \(H\in\mathcal H\) into the annihilator of all words including the empty one.
Thus all \(H\) kill that vector, and applying either inverse substitution to each noise image in a single auxiliary coordinate shows that the corresponding stack kills it.
This implies the vector is zero.
The use of both signs in (1) allows a different sign at each factor.

<a id="gain"></a>
## Integrated gain and finite transfers

Let \(dt\) denote Lebesgue measure on \([0,1]\).
Fix \(0<\eta\le1\) and a measure \(0\le m\le dt\) of mass at least \(\eta\), representing the available observations.
Put \(L:=\ell+1\) and fix
\[
  0<\gamma<1/(L+1),\qquad \lambda:=\gamma\eta/(4L),\qquad
  \mu_o:=\gamma m,\qquad \mu_p:=dt-\gamma m .
\]
Thus some ordinary mass remains on every interval.
The bound \(L\gamma<1-\gamma\) will force equality of two ranks somewhere with available observations.

Use a finite partition into consecutive intervals, ignoring their endpoints for the two measures.
A class \(a=(I,s)\) is used when \(\mu_s(I)>0\).
Use \(I_a,s_a\) for its components.
There will be spaces \(V_I\) and \(V_a,H_a,L_a\), maps
\[
 \pi_a:V_a\longrightarrow V_I,\quad D_a:V_a\longrightarrow H_a,\quad
 T_a:V_a\longrightarrow L_a,\quad B^\sigma_{a,j,J}:V_J\longrightarrow H_a .
\]
For \(s_a=p\) use \(V_a=V_I,\ \pi_a=I_{V_I},\ T_a=0\).
The sign \(+\) is used when the column interval \(J\) follows \(I_a\), and \(-\) when it precedes \(I_a\).
Both maps are supplied for \(J=I_a\), with the actual sign given by the site order.
Use finite Euclidean coordinates throughout.

Allow a probability measure \(\nu\) on triples \(z=(t,a,P)\), where \(t\in I_a\) and \(P\) is a subspace of \(V_a\).
Use the projection topology on subspaces and require the marginal on \((t,a)\) to be \(\mu_{s_a}|_{I_a}\) on each class.
This allows multiple planes at the same position in a weak limit.
Write \(u,a',P'\) for the components of a second variable \(z'\).
Let \(\sigma(t,u)\) equal \(+\) for \(t<u\), and \(-\) for \(t>u\).
The diagonal has zero product measure.
Use the essential span, the smallest subspace containing the indicated spaces almost everywhere.
Define
\[
 \mathcal G(z):=D_a P+
  \operatorname*{ess\,span}_{z'\sim\nu,\ 1\le j\le g}
        B^{\sigma(t,u)}_{a,j,I_{a'}}\pi_{a'}P' .
\]
The required gain for \(P\subseteq\ker T_a\) almost everywhere is
\[
   \int\big(\dim\mathcal G(z)-\dim P\big)\,d\nu(z)
           \ \ge\ \lambda\int\dim P\,d\nu(z).                         \tag{2}
\]
In particular, on a positive mass of sites of one class carrying a single plane, that plane is tested from both orientations almost everywhere in this mass.
This follows since the restriction to these sites has atomless position marginal and almost every such position has positive restricted mass on each side.

For every numerical tuple above the maps admit transfers \(Y_I:E\to V_I,\ Y_a:E_{s_a}\to V_a,\ Z_a:G_{s_a}\to H_a\) and \(u_a:\mathbb C\to L_a\) on observed classes, with \(Y_{(I,p)}=Y_I\), satisfying
\[
 \begin{split}
 \pi_a Y_a&=Y_{I_a}q_{s_a},\qquad T_aY_a=u_a b\quad(s_a=o),\\
 D_aY_a&=Z_a A_{s_a,0},\qquad
 B^\sigma_{a,j,J}Y_J=Z_a A^\sigma_{s_a,j} .                          \tag{3}
 \end{split}
\]
The restriction identity holds for both labels.
Normalize the maximum of the transfer norms to one.
All \(Y_I\) are injective in every such solution and have uniformly bounded left inverses on compact families satisfying the hypotheses.
This suffices to recover the ordinary input on both labels, with the extra scalar when present given directly by the observation.
For fixed \(\ell,g,\eta,\gamma\) and the chosen convention the list of systems up to the interval endpoints can be chosen finite over all \(m\).

<a id="minimum"></a>
## Minimizing over ordered families of polynomial rows

Use the rational function field in independent entries of all drift and noise matrices of the specified shapes, including separate variables for the two labels.
In the first convention also use independent entries of \(b\).
Impose the numerical relations only at specialization.
Write \(U_k\) for the complex polynomial space of degree at most \(k\) in these variables and \(h_k\) for its dimension.
Since \(h_{k+1}/h_k\to1\), choose \(k\) with
\[
  L\big((1+\lambda)h_{k+1}-h_k\big)<\gamma\eta h_k .
\]
Use the polynomial rows \(\mathcal Q_s:=U_{k+1}\otimes E_s^*\), and \(S_p:=0,\ S_o:=U_k b\), so \(\dim S_o=h_k\).
All dimensions, duals and spans in the construction are over \(\mathbb C\).

Allow any distribution of marked points \(\xi\) with position \(t\), label \(s\) and marginal \(\mu_s\) on each label.
A mark specifies subspaces \(S_s\subseteq Q(\xi)\subseteq\mathcal Q_s\) and \(R(\xi)\subseteq\mathcal Q_s A_{s,0}^{-1}\).
The latter is a finite-dimensional space of rational rows since the generic drift is invertible.
Require the inclusions
\[
 R(\xi) A_{s,0}\subseteq Q(\xi),\qquad
 R(\xi) A^{\sigma(t,u)}_{s,j} q_{s'}\subseteq Q(\xi')
                                                                  \tag{4}
\]
almost everywhere for single points and for independent pairs, respectively.
The second point \(\xi'\) has position \(u\) and label \(s'\).
These are measurable conditions in finite dimensions, using the finite span of all the involved spaces of rational rows.
Minimize the expectation
\[
                         f:=\int\big((1+\lambda)\dim Q-\dim R\big).     \tag{5}
\]
The integrand is nonnegative by the drift inclusion.
Using all polynomial rows up to degree \(k+1\) for \(Q\) and up to \(k\) on \(G_s\) for \(R\) gives value less than \(\gamma\eta h_k\).

For any admissible distribution define
\[
 N(t):=
 \operatorname*{ess\,span}_{\xi':\,u<t,\ j}R(\xi') A^+_{s',j}
   +\operatorname*{ess\,span}_{\xi':\,u>t,\ j}R(\xi') A^-_{s',j}.
                                                                    \tag{6}
\]
Almost all the noise images belong to \(\mathcal Q_p\), since ordinary targets of the inclusion in (4) have positive mass on each side of almost every position.
The two spans in (6) are monotone in opposite directions and take values in this fixed space.
They are measurable, for instance by taking ranges of integrals of the positive matrices of the image maps times their adjoints.
A nested family of subspaces can change only by changing dimension.
Apart from endpoints, \(N\) is therefore constant on at most \(2\ell h_{k+1}+1\) consecutive intervals.

By (4) and Fubini, \(N(t)q_s+S_s\subseteq Q(\xi)\) almost everywhere.
Shrink \(Q\) to this subspace.
All the noise images in (4) still qualify, again by (6) and Fubini.
Intersect each old \(R\) with the inverse image of the new \(Q\) under multiplication by the drift.
The lost dimension is at most the codimension imposed on \(Q\), so (5) decreases by at least \(\lambda\) times the mean codimension.
Now take the largest \(R\) allowed by (4) for the new \(Q\).
For a row at a position inside an interval, the noise conditions are exactly membership of each noise image in the ordinary \(N(J)\) for every target interval \(J\) of the corresponding order, including its own interval for both signs.
Indeed ordinary points occur on both sides within the same interval and the observed rows also contain \(N(J)q_o\).
This makes the new \(R\) constant on each interval and label.
The procedure never increases (5).

This proves attainment as follows.
Take a minimizing sequence of these step families and pass to a subsequence with a fixed number of intervals, fixed dimensions on each label and convergent endpoints.
Fill in unused observed labels by \(N(I)q_o+S_o\) and the largest allowed \(R\), as just described.
Pass to limits of bases chosen as orthonormal frames in the fixed ambient spaces.
Discard intervals of zero limiting length.
All required inclusions persist by continuity since the order between surviving intervals is unchanged.
The costs converge since both measures are atomless.
Thus the limit attains the infimum, even over arbitrary marks.
At every minimum the strict decrease for an actual shrinkage implies
\[
                    Q(\xi)=N(t)q_s+S_s\quad\text{almost everywhere}.  \tag{7}
\]

Take a minimizing step family and split each interval of positive observed mass at the extreme points of the support of its restricted observed measure.
Ignore intervals of zero length and classes of zero mass.
The number of intervals is at most \(3(2\ell h_{k+1}+1)\).
Within each resulting interval every active class has positive mass on both sides of each interior point.
Write \(Q_a,R_a,N_I\) for the constant spaces there.
By (6) the space \(N_I\) is the sum of all \(R_a A^\sigma_{s_a,j}\) for which column interval \(I\) is allowed, including both signs from its own interval.
Some \(N_I\ne0\).
Otherwise all ordinary \(R_a=0\) by the generically invertible first ordinary noise.
On an observed class the drift forces every row to be \(f b A_{o,0}^{-1}\) and its first positive noise image must be zero.
The generic row \(b A_{o,0}^{-1} A^+_{o,1}\) is nonzero, as is seen by taking the drift to be identity and choosing one nonzero entry in a suitable noise row.
Thus every \(R_a=0\) and (5) would be at least \(\gamma\eta h_k\), contrary to the trial.

<a id="duality"></a>
## Taking duals and testing arbitrary plane distributions

Set
\[
 \widetilde Q_a:=N_{I_a}q_{s_a}+R_a A_{s_a,0},\quad
 S'_a:=S_{s_a}\cap\widetilde Q_a,\quad
 V_I:=N_I^*,\quad V_a:=\widetilde Q_a^*,\quad H_a:=R_a^*,\quad L_a:=(S'_a)^* .
\]
By (7), \(\widetilde Q_a=N_{I_a}q_{s_a}+S'_a\) and \(Q_a=\widetilde Q_a+S_{s_a}\).
Use restrictions to the ordinary rows and to \(S'_a\) for \(\pi_a,T_a\).
Both \(D_a\) and \(T_a\) are injective on \(\ker\pi_a\), where \(D_a\) is dual to drift multiplication \(R_a\to\widetilde Q_a\).
Indeed the ordinary rows together with either set of additional rows span \(\widetilde Q_a\).
Use the duals of \(R_a\to N_J,\ w\mapsto w A^\sigma_{s_a,j}\) for the noise maps.

For a marked distribution \(\nu\) as in (2) replace each \(Q_a\) at \(z=(t,a,P)\) by
\[
              Q'(z):=S_{s_a}+\operatorname{ann}_{\widetilde Q_a}P .
\]
The codimension in \(Q_a\) is \(\dim P\) because \(P\subseteq\ker T_a\) annihilates \(S'_a\).
Moreover \(Q'(z)\cap\widetilde Q_a=\operatorname{ann}_{\widetilde Q_a}P\).
Keep the rows of \(R_a\) satisfying (4) for these smaller spaces.
The drift condition on a row means annihilation of \(D_aP\).
The noise condition at another point means annihilation of \(B^{\sigma(t,u)}_{a,j,I_{a'}}\pi_{a'}P'\), since the noise row enters the other space along the ordinary rows via \(q_{s_{a'}}\).
Taking the essential span gives precisely a loss of \(\dim\mathcal G(z)\) on \(R_a\).
These choices are measurable by the integral description of essential spans.
The change of (5) is therefore \(\int(\dim\mathcal G-(1+\lambda)\dim P)\,d\nu\).
Minimality proves (2).

<a id="transfer"></a>
## Passing to numerical matrices

Evaluate the rows of \(N_I,\widetilde Q_a,R_a\) on the corresponding vectors and evaluate the multiplier in \(fb\in S'_a\) to define \(u_a(1)\).
This gives (3) on the dense set where all basis evaluations are regular and some entry of some \(N_I\) is nonzero.
The multiplier is unique as a polynomial since the generic row is nonzero.
As in [specialization of the finite systems](Yin_C_F0693_v2.md#specialization), normalize together and pass to a subsequential limit at any desired tuple.
The identities persist, including at the numerical compatibility relations.

Consider any normalized solution of (3).
At each class the images of \(\ker Y_a\) by the drift and by all \(A^\sigma_{s_a,j}q_{s_a}\) are contained in \(\ker Z_a\).
This uses the two signs for its own interval in (3).
Amplifying by either substitution gives
\[
                        \operatorname{rank}Z_a\le\operatorname{rank}Y_a. \tag{8}
\]
If all \(u_a=0\), use \(P=\operatorname{ran}Y_a\) throughout.
Each image in (2) is contained in \(\operatorname{ran}Z_a\).
Together with (8) this would force every \(Y_a\) and then every \(Z_a\) to vanish, contradicting normalization.

Use \(P=\operatorname{ran}Y_I\) on ordinary classes and \(P=0\) on observed classes.
Again all images lie in \(\operatorname{ran}Z_a\).
The observed gain is at most \(L\) per unit mass, so (2) implies
\[
 \sum_I\mu_p(I)
   \big(\operatorname{rank}Y_I-\operatorname{rank}Z_{(I,p)}\big)
        \le L\gamma m([0,1]).                                          \tag{9}
\]
To use this estimate one needs equality of ranks on an interval where the observation transfer is nonzero.
This can be localized as follows.
Let \(\mathcal J\) be the intervals with \(u_{(I,o)}\ne0\).
Use \(P=0\) only on these observed classes, and \(P=\operatorname{ran}Y_a\) on every other class.
The observation constraint holds and (8) gives the same inequality with the right side replaced by \(L\gamma\sum_{I\in\mathcal J}m(I)\).
On the left every summand is nonnegative.
Since \(\mu_p(I)\ge(1-\gamma)m(I)\) and \(1-\gamma>L\gamma\), some \(I\in\mathcal J\) has equality of ranks.

Fix this \(I\) and write \(K:=\ker Y_I\), \(a:=(I,p)\), \(c:=(I,o)\).
For each sign the substitution \(M_p^\sigma\) maps the amplification of \(K\) onto the amplification of \(\ker Z_a\) by inclusion and equality of dimensions.
Consequently every \(H\in\mathcal H\) preserves \(K\).
Apply \((M_o^\sigma)^{-1}\) to \(A^\sigma_{o,j}x\) in one auxiliary coordinate for any \(x\in K\), writing the result in coordinates \(y_d\).
Then \(q_o y_d\in K\), because the numerical compatibility gives
\[
  (q'\otimes I)M_o^\sigma=M_p^\sigma(q_o\otimes I),\qquad
  q_o F^\sigma_{o,de}A^\sigma_{o,j}=F^\sigma_{p,de}A^\sigma_{p,j}.
\]
Thus (3) gives \(Z_c A^\sigma_{o,h}q_o y_d=0\) for each noise, and also \(Z_c A^\sigma_{o,j}x=0\).
Applying \(Z_c\) to the substitution equation now gives \(Z_c A_{o,0}y_d=0\).
It follows that \(Y_c y_d\in\ker D_c\cap\ker\pi_c=0\).
Since \(u_c\ne0\), the observation identity gives \(b y_d=0\).
This verifies annihilation of \(K\) by every first row in (1), and the subsequent factors preserve \(K\).
The span in (1) forces \(K=0\), exactly as in the [extra scalar calculation](Yin_C_F0704_v1.md#specialization).

In particular \(Z_a\) is injective.
For any other interval \(J\), the edge identities with output class \(a\) imply that \(\ker Y_J\) is killed by the ordinary noise stack of the corresponding sign.
That stack is injective.
Thus every \(Y_J\) is injective, including intervals with no observations.
In the first convention \(\pi_c Y_c=Y_{I_c}\) gives injectivity for every observed copy as well.

For the extra scalar convention no nonzero vector in \(\ker q_o\) can be lost when \(u_c\ne0\).
When \(u_c=0\), the same restriction identity still recovers \(q_o\) with a bounded left inverse of \(Y_{I_c}\).
The missing last coordinate is observed directly.
In fact one can always use the augmented transfer \(x\mapsto (Y_c x,bx)\) at every observed site, with an extra input coordinate passed through the observation and zero in all equation maps.
This leaves the admissible test planes and (2) unchanged and gives injectivity on the full \(E_o\).
The asserted bounds follow by compactness of normalized solutions since the equations are closed over each compact numerical family.
The argument uses the stated substitutions and spanning at each limit point, without requiring bounded substitution sizes across the family.

<a id="uniform"></a>
## Uniformity over the distribution of observations

There are finitely many ordered patterns of active classes and dimensions of \(Q_a,R_a\) by the degree and interval bounds.
For each realized pattern fix one minimizing step construction exhibiting it.
At other endpoints with the same pattern of a minimum, reuse its row spaces.
All inclusions (4) hold since they use only the order and both signs within an interval.
The cost equals the old minimum at the new endpoints since it depends only on the indicated dimensions and masses.
The arguments for (2) and (3) therefore apply unchanged.
In particular the bounds on the numerical transfers are uniform over this finite list.

Here is a useful consequence for covariance tests.
Fix \(r>0\).
For a plane \(P\) write \(\Pi_P\) for its orthogonal projection.
For \(z,z'\) as in (2) set \(C_j(t,a,z'):=B^{\sigma(t,u)}_{a,j,I_{a'}}\pi_{a'}\) and
\[
  C_\nu(z):=D_a\Pi_P D_a^*
      +\int\sum_{j=1}^g C_j(t,a,z')\Pi_{P'} C_j(t,a,z')^*\,d\nu(z').
\]
Its rank is \(\dim\mathcal G(z)\), by taking the orthogonal complement of the kernel of this positive matrix.
There are \(\epsilon,\omega>0\) independent of the selected minimum such that
\[
  \int\Big(\#\{\text{eigenvalues of }C_\nu(z)\ge\epsilon\}-\dim P\Big)\,d\nu(z)
              \ \ge\ \lambda r/2                                      \tag{10}
\]
whenever \(\int\dim P\,d\nu\ge r\) and \(\int\|T_a\Pi_P\|^2\,d\nu\le\omega\).

Indeed pass in a putative countersequence with both thresholds tending to zero to a fixed system from the finite list and convergent endpoints.
Take weak limits of \(m\) and the marked measures, using compactness on the finite disjoint union of position and projection spaces.
The limiting position marginals are atomless by domination by \(dt\).
The ordinary marginal on each limiting interval is still at least \((1-\gamma)dt\).
Labels of zero limiting mass can be omitted.

The surviving row spaces minimize (5) at the limit.
They are admissible and their cost is the limit of their costs.
Conversely take a step minimum at the limiting measure.
Keep its endpoints fixed and put \(Q_o=N_I q_o+S_o,\ R_o=0\) on any intervals where its observed class was absent.
All its ordinary classes have full support within their intervals.
Consequently its noise inclusions into every ordinary interval already hold for all signs allowed there, which also suffices for the additional observed rows.
The same competitor is admissible along the sequence and its costs converge to the limiting minimum.
This proves the assertion, including when a surviving observed measure no longer reaches its former endpoints.
The annihilator argument for (2) only uses the surviving inclusions and minimality.
It uses the original spaces and maps even on intervals where some output classes disappear.

The covariance integral converges uniformly in position for each surviving output class.
For each input label and sign this is convergence of integrals of a bounded continuous matrix function of the input projection on a variable initial or final interval.
Use a finite grid of endpoints, weak convergence there and the small mass between consecutive grid points.
Thus each positive eigenvalue of the limiting covariance contributes to the lower limit of the integrated counts.
For instance one can minorize the count by the trace of a continuous cutoff zero below \(\delta\), one above \(2\delta\), and linear between them, then send \(\delta\) to zero.
Within a fixed output class the limiting covariance is continuous in position and projection, with the position dependence given by the same integrals.
The dimension integral converges by continuity of projection trace and the limiting observation constraint holds almost everywhere.
Applying (2) gives a limiting gain at least \(\lambda r\), proving (10).

<a id="recovery"></a>
## Discrete sites and the remaining inverse estimate

For an observation set \(J_n\subseteq[n]\) of size at least \(\eta n\), one can take \(m\) to be Lebesgue measure restricted to the union of cells \(((i-1)/n,i/n]\) for \(i\in J_n\).
Select the observed label at the \(k\)-th available site exactly when \(\lfloor\gamma k\rfloor>\lfloor\gamma(k-1)\rfloor\).
Use the interval containing the site \(i/n\), with intervals closed on the right, and choose ordinary labels if the observed class is absent.
The position and class marginals differ from the required masses on any subinterval by \(O(1/n)\) per class.
Indeed rounding prefixes changes counts by at most one, and at most two cells meet the endpoints of an interval without lying entirely inside.
The comparison still tends to zero if \(o(n)\) sites are omitted.
Thus the compactness proof of (10) gives the same estimate eventually for empirical plane measures at these sites, with the self term omitted in the noise integral.
A contradiction sequence with both thresholds tending to zero has the same limiting measures and the self term costs only \(O(1/n)\) in norm.

For the discrete application take the density for \(m\) from \(J\).
Use the selected observed label for the indicated fraction and the ordinary label at the remaining sites.
At an originally observed site now given the ordinary label, use \(q_o x_i\) as input and \(q' f_i\) as output.
The compatibility assumptions give the ordinary equation there and keep all the outgoing noise terms unchanged.
Keep also all the original scalar observations for the final recovery.
The choices of interval partitions for the finite systems can depend on the sets of sites.
Only the resulting labels, interval order and fixed finite matrices enter the array estimate.
There are at most \(e^{O(n)}\) such specifications.

Write \(a_i\) for the resulting auxiliary class at each site.
On \(\bigoplus_{i\in O}V_{a_i}\) consider the linear map with equations and observations
\[
  \mathcal A y=
   \left(\left(D_{a_i}y_i+\sum_{j>0,\,l\in O,\ l\ne i}X_{j,il}
                      B^{[i,l]}_{a_i,j,I_{a_l}}\pi_{a_l}y_l\right)_{i\in O},
                            (T_{a_i} y_i)_{i\in O}\right),            \tag{11}
\]
where the noise sum uses \(1\le j\le g\).
We prove a common inverse outside a small fraction for the full input of (11).
This is needed even on vectors that are not images under a numerical transfer.
We do not assume a uniform lower bound for either stack at a single input position near an interval endpoint.

<a id="source"></a>
## Adding a source in one output class

Use \(p_n=\sum_{i\in O}\dim V_{a_i}\).
For any fixed \(\delta>0\) take a class \(a\), a subset \(I\) of its sites with \(|I|\ge\delta n\), and a unit vector \(u\in H_a\).
Adjoin a scalar input \(s_i\) at each site of \(I\), adding \(u s_i\) to its equation and nothing to the observation.
Call the enlarged map \(\mathcal A_u\).
For some \(c_*,\gamma_*>0\) independent of these specifications, almost surely eventually
\[
       \#\{s(\mathcal A_u)>c_*\}\ \ge\ p_n+\gamma_* n                \tag{12}
\]
simultaneously for all the indicated discrete systems, source sets and unit \(u\).
Here singular values are counted with multiplicity.
There are no translation parameters in this rank assertion.

We first verify the plane margin for [the augmented rank argument](Yin_C_F0726_v1.md#transfer).
Take \(k\) consecutive nearly equal intervals of sites in the original order, further splitting each by the class \(a_i\) and membership in \(I\).
A cell \(t\) has an input space \(V_t'\) equal to the old one with the possible extra coordinate.
Use as drift \(D'_i\) the drift including source and observation, with the noise maps \(B_{ij,t}'\) from (11) extended by zero on the scalar source and into the observation.
In this notation \(t\) ranges over cells outside the interval of \(i\), where the order is fixed.
For arbitrary cell projections \(\Pi_t\) use the row covariances
\[
 C_i=D'_i\Pi_{t(i)}(D'_i)^*
       +\sum_{j,t\text{ outside the interval of }i}
              \frac{|O_t|}{n}B_{ij,t}'\Pi_t(B_{ij,t}')^* .             \tag{13}
\]
Here \(O_t\) is the corresponding set of sites.
There exist \(\lambda_*,\gamma_*>0\) such that for every sufficiently large fixed \(k\), for all large \(n\),
\[
         \sum_i\#\{\text{eigenvalues of }C_i\ge\lambda_*\}
             \ge\sum_t |O_t|\operatorname{rank}\Pi_t-|I|+8\gamma_* n .
                                                                         \tag{14}
\]
Use \(2\gamma_*<\delta\).

Argue by contradiction with \(k,n\) tending to infinity and both thresholds tending to zero.
Use the same weak limits as in the proof of (10) above, now keeping the additional indicator \(\iota\) of \(I\) and a plane \(P'\) in the possibly enlarged input.
Take a fixed source class along a subsequence and let the unit \(u\) converge.
The limiting mass with \(\iota=1\) is at least \(\delta\).
The limiting rank sum divided by \(n\) has lower bound the integral of the dimension of the limiting covariance range \(\mathcal W\), by the same convergence with open thresholds.
The interval omitted from the noise sum in (13) costs \(O(1/k+1/n)\).
At a point this range is the span of the enlarged local drift image and the images from the other planes for almost every point on either side in their respective orders.
This follows by testing the kernel of the integrated positive matrices.

For each enlarged plane write \(E^0=P'\cap V_a\), where here \(a\) denotes its local class, and \(E^1=E^0\cap\ker T_a\).
The projection of \(\mathcal W\) onto the observation component contains \(T_a E^0\).
Its intersection with the equation component contains the entire image \(\mathcal G\) for the distribution of \(E^1\) in (2), by the drift and noise inclusions.
Thus
\[
  \int\dim\mathcal W
     \ \ge\ \int\dim E^0+\lambda\int\dim E^1
     \ \ge\ \int(\dim P'-\iota)+\lambda\int\dim E^1 .
\]
Condition (2) applies after forgetting the additional labels and using the image distribution of these planes.
The limit systems, including when some labels disappear, have this property by the minimum argument for (10).

Failure of (14) forces equality and \(E^1=0\) almost everywhere.
In particular, at almost every point with \(\iota=1\) the extra coordinate of \(P'\) is onto.
Moreover \(\dim\mathcal W=\dim E^0=\dim T_a E^0\) almost everywhere, so the projection onto the observation is injective on \(\mathcal W\).
All incoming noise images are zero there.
Every vector of \(P'\) has its observation in \(T_a E^0\), since the projection already contains that space with equality of dimensions.
Consequently the subspace
\[
                    E^2=\{y:(y,s)\in P'\text{ for some }s,\
                                       T_a y=0\}
\]
is nonzero almost everywhere with \(\iota=1\), taking \(s=0\) by convention off that label.
Indeed one can take \(s=1\) there and subtract an element of \(E^0\) to make the observation zero.
Then the equation component of the enlarged drift is zero by injectivity, so \(D_a y=-u\ne0\).
All incoming noise images from \(E^2\) vanish almost everywhere as well.
Hence the distribution of \(E^2\) has \(\dim\mathcal G\le\dim E^2\) almost everywhere, contradicting (2).
The intersections and projections of planes used in this argument are measurable by finite rank strata.
This proves (14).

To pass to (12) we give the precise changes to the cited augmented rank proof.
Append \(m=|I|-\lfloor2\gamma_* n\rfloor\) independent Gaussian rows of variance \(1/n\) on the enlarged domain.
If (12) fails, the singular space at most \(c_*\) intersects their kernel in dimension at least \(\gamma_* n/2\) eventually.
The spherical fourth moment argument there supplies a unit vector of small residual with norm at least \(1/2\) off a prescribed small fraction of sites, and site norms there at most \(M/\sqrt n\) for a fixed sufficiently large \(M\).
The norm bound is on the entire vector before rescaling by its retained norm.
This permits a fixed fine net of the unit vectors \(u\).

For the [plane sampling](Yin_C_F0717_v1.md#planes) use one input copy per cell in the gap argument.
Each of the finitely many old labels can create only two cells inside each of the \(k\) intervals.
The nonzero planes have occupied mass at least \(1/(2M^2)\), adjusting \(M\) after rescaling, and with \(\mu=n^{-1}\sum_t |O_t|\operatorname{rank}\Pi_t\), adjoining \(\mu I_m\) to the covariance gives the required margin by (14).
Choose the initial discarded fraction sufficiently small in terms of \(\gamma_*\) before \(M\), then the interval count sufficiently large depending on \(M\).
This order is possible because (14) does not depend on the input cap.

Use [the projected old operator](Yin_C_F0717_v1.md#old) with the cell-dependent maps in (13).
Each map applying a noise at the receiving site after the scalar matrix is still block diagonal for a fixed transmitting cell, with the input dimension of that cell.
For the bound on the full old operator include the large left singular output spaces from the two scalar triangles restricted to columns of each input **class**, followed by each of the corresponding block diagonal output maps.
This is a fixed multiple of the previous rank allowance.
For the off-interval terms keep the separate cell truncations exactly as there.
The within-interval squared Hilbert–Schmidt cost stays \(O(n/k)\), since the number of scalar letters is fixed and the maps have bounded norm.
For the terms from the old Gaussian columns the cost is bounded by \(C\operatorname{Tr}(\mathcal P\pi_{\rm Gauss})\), with \(\mathcal P\) the old projection, as in the augmented rank proof.
Thus the projected trace of the noise including \(\mu I_m\) on these added rows is at least a fixed positive multiple of \(n\).

The [fresh rows and replacement by a net](Yin_C_F0717_v1.md#cross) have the original covariance lower estimate with \(B'_{ij,t}\) in each cell.
For the replacement error use the scalar clipped bounds first on each input class, prior to applying any receiving maps.
The new Gaussian columns are independent of these fresh rows with the same covariance calculation as in the augmented proof.
Use the Gaussian matrix with the maximum required dimensions for all discrete choices or impose the Gaussian norm bound for each fixed test with an arbitrarily large fixed exponential rate by enlarging its constant.
The latter follows by the same fixed sphere nets on the two sides.
All the exceptional probabilities are summable here.
Indeed the scalar clipping and singular counts have exponentially small failure, the Gaussian norm bounds can absorb the choices of sets, and the final small projected norm probability has arbitrary fixed exponential rate by making \(c_*\) small enough.
This applies before coupling and counting all allowed exceptional row sets, just as in the fresh row proof.
All choices of classes and sources cost only a fixed exponential besides the nets already counted.
No high probability bound on the smallest singular value of the unaugmented map is assumed.

<a id="visible"></a>
## Large inputs give a rectangle on one side

Consider \(y\) on the full auxiliary domain of (11) with at least \(\xi_0 n\) site norms at least one, for any fixed \(\xi_0>0\).
Suppose \(\|(T_{a_i}y_i)_i\|\le e^{-80h}\) with \(h=(\log n)^{3/2}\).
There exist two sets of sites \(I,U_*\) of size at least \(\delta n\) each for some fixed \(\delta>0\), each in one class, with \(I<U_*\) or \(U_*<I\), and for all \(l\in U_*\)
\[
                 \max_j\|B^{[I,l]}_{a,j,I_{a_l}}\pi_{a_l}y_l\|
                                                 \ge\delta ,          \tag{15}
\]
where \(a\) is the class on \(I\) and \([I,l]\) is the common direction.

Otherwise pass to the empirical limits used in (10), marking every such large input by its unit direction and using the zero plane at all other sites.
The limiting rank-one planes are in the observation kernel and have total mass at least \(\xi_0\).
By (2) a positive product measure of ordered point pairs has nonzero noise image, since the drift alone has image dimension at most the plane dimension.
Fix two class labels, one noise and one direction giving positive measure.
There is a rational cut separating the two positions and a fixed positive lower bound on that image norm on a set of positive product measure, by a countable union.
The image map for these labels and direction does not depend on either position.
With a smaller strict threshold the two sides of the cut therefore provide the sets claimed above by weak convergence and the atomless position marginal.
This contradicts failure at every fixed \(\delta\).
In particular no uniform visibility from an individual endpoint site is required.

<a id="inverse"></a>
## Interpolation and the common inverse

Use any prescribed auxiliary equation translation space \(\mathcal E_*\) of dimension \(o(n)\) with the exposure stated in the question.
We show that eventually almost surely for every such test
\[
  \#\{i:\|y_i\|\ge1\}\ge\xi_0 n
       \quad\Longrightarrow\quad
       \operatorname{dist}(\mathcal A y,\mathcal E_*\oplus0)> e^{-80h}.
                                                                         \tag{16}
\]
Suppose otherwise.
Take \(I,U_*\) from (15).
For sufficiently small fixed \(\lambda_0>0\) select \(U\subset U_*\) of size at most \(\lambda_0 n\) with the [two counts for interpolation](Yin_C_F0726_v1.md#interpolation).
Indeed take as lists on the columns \(a_{jl}=B^{[I,l]}_{a,j,I_{a_l}}\pi_{a_l}y_l\).
The seminorm in that selection can be the norm divided by \(\delta\), and the selected direction in the span can be normalized to an actual unit vector \(u\), decreasing the fixed directional constant if needed.
The span \(W\) has dimension \(r\ge1\).
Both counts have some positive fixed fraction, chosen after the size bound on the columns.
All choices of sets can be enumerated.

For fixed sets expose all records outside the rectangle of unordered pairs from \(I\) to \(U\).
Keep the old equations and observations at the sites of \(O\setminus U\).
At sites in \(I\) use the fresh vector \(z_i=\sum_{l\in U,j}X_{j,il}a_{jl}\), in coordinates isomorphic on \(W\), with a shared lift matrix.
At other retained sites include the actual columns from \(U\) as old linear coefficients acting on the free inputs there.
Count all \(p_n\) original input variables and the \(o(n)\) translation parameters.
Every entry in the translation lists is known upon this exposure because the initially deleted sites are disjoint from the rectangle.
No choice made using the input or the membership of a passing sample is conditioned upon in the fresh experiment.

In the old system on \(O\setminus U\) with scalar corrections \(t_i u\) at \(i\in I\), the rank count (12) loses at most \(C|U|\) large singular values by row and column restriction.
Indeed all rows at \(U\) and their input columns can be deleted, leaving exactly those old coefficients and the correction map.
Take \(\lambda_0\) sufficiently small relative to \(\gamma_*\).
Then more than the entire number of old parameters plus \(\gamma_* n/2\) independent equations can be corrected exactly by perturbing the old inputs and adding \(t_i u\) with \(|t_i|\le e^{-40h}\).
Use the coordinate minor of a left singular frame as in the correction step of the interpolation proof, since the residual norm is at most \(e^{-80h}\).
The selected equations remain independent on the combined old and fresh variables because the allowed scalar perturbation is in their fresh span.
No observation correction is needed beyond the changes of the old inputs.

The resulting pivot formulas for the corrected fresh vectors are affine in at most \(r|I|-\gamma_*n/2\) remaining variables.
Any remaining fresh coordinates can be counted among these parameters.
The lift has a bounded number of entries and the pivot denominators have degree \(O(n)\) in them.
The choices of rows and pivots have fixed exponential cost.
Thus the cited interpolation estimate has arbitrary fixed exponential rate before the union, with \(\lambda_0\) small enough after fixing the interpolation degree.
The source margin is known before this last choice.
As in that argument the full rank test on the original samples only supplies witnesses to this relaxed problem.
The probabilities are summable after the union, proving (16).

Choose \(\xi_0=\xi/8\) in (16).
On projecting the output of (11) off \(\mathcal E_*\oplus0\), [the common inverse argument](Yin_C_F0700_v1.md#inverse) recovers \(y\) outside \(\xi n\) sites with norm at most \(n^{5/2} e^{80h}\).
In detail use the pseudoinverse together with an arbitrarily large multiple of the kernel projection and test its site rows with standard Gaussian input.
If at least \(\xi n\) block rows have Hilbert–Schmidt norm above \(n^2 e^{80h}\), with probability at least \(5\xi/32\) at least \(\xi n/8\) sites reach half that value by the second and fourth moment argument there.
Homogeneity and (16) then force projected squared output norm above \(n^4/4\), contradicting its mean bound \(O(n)\).
Taking the kernel multiplier sufficiently large leaves no undetected kernel on the recovered sites.
The pseudoinverse restricted to those rows gives the asserted operator.

<a id="return"></a>
## Returning to the numerical inputs

Use for \(\mathcal E_*\) the sum of the images of \(\mathcal E\) under all the classwise output matrix units, including the possible change to an ordinary label on part of \(J\).
This space has dimension \(o(n)\) and is specified before the internal pairs.
Indeed the class count and all dimensions are fixed.
Use all the corresponding matrix units also on \(Z\), now including the observation slots.
For each tuple, by (3) the transferred inputs \(Y_{a_i}x_i\), with the input restriction when changing a label, solve exactly (11) with the transferred outputs.
Apply the common inverse to these outputs.
The contribution from \(Z\) lies in the sum of images of the indicated unit maps through this inverse, a common space of dimension \(O(\dim Z)\).
To pass back apply the restrictions \(\pi_a\) and the bounded left inverses of \(Y_I\) from the specialization argument.
Again take every classwise matrix unit on the common error space to cover all these left inverses.
The extra scalar if present is read from the original observations, with the corresponding component of \(Z\) included as well.
All other errors cost at most a fixed multiple of \(n^{5/2}e^{80h}\) in norm, by the uniform numerical bounds on the compact family.
This proves (R) with the required order of the choices.

## Current assessment

[Selected decision](#decision-ordered-family-reviewed)

## Assessment history

### Decision ordered-family-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:59 |
| status | open |
| reason | The proposed common recovery uses a finite transfer and a rank gain after adjoining a scalar source to deal with large auxiliary inputs. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform inverse](#statement) | Recover a compact family in either of the [two numerical conventions](#inputs) with one exceptional set and a common space for postselected errors. |
| argument | [Integrated dimension inequality](#gain) | Specify the transfer identities and the weighted rank condition. |
| argument | [Minimum](#minimum) | Construct finitely many ordered systems by minimizing over marked distributions of rows. |
| argument | [Duals](#duality) | Use the annihilator competitor for arbitrary input plane distributions. |
| argument | [Numerical transfer](#transfer) | Prove injectivity on every interval and bound simultaneous transfers by compactness. |
| argument | [Limits](#uniform) | Retain the gain when class masses and interval endpoints change. |
| argument | [Discrete model](#recovery) | Assign the observed labels and write the fixed array operator. |
| argument | [Source rank](#source) | Prove the augmented estimate using the integrated gain at equality. |
| argument | [Transmitting sites](#visible) | Select two ordered sets with a nonzero common noise action. |
| argument | [Interpolation](#inverse) | Correct the old equations and obtain a common linear inverse on the remaining sites. |
| argument | [Return to numerical systems](#return) | Include the images of additional errors under all classwise linear maps. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular comparison problem. |
| dependency | [independent real symmetric zero-diagonal arrays \(X_j\)](Yin_C_F0717_v1.md#statement) | Keep independent real upper entries, full records and the ordinary normalization. |
| dependency | [joint minimum](Yin_C_F0693_v2.md#boundary) | Use the polynomial row minimum method. |
| dependency | [several classes construction](Yin_C_F0699_v1.md#minimum) | Allow more than one class in the transfer. |
| dependency | [extra scalar variant](Yin_C_F0704_v1.md#minimum) | Keep a directly observed scalar separate from the ordinary input. |
| dependency | [specialization of the finite systems](Yin_C_F0693_v2.md#specialization) | Pass from generic evaluations to normalized solutions. |
| dependency | [extra scalar calculation](Yin_C_F0704_v1.md#specialization) | Use the observed compatibility relation at an interval of rank equality. |
| dependency | [the augmented rank argument](Yin_C_F0726_v1.md#transfer) | Adjoin Gaussian rows to prove a rank count without an initial bound on the auxiliary input. |
| dependency | [plane sampling](Yin_C_F0717_v1.md#planes) | Use the small-column covariance selection on ordered cells. |
| dependency | [the projected old operator](Yin_C_F0717_v1.md#old) | Project away old inputs and compare to the noise trace. |
| dependency | [fresh rows and replacement by a net](Yin_C_F0717_v1.md#cross) | Use independent columns, Gaussian comparisons and clipped replacement estimates. |
| dependency | [two counts for interpolation](Yin_C_F0726_v1.md#interpolation) | Use the selection and correction with a single direction in the fresh span. |
| dependency | [the common inverse argument](Yin_C_F0700_v1.md#inverse) | Pass from the homogeneous test to one exceptional set and bounded inverse rows. |

### Decision ordered-family-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T10:12 |
| status | proved |
| reason | The independent review verifies the two numerical conventions, transfer and limiting plane gain, the augmented source test and the correction before interpolation. The common excluded set precedes the additional error space and numerical data. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform inverse](#statement) | Recover a compact family in either of the [two numerical conventions](#inputs) with one exceptional set and a common space for postselected errors. |
| argument | [Integrated dimension inequality](#gain) | Specify the transfer identities and the weighted rank condition. |
| argument | [Minimum](#minimum) | Construct finitely many ordered systems by minimizing over marked distributions of rows. |
| argument | [Duals](#duality) | Use the annihilator competitor for arbitrary input plane distributions. |
| argument | [Numerical transfer](#transfer) | Prove injectivity on every interval and bound simultaneous transfers by compactness. |
| argument | [Limits](#uniform) | Retain the gain when class masses and interval endpoints change. |
| argument | [Discrete model](#recovery) | Assign the observed labels and write the fixed array operator. |
| argument | [Source rank](#source) | Prove the augmented estimate using the integrated gain at equality. |
| argument | [Transmitting sites](#visible) | Select two ordered sets with a nonzero common noise action. |
| argument | [Interpolation](#inverse) | Correct the old equations and obtain a common linear inverse on the remaining sites. |
| argument | [Return to numerical systems](#return) | Include the images of additional errors under all classwise linear maps. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular comparison problem. |
| dependency | [independent real symmetric zero-diagonal arrays \(X_j\)](Yin_C_F0717_v1.md#statement) | Keep independent real upper entries, full records and the ordinary normalization. |
| dependency | [joint minimum](Yin_C_F0693_v2.md#boundary) | Use the polynomial row minimum method. |
| dependency | [several classes construction](Yin_C_F0699_v1.md#minimum) | Allow more than one class in the transfer. |
| dependency | [extra scalar variant](Yin_C_F0704_v1.md#minimum) | Keep a directly observed scalar separate from the ordinary input. |
| dependency | [specialization of the finite systems](Yin_C_F0693_v2.md#specialization) | Pass from generic evaluations to normalized solutions. |
| dependency | [extra scalar calculation](Yin_C_F0704_v1.md#specialization) | Use the observed compatibility relation at an interval of rank equality. |
| dependency | [the augmented rank argument](Yin_C_F0726_v1.md#transfer) | Adjoin Gaussian rows to prove a rank count without an initial bound on the auxiliary input. |
| dependency | [plane sampling](Yin_C_F0717_v1.md#planes) | Use the small-column covariance selection on ordered cells. |
| dependency | [the projected old operator](Yin_C_F0717_v1.md#old) | Project away old inputs and compare to the noise trace. |
| dependency | [fresh rows and replacement by a net](Yin_C_F0717_v1.md#cross) | Use independent columns, Gaussian comparisons and clipped replacement estimates. |
| dependency | [two counts for interpolation](Yin_C_F0726_v1.md#interpolation) | Use the selection and correction with a single direction in the fresh span. |
| dependency | [the common inverse argument](Yin_C_F0700_v1.md#inverse) | Pass from the homogeneous test to one exceptional set and bounded inverse rows. |
| review | [Independent review](../audits/reviews/Yin_R_F0733_v1.md#finding) | Independent review of the common inverse for compact systems on ordered sites. |
