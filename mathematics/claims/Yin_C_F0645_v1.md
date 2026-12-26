---
author: Yin
---

# Signed arrays when every active letter occurs in the denominator

We consider [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) with the actual Moore–Penrose convention.
In [the comparison with a marked letter outside the denominator](Yin_C_F0642_v1.md#statement), the marked coefficient changes only the middle block of the enlarged pencil.
The extra test for the negative sign uses the skew part of a projected inverse.
We retain that error scale while allowing the kernels and the oblique projections to move across the marked trials.

<a id="statement"></a>
## A sufficient condition on the denominator

Use the hypotheses of that signed comparison **except** for the existence of an active letter absent from \(Q\).
In particular use
\[
           M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},
      \qquad R=D-CQ^\dagger B,\qquad
           (S M_j)^{\mathsf T}=\tau\sigma_j S M_j,\qquad \sigma_0=1
\]
on the drift and noise coefficients, with invertible \(S\) over \(F=\mathbb C(z)\), \(\tau=\pm1\), \(\sigma_j=\pm1\).
Here \(p=m+q\) is the order of the generically strictly expanding numerator, with active noise and inequivalent to constants.
Assume \(Q(s)\) injective at the free standard semicirculars.
After deterministic simultaneous diagonal unitary conjugation on the sites the active off-diagonal matrices have transpose signs \(\sigma_j\), and almost surely at most \(o(n)\) sites have any nonzero negative-sign diagonal.
Use (L-off), (D-trunc) and arbitrary coupling over sizes.

Assume that **every strict diagonal factor of \(Q\) has at least one nonzero noise coefficient**.
Then almost surely
\[
                 \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D(s)-C(s)Q(s)^{-1}B(s)} .              \tag{1}
