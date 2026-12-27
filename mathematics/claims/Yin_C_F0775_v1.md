---
author: Yin
---

# Restoring the terminal through a subquadratic set of exceptional pairs

<a id="statement"></a>
## The site and force comparisons

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the [first-power observations](Yin_C_F0766_v1.md#statement) for arbitrary strict flags and the original equations, with arbitrary (D-trunc) diagonal and (L-off).
Suppose there is a deterministic set \(\mathcal E\) of \(o(n^2)\) unordered pairs such that outside it, for \(i\ne l\),
\[
           (Z_j)_{il}=h_j(i)\bar h_j(l)(W_j)_{il},\qquad
              Z_j=\sigma_j W_j^{\mathsf T},
            \quad |h_j(i)|=1,\quad \sigma_j\in\{+1,-1\}.
\]
There is no bound on incident degrees.
On the exceptional pairs allow arbitrary centered upper entries with the original second moments, independence and (L-off).
All signs and site phases are deterministic and may vary with size.
At each size retain the original arrays in the two physical systems.

Use full solutions with bounded stack widths, unmasked Gaussian border lists and either bounded sparse supports or the additional independent probes of the first-power observations.
The physical probe forces have prescribed finitely many multipliers \(1,h_j,\bar h_j\) with the common mask selected below.
Use the notation of [the weighted direction estimate](Yin_C_F0772_v1.md#statement) in its case (1), including its conditional diagonal paths and fitted parameters.
Use its scalar observation with threshold \(\theta>0\), \(h=(\log n)^3\), and \(p_r=1\) or \(\bar h_j(r)\) times a fixed unit.
Here \(s_l(H)=\rho H x_l,\ y'_l(H)=\upsilon H y_l\), with channel maps repeated on the stacks.
For a paired input path \(L\) put
\[
             \phi_l(L,p_r)=s_l(L^+)+p_r y'_l(L^-) .
\]
Write \(\psi_{{\rm sp},l}(T,p_r)\) for the corresponding sum on the two sparse forces with terminal blocks \(T^\pm\) in place of \(L^\pm\).
Use the admissible predictions of the weighted estimate, including [the rational prediction extension](Yin_C_F0774_v1.md#statement).
For the sparse force conclusion use zero prediction and no additional probes.

Use regular compact regions as in those estimates, with fixed bounded lengths and coefficient bounds in path expressions.
For any prescribed small positive loss fraction \(\chi\) we give the following construction.

* There is a reference site \(o\) in a regular set \(D_0\) missing at most \(\chi n\) sites, with an auxiliary list \(\widehat F_o\) satisfying the hypotheses of [the bordered reference calculation](Yin_C_F0767_v1.md#statement).
  In particular there are corresponding paths \(L_p\), their right inverses on the noisy corner \(e\), and the active changes and finite lists there.
  The terminal, anchor and regular site choices use no additional probe draws, and the anchor and regular site set are independent of spectral level.
  The terminal entries use one common bounded degree clearing in the spectral field generators.
* There is a common ordinary set \(O\) of \(n-o(n)\) sites, in probability, chosen without probes and independently of level.
  Use \(O\) as the probe mask.
  For a sufficiently small fixed missed fraction in the scalar observation, at a prescribed regular level we have simultaneously
  \[
                 |\phi_p(P_{ro}L_p,p_r)|\le \theta e^{C h}
                \qquad(r\in D_0,\ p\in O),                            \tag{A}
  \]
  with probability tending to one.
  Here \(P_{ro}\) is any bounded input path from the anchor to \(r\).
  The matrix formula for \(L_p\) is used even at \(p\notin D_0\).
* At a prescribed regular level take available sparse sites in \(O\cap D_0\) missing at most \(\chi n+o(n)\) sites of \([n]\).
  Exclude a bounded number of conflicting partners per site for a given fixed upper bound on the size of the support.
  For a sparse support using only available sites and no conflicts,
  \[
          \left|\psi_{{\rm sp},l}(P_{ro}\mathcal T_l,p_r)\right|
                       \le\theta e^{C h}\qquad(l\text{ in the support})      \tag{B}
  \]
  for the list of [corrected terminals (15)](#force) from output \(l\) to input at the anchor.
  They are bounded paired expressions with \(e\mathcal T_l=\mathcal T_l\).
  On every active diagonal copy they span the terminal matrices with uniformly bounded coefficients.
  The availability, conflicts and the list in (B) use no additional probe draws.

The exponent constants are fixed for the indicated bounds and tolerances.
The [preparation order](#order) allows the small loss and the fixed profile and observation tolerances of (A) to precede a later fixed bound on the size of the sparse support.
For use on positive sections we specify how all the displayed data can be chosen before the remaining fair bits of [the sparse sampling](Yin_C_F0773_v2.md#statement).
The estimates themselves are on the sampled member at its original law.
We do not claim a simultaneous bound on all members of that product or a prescription of any given terminal by the changes.

<a id="argument"></a>
<a id="defect"></a>
## An equation with a small matrix on the second orientation

Work after [the diagonal and rank reductions](Yin_C_F0762_v1.md#fit), using the given signs and gauges in the rank estimate.
Reassign exceptional diagonal entries in the tests only.
Use \(W^\circ_j\) with zero diagonal and \(w_j\) the resulting small diagonal, \(C_j\) the fitted diagonal of [the joint approximation](Yin_C_F0756_v1.md#statement), \(V_j=W^\circ_j-C_j,\ c_j=w_j+C_j\), and \(H_j=\operatorname{diag}h_j\).
On the retained rows use the paired physical operator with channel drift
\[
 N_0(i)=\left(A_0+\sum c_j(i)A_j,\,
                   B_0+\sum\sigma_j c_j(i) B_j\right),
\quad N_j=(A_j,B_j),\qquad B_j=\sigma_j A_j^{\mathsf T}.
\]
Its remaining part consists of \(\mathcal V_j N_j\), where \(\mathcal V_j\) acts by \(V_j,H_jV_jH_j^{-1}\) respectively, and the term
\[
  \mathcal D=\left(0,\sum_j\Delta_j\otimes B_j\right),\qquad
     \Delta_j=\big(\sigma_j(W_j^\circ)^{\mathsf T}H_j-H_j W_j^\circ
                      -(\sigma_j-1)H_j C_j\big)H_j^{-1}.             \tag{1}
\]
Indeed the second site matrix is \(H_j V_j H_j^{-1}+\sigma_j c_j+\Delta_j=\sigma_j(W_j^\circ+w_j)^{\mathsf T}\), also for a complex \(C_j\).
All \(\Delta_j\)'s use only exposed pairs and the specified diagonals.
We write \(N_{j,il}=(A_j,h_j(i)\bar h_j(l) B_j)\).

Use a deterministic set \(D_0\) of regular sites missing at most \(\zeta n\) as in [the extension at prescribed sites](Yin_C_F0772_v1.md#profiles), including the scalar profiles needed in the movement and marker expansions.
The loss \(\zeta>0\) can be arbitrarily small at the fixed stage.
By (3) of the joint approximation with [the fixed positive rank allowances](Yin_C_F0772_v1.md#allowance) we can use
\[
       \Delta_j^0=\sum_b P_{bj}\widetilde Y_b H_j^{-1},\qquad
                 \|\Delta_j^0\|=o(1),\qquad \|\widetilde Y_b\|\le C,
                                                                      \tag{2}
\]
up to rank \(O_g(\zeta n)+o(n)\), taking the output rank allowance at most \(\zeta\), with \(\widetilde Y_b\) supported on the square of \(D_0\).
For the coordinates of the fit with bounded \(Y_b\), the corresponding rows of \(P\) tend to zero.
For an identity coordinate the original difference defining \(Y_b\) has expected squared Hilbert–Schmidt norm \(o(n)\) by the number of exceptional pairs and the second moments.
Cut its singular values above a sufficiently slowly vanishing threshold, at sublinear rank cost in probability.
Restrict all remaining matrices to \(D_0\) on both sides.
They can be chosen from the exposed data since the outside difference is identically zero, and the deterministic fit uses only laws.
The corresponding discrepancy \(\mathcal D^0\) has first marker on each oriented pair a combination of
\[
          \Gamma_{b,il}=\left(0,\sum_j P_{bj}\bar h_j(l)B_j\right).
\]
Replacing \(\mathcal D\) in the equations by \(\mathcal D^0\) costs a force in the ranges of the fixed low rank differences, with arbitrary coefficients.
Use the same convention for the original exceptional diagonal sites.
The ranges are specified before the ordinary entries are sampled.
For an application with a fixed positive loss one needs the translation dimension in the exterior proof small compared with its constants.
In [the exterior argument](Yin_C_F0764_v1.md#separation) a sufficiently small fixed multiple of \(n\) in (11) also fits the dimension bound there and the Gaussian bound.
The original residual in (1) is kept exactly as this additional force when doing the measurement.

<a id="terminal"></a>
## Terminals with a single crossing at the right

Use the reference site \(o\) and a regular level.
Take the fixed simultaneous substitution with auxiliary matrices \(U_k\) and put
\[
     F_i=(N_0(i)\otimes I+\sum N_k\otimes U_k)^{-1},\qquad
     F_*=(N_0^*\otimes I+\sum N_k\otimes U_k)^{-1},
     \qquad N_0^*=(A_0,B_0).
\]
The star on \(N_0^*\) here denotes the unshifted pair, with no adjoint operation.
All inverse blocks are bounded.
Use \(F_i\) only in the first factor of the following expansion.
In the minus component define
\[
              \mathcal D_1=(\mathcal D^0)^-
                              +\sum_j \sigma_j c_j\otimes B_j .
\]
Extend pure minus operators by zero on the plus orientation.
Suppress identity factors on the auxiliary index.
Set \(\mathcal F=\operatorname{diag}_i F_i\), and for a fixed sufficiently large integer \(L\) define
\[
    \mathcal G=\mathcal F+
          \sum_{\nu=1}^L (-1)^\nu
              \mathcal F\mathcal D^0 F_*(\mathcal D_1 F_*)^{\nu-1}.
                                                                      \tag{3}
\]
For the paired physical operator \(\mathcal A\) with (2) substituted this gives
\[
    \mathcal G\mathcal A
       = I + \sum_j\mathcal G N_j(\mathcal V_j-U_j)
                  +(-1)^L \mathcal F\mathcal D^0(F_*\mathcal D_1)^L .
                                                                      \tag{4}
\]
Indeed \(\mathcal F\mathcal A=I+\sum_j\mathcal F N_j(\mathcal V_j-U_j)+\mathcal F\mathcal D^0\), while after a pure minus prefix the analogous formula for \(F_*\) uses \(\mathcal D_1\) in place of \(\mathcal D^0\).
The residuals telescope.
Thus (4) treats the potentially large same-site terms and the ordinary column inputs by the **same** coefficients, including the two different auxiliary indices.
It makes no estimate on the value of the solution immediately after the first pure marker.

Write \(\mathcal I\) for the stabilized ideal of the individual minus input algebra, the eventual power of the ideal generated by the blocks \(F_{*,ab}^-B_j,\ j>0\).
Choose \(L\) so the \(L\)-th power has stabilized.
The last term in (4) involves, after the first marker, only products in \(\mathcal I\).
This use of the unshifted \(F_*\) permits one finite list of site matrices for (3)–(4) after clearing the **first** row denominator.
In particular no product of denominators at a growing number of different sites enters the spectral degree estimate.

<a id="transfer"></a>
## The first reading and persistence of a pure component

Use [the physical last letter (3)](Yin_C_F0772_v1.md#statement) for the indicated profiles of \(p_r\).
For a sufficiently small fixed missed fraction in the scalar observation it controls the following readings, with absolute error \(\theta e^{C'h}\) outside an arbitrarily small prescribed fraction of input sites \(p\),
\[
               \phi_p(T_{ri}N_{k,ip},p_r),                            \tag{5}
\]
for a bounded terminal path \(T\) from output to input containing a crossing.
Here \(r,i\) and every intermediate site are prescribed in \(D_0\).
The final input site \(p\) need not be regular.
The map \(N_{k,ip}\) in this formula is the paired crossing with the given site phases.
It is allowed at every ordinary terminal reading in (5), even when that specific position belongs to \(\mathcal E\).
The initial bad input sites can depend on the solution but are common over the indicated bounded tests by the simultaneous estimate.
This is the only use of extension from a large subset to specified sites before the column test.

When a marker has zero plus component, its continuation to the right can use the unshifted individual blocks \(F_*^-\).
Indeed the inverse of the substitution at zero shift is obtained from its shifted inverse by a bounded polynomial correction in the products of that inverse with \(\sum_j\sigma_j c_j(i)B_j\), by the characteristic polynomial.
After the marker the plus component remains zero, so the scalar coefficients of the \(B_j\)'s need only realize their minus components.
A last \(B_j\) in place of \(N_{j,ip}\) costs a scalar of modulus one in that component.
This also permits any successive products of the normalized individual noises on the right of a pure marker, provided the last ordinary letter is still present.

<a id="stable"></a>
## The last term of (4)

Fix a reference prefix \(P_{ro}\) from input to input.
The subscripted \(P_{ro}\) here is distinct from the numerical matrix \(P\) in (2).
For the eventual application use left factors
\[
                       U(i)=P_{ro} C N_{a,oi},\qquad a>0,              \tag{6}
\]
with a common matrix \(C\) in the individual terminal spaces at \(o\).
It suffices that \(C N_{a,oi}\) has a bounded path expression for every \(i\in D_0\), with at least one crossing.
The new terminal sums used below meet this requirement even when the bare \(C\)'s are not available paired paths.
At sites in \(D_0\), (5) controls all the readings in the residual of (4) at typical \(p\).
More precisely set
\[
           H=(U(i) F_{i,ab})^-\,\Gamma_{b',il}^-
                 \qquad (i,l\in D_0)
\]
for any indicated blocks and marker.
It gives \(|p_r y'_p(H C')|\le\theta e^{C'h}\) for all \(C'\) in a bounded basis of \(\mathcal I\), simultaneously for those \(H\).
Here \(y'_p\) acts on the minus solution column with its fixed measuring row.
Every basis product in the ideal can end with an ordinary noise by the description by normalized products.

For each such \(H\) this estimate extends to **all** retained \(p\).
Indeed test the physical transpose equation on \(H C' F_{*,uv}^-\), for every \(C'\) in the basis and every \(u,v\).
The readings \(y'_p(H C' F_{*,uv}^- B_j)\), \(j>0\), control the basis readings by removing the last normalized noise in products of a sufficiently large length after stabilization, using [the individual noise ideal identities](Yin_C_F0688_v1.md#algebra).
The drift is bounded by the same readings by the unshifted inverse identity and right ideal property.
The fixed basis conversions are uniformly bounded on the regular sets.
We include independent Gaussian border columns, omitted coordinate axes and the sparse drive sites with arbitrary coefficients.
On the original unshifted minus pencil move the physical diagonal to the drift on the retained rows, so this bounded term uses the same readings.
On reassigned rows include the difference as an unknown supported force.
Use the [exterior estimate](Yin_C_F0764_v1.md#statement) for the actual transpose letters, including in the translation the sparse force axes, the independent border and the initial diagonal exceptions.
On retained sites the physical diagonal is bounded.
In this test the row contribution of the drift on the \(k\) largest sites and the omission may be put in the translation by the identity multiplier.
The exterior inequality bounds \(c k v_{(k)}^2\) by a constant times \(\sum_{s>k}v_{(s)}^2\) for the ordered norms of the readings on the retained sites.
Choose the initial bad fraction smaller than the exterior endpoint.
Multiplying \(1+C/k\) from that endpoint down to one costs at most a polynomial.
This proves the assertion and includes zero defects and zero readings.

For the additional probes from the [masked version](Yin_C_F0764_v1.md#probes), first apply a common left contraction from [the matrix restriction](Yin_C_F0763_v1.md#statement) on the identity and the unmasked probe multipliers.
Its trace loss is small, so its normalized Hilbert–Schmidt norm is bounded below.
The ordinary column coefficients are scalar multiples of this contraction.
Apply the contraction also to all translations and the drift.
Then the Gaussian hypothesis holds including near dependence among the scalar multipliers.

For several systems use **one** common omission.
In the small range, if the procedure crosses \(m\), keep the violations of just one system accounting for a fixed positive fraction of the accumulated large sites.
The final union and the common translation supports still have their stated size bounds, with increased fixed constants as needed.
Use a smaller fixed \(\beta\) in the proof of (6) there.
All other violations are needed only to define this final union.
This argument uses a finite number of systems with a common bounded number of coefficient spaces.
Choice of \(H\) need not be included as a new system since it changes only the arbitrary input coefficients.
The same is true of the solution stacks.
In the small range additional supports of any fixed size \(s\) per violation cost at most \(5sm=o(n)\) extra coordinates in the final union.
They enter only in the translations of (11) in the exterior proof, with the same subset cost there.
In the long range there are at most \(s\) such sites for \(k>m\), so the lower constants and the endpoint can be taken independently of this fixed \(s\).
For the Gaussian assertion there is no sparse support in the present application.
The long range is simultaneous in the omissions.
This works also when a system uses the transposed letters, since its conditional rectangle is tested separately.

It follows that the last term of (4) after (6) is bounded by \(\theta e^{C'h}\) up to arbitrary multiples of a fixed list of site matrices applied to the omitted coordinate space.
For the bounded part expand the finite product into individual normalized noises to the right of the first marker and sum over sites, at a polynomial cost.
If the receiving site \(i\) in (6) is not in \(D_0\), omit its whole row by a coordinate translation of size at most \(\zeta n\).
The omitted input part is handled by collecting the coefficients of the raw solution coordinates there.
After the single row clearing, all such matrices are in a fixed bounded-dimensional space over the site coefficients in (1)–(4).
In particular these matrices do not depend on the unexposed ordinary upper data.
Small positive fractions of coordinate translations in the test on the residual can be arranged below its dimension allowance.

<a id="matrix"></a>
## The column coefficients and the terminal at the anchor

For \(k>0\), \(p\in[n]\), and a terminal (6), define the matrix \(A_{pk}\) on sites by
\[
  (A_{pk})_{il}
     =\delta_{il}\bar h_k(i)\,s_p\big(U(i)^+ F_i^+ A_k\big)
           +\bar h_k(p)p_r\, y'_p\big(U(i)^-\mathcal G^-_{il}B_k\big).
                                                                      \tag{7}
\]
Keep the auxiliary indices as separate entries of this list.
Both \(s_p,y'_p\) measure the solution at \(p\) with the fixed rows from the observation.
The physical equation (4) after left multiplication by (6) has the following terms.

* The identity term at \(i\) is \(\phi_i(U(i),p_r)\) times the auxiliary identity.
* The ordinary column sum is \(\sum_{p,k} A_{pk} H_k V_k e_p\).
* The auxiliary subtraction is \(-\sum_{p,k}(A_{pk} H_k e_p) U_k\), with right multiplication on the auxiliary index.
* The residual is as in the preceding section, and the force is the measured \(U(i)\mathcal G_{il}\) on the original forces and on the additional low rank spaces.

In particular the auxiliary subtraction needs no new coefficient array.
The fitted diagonal in \(V_k\) also uses those same matrix columns.

Multiply all rows by \(d_i\), the determinant of the local inverse substitution before inversion, and write \(D=\operatorname{diag}(d_i)\).
Both \(d_i\) and its reciprocal are bounded on the regular sets.
A fixed finite space \(\mathcal A\) contains the matrices \(D A_{pk}\) for all these choices.
Indeed after this clearing the only dependence on \(i\) before the discrepancy factors consists of the profiles from the one crossing in (6) and bounded-degree monomials in \(c_j(i)\) from the adjugate.
After the first inverse every factor in (3) is a prescribed matrix on the sites times a common channel factor.
Include all the individual terms of this expansion and the analogous output matrices for the forces, including multiplication on the right by any probe multiplier.
They are determined without \(z\), the ordinary data or any probe draw.
In particular the dependence of the common channel coefficients on \(o\) and the prefix does not enter the space.

Use the [two restrictions](Yin_C_F0763_v1.md#statement) for \(\mathcal A\) and denote the contraction and projection there by \(K,Q'\), respectively.
The prime distinguishes this projection from the denominator.
Use a small fixed \(\eta>0\), and take the initial projection in that result off \(D_0^c\) so that \(K\) kills those coordinates.
Choose an anchor \(o\in D_0\) with \(Q'_{oo}\ge1/2\), possible by the rank bound.
The matrices \(K D A_{pk} H_k\) satisfy the hypotheses for the exterior test using \(K\mathcal A H_k\).
Indeed the norm and normalized Hilbert–Schmidt comparison is unchanged by the right unitary, separately for each \(k\).
The fixed number of spaces also gives the bound on \(\dim V_i\) of that test.
The same \(K\) ensures the Gaussian hypothesis for the probes, now in \(K\mathcal A\).

Put
\[
   \widehat F_o= F_o +
             \sum_l(\mathcal G-\mathcal F)_{ol}
                                   \frac{Q'_{lo}}{Q'_{oo}} .           \tag{8}
\]
This is a common auxiliary list, with plus component \(F_o^+\).
The second component is within \(o(1)\) of \(F_o^-\) by (2)–(3) and \(\|Q'e_o\|\le1\).
We claim that \(\widehat F_{o,uv} N_j\) is an admissible bounded paired path at \(o\).
For the correction in (8) the first marker at \(l'\) is \(\Gamma_{b,ol'}\).
Its components as a function of \(l'\) are linear combinations of \(\bar h_j(l')\).
Expand that vector on maximum-volume rows from \(D_0\), using bounded coefficients \(f_t(l')\) for each row in the basis.
Their number is fixed.
Every operator coefficient from the first site factor is now \(\widetilde Y_b\operatorname{diag}(f_t)\), with bounded norm.
After this pure marker the suffix can use its fixed unshifted inverses as in the proof of (5).
Realize all subsequent noises locally at the site of the chosen row and cross back to \(o\) at the final \(N_j\), correcting its minus component by a unit scalar.
In this construction all subsequences of the suffix use a bounded number of terms.
Their scalar coefficients after summing sites in (8) are entries of fixed products of bounded site matrices applied to \(Q'e_o/Q'_{oo}\).
This gives a bounded expression, without a lower bound on any nonzero singular value of the fit.
As a function of the level, (8) uses common field denominators and just the one extra denominator at \(o\).
The individual terminal blocks of \(\widehat F_o\) retain membership in the individual terminal spaces even without a last \(N_j\).

For
\[
      v_p^2=\sum_{U,k,u,v}
                      \frac1n\|K D (A_{pk})_{uv}\|_{\rm HS}^2
\]
over a fixed finite list of (6), right evaluation at the one anchor gives
\[
   \big|\phi_p(U(o)\widehat F_{o,uv}N_{k,op},p_r)\big|
                                                     \le C_\eta v_p . \tag{9}
\]
Indeed multiply the \(oo\) entry of \(D(A_{pk})_{uv} Q'\) by \(h_k(o)/(d_o Q'_{oo})\).
The first component comes from the diagonal in (7).
The second uses exactly (8).
Then apply (2) of the matrix restriction.
This procedure does not isolate a raw diagonal entry of (7).
For example the [zero diagonal cancellation](Yin_C_F0763_v1.md#example) would prevent such an estimate for general matrices.

<a id="newselector"></a>
## Using the noisy idempotent and shortening the preceding word

The entries of \(\widehat F_o\) have the individual memberships by the word description of (3).
The error estimate, the bounded paths after \(N_{k,op}\) at \(p\in D_0\) and the common denominator in the preceding section show that all hypotheses of [the terminal identity on the noisy layers](Yin_C_F0767_v1.md#noisy) hold.
Take the resulting terminal words and write
\[
           E_j=T_j N_j,\quad e=\sum_j E_j,\quad
           e T_j=T_j,\qquad
           L_p=\sum_j T_j N_{j,op} .                                  \tag{10}
\]
The right inverse, the active changes and the finite anchor lists are supplied by [the bordered map](Yin_C_F0767_v1.md#reverse), [the active coordinates](Yin_C_F0767_v1.md#active) and [the bounded path lists](Yin_C_F0767_v1.md#lists).
In particular these formulas do not ask for a representation of an unpaired bare terminal at a different site.
In (6) use any \(P_{ro}\) in the assertion, including products of the bounded list needed by the site maps.
There is no circular dependence on length here.
The list \(\mathcal A\) used to choose the anchor depends on the profiles of (6) only through the one crossing.
All earlier factors of \(U(i)\) enter it as common channel coefficients.
The number of factor types in the perturbed idempotents, and the length bound for their expressions, depend only on fixed channel data.
One can increase a prescribed length bound before fixing any of the small exceptional fractions.

In (6) take \(C=e W\widehat F_{o,uv}\) for all words \(W\) in the \(\widehat F_{o,ab}N_j\)'s up to a fixed sufficiently large length including every word just used for the \(T_j\)'s.
Use all crossing colors \(a\).
For \(W=W'\widehat F_{o,ab}N_k\), the product \(P_{ro}eW\widehat F_{o,uv}N_{a,op}\) is read by (9) with the shorter word \(W'\), crossing color \(k\) in (6) and final color \(a\) in (9).
Here that earlier crossing in (6) is evaluated at \(i=o\), giving exactly \(N_{k,oo}=N_k\).
For \(W\) empty use \(e=e^2=\sum e T_b N_b\) in that position, with the indicated words for \(T_b\).
Consequently
\[
          |\phi_i(U(i),p_r)|\le C_\eta v_i,\qquad
          |\phi_p(P_{ro}L_p,p_r)|\le C_\eta v_p .                    \tag{11}
\]
The first inequality uses no assumption about \(Q'_{ii}\) or membership of \(i\) in \(D_0\).
The second uses the same argument with the finite list representing \(T_a\) and \(e T_a=T_a\).
No stable ideal is used to infer a value at the identity of a silent layer.

<a id="restoration"></a>
## Restoring the ordinary sites

In (7) each \(v_p\) is at most \(\theta e^{C'h}\) except on an arbitrarily small fixed fraction of input sites, after choosing the tolerance in (5).
For the term with \(\mathcal F\) this follows directly from (5) at all \(i\in D_0\).
For terms with the first marker use (5) with the final noise still present, first expanding the marker as in (8).
Every such term has a pure minus component.
All positions of the remaining factors can be taken from the bounded list, since their channel factors after the marker are ordinary individual products.
The number of scalar site products summed in (3) is polynomial in \(n\), with bounded entries.
The same polynomial cost is allowed when summing the residual contributions that have been bounded above.
To apply the norm comparison in (2) of the matrix restriction to all rows in the definition of \(v_p\), an uncontrolled contribution from \(i\notin D_0\) has to be removed **before** measuring the norm.
Take as initial projection there the projection off those receiving rows, so \(K\) annihilates them.
This costs at most \(\zeta n\) in (1) there.
The same convention applies to all coefficient matrices in (7).
There is still a choice of \(o\in D_0\) since the rank estimate for \(Q'\) uses only \(b,\eta,\zeta\).

For every member satisfying the exterior tests apply the contraction \(K D\) to the row equation (4) after left multiplication by (6).
Use (7) on all \(n\) inputs.
For the \(k\) largest \(v_p\)'s off the common omission include their sites and the omission in \(F\) of the exterior test.
The identity term and auxiliary and diagonal terms there give translations from the images of \(\mathbb C^F\) under a bounded list of site matrices.
For the remaining sites the identity part is bounded in squared norm by \(C_\eta\sum_{p\notin F}v_p^2\) by (11).
Each other term is a sum
\[
          \sum_{p\notin F} a_p B_p e_p,\qquad
                   B_p\in K\mathcal A H_j,\quad |B_p|_2\le v_p,
                   \quad |a_p|\le C .
\]
Expand on an orthonormal basis for \(|\cdot|_2\) in this space.
Each basis matrix has bounded operator norm by (2) of the restriction.
Cauchy–Schwarz over the bounded list shows that the same squared norm bound holds for this whole sum.
Thus no separate bound on the unmodified final letter or its unscaled pure correction was used.

Use the force and residual spans just specified as translations.
The range of the extra term in (2) and the reassigned diagonal axes have dimension at most \(O(\zeta n)+o(n)\), also after a bounded number of site multipliers.
All fixed positive losses here can be taken small enough for the proof of the exterior test at the chosen \(\eta\).
The terms from the omission in the residual use the \(\mathcal M[F]\) translations of that test.
The bounded number of sparse forces use its additional support \(S\).
The independent probes use the Gaussian assertion there.
Summing the estimates over the terminal and auxiliary list gives
\[
            c k v_{(k)}^2\le C_\eta\sum_{s>k}v_{(s)}^2
                                            +\theta^2 e^{C'h}.
\]
It follows from the same recurrence as in the stable case that \(v_p\le\theta e^{C''h}\) on the full retained set.
By (11) this controls every desired reading through \(L_p\).

<a id="force"></a>
## A prescribed force at a bounded number of sites

In the version with sparse forces and without probes, exclude the following spaces in the output of the final \(K D\) equation.
Use the non-sparse translation space, all site images of omitted coordinates used above and the contributions of omitted columns of the original \(X_j\)'s under the prescribed finite lists.
The latter columns are revealed after choosing the omission and before any final marked sections, by fixing all marks incident to the omission.
Project off this sum by \(P_1\).
The matrix \(I-P_1\) has rank \(O(\zeta n)+o(n)\).
All terms of the equation except for the sparse forces are now small, using the bound just proved at all retained sites and the polynomial norm bound on the array.
What remains is
\[
        \left\|\sum_{l\in S}P_1 K W_l e_l\right\|
                                  \le\theta e^{C'h},                 \tag{14}
\]
where \(W_l\in\mathcal A\) is the corresponding coefficient of \(D U(i)\mathcal G_{il}\) on the sparse force at \(l\), with its observing row.
Here \(W_l\) denotes a site matrix, distinct from an original letter.
All entries of the terminal and auxiliary list have this form separately.

Take the [common contraction and small support bound](Yin_C_F0765_v1.md#supports) with row spaces consisting of the adjoint rows of \(P_1 K\mathcal A e_l\), together with \(e_l^*\).
Write \(R\) for the positive contraction there, chosen on the common spaces before the final sections.
For the bounded number of sites in \(S\) require every two different sites nonconflicting there, using a fixed small enough angle threshold.
There are only boundedly many forbidden partners per site for each fixed stage and support bound.
This forbids only boundedly many partners when drawing each member of a fixed packet or of several packets at one center.
Then (14) implies
\[
                     \|R P_1 K W_l e_l\|\le\theta e^{C'h}
                                      \quad(l\in S).
\]
Put \(J_1=R P_1 K\).
Except at an arbitrarily small fixed fraction of sites, \((J_1)_{ll}\) is close to one and \(\|e_l^*(J_1-I)\|\) is small.
Indeed the three individual trace losses control the squared Hilbert–Schmidt norm of \(J_1-I\), by the triangle inequality and the contraction bounds.
One can first prescribe this fraction, then the contraction parameters.
In particular at such sites with \(l\in D_0\), divide by \((J_1)_{ll} d_l\).
For each (6) the force is now tested against
\[
     U(l) F_l+
       \frac{\sum_i (J_1)_{li}d_i U(i)(\mathcal G-\mathcal F)_{il}}
                                  {(J_1)_{ll} d_l} .                 \tag{15}
\]
The correction is pure minus and small in norm by the operator bound in (2)–(3).
Here \(K\) annihilates the exceptional row coordinates on its right.
This ensures that the expression is supported on allowed receiving sites for the original paths.
All coefficients needed to form it use only the common old data once the omission is resolved.
In particular the correction is not imposed by dividing an estimate on a sum by a possibly small angular difference.

<a id="span"></a>
## The corrected terminals on the sparse support

Use \(P_{ro}=I\) at \(o\) in (6) to define the list \(\mathcal T_l\) by (15), and take all the indicated words, crossing colors and auxiliary blocks.
The general expression (15) is obtained from that list by multiplying by the common prefix \(P_{ro}\).
The contraction in (14) was chosen on the site profiles alone.
The same calculation thus proves (B) for every prefix, by starting with that prefix in (6).
The left support is \(e\) by construction.

In (15) the first marker can be expanded before summing the site indices by the same scalar row basis argument as in (8).
When a later crossing is needed into \(l\), use the last factor \(\mathcal D^0\) of that term to enter \(l\) by a marker ending there.
Any remaining \(\sigma_j c_j\) terms act locally using ordinary noises in the pure minus component.
If there is just one such crossing, the first marker itself ends at \(l\).
In particular no unweighted factor \(B_j\) has been asserted to act alone across arbitrary sites.
At the first row index expand the cleared profiles of \(d_i U(i)F_i\) on a bounded number of regular rows, dividing by their nonvanishing denominators.
After these choices the scalar sums are entries of fixed products of site matrices of bounded operator norm.
For the first crossing use \(\widetilde Y_b\), and for any later one use the ordinary defect entry with a compensating unit phase or again the marker expansion.
Thus the expression in (15) gives a bounded path from output \(l\) to the observed input, even if the pure term at the end of (8) was only used after a subsequent noise.

For the diagonal span observe first that at zero shifts and without the corrections, on any active copy the words \(W\) in (6) span all input matrices, by [diagonal density](Yin_C_F0628_v1.md#actions).
By increasing the initial length bound include a fixed full spanning list on each such copy.
The resulting \(e W F_{o,uv}\) there span every terminal map by the same substitution argument as in the construction of \(e\).
At that copy the first term in (15) therefore uses arbitrary terminals followed by \(N_{a,ol} F_{l,uv}\), ranging over the crossing colors and blocks.
Those latter maps have joint zero kernel.
Indeed on a vector killed by all of them every \(F_{l,uv}\) gives a vector in the joint noise kernel on that copy, which is zero.
The joint kernel of all blocks of an invertible substitution inverse is zero as well.
Arbitrary left terminal factors now give every terminal map at that copy, by expanding its rows on these row spans.
The same calculation applies with the individual unit phases in the second orientation.
Uniformity follows by compactness, since a finite spanning list has a positive least singular value on its target space throughout the compact sets and all the phases.
The two corrections in (8) and (15) tend uniformly to zero in norm there.
The spanning property with bounded coefficients persists.
The statement is on each indicated copy separately.

<a id="order"></a>
## Dependence on the entries, the level and the loss parameters

Here is the preparation giving the assertions at fixed tolerances.
If there are no active copies the last spanning assertion is empty.
If the noisy idempotent itself is zero then the list through \(e\) is zero, so the two measured assertions hold with that choice.
One can omit a zero-dimensional stable ideal test as well.

Fix the loss target \(\chi\), the regular compact regions, the channel data, the terminal path bounds and the lists of force multipliers.
All numbers of site matrices, powers in (3) and enlarged lengths in the use of (5) are bounded before making choices of tolerances.
In particular the finite polynomial reductions in the bordered reference calculation may use bases of profile rows of size bounded by their formal number, independently of any lower singular bounds on those profiles.
The site matrix list for the contraction can always be chosen by taking all the monomials with the indicated degree bounds, including the two orientations and the fixed auxiliary indices.
Common channel factors, including arbitrary measuring rows, do not increase that number.
One needs only one ordinary test for the normalized matrices in (7) and the separate test for (5) on the stable ideal.

Choose the two left contraction parameters sufficiently small in terms of the loss target and these fixed dimensions.
In the test on the stable ideal take the common contraction for the identity and all probe multipliers before seeing their Gaussian draws.
For (7) choose \(\eta\) so small that the right projection bound and trace loss for \(K\) meet an arbitrarily small part of the target when \(\zeta\) is sufficiently small.
The resulting normalized matrix spaces have bounded dimensions and comparison constants fixed at this step.
Use [the conditional proof on the complementary square](Yin_C_F0764_v1.md#outside) for the two systems.
The cutoffs for the exterior inputs and sufficiently small dimension and endpoint allowances are now available independently of \(\zeta\).
In particular (11) in that argument and the projected probe estimate allow an extra translation dimension of at most \(\delta_1 n\) for some sufficiently small fixed \(\delta_1>0\).
To see this take half the loss allowance in (6) there for the other spaces, leaving a fixed margin.
Also reserve half of the admissible dimension in (5) of [the masked Gaussian bound](Yin_C_F0763_v1.md#gaussian).
The subset counts, complementary square projections and common omission proof are unchanged.
The initial extra translations are fixed from the old specifications, and the final pre-probe spaces containing the omission are taken only after the indicated omission has been fixed.
The scope here does not permit any independently chosen additional space of that dimension after seeing the fresh rectangle.

Take \(\zeta\) sufficiently small in terms of all these bounds.
Use a smaller initial bad input fraction in (5) than a third of the common exterior endpoint.
Select \(D_0\) with loss at most \(\zeta n\) and take the prescribed output rank allowance of the fit at most \(\zeta\), decreasing it further as needed for this use of (5).
This is possible since the exterior constants above use only the dimension bounds and the chosen contraction parameters.
In (2) the cutoff of the identity coordinates is chosen from deterministic rates and its rank loss is \(o(n)\) in probability.
With probability tending to one the ranges of all the initial translations have total dimension within the allowance, including after applying the bounded lists in (3).
Indeed there are fixed numbers of scalar channel entries before the arbitrary stack multiplicities.
Take their common site span once for each list of scalar site multipliers.
Even if the physical correction in (1) on an omitted diagonal entry is arbitrarily large, its range before applying these multipliers is a prescribed coordinate axis.
The fit, the candidate set of regular sites and the rank allowances can be chosen independently of any fixed enlargement in the number of tested sparse supports.
The first-power comparisons may impose smaller observation tolerances for later fixed solution widths, using the same fitted parameters by requiring the lower rank input to that same fit.
Fixed prediction rates and the number of prediction variables permitted in the rational extension use no additional fixed rank fraction.
For the ordinary probes use their stipulated fixed bounds when fixing the missed fraction in (A).

Expose the exceptional pairs and the diagonal path.
On the other pairs use [the sampling with a sparse set of possible changes](Yin_C_F0773_v2.md#sampling) for all letters used in changes.
The squared difference test applies to the actual and reflected unselected entries.
The comparison constants in (2a) of that sampling hold by expanding on the common space of the left matrices for each letter.
Take \(m\) and the slowly divergent marking parameter as there, so all failed positions and the entire exceptional set have size \(o(mn)\).
Use the \(K\)'s and the matrix spaces from the exposed data before sampling the unselected entries.
The spaces in (2) can be selected on that exposure.
Indeed in the [construction of the actual residuals](Yin_C_F0756_v1.md#coordinates) every difference and representative on an ordinary pair is identically zero, using zero also on the erasure in the representative list.
All nontrivial random comparisons in that construction are on \(\mathcal E\).
The rank estimates themselves are imposed on their original marginal laws.
Only the fixed bound on the ranks and the output spaces from the exposed data is used conditionally.
Take deterministic dimension caps on all events of probability tending to one and use dummy choices outside the caps.

The omission is now selected from the base, without the remaining fair bits, by the common first range.
The second range holds for the sampled member.
In testing it one conditions on the given possible changes and a fixed sampled choice independent of the unselected entries, using the uniform estimate over all possible omissions.
Thus no conditioning on success in the first range is required.
Resolve the marks incident to the chosen omission before forming \(P_1\) in (14).
Only the omitted columns of the original letters enter that projection in addition to the earlier data.
All matrices, profile bases, omissions and the mask in the determinant calculation can be taken independently of the level, by using all terms in the cleared site expansions.
The additional independent Gaussian probes can be taken after all these unprobed choices.
Use the probability statement on the sampled member for the independent probes.

Finally take the projection sum parameter in the small-support estimate as large as needed in terms of \(\chi\).
Use the trace bounds on \(P_1,K,R\) to retain only sites with \(|(J_1)_{ll}|\ge1/2\).
For instance the number of exceptions is at most \(4\|I-J_1\|_{\rm HS}^2\), bounded by twelve times the sum of the three trace losses for squared contractions.
This takes at most the remaining part of the prescribed loss, with \(o(n)\) additional sites in probability.
The applied contraction \(R\) can be chosen by [the simultaneous construction on row spaces](Yin_C_F0765_v1.md#regularizer), without the support bound.
The subsequent conflict threshold can depend on that bound.
Thus availability can precede the additional bound, and the conflict degree remains a fixed constant for each such use.
These choices establish the stated timing.
All assertions at a regular level use the separate marginal estimates before taking positive sections, including the first-power comparison which is never conditioned on the successful exterior choices.

## Current assessment

[Selected decision](#decision-sparse-terminal-reviewed)

## Assessment history

### Decision sparse-terminal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:35 |
| status | open |
| reason | The finite substitution retains the same matrix coefficients for the drift and the random columns. The proposed ordinary and sparse readings use different projections after this substitution, with the physical equations kept on all sites. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Restoration and sparse forces](#statement) | All flags, arbitrary exceptional ordered data on a subquadratic set of pairs, (D-trunc), common ordinary set and prescribed small availability loss. |
| argument | [Physical defect](#argument) | Exact signs and replacement of exceptional terms by small matrices up to allowed old translations. |
| argument | [Finite correction](#terminal) | Auxiliary identity (4) and the position of the unshifted inverse. |
| argument | [First measurements](#transfer) | A final ordinary noise, including on exceptional pairs in the auxiliary reading. |
| argument | [Stable remainder](#stable) | All retained sites and the common omission for several exterior tests. |
| argument | [Column matrices](#matrix) | The same coefficients for the drift and random term, the right evaluation and the modified anchor terminal. |
| argument | [Closing the drift](#newselector) | Identity on the noisy part and exact word shortening. |
| argument | [Endpoint estimates](#restoration) | Ordering and iteration for the matrix coefficients of the single physical equation. |
| argument | [Sparse forces](#force) | Additional restrictions on the available sites and supports after the omission. |
| argument | [Spanning](#span) | Corrected bounded paths on the sparse support and uniform diagonal spanning. |
| argument | [Order of choices](#order) | Exposures before the remaining changes, level independence, dimension allowances and sampling restrictions. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [first-power observations](Yin_C_F0766_v1.md#statement) | Full physical solutions and observations. |
| dependency | [the physical last letter (3)](Yin_C_F0772_v1.md#statement) | Case (1) with a prescribed last ratio after first-power movement. |
| dependency | [the rational prediction extension](Yin_C_F0774_v1.md#statement) | Small parameter dimension of the permitted prediction. |
| dependency | [the bordered reference calculation](Yin_C_F0767_v1.md#statement) | Terminal hypotheses and notation for the reference systems. |
| dependency | [the sparse sampling](Yin_C_F0773_v2.md#statement) | Sampling and dependence convention for the omitted set. |
| dependency | [the diagonal and rank reductions](Yin_C_F0762_v1.md#fit) | Actual fitted signs and conditional diagonal. |
| dependency | [the joint approximation](Yin_C_F0756_v1.md#statement) | Coordinate groups and the simultaneous decomposition in the presence of a fitted diagonal. |
| dependency | [the extension at prescribed sites](Yin_C_F0772_v1.md#profiles) | Extension at all regular site occurrences. |
| dependency | [the fixed positive rank allowances](Yin_C_F0772_v1.md#allowance) | Positive rank losses with vanishing fitted diagonal and small coefficient rows. |
| dependency | [the exterior argument](Yin_C_F0764_v1.md#separation) | Allowances in the observed row count. |
| dependency | [the individual noise ideal identities](Yin_C_F0688_v1.md#algebra) | Individual power descriptions and finite continuation. |
| dependency | [exterior estimate](Yin_C_F0764_v1.md#statement) | Two ranges with a fixed common omission. |
| dependency | [masked version](Yin_C_F0764_v1.md#probes) | Additional independent Gaussian probes with a fixed mask. |
| dependency | [two restrictions](Yin_C_F0763_v1.md#statement) | Left contraction, right projection and norm bounds. |
| support | [zero diagonal cancellation](Yin_C_F0763_v1.md#example) | Why the raw diagonal cannot be isolated. |
| dependency | [the terminal identity on the noisy layers](Yin_C_F0767_v1.md#noisy) | Noisy idempotent and terminal words. |
| dependency | [the bordered map](Yin_C_F0767_v1.md#reverse) | Simultaneous reverse paths. |
| dependency | [the active coordinates](Yin_C_F0767_v1.md#active) | Active projections and fixed common clearing. |
| dependency | [the bounded path lists](Yin_C_F0767_v1.md#lists) | Finite bounded lists at all regular sites. |
| dependency | [common contraction and small support bound](Yin_C_F0765_v1.md#supports) | Bounded conflicts and small separated supports. |
| dependency | [diagonal density](Yin_C_F0628_v1.md#actions) | Terminal spanning on each active diagonal copy. |
| dependency | [the conditional proof on the complementary square](Yin_C_F0764_v1.md#outside) | Dimensions in the complementary projection. |
| dependency | [the masked Gaussian bound](Yin_C_F0763_v1.md#gaussian) | Conditional Gaussian inequality and dimension allowances. |
| dependency | [the sampling with a sparse set of possible changes](Yin_C_F0773_v2.md#sampling) | Sparse positions before the omission with both ranges in their stated scopes. |
| dependency | [construction of the actual residuals](Yin_C_F0756_v1.md#coordinates) | Old residuals and dependence on the actual differences. |
| dependency | [the simultaneous construction on row spaces](Yin_C_F0765_v1.md#regularizer) | Contraction before the support threshold is chosen. |

### Decision sparse-terminal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:46 |
| status | proved |
| reason | Independent review verifies the physical residual, common matrix coefficients and right evaluation, drift closure and sparse terminal span with the stated order of exposure. I adopt both readings for a prescribed level and the sampled member. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Restoration and sparse forces](#statement) | All flags, arbitrary exceptional ordered data on a subquadratic set of pairs, (D-trunc), common ordinary set and prescribed small availability loss. |
| argument | [Physical defect](#argument) | Exact signs and replacement of exceptional terms by small matrices up to allowed old translations. |
| argument | [Finite correction](#terminal) | Auxiliary identity (4) and the position of the unshifted inverse. |
| argument | [First measurements](#transfer) | A final ordinary noise, including on exceptional pairs in the auxiliary reading. |
| argument | [Stable remainder](#stable) | All retained sites and the common omission for several exterior tests. |
| argument | [Column matrices](#matrix) | The same coefficients for the drift and random term, the right evaluation and the modified anchor terminal. |
| argument | [Closing the drift](#newselector) | Identity on the noisy part and exact word shortening. |
| argument | [Endpoint estimates](#restoration) | Ordering and iteration for the matrix coefficients of the single physical equation. |
| argument | [Sparse forces](#force) | Additional restrictions on the available sites and supports after the omission. |
| argument | [Spanning](#span) | Corrected bounded paths on the sparse support and uniform diagonal spanning. |
| argument | [Order of choices](#order) | Exposures before the remaining changes, level independence, dimension allowances and sampling restrictions. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [first-power observations](Yin_C_F0766_v1.md#statement) | Full physical solutions and observations. |
| dependency | [the physical last letter (3)](Yin_C_F0772_v1.md#statement) | Case (1) with a prescribed last ratio after first-power movement. |
| dependency | [the rational prediction extension](Yin_C_F0774_v1.md#statement) | Small parameter dimension of the permitted prediction. |
| dependency | [the bordered reference calculation](Yin_C_F0767_v1.md#statement) | Terminal hypotheses and notation for the reference systems. |
| dependency | [the sparse sampling](Yin_C_F0773_v2.md#statement) | Sampling and dependence convention for the omitted set. |
| dependency | [the diagonal and rank reductions](Yin_C_F0762_v1.md#fit) | Actual fitted signs and conditional diagonal. |
| dependency | [the joint approximation](Yin_C_F0756_v1.md#statement) | Coordinate groups and the simultaneous decomposition in the presence of a fitted diagonal. |
| dependency | [the extension at prescribed sites](Yin_C_F0772_v1.md#profiles) | Extension at all regular site occurrences. |
| dependency | [the fixed positive rank allowances](Yin_C_F0772_v1.md#allowance) | Positive rank losses with vanishing fitted diagonal and small coefficient rows. |
| dependency | [the exterior argument](Yin_C_F0764_v1.md#separation) | Allowances in the observed row count. |
| dependency | [the individual noise ideal identities](Yin_C_F0688_v1.md#algebra) | Individual power descriptions and finite continuation. |
| dependency | [exterior estimate](Yin_C_F0764_v1.md#statement) | Two ranges with a fixed common omission. |
| dependency | [masked version](Yin_C_F0764_v1.md#probes) | Additional independent Gaussian probes with a fixed mask. |
| dependency | [two restrictions](Yin_C_F0763_v1.md#statement) | Left contraction, right projection and norm bounds. |
| support | [zero diagonal cancellation](Yin_C_F0763_v1.md#example) | Why the raw diagonal cannot be isolated. |
| dependency | [the terminal identity on the noisy layers](Yin_C_F0767_v1.md#noisy) | Noisy idempotent and terminal words. |
| dependency | [the bordered map](Yin_C_F0767_v1.md#reverse) | Simultaneous reverse paths. |
| dependency | [the active coordinates](Yin_C_F0767_v1.md#active) | Active projections and fixed common clearing. |
| dependency | [the bounded path lists](Yin_C_F0767_v1.md#lists) | Finite bounded lists at all regular sites. |
| dependency | [common contraction and small support bound](Yin_C_F0765_v1.md#supports) | Bounded conflicts and small separated supports. |
| dependency | [diagonal density](Yin_C_F0628_v1.md#actions) | Terminal spanning on each active diagonal copy. |
| dependency | [the conditional proof on the complementary square](Yin_C_F0764_v1.md#outside) | Dimensions in the complementary projection. |
| dependency | [the masked Gaussian bound](Yin_C_F0763_v1.md#gaussian) | Conditional Gaussian inequality and dimension allowances. |
| dependency | [the sampling with a sparse set of possible changes](Yin_C_F0773_v2.md#sampling) | Sparse positions before the omission with both ranges in their stated scopes. |
| dependency | [construction of the actual residuals](Yin_C_F0756_v1.md#coordinates) | Old residuals and dependence on the actual differences. |
| dependency | [the simultaneous construction on row spaces](Yin_C_F0765_v1.md#regularizer) | Contraction before the support threshold is chosen. |
| review | [Independent review](../audits/reviews/Yin_R_F0779_v1.md#finding) | Independent review of terminal restoration with exceptional pairs and sparse forces. |
