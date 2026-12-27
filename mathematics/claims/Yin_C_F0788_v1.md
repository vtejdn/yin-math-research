---
author: Yin
---

# A finite correction on the silent input of the physical equation

<a id="statement"></a>
## The column coefficients

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the physical flags and the weighted direction comparison](Yin_C_F0772_v1.md#statement) for arbitrary upper laws under (L-off), (D-trunc) and arbitrary strict layers.
A development agent for Yin obtained the finite silent correction and the drift identity on 2026-12-27.
Here we give the construction, keeping separate the later question of recovering its scalar coefficients from the equation.

Work on a conditioned diagonal path with the small reassigned diagonals \(w_j\) and the [fitted diagonal terms](Yin_C_F0762_v1.md#transfer).
Use \(A_j,\ B_j=\sigma_j A_j^{\mathsf T}\), including \(B_0=A_0^{\mathsf T}\), for the paired channel maps.
Write \(W_j^\circ\) for the actual letters with diagonal set to zero.
Use
\[
 \begin{split}
   H_j&=\operatorname{diag}h_j,\quad c_j=w_j+C_j,\quad
          V_j=W_j^\circ-C_j,\quad
          Z'_j=\sigma_j(W_j^\circ)^{\mathsf T}-\sigma_j C_j,\\
   N_0(i)&=\left(A_0+\sum c_j(i) A_j,\,
                       B_0+\sum\sigma_j c_j(i) B_j\right),\\
   N_j&=(A_j,B_j),\qquad N_{j,ip}=(A_j,h_j(i)\bar h_j(p)B_j),
                   \qquad j>0.
 \end{split}                                                         \tag{1}
\]
The two physical equations have this drift and the noises \(A_j,B_j\) against \(V_j,Z'_j\), respectively.
Any difference on reassigned diagonal sites is an additional force on those sites.
Use the [joint fit on the strict upper data](Yin_C_F0762_v1.md#fit), including [the fixed positive allowances](Yin_C_F0772_v1.md#allowance), and put
\[
        \Delta_j=Z'_j-H_j V_j H_j^{-1}
                  =\left(\sum_\nu P_{\nu j}Y_\nu+\mathcal L_j\right)H_j^{-1}.
                                                                    \tag{2}
\]
On a prescribed regular square off the deterministic erasures, the residuals \(\mathcal L_j\) have a common range of arbitrarily small fixed fractional dimension from the deterministic errors and failed endpoint axes in [the coefficient construction](Yin_C_F0756_v1.md#coordinates).
The dimension bound is on the stated successful events.
The \(Y_\nu\) are the bounded matrices or entire differences of that construction.
Use its cutoff \(\omega_j=\min(t_j^{\rm fit},1)\).

Use a deterministic regular set \(D\) with arbitrarily small fixed fractional loss, inside the sites of the weighted comparison, off the fitting erasures.
It can also exclude a prescribed small set.
Choose the fitting and site losses small enough for the fixed profile tests below.
For each letter use the deterministic \(q^0_{ip,j}\) in [the angular prediction calculation](Yin_C_F0780_v1.md#statement).
On a smaller set when needed use [the comparison with the fitted site phases](Yin_C_F0780_v1.md#fit) in both orders, with arbitrarily small fixed exceptional fractions.
All the bounded numbers of profiles and formal terms below are fixed by the channel orders, the flag lengths and the chosen bounds on the path lists, before any losses are chosen.

Here are the conclusions, with the construction and formulas given in the indicated sections.

* Use a simultaneous local substitution, a reference \(o\in D\), the noisy idempotent \(e\) on the paired input and terminal labels \(\beta\) as [specified below](#terminal).
  There are initial terminals \(T^0_{\beta,i}\) and corrected terminals \(T_{\beta,i}=T^0_{\beta,i}+(0,R_{\beta,i})\).
  The correction ends in the inverse on the silent complement and has zero diagonal on every noisy layer.
  The plus component of the initial terminal divided by its scalar weight is independent of \(i\) where the weight is nonzero.
* There are [successive numerical maps](#profiles) giving the direct column coefficients \(z_{\beta,p,j}\) of (7), with the option to prescribe the site-ratio center for one specified letter.
  The [finite recursion](#recursion) uses these maps also for the previous ordinary noise in each term, so that both terms of the local subtraction are controlled by the direct coefficients at the very same input.
  It yields [the physical identity (11)](#equation) with the actual coefficients, the fitting remainders and the omitted inputs explicitly accounted for.
* Use [the rescaling and limits](#limit) below.
  On the receiving side all the numerical terms have bounded separated profiles after the indicated row weight, including at a zero limiting weight.
  The matrix list carrying the remaining silent term has the upper and lower bounds of [the successive matrix estimate with direct diagonals](Yin_C_F0782_v1.md#statement), including its witness interpretation for general laws.
  The raw maps have a fixed number of scalar matrix coefficients that can be chosen independently of level.
  Numerical profiles and corrections are constructed from the laws before sampling the physical upper entries.
  The resulting scalar matrices multiplying actual entries can depend on those entries as specified in (5) and (6).

In this assertion **numerical** refers to quantities made from the laws, deterministic specifications and the conditioned diagonal path.
The channel factors are evaluated on a prescribed regular compact set of a fixed level field.
The construction asserts neither the exterior estimates on the solutions nor the existence of enough admissible sparse changes.

<a id="argument"></a>
<a id="terminal"></a>
## An inverse on the silent complement

Use [the reference calculation](Yin_C_F0767_v1.md#statement) with the original terminal at the anchor.
Set
\[
       E=e^-,\quad C=I-E,\qquad P_0=\Phi(e)^-,\quad D_s=I-P_0 .
\]
These idempotents may be oblique.
Here \(C\) is distinct from the fitted diagonal \(C_j\), and \(P_0\) from the scalar coefficient matrix \(P\).
The map \(D_s B_0 C\) from the range of \(C\) to the range of \(D_s\) has a bounded inverse \(F_s=C F_s D_s\) in the individual terminal space.
Indeed on each silent layer it is the full invertible drift.
Start with a block of the unshifted individual inverse substitution with equal auxiliary indices, sandwiched by \(C,D_s\).
On every silent layer this is the diagonal inverse.
Composition in the two corners gives identity up to strictly triangular terms there, corrected by finite geometric sums.
In particular
\[
        F_s B_0 C=C,\qquad
             (F_s B_{j_1} C)\cdots (F_s B_{j_t} C)=0
                       \quad(t\ge d_0,\ j_\nu>0),                    \tag{3}
\]
where \(d_0\) is the number of flag layers.
Each factor in the product has zero diagonal on every layer.
For a zero silent corner take \(F_s=0\).

<a id="substitution"></a>
### A constant first orientation

Take a fixed simultaneous substitution \(U_j\) on a common auxiliary space as in [the paired substitution](Yin_C_F0653_v1.md#flip).
We can arrange that even with an arbitrary unit factor on each second noise the unshifted substitution remains uniformly invertible on the chosen regular compact regions.
Indeed start with an invertible substitution \(U_j^0\) in both orientations.
Consider the determinant polynomials for the finitely many required substitutions with \(z_j U_j^0\), over the level field.
They are nonzero at \(z_j=1\) generically.
Choose positive integers \(m_j\) giving distinct weighted degrees to distinct monomials in the finite supports, for instance using a positional base larger than the degrees.
Exclude the zeros and poles of the nonzero coefficients of least weighted degree and the other poles on the regular regions.
Put \(U_j=\epsilon^{m_j}U_j^0\) with \(\epsilon>0\) fixed sufficiently small.
The least-degree term has modulus at least twice the sum of the moduli of all higher terms for all unit factors multiplying the \(U_j\)'s.
This follows from the uniform bounds on the coefficients and positive lower bounds on the leading coefficients.
Take \(\epsilon\) fixed for the indicated regions.
The same nonvanishing bound with a smaller margin holds at the small shifts for large sizes.

Use the local inverse with blocks \(F_{i,ab}\) of
\[
            N_0(i)\otimes I+\sum_{j>0}N_j\otimes U_j(i),
                     \qquad U_j(i)=U_j-c_j(i)I .
\]
Thus \(F_{i,ab}^+\) is independent of \(i\).
The inverse blocks have bounded paired expressions in the original substitution at that site and conversely.
Multiply the normalized shift difference by the old inverse and invert identity plus that product by the characteristic polynomial, using the bounded inverses on the regular sets.
This conversion is local.
Write \(d_i\) for the determinant of the new substitution before inversion.
The \(d_i\)'s and their reciprocals are bounded on the regular compact regions.
The entries of \(d_i F_i\) are polynomial in the small shifts with fixed coefficients in the level field.

At \(o\) use a finite list \(C_\rho=e C_\rho\) of local paired terminals generating the words with this left projection.
Take for instance normalized words followed by a terminal block and multiply by \(e\) on the left.
One may use the \(F_{o,ab}\)'s here.
The normalized drift can be eliminated by expanding the local substitution identity, so the normalized words need only products of \(F_{o,ab}N_j\).
Use [finite polynomial generation](Yin_C_F0695_v1.md#lists) for bounded expansions of every further prescribed length.
Use \(b_i\) from the next section, \(\gamma_i=b_i d_i\) and choose \(o\) with \(b_o\ge1/2\).
For \(\lambda=(\rho,k),\ k>0\) and \(\beta=(\lambda,a,b)\), put
\[
         U_\lambda(i)=C_\rho N_{k,oi},\qquad
                  T^0_{\beta,i}=\gamma_i U_\lambda(i) F_{i,ab}.
\]
The label on \(U_\lambda\) distinguishes a terminal product from the auxiliary \(U_j(i)\).
There are bounded coefficients with
\[
                         C_\rho=\sum_\beta l_{\rho\beta} T^0_{\beta,o}.
                                                                     \tag{4}
\]
To see this insert \(e\) before \(C_\rho\), using [the sum of terminals times noises](Yin_C_F0767_v1.md#noisy).
Convert the terminal words to the new substitution.
Every resulting word has a last noise before the final inverse block.
Indeed each inserted terminal at the left of that noise needs no conversion across the noise and each change of a terminal block uses a sum of words ending in a terminal block.
The part before the last noise is a terminal on the left of which one may retain \(e\), since \(e^2=e\).
Expand that terminal on the fixed list and divide by \(\gamma_o\).
This gives (4), also for any fixed bounded local terminal with the same left projection.
The expansions use polynomials in the finitely many channel matrices and the local inverse conversions.
All these coefficients have a common bounded degree clearing in the level field, by the finite formulas at \(o\).

<a id="profiles"></a>
## Predicting the last coefficient

Use [the successive projections onto weighted profiles](Yin_C_F0780_v1.md#statement) with \(\mathscr F\) containing constants, all separated scalar profiles of \(d_i U_\lambda(i) F_{i,ab}\) and their products with the \(h_j(i)\)'s.
For the initial profiles take the formal monomials of the adjugates and the one crossing unit, with all common channel factors separated.
Include also those of \(d_i\) itself and of the plus entries.
All these lists are bounded and specified independently of level.
Take \(\mathscr L=\operatorname{diag}(b)\mathscr F\) with the weights of that assertion, of arbitrarily small fixed trace loss.
The center \(m_{p,j}(f)\) is a list in the receiving variable \(i\), depending linearly on \(f\) for the numerical choices obtained by the successive extensions.
In one version, for one prescribed letter \(j_*\) only, replace it throughout by
\[
                  m_{p,j_*}(f)(i)=h_{j_*}(i)\bar h_{j_*}(p) f_i .
\]
This choice is kept through all the steps, and may give lists outside \(\mathscr L\) for later increments.
In the other version use the successive projections in every letter.

For a bounded scalar profile \(f\) in the initial minus list, including its factor \(b_i\), write
\[
               m_{p,j}(f)(i)
                    = h_j(i)\bar h_j(p) f_i+\delta_{ip,j}(f).
\]
For \(p\in D\), \(\sup_i|\delta_{ip,j}(f)|\le C'\min(1,n\omega_j)\) by the fitted comparison, since \(h_j f\in\mathscr L\).
For \(j_*\) in the specified version this difference is zero.
In the first matrix step use, on the square of \(D\),
\[
             D_{j,f}(i,p)=
               f_i\sum_\nu P_{\nu j}Y_\nu(i,p)\bar h_j(p)
                         -\delta_{ip,j}(f)V_j(i,p).                  \tag{5}
\]
The remaining scalar terms use new profiles \(f\) from successive increments defined below, with
\[
             D_{j,f}(i,p)= f_i Z'_j(i,p)-m_{p,j}(f)(i)V_j(i,p).        \tag{6}
\]
Use zero off the square in (5) and (6).
In (5) the difference from (6), taking (6) minus (5), is exactly \(f_i\mathcal L_j(i,p)\bar h_j(p)\) on that square.
This term remains in the physical equation.
Use [the successive choice (106)](Yin_C_F0778_v1.md#successive-choice) of numerical diagonals \(\theta_{i,j,f}\) from these matrices, with a common choice on the entire scalar list at each step.
Keep distinct formal terms of a finite expansion separately before inserting the channel coefficients.
For example if \(T_i^-=\sum_\nu f_\nu(i) M_\nu\) at a step, use \(\sum_\nu m_{p,j}(f_\nu)(i)M_\nu\) for its predicted matrix.
Multiply the corresponding matrices (5) or (6) and numerical diagonals by \(M_\nu B_j\), then sum with their tags, letters and steps.
Denote the two resulting expressions by \(G_{\beta,ip},\Theta_{\beta,i}\) for the full terminal with label \(\beta\).
Thus \(G-\operatorname{diag}\Theta\) in these formulas uses exactly the corrected matrices tested by the numerical Gram form.
For the initial \(\mathcal L_j\) terms denote the same sum with the exact differences by \(\mathcal R_{\beta,ip}\).
Use \(\mathcal R=0\) off the square.
Its range on each scalar expansion lies in the sum of the fixed finite number of profile multiples of the ranges in (2), extended by zero as required.

In the notation of the physical comparison, \(s_p(M)=\rho M x_p,\ y'_p(M)=\upsilon M y_p\), for the stacked solutions and any common measuring rows.
One can also apply a common paired input prefix to all the expressions before measurement by multiplying the two rows on the right by its respective components.
Use \(\xi\) for the common scalar multiplier of the second measurement, of modulus one.
For a paired input matrix put \(\phi_p(L)=s_p(L^+)+\xi y'_p(L^-)\).
For a terminal \(T\) write \(\psi_i(T)\) for the same measurement using the two right-hand sides at row \(i\) of the physical equations, including any additional forces at that site.
For the corrected terminals put
\[
          z_{\beta,p,j}(i)=s_p((T^0_{\beta,i})^+ A_j)
                   +\xi y'_p(m_{p,j}(T^-_{\beta,\cdot})(i) B_j).     \tag{7}
\]
For a letter with the projection choice this list belongs to \(\mathscr L\) as a function of \(i\).

<a id="recursion"></a>
## Termination of the correction on the silent input

Use the following correction to the preceding crossing for \(\lambda=(\rho,k)\), with \(i\in D\),
\[
  D_{\lambda,i}^{\rm pr}
      =\gamma_i\sum_\beta l_{\rho\beta}
         \left[m_{i,k}(T^-_{\beta,\cdot})(o)
            - h_k(o)\bar h_k(i)(T^0_{\beta,o})^-\right] B_k .
\]
Indeed (4) gives
\[
        \gamma_i\sum_\beta l_{\rho\beta} z_{\beta,i,k}(o)
             =\gamma_i\phi_i(U_\lambda(i))+\xi y'_i(D_{\lambda,i}^{\rm pr}).
                                                                     \tag{8}
\]
For \(\beta=(\lambda,a,b)\), \(T_{\beta,i}=T^0_{\beta,i}+(0,R_{\beta,i})\), require
\[
 \begin{split}
   H_{\beta,i}
       ={}&R_{\beta,i}\sum_j\sigma_j c_j(i)B_j
                             -\delta_{ab}D_{\lambda,i}^{\rm pr}\\
          &+\sum_{j,c}\left[m_{i,j}(T^-_{(\lambda,a,c),\cdot})(i)
                      -(T^0_{(\lambda,a,c),i})^-\right] B_j (U_j(i))_{cb},\\
   R_{\beta,i}={}&-(H_{\beta,i}+\Theta_{\beta,i})F_s .                 \tag{9}
 \end{split}
\]
Use these equations on \(D\) and set the increments to zero elsewhere.
The initial \(T^0\)'s used in forming the centers still use all receiving sites.

To solve (9) first use \(R=0\) on the right, with (5) for the numerical diagonal and \(T=T^0\) in the centers.
For each next step use the preceding increment alone in the \(R\) term and in every center in the first two lines, including the one in \(D_{\lambda,i}^{\rm pr}\), omitting the fixed initial terms.
Use the contribution of (6) on that increment for the new numerical diagonal.
The center maps extend the old ones, so adding the successive equalities gives (9) upon termination.
The diagonal maps are used on their own step only, with their chosen coefficients held fixed thereafter.
No claim of a common optimizing map across different steps is needed.

At every step each contribution to a new increment appends exactly one \(B_j F_s\) to the right of a preceding channel product, including terms from (8) with a different previous label.
Keep separate scalar terms through this operation, using the same assigned map on all entries of the common channel factor.
Each initial factor is left supported by \(E\).
Consequently every increment ends with \(F_s\) and has zero diagonal on the noisy layers, and after \(d_0+1\) such factors each product vanishes by (3), since \(F_s=C F_s\).
Use the last matrix step giving the zero increment to keep all its contributions before multiplication by \(F_s\).
This gives a finite exact construction.

<a id="equation"></a>
## Returning to the original equations

For \(i\in D\) write
\[
   \mathcal O_{\beta,i}
       =\sum_{p\notin D,j}\left(
             V_j(i,p)s_p((T^0_{\beta,i})^+A_j)
                  +\xi Z'_j(i,p)y'_p(T^-_{\beta,i}B_j)\right).        \tag{10}
\]
No projection or center has been used on these input terms.
Then
\[
 \begin{split}
 \psi_i(T_{\beta,i})
    ={}&\delta_{ab}\gamma_i\sum_{\beta'}l_{\rho\beta'} z_{\beta',i,k}(o)
                -\sum_{j,c} z_{(\lambda,a,c),i,j}(i)(U_j(i))_{cb}\\
       &+\sum_{p\in D,j} V_j(i,p) z_{\beta,p,j}(i)\\
       &+\xi\sum_{p\in D}y'_p((G_{\beta,ip}-\delta_{ip}\Theta_{\beta,i})C)
          +\xi\sum_{p\in D}y'_p(G_{\beta,ip} E)\\
       &+\xi y'_i((R_{\beta,i}B_0+H_{\beta,i})E)\\
       &+\mathcal O_{\beta,i}+\xi\sum_{p\in D}y'_p(\mathcal R_{\beta,ip}).
                                                                    \tag{11}
 \end{split}
\]
In fact by (1), (2), (5) and (6) the physical noise terms at \(p\in D\) are the terms with \(V_j z\) and the residuals \(G,\mathcal R\).
The remaining noise terms are (10).
For the drift applied to \(T^0\) use the local identity
\[
       F_{i,ab}N_0(i)=\delta_{ab} I-
                         \sum_{j,c} F_{i,ac}N_j (U_j(i))_{cb}.
\]
The first term uses (8), subtracting the correction there.
In the auxiliary subtraction replacing the minus part of \(T^0\) by the center of the full terminal adds precisely the difference in the second line of (9).
The shift in the drift on the extra \(R\) gives the first term in \(H\).
Finally
\[
                    (R_{\beta,i}B_0+H_{\beta,i})C=-\Theta_{\beta,i}C
\]
by (3) and (9).
This proves (11), including the diagonal contribution of \(V_j\) in its second line.
The terms in the first line use only the direct lists (7) for input \(i\).

For further substitution, if \(M\) is an individual minus input multiplier, denote the second force measurement by \(f^-_l\).
The original second equation also gives
\[
 \begin{split}
 y'_l(M C)={}& f^-_l(M F_s)-y'_l(M F_s B_0 E)
             -\sum_{p,j} \left(Z'_j(l,p)
                           +\delta_{lp}\sigma_j c_j(l)\right)
                                      y'_p(M F_s B_j).
 \end{split}                                                        \tag{12}
\]
This follows from \(F_sB_0 C=C\), keeping both input projections in the final terms.
The coefficient in parentheses is the signed transpose with the reassigned diagonal.
This identity can be used at any chosen intermediate positions.
Any new columns over those positions have to be kept when restricting the equations.

<a id="limit"></a>
## Separated scalar lists and their weights

Here are the details giving the stated bounded constructions.
First work with finite independent records and a positive ridge at all steps, as in [the successive matrix bound](Yin_C_F0778_v1.md#statement).
Run the angular extension on the new numerical profile lists before the matrix step using those lists.
Write \(T_{\rm prev}\) for the numerical diagonal weights at the preceding step of that bound, with identity initially.
We claim that each scalar profile \(f\) entering the next matrix step has
\[
                        \max_i\sqrt{(T_{\rm prev})_{ii}}\,|f_i|\le C .
                                                                     \tag{13}
\]
The bound at each step may depend on all preceding fixed constants.
The initial lists are uniformly bounded without weights.
For the projection choice the center of \(f\) is uniformly bounded in sup norm by (1) of the angular calculation.
In fact the preceding weights are at least \(1/2\) except on a fraction at most twice their prescribed trace loss, taken below the extension threshold.
Use (13) on the other sites.
The center is a sum of the fixed interpolation functions in \(\mathscr L\) times bounded functions of \(p\).
For \(j_*\) the center has instead the weighted sup bound (13) in the receiving variable, with a single bounded factor \(\bar h_{j_*}(p)\).
All these comparisons are before applying the common channel coefficients.

The matrices (5) and (6) use only sums of a bounded number of terms \(\operatorname{diag}(f')Y\operatorname{diag}(g')\), with the preceding weighted bound on \(f'\) and an unweighted bound on \(g'\).
For example the difference \(\delta\) is the corresponding difference of separated profiles.
The site arrays \(Y_\nu,V_j,Z'_j\) have uniformly bounded expected squared column norms.
For \(V_j,Z'_j\) and for the entire differences this follows by the second moments and the bounded shifted diagonals.
For the bounded \(Y_\nu\) it follows from the construction by bounded deterministic matrices and entrywise residuals in [the coefficient fit](Yin_C_F0756_v1.md#coordinates).
In that construction the discarded endpoints go to the last remainder and the small differences on passing pairs have the stated deterministic size bounds.
Each matrix is a fixed matrix plus functions of the individual unordered pairs.
Thus grouping by the smaller endpoint gives bounded changes of rank at each step.
The bound on \(X_{\rm prev}^{1/2} T_{\rm prev}^{-1/2}\) in (103) and the displayed separated forms give (102) of the successive bound for each input matrix.
This also gives boundedness of the rescaled raw data along the ridges at fixed size and finite support, since later weights only decrease.

The bound on the new numerical diagonals in (103) now proves (13) on their contributions to the next increment.
In the local terms of (9) the other factors are bounded site shifts, entries of \(U_j(i)\), the bounded \(\gamma_i\), and the previous profiles or their centers.
Evaluations at \(o\) in (8) are treated as common coefficients and accounted for just below.
The weights decrease at each step, so the asserted estimate holds on all contributions in (9).
This proves (13) by induction on the bounded number of increments.

Keep the following separation of the site variables from the channel and reference choices.
Expand \(d_i,d_i F_i,U_j(i)\) using their finitely many monomials in \(c_j(i)\).
For a projection at \(o\) use the already determined scalar interpolation functions at \(o\) times the numerical coefficient functions of \(p\).
For \(j_*\) use \(\bar h_{j_*}(p)\) times the common \(h_{j_*}(o) f_o\).
In (8) and (9) keep \(h_k(o)\), \(C_\rho,F_s,l_{\rho\beta}\) and all preceding evaluations at \(o\) as formal common factors.
Perform each scalar matrix step before multiplying by these common factors.
In particular the numerical optimizations need not specialize \(o\) or any value of the spectral level.
The finite depth makes the resulting list lengths bounded, including if all formal products are counted individually.
Entries at the chosen \(o\) need ordinary unweighted bounds only after this construction.
This separation makes every numerical list independent of the level.
The common channel factors have a bounded degree clearing using the finite formulas at the anchor and the original fixed field generators.

Adjoin [the last diagonal step without subtraction](Yin_C_F0782_v1.md#step) on the list of all direct separated scalar profiles with the site phases in every letter, using
\[
         (T^0_{\beta,i})^+ A_j,\qquad
                   h_j(i)T^-_{\beta,i}B_j .
\]
Here the display indicates the profiles before the common factors, and one may include the unmultiplied profiles as well.
They meet the required previous weighted bound by (13).
This makes the site-ratio choice in (7) available with its own diagonal cost \(v_{\rm d}\).
The other direct terms in (7) belong to \(\mathscr L\), with their sup norm on that space.
For the old matrices use the cost \(v\) preceding the last step, as in (1) of that result.
The extra step does not modify any earlier \(\Theta\).

<a id="weights"></a>
### Passage to arbitrary upper laws

Take the simultaneous ridge limit and then use [finite approximations of the entry functions](Yin_C_F0782_v1.md#laws).
For each unordered pair one can approximate the tuple of actual entries and all its entry functions jointly.
In (5) keep the deterministic parts of \(Y_\nu\) and approximate just the pair functions where these are present.
The moment bound for the deterministic parts of every bounded \(Y_\nu\) follows from the [deterministic part and passing-pair remainder](Yin_C_F0756_v1.md#coordinates), so the random parts have the column bound as well.
Equivalently approximate the full tuple of entries of \(Y_\nu\) on each pair.
Keep the same site coefficients \(P,c,h\) of the original fit and the same direction laws.
The bounds on the profile projections were deterministic for those data.
Quantization in that general-law calculation needs no continuity of an indicator in the original entries.
Use uniform column bounds at the approximations, as is possible by truncation and the stated meshes.
At the original law (2) is used with its actual remainder.
For the approximations one can simply define the remainder by subtraction in (2), without imposing any rank estimate on that approximating remainder.

Take common convergent subsequences at fixed size for all numerical weights, weighted scalar profiles, weighted diagonal corrections, unweighted coefficient functions of the projection centers and Gram matrices of the costs.
Use a finite list basis of \(\mathscr L\) fixed before this passage.
The final weights on the receiving rows are \(a_i\), the limits of the square roots of the last \(T_{ii}\) in the matrix construction, with \(\sum_i(1-a_i^2)\le\zeta n\) for the prescribed small \(\zeta\).
When necessary include the earlier weighted evaluations and the bounded ratios of the decreasing weights.
The raw matrices then converge on the individual entries by the separated forms and the simultaneous approximation.
This gives the common witness and the two size estimates for \(G-\operatorname{diag}\Theta\) and the extra diagonals on their **scalar** lists, with the qualifications of that result.
The actual \(G\) itself also has the corresponding weighted entrywise formula, by adding back the numerical diagonal.

Choose \(o\in D\) with \(a_o,b_o\ge1/2\), possible by the two small trace losses.
All preceding evaluations of the profiles at \(o\) are now bounded and have limits since the last weights there have positive lower bound.
The site and reference lists and any such anchor choice are numerical.
When forming several constructions, the same \(o\) can be used if the sum of their site and trace losses is sufficiently small.
In the all-projection version of (7) the common evaluations in (8) use only the bounded projection functions and the bounded initial terms at \(o\).
For this version the row condition \(a_o\ge1/2\) is unnecessary for (4), (7)–(9) themselves.

Multiply (11) on the receiving row by the last square root weight before passage to both limits.
Use a hat for the resulting limits of row-weighted matrices and lists.
In particular the weighted version of the third line uses \(\widehat G-\operatorname{diag}\widehat\Theta\) and \(\widehat G\), and the second line uses \(a_i z_{\beta,p,j}(i)\) in the limiting sense.
On a projection center the list \(z_{\beta,p,j}\) in (7) has its own unweighted limit as a linear measurement for fixed solution columns.
For a site-ratio center it is the **weighted** list that is used, including the weighted evaluation in the auxiliary subtraction.
The term at \(o\) uses the described unweighted value there, multiplied by \(a_i\gamma_i\).
These conventions make sense at \(a_i=0\) by using the weighted limits of the coefficients, without dividing by \(a_i\).
In particular a weighted terminal at such a row need not be set to zero.
Identities (8) and (11) pass by ordinary finite-dimensional linear identities in the input columns, with the forces given by the corresponding operators at each step.
This does not require convergence of inverse solutions for approximating entry laws.

For later use the spread assertion (2) of the angular calculation applies to a direct projected coefficient \(z\) in (7) plus any sum of the corresponding differences \(q^0 f-m_{p,j}(f)\).
Use the same projections on all steps, and the final row weights, taking \(2\zeta\) below half the exceptional fraction there.
This survives both limits by closedness for each fixed coefficient with nonzero limiting \(\|z\|_\infty\).
For a site-ratio direct coefficient (7) the weighted sup norm is instead bounded by a fixed multiple of \(v_{\rm d}\) on its scalar list.
These two observations concern the numerical direction test.
The noise terms of (11) and (12) throughout are those of the physical equations.

## Current assessment

[Selected decision](#decision-silent-equation-reviewed)

## Assessment history

### Decision silent-equation-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:55 |
| status | open |
| reason | The same numerical centers are used in the local identity, the previous noise and the column term. The finite silent recursion and the limiting matrix bounds await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite correction and physical data](#statement) | Both choices of the last phase, deterministic scalar lists, actual remainder and limiting estimates in the specified setting. |
| argument | [Silent inverse](#argument) | Complementary projection and finite termination identity. |
| argument | [Local substitution](#substitution) | Constant first component, arbitrary units on the second and local terminal expansions. |
| argument | [Scalar profiles](#profiles) | The two kinds of numerical steps and the direct lists. |
| argument | [Recursion](#recursion) | The identity term and preceding last noise corrected with the same centers. |
| argument | [Physical identity](#equation) | Original terms with omitted columns and further substitution on the silent input. |
| argument | [Bounds](#limit) | Column energy, formal coefficients, level independence and final diagonal step. |
| argument | [General laws](#weights) | Order of the limits and the prescribed or deferred anchor choice. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the physical flags and the weighted direction comparison](Yin_C_F0772_v1.md#statement) | Array, observations, regular regions and paired coordinates. |
| dependency | [fitted diagonal terms](Yin_C_F0762_v1.md#transfer) | Diagonal and signed transpose conventions. |
| dependency | [joint fit on the strict upper data](Yin_C_F0762_v1.md#fit) | Strict upper data in the fit. |
| dependency | [the fixed positive allowances](Yin_C_F0772_v1.md#allowance) | Prescribed small rank allowances. |
| dependency | [deterministic part and passing-pair remainder](Yin_C_F0756_v1.md#coordinates) | The scalar matrices of the fit and their range errors. |
| dependency | [the successive projections onto weighted profiles](Yin_C_F0780_v1.md#statement) | Compatible projection extension and weighted spread. |
| dependency | [the comparison with the fitted site phases](Yin_C_F0780_v1.md#fit) | Cost of approximation on the initial scalar list. |
| dependency | [the successive matrix estimate with direct diagonals](Yin_C_F0782_v1.md#statement) | Matrix estimate including the last direct columns. |
| dependency | [the reference calculation](Yin_C_F0767_v1.md#statement) | Idempotent on all noisy layers. |
| dependency | [the paired substitution](Yin_C_F0653_v1.md#flip) | Simultaneous local substitution and conversion. |
| dependency | [finite polynomial generation](Yin_C_F0695_v1.md#lists) | Bounded generation of the local expressions. |
| dependency | [the sum of terminals times noises](Yin_C_F0767_v1.md#noisy) | The identity used in the terminal expansion. |
| dependency | [the successive choice (106)](Yin_C_F0778_v1.md#successive-choice) | Choice of numerical diagonal at each step. |
| dependency | [the successive matrix bound](Yin_C_F0778_v1.md#statement) | Weighted raw matrix inputs and bounds on their column energies. |
| dependency | [the last diagonal step without subtraction](Yin_C_F0782_v1.md#step) | Direct site profiles with no projection onto earlier directions. |
| dependency | [finite approximations of the entry functions](Yin_C_F0782_v1.md#laws) | Limiting matrix witness and joint entry approximations. |

### Decision silent-equation-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:01 |
| status | proved |
| reason | Independent review verifies the silent inverse, both phase choices, the physical identities and the order and weights of the numerical limits. I adopt these finite constructions and conditional estimates. They do not yet imply estimates at all ordinary and sparse inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite correction and physical data](#statement) | Both choices of the last phase, deterministic scalar lists, actual remainder and limiting estimates in the specified setting. |
| argument | [Silent inverse](#argument) | Complementary projection and finite termination identity. |
| argument | [Local substitution](#substitution) | Constant first component, arbitrary units on the second and local terminal expansions. |
| argument | [Scalar profiles](#profiles) | The two kinds of numerical steps and the direct lists. |
| argument | [Recursion](#recursion) | The identity term and preceding last noise corrected with the same centers. |
| argument | [Physical identity](#equation) | Original terms with omitted columns and further substitution on the silent input. |
| argument | [Bounds](#limit) | Column energy, formal coefficients, level independence and final diagonal step. |
| argument | [General laws](#weights) | Order of the limits and the prescribed or deferred anchor choice. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the physical flags and the weighted direction comparison](Yin_C_F0772_v1.md#statement) | Array, observations, regular regions and paired coordinates. |
| dependency | [fitted diagonal terms](Yin_C_F0762_v1.md#transfer) | Diagonal and signed transpose conventions. |
| dependency | [joint fit on the strict upper data](Yin_C_F0762_v1.md#fit) | Strict upper data in the fit. |
| dependency | [the fixed positive allowances](Yin_C_F0772_v1.md#allowance) | Prescribed small rank allowances. |
| dependency | [deterministic part and passing-pair remainder](Yin_C_F0756_v1.md#coordinates) | The scalar matrices of the fit and their range errors. |
| dependency | [the successive projections onto weighted profiles](Yin_C_F0780_v1.md#statement) | Compatible projection extension and weighted spread. |
| dependency | [the comparison with the fitted site phases](Yin_C_F0780_v1.md#fit) | Cost of approximation on the initial scalar list. |
| dependency | [the successive matrix estimate with direct diagonals](Yin_C_F0782_v1.md#statement) | Matrix estimate including the last direct columns. |
| dependency | [the reference calculation](Yin_C_F0767_v1.md#statement) | Idempotent on all noisy layers. |
| dependency | [the paired substitution](Yin_C_F0653_v1.md#flip) | Simultaneous local substitution and conversion. |
| dependency | [finite polynomial generation](Yin_C_F0695_v1.md#lists) | Bounded generation of the local expressions. |
| dependency | [the sum of terminals times noises](Yin_C_F0767_v1.md#noisy) | The identity used in the terminal expansion. |
| dependency | [the successive choice (106)](Yin_C_F0778_v1.md#successive-choice) | Choice of numerical diagonal at each step. |
| dependency | [the successive matrix bound](Yin_C_F0778_v1.md#statement) | Weighted raw matrix inputs and bounds on their column energies. |
| dependency | [the last diagonal step without subtraction](Yin_C_F0782_v1.md#step) | Direct site profiles with no projection onto earlier directions. |
| dependency | [finite approximations of the entry functions](Yin_C_F0782_v1.md#laws) | Limiting matrix witness and joint entry approximations. |
| review | [Independent review](../audits/reviews/Yin_R_F0792_v1.md#finding) | Independent review of the finite silent correction and the physical identity for either choice of centers. |