\]
The mean measures converge weakly.
Centered logarithmic potentials converge in every finite local power almost surely and in all positive finite moments of the disk norm errors.
Use algebraic multiplicities with weights \(1/(mn)\), normalized free channel trace and affiliated inverse.
This also holds on any deterministic subsequence satisfying the hypotheses.
There is no equality required between the two kernels and no restriction on the sets of sites supporting them.
We give a more general algebraic condition in [the matching calculation](#matching).

Our earlier [matching argument for moving kernels](Yin_C_F0643_v1.md#statement) uses independent prescriptions in the two orientations for the last derivative under a separation condition.
Here a common action on both orientations suffices.
We will use the simultaneous interpolation argument for a **single** tuple, also used in that matching proof, and construct the two linked actions explicitly.

<a id="argument"></a>
<a id="square"></a>
## A square system for the repeated projection

Work on the [ordinary sites with the diagonal exceptions](Yin_C_F0641_v1.md#projection) of the signed comparison.
Use its letters in the conjugated basis, its source schedule \(s_n\), omissions \(T_0\), ordinary sites \(O\), reserved sites \(A_{\rm res}\) and \(O_1=O\setminus A_{\rm res}\).
Write
\[
          K=\ker Q,\quad L_0=\ker Q^*,\quad k=\dim K,\quad
          \mathcal E=(\mathbb C^{O_1})^p .
\]
Use \(G_z\) for the [constrained middle inverse](Yin_C_F0621_v1.md#border).
Let \(V\) on \(O_1\) be the restriction of the sum of all individual site spans of \(K,L_0\) and their conjugates.
Write \(v_0=\dim V\).
Use the same oblique projection \(\mathcal R\) onto \(V^\perp\) along the first \(v_0\) columns of the independent Gaussian list of width \(s_n\), repeated on every channel, extending by zeros.
All Gaussian columns here are drawn with independent centered circular entries of absolute second moment \(1/n\).
We need the matrix
\[
                  A=\mathcal R^{\mathsf T} S^{\mathsf T}G_z\mathcal R
\]
on \(\mathcal E\).
The projections will generally differ at different corners even if their ranks agree.

Use [the square projection equations (1)](Yin_C_F0624_v1.md#pencil) with the following changes.
In place of \(Q_b^*\) on both additional groups use a matrix \(N_0\) consisting of \(p q\) copies of
\[
                     Q\oplus Q^*\oplus\bar Q\oplus Q^{\mathsf T}.
\]
All transposes here are of the evaluated matrices.
For indices \(1\le i\le p,\ 1\le j\le q\), add the four \(j\)-th channels from the corresponding copy into output \(i\) of the contraction \(\mathcal D\).
Then \(I^*\mathcal D\ker N_0=I^*\mathcal D\ker N_0^*=V^p\), using the inclusion \(I\) from \(\mathcal E\).
Put \(d=4pq k,\ d_X=d_Y=p v_0\) in the two projection systems and take
\[
                   P_Y=\mathcal R,\qquad P_X=\overline{\mathcal R}
\]
on \(\mathcal E\).
Use columns repeated by channel, so the two lists \(G_Y,G_X\) there are \(I_p\) tensored with the first \(v_0\) Gaussian columns and their conjugates, respectively.
All the other supplementary lists are independent of this list and one another and use the same prefix convention as in the square equations.
Use the Gaussian border for the three-block system \(H_E\) there.

The proof of those equations applies since \(\bar V=V\).
Indeed the projection of \(S_w\) onto \(\ker N_0^*\) is onto.
The projection of \(S_\xi\) there is complementary to the range of \(\pi_{\ker N_0^*}\mathcal D^* I\), of rank \(p v_0\).
The transpose constraints on the other side use the corresponding ranks for \(\ker N_0\).
The two projections along the Gaussian ranges are transverse by the one \(v_0\)-square projection onto \(V\) and its conjugate, with polynomial norm bounds outside summable failures.
No independence between those two projections or between their copies is used.
Thus with \(L\) the resulting matrix and \(Z=L^{-1}\), we have
\[
             A=S^{\mathsf T} J_g^* Z J_f,\qquad
                  \Delta=\det L=c\,\det(R-z),\quad c\ne0 .              \tag{2}
\]
The last multiplier is independent of \(z\) and may vary with the sample.
Here \(J_f,J_g\) are the fixed input and output slots in the square equations.
We used \(P_X^*=\mathcal R^{\mathsf T}\), which commutes with the channel factor.
These identities hold at nonsingular levels.
Use the ordinary transpose of the probe row throughout so that all level-dependent entries are rational.
The rank and transversality requirements concern the original samples, imposed jointly with any failure event before selecting comparisons.

At common labels \((k,v_0)\), all added slots are fixed and every interior letter change has just the physical increment in
\[
                    \mathcal H=H_0\oplus N_0\oplus N_0
\]
where \(H_0\) is the three-block system without border.
Write \(a=p+2q+8p q^2\) for the physical order, and \(\mathcal H_j\) for the coefficient matrices of this tuple on \(O\), where every transpose and conjugation of the letters is represented by the specified sign.
The same representation holds on the crossing rectangles.
The actual diagonal exceptions in \(T_0\) are not changed.
The fully signed-coefficient tuple evaluated at all sites can differ from the actual physical matrix in \(o(n)\) rows, which preserves the \(o(n)\) nullity bound at regular levels.
Indeed all four additional diagonal factors have nullity \(k=o(n)\), and \(M_z\) differs from its invertible completion by rank \(O(k)\).

<a id="lifts"></a>
## The paired channel maps

Write \(H_j^+=\mathcal H_j,\ H_j^-=\sigma_j\mathcal H_j^{\mathsf T}\), and \(N_j=\operatorname{diag}(H_j^+,H_j^-)\).
For the second orientation reverse the first three groups when discussing triangularity.
Use the [normalized input algebra and stable noise ideal](Yin_C_F0643_v1.md#actions) for this combined tuple.
Choose an invertible substitution
\(\mathscr U=\sum_j N_j\otimes U_j\) with \(U_0=I\) on this whole system.
The constant diagonal types have such a substitution since \(Q\) is full and signs, transposition and conjugation of coefficients preserve fullness.
Taking common multiples of substitution sizes and intersecting determinant open sets as in [the amplified construction](Yin_C_F0623_v1.md#active) gives a common choice.
Use \(\mathscr U_\pm,\mathscr M_\pm\) for the substitutions on the two summands and their middle blocks.
Let \(\mathscr I_\infty\) be the stable power of the ideal of the normalized noises.
Write \(\mathcal T\) for the span of the auxiliary blocks of \(\mathscr I_\infty\mathscr U^{-1}\), which give pairs of maps from output to input.

There are linear lifts \(v_\pm(t),w_\pm(t)\) of an arbitrary middle column \(t\), with first component zero in \(v_\pm\) and last component zero in \(w_\pm\) in the corresponding triangular orders.
Both have middle component \(t\), with zeros on the extra groups.
For any middle columns \(t,b\), the pair
\[
          K_+=v_+(t)w_+(S^{\mathsf T}b)^{\mathsf T},\qquad
          K_-=\tau v_-(S^{\mathsf T}t)w_-(b)^{\mathsf T}              \tag{3}
\]
belongs jointly to \(\mathcal T\).
No equality of the higher components of the two lifts is assumed.

To verify this note that the two middle representations have
\[
           M_j^-=\sigma_j M_j^{\mathsf T}
                    =\tau S M_j S^{-\mathsf T},\qquad
           \mathscr M_-=\tau S\mathscr M_+ S^{-\mathsf T}
\]
with the auxiliary identity implicit.
The normalized generators on them are intertwined by \(S^{\mathsf T}\).
Hence both strict representations are equivalent and the common type is inequivalent to all the constant types.
By the [simultaneous density and power argument](Yin_C_F0628_v1.md#actions), take a common idempotent on the combined tuple of the form
\[
                   \iota_\pm\pi_\pm,\qquad
       \iota_\pm=\begin{pmatrix}0\\I\\F_\pm\end{pmatrix},\qquad
       \pi_\pm=(E_\pm,I,0)
\]
in the two triangular orders, zero on the additional groups, in every power of the noise ideal.
Indeed prescribe identity on the common middle simple and zero on all constant simples in the noise ideal, raise to kill the constant diagonal groups and square again.
Sandwiching arbitrary lifts then gives
\[
       \iota_+ C_0\pi_+,\qquad
       \iota_- S^{\mathsf T} C_0 S^{-\mathsf T}\pi_-
\]
simultaneously in \(\mathscr I_\infty\), for every amplified middle matrix \(C_0\).
Take the first auxiliary component of \(\iota_\pm(t\otimes e_1)\) for \(v_\pm(t)\) and take
\[
       w_\pm(t)^{\mathsf T}
          =(t^{\mathsf T}\otimes e_1^{\mathsf T})
                  \mathscr M_\pm\pi_\pm\mathscr U_\pm^{-1}
                                               (I_a\otimes e_1).
\]
Triangularity gives the claimed supports and middle entries.
Now take \(C_0=(t b^{\mathsf T}S\otimes E_{11})\mathscr M_+\).
Its mate is \(\tau (S^{\mathsf T}t b^{\mathsf T}\otimes E_{11})\mathscr M_-\).
Right multiplication by \(\mathscr U^{-1}\) and extraction of the first diagonal auxiliary block give exactly (3).

Use the [single-list prescription for the combined tuple](Yin_C_F0643_v1.md#prescription) on identity drives with the two orientations simultaneously.
We specify its hypotheses here.
For a list of disjoint sparse drives on available sites with scalar least stretch at least \(1/(3n)\), use the block diagonal solution with columns
\[
                Z\sum_l \bar d_l I_l,\qquad
                     Z^{\mathsf T}\sum_l\bar d_l\pi_l^{\mathsf T}
\]
restricted to the physical sites.
Here \(I_l,\pi_l\) mean physical insertion and extraction, \(d_l\) are the oriented differences of a fixed noise color on that axis, and the orientations are in the original group order for actual multiplication.
By [the ordinary equations for the enlarged square](Yin_C_F0631_v1.md#gaussian) both sets of columns satisfy the combined equations with the same scalar forces, modulo the omitted ranges and supplementary columns.
Conjugated omitted ranges agree with the original ones by the off-diagonal signs.
Besides the original omitted columns, the ranges on the first side are generated by the border columns, \(G_Y,S_w,S_\xi\), and on the second by the conjugate of the opposite border columns and \(\bar G_X,\bar T_w,\bar T_\xi\).
Here \(G_Y=\bar G_X\) and its channel repetitions need be included only once.
All other generating lists are independent with the respective original masks.
Thus on taking their union one still has a fixed number of independent lists of width \(O(s_n)\).
Use the same availability test for that union, losing \(o(n)\) sites.

The scalar trace argument on the combined tuple, the drift inclusion and the old nullity estimate in the single-list proof apply to these equations.
They require the signed identities on \(O\) and the crossing rectangles only, since the rank estimate for the full coefficients tolerates the \(o(n)\) difference already noted.
In particular the enlarged prescription holds with no separation hypothesis and with arbitrary common conditions and coordinate deletions within the cited counts.
For each fixed tolerance use at least \(4a^2\) axes beyond those restrictions, at cost \(e^{O((\log n)^3)}\) off the tolerated fraction of sites.
This covers (3) and also the first directions to be used in matching.

<a id="matching"></a>
## Reproducing the full solutions and reading the middle component

Fix a marked letter \(*\) active on the middle and write \(D_*=\mathcal H_*,\ \sigma=\sigma_*\).
For the first directions we use only
\[
            N_*\sum_{j>0} K_j N_j=N_*,
                    \qquad K_j\in\mathcal T .                          \tag{4}
\]
Existence over the field for at least one such letter suffices in place of the extra hypothesis on \(Q\).
Indeed if every strict factor of \(Q\) is noisy the same holds for all the signed, transposed or conjugated factors.
The [left multiples argument for (4)](Yin_C_F0643_v1.md#actions) gives an identity on the whole tuple since the normalized noises have zero common kernel on each simple and the prescription can be lifted simultaneously.
Here a strict flag is used in each orientation after reversing the transposed block order.

Use \(X_f\) and \(Y_g\) for the physical parts of \(Z J_f f\) and \(Z^{\mathsf T}\bar J_g S g\), respectively.
The latter column is the transpose of the row in the probe \(g^{\mathsf T}Af\), since \(A=S^{\mathsf T}J_g^* Z J_f\).
Write \(x_f\) for the middle component of \(X_f\) and \(y_g=S^{-\mathsf T}(Y_g)_{\rm mid}\).
Thus
\[
      x_f=G_z\mathcal R f,\qquad
      y_g=S^{-\mathsf T}G_z^{\mathsf T}S\mathcal R g,\qquad
      \mathcal R^{\mathsf T} S^{\mathsf T}(x_f,y_g)=(Af,A^{\mathsf T}g).
\]
Here the complex conjugation on \(J_g\) in the transpose source means entrywise conjugation of the fixed slot matrix.
The first component \(r_f\) of \(X_f\) lies in \(L_0\) and the last of the initial three groups in \(Y_g\), denoted by \(s_g\), lies in \(\overline K\), by the square equations.
In particular \((r_f,0,x_f)\) and \((0,s_g,y_g)\) satisfy [the same triangular tuple (4)](Yin_C_F0641_v1.md#projection) on \(O\), with last forces \(\mathcal R f,\tau\mathcal R g\), respectively, modulo the omitted ranges.

Use one pair \(f,g\) or also the exchanged pair for the cofactor difference as in [the mixed derivative for two pairs](Yin_C_F0641_v1.md#mixed).
Stack all the corresponding \(X_{f,i},Y_{g,i}\) as one column \(S_i\) at a site \(i\), with at most \(4a\) entries.
Use one set of primary sites \(h_1,\ldots,h_{4a}\) for the first group of axes, with a list in each active color at each of these sites.
Use a disjoint list of four further primary sites for the second group of axes, all in the marked color.
Stack the increments over all primary sites, with full physical insertion and extraction at the primary end and \(I_i D_*,D_*\pi_i\) at the secondary end.
Use zeros on unused slots in each group and the same padding for the secondary site as in [the matching equations](Yin_C_F0643_v1.md#matching).
Choose the first and then second list lengths by the counts there, using the fixed total width and both pairs for the mixed derivative.
Take every list long enough separately, solving with all the other lists set to zero.
Use the finite intersections over lists and allowed deletions at reduced site tolerances.

By [the selection of multiple primary sites](Yin_C_F0643_v1.md#sites) we may require on the retained levels for all but a small fixed fraction of the comparison sites
\[
             S_i=\sum_{\nu=1}^{4a} c_{i\nu} S_{h_\nu},
                    \qquad |c_{i\nu}|\le e^{g_1/100},\qquad
                       g_1=n/(\log n)^6 .                             \tag{5}
\]
Here the degrees of the entries multiplied by \(\Delta\) are \(O(n)\) after clearing fixed rational factors.
This follows directly by (2) and the adjugate formula.
The selection by pivot distances with the simultaneous deficit tests for the minors uses only the fixed column count, so (5) permits the two pairs in one list.
For each first list at \(h_\nu\) of color \(j\) use the combined prescription \(c_{i\nu}K_j\), respecting the common first equations and one arbitrary extra row on these axes.
The row change is \(d_l\mathcal H_j\), and the column change is \(\bar d_l\mathcal H_j\).
On transposition \(d_l=\sigma_j\bar d_l\), precisely the factor in \(N_j\) on the second summand.
Therefore (4) and (5) give both matching equations for both pairs, with first component one at cost at most \(e^{g_1/30}\) for large \(n\), exactly as in the matching calculation.
Use the kernel given by those equations homogenized by \(\xi_0\) together with the common first equations of the mixed derivative.
For any row normalized at the first component the extra equation on the other components thus gives restriction norm at least \(e^{-g_1/20}\), outside the allowed site fraction.
The finite polynomial choices have degree \(O(n)\), as the matching equations themselves are used, without incorporating the chosen coefficients \(c_{i\nu}\).

<a id="observations"></a>
## Two observations with the same middle row

Fix \(t,b\) with both \(t^{\mathsf T}S M_*\) and \(b^{\mathsf T}S M_*\) nonzero over \(F\).
For instance take the same standard column for both, excluding zeros and poles in the regular charts.
For the primary site measurements define
\[
 \begin{split}
      d'_{f,i}&=w_+(S^{\mathsf T}b)^{\mathsf T}D_* X_{f,i},\\
      b'_{g,i}&=\tau\sigma\,Y_{g,i}^{\mathsf T}D_* w_-(b).
 \end{split}                                                         \tag{6}
\]
For the secondary leaves define
\[
 \begin{split}
      d''_{f,l}&=v_-(S^{\mathsf T}t)^{\mathsf T}D_* X_{f,l},\\
      b''_{g,l}&=\tau\sigma\,Y_{g,l}^{\mathsf T}D_* v_+(t).
 \end{split}                                                         \tag{7}
\]
The minus lifts are read in the original order in these formulas.
The two rows in (6) are one scalar observation \(\rho_b\) applied to \((r_f,0,x_f)\) and \((0,s_g,y_g)\) respectively.
Indeed \(w_+\) and \(w_-\) vanish at their respective last triangular groups, so only \(r_f,s_g\) enter beyond the middle, since the noise coefficients in the first three groups are block diagonal.
The first middle row is \(b^{\mathsf T}S M_*\).
The second one is \(\tau\sigma b^{\mathsf T} M_*^{\mathsf T} S^{\mathsf T}=b^{\mathsf T} S M_*\).
Give \(\rho_b\) these common middle coefficients and the two respective earlier-group coefficients.
Exactly the same argument applies to (7), with \(v_-\) vanishing on the last group in original order and \(v_+\) on the first.
It gives another scalar row \(\rho_t\) with middle component \(t^{\mathsf T}S M_*\).
The two rows need not have the same coefficients on the other groups.

For any combination of the columns in (6), the [visibility proof for the triangular tuple](Yin_C_F0641_v1.md#visibility) gives, off an arbitrarily small fixed fraction of sites, a lower bound
\[
             e^{-2(\log n)^3}\left\|\mathcal R^{\mathsf T}
                                      S^{\mathsf T}z_0\right\|          \tag{8}
\]
on the modulus of that combination, with \(z_0\) the corresponding combination of \(x_f,y_g\).
Only the displayed projected norm is needed.
In fact the selector in that proof has zero earlier rows and can act arbitrarily on the last component.
A nonzero middle component of \(\rho_b\) therefore suffices to recover the last component up to fixed images of the two kernels.
The projection kills these terms.
The use of the final noise generator there to recover all observed coordinates is unnecessary here.
Use (8) simultaneously for every combination, with the original masked probes in the two ranges.
The same selector and minimal row argument for \(\rho_t\) recover the projected middle solution from a scalar observation on leaves.
Neither statement requires a bound on the other components.

<a id="second"></a>
## Contracting the second directions

Stack the rows \((d'_{f,i},b'_{g,i})\), including the other pair if used, into a matrix with at most four columns.
Apply the selection for (5) again on the same pool after excluding the first sites.
Choose the four further primary sites by this argument, with \(4\) in place of \(4a\).
It gives every row on a fixed positive fraction of sites as a combination of the selected rows of coefficient cost \(e^{g_1/100}\), off the common vanishing relative area.
Use (8) at a smaller exception fraction.
It follows for every combination of the projected columns \(Af,A^{\mathsf T}g\) and their exchanged versions that its norm is at most \(e^{g_1/60}\) times the norm of the corresponding combination at the four selected sites.
Indeed for each such combination at least one of the retained sites meets (8).

Consequently for any probe \(h\) of polynomial norm, there are weights \(\lambda_j\) on the four sites \(u_j\) with
\[
      \sum_j\lambda_j d'_{f,u_j}=h^{\mathsf T}Af,\qquad
      \sum_j\lambda_j b'_{g,u_j}=h^{\mathsf T}A^{\mathsf T}g              \tag{9}
\]
and the same equations with \(f,g\) exchanged when needed.
The weights have norm at most \(e^{g_1/40}\).
As in (10) of the signed contraction, use the largest minor of the actual rank and Cramer's rule.
The norm of the functional on the selected row span costs at most \(e^{g_1/60}\|h\|\) when viewed on the range of the matrix of selected rows.
Expressing it on a largest row basis costs only a bounded factor.
There are finitely many rational formulas of degree \(O(n)\) after clearing denominators.
Rank zero requires only zero weights.
Here (9) is calculated at the initial member \(s\).

On the second axes at \(u_j\), at the member \(t'\), use the prescription \(\lambda_j(K_+,K_-)\) in (3).
The prescribed responses to be tested on that member are for the unweighted pair alone, with the common second conditions and every permitted deletion.
The weights can be applied afterward.
In the notation of [the mixed estimate (2)](Yin_C_F0636_v1.md#statement), write \(U_j^{(2)},V_j^{(2)}\) for the blocks of the prescribed matrices \(\alpha_y Z_{t'}E_i,R_i Z_{t'}\beta_y\), respectively.
We obtain
\[
       U_j^{(2)}=\sigma\lambda_j D_*K_-^{\mathsf T}D_*,
                \qquad V_j^{(2)}=\lambda_j D_*K_+D_* .                     \tag{10}
\]
Indeed the source on the second summand of the combined tuple uses \(\bar d_l\), whereas the transposed row increment uses \(d_l=\sigma\bar d_l\).
We use (10) only for the prescribed matrices of that lemma, with no bound on its two other responses.
The cost of \(y\) on a passing test is at most \(e^{g_1/20}\).

For a secondary edge \((i,l)\) let its oriented weight be \(d_{il}\), with reverse weight \(\sigma d_{il}\).
In the expression tested by the mixed estimate, the coefficient of \(\xi_0 d_{il}\) is
\[
 \begin{split}
   &\sum_j \big(Y_{g,u_j}^{\mathsf T} U_j^{(2)} X_{f,l}
                  +\sigma Y_{g,l}^{\mathsf T} V_j^{(2)} X_{f,u_j}\big)\\
   &\hspace{10mm}=\sum_j\lambda_j
               \big(b'_{g,u_j} d''_{f,l}+\tau d'_{f,u_j}b''_{g,l}\big)\\
   &\hspace{10mm}=(h^{\mathsf T}A^{\mathsf T}g)d''_{f,l}
                             +\tau(h^{\mathsf T}Af)b''_{g,l}.          \tag{11}
 \end{split}
\]
The first equality uses exactly the two factors in (3), including \(\tau\) in the second map.
Thus (11) is the \(\rho_t\) observation on the corresponding combination in the triangular tuple.
The remaining coefficients are linear in the first directions and come from the original solution with the two mixed correction terms.
Concretely in the first line replace \(X_{f,l}\) by \(-\pi_l Z_s\beta_x\delta\) in the first term, and \(Y_{g,l}^{\mathsf T}\) by \(-\gamma\alpha_x Z_s I_l\) in the second, with \(\gamma,\delta\) the original blocks at the primary sites.
They have the same polynomial degree bound after clearing common denominators.
For the cofactor difference subtract (11) and these remaining coefficients for the exchanged pair, using the same weights and kernel throughout.

<a id="selection"></a>
## Selection, heights and passage to the two estimates

We detail the combination of [the several-center selection](Yin_C_F0643_v1.md#selection) with [the two height tests](Yin_C_F0641_v1.md#disk).
Use its grid, disk tolerance \(\epsilon>0\), \(w=n^{1-1/1000}\) and upper heights \(H_0,H_1\) for the actual \(\Delta\) of (2) and the entries of \(\Delta A_*\) together with \(\Delta\), where \(A_*=A\) or \((A-A^{\mathsf T})/2\).
Write \(t_0=H_1-H_0\).
Use the same disk goal (12) there, replacing its scalar observation by (11) or its difference.
At a specified point require the two height deficits, the dimensions, transversality, Gaussian norms, availability and (8) for all combinations.
Replace the full-stack minor tests by the tests for (5) for both lists of sites.
These require at most a small fixed multiple of \(n^b\) deficient minors for each order \(b\) over all sites, including the pointwise rank tests and all replacements used in selecting the spans.
The proof of (5) imposes these bounds before choosing a sample-dependent pool.
The area failures tend to zero almost surely also on summing the polynomial deficit bounds over the \(\lceil(\log n)^{22}\rceil\) later probes, by [the integrated oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation), which saves a fixed power of \(n\).
The site tests are simultaneous.

Use the [candidate representation](Yin_C_F0441_v1.md#statement) on the active colors with a common intensity.
Use the four fixed parts of the several-center selection for centers, first leaves, second leaves and secondary leaves.
After the ordinary exposure, with all the full Gaussian lists fixed, use all active colors on the first cut and the marked color on the two others.
As there, under the size tests the eligible and degree counts fail with probability \(o(n^{-6})\).
They leave a pool of at least \(n/5\) centers meeting all the counts simultaneously.
The missing fraction can be taken arbitrarily small before the tests on the minors for (5).
Fix both primary lists by averaging on the joint event of disk failure, pointwise goodness and the simultaneous prescription estimates if its probability exceeds \(n^{-6}\).
The two consecutive span selections work since the second pool may exclude the first \(4a\) sites and both arguments accept any pool with the indicated lower bound.
This costs at most \(n^{4a+4}\) choices.

Also impose common residues of \(k,v_0\).
For a change on \(h'\) stars the rank change in \(Q\) is at most \(2q h'\).
Each kernel contains a common subspace of codimension at most \(2q h'\) in both the old and new kernels, by restriction to the kernel of the difference, and similarly for the adjoint.
Thus the dimension change in \(V\) is at most \(8q^2h'\), by taking all the channel images and both conjugates.
A modulus greater than \(8q^2(4a+4)+2q(4a+4)\) fixes both labels across any primary cube or single secondary change, at a constant pigeonhole cost.
No equality of the subspaces is used.

On the retained product, choose the primary packet length as in the several-center proof after paying for the \(4a+4\) sites in the exponent.
Use the product of the uniform groups in every list, grouping axes only within their own list.
The [simultaneous maxima argument](Yin_C_F0624_v1.md#selection) applies to both cofactor lists, separately for the two tests, since the rank of the combined primary increment is at most \(2(4a+4)a\) and its entries are linear in the axis variables.
For the second test take the differences before maximizing.
All corner polynomials use the same slots by the exact equality of the integer labels.
Fix the grouping and base on an event of mass at least \(n^{-B'}\) for a fixed \(B'\) on the secondary product, freezing the secondary rows of the primary sites.
The choice of this exponent only uses the fixed channel, site and axis counts.

At each member, the heights and submean comparison in the signed disk argument thus give the two bounds \(M_0=e^{2g_1}, M_1=e^{t_0+2g_1}\) and \(m_*\le e^{t_0+5g_1}\) outside relative area \(O(w/g_1)\).
Here \(M_1\) bounds the normalized cofactor difference when appropriate.
On the same sets use the two span comparisons, with at most a further \(O(w/g_1)\) loss.
For the secondary product apply [the single-packet argument](Yin_C_F0641_v1.md#secondary) with exponent above \(B'+4\), constant scores and the positive label requiring the unweighted prescriptions (3) at the four second sites, each with all its common conditions and any allowed deletions at that member.
Require success off relative area at most \(\epsilon_2\), with \(4\epsilon_2<\epsilon/2\), and use a sufficiently small fixed site tolerance for their intersection.
The test does not use (9) at a different member.
At least \(n/6\) positive centers have the required degrees.
Use the corresponding packet length \(k_2\) and \(\theta=1/(10^5k_2)\) for the [prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement).
After obtaining its constants, take the total missing fraction of centers from the initial pool and the losses in (5) and the first prescriptions below its center tolerance in sum.
This is possible since the exponents and the lengths were fixed independently of those losses.
The generic rank in the selection for (5) can depend on the chosen member and point of comparison.

Take a member supporting the prescribed-coordinate implication and at least \(4\theta n b_n\) distinguished positions with two passing alternatives.
The first test there follows from (4)–(5) at this member, allowing different exceptions for each normalized row.
Equation (11) and the other coefficients described there give a leaf list as in [the contraction estimate (11)](Yin_C_F0641_v1.md#observation), with bound \(e^{t_0+6g_1}\) for the residual on unit kernel vectors, since \(\|y\|\le e^{g_1/20}\).
Use (9) separately for each of its fixed number of pivot formulas.
Subtract the two alternative functionals and divide by the distinguished weight, costing at most \(6n\).
Averaging retains at least half the pairs outside relative area \(4\epsilon_2+O(w/g_1)\).
With threshold \(-t_0-7g_1\) the prescribed-coordinate argument gives the scalar error \(e^{t_0+17g_1}\) on \(O(n^{2/100})\) families, each of dimension at most \(n^{2/100}\).
This contradicts disk failure, proving the bound \(n^{-6}\).
All selection and polynomial tests here have the same finite rank strata and measurable choices as those two selection arguments.

The integration, averaging over the last probes and [ordinary recovery](Yin_C_F0641_v1.md#recovery) apply with \(\rho_t\) in place of the earlier scalar row.
The upper components in the recovery system are \(r_f,s_g\), so for any combination their contributions vanish after \(\mathcal R^{\mathsf T} S^{\mathsf T}\).
The last forces are exactly those in that argument.
In particular when \(\tau=-1\), using \(h=g\), the difference between the two pairings cancels the later probe force even on samples where the kernel moves under a change of the marks.
The recovery systems are applied at the original sample alone.
They are independent of the later probes and use only the ordinary triangular equations.
The scalar space count is unchanged since only boundedly many formulas are used for each contraction.
In particular one set and space still come from a family of at most \(\exp(C n\log n)\) choices before these later probes.
The same initial projection, individual family, dimension and area estimates therefore give the two projected tests (2)–(3) of the signed argument.

Finally apply [the Gaussian transfer and last logarithm argument](Yin_C_F0642_v1.md#argument).
Its initial output cutoff uses the original flag, the true kernels and \(\mathcal R\), all unchanged.
The sign hypotheses for the application of the Gaussian lemma are just the two projected bounds proved above.
The final signed numerical comparison uses the original completion of \(M_z\), unaffected by the larger projection system used for the derivative.
It gives (1) with the stated centered and mean conclusions.

<a id="example"></a>
## An alternating denominator depending on every letter

Take \(J_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), \(b=(1,0)^{\mathsf T}\), and \(S=\left(\begin{smallmatrix}J_2&b\\0&1\end{smallmatrix}\right)\).
Use the drift \(-z\operatorname{diag}(J_2,0)\) after multiplication by \(S\).
Take the six noise coefficients after the same multiplication to be
\[
           E_{33},\qquad E_{33}+E_{11},\quad E_{33}+E_{22},
           \quad E_{33}+E_{ij}+E_{ji}\quad(1\le i<j\le3).
\]
Take all six letters with purely imaginary centered Gaussian strict uppers of variance \(1/n\) and zero diagonal, with independence within each size and Hermitian reflection.
Thus \(\tau=-1\) and all input signs are negative.
The denominator in the original coordinates is the sum of all six letters.
It is freely injective by the semicircle law and its sole factor is noisy.
The noise span comprises all symmetric matrices.
It maps every nonzero vector onto the whole output and hence gives strict expansion.
A pair of invertible changes fixing these matrices is an inverse scalar pair, by first fixing the identity and then commuting with every symmetric matrix.
Thus the drift cannot be made constant in two-sided coordinates.
For the same reason the displayed alternating multiplier is unique up to scalar for that sign.
Indeed the relative left change \(U\) would satisfy \(U H=H U^{\mathsf T}\) on all symmetric matrices \(H\).
The opposite sign would give \(U H=-H U^{\mathsf T}\), impossible by taking \(H=I\) and then all diagonal matrices.

On every odd size \(Q\) is alternating and has nullity one almost surely.
Every principal minor of size \(n-1\) is nonzero almost surely since its determinant polynomial is nonzero by specializing to paired edges, with an empty minor for \(n=1\).
Thus the kernel line is nonzero on every site, and \(S J L_0\) has a nonzero component on the output.
In particular the kernel identity fails and no marked letter kills the kernel coordinates on a positive fraction of sites on those sizes.
The conclusion includes these odd samples.

## Current assessment

[Selected decision](#decision-all-signed-reviewed)

## Assessment history

### Decision all-signed-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:14 |
| status | open |
| reason | Two linked rank-one actions would give the signed tests with every letter in the denominator under the stated algebraic condition. The changes to the projection equations, multiplicity of the lists and cancellation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed arrays](#statement) | Both signs under the fully noisy or algebraic condition, with moving kernels, singular sizes and centered conclusions. |
| argument | [Simultaneous comparison](#argument) | Whole proof including the larger projection system, mixed derivative and transfer. |
| support | [Channel maps](#lifts) | Prescribed pairs, common representation and the precise order of the four factors. |
| support | [Matching](#matching) | Criterion (4) and matching both pairs of physical solutions. |
| support | [Two observations](#observations) | Common middle row and projected visibility for each of the two scalar observations. |
| support | [Contraction](#second) | Weighted second prescriptions and the signs of both terms in (11). |
| support | [Selections](#selection) | Uniform rank choices, area bounds, labels, fixed projections and independence. |
| support | [Example](#example) | Alternating denominator with no unused active letter, full kernel support and different constraints in odd sizes. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Original expression with the Moore–Penrose convention. |
| dependency | [the comparison with a marked letter outside the denominator](Yin_C_F0642_v1.md#statement) | Single strict block and free assumptions, with the absent-letter restriction removed. |
| support | [matching argument for moving kernels](Yin_C_F0643_v1.md#statement) | Earlier result for a separated numerator. |
| dependency | [the same triangular tuple (4)](Yin_C_F0641_v1.md#projection) | Ordinary masks, repeated kernel projection and the two earlier kernel components. |
| dependency | [constrained middle inverse](Yin_C_F0621_v1.md#border) | Border and constrained middle equation. |
| dependency | [the square projection equations (1)](Yin_C_F0624_v1.md#pencil) | Projection equations, dimensions and oblique maps. |
| dependency | [left multiples argument for (4)](Yin_C_F0643_v1.md#actions) | Stable power of the noise ideal and reproduction of identity for noisy factors. |
| dependency | [the amplified construction](Yin_C_F0623_v1.md#active) | Common substitution and triangular lifts. |
| dependency | [simultaneous density and power argument](Yin_C_F0628_v1.md#actions) | Separating nonconstant and constant types and prescribing the shared matrix units. |
| dependency | [single-list prescription for the combined tuple](Yin_C_F0643_v1.md#prescription) | Simultaneous response to the same drive on the combined tuple in the exact phase case. |
| dependency | [the ordinary equations for the enlarged square](Yin_C_F0631_v1.md#gaussian) | Permitted correction columns for scalar interpolation. |
| dependency | [the mixed derivative for two pairs](Yin_C_F0641_v1.md#mixed) | Same conditions on both pairs for the mixed derivative of a cofactor difference. |
| dependency | [the matching equations](Yin_C_F0643_v1.md#matching) | Actual solution columns in the two matching equations. |
| dependency | [the selection of multiple primary sites](Yin_C_F0643_v1.md#sites) | Spanning by a fixed number of sites with rational coefficients on each disk. |
| dependency | [visibility proof for the triangular tuple](Yin_C_F0641_v1.md#visibility) | Recovering the projected middle vector from one scalar and the two kernel vectors. |
| dependency | [the mixed estimate (2)](Yin_C_F0636_v1.md#statement) | Mixed cancellation and unknown responses for the leaf formulas. |
| dependency | [the several-center selection](Yin_C_F0643_v1.md#selection) | Independent ordered subsets over several sites and colors. |
| dependency | [the two height tests](Yin_C_F0641_v1.md#disk) | Both heights, one-dimensional recovery objective and pointwise failure event. |
| dependency | [the integrated oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) | Cost of comparing all minors of bounded order averaged over sites. |
| dependency | [candidate representation](Yin_C_F0441_v1.md#statement) | Candidate weights and common intensity on the required cuts. |
| dependency | [simultaneous maxima argument](Yin_C_F0624_v1.md#selection) | Simultaneously maximizing two low-degree lists. |
| dependency | [the single-packet argument](Yin_C_F0641_v1.md#secondary) | Labels on individual members and the common pool. |
| dependency | [prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Prescribing one coordinate on fixed sets and spaces. |
| dependency | [the contraction estimate (11)](Yin_C_F0641_v1.md#observation) | Linear coefficient vectors at the original member and the scalar error. |
| dependency | [ordinary recovery](Yin_C_F0641_v1.md#recovery) | Independence of the last list and level-independent projections. |
| dependency | [the Gaussian transfer and last logarithm argument](Yin_C_F0642_v1.md#argument) | Both Gaussian tests, including the small scale in the negative case, and the last signed minor ratio. |

### Decision all-signed-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:25 |
| status | proved |
| reason | The two linked rank-one actions give the same scalar observation on the two ordinary solutions, with the appropriate transpose sign. Matching all original columns across multiple sites and cancelling the later probe forces gives both estimates even with moving constraints. The independent review confirms the enlarged slots, application of the stable ideal and the example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Signed arrays](#statement) | Both signs under the fully noisy or algebraic condition, with moving kernels, singular sizes and centered conclusions. |
| argument | [Simultaneous comparison](#argument) | Whole proof including the larger projection system, mixed derivative and transfer. |
| support | [Channel maps](#lifts) | Prescribed pairs, common representation and the precise order of the four factors. |
| support | [Matching](#matching) | Criterion (4) and matching both pairs of physical solutions. |
| support | [Two observations](#observations) | Common middle row and projected visibility for each of the two scalar observations. |
| support | [Contraction](#second) | Weighted second prescriptions and the signs of both terms in (11). |
| support | [Selections](#selection) | Uniform rank choices, area bounds, labels, fixed projections and independence. |
| support | [Example](#example) | Alternating denominator with no unused active letter, full kernel support and different constraints in odd sizes. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Original expression with the Moore–Penrose convention. |
| dependency | [the comparison with a marked letter outside the denominator](Yin_C_F0642_v1.md#statement) | Single strict block and free assumptions, with the absent-letter restriction removed. |
| support | [matching argument for moving kernels](Yin_C_F0643_v1.md#statement) | Earlier result for a separated numerator. |
| dependency | [the same triangular tuple (4)](Yin_C_F0641_v1.md#projection) | Ordinary masks, repeated kernel projection and the two earlier kernel components. |
| dependency | [constrained middle inverse](Yin_C_F0621_v1.md#border) | Border and constrained middle equation. |
| dependency | [the square projection equations (1)](Yin_C_F0624_v1.md#pencil) | Projection equations, dimensions and oblique maps. |
| dependency | [left multiples argument for (4)](Yin_C_F0643_v1.md#actions) | Stable power of the noise ideal and reproduction of identity for noisy factors. |
| dependency | [the amplified construction](Yin_C_F0623_v1.md#active) | Common substitution and triangular lifts. |
| dependency | [simultaneous density and power argument](Yin_C_F0628_v1.md#actions) | Separating nonconstant and constant types and prescribing the shared matrix units. |
| dependency | [single-list prescription for the combined tuple](Yin_C_F0643_v1.md#prescription) | Simultaneous response to the same drive on the combined tuple in the exact phase case. |
| dependency | [the ordinary equations for the enlarged square](Yin_C_F0631_v1.md#gaussian) | Permitted correction columns for scalar interpolation. |
| dependency | [the mixed derivative for two pairs](Yin_C_F0641_v1.md#mixed) | Same conditions on both pairs for the mixed derivative of a cofactor difference. |
| dependency | [the matching equations](Yin_C_F0643_v1.md#matching) | Actual solution columns in the two matching equations. |
| dependency | [the selection of multiple primary sites](Yin_C_F0643_v1.md#sites) | Spanning by a fixed number of sites with rational coefficients on each disk. |
| dependency | [visibility proof for the triangular tuple](Yin_C_F0641_v1.md#visibility) | Recovering the projected middle vector from one scalar and the two kernel vectors. |
| dependency | [the mixed estimate (2)](Yin_C_F0636_v1.md#statement) | Mixed cancellation and unknown responses for the leaf formulas. |
| dependency | [the several-center selection](Yin_C_F0643_v1.md#selection) | Independent ordered subsets over several sites and colors. |
| dependency | [the two height tests](Yin_C_F0641_v1.md#disk) | Both heights, one-dimensional recovery objective and pointwise failure event. |
| dependency | [the integrated oscillation estimate (4)](Yin_C_F0500_v1.md#oscillation) | Cost of comparing all minors of bounded order averaged over sites. |
| dependency | [candidate representation](Yin_C_F0441_v1.md#statement) | Candidate weights and common intensity on the required cuts. |
| dependency | [simultaneous maxima argument](Yin_C_F0624_v1.md#selection) | Simultaneously maximizing two low-degree lists. |
| dependency | [the single-packet argument](Yin_C_F0641_v1.md#secondary) | Labels on individual members and the common pool. |
| dependency | [prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Prescribing one coordinate on fixed sets and spaces. |
| dependency | [the contraction estimate (11)](Yin_C_F0641_v1.md#observation) | Linear coefficient vectors at the original member and the scalar error. |
| dependency | [ordinary recovery](Yin_C_F0641_v1.md#recovery) | Independence of the last list and level-independent projections. |
| dependency | [the Gaussian transfer and last logarithm argument](Yin_C_F0642_v1.md#argument) | Both Gaussian tests, including the small scale in the negative case, and the last signed minor ratio. |
| review | [Independent review](../audits/reviews/Yin_R_F0649_v1.md#finding) | Independent review of convergence under exact input signs and the channel action condition for a moving denominator. |
