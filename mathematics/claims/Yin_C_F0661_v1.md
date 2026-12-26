---
author: Yin
---

# Stable input and output maps for the inverse of a strict numerator

For a single strict numerator we give a direct alternative to [the arbitrary multiplicity proof](Yin_C_F0659_v1.md#statement).
It estimates the singular values of the initial inverse with modified inputs and outputs on the original channel coordinates, and uses an explicit quotient map in the signed case.
The [channel identity (4)](Yin_C_F0643_v1.md#actions) is unnecessary.

<a id="statement"></a>
## Convergence with a uniform concentration bound

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the [single strict numerator, array and free hypotheses](Yin_C_F0623_v1.md#statement), including (L-off), (D-trunc) and arbitrary coupling across sizes.
Write
\[
        M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
        R=D-CQ^\dagger B,\qquad p=m+q .
\]
The numerator has active noise and is inequivalent over \(F=\mathbb C(z)\) to constants, and \(Q(s)\) is injective at the free standard semicirculars.
Use either of the following hypotheses, also allowing a deterministic subsequence.

* Assume the [pairwise separation (1)](Yin_C_F0643_v1.md#statement) for the noisy strict types of \(M_z,Q^*\).
* Assume exact signs \(W_j^{\mathsf T}=\sigma_j W_j\) for the active letters after deterministic simultaneous diagonal unitary conjugation on the sites.
  Include the diagonals in this identity.

In the second case there is automatically either [separation for \(M_z\)](Yin_C_F0561_v1.md#statement) or a [signed equivalence](Yin_C_F0645_v1.md#statement) \((S M_j)^{\mathsf T}=\tau\sigma_j S M_j\), including the drift with \(\sigma_0=1\).
Indeed a different signing on an active letter contributes at least \(1-2/n\) to the normalized separation sum on that letter, since the phase sum over different sites is \(|\sum_i\lambda_i|^2-n\) and the pseudovariance in the chosen coordinates is \(\sigma_j\).
For the identical signing, an invertible intertwiner \(M_j^{\mathsf T}T=\sigma_j H M_j\) gives another one by interchanging and transposing \(T,H\).
By the [strict pair property](Yin_C_F0424_v1.md#pairs) they differ by a scalar, which squares to one by applying the interchange twice.
Thus \(H^{\mathsf T}=\tau T\) and one may use \(S=H\).
These equations may be solved over \(F\) since the linear solution space specializes with constant dimension outside finitely many levels and the nonvanishing determinant condition is open in that space.
The argument uses only the off-diagonal signs.
Deterministically varying sign patterns may be handled on the finitely many corresponding subsequences.

No condition that the diagonal factors of \(Q\) be noisy is made.
Put \(g_1=n/(\log n)^6\).
Suppose there are deterministic \(v_n\ge1,\ \alpha_n>0\) with
\[
          (v_n+\log n)\log n=o(g_1),\qquad
               \liminf_n\alpha_n n/\log n>2
\]
such that, for each active color and every strict upper pair,
\[
      \sup_{u\in\mathbb C}\mathbb P\{|(W_j)_{il}-u|\le e^{-v_n}\}
               \le 1-\alpha_n,\qquad
      \log\big(1+\max_{j,i}|(W_j)_{ii}|\big)=o(g_1)
                          \quad\text{almost surely}.                  \tag{1}
\]
The probability bound concerns the normalized entries and is required for all sufficiently large sizes.
The claim is
\[
        \mu_{R(W)}\Longrightarrow
             \mu^{\mathrm{Br}}_{D(s)-C(s)Q(s)^{-1}B(s)}
                            \qquad\text{almost surely}.               \tag{2}
\]
Use algebraic multiplicities with weights \(1/(mn)\), normalized free channel trace and affiliated inverse.
The means converge weakly and the centered logarithmic potentials converge in every finite local power almost surely and in all positive finite moments of the disk norm errors.
We do not infer (1) from (L-off).
For one chosen active mark use the following relaxations on the separated orientations or the combined signed tuple of [the three groups](#slots).
It suffices to have the concentration bound on a set of colors satisfying [the span condition (2a)](Yin_C_F0657_v1.md#partial) for each required tuple.
Condition (2b) there permits dropping the diagonal bound in (1), and (2c) permits an aggregate concentration bound over several colors and edges.
Under (2b) throughout, one may also allow diagonal sign exceptions on \(o(n)\) sites almost surely for letters with negative sign.
There is no assertion of necessity for convergence itself.

<a id="argument"></a>
<a id="slots"></a>
## Input and output maps in the three-block system

We prove the result using [the three-block system and the middle inverse \(G_z\)](Yin_C_F0621_v1.md#border).
Write \(a=p+2q,\ J=\binom{0}{I},\ P=(0\ \ I)\), with \(J,P\) on the denominator channels of \(M_z\).
In order \((r,c,u)\) use
\[
     H_0=\begin{pmatrix}Q^*&0&0\\-J&M_z&0\\0&-P&Q^*\end{pmatrix},
     \qquad
     L=H_E=\begin{pmatrix}Q^*&0&E\\-J&M_z&0\\0&-P&Q^*\end{pmatrix},
             \qquad Z=L^{-1},\qquad \Delta=\det L .
\]
Here \(E\) is the independent transverse Gaussian border of rank
\(k=\dim\ker Q=\dim\ker Q^*\), with prefixes at changing dimensions.
In particular \(\Delta\) is a nonzero constant times \(\det(R-z)\), and \(k=o(n)\) almost surely.
The notation \(H_0\) denotes the unbordered pencil and \(H_j^+\) its coefficients, using \(H_0^+\) for its drift.
Use \(H_j^-=(H_j^+)^{\mathsf T}\) on the transposed letters under pairwise separation.
In the exact sign case use \(H_j^-=\sigma_j(H_j^+)^{\mathsf T}\) on the original letters, with \(\sigma_0=1\).
Discuss triangularity on the minus side in the reversed group order, keeping the original order in all matrix products.

Use \(N=H^+,H^-\) separately under pairwise separation and \(N=H^+\oplus H^-\) under exact signs.
For each such tuple choose an invertible substitution
\[
                    U=\sum_{j\ge0} N_j\otimes U_j,\qquad U_0=I_b ,
\]
as in [the construction of the channel actions](Yin_C_F0643_v1.md#actions).
Write \(\mathscr A\) for the input algebra of normalized generators \(L_{j,D}=U^{-1}(N_j\otimes D)\) for all auxiliary matrix units \(D\), including the drift.
Let \(\mathscr I\) be its two-sided noise ideal and \(\mathscr I_\infty\) the stable power.
The output algebra and its ideals are obtained by conjugation by \(U\).
Both algebras contain every \(I\otimes D\), so their elements and ideals split into full auxiliary matrix spaces over channel spaces, as in [the auxiliary block calculation](Yin_C_F0643_v1.md#prescription).
All finite bases and maps below are over \(F\), with bounded evaluations on regular compact sets after finitely many exclusions.

Take an unamplified output idempotent \(P^{\rm out}\) in the stable output ideal, meaning that \(P^{\rm out}\otimes I_b\) is in that ideal.
Choose it with identity on the middle diagonal blocks and zero on all other diagonal blocks in each three-block summand.
Indeed [simultaneous density on the diagonal types](Yin_C_F0628_v1.md#actions) lifts identity on all nonconstant simples and zero on the constant simples to the noise ideal.
Every simple of the two outer blocks is constant and each middle block is nonconstant and noisy.
No independent actions on equivalent copies are needed.
Take the first diagonal auxiliary block tensored with \(I_b\) using the matrix units, preserving those diagonal actions.
A sufficiently high power kills both triangular constant blocks and lies in the stable ideal.
Squaring again makes it idempotent since the lower left block is then the product of the two blocks adjacent to the middle.

On the input side take the transpose of the opposite output idempotent in each summand, denoting the result by \(P^{\rm in}\).
It belongs to the stable input ideal.
Indeed the transpose of an output generator, with summands exchanged when combined, is an input generator at the transposed substitution, with the appropriate signs on the auxiliary matrices and the generator.
Changing an invertible substitution from \(U\) to \(U'\) of the same size leaves the input algebra and its noise ideal unchanged.
The invertible \(U^{-1}U'\) belongs to the first algebra and so does its inverse by the characteristic polynomial.
Multiplication by this inverse on the left gives the generators at \(U'\), and interchanging substitutions proves equality of the algebras and of the ideals.
Use a common auxiliary size throughout.

Let \(J_c\) insert the middle group.
Writing signs as subscripts on the two summands, put
\[
        B_\pm=P^{\rm out}_\pm J_c,\qquad
        C_\pm=J_c^{\mathsf T}P^{\rm in}_\pm=B_\mp^{\mathsf T}.
\]
Thus in the respective triangular orders \(B_\pm=\left(\begin{smallmatrix}0\\I\\F_\pm\end{smallmatrix}\right)\) and \(C_\pm=(E_\pm,I,0)\), with possibly different channel maps in each orientation.
Use these maps sitewise and define
\[
               G_z^\natural=C_+ Z B_+,\qquad
                    (G_z^\natural)^{\mathsf T}=C_- Z^{\mathsf T}B_- .    \tag{3}
\]
There are no further projection copies in \(L\).

For a right side \(B_+ f\), the first row is homogeneous, so projection onto \(\ker Q\) kills the border term by transversality.
Thus \(X=Z B_+ f\) satisfies \(H_0 X=B_+ f\) exactly on **all** sites, with \(r\in\ker Q^*\).
The last row says \(P c+F_+ f\perp\ker Q\).
Likewise \(Y=Z^{\mathsf T}B_- g\) satisfies the transposed unbordered equations on all sites, by the other transversality.
Let \(V\) be the sum of the individual site spans of \(\ker Q,\ker Q^*\) and their conjugates, of dimension at most \(4qk\).
If the physical components of \(f\) lie in \(V^\perp\), then \(P c\perp\ker Q\) and \(c=G_z f\).
The output \(c+E_+r\) differs from \(c\) only in \(V^p\).
Consequently for any site projection \(\Pi\) off \(V\) and possibly further directions, repeated on every middle channel with conjugation-invariant kernel,
\[
                      \Pi G_z^\natural\Pi^{\mathsf T}
                                 =\Pi G_z\Pi^{\mathsf T}.              \tag{4}
\]
Use orthogonal projections in this identity.
In particular the unprojected map has generic rank \(pn-o(n)\).
All its minors of order \(O(\log n)\) multiplied by \(\Delta\) have polynomial degree \(O(n)\) after clearing fixed field denominators to a power of order \(O(\log n)\), by the complementary minor formula and Cauchy–Binet.

<a id="cutoff"></a>
## The inverse estimates before the final probes

Use the ordinary sites \(O\) and their [further restriction \(O_1\)](Yin_C_F0625_v1.md#oblique) off the reserved sites.
Put \(\mathcal E=(\mathbb C^{O_1})^p\), with inclusion \(I\) into the full middle space, and
\[
                           \mathcal B_z=I^*G_z^\natural I .
\]
We need a bound **before** restricting the domain by the original kernel spaces in (4).
The following argument supplies an orthogonal output projection \(\Pi_0\) on \(\mathcal E\) of codimension \(o(n)\), independent of \(z\) and chosen before the probes used for matching, such that
\[
            \log^+s_{2a+1}^\downarrow(\Pi_0\mathcal B_z)
                                   \le 2n/(\log n)^4                    \tag{5}
\]
almost surely outside area tending to zero on regular compact sets.
We give the changes to the earlier cutoffs since (4) alone does not provide (5).
The argument for (5) uses only the ordinary hypotheses, without (1).

On the right use the unamplified input idempotent \(P_+^{\rm in}=\iota_+ C_+\) and similarly \(P_-^{\rm in}=\iota_- C_-\) in the transposed system.
Here \(\iota_\pm\) has first component zero and middle component identity in its triangular order.
The [calculation with the trace on copies](Yin_C_F0623_v1.md#active) gives, for any scalar row \(\rho\) and any prescribed middle column \(w\), the coordinate
\[
                   (\rho\iota_\pm w)\, C_\pm X                         \tag{6}
\]
on the final quotient for the observation \(\rho X\).
In fact all the products \(\iota_\pm D C_\pm\) occur by sandwiching the arbitrary lifted middle action between the idempotents, and they belong to the stable noise ideal.
Take \(D\) to map one middle coordinate to \(w\).
The quotient calculation is on one orientation at a time.
There is a choice \(v=\iota_+ v_c,\ w_*=\iota_- w_c\) with \(w_*^{\mathsf T} H_*^+v=w_c^{\mathsf T} M_*v_c\ne0\) at any selected active letter, since the supports are opposite and the noise coefficients of \(H_0\) are block diagonal.

First use the proof of [the logarithmic cutoff](Yin_C_F0623_v1.md#certificates) on the restriction of \(G_z^\natural\) to \(O,O\), with \(D_0=a\).
Use \(S_0,T_0\) there with all their Gaussian columns on \(O\), independently of the array, and no restriction of their domains.
The Gaussian lower estimate (6) there now applies to \(T_0^*G_z^\natural S_0\) for \(d\le c_1 s_n\) by the same two independent net estimates.
Above a singular threshold \(e^t\) use the \(d\) right and left singular vectors divided by their singular values.
This gives solution frames \(X,Y\) with
\[
       H_0 X=B_+ S_0 b_+,\qquad
       H_0^*Y=C_+^* T_0 b_-,\qquad
       \|b_\pm\|\le e^{-t},\qquad
       T_0^* C_+ X,\quad S_0^*B_+^*Y\ \text{isometries}.
\]
These equations hold before any deletion since both border terms vanish.
The [visibility recurrence (15)–(18)](Yin_C_F0623_v1.md#spread) gives exactly the same bound at the same thresholds there.
For its lower bound (16) there use (6) on combinations vanishing in the recovered middle coordinates at the largest \(\lfloor d'/(2p)\rfloor\) sites, where the retained width is \(d'\ge d/2\).
The isometries give the required lower bound on the remaining mass with the same bounded Gaussian norms.
For the left columns take conjugates, using \(C_-=B_+^{\mathsf T}\).
The other steps use only the Gaussian ranges and omitted columns on \(O\), with boundedly many channel copies of the same two Gaussian lists.
The spread estimate used later for the first matching equations is unnecessary here.

For [reverse restoration](Yin_C_F0623_v1.md#deletion), on a principal set \(I_0\) remaining before restoring site \(i\), take the space of pairs \((X',b)\) satisfying
\[
              H_{0,I_0,I_0}X'=B_+ S_{0,I_0}b
\]
with squared norm \(e^{2t}\|b\|^2+\|T_{0,I_0}^* C_+X'\|^2+\varepsilon^2\|X'\|^2\).
For a left combination vanishing at all earlier deleted sites the tested functional is
\[
      Y_i^* H_{0,i,I_0}X' - Y_i^*B_+ S_{0,i}b
       = b_-^*T_{0,I_0}^* C_+ X' - (B_+^*Y)^* S_0 b .
\]
This follows by pairing the two equations with the restricted vectors.
The right side has dual norm at most \(2 e^{-t}\).
The second term on the left uses known data as a function of the test row, and the fresh coefficients are still precisely \(H_j^+X'_l\).
The vanishing and dual constraints now cost at most \(a\lfloor d/(4a)\rfloor+a\) dimensions.
Thus the [restored row estimate](Yin_C_F0623_v1.md#row), the same reverse list count and the limit \(\varepsilon\downarrow0\) prove the bound (22) there.
For the present use this gives
\[
       \log^+s_{h+1}^\downarrow(\mathcal B_z)=O((\log n)^2),
                  \qquad h=\lceil C_0\log n\rceil+1
\]
off the stated area exceptions, by further coordinate restriction.

Next apply the proof of [the fixed cutoff](Yin_C_F0625_v1.md#oblique) directly to \(\mathcal B_z\).
Take the coordinate columns on \(O_1\) with input \(B_+\) and transpose input \(C_+^{\mathsf T}\), using the output maps \(C_+,C_-\) respectively.
The degree, rank and common minor properties needed for the heights up to order \(h+1\) were verified after (4).
The coordinate visibility estimate (25) there follows from (6), with the ordinary recurrence and a single missing source site.
Indeed the source remains supported at that site, and the norm of the recovered output on \(O_1\) dominates the chosen coordinate.
At scale \(e^{-v_1}\Delta\) in that argument the full right and transpose sources have norm at most \(n^C e^{-t}\), and the outputs on \(O_1\) have polynomial norm by the two heights.
The maps in these pairings are the same at different members.

In [the comparison on the ordered grid](Yin_C_F0625_v1.md#cube) use \(2a+1\) columns, annihilating the full \(a\) coordinates at the center.
The crucial two-member identity here for unscaled solutions with respective inputs \(f,g\) is
\[
      Y_{t'}^{\mathsf T}(H_{0,t'}-H_{0,s})X_s
            = g^{\mathsf T} I^* C_+ X_s
                             -(I^* C_- Y_{t'})^{\mathsf T} f .
\]
It follows from the unbordered equations with sources \(B_+ I f,B_- I g\).
Thus score ordering gives the same right side bound for the scaled columns, without requiring equality of the two nullities.
The remainder of (26)–(28) there uses only the row count, this bound and the fixed nonzero pairing of the lifts.
In [the last projection argument](Yin_C_F0625_v1.md#last), (6) already gives the desired linear combination of output columns, without any further oblique map.
Omit the same coordinate sources over the disks and take all constant channel units to allow the fixed field coefficients.
The dimension beyond the common arbitrarily small fraction is \(O(n^{1/100+4/100+2/100+1/10}(1+\log n)^{2a+1})=o(n)\).
Extension from the selected \(h\) columns by the next singular value bound and the same exhaustion give (5).
The projection can be chosen measurably before the new probes by the [dense-list selection](Yin_C_F0633_v1.md#sketch).

<a id="matching"></a>
## Matching the responses by the actual columns

We now use the Gaussian probes on \(\mathcal E\).
In the separated case put \(A=\mathcal B_z\).
For the signed equivalence put \(A=S^{\mathsf T}\mathcal B_z\).
Thus for right and transpose columns write
\[
 X_f=Z B_+ I f,\qquad
 Y_g=Z^{\mathsf T}B_- I g'
   \qquad\big(g'=g\ \text{or}\ g'=Sg\ \text{respectively}\big).
\]
The number of initial probes, and of later probes for the alternating sign, is as in the [separated](Yin_C_F0633_v1.md#sketch) and [signed](Yin_C_F0642_v1.md#argument) transfers respectively, with \(r=2a\) in the cutoff.
Use the chosen letter \(*\) active in \(M_z\).

The [prescription of the larger target space](Yin_C_F0643_v1.md#prescription) applies to \(H_0\) in the indicated orientations, using identity drives.
In fact it uses the full coefficient nullity \(o(n)\), immediate from the two outer blocks and the rank comparison for \(M_z\), and the sparse drive equations on the ordinary sites.
With the permitted diagonal sign exceptions the signed coefficient matrix in the second orientation differs from the true transpose only on \(o(n)\) rows, and its ordinary and crossing equations agree exactly with the corresponding transpose equations.
Here only the two independent border lists and the original omissions enter the extra ranges in those equations.
For the second directions under separation of the numerator use [the joint prescription](Yin_C_F0631_v1.md#statement) for the nonconstant type.
When only the combined signed tuple is used and the numerator is inequivalent to its signed transpose, one may also prescribe each middle action and zero on the opposite side by simultaneous density on these two distinct types.
For a signed equivalence the [paired lifts (3)](Yin_C_F0645_v1.md#lifts) belong to the combined target, by the same calculation with the two supplementary summands deleted.
The actions used in these prescriptions do not depend on the input and output slots in the probe pairing.

Use the [several-center construction](Yin_C_F0643_v1.md#matching) with distinct first sites \(h_\nu\) from [the selection by minors](Yin_C_F0657_v1.md#visibility) and a list for every active color \(j\) there.
Use one further site when the numerator is separated or four in the case of a signed equivalence, in the chosen letter, for the second directions.
All lists have fixed widths.
We describe the replacement for the first matching step.
Use the [actual-column estimate](Yin_C_F0657_v1.md#statement) on the solution stack \(S_i\) at site \(i\), with at most two right and two transpose solutions.
The indicated \(P^{\rm out}\) fixes their forcing, which uses the common site mask of \(O_1\).
The independent probes may occur more than once.
The stack entries times \(\Delta\) have expression degree \(O(n)\) by the adjugate formula.
The lifted middle action gives \(N_*\mathcal V\ne0\) on the stable input ideal, since \(M_*\ne0\).
Use \(\mathcal T\) for the channel blocks of \(\mathscr I_\infty U^{-1}\).
The [reproduction formula (T)](Yin_C_F0657_v1.md#representation) gives, at every ordinary comparison site \(i\), matrices \(K_{i\nu j}\in\mathcal T\) with
\[
        N_* S_i=\sum_{\nu,j>0} N_* K_{i\nu j} N_j S_{h_\nu},\qquad
                   \|K_{i\nu j}\|\le e^{g_1/60}.                      \tag{7}
\]
The cost includes the full expansion of the unbordered equation with the norm tests in (1), or a single step under (2b).
Where only ordinary equations hold in the combined orientation we use precisely this single step.
Use (7) in each separate orientation, with zero actions at the sites chosen exclusively for the other list, or as a **single** simultaneous equation on the combined tuple in the exact sign case.
For the difference of two pairings each \(K_{i\nu j}\) acts on both copies of the corresponding list.

Impose all the common first equations of [the mixed derivative](Yin_C_F0636_v1.md#statement) and one further arbitrary row on the first axes.
Set the other lists to zero when imposing the restrictions on any one list.
At \(i\) prescribe \(K_{i\nu j}\) on the list \((\nu,j)\) at the initial member.
Indeed the source of a column increment is \(\bar d_l H_j^+X_{f,h_\nu}\) on each changed leaf \(l\) with row weight \(d_l\).
The transposed source is \(d_l(H_j^+)^{\mathsf T}Y_{g,h_\nu}\).
Under exact signs \(d_l=\sigma_j\bar d_l\), as needed for \(N_j\) on the second summand.
Thus adding the solutions of the prescribed problems reproduces both actual columns at \(i\) after the final marked channel multiplication, by (7).
All lists together cost at most \(e^{g_1/30}\) for large \(n\), since the individual right inverses cost \(e^{O((\log n)^3)}\).
This proves [the direction bound (7)](Yin_C_F0643_v1.md#matching) for each row normalized at the first component, with its own exceptional sites.
Only the original homogeneous matching equations enter the kernels for the marked tests.
No continuation or polynomial degree bound for \(K_{i\nu j}\) is required.

In the primary selection impose the transformed spread estimate (8) of the actual-column test and the uniform prescription tests on the original samples before any conditioning, as well as the size and norm tests used there.
Where the diagonal bound in (1) is used, choose deterministic \(\varepsilon_n\downarrow0\) so that \(\log(1+\max_{j,i}|(W_j)_{ii}|)\le\varepsilon_n g_1\) eventually almost surely.
Such a schedule follows by taking successive fixed tolerances with summable probabilities of any violation on the remaining tail.
The other goodness tests are the minor deficits and generic ranks for the selection by minors, and the appropriate determinant and probe heights.
The [cube argument](Yin_C_F0643_v1.md#selection) still starts from an event of probability above \(n^{-6}\) with those tests and disk failure.
In its four fixed parts use \(\lfloor\xi n/32\rfloor\) sites for each of the three leaf parts and all remaining sites as centers.
At the exposure and degree tests require all but at most \(\xi n/16\) of the centers to be available with at least \(\xi n/200\) eligible edges and marked degree between \(\xi b_n/1000\) and \(2b_n\) in every required cut and color.
The [simultaneous cut bounds](Yin_C_F0441_v1.md#statement) and independent row counts on each cut give these requirements outside \(o(n^{-6})\) failure on the size tests.
Indeed the unavailable sites cost \(o(n)\), and a fixed positive fraction of low-eligibility centers would violate the cut bound on those centers and the available leaves.
Each specified retained center has binomial marked mean at least \(\xi b_n/200\), so the probability of violating the degree bounds tends to zero and independence across centers gives the requisite exponential tail for any fixed positive fraction.
This supplies the pool for the selection by minors, and the missing fraction within the center part can be decreased further at will.
Use \(\theta=\xi/(10^7 k_2)\) for the packet count with packet length \(k_2\), since even \(n/6\) positive centers give at least \(n\xi b_n/(12000 k_2)\) complete packets eventually.
The cost of fixing all the primary sites is at most \(n^{4a+4}\) times a fixed factor for the basis indices, allowing disjoint lists for the separate orientations.
A common residue for \(k\) modulo an integer greater than \(2q(4a+4)\) suffices for exact equality of the border widths across the retained primary cube or a single secondary change, by the rank bound on the changed stars.
Use the common prefix lists of the Gaussian border throughout.
There are no other dimension labels.
At this point the conditional box, grouping and packet proof uses only the fixed axis counts, the degree bound \(2(4a+4)a\) on the primary increments in a determinant or cofactor, and the original choice of sparse sources.
The slots in (3) are constant in those increments at fixed level.
On the retained secondary event of polynomial mass use the [prescribed-coordinate implication](Yin_C_F0635_v1.md#statement) with the same menus of signed changes, the same full mixed kernels and its exponents \(6,1/100,1/100\).
The site tolerances for the finite intersections of the first prescriptions are chosen smaller than its center tolerance in sum.
The fraction \(\xi\) was chosen in the sparse estimate for fixed dimensions, so the lengths need no dependence on these tolerances.

<a id="separated"></a>
## Separated numerator

In this case use the [single-pair second directions](Yin_C_F0643_v1.md#matching), now with the lifts \(v,w_*\) of (6) and coefficient \(H_*^+\).
These lifts can be used in the original joint prescription.
Indeed its target contains products of the input lift and output row lift of the nonconstant type.
Equivalently, on the input side take the ideal generated by the nonconstant idempotent as in [the restricted prescription](Yin_C_F0643_v1.md#fewer).
Sandwiching the middle maps between the input idempotent and \(U^{-1}(P^{\rm out}\otimes I_b)U\), then multiplying on the right by \(U^{-1}\), gives all products of the chosen input columns and output rows after taking blocks.
The second idempotent has image obtained by applying \(U^{-1}\) to the lifted middle output and therefore has invertible middle action on that image, using the invertible middle substitution.
In particular \(v w_*^{\mathsf T}\) is available on the right, and its transpose on the opposite side.
The prescribed second direction uses just one of these actions and zero on the other side.

The pivot \(Y_{g,h_0}^{\mathsf T} H_*^+v\) at the remaining primary site \(h_0\) is visible relative to the projected norm of the transpose column by (6), since the transpose lift has nonzero pairing.
Thus the [one-column height test](Yin_C_F0633_v1.md#probes) applies with \(\Delta\mathcal B_z\), using the ordinary recurrence and a Gaussian row as there.
The first tests (7) and the original mixed estimate give [the same leaf inequality (8)](Yin_C_F0643_v1.md#matching) with first component \(w_*^{\mathsf T} H_*^+ X_{f,l}\).
The other components use the unmodified mixed terms, with \(Z\) and the probes in (3).
In particular after division by the pivot, subtraction and division by the distinguished edge weight the residual bound is \(e^{9g_1}\) on unit kernel vectors, as in [the passage to the limit](Yin_C_F0643_v1.md#recovery).
All cleared degrees are \(O(n)\).
The same fixed leaf spaces and the integrated \(n^{-6}\) bound give the observations with error at most \(e^{20g_1}\) for \(2a\) independent right probes.
By (6) the recovered coordinate is exactly \(C_+X_f\) times the nonzero scalar \(w_*^{\mathsf T}H_*^+v\).
The forcing for each column consists only of channel multiples of the masked Gaussian inputs.
Thus the [ordinary reconstruction and Gaussian comparison (9)](Yin_C_F0633_v1.md#sketch), using (5), give a further level-independent output exclusion of \(o(n)\) dimensions with first inverse logarithm \(o(n)\) in area.
Finally discard \(V\) and its channel copies on both sides, the omitted and reserved coordinates, and all the physical channel images and conjugates of additional output exclusions on both sides.
Equation (4) now gives the same estimate on the corresponding compression of \(G_z\).
The [fixed cutoff](Yin_C_F0625_v1.md#statement) and [logarithmic index](Yin_C_F0623_v1.md#statement) arguments, with (5) and further compression, bound the sum of the remaining positive inverse logarithms by \(o(n)\) in area.
In detail (5) costs \(O(n/(\log n)^4)\) per index through \(O(\log n)\), and beyond those indices one may use the original logarithmic cutoff directly on the further compression of \(G_z\).
The [middle comparison](Yin_C_F0621_v1.md#statement) and its centered area bounds give (2).

<a id="signed"></a>
## Signed equivalence of the numerator

The [two observations and second directions](Yin_C_F0645_v1.md#observations) require one more check for (3).
They recover a combination of the two outputs using a single triangular tuple.
Here the readout maps must give precisely the correction terms in our two chosen slots.

Work in the original group order on each side, writing the input of the transpose as \((u',c',r')\).
Define the surjective input map
\[
        \Phi\big((r,c,u),(u',c',r')\big)
                         =(r,r',c+S^{-\mathsf T}c').
\]
Define the output map \(\Psi\) by the same formula with \(\tau S^{-1}\) in place of \(S^{-\mathsf T}\).
For the [common triangular tuple (4)](Yin_C_F0641_v1.md#projection), denoted by \(\mathcal L\), we have
\[
                              \Psi N_j=\mathcal L_j\Phi .
\]
Indeed \(\sigma_j M_j^{\mathsf T}=\tau S M_j S^{-\mathsf T}\), the two upper coefficients are those of \(Q^*,Q^\sharp\), and the two terms in the last drift are \(-Jr-\tau S^{-1}P^{\mathsf T}r'\).
Take the same invertible substitution for the two systems, choosing one simultaneously on all their diagonal blocks.
The normalized input actions therefore descend under \(\Phi\) by the same words.
Write \(C_+ X=c+E_+ r\) and \(C_- Y=c'+E_-r'\).
The image of \(P^{\rm in}\) in the normalized algebra of \(\mathcal L\) is the map with the first two outputs zero and last output
\[
           z_0+E_+ r+S^{-\mathsf T} E_- r',\qquad z_0=c+S^{-\mathsf T}c'.
                                                                         \tag{8}
\]
This follows by applying \(\Phi\) after \(P^{\rm in}\), using the identity middle blocks.
That map is in the stable ideal.
Sandwiching arbitrary middle actions in the algebra of \(\mathcal L\) by it gives every channel image of (8) as last output, with the other outputs zero.
Thus any fixed scalar observation on \(\mathcal L\) with nonzero last row component recovers (8) through its final quotient by the same word argument as (6).
After multiplication by \(S^{\mathsf T}\) and restriction to \(O_1\) this gives exactly the sum of the two outputs in (3) with the first one multiplied by \(S^{\mathsf T}\).
For a pure \(X_f\) it gives \(Af\), and for a pure \(Y_g\) it gives \(A^{\mathsf T}g\).

Use the [paired lifts](Yin_C_F0645_v1.md#lifts) for the second directions.
The two observations (6)–(7) there still give scalar rows of \(\mathcal L\) with nonzero last components, because only the first triangular component of each input enters beyond the middle.
The earlier two upper groups are precisely \(r,r'\) in (8).
The visibility inequality (8) there follows using (8) and the ordinary recurrence in place of killing the two contributions by a projection.
For clarity, the inputs \(X_f,Y_g\) used individually in \(\Phi\) have last forcing in \(\mathcal L\) equal to \(I f,\tau I g\), respectively.
The other parts of \(B_+ I f,B_- I Sg\) disappear under \(\Psi\).
This also proves that the difference in the test with \(\tau=-1\) and the later probe \(q_j\) has **no \(q_j\) forcing** in this recovery system.
Explicitly with \(u=g^{\mathsf T}Ag\), the two terms carrying that probe are \(u\Phi(X_{q_j},0)\) and \(u\Phi(0,Y_{q_j})\).
The remaining last forcing is \((g^{\mathsf T}Aq_j-g^{\mathsf T}A^{\mathsf T}q_j)I g\).
The earlier equations are homogeneous, all before the ordinary omissions.
If the signs have exceptional diagonals, these statements for the common equation hold on the ordinary rows with all original input columns included, which suffices for the recovery from (8).
The separate cutoff still uses the actual transpose, whose normalized algebra is unchanged by putting the signs on the generators and on the corresponding substitution matrices.

Consequently the [four further sites and common weights](Yin_C_F0645_v1.md#second) apply unchanged to the two scalar rows.
Choose these sites by the original positive fraction selection after choosing those in the selection by minors.
It suffices here to span the observations on a fixed positive fraction since (8) supplies visibility relative to the output norm.
The weights in (9) there still cost \(e^{g_1/40}\), and the two jointly prescribed actions give the coefficient in (11) there with the present \(A\).
The degree, rank and [selection estimates](Yin_C_F0645_v1.md#selection) hold for the two height lists \(\Delta A,\Delta(A-A^{\mathsf T})/2\), including \(\Delta\) in each list.
In particular one takes the difference of the cofactors before maximizing.
The first matching (7) holds on all the selected columns with the same directions in this difference.
The same subtraction and marked tests therefore give the observed coordinate estimates of that proof at the two respective scales.

Apply [the ordinary recovery with the second probes](Yin_C_F0641_v1.md#recovery) to (8).
The recovery spaces for each possible leaf set and space can be chosen before the later probes since the only required Gaussian columns come from the initial probes.
The menu size \(\exp(Cn\log n)\), dimension count and integration over the later probes are unchanged.
These are the two projected tests there for the present \(A\).
Now [the Gaussian transfer](Yin_C_F0642_v1.md#argument) uses (5) with \(r=2a\), discarding the physical components of the excluded spaces on all channels so that channel multipliers commute with the projection.
For its final comparison discard also the spans in (4) and the ordinary omissions.
The final compressed \(A\) is precisely \(\Pi S^{\mathsf T}G_z\Pi^{\mathsf T}\).
Thus the [last signed logarithm argument](Yin_C_F0642_v1.md#comparison) uses the original completed middle matrix, with the same ordinary block norm bound and sign.
As in the separated case, one can use the original logarithmic cutoff after this last compression for the terms beyond the logarithmic index.
This proves (2) also under the signed equivalence.

In both cases the stated mean and centered conclusions follow from [the centered kernel bounds](Yin_C_F0510_v1.md#centering).
The height arguments and the fixed tests use the same order of fixed tolerances, further finite level exclusions and countable exhaustion as the two cited transfers.
All added tests on the original samples hold eventually almost surely or outside area tending to zero, with the polynomial error rates for the minor deficits and the summable uniform sparse tests as above.
Thus no assumption on dependence between different sizes is needed.

## Current assessment

[Selected decision](#decision-slots-reviewed)

## Assessment history

### Decision slots-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:10 |
| status | open |
| reason | An initial inverse with two stable maps gives a direct cutoff and a paired quotient for the strict case. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A strict numerator](#statement) | Both alternatives and concentration relaxations, with the direct modified inverse proof. |
| argument | [Stable input and output maps](#argument) | Whole argument for the actual columns in the three-group system. |
| support | [Cutoff](#cutoff) | Estimate (5) before the final test and kernel exclusions. |
| support | [Actual responses](#matching) | First directions from common projections of the actual solutions. |
| support | [The separated test](#separated) | Single-pair transfer and logarithmic comparison. |
| support | [The signed quotient](#signed) | Two solutions, cancellation of the later input in the alternating test and both final limits. |
| support | [the arbitrary multiplicity proof](Yin_C_F0659_v1.md#statement) | Context for the alternative direct proof at a single type. |
| dependency | [the construction of the channel actions](Yin_C_F0643_v1.md#actions) | Normalized input and output algebras and the earlier full identity. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Convergence on actual singular samples. |
| dependency | [logarithmic index](Yin_C_F0623_v1.md#statement) | Strict numerator hypotheses and logarithmic cutoff. |
| dependency | [pairwise separation (1)](Yin_C_F0643_v1.md#statement) | Testing the noisy pairs of both diagonal pencils. |
| dependency | [separation for \(M_z\)](Yin_C_F0561_v1.md#statement) | Separation tested for the nonconstant type. |
| dependency | [signed equivalence](Yin_C_F0645_v1.md#statement) | Signed equivalence with the prescribed noise signs. |
| dependency | [strict pair property](Yin_C_F0424_v1.md#pairs) | Uniqueness of the intertwiner up to scalar. |
| dependency | [the span condition (2a)](Yin_C_F0657_v1.md#partial) | Relaxations and the aggregate concentration hypothesis. |
| dependency | [the three-block system and the middle inverse \(G_z\)](Yin_C_F0621_v1.md#border) | The original rank-k Gaussian border and its constrained inverse. |
| dependency | [prescription of the larger target space](Yin_C_F0643_v1.md#prescription) | Auxiliary matrix units and the prescription on the larger algebra. |
| dependency | [simultaneous density on the diagonal types](Yin_C_F0628_v1.md#actions) | Nonconstant selectors and simultaneous density. |
| dependency | [the fixed cutoff](Yin_C_F0625_v1.md#oblique) | Smaller site set and estimates for the initial matrix. |
| dependency | [calculation with the trace on copies](Yin_C_F0623_v1.md#active) | Reading a coordinate using words in the stable ideal. |
| dependency | [the logarithmic cutoff](Yin_C_F0623_v1.md#certificates) | Choice of the initial independent Gaussian lists and widths. |
| dependency | [visibility recurrence (15)–(18)](Yin_C_F0623_v1.md#spread) | Spread for the scaled columns and comparison in the working norm. |
| dependency | [reverse restoration](Yin_C_F0623_v1.md#deletion) | Reverse restoration with the known source. |
| dependency | [restored row estimate](Yin_C_F0623_v1.md#row) | Probability estimate on a single restored row. |
| dependency | [the comparison on the ordered grid](Yin_C_F0625_v1.md#cube) | Two-member pairing and ordered subtraction. |
| dependency | [the last projection argument](Yin_C_F0625_v1.md#last) | Common projection independent of the level. |
| dependency | [ordinary reconstruction and Gaussian comparison (9)](Yin_C_F0633_v1.md#sketch) | Selection before fresh probes and the separated Gaussian transfer. |
| dependency | [the Gaussian transfer](Yin_C_F0642_v1.md#argument) | Two signed probe tests and comparison. |
| dependency | [the joint prescription](Yin_C_F0631_v1.md#statement) | Independent directions on a separated nonconstant type. |
| dependency | [paired lifts](Yin_C_F0645_v1.md#lifts) | The simultaneous directions for a signed pair. |
| dependency | [the same leaf inequality (8)](Yin_C_F0643_v1.md#matching) | Common equations for the first lists and the resulting leaf relation. |
| dependency | [the selection by minors](Yin_C_F0657_v1.md#visibility) | Selecting the first sites by transformed exterior minors. |
| dependency | [actual-column estimate](Yin_C_F0657_v1.md#statement) | Actual solution columns with masked Gaussian forcing. |
| dependency | [reproduction formula (T)](Yin_C_F0657_v1.md#representation) | The controlled stable representation (7). |
| dependency | [the mixed derivative](Yin_C_F0636_v1.md#statement) | Common equations and mixed cofactor bound. |
| dependency | [cube argument](Yin_C_F0643_v1.md#selection) | Simultaneous primary event and dimension labels. |
| dependency | [simultaneous cut bounds](Yin_C_F0441_v1.md#statement) | Eligibility in each fixed cut. |
| dependency | [prescribed-coordinate implication](Yin_C_F0635_v1.md#statement) | Recovery of the first component with the original kernels. |
| dependency | [the restricted prescription](Yin_C_F0643_v1.md#fewer) | Selecting only nonconstant types for the second variation. |
| dependency | [one-column height test](Yin_C_F0633_v1.md#probes) | Relative height for the transpose pivot. |
| dependency | [the passage to the limit](Yin_C_F0643_v1.md#recovery) | Integration of the scalar inequalities and passage to the disk. |
| dependency | [fixed cutoff](Yin_C_F0625_v1.md#statement) | Bound after projection for all larger indices. |
| dependency | [middle comparison](Yin_C_F0621_v1.md#statement) | Compression and centered singular logarithms. |
| dependency | [two observations and second directions](Yin_C_F0645_v1.md#observations) | The two scalar observations and their prescribed directions. |
| dependency | [common triangular tuple (4)](Yin_C_F0641_v1.md#projection) | The quotient with the two upper groups and one common middle group. |
| dependency | [four further sites and common weights](Yin_C_F0645_v1.md#second) | Selection of the final sites and weights. |
| dependency | [selection estimates](Yin_C_F0645_v1.md#selection) | Separate cofactor heights for the alternating transfer. |
| dependency | [the ordinary recovery with the second probes](Yin_C_F0641_v1.md#recovery) | Independence of the later probes and ordinary recovery. |
| dependency | [last signed logarithm argument](Yin_C_F0642_v1.md#comparison) | Last logarithm of the original compressed inverse. |
| dependency | [the centered kernel bounds](Yin_C_F0510_v1.md#centering) | Uniform centered kernel norms and convergence of moments. |

### Decision slots-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:20 |
| status | proved |
| reason | The independent review verifies the initial cutoff before restricting the inputs, the matching cost and the signed quotient with cancellation of the later forcing, including the two relaxed tests and the aggregate version. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A strict numerator](#statement) | Both alternatives and concentration relaxations, with the direct modified inverse proof. |
| argument | [Stable input and output maps](#argument) | Whole argument for the actual columns in the three-group system. |
| support | [Cutoff](#cutoff) | Estimate (5) before the final test and kernel exclusions. |
| support | [Actual responses](#matching) | First directions from common projections of the actual solutions. |
| support | [The separated test](#separated) | Single-pair transfer and logarithmic comparison. |
| support | [The signed quotient](#signed) | Two solutions, cancellation of the later input in the alternating test and both final limits. |
| support | [the arbitrary multiplicity proof](Yin_C_F0659_v1.md#statement) | Context for the alternative direct proof at a single type. |
| dependency | [the construction of the channel actions](Yin_C_F0643_v1.md#actions) | Normalized input and output algebras and the earlier full identity. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Convergence on actual singular samples. |
| dependency | [logarithmic index](Yin_C_F0623_v1.md#statement) | Strict numerator hypotheses and logarithmic cutoff. |
| dependency | [pairwise separation (1)](Yin_C_F0643_v1.md#statement) | Testing the noisy pairs of both diagonal pencils. |
| dependency | [separation for \(M_z\)](Yin_C_F0561_v1.md#statement) | Separation tested for the nonconstant type. |
| dependency | [signed equivalence](Yin_C_F0645_v1.md#statement) | Signed equivalence with the prescribed noise signs. |
| dependency | [strict pair property](Yin_C_F0424_v1.md#pairs) | Uniqueness of the intertwiner up to scalar. |
| dependency | [the span condition (2a)](Yin_C_F0657_v1.md#partial) | Relaxations and the aggregate concentration hypothesis. |
| dependency | [the three-block system and the middle inverse \(G_z\)](Yin_C_F0621_v1.md#border) | The original rank-k Gaussian border and its constrained inverse. |
| dependency | [prescription of the larger target space](Yin_C_F0643_v1.md#prescription) | Auxiliary matrix units and the prescription on the larger algebra. |
| dependency | [simultaneous density on the diagonal types](Yin_C_F0628_v1.md#actions) | Nonconstant selectors and simultaneous density. |
| dependency | [the fixed cutoff](Yin_C_F0625_v1.md#oblique) | Smaller site set and estimates for the initial matrix. |
| dependency | [calculation with the trace on copies](Yin_C_F0623_v1.md#active) | Reading a coordinate using words in the stable ideal. |
| dependency | [the logarithmic cutoff](Yin_C_F0623_v1.md#certificates) | Choice of the initial independent Gaussian lists and widths. |
| dependency | [visibility recurrence (15)–(18)](Yin_C_F0623_v1.md#spread) | Spread for the scaled columns and comparison in the working norm. |
| dependency | [reverse restoration](Yin_C_F0623_v1.md#deletion) | Reverse restoration with the known source. |
| dependency | [restored row estimate](Yin_C_F0623_v1.md#row) | Probability estimate on a single restored row. |
| dependency | [the comparison on the ordered grid](Yin_C_F0625_v1.md#cube) | Two-member pairing and ordered subtraction. |
| dependency | [the last projection argument](Yin_C_F0625_v1.md#last) | Common projection independent of the level. |
| dependency | [ordinary reconstruction and Gaussian comparison (9)](Yin_C_F0633_v1.md#sketch) | Selection before fresh probes and the separated Gaussian transfer. |
| dependency | [the Gaussian transfer](Yin_C_F0642_v1.md#argument) | Two signed probe tests and comparison. |
| dependency | [the joint prescription](Yin_C_F0631_v1.md#statement) | Independent directions on a separated nonconstant type. |
| dependency | [paired lifts](Yin_C_F0645_v1.md#lifts) | The simultaneous directions for a signed pair. |
| dependency | [the same leaf inequality (8)](Yin_C_F0643_v1.md#matching) | Common equations for the first lists and the resulting leaf relation. |
| dependency | [the selection by minors](Yin_C_F0657_v1.md#visibility) | Selecting the first sites by transformed exterior minors. |
| dependency | [actual-column estimate](Yin_C_F0657_v1.md#statement) | Actual solution columns with masked Gaussian forcing. |
| dependency | [reproduction formula (T)](Yin_C_F0657_v1.md#representation) | The controlled stable representation (7). |
| dependency | [the mixed derivative](Yin_C_F0636_v1.md#statement) | Common equations and mixed cofactor bound. |
| dependency | [cube argument](Yin_C_F0643_v1.md#selection) | Simultaneous primary event and dimension labels. |
| dependency | [simultaneous cut bounds](Yin_C_F0441_v1.md#statement) | Eligibility in each fixed cut. |
| dependency | [prescribed-coordinate implication](Yin_C_F0635_v1.md#statement) | Recovery of the first component with the original kernels. |
| dependency | [the restricted prescription](Yin_C_F0643_v1.md#fewer) | Selecting only nonconstant types for the second variation. |
| dependency | [one-column height test](Yin_C_F0633_v1.md#probes) | Relative height for the transpose pivot. |
| dependency | [the passage to the limit](Yin_C_F0643_v1.md#recovery) | Integration of the scalar inequalities and passage to the disk. |
| dependency | [fixed cutoff](Yin_C_F0625_v1.md#statement) | Bound after projection for all larger indices. |
| dependency | [middle comparison](Yin_C_F0621_v1.md#statement) | Compression and centered singular logarithms. |
| dependency | [two observations and second directions](Yin_C_F0645_v1.md#observations) | The two scalar observations and their prescribed directions. |
| dependency | [common triangular tuple (4)](Yin_C_F0641_v1.md#projection) | The quotient with the two upper groups and one common middle group. |
| dependency | [four further sites and common weights](Yin_C_F0645_v1.md#second) | Selection of the final sites and weights. |
| dependency | [selection estimates](Yin_C_F0645_v1.md#selection) | Separate cofactor heights for the alternating transfer. |
| dependency | [the ordinary recovery with the second probes](Yin_C_F0641_v1.md#recovery) | Independence of the later probes and ordinary recovery. |
| dependency | [last signed logarithm argument](Yin_C_F0642_v1.md#comparison) | Last logarithm of the original compressed inverse. |
| dependency | [the centered kernel bounds](Yin_C_F0510_v1.md#centering) | Uniform centered kernel norms and convergence of moments. |
| review | [Independent review](../audits/reviews/Yin_R_F0665_v1.md#finding) | Independent review of the stable maps, singular index bound and signed quotient for a single strict numerator. |
