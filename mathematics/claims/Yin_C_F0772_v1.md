---
author: Yin
---

# Readings with the last direction drawn from the entry law

<a id="statement"></a>
## The hypotheses and the column estimate

In [the singular sample problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the two full observations on the first noise power](Yin_C_F0766_v1.md#statement) for arbitrary strict flags and arbitrary upper laws under (L-off) and (D-trunc).
Keep its bases, regular compact regions on the sheets of the level field, the two solution lists \(x_l,y_l\), their linear rows \(\rho,\upsilon\), the observation (7) of error \(\theta>0\), \(h=(\log n)^3\), and the admissible forces, masks, phase lists \(p_r\) and prediction spaces.
Write \(s_l(C)=\rho C x_l,\ y'_l(H)=\upsilon H y_l\).
Use the original Hermitian letters \(W_j\), \(Z_j=\sigma_j W_j^{\mathsf T}\), and the fixed pencils \(A(W),B(Z)\) with \(B_j=\sigma_j A_j^{\mathsf T}\), including \(B_0=A_0^{\mathsf T}\).

For a strict upper law \(\mu\) on the matrix scale let \(\Delta=V-U\) for independent \(U,V\) with law \(\mu\).
Use the probability on directions obtained by weighting by
\[
           |\Delta|^2 {\bf1}_{1/n\le|\Delta|\le 2\gamma_n}
\]
and dividing by its expectation, then taking the law of \(q=\sigma_j\bar\Delta/\Delta\).
Use the conjugate on the reversed pair.
Write \(\pi_{il,j}\) for the resulting measure in row \(i\), column \(l\), in letter \(j\).
Use \(\gamma_n\downarrow0,\ \gamma_n\ge n^{-1/4}\) sufficiently slowly for the denominators to be \((2+o(1))/n\) and the upper tail second moments above \(\gamma_n\) to be \(o(1/n)\), uniformly off \(o(n^2)\) positions.
This follows from the [weighted difference calculation](Yin_C_F0762_v1.md#separation).
Use arbitrary unit point masses at excluded positions and at equality.

Use the same [deterministic signs and site gauges](Yin_C_F0756_v1.md#gauges) applied to the unsigned medians in that calculation, then the [joint fit on the actual strict upper data](Yin_C_F0762_v1.md#fit), with the [fixed positive rank allowances](#allowance) below.
In particular for any desired small positive \(\epsilon\) the rank cost in the conclusion of the fit can be kept below \(\epsilon n\), with a correspondingly smaller positive input rank fraction.
Use \(\epsilon\) sufficiently small for the required reading tolerances.
Alternatively, if for given deterministic signs and unit lists \(h_j\) the identity
\[
      \sigma_j\overline{W_{j,il}}=h_j(i)\bar h_j(l) W_{j,il}            \tag{1}
\]
holds almost surely off \(o(n^2)\) ordered strict pairs, one can take these signs and unit lists from the start.
In either case put \(H_j=\operatorname{diag}h_j\).
Use the conditional subsequences for the diagonal, with small retained values \(w_{j,i}\) and initial reassignment of \(o(n)\) sites as in [the actual diagonal reduction](Yin_C_F0722_v1.md#diagonal).
The rank comparison uses the fitted diagonals \(C_j\) in addition to these values.
Let \(c_j(i)=w_{j,i}+(C_j)_{ii}\) and \(P\) be the bounded coefficient matrix of the fit.
Use the [paired maps (1)](Yin_C_F0767_v1.md#statement)
\[
 \begin{split}
 N_0(i)&=\left(A_0+\sum c_j(i)A_j, B_0+\sum\sigma_j c_j(i)B_j\right),\\
 N_{j,ik}&=(A_j,h_j(i)\bar h_j(k) B_j),\\
 \Gamma_{b,ik}&=\left(0,\sum_j P_{bj}\bar h_j(k)B_j\right)
 \end{split}
\]
and the inverse blocks \(F_{i,ab}\) of the simultaneous local substitution with the shift at \(i\).
A crossing is an \(N_{j,ik}\) or \(\Gamma_{b,ik}\), including at equal indices.
Use target site first in every path.
In a path with a crossing we can distinguish the starting, intermediate and ending site occurrences even if some are specialized to the same site.

Fix any bound for the length of a terminal path \(T_{ri}\) from output at \(i\) to input at \(r\), containing a crossing.
Keep its word, root and intermediate sites fixed and allow its final site \(i\) to vary over all sites.
Use \(T^\pm_{ri}\) for its components.
Fix a sufficiently small positive \(\delta\) and any sufficiently small positive bound \(\zeta\) for the missing regular fraction.
One can choose a set \(D_0\) of regular sites independent of the upper entries and level, missing at most \(\zeta n\), and a sufficiently small fixed \(\eta>0\) for the missed fraction in the scalar observation, with the following estimate.
With probability tending to one at a prescribed regular level, simultaneously for the indicated tests, the following holds for all but \(\delta n\) input columns \(l\).
For \(r\) and all the intermediate occurrences in \(D_0\), every indicated word and each \(j>0\),
\[
 \frac1n\sum_i \pi_{il,j}
      \left\{q:\left|s_l(T^+_{ri} A_j)
                    +p_r q\, y_l'(T^-_{ri} B_j)\right|
                         >\theta e^{C h}\right\}\le\delta .            \tag{2}
\]
Here and in (3) use the following root convention.
For \(p_r\) in the list \(1,\bar h_1(r),\ldots,\bar h_g(r)\) times arbitrary common unit scalars, all \(r\in D_0\) are permitted.
For the other permitted lists omit also at most \(\delta n\) roots per retained input column.
The exceptional columns and any extra exceptional roots may depend on the solution and the observation.
The constant \(C\) is fixed at the prescribed tolerances and bounds.
Every bounded sum with a prescribed number and bound of coefficients independent of \(i,q\) satisfies the same estimate, using the corresponding smaller tolerances on the words.
All shifts, profiles and omissions independent of the upper data here can depend on the conditioned diagonal path.
The exponent bound is meant for each such regular path.
The allowable fraction in the observation can be chosen independently of the fixed menu rate and prediction dimension, as in the first-power comparison.

In case (1) we have in addition
\[
        \left|s_l(T^+_{ri} A_j)
             +p_r h_j(i)\bar h_j(l)\, y'_l(T^-_{ri}B_j)\right|
                            \le\theta e^{C h}
                           \qquad(i\in D_0) .                          \tag{3}
\]
For this assertion use a smaller tolerance in (2) if necessary.
In particular for the indicated fixed profiles of the root multiplier all site occurrences in (3) may be prescribed in the regular set.
Both conclusions keep a *last ordinary noise*.
There is no assertion at a bare terminal without that noise.

<a id="argument"></a>
<a id="kernel"></a>
## An internal experiment that also tests the weighted law

We adapt the [two-candidate construction](Yin_C_F0631_v1.md#fresh).
Put \(\kappa_n(y,v)=|v-y|^2{\bf1}_{1/n\le|v-y|\le2\gamma_n}\) and
\[
                 a(y)=\int\kappa_n(y,v)\,d\mu(v).
\]
Fix a large constant \(R\).
On good positions, uniformly for \(|y|\le R/\sqrt n\) and at large sizes,
\[
                     \frac1{2n}\le a(y)\le\frac{1+R^2}{n}.             \tag{4}
\]
Indeed the total before truncation is \(1/n+|y|^2\) by centering.
The lower cutoff loses at most \(1/n^2\).
At the upper cutoff \(|v|>\gamma_n\) and \(|v-y|\le2|v|\) for large sizes, so the loss is \(o(1/n)\).

For these \(y\) take as the kernel of the second candidate the law
\[
                     K(y,dv)=\kappa_n(y,v)\,d\mu(v)/a(y).
\]
For other \(y\) retain the rule of taking the farther of two endpoints from the weighted pair, with a measurable tie choice.
The endpoint laws are dominated by a constant times \(n\gamma_n^2\mu\) by the definition of the weight.
Thus in both cases \(K(y,\cdot)\le C_0 n\gamma_n^2\mu\) and the distance from \(y\) is at least \(1/(2n)\).
For a fixed intensity \(\Lambda\) put \(p=\Lambda/n\).
The same signed series solving
\[
                         (1-p)\nu+p\nu K=\mu
\]
gives a probability measure \(\nu\) with \((1-o(1))\mu\le\nu\le(1+o(1))\mu\).
Indeed the series is \((1-p)^{-1}\sum_{a\ge0}(-p/(1-p))^a\mu K^a\), and for each \(a\ge1\) the last application of \(K\) gives the uniform bound above.
It has mass one and the sum of absolute higher terms is at most \(O(\Lambda\gamma_n^2)\mu\).

Draw \(y,v\) from \(\nu(dy)K(y,dv)\) and as usual select the second candidate with probability \(p\).
The selected entry has its original law, and the split into several fixed intensities at the largest intensity and the independent draws at different pairs are unchanged.
All ingredients used for the [single-column direction](Yin_C_F0766_v1.md#steps) still hold.
In particular its row bases use the actual normalized differences, the intensity tests use the same Bernoulli selectors, magnitude failures are confined to the original exceptional pairs, and the actual pencil and its inverse estimates have their original law.
The construction is for the internal test only.
A list from a separate incident experiment is handled by excluding its specified site, using the original independent rectangle in every fixed test.
No simultaneous success of the two experiments is conditioned on before counting.

For any measurable set \(B\) of unit phases let \(P_{il,j}(B)\) denote the probability under this internal draw of the signed ratio in the indicated order.
Then on good positions
\[
               \pi_{il,j}(B)
                  \le C_R P_{il,j}(B)+C_1/R^2 .                       \tag{5}
\]
In fact the total weight of pairs with both endpoints above \(R/\sqrt n\) is at most \(4/(nR^2)\), by \(|v-y|^2\le2(|v|^2+|y|^2)\), independence and the second moment.
The ratio is unchanged upon swapping the endpoints.
It suffices therefore to count twice the part with the first endpoint in the small ball.
Use (4), the lower bound for \(\nu\) and the normalization \((2+o(1))/n\) to get (5).
Reversing the row and column conjugates both ratios.

<a id="forms"></a>
## Comparing the forms before moving the last noise

Use [the three site relations (9)](Yin_C_F0766_v1.md#first) at a typical column \(l\) with the internal candidates just constructed.
We detail the order of small rank and exceptional fractions below.
Denote by \(R_i,D_i\) the site maps of that comparison and write
\[
           u_i(C,E)=(R_i C)(E),\qquad v_i(Q',T)=(D_i Q')(T).
\]
Here \(C\in\mathscr J_1\) is in the first power of the individual noise ideal, \(Q'\in\mathscr Q_1\) is in its forward space and \(E,T\) belong to the full input and terminal spaces of the second orientation.
The prime on \(Q'\) here only names a variable.
We work on fixed bases, extending estimates by linearity.
The letter \(C\) in an exponent denotes a constant independent of the test, distinct from a matrix argument.
All subsequent fixed costs in a reading of error \(\theta e^{C h}\) are absorbed by increasing the constant, with no bound on \(u_i,v_i\).

For each \(j>0\) the full square rank comparison gives, off an arbitrarily small fraction of ordered pairs,
\[
         v_i(A_j C,T)=q^0_{ik,j}\,u_k(C,T B_j)+O(\theta e^{C h}),      \tag{6}
\]
where \(q^0_{ik,j}\) is the signed direction median used in the fit.
Use the [disjoint rectangle validation](Yin_C_F0671_v1.md#validation) with [the medians before signing](Yin_C_F0674_v1.md#sites).
In detail the two off-diagonal coefficients on this scalar comparison are \(v_i(A_jC,T)\) on \(W_{j,ik}\) and \(-\sigma_j u_k(C,T B_j)\) on its reflection.
The validation allows arbitrary scalar weights and tests their combination on the two ends of the same disjoint rectangle.
The coefficient maps here need only be defined on the displayed arguments.
The proof of (6) does not involve the additional distribution of the internal increments.
In case (1) use the exact ratios there on its positions in (6), since the ratio of every nonzero difference has that value.
Any remaining pair exceptions cost \(o(n^2)\).

Consequently, on the given domains, there are bilinear forms \(d_j(C,T)\) such that, except on a small fraction of sites,
\[
 \begin{split}
 v_i(A_j C,T)&=h_j(i)d_j(C,T)+O(\theta e^{C h}),\\
 u_i(C,T B_j)&=h_j(i)d_j(C,T)+O(\theta e^{C h}).
 \end{split}                                                         \tag{7}
\]
For the median choice use the deterministic comparison following (8) of the sign and gauge construction.
It applies with errors on \(o(n^2)\) pairs to give \(o(n)\) site exceptions.
In case (1), divide by \(h_j(i)\) and \(h_j(k)\), respectively, and compare good columns by a common good row.
This gives (7) for the originally given gauges.
In both cases take common exceptional sets on the fixed bases and extend the \(d_j\)'s bilinearly.
Given any small fixed site loss, take the pair and rank tolerances sufficiently small to give that loss in (7).
Indeed a failure of this implication for all decreasing tolerances at increasing sizes would give \(o(n^2)\) exceptions in the premise while violating the sublinear conclusion of the deterministic comparison.
The validation itself is used at fixed tolerances, with the input rank fraction chosen sufficiently small for the pair tolerance.

For fixed arguments put \(b_i=v_i(A_0 C,T)-u_i(C,T B_0)\) and abbreviate \(d_j=d_j(C,T)\).
Write \(W_j^\circ\) for the strict off-diagonal data, with diagonal zero, and set
\[
             F_j^{\rm diff}=\sigma_j(W_j^\circ)^{\mathsf T}H_j-H_j W_j^\circ .
\]
The full scalar equation now gives
\[
        \operatorname{diag}_i\!\left(
           b_i-\sum_j(\sigma_j-1)h_j(i) w_{j,i} d_j\right)
                    \doteq \sum_j d_j F_j^{\rm diff}.                  \tag{8}
\]
Here \(\doteq\) costs an arbitrarily small prescribed positive rank fraction and norm at most \(\theta e^{C h}\).
Indeed on the left of the original intertwining relation the \(j\)-th term on the reflected letter is \(Z_{j,ik} u_k(C,T B_j)\), and on the right it is \(W_{j,ik} v_i(A_j C,T)\).
The off-diagonal difference is precisely the indicated signed difference after (7).
At \(i=k\) one gets the extra displayed term from the diagonal.
Exceptional sites in (7) cost only their row or column ranks.
The ordinary errors multiplied by the actual off-diagonal matrices still have the stated precision by the polynomial norm bound from the second moments.
The initial exceptional diagonal sites have been charged in rank.

Use the [simultaneous diagonal comparison (2)](Yin_C_F0756_v1.md#statement) in its complex-law version cited above on (8).
That version of the rank estimate works for the prescribed signs and gauges too, since its matching and diagonal constructions start with \(H_j,\sigma_j\) already fixed.
The input to the estimate is the entire vector of coefficients and the diagonal on the left of (8).
It gives
\[
 \begin{split}
           \|P d\|&\le\theta e^{C h},\\
   b_i-\sum_j(\sigma_j-1)h_j(i)c_j(i)d_j&=O(\theta e^{C h})
 \end{split}                                                         \tag{9}
\]
off at most \(\epsilon n\) sites in the second line, taking the allowance small enough for all basis arguments.
Here \(c_j(i)\) includes \(w_{j,i}\) and the fitted value \((C_j)_{ii}\) with a plus sign.
In particular the proof has not represented an arbitrary input of \(\mathscr J_1\) by two noises or replaced that ideal by its square.

<a id="allowance"></a>
## Fixed positive rank allowances in the fit

For any sufficiently small fixed \(\epsilon>0\) one may use the rank implication (2) and decomposition (3) in the joint approximation with output rank at most \(\epsilon n\) and input rank \(\lfloor\alpha n\rfloor\) for a sufficiently small fixed \(\alpha>0\).
The conclusions here use only those two assertions, including the bounded \(Y_b\)'s or original differences and the sign groups, with \(\|C_j\|\to0\).
We do not claim a vanishing fraction of failed edges at a fixed positive rank allowance.

In [the matching test](Yin_C_F0756_v1.md#matching) first prescribe a small positive bound \(\lambda n\) in (5) there for the deterministic cost of an erasure and the remaining sum of failure probabilities.
Choose the matching fraction \(b>0\) small enough compared with \(\lambda\).
The probability of missing the threshold outside some vertex cover of size at most \(2bn\), for the fixed witness conditional on the first sample, is still exponentially small by the same independent-copy estimate.
Indeed the mean number outside each cover is at least \((\lambda-2b)n/2\), and the number of covers costs \(\exp(O(b\log(1/b))n+o(n))\).
For a matching of size \(\lceil b n\rceil\), in the fair swap test the pivot choices and bits now cost \(\exp(O(\alpha\log(1/\alpha))n+o(n))\).
Only the pivot indices and at most \(2\lfloor\alpha n\rfloor\) additional indices escape the forced choices for each passing pattern.
Take \(\alpha\) small compared with \(b\).
The polynomial pattern count and the remaining exponential saving give the claimed bound in (5) there.
The cutoff and representative construction therefore give deterministic erasures of size \(O_g(\lambda n)\) and representatives \(M_j\) with entry modulus at most \(4/\sqrt n\) and total failure probability at most \(O_g(\lambda n)\).
Their failed endpoint count is \(O_g(\lambda n)\) with probability tending to one by the exponential moment at one.

In [the coefficient construction](Yin_C_F0756_v1.md#coordinates) one needs \(\sum_j\|M_j\|_{\rm HS}^2=o(n)\) for the group with cutoffs \(t_j\le n^{-2}\).
Here is the modification for fixed \(\lambda\).
On entries not erased and passing, the squared discrepancy from the representative is at most \(n^{-4}\).
On failures split at any fixed \(\gamma>0\) in the modulus of \(F_j^{\rm diff}\).
The total expected squared discrepancy below that cutoff is at most \(O_g((\gamma^2+1/n)\lambda n)\).
Above the cutoff the part from the actual data is \(o(n)\) by (L-off), and the representative part costs at most \(O_g(\lambda)\) by the total failure bound.
Taking the limit in size then decreasing \(\gamma\) gives \(o(n)\).
Use centering on the retained positions and Jensen's inequality, with zero representatives elsewhere, to obtain the desired bound.
The group with larger cutoffs uses the original difference matrices and zero fitted diagonal as before.

All further rank charges in the construction are fixed multiples of \(\lfloor\alpha n\rfloor\), the erasure and failure costs, and any extra sublinear cutoff used to get vanishing operator norm from the last squared norm bound.
In particular the basis selection on truncated coefficient balls and its limit still give \(C_j=o(1)\), with a deterministic bound of order \(1/B_n\to0\) on the rows of \(P\) in the small cutoff groups, in the notation of that construction.
Choose \(\lambda\) sufficiently small compared with \(\epsilon\).
This gives both rank assertions, with the same polynomial factor in (2) there.
Choose the rank cost in (8) below \(\alpha\) by prescribing sufficiently small losses in the comparisons leading to (7).
The scalar phase choices, signs and physical first-power comparisons precede the use of any fitted shift or new path in (10).

<a id="move"></a>
## Movement on the given domains

At good sites for the chosen \(l\), (7) and (9) give
\[
          v_i(L^+_{ik} C,T)=u_k(C,T L^-_{ik})+O(\theta e^{C h})        \tag{10}
\]
for each forward generator.
For the ordinary noise the site ratio converts \(h_j(k)\) into \(h_j(i)\).
For a pure marker the first component is zero and the second contraction uses exactly \(\sum_j P_{bj}d_j\).
For the drift \(i=k\) the added shifts cancel the second line of (9).
All assertions on fixed bases allow any bounded arguments on the indicated domains.

For a local inverse block \(F\) this implies
\[
          u_i(F^+ Q',E)=v_i(Q',E F^-)+O(\theta e^{C h})
                         \quad(Q'\in\mathscr Q_1).
\]
Sum (10) on the substitution with its finite auxiliary indices and apply its two inverses as in [the inverse step](Yin_C_F0683_v1.md#move).
Both shifted substitutions are boundedly invertible, and their blocks have the same individual memberships by the [change of substitution](Yin_C_F0707_v1.md#paths).
In particular \(F^+\mathscr Q_1\subset\mathscr J_1\) by the left ideal property and a normalization by the original substitution.
Right multiplication by \(F^-\) takes the second input algebra into its terminal space.
The next forward coefficient reverses the domain changes.
Products of any bounded length therefore move with the stated error.

For the root \(r\), the observation part of the site comparison reads
\(s_l(C)=p_r u_r(C,I)+O(\theta e^{C h})\) on \(\mathscr J_1\).
Use \(C=T^+_{ri} A_j\) in that formula.
It is in the first noise power.
Starting from the root, move the factors one by one to obtain
\[
       s_l(T^+_{ri} A_j)
          =p_r v_i(A_j,T^-_{ri})+O(\theta e^{C h})
          =-p_r q^{\rm int}_{il,j} y'_l(T^-_{ri} B_j)
                                            +O(\theta e^{C h}).       \tag{11}
\]
The last equality is the single-noise relation of the first-power comparison in the order \(i,l\) for the internal increment.
The ordinary last letter has stayed in the unprimed argument during every preceding move.
This proves (11) when all the sites in the product are good for the indicated input column.

<a id="profiles"></a>
## Prescribing the intermediate sites

For a fixed word consider the starting root, the intermediate site occurrences between successive crossings, and the final site variable independently.
With all other variables fixed, at each of the first two kinds of occurrences multiply by a sufficiently large fixed power of the determinant of the local substitution.
The left side plus the last reading on the right in (11) now belongs as a function of that occurrence to the span of fixed bounded-degree monomials in \(h_j,\bar h_j,c_j\) and their products with the root multiplier when it is in the indicated fixed profiles.
The determinant and its reciprocal are uniformly bounded on the regular sets.
The dependence on the unknown linear rows and the solution is in the coefficients of this span, so the extension by a maximum-volume basis needs no bound on those coefficients.

Apply [the profile extension](Yin_C_F0757_v1.md#profiles) to this finite list with a sufficiently small fixed allowance \(\kappa n\), chosen so that the resulting omission is at most \(\zeta n\).
Include also the profiles of the final site with the ratio of (1) in place of \(q^{\rm int}\).
All profile dimensions are bounded before any rank tolerances are chosen.
The profiles themselves can be specified after the fit.
Extend one occurrence at a time to the resulting \(D_0\) while keeping the final \(i\) good.
Repeated sites may be specialized after this extension since we have allowed the site labels to vary independently.
In particular the root can be prescribed this way whenever its multiplier has the displayed fixed form.
For the other permitted lists keep a good root in (11).
Its exceptions are just the site exceptions already allowed at the given \(l\).
In both cases the last term with the internal ratio now gives the bound except on as small a fixed fraction of final sites as desired.

Under (1), outside \(o(n)\) further columns the internal ratio is the asserted site ratio except on a vanishing fraction of positions, including any failed magnitude cutoffs.
Thus we can apply the profile extension also in that last site, obtaining (3).
The same reasoning applies to a bounded sum of the indicated words.

<a id="weighted"></a>
## Passing from the internal draw to the weighted directions

For fixed \(l,j\) and a single word, clear the local denominator at the final occurrence of \(i\) in (11).
The tested quantity, before taking absolute values, has the form
\[
                       a_i+q b_i,
\]
where \(a,b\) lie in fixed bounded-dimensional complex spaces of scalar lists prescribed before the internal draw.
Indeed all dependence on the solution, other sites, root phase and measuring rows is in the coefficients of the expansions just used.
The bound is simultaneous for the lists in these spaces, so it remains valid at the selected coefficients even if the rows or paths are chosen after the experiment.
Clearing and undoing the determinant costs only fixed factors.
Take the fixed failures among the excluded positions out of the sum, using \(o(n)\) extra column exceptions to leave \(o(n)\) such positions per retained column.

For any fixed \(\tau>0\), with probability tending to one the following implication holds simultaneously over the lists and over thresholds \(t>0\).
If the observed number of events \(|a_i+q^{\rm int}_{il,j}b_i|>t\) is at most \(\tau n/8\), then
\[
       \sum_i P_{il,j}\{q: |a_i+q b_i|>2t\}\le \tau n                 \tag{12}
\]
on the tested positions.
In this assertion the draws are those of the one internal experiment, with no conditioning on success of any variation or selection of solutions.
They are independent in the column, including on the reflected positions.
For a proof replace a violating witness by the first in a countable dense set with observed count at threshold \(3t/2\) at most \(\tau n/8\) and sum of probabilities at that threshold above \(\tau n\).
One can normalize \(t=1\) first, and a sufficiently close approximation preserves both inequalities because the modulus of \(q\) is one.
On an independent second list of draws the number of these events exceeds \(\tau n/2\) with probability at least \(1/2\) for large \(n\), by the variance bound for the sum of independent indicators.

Given the unordered pairs of corresponding draws, swap independently at each row.
For each fixed outcome pattern on the two lists the difference in counts becomes a sum of independent variables, each either zero or a fair sign.
The probability of a difference of at least \(3\tau n/8\) is at most \(\exp(-c_\tau n)\) by the exponential moment bound for fair signs.
The number of patterns as the lists vary is polynomial in \(n\), by the [polynomial sign estimate](Yin_C_F0409_v2.md#signs) in the fixed real coordinates of the coefficients, using squared moduli.
Equality tests cost one extra common positive parameter by comparing strict signs after adding and subtracting an arbitrarily small threshold.
Thus the exponential bound survives all patterns and then all \(l,j\), proving (12).
Finitely many prescribed word bounds can be included at once.

Choose \(R\) to make the second term in (5) smaller than a fixed small part of \(\delta\), then \(\tau\) so that \(C_R\tau\) is sufficiently small.
In (11) take the fraction of excluded final sites smaller than \(\tau/8\).
Apply (12), then (5), and absorb the fixed clearings and factor two by increasing \(C\).
This gives (2).
For finitely many summed words use the union of their exceptional phase events and the triangle inequality at their indicated coefficient bounds.

For clarity, the following is the order of the choices.
Fix the desired reading and column losses, the path bounds, and the allowance for \(D_0^c\).
These give the accuracy of (12) and the profile extension allowance, which use only dimension bounds.
Take the output cost \(\epsilon\) of the fit small enough for all these site tolerances.
Prescribe its input rank fraction, then the smaller site and rank losses for (6)–(8), then the missed observation fraction in [the first-power argument](Yin_C_F0766_v1.md#steps).
The fixed prediction dimension and fixed menu rate can be covered in the interpolation after choosing the tolerances.
The rank fit uses the original off-diagonal data, the auxiliary probability estimate uses the internal law, and the deterministic profile lists use only the fitted parameters from the laws and the conditioned diagonal.
All probability estimates hold on the same realization by their marginal bounds.
In particular there is no assertion about an independent internal draw after selecting the arrays by their spectral behavior.

## Current assessment

[Selected decision](#decision-weighted-terminal-reviewed)

## Assessment history

### Decision weighted-terminal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:05 |
| status | open |
| reason | The internal increment law is chosen to test the squared-difference directions. Passage to the weighted law retains the first power and charges the omitted roots separately. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Last direction with the weighted law](#statement) | Fixed profiles or additional root exceptions, all upper laws and flags, the special case of exact ratios off a subquadratic set. |
| argument | [Conditional choice of increments](#kernel) | Preserving the actual input law and comparing the resulting angular distribution with the weighted difference. |
| argument | [Scalar forms](#forms) | Validation on the first ideal, common site profiles and fitted drift. |
| argument | [Rank allowances](#allowance) | Positive input and output fractions in the joint fit and vanishing fitted diagonals. |
| argument | [Moving one word](#move) | Domain of the inverse step and the final noise kept in the source space. |
| argument | [Root and intermediate profiles](#profiles) | Fixed determinant clearings, extension and the special case (3). |
| argument | [Weighted estimate](#weighted) | Simultaneous two-sample validation, order of tolerances and probability conventions. |
| support | [the singular sample problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the two full observations on the first noise power](Yin_C_F0766_v1.md#statement) | Physical stacks, arbitrary flags, upper laws, diagonal convention and observation. |
| dependency | [weighted difference calculation](Yin_C_F0762_v1.md#separation) | Good positions, denominator and the unsigned phase medians. |
| dependency | [deterministic signs and site gauges](Yin_C_F0756_v1.md#gauges) | Choice of deterministic gauges and extension at absolute precision. |
| dependency | [joint fit on the actual strict upper data](Yin_C_F0762_v1.md#fit) | Complex laws and the signed differences on the retained square. |
| dependency | [the actual diagonal reduction](Yin_C_F0722_v1.md#diagonal) | Conditioned diagonal path and initial erasures. |
| dependency | [paired maps (1)](Yin_C_F0767_v1.md#statement) | Generator notation and uniform substitution bounds. |
| dependency | [two-candidate construction](Yin_C_F0631_v1.md#fresh) | Independent internal increments and splitting fixed intensities. |
| dependency | [the first-power argument](Yin_C_F0766_v1.md#steps) | One candidate ratio and the order of the first power comparison. |
| dependency | [the three site relations (9)](Yin_C_F0766_v1.md#first) | The three site relations on their stated domains. |
| dependency | [disjoint rectangle validation](Yin_C_F0671_v1.md#validation) | Rank test on disjoint rectangles. |
| dependency | [the medians before signing](Yin_C_F0674_v1.md#sites) | Use of the unsigned median and actual laws. |
| dependency | [simultaneous diagonal comparison (2)](Yin_C_F0756_v1.md#statement) | The two rank conclusions and signs of the fitted diagonal. |
| dependency | [the matching test](Yin_C_F0756_v1.md#matching) | Cover, fair swaps and representative entries. |
| dependency | [the coefficient construction](Yin_C_F0756_v1.md#coordinates) | Bounded ball bases and small coefficient rows. |
| dependency | [the inverse step](Yin_C_F0683_v1.md#move) | Substitution in the two forms and order of domain operations. |
| dependency | [change of substitution](Yin_C_F0707_v1.md#paths) | Preservation of the individual domains. |
| dependency | [the profile extension](Yin_C_F0757_v1.md#profiles) | Extension from the common good sites for the bounded list. |
| dependency | [polynomial sign estimate](Yin_C_F0409_v2.md#signs) | Strict sign counts in fixed real dimension. |

### Decision weighted-terminal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:13 |
| status | proved |
| reason | The independent review verifies the kernel preserving the physical law, the fixed rank allowances and diagonal addition, the first-power movement and the simultaneous angular estimate. The pointwise assertion at every regular final site uses (1) and the stated root convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Last direction with the weighted law](#statement) | Fixed profiles or additional root exceptions, all upper laws and flags, the special case of exact ratios off a subquadratic set. |
| argument | [Conditional choice of increments](#kernel) | Preserving the actual input law and comparing the resulting angular distribution with the weighted difference. |
| argument | [Scalar forms](#forms) | Validation on the first ideal, common site profiles and fitted drift. |
| argument | [Rank allowances](#allowance) | Positive input and output fractions in the joint fit and vanishing fitted diagonals. |
| argument | [Moving one word](#move) | Domain of the inverse step and the final noise kept in the source space. |
| argument | [Root and intermediate profiles](#profiles) | Fixed determinant clearings, extension and the special case (3). |
| argument | [Weighted estimate](#weighted) | Simultaneous two-sample validation, order of tolerances and probability conventions. |
| support | [the singular sample problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the two full observations on the first noise power](Yin_C_F0766_v1.md#statement) | Physical stacks, arbitrary flags, upper laws, diagonal convention and observation. |
| dependency | [weighted difference calculation](Yin_C_F0762_v1.md#separation) | Good positions, denominator and the unsigned phase medians. |
| dependency | [deterministic signs and site gauges](Yin_C_F0756_v1.md#gauges) | Choice of deterministic gauges and extension at absolute precision. |
| dependency | [joint fit on the actual strict upper data](Yin_C_F0762_v1.md#fit) | Complex laws and the signed differences on the retained square. |
| dependency | [the actual diagonal reduction](Yin_C_F0722_v1.md#diagonal) | Conditioned diagonal path and initial erasures. |
| dependency | [paired maps (1)](Yin_C_F0767_v1.md#statement) | Generator notation and uniform substitution bounds. |
| dependency | [two-candidate construction](Yin_C_F0631_v1.md#fresh) | Independent internal increments and splitting fixed intensities. |
| dependency | [the first-power argument](Yin_C_F0766_v1.md#steps) | One candidate ratio and the order of the first power comparison. |
| dependency | [the three site relations (9)](Yin_C_F0766_v1.md#first) | The three site relations on their stated domains. |
| dependency | [disjoint rectangle validation](Yin_C_F0671_v1.md#validation) | Rank test on disjoint rectangles. |
| dependency | [the medians before signing](Yin_C_F0674_v1.md#sites) | Use of the unsigned median and actual laws. |
| dependency | [simultaneous diagonal comparison (2)](Yin_C_F0756_v1.md#statement) | The two rank conclusions and signs of the fitted diagonal. |
| dependency | [the matching test](Yin_C_F0756_v1.md#matching) | Cover, fair swaps and representative entries. |
| dependency | [the coefficient construction](Yin_C_F0756_v1.md#coordinates) | Bounded ball bases and small coefficient rows. |
| dependency | [the inverse step](Yin_C_F0683_v1.md#move) | Substitution in the two forms and order of domain operations. |
| dependency | [change of substitution](Yin_C_F0707_v1.md#paths) | Preservation of the individual domains. |
| dependency | [the profile extension](Yin_C_F0757_v1.md#profiles) | Extension from the common good sites for the bounded list. |
| dependency | [polynomial sign estimate](Yin_C_F0409_v2.md#signs) | Strict sign counts in fixed real dimension. |
| review | [Independent review](../audits/reviews/Yin_R_F0776_v1.md#finding) | Independent review of terminal readings under the squared-difference direction law. |
