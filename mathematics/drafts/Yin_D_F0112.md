---
author: Yin
---

# Finite systems of observations on ordered sites

<a id="scope"></a>
## Question and range

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [one oblique line of variation](Yin_D_F0109.md#line).
At a row site \(t\), a column site \(u>t\) uses the coefficients \(A^+_j\) and a column site \(u<t\) uses \(A^-_j\).
There is only one scalar entry per edge and color in either case.
The two signs in this note denote order, without imposing any relation between the two numerical lists.
The [triangular counterexample](../claims/Yin_C_F0714_v1.md#rectangle) explains why simply treating the two terms as separate noises can fail.

The following working argument extends the [joint minimum](../claims/Yin_C_F0693_v2.md#boundary), the [several classes construction](../claims/Yin_C_F0699_v1.md#minimum) and its [extra scalar variant](../claims/Yin_C_F0704_v1.md#minimum).
It gives a finite list of systems, an integrated dimension gain proportional to input dimension and bounded transfers on compact families.
The last section identifies a limitation in applying the [rectangular estimate](../claims/Yin_C_F0700_v1.md#statement) to arbitrary inputs of the finite systems.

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
As in [specialization of the finite systems](../claims/Yin_C_F0693_v2.md#specialization), normalize together and pass to a subsequential limit at any desired tuple.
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
The span in (1) forces \(K=0\), exactly as in the [extra scalar calculation](../claims/Yin_C_F0704_v1.md#specialization).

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

There is a uniform lower bound for the action of the noises on actual lifted inputs.
In (9) the union of intervals with injective \(Z_{(I,p)}\) has ordinary mass at least \(1-(L+1)\gamma>0\), since every \(Y_I\) is injective.
This union can be taken to have a uniform positive lower bound on the least singular values of the specified \(Z_{(I,p)}\), possibly reducing the mass by half.
Indeed a sequence violating this assertion has a subsequence with a fixed system, convergent normalized solutions and convergent masses.
The injectivity of all limiting \(Y_I\) follows using any one realization of this system, since its identities (3) are independent of endpoint locations and weights.
Apply (9) to the limiting solution with each of the masses in the sequence, and use continuity of the finitely many singular values.
The two original stacks have uniformly bounded left inverses on the compact family.
Thus (3) gives for each original column \(x\in E\) and either admissible sign, at all such ordinary output classes,
\[
               \max_j\|B^\sigma_{a,j,J}Y_J x\|\ge c\|x\| .
\]
This covers a fixed positive fraction of output sites for every input position.

For arbitrary inputs in the finite auxiliary spaces one still has joint injectivity.
The \(B^\sigma_{a,j,J}\) over all allowed output classes and signs have zero common kernel on \(V_J\) by (6).
On the observed copy one uses these maps after \(\pi_{(J,o)}\) together with \(T_{(J,o)}\).
Each allowed sign reaches positive output mass at almost every position by the splitting at support extrema.
This does not yield a uniform fraction at an endpoint.
For instance on the left of \(J\), the potentially problematic directions on \(V_J\) are the annihilator of
\[
  \sum_{I_a<J,\,j}R_a A^+_{s_a,j}+\sum_{I_a\ge J,\,j}R_a A^-_{s_a,j}
                           \ \subseteq\ N_J .
\]
If nonzero they are visible only from earlier sites inside \(J\), with output mass at most the distance to the left endpoint.
The corresponding right endpoint uses the opposite order and sign.
This calculation makes no assertion that a particular minimum has nonzero such directions.

If one proves a common ordered inverse of the form [of (5) for several classes](../claims/Yin_C_F0700_v1.md#statement), the transfers give the following recovery.
Apply the inverse to the drift and noise residuals multiplied by \(Z_a\) and observations multiplied by \(u_a\).
By (3) these are exactly the data for the lifted input, provided the free output space includes the transferred translations.
For a common free space this inclusion can be arranged by restricting the original translations to each output class and taking their images under every channel matrix unit there, at a constant factor in dimension.
For omitted columns one uses separate upper and lower parts of the scalar matrices.
On the recovered sites apply \(\pi_a\) and a bounded left inverse of \(Y_{I_a}\).
In the extra scalar convention keep the last coordinate from the given observation.
The loss in norm is at most a constant times the inverse norm, and taking all channel matrix units again permits a common span for the recovered translations.
With a vector lower bound on the entire auxiliary space at every fixed positive fraction, the [Gaussian argument for a common inverse](../claims/Yin_C_F0700_v1.md#inverse) would apply unchanged.

The missing step for this implication is a random ordered estimate on the whole auxiliary input, including a replacement for the [bound on large coordinates](../claims/Yin_C_F0700_v1.md#cap).
The noise lower bound for individual lifted inputs proved above has not been justified on sums from different numerical tuples.
The deterministic gain and bounded transfers alone therefore do not establish this common inverse or a spectral conclusion.

<a id="scalar"></a>
## Independent scalar tests after projecting the old equations

Here is a separate exploratory step toward removing the bound on large coordinates.
It applies after an estimate of the form [of (13) for the frozen projection](../claims/Yin_C_F0700_v1.md#old).
Work on a direct sum of at most \(n\) row spaces of dimension at most \(d\).
Fix an orthogonal projection \(P\) and matrices \(0\le\Phi_i\le C I\) in the individual rows with
\[
                        \sum_i\operatorname{Tr}(P_{ii}\Phi_i)\ge c n
\]
for fixed \(c,C>0\).
For \(K\) a set of rows let \(P_K\) project onto the subspace of \(\operatorname{ran}P\) vanishing on \(K\).
Then \(P-P_K\) is a projection of rank at most \(d|K|\).
Select rows independently with probability \(\delta\), obtaining \(J\).
Independence of membership of \(i\) from \(J\setminus\{i\}\) gives
\[
 \begin{split}
 \mathbb E\sum_{i\in J}
   \operatorname{Tr}\big((P-P_{J\setminus\{i\}})_{ii}\Phi_i\big)
 &=
 \delta\mathbb E\sum_i
   \operatorname{Tr}\big((P-P_{J\setminus\{i\}})_{ii}\Phi_i\big)\\
 &\le C\delta\mathbb E\operatorname{rank}(P-P_J)
 \le Cd\delta^2 n .
 \end{split}
\]
Choose \(0<\delta\le c/(2Cd)\).
Some \(J\) therefore has summed remaining trace at least \(c\delta n/2\).
At least \(c\delta n/(4Cd)\) of its rows satisfy
\(\operatorname{Tr}(A_i\Phi_i)\ge c\delta/4\), where \(A_i:=(P_{J\setminus\{i\}})_{ii}\).
For each such row take \(h_i:=P_{J\setminus\{i\}}e_{i,k}\) for a suitable coordinate unit vector on that row.
One has \(\|h_i\|\le1\), vanishing on every other row of \(J\), and
\[
                  h_i(i)^*\Phi_i h_i(i)\ge(c\delta/4)^2/(Cd^2).
\]
Indeed summing over \(k\) gives \(\operatorname{Tr}(A_i^2\Phi_i)\), at least \(\operatorname{Tr}(A_i\Phi_i)^2/\operatorname{Tr}\Phi_i\) by Cauchy–Schwarz.

For a fresh rectangular sum \(Z\) with independent rows conditional on the fixed data, freeze all its rows outside \(J\).
Each \(h_i^* Z\) now tests only row \(i\) plus a fixed translation.
If \(Z\) depends linearly on unknown fresh column vectors, the translation is also linear in those parameters.
This permits the [independent row argument](../claims/Yin_C_F0700_v1.md#cap) whenever its column count and parameter dimension requirements hold for these scalar tests.

There is no need to assume a norm bound on the matrix of the \(h_i\) jointly to handle a projected residual \(r=PZ\) with \(\|r\|\le\tau\sqrt n\).
At a fixed threshold \(b_0>0\), whenever \(|h_i^* r|>b_0\) subtract the orthogonal projection of the current residual onto the line of \(h_i\).
Each step decreases squared norm by more than \(b_0^2\).
Thus after at most \(\tau^2 n/b_0^2\) steps one obtains
\[
        \left|h_i^* Z-\sum_{k\in K}c_k h_i^*h_k\right|\le b_0
\]
on all the selected good rows, for some set \(K\) of at most this size.
Here \(h_i^*P=h_i^*\) and repeated subtractions along one line can be combined.
These are additional linear translation parameters once \(K\) has been chosen.
The projection and covariance data must still be fixed before the fresh rows are tested, or handled by a separate simultaneous estimate.
This argument alone does not control the choice of old subspaces for unbounded inputs.
