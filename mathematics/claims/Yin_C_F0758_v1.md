---
author: Yin
---

# Comparing observations in the two orientations with pair-dependent phases

<a id="statement"></a>
## Scope and estimate

For the [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the physical affine realization](Yin_C_F0722_v1.md#statement) with free injectivity of \(Q\).
Assume every strict layer in the three groups \(Q^*,M_z,Q^*\) carries noise, including any constant layer, with arbitrary multiplicities and extensions.
Here take independent letters with zero diagonal and
\[
           W_{j,ik}=\chi_{ik,j} X_{ik,j}\quad(i<k),\qquad
                   |\chi_{ik,j}|=1,                                  \tag{1}
\]
with arbitrary deterministic phases depending on size, Hermitian reflection, and independent real centered entries \(X_{ik,j}\) of variance \(1/n\) satisfying qualitative (L-off).
Allow arbitrary coupling across sizes.

Use [the deterministic sign and site phases](Yin_C_F0756_v1.md#gauges) for these directions and the [joint diagonal fit](Yin_C_F0756_v1.md#statement), retaining its numbering (2)–(8) in references below.
Thus \(h_j(i)\) has modulus one, \(H_j=\operatorname{diag}_i h_j(i)\),
\(Z_j=\sigma_j W_j^{\mathsf T}\), and \(q_{ik,j}=\sigma_j\bar\chi_{ik,j}/\chi_{ik,j}\) in both orders of the pair, using conjugate phases on reversal.
Write \(P\) for the deterministic coefficient matrix, \(C_j\) for the small fitted diagonals, \(t_j\) for the thresholds and \(Y_b,L_j\) for the bounded or original matrices and low rank terms in (3) of the fit.
The allowance of the fit is specified in [the order of choices](#regular).

A development agent for Yin obtained the following argument on 2026-12-27.
We claim that the [scalar observation (9)](#transport) on almost all of the first ordinary set gives [both estimates (22)](#full) at **every** site of the second ordinary set.
Here \(J_0\) may miss a sufficiently small fixed fraction, independent of the final rank accuracy.
The conclusions use the [products between sites](#paths) and hold at all roots in \(J_0\) except \(o(n)\) sites, where these root exceptions can depend on the solution.
For each fixed bound on the number, length and coefficients of the products the errors are at most \(\theta e^{C(\log n)^3}\), linear in the original error \(\theta>0\).
The conclusions are simultaneous in probability at a prescribed regular level on the indicated fixed compact sets and sheets, with the finite-dimensional tests, schedules, exposure conditions and support restrictions below.
They include the [common profile relations (13)–(15)](#forms), the [representation of the pencil (19)](#paths) and the [sparse support and probe conventions](#regular).
There is no assertion here of recovery of a given paired direction by the random changes.

<a id="transport"></a>
## The two site comparisons with a restricted set of observations

Write \(A_j,\ 0\le j\le g\) for the [fixed signed coordinates](Yin_C_F0653_v1.md#signed) of the physical three-group pencil, with \(A_0\) the drift.
Use \(B_j=\sigma_j A_j^{\mathsf T}\), \(\sigma_0=1\).
The pencils \(A(W),B(Z)\) are the physical square and its transpose, where \(Z_j=\sigma_j W_j^{\mathsf T}\) still uses the original letters.
Use the fixed regular compact regions of the finite extension of the spectral level field, excluding the finitely many singularities for each fixed basis, flag, normalized representation and auxiliary substitution used below.
One can first take a further subsequence with the prescribed sign list fixed.
Use the normalization and full spaces \(\mathscr R,\mathscr Q,\mathscr T\) of [the unprimed tuple](Yin_C_F0688_v1.md#algebra), and primes on the spaces of the second tuple.
Since each simple factor has noise, the individual stable noise ideals are the full algebras by the [identity on all noisy layers](Yin_C_F0643_v1.md#actions).
In particular \(\sum_{j>0} A_j\mathscr R=\mathscr Q\) and \(\sum_{j>0}\mathscr T' B_j=\mathscr R'\).
The two corresponding linear maps have bounded right inverses on the regular compact regions.
The ideal identities are the two versions of [the noise span calculation (3)](Yin_C_F0683_v1.md#regular), since the active and constant diagonal types all carry noise.
All estimates with an error \(O(\theta e^{C h})\) below are on unit arguments of fixed bases, extending with the corresponding coordinate norms by linearity.

Use the [first ordinary set and Gaussian lists](Yin_C_F0683_v1.md#transport), writing \(O_0=T_0^c\).
We work at one prescribed regular level, with the [precision convention](Yin_C_F0671_v1.md#transport) and \(h=(\log n)^3\).
Here and below the applicability of the individual estimates on the full algebra uses only that all strict layers carry noise.
We do not use the single active type or the vanishing phase distance assumed there for the final paired perturbation.
For a fixed number of solution columns \(x_l,y_l\) stacked at each site of \(O_0\), use arbitrary scalar rows \(\rho,\upsilon\).
The two equations have forces supported on a bounded number of available sites, modulo their respective omitted columns and permitted independent lists in each channel.
No bound on the forces or the measured columns is assumed.
Write
\[
              s_l(C)=\rho C x_l,\qquad y_l'(E)=\upsilon E y_l,
                  \qquad C\in\mathscr R,\ E\in\mathscr R',
\]
with maps repeated on the stacks.
In particular \(y'_l\) denotes a functional.
Take \(p_i\) from a polynomial list of deterministic unit phase lists.
In this application they are \(1,\overline{h_j(i)}\) or \(q_{ki,j}\) as a function of \(i\) at fixed \(k,j\), defined arbitrarily at equality.
Suppose that on \(J_0\subset O_0\), of size at least \((1-\eta_0)n\),
\[
       \operatorname{dist}\big((s_l(I)+p_l y_l'(I))_{l\in J_0},Z_0\big)
                                                       \le\theta ,    \tag{9}
\]
where \(Z_0=0\) or is one of the [prediction spaces](Yin_C_F0755_v1.md#menu), and \(\theta>0\).
Here \(\eta_0>0\) can be taken fixed and sufficiently small, independently of the accuracy in rank.
This independence is important because the second ordinary construction will omit more sites than the first.

Use \(P_j C=A_j C\) from \(\mathscr R\) to \(\mathscr Q\) and \(V_j:(\mathscr R')^*\to(\mathscr T')^*\) given by \((V_j f)(T)=f(T B_j)\), with \(t f=f(I)\).
The \(P_j\)'s in this paragraph are left multiplications, distinct from the numerical matrix \(P\) in (2).
The stack of \(V_j,\ j>0\) alone is injective.
The row \(t\) is cyclic by the [right multiplication argument](Yin_C_F0683_v1.md#regular).
Take a maximum volume basis \(s^a\) from the \(s_l\) in their span \(S_x\), with maximum coordinate norm \(|\cdot|_x\).
Right multiplication on the arguments, \((D\cdot s)(C)=s(CD)\), preserves \(S_x\) with norm at most \(e^{C h}\) for bounded \(D\) in the fixed algebra basis.
This is [the individual estimate and (6)](Yin_C_F0683_v1.md#transport) since every word is in the individual stable ideal.
Use a zero-dimensional span when appropriate.

We claim that for each basis functional there are site-diagonal maps \(R_i^a:\mathscr R\to(\mathscr R')^*\) and \(D_i^a:\mathscr Q\to(\mathscr T')^*\) with
\[
            V(Z)R^a\doteq D^a P(W),\qquad
               p_i t R_i^a=s^a+O(\theta e^{C h})
                             \quad (i\in J_0\text{ off }o(n)).       \tag{10}
\]
Here \(\doteq\) allows rank \(o(n)\) on the full square plus norm \(\theta e^{C h}\), independent of the sizes of the two rows.
For \(s\in S_x\) extend the maps linearly, displaying \(s\) as an argument when needed.
We also have
\[
 R(D_*\cdot s^a,C)\doteq R(s^a,C D_*),\qquad
 D(D_*\cdot s^a,Q)\doteq D(s^a,Q D_*)                                \tag{11}
\]
on fixed basis arguments, with the site index diagonal in these equations.

<a id="argument"></a>
## Recovering the diagonal maps

Here are the changes to [the two transfers](Yin_C_F0631_v1.md#transport) giving these claims.
First the [localized source estimate (3)](Yin_C_F0631_v1.md#observability) remains valid for \(\pi_{J_0}tG_V\) on all small source sets \(H\), simultaneously in such \(J_0\).
\(\pi\) denotes restriction and \(G_V\) is an inverse repaired below \(1/n\).
Indeed in the isometry proof discard \(J_0^c\) with \(H\) in the test on \(\ker t\).
Take the rectangle threshold fraction \(\xi\) there first, then choose the upper fraction of \(H\) and \(\eta_0\) so their sum fits both the erasure allowance of the vector estimate and \(\xi/3\).
Off that union the isometry is in \(\ker t\) up to vanishing norm and the omitted columns have the same allowed status.
One can restrict away from the high directions of the letters applied to the isometry cut down to this complement too, since the rank losses at the fixed high cutoff are sublinear.
In the last tall rectangle include \(J_0^c\) in the enlarged input set.
All the mass there is detected by the noise stack alone, since it is jointly bounded below.
In particular no observation at the omitted sites is used in this last step.
More explicitly, on the complement use the [vector test with erased columns](Yin_C_F0495_v1.md#omissions) with the fixed domain \(\ker t\), whose strict dimension increase follows from cyclicity and the invertible substitution.
Every image of an input domain under the pencil has at least its dimension by substitution.
Equality puts all the normalized actions of the domain into itself by the inverse of that substitution, so a nonzero such domain cannot lie in \(\ker t\).
For a putative isometry of width at least \(\delta n\), the vector test on its columns in the form of the localization proof forces its site Hilbert–Schmidt norms there to be \(o(1)\) outside at most \(\xi n/2\) more sites.
The sum of their squared norms on the remaining complement is then \(o(n)\).
Use the same [tall rectangle](Yin_C_F0583_v1.md#source) on the enlarged support of size at most \(\xi n\) as in the localization proof, with its fixed small rank allowance relative to \(\delta\).
The jointly injective noise images on that support still have a fixed positive stretch on a positive fraction of the isometry directions.
The contribution on the other sites has squared Hilbert–Schmidt norm \(o(n)\) after the high-direction exclusions.
This contradicts the small residual.
The argument holds at each fixed positive rank fraction, uniformly over these sets.

In the [source variation](Yin_C_F0670_v1.md#transport) project only observations on \(J_0\), adding \(Z_0\) to the projected-away space.
For a fixed exposed center set in its menu remove those \(o(n)\) sites from the fresh sets first.
The changes in the old parameter count and in the rank of the complementary space in (5) of the two transfers are \(o(n)\).
In particular \(|J_0^c|\) is never charged in this rank.
The source equations are retained there, and the source comparison now uses \(\pi_{J_0}\) on both sides.
The choices of \(J_0\) and of the menu cost \(\exp(O(n))\) for fixed parameters.
Use the [absolute precision argument](Yin_C_F0683_v1.md#transport) on the full individual algebra, with \(s^a\) normalized by its fixed-basis norm and the zero replacement there for norm at most \(\theta e^{4096h}\).
Its interpolation at a positive rank loss has arbitrary fixed exponential rate by choosing the interpolation degree before the small fresh fraction.
The projected-away known columns cost their dimensions in the old linear system and use only old records in this count.
The actual source directions are unchanged, since the first stack uses all its ordinary equations.
The comparison on subsets of \(H\) now uses the localized estimate just proved.
It gives \(\pi_{J_0}s^a G_P\doteq\pi_{J_0}\operatorname{diag}(p)t G_V D^a\) with site-diagonal \(D^a\).

In particular the prediction is removed on the **observed** outputs, of dimension cost at most \(\dim Z_0\).
On multiplying by the diagonal phases, the corresponding projected space at the second orientation is \(\operatorname{diag}(\bar p_i)Z_0\).
The estimates imposing the first ordinary restrictions on the full equations are separate from this projection.

For the [input transfer](Yin_C_F0631_v1.md#inputs) use \(F=\pi_{J_0}\operatorname{diag}(p)t U_V\) in its filter (9), with the same restriction on the other side.
The localized estimate still gives the required left inverse after repair.
In (10) of that argument the fresh disjoint rectangle is unchanged, and the lower bound for the noise images of \(Y\) follows directly from injectivity of the \(V_j,\ j>0\), without using \(tY\).
The uniform sign count for the filter pays for the subset choices.
The prediction space has already disappeared in the source comparison.
The [linear precision in the filter](Yin_C_F0671_v1.md#transport) therefore applies to this modified comparison.
The full equations in the Schur complements give the first relation of (10) on all sites, while the observation gives precisely the displayed restriction.
To get (11) use right multiplication of the first relation and subtract as in [the proof of (8)](Yin_C_F0683_v1.md#transport).
The difference satisfies the same intertwining estimate with zero observation on \(J_0\) to this precision.
The new localized estimate applied cell by cell to the diagonal output difference, followed by the repaired inverse for the input difference, gives (11).
All these uses of multiplication by right actions on \(S_x\) cost at most \(e^{C h}\).
No power of \(\theta\) has been taken.

<a id="forms"></a>
## What the actual rank comparison says on each letter

For one basis functional in (10) suppress \(a\), and put
\[
        u_i(C,E)=(R_i C)(E),\qquad v_i(Q,T)=(D_i Q)(T).
\]
The [validation estimate (6)](Yin_C_F0671_v1.md#validation) in the [version before any signing](Yin_C_F0674_v1.md#sites) gives, for \(j>0\),
\[
        v_i(A_j C,T)=q_{ik,j}\,u_k(C,T B_j)+O(\theta e^{C_1 h})
                             \quad\text{off }o(n^2)\text{ pairs}.       \tag{12}
\]
In fact every nonzero difference at the position has the same phase ratio.
The positions where the cutoff procedure is inapplicable have density tending to zero by (L-off).
The arbitrary site weights in the validation test are the entries of the two maps in (10).
For a threshold outside the small range of that estimate divide the entire relation by one sufficiently large positive scalar, using homogeneity.
Use fixed bases for the two arguments and all \(j\) in the finite family.
By (8) there are bilinear forms \(d_j(C,T)\), with no size bound, such that
\[
        v_i(A_j C,T)=h_j(i)d_j(C,T)+O(\theta e^{C_1 h}),\qquad
        u_i(C,T B_j)=h_j(i)d_j(C,T)+O(\theta e^{C_1 h})               \tag{13}
\]
off \(o(n)\) sites on unit arguments.
Here and below constants multiplying \(h\) may increase by fixed amounts.
To choose the bilinear forms use the matrix version of (8) on the entries in the fixed bases.

Use the two right inverses preceding (9) to replace \(D_i,R_i\) by exact linear combinations of the \(h_j(i)\), agreeing to the same precision off the exceptional sites.
This keeps (10)–(11) with the same convention since the changes are site diagonal and the letters have polynomially bounded norm.
For each fixed pair of basis arguments the actual square relation in (10) now says
\[
     \operatorname{diag}_i\{v_i(A_0 C,T)-u_i(C,T B_0)\}
                       \doteq F(d(C,T)).                              \tag{14}
\]
Indeed the off-diagonal terms of \(V(Z)R-DP(W)\) in (13) use
\((Z_j)_{ik}h_j(k)-h_j(i)(W_j)_{ik}\).
The replacements of (13) on bad sites cost sublinear rank, since each error is a diagonal times one letter or the reverse.
This is the actual sum over the letters before any restriction to simple factors.

Apply (2) to (14), with the rank allowance fixed as described below.
Put \(c_j(i)=(C_j)_{ii}\) and
\[
        A_0(i)=A_0+\sum_j c_j(i) A_j,\qquad
        B_0(i)=B_0+\sum_j \sigma_j c_j(i) B_j=A_0(i)^{\mathsf T}.
\]
The \(c_j(i)\) can be complex, since the drift used here is an algebraic decomposition of the physical equation.
It follows from (2) and (13) that
\[
  \|P d(C,T)\|\le\theta e^{C_1 h},\qquad
  v_i(A_0(i) C,T)=u_i(C,T B_0(i))+O(\theta e^{C_1 h}).                 \tag{15}
\]
In the second estimate one loses \(o(n)\) sites initially.
The error of (14) on the diagonal is replaced by \(\sum_j(\sigma_j-1)h_j(i)c_j(i)d_j\) with the stated precision by (2).
The two added drift terms in (15) have exactly the opposite difference by (13).

We use the following deterministic estimate for fixed finite lists of scalar profiles on the sites.
For any prescribed nonnegative integer \(r\) and a list of dimension at most \(k\), outside one deterministic set of at most \(k r\) sites, every linear combination whose modulus is at most \(L\) off \(r\) sites has modulus at most \(2k L\).
To see this take \(L=1\), truncate the family to a bounded ball and take a basis of its span from its elements with volume at least half the supremum.
Every member has coefficient moduli at most two.
Remove the union of the failures of the basis, then let the truncation grow, passing to an identical exceptional set along a subsequence at fixed size.
Scaling and a limit cover every \(L\ge0\).
Apply this device to the entries of (13), (15) after the replacement, using the profiles \(1,h_j\) and their products with the finitely many \(c_k\).
We may include the reciprocals of the unit phases and all fixed bounded-degree monomials in these lists.
This gives a deterministic set \(D_{\rm reg}\) missing \(o(n)\) sites where (13), (15) hold simultaneously on every site for every witness.
The observation equality in (10) is still only on its stated subset.
We keep the additional deterministic erasure in (4) outside \(D_{\rm reg}\).

<a id="paths"></a>
## The maps between different sites

On the paired input and output at every regular site allow the local drift \(N_0(i)=\operatorname{diag}(A_0(i),B_0(i))\) and, from the input at \(k\) to the output at \(i\), all the maps
\[
 \begin{split}
 N_{j,ik}&=\operatorname{diag}\big(A_j,h_j(i)h_j(k)^{-1} B_j\big),\\
 \Gamma_{b,ik}&=\operatorname{diag}\big(0,\sum_j P_{bj} h_j(k)^{-1} B_j\big).
 \end{split}                                                         \tag{16}
\]
Use identities at each object and the blocks of the inverse of a fixed simultaneous auxiliary substitution of the drift and the \(N_{j,ii}=N_j\) at that site.
The latter inverses are uniformly bounded on the regular compact regions by smallness of the shifts.
Write \(L_{ik}=(L^+_{ik},L^-_{ik})\) for any compatible product or sum from site \(k\) to site \(i\), specifying the input or output spaces where needed.
Bounded expressions have fixed length and count bounds with bounded coefficients.
They lie in the fixed individual spaces in each orientation by [the substitution change](Yin_C_F0653_v1.md#flip).

These are paired maps closed under the flip \(\Phi\), transpose followed by exchange of the two orientations and reversal of the sites.
Indeed \(\Phi(N_{j,ik})=\sigma_j h_j(i)h_j(k)^{-1} N_{j,ki}\).
For a row \(b\) supported on sign \(\sigma\), its flip is
\[
          \Phi(\Gamma_{b,ik})=\sigma\left(
                  \sum_j P_{bj}h_j(k)^{-1}N_{j,ki}-\Gamma_{b,ki}\right).
\]
The drift is fixed, and the flipped substitution uses the signed transposed auxiliary matrices.
The inverse blocks have bounded expressions in the original blocks by [the change of substitution on paths](Yin_C_F0707_v1.md#paths).
Further, \(\omega_j=\min(t_j,1)\) satisfies
\[
              \operatorname{diag}(0,\omega_j B_j)
                  \ \in\ \operatorname{span}_b\Gamma_{b,ik}           \tag{17}
\]
with bounded coefficients at every pair.
Indeed \(Pc\mapsto\omega_j c_j\) is a bounded functional by (4).
Extend it orthogonally to the entire coefficient space and multiply the functional by \(h_j(k)\).
The same conclusion in the other orientation follows by the flip.

For every direction \(L_{ik}\) from input to output, we have
\[
                v_i(L^+_{ik} C,T)=u_k(C,T L^-_{ik})
                                                +O(\theta e^{C_1 h}) . \tag{18}
\]
Here \(C\in\mathscr R,\ T\in\mathscr T'\) are bounded in fixed bases.
This follows for (16) and the drift directly by (13), (15).
In particular (15) controls exactly the joint row of \(P\) in the second map in (16), even if some entries of that row have vastly different sizes.
For a local inverse block \(F\) the relation reads \(u_i(F^+ Q,E)=v_i(Q,E F^-)+O(\theta e^{C_1h})\).
To see it, sum the first relation with the auxiliary indices for the substitution as in [the inverse step](Yin_C_F0683_v1.md#move), inserting the inverse on both arguments.
The costs are bounded by the fixed inverse bounds.
Successive use proves the identities for all bounded products with the appropriate two kinds of boundary forms.
The same statements apply to all \(s\in S_x\) with errors multiplied by \(|s|_x\).
Only bounded channel factors are moved.

For the center calculation put \(V_j^{\rm site}=W_j-C_j\).
On the regular square the physical paired pencil has entries
\[
 \delta_{ik}N_0(i)+\sum_j (V_j^{\rm site})_{ik}N_{j,ik}
      +\sum_b(Y_b)_{ik}\Gamma_{b,ik}
      +\operatorname{diag}\left(0,\sum_j(L_j)_{ik}h_j(k)^{-1} B_j\right).
                                                                        \tag{19}
\]
This follows directly from (3).
In particular the last matrices have total rank \(o(n)\), also after bounded sitewise channel changes.
They are retained when evaluating physical solutions.

<a id="full"></a>
## Returning to every required site

Use [the second ordinary preparation](Yin_C_F0683_v1.md#sites), including the output spaces from its finite-dimensional estimate for (10)–(11) after the exact replacements above.
All the entries of the needed matrices are in fixed-dimensional families of diagonal profiles and products of one letter or its transpose by such a profile on a single side.
Thus [the output estimate for linear families](Yin_C_F0683_v1.md#thin) applies independently of the size of the entries.
The profiles in this application are deterministic.
Include the complement of \(D_{\rm reg}\) in the initial omissions, the deterministic erasures of that estimate, the independent lists with all needed profile multipliers and the indicated failed endpoints.
Write \(O=T^c\subset O_0\) for the new ordinary sites and \(\mathcal E\) for the resulting translations.
Take \(O_1=O\setminus A\) off its reserved interval \(A\).
Use available sparse supports in \(O_1\) whose joint projection onto the translations has norm at most \(1/2\), with the first projection tests as well.
Their excluded sites have sublinear total count by the trace bound.
We use two cases, sparse forces with no extra probes in the translations and zero sparse force with the probe columns included.
The projection test on available sparse supports uses only the first case.

The [transformed second equation (13)–(16)](Yin_C_F0683_v1.md#common-equation) applies at these sites.
For clarity, write \(f^\pm\) for the measured forces in the dual terminal coordinates of the two individual equations on \(O_0\).
Choose fixed bounded \(Q_k\in\mathscr Q,T_k\in\mathscr T\) with \(\sum_k Q_k T_k=I\) on output by taking a diagonal block of the substitution times its inverse.
Set
\[
 \mathcal R_i(s)=R_i(s,I),\qquad
 \mathcal D_i(f)=\sum_k D_i(f^{[T_k]},Q_k),\qquad
                      f^{[T]}(C)=f(C T).
\]
For \(f=f_i^+\) each \(f^{[T_k]}\) belongs to \(S_x\) with coordinate norm at most \(e^{C h}\) by the multiplier bound on \(S_x\) preceding (10) and the first equation on all sites of \(O_0\).
This holds separately on its sparse and translation components by the bounded projection splitting at the original sparse supports.
The calculation of (15) of the transformed equation therefore gives
\[
 V(Z)_{O,O} w=f^-|_O+\big(\mathcal D_i(f_i^+)\big)_{i\in O}
               +O(\theta e^{C h})\pmod{\mathcal E},
                  \qquad w_i=y'_i+\mathcal R_i(s_i).                  \tag{20}
\]
In detail apply (10) at the input \(I\) times each coefficient column of the expansion of \(s_l\) in the \(s^a\), then use (11) with \(T_k A_j\) and sum over \(k\).
Those coefficient columns have entries bounded by one and their images under the letters are polynomially bounded.
The second preparation thus controls all errors after projection as in that calculation, including inputs on \(O_0\setminus O\) by allowing the omitted ranges.
The map on the original translations has entries linear in the \(h_j(i)\), so its images are allowed translations of the second preparation.

By (9)–(10), on the observed sites of \(O\) off \(o(n)\) exceptions the distance of \(t w\) to \(\operatorname{diag}(\bar p_i)Z_0\) is at most \(\theta e^{C h}\).
The [one-orientation estimate (12)](Yin_C_F0683_v1.md#sites) therefore gives
\[
 \max_{i\in O}\|w_i\|+
 \max_{i\in O}\|f^-_{{\rm sp},i}+\mathcal D_i(f^+_{{\rm sp},i})\|
                                             \le\theta e^{C h}.        \tag{21}
\]
For the first part of that estimate take only half the sites for the observation, deleting the exposed menu centers at this step.
Use the [prescribed observation spaces](Yin_C_F0716_v1.md#rectangle) on the finite trace equations there.
In fact the individual minimal system has jointly injective noises here.
It also suffices to work on that numerical dual tuple at the prescribed level, with two classes for the presence and absence of the observation, using (20).
For the weighted inequality, for planes \(E_0,E_1\) in the two classes with \(E_1\subset\ker t\), each output contains its own drift and both sets of noise images.
Its dimension is at least the corresponding input dimension by the substitution.
If \(E_1\ne0\) there is strict gain by cyclicity.
If \(E_1=0\ne E_0\), the observed class has a nonzero noise image by joint injectivity.
These are the two-class hypotheses of [the rectangular estimate](Yin_C_F0700_v1.md#statement).
The test gives smallness off a small fixed fraction.
Use the original equations (20) for the exterior iteration including the discarded centers and every remaining exceptional site.
At this step the observation space no longer occurs and the joint noise stack is bounded below.
The resulting norm bound and the projection test on the sparse supports give (21).

In particular, for a root \(r\in D_{\rm reg}\cap J_0\) where the second relation of (10) holds on all basis elements, and **every** \(l\in O\), we have
\[
 \begin{split}
 |s_l(R^+_{rl})+p_r y'_l(R^-_{rl})|&\le\theta e^{C h},\\
 |f^+_{{\rm sp},l}(T^+_{rl})+p_r f^-_{{\rm sp},l}(T^-_{rl})|
                                               &\le\theta e^{C h}.    \tag{22}
 \end{split}
\]
Here \(R_{rl}\) is any bounded input product and \(T_{rl}\) any bounded product from output to input in the paired spaces (16).
For the first line move the product by (18) in \(u_l(s_l,I,R^-_{rl})\), obtaining \(u_r(s_l,R^+_{rl},I)\) to the same precision.
Use \(p_r tR_r(s_l,C)=s_l(C)+O(\theta e^{C h})\).
For the second line move the product in \(v_l((f^+_{{\rm sp},l})^{[T_k]},Q_k,T^-_{rl})\), using the same identity at \(r\).
The sum on the first side is \(f^+_{{\rm sp},l}(T^+_{rl}\sum_k Q_k T_k)\).
The coordinate bounds above justify both substitutions even for arbitrarily large individual forces.
Apply (21) to conclude.

<a id="regular"></a>
## Uniformity of the recovered rows and the order of the preparations

We give the order needed for (9)–(22).
The following refinements of the simultaneous tests will be used.

* The first ordinary set \(O_0\) is chosen before the rank allowances.
  At fixed widths include the independent full Gaussian columns of both borders and any fixed number of probe columns multiplied by finitely many of the deterministic functions \(h_j,\bar h_j,1\).
  For the probes allow a common arbitrary mask vanishing on the first reserved interval.
  The ordinary set can be chosen without the probes.
  In the first range of [the enlarged exterior tests (7)](Yin_C_F0419_v1.md#exterior) these extra columns vanish identically on the tested rows.
  In its second range the argument applies uniformly for all masks.
  Indeed in [the copied-row count (6)](Yin_C_F0419_v1.md#direction) one can increase the number of copies first to pay also for \(2^n\) mask choices, then take the upper fraction \(\theta_0\) there sufficiently small for the same hyperplane count.
  The columns are given by independent auxiliary data for every prescribed mask.
  The two-class vector estimate before the exterior iteration takes the same union by increasing the fixed exponent in [the cap and projected row bounds](Yin_C_F0700_v1.md#cap).
  Every other use of these columns in the source comparison is as prescribed old columns for fixed mask, of sublinear total dimension.
  The initial mask will be the indicator of \(O_1\).
* For fixed \(\eta_0\) as in (9), the errors in rank in (10), (11), (12) and (14) have deterministic sublinear bounds with probability tending to one.
  To obtain the bounds take decreasing fixed rank tolerances in the cited transfers.
  The localization and the two projections discard \(J_0^c\) only in the sense detailed after (11), without adding its cardinality to the resulting ranks.
  The pair validation uses the resulting full intertwining estimates and decreasing fixed tolerances, so (13) has the same interpretation for its exceptional sites.
  Include any fixed number of widths and menu bounds in these choices, increasing the fixed lists sufficiently slowly.
  In particular for each fixed \(A_1\) one may include the prescribed incident-record menus of size at most \(e^{A_1n}\) and fixed maximum dimension at this stage.
  The rate in the source interpolation is arbitrary at each positive rank tolerance.
  The subsets of at most \(\lceil K n/b_n\rceil\) exposed centers cost only sublinear rank, at fixed \(K\).
  In the second transfer and the tests of the measured equations one can discard their rows and columns whenever the independent records are needed.
  The true equations must still hold there for (20).
  All estimates at a fixed rank tolerance are made on the original members before the sections.
* Use a deterministic \(r_n=o(n)\) dominating the rank errors needed in (14) on these schedules.
  Make the deterministic fit (2)–(4) and the [linear-family preparation](Yin_C_F0683_v1.md#thin) for (10)–(11).
  The required rate of the rank losses in (2) and the size of the new omitted ranges are unrestricted.
  The deterministic regular set after (15) is obtained at this stage, taking a deterministic sublinear bound on all the exceptional counts there.
  Then make the second ordinary preparation for (20) and (21) as in [the common equation proof](Yin_C_F0683_v1.md#sites).
  Its reserve can contain the first reserve, and the set of sites lost by availability is \(o(n)\).
  Probe terms now also include products by the finitely many phase multipliers of (10)–(11).
  Again they vanish on the new reserve and the other tests are taken over masks, so the final \(O_1\) is chosen without probes.
  The translations at this second step may include unmasked border columns and their products by these deterministic profiles.
  The first and second Gaussian schedules can dominate the actual kernel count by [the sublinear nullity estimate](Yin_C_F0623_v1.md#certificates).
* Keep only changes whose two candidates pass the edge tests of both preparations and (4).
  Their losses are \(o(n^2)\) in probability by mixture domination as after (6) of the joint fit.
  This ensures that failed endpoints, both ordinary sets and the sparse availability test are determined before the retained marks, as in [the exterior trial](Yin_C_F0683_v1.md#sites).
  The signs and phase profiles are deterministic even on the pairs with zero realized entry.
  In the fresh rectangle of a separate internal experiment it will suffice to have (4) and the magnitude test off \(o(n^2)\) pairs.
  For the [internal candidates](Yin_C_F0631_v1.md#fresh) the same conclusion follows from their marginal domination by \(O(n)\) times the original law and the sum \(o(n)\) of the original failure probabilities.
  The auxiliary and exterior experiments can be sampled conditionally independently given the actual entries, independently on distinct unordered pairs, with their original marginal laws.
  No success in the auxiliary experiment is conditioned on in evaluating an exterior probability.

The tolerances for \(J_0^c\) in the final tests will be decreased through fixed positive fractions below \(\eta_0\).
At each such tolerance all menu constants and the dimensions of the additional predictions are fixed.
The earlier schedules can cover each fixed choice eventually.
For a fixed choice (21) uses only the fixed observation fraction \(1/2\) and a fixed positive exterior endpoint.
Its stronger conditional exponential rate for a finite menu costs a smaller accuracy and possibly a smaller permitted fixed fraction of translations in the first rectangular estimate.
These are available by going far enough out on the already prescribed sublinear schedules.
In particular there is no need to have the size of the second omission below \(r_n\).
For a tolerance in (9) below \(\eta_0\), tests requiring a prescribed bound on the number of failed roots can use that tolerance plus any fixed positive slack by taking the size sufficiently large.
The full observation rank estimate still uses the original \(\eta_0\), so no rate of decay for the tolerance has been imposed.
The constant \(C\) in the final exponent may depend on fixed dimensions and bounds but is independent of \(\theta\) and of the size of the solution columns.

## Current assessment

[Selected decision](#decision-paired-sites-reviewed)

## Assessment history

### Decision paired-sites-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:22 |
| status | open |
| reason | The proposed estimate transports the scalar observation at linear precision and uses the joint fit and measured forces to obtain (22). Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Paired recovery](#statement) | Arbitrary fixed phases per edge with zero diagonal and noise on every layer, and simultaneous recovery of the indicated bounded products. |
| support | [Observation](#transport) | Both measured equations, prediction and the absolute error scale. |
| argument | [Transfers](#argument) | Restricting observed rows while retaining full equations and solving on localized supports. |
| argument | [Fit](#forms) | Absolute precision on individual letters and on the entire actual combination. |
| argument | [Products](#paths) | Maps between different sites, flip and physical pencil identity. |
| argument | [Return to the array](#full) | The common measured equation and both estimates (22) on all retained sites. |
| argument | [Order of choices](#regular) | Two preparations, masks and deterministic rank schedules. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the actual singular samples. |
| dependency | [the physical affine realization](Yin_C_F0722_v1.md#statement) | The three groups and free denominator condition. |
| dependency | [the deterministic sign and site phases](Yin_C_F0756_v1.md#gauges) | Absolute precision for the two-site unit ratios. |
| dependency | [joint diagonal fit](Yin_C_F0756_v1.md#statement) | The deterministic linear fit and actual residuals. |
| dependency | [fixed signed coordinates](Yin_C_F0653_v1.md#signed) | Fixed channel changes and flags in both orientations. |
| dependency | [the unprimed tuple](Yin_C_F0688_v1.md#algebra) | Input, terminal and direct spaces. |
| dependency | [identity on all noisy layers](Yin_C_F0643_v1.md#actions) | Full individual stable ideals. |
| dependency | [right multiplication argument](Yin_C_F0683_v1.md#regular) | Noise spans and cyclicity. |
| dependency | [the proof of (8)](Yin_C_F0683_v1.md#transport) | Measured columns, first ordinary estimates and bounded right multiplication. |
| dependency | [linear precision in the filter](Yin_C_F0671_v1.md#transport) | Precision retained in the two transfers. |
| dependency | [prediction spaces](Yin_C_F0755_v1.md#menu) | Incident-record convention on a sublinear set of exposed centers. |
| dependency | [the two transfers](Yin_C_F0631_v1.md#transport) | Transport of the measured source. |
| dependency | [localized source estimate (3)](Yin_C_F0631_v1.md#observability) | Observations at almost all sites for sources in small cells. |
| dependency | [vector test with erased columns](Yin_C_F0495_v1.md#omissions) | Use of the additional unobserved columns. |
| dependency | [tall rectangle](Yin_C_F0583_v1.md#source) | Full support after enlarging by the missed sites. |
| dependency | [source variation](Yin_C_F0670_v1.md#transport) | Handling the original equations in the interpolation. |
| dependency | [input transfer](Yin_C_F0631_v1.md#inputs) | Disjoint fresh rectangle in the filter. |
| dependency | [validation estimate (6)](Yin_C_F0671_v1.md#validation) | Recovering an edge relation from approximate rank. |
| dependency | [version before any signing](Yin_C_F0674_v1.md#sites) | Phase ratios on arbitrary component directions. |
| dependency | [the substitution change](Yin_C_F0653_v1.md#flip) | Individual input and output memberships. |
| dependency | [the change of substitution on paths](Yin_C_F0707_v1.md#paths) | Bounded expression when reversing an inverse. |
| dependency | [the inverse step](Yin_C_F0683_v1.md#move) | Moving the inverse through the two bilinear forms. |
| dependency | [the exterior trial](Yin_C_F0683_v1.md#sites) | Ordinary sites, supplementary spaces and erasure selection. |
| dependency | [linear-family preparation](Yin_C_F0683_v1.md#thin) | Linear-family errors of unrestricted magnitude. |
| dependency | [transformed second equation (13)–(16)](Yin_C_F0683_v1.md#common-equation) | Transport on the measured equation, including the sparse parts. |
| dependency | [prescribed observation spaces](Yin_C_F0716_v1.md#rectangle) | Exposure of prediction menus on a few removed centers. |
| dependency | [the rectangular estimate](Yin_C_F0700_v1.md#statement) | The final two-class inequality. |
| dependency | [the enlarged exterior tests (7)](Yin_C_F0419_v1.md#exterior) | The exterior recurrence with extra columns. |
| dependency | [the copied-row count (6)](Yin_C_F0419_v1.md#direction) | Fixed masks and exponential choices. |
| dependency | [the cap and projected row bounds](Yin_C_F0700_v1.md#cap) | Uniformity of the cap and projection estimates. |
| dependency | [the sublinear nullity estimate](Yin_C_F0623_v1.md#certificates) | Gaussian lists up to deterministic sublinear bounds. |
| dependency | [internal candidates](Yin_C_F0631_v1.md#fresh) | Availability of the individual pair changes in the internal experiment. |

### Decision paired-sites-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:31 |
| status | proved |
| reason | The independent review verifies the transfers on the restricted observations, the coupled linear fit and the two uses of the transformed equation. At each prescribed level and for each witness the allowed root exceptions are sublinear, and each remaining root controls every ordinary site. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Paired recovery](#statement) | Arbitrary fixed phases per edge with zero diagonal and noise on every layer, and simultaneous recovery of the indicated bounded products. |
| support | [Observation](#transport) | Both measured equations, prediction and the absolute error scale. |
| argument | [Transfers](#argument) | Restricting observed rows while retaining full equations and solving on localized supports. |
| argument | [Fit](#forms) | Absolute precision on individual letters and on the entire actual combination. |
| argument | [Products](#paths) | Maps between different sites, flip and physical pencil identity. |
| argument | [Return to the array](#full) | The common measured equation and both estimates (22) on all retained sites. |
| argument | [Order of choices](#regular) | Two preparations, masks and deterministic rank schedules. |
| support | [singular evaluation problem](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the actual singular samples. |
| dependency | [the physical affine realization](Yin_C_F0722_v1.md#statement) | The three groups and free denominator condition. |
| dependency | [the deterministic sign and site phases](Yin_C_F0756_v1.md#gauges) | Absolute precision for the two-site unit ratios. |
| dependency | [joint diagonal fit](Yin_C_F0756_v1.md#statement) | The deterministic linear fit and actual residuals. |
| dependency | [fixed signed coordinates](Yin_C_F0653_v1.md#signed) | Fixed channel changes and flags in both orientations. |
| dependency | [the unprimed tuple](Yin_C_F0688_v1.md#algebra) | Input, terminal and direct spaces. |
| dependency | [identity on all noisy layers](Yin_C_F0643_v1.md#actions) | Full individual stable ideals. |
| dependency | [right multiplication argument](Yin_C_F0683_v1.md#regular) | Noise spans and cyclicity. |
| dependency | [the proof of (8)](Yin_C_F0683_v1.md#transport) | Measured columns, first ordinary estimates and bounded right multiplication. |
| dependency | [linear precision in the filter](Yin_C_F0671_v1.md#transport) | Precision retained in the two transfers. |
| dependency | [prediction spaces](Yin_C_F0755_v1.md#menu) | Incident-record convention on a sublinear set of exposed centers. |
| dependency | [the two transfers](Yin_C_F0631_v1.md#transport) | Transport of the measured source. |
| dependency | [localized source estimate (3)](Yin_C_F0631_v1.md#observability) | Observations at almost all sites for sources in small cells. |
| dependency | [vector test with erased columns](Yin_C_F0495_v1.md#omissions) | Use of the additional unobserved columns. |
| dependency | [tall rectangle](Yin_C_F0583_v1.md#source) | Full support after enlarging by the missed sites. |
| dependency | [source variation](Yin_C_F0670_v1.md#transport) | Handling the original equations in the interpolation. |
| dependency | [input transfer](Yin_C_F0631_v1.md#inputs) | Disjoint fresh rectangle in the filter. |
| dependency | [validation estimate (6)](Yin_C_F0671_v1.md#validation) | Recovering an edge relation from approximate rank. |
| dependency | [version before any signing](Yin_C_F0674_v1.md#sites) | Phase ratios on arbitrary component directions. |
| dependency | [the substitution change](Yin_C_F0653_v1.md#flip) | Individual input and output memberships. |
| dependency | [the change of substitution on paths](Yin_C_F0707_v1.md#paths) | Bounded expression when reversing an inverse. |
| dependency | [the inverse step](Yin_C_F0683_v1.md#move) | Moving the inverse through the two bilinear forms. |
| dependency | [the exterior trial](Yin_C_F0683_v1.md#sites) | Ordinary sites, supplementary spaces and erasure selection. |
| dependency | [linear-family preparation](Yin_C_F0683_v1.md#thin) | Linear-family errors of unrestricted magnitude. |
| dependency | [transformed second equation (13)–(16)](Yin_C_F0683_v1.md#common-equation) | Transport on the measured equation, including the sparse parts. |
| dependency | [prescribed observation spaces](Yin_C_F0716_v1.md#rectangle) | Exposure of prediction menus on a few removed centers. |
| dependency | [the rectangular estimate](Yin_C_F0700_v1.md#statement) | The final two-class inequality. |
| dependency | [the enlarged exterior tests (7)](Yin_C_F0419_v1.md#exterior) | The exterior recurrence with extra columns. |
| dependency | [the copied-row count (6)](Yin_C_F0419_v1.md#direction) | Fixed masks and exponential choices. |
| dependency | [the cap and projected row bounds](Yin_C_F0700_v1.md#cap) | Uniformity of the cap and projection estimates. |
| dependency | [the sublinear nullity estimate](Yin_C_F0623_v1.md#certificates) | Gaussian lists up to deterministic sublinear bounds. |
| dependency | [internal candidates](Yin_C_F0631_v1.md#fresh) | Availability of the individual pair changes in the internal experiment. |
| review | [Independent review](../audits/reviews/Yin_R_F0762_v1.md#finding) | Independent review of recovery in the two orientations with arbitrary phases and noise on every layer. |
