---
author: Yin
---

# Two probes for an alternating middle inverse on singular samples

<a id="statement"></a>
## A signed transpose on the constrained equation

Consider the [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) under [the array and strict expansion hypotheses](Yin_C_F0623_v1.md#statement).
Thus the independent Hermitian arrays satisfy (L-off), (D-trunc) and can have any coupling over sizes.
Use
\[
             M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},
                \qquad R=D-CQ^\dagger B,\qquad p_0=m+q ,
\]
where \(m\) is the output order, \(q\) is the denominator order, \(Q(s)\) is injective at the free standard semicirculars and the generically strictly expanding numerator \(M_z\) has active noise and is inequivalent to a constant tuple over \(\mathbb C(z)\).
A letter with coefficient zero in \(Q\) has coefficient \(d e^{\mathsf T}\ne0\) in \(M_z\), with \(d,e\) constant \(p_0\)-by-\(r\) matrices of full column rank.
After a deterministic simultaneous diagonal unitary conjugation on the sites suppose the off-diagonal part of this letter has transpose equal to \(\sigma\) times itself almost surely, with \(\sigma=\pm1\).

Take a fixed invertible channel matrix \(S\) over \(\mathbb C(z)\) and \(\tau=\pm1\) such that
\[
             (S d e^{\mathsf T})^{\mathsf T}
                              =\tau\sigma S d e^{\mathsf T}.
\]
Write \(K=\ker Q,\ L_0=\ker Q^*\) at the finite sample, with \(P\) extraction of the denominator coordinates and \(J=P^*\).
Consider the sizes where the sample in this basis satisfies the two identities
\[
            (S M_z)^{\mathsf T}=\tau S M_z,\qquad
                   S J L_0=P^*\overline K                              \tag{1}
\]
at generic levels.
All channel maps here act at every site.
The transpose and complex conjugation refer to this basis.
The second identity in (1) is an equality of subspaces.

Almost surely along all these sizes
\[
                \mu_{R(W)}\Longrightarrow
                   \mu^{\rm Br}_{D(s)-C(s)Q(s)^{-1}B(s)},              \tag{2}
\]
with eigenvalue weights \(1/(mn)\), normalized free channel trace and affiliated inverse.
This means convergence of the error times the indicator of (1) for every bounded continuous test.
The same assertion holds for the centered logarithmic potentials in all finite local powers and for every positive finite moment of the resulting disk norm errors.
The mean test errors with that indicator tend to zero.
In particular if (1) holds almost surely at each size, these are full-sequence conclusions, also for the weak convergence of the means.
All statements permit restriction to a deterministic subsequence.
The indicator formulation imposes no claim on the laws conditioned on a rare event.

For example, the result applies when the full finite pencil has transpose sign \(\tau\) with \(S=I\) and the marked coefficient has transpose sign \(\tau\sigma\).
Then \(Q^{\mathsf T}=\tau Q\) implies \(L_0=\overline K\).
More generally a channel change \(S=\operatorname{diag}(S_1,S_2)\) in the first identity works if \(S_2\) is unitary.
Indeed \((S_2 Q)^{\mathsf T}=\tau S_2 Q\) gives \(\ker(S_2 Q)^*=\overline K=S_2 L_0\).
The hypothesis on the kernel is relevant when using a nonunitary equivalence.

The [separated result](Yin_C_F0637_v1.md#statement) uses independent prescriptions in the two orientations.
Here they are tied together.
For the alternating sign a single source paired with itself gives identically zero.
We use two sources and keep the relative size of every linear combination at two sites at once.

<a id="argument"></a>
<a id="form"></a>
## The bilinear form and the projections

Work in the stated basis throughout.
The conjugation preserves the entry assumptions and conjugates the output since the Moore–Penrose inverse respects unitary changes.
Use the [constrained middle inverse](Yin_C_F0621_v1.md#border) \(G=G_z\).
At regular levels it sends \(b\) to \(c\) with
\[
                  Pc\perp K,\qquad M_z c-b\in J L_0 .
\]
For \(c_a=G b_a\) we therefore have \(c_1^{\mathsf T} S M_z c_2=c_1^{\mathsf T} S b_2\), since \(Pc_1\perp K\) annihilates \(\overline K\) under transpose pairing.
Exchanging the sources gives
\[
              S^{\mathsf T}G=\tau G^{\mathsf T}S,\qquad
        S d=e T,\qquad T^{\mathsf T}=\tau\sigma T .                     \tag{3}
\]
The last two identities follow by taking column spaces of the marked coefficient and then using full column rank of \(e\).
In particular \(T\) is invertible over the field.

Use [the square projection system](Yin_C_F0624_v1.md#pencil) with [the masks, columns and heights](Yin_C_F0633_v1.md#probes).
Write \(O\) for the ordinary sites, \(O_1=O\setminus A_{\rm res}\) and \(I\) for inclusion from the \(p_0\) channels on \(O_1\).
Put
\[
     L=\mathscr L_z,\quad Z=L^{-1},\quad\Delta=\det L,\qquad
     \mathcal B=J_g^* Z J_f=P_X^* I^*G I P_Y,\qquad
     \mathcal A=P_Y^{\mathsf T} S^{\mathsf T} I^*G I P_Y .
\]
Here \(I\) has real entries.
The spans of all the individual site vectors of \(L_0\) and \(\overline K\) are the same by (1), since \(S\) and \(S^{-1}\) act only on channels.
Thus \(X_1=\overline{Y_1}\) for the two excluded spaces on \(O_1\), and these spaces are closed under every channel matrix.
Consequently
\[
          \mathcal A=P_Y^{\mathsf T} S^{\mathsf T}\mathcal B,\qquad
          \mathcal B=P_X^* S^{-\mathsf T}\mathcal A,\qquad
                         \mathcal A^{\mathsf T}=\tau\mathcal A.          \tag{4}
\]
Indeed \(I_{\rm id}-P_X^*\) and \(I_{\rm id}-P_Y^{\mathsf T}\) have ranges in \(X_1\), killed by either of the left factors shown, where \(I_{\rm id}\) denotes the identity.
Use regular compacts with \(S,T\) and their inverses bounded.
With the polynomial projection bounds the two norm comparisons in (4) cost at most powers of \(n\).

Set \(l=1\) for \(\tau=1\) and \(l=2\) for \(\tau=-1\).
Take \(l\) fresh independent circular Gaussian columns \(F_a\) of variance \(1/n\) on \(O_1\) in the indicated channels.
When \(l=1\) use \(F_2=F_1\) in all pairings.
Set
\[
           f_a=J_f F_a,\quad g=F_2^{\mathsf T}P_Y^{\mathsf T}
                               S^{\mathsf T}J_g^*,\qquad f=f_1 .
\]
In the physical channels use \(E_i=I_i d,\ R_i=e^{\mathsf T}\pi_i\), with inclusion and extraction in the middle block.
Use the notation
\[
       D_i=[\delta_{a,i}]_{a=1}^l,\qquad
       \delta_{a,i}=R_i Z f_a=e^{\mathsf T}(G I P_Y F_a)_i,\qquad
                          g Z E_i=\tau\delta_{2,i}^{\mathsf T}T .        \tag{5}
\]
Indeed \(J_g^* Z E_i=P_X^* I^*G I_i d\), using the middle inclusion on the right.
The input equations for the first projection have zero source here and the output equations still impose \(P_X^*\).
The same reasoning gives \(R_i Z E_j=e^{\mathsf T}G_{ij}d\).
Apply (3) and (4) to get (5) and
\[
        R_i Z E_j=\sigma T^{-1}(R_j Z E_i)^{\mathsf T}T .              \tag{6}
\]
All projections and the row multiplying \(J_g^*\) are fixed across changes of the marked letter, since \(Q\) is fixed.
All uses of the [mixed derivative](Yin_C_F0636_v1.md#statement) allow this row with a fixed rational channel factor.
At each level the row is fixed during differentiation.
In the [finite polynomial choices](Yin_C_F0636_v1.md#choices) one just clears the additional fixed denominators, keeping degree \(O(n)\).

<a id="sites"></a>
## Comparing an entire two-column space at a pair of sites

For a list \(H\) of sites write \(D_H\) for the vertical stack of the corresponding \(D_i\), and likewise for each \(\delta_{a,H}\).
Use \(F=[F_a]_{a=1}^l\) and \(D_{\rm all}\) equal to the stack of \(D_O,\mathcal B F\).
We need simultaneously
\[
           s_{\min}(D_H)\ge e^{t-2g_1},\qquad
             \|D_{\rm all}u\|\le e^{g_1/100}\|D_H u\|
                        \quad(u\in\mathbb C^l),                         \tag{7}
\]
where the minimum is on the \(l\) columns.
Use the [height test](Yin_C_F0637_v1.md#heights) with
\[
     v_0=\log\sup_{8D}|\Delta|,\quad
     v_1=\log\sup_{8D}\|\Delta\mathcal B\|_{\max},\quad t=v_1-v_0,\quad
             w=n^{1-1/1000},\quad g_1=n/(\log n)^6 .
\]
The disks are on the same grid of radius \(n^{-1/200}\).
In this proof \(D\) in disk expressions is distinct from the output block.

At a point \(z_*\in D\) use the two height comparisons with deficit \(w\), the projection, probe and dimension tests there and \(|V_0|\ge0.99n\) for the available sites.
In addition impose the following tests on the samples satisfying (1).

* Require \(s_{\min}(\Delta\mathcal B F)\ge e^{v_1-2w}\) at \(z_*\).
* At the point, for every \(u\in\mathbb C^l\), require at all but \(n/100\) available sites
\[
             \|D_i u\|\ge e^{-2(\log n)^3}\|D_{\rm all}u\|.            \tag{8}
\]
  The exceptional sites can depend on \(u\).
* Write \(W(B)\) for the vector of all \(l\)-row minors of a matrix \(B\) of width \(l\).
  Require log norm deficit at most \(w\) from the supremum on \(8D\) for \(W(\Delta D_{\rm all})\) and all but \(n^l/10^4\) lists \(H\) of \(l\) sites for \(W(\Delta D_H)\).
  Omit identically zero functions in this test.

Call such points good.
Almost surely on the indicated sizes the sum over disks of the areas failing goodness tends to zero.
Here and below use the original probabilities including (1) without conditioning on (1).
For the first test, (4) makes the first \(l\) singular values of \(\mathcal B\) at least \(n^{-C}\|\mathcal B\|\) when the projection bounds hold.
Indeed for the alternating matrix \(\mathcal A\), if \(\mathcal A v=s u\), \(\mathcal A^*u=s v\) is a leading unit singular pair with \(s>0\), then \(\mathcal A\bar u=-s\bar v\) and \(v^{\mathsf T}u=0\) by alternation.
This gives a second leading right direction orthogonal to \(v\).
Apply (4) in both directions.
Conditionally the projection of \(F\) onto \(l\) leading right singular vectors is an \(l\)-square Gaussian of variance \(1/n\).
The column distance estimate of the square projection system bounds the failure probability of the first test on passing the height comparisons by \(C n^{C'} e^{-2w}\).
Integrate and use summability.

For (8) use the right column proof of [the relative pivot estimate (2)](Yin_C_F0637_v1.md#relative).
Its trace argument depends on the marked letter being absent from \(Q\).
Its visibility proof uses only the individual orientation with the [Gaussian source slots](Yin_C_F0631_v1.md#gaussian).
In particular it allows the fixed \(l\) additional masked columns at once.
The recurrence and upper test there are implications for all vectors with sources in those spans, so they apply to \(F u\) for every \(u\), with no choice of a net and no bound on the other components.
The factor two in the exponent absorbs combining the two norms.
The [oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) handles all the deficit tests, since the functions are vectors of polynomials of degree \(O(n)\).
Use the average over the \(n^l\) lists, so after division by \(w\) the integrated failure bound remains \(O(n^{1-1/400}/w)=o(1)\).
The tests involving \(u\) are measurable by finite-dimensional [real quantifier elimination](../audits/literature/Cos00/readme.md#ordered-real-field) at each size.

At a good point put \(B_0=D_{\rm all}(D_{\rm all}^*D_{\rm all})^{-1/2}\), an isometry.
For \(l=1\) use (8) on the unit direction.
For \(l=2\) take the first standard coordinate and use (8) after this normalization to select a site in the first primary interval with a row of \(B_0\) of length at least \(e^{-2(\log n)^3}/\sqrt r\).
Use the unit direction in the kernel of this row in the normalized coordinates to select a site in the second primary interval with a row acting on that direction with modulus at least \(e^{-2(\log n)^3}/\sqrt r\).
In each step at most \(n/100\) available sites need be excluded.
The modulus of the determinant of these two rows is at least \(e^{-4(\log n)^3}/r\).
Thus the lists \(H\) obtained in this way have
\[
             \|W(\Delta D_H)(z_*)\|\ge
              e^{-5(\log n)^3}\|W(\Delta D_{\rm all})(z_*)\|            \tag{9}
\]
by changing back to the original columns and using Cauchy–Binet, also for \(l=1\).

Keep such lists with their deficit test.
At the original member used for the derivative, except on relative area \(O(w/g_1)\), we have (7).
Indeed submean on the disk of twice the radius centered at \(z_*\) keeps the log norm of \(W(\Delta D_H)\) within \(g_1/1000\) of its upper height except on this relative area.
Use (9) and the deficit of the full vector at \(z_*\).
Thus the full vector of minors has norm at most \(e^{g_1/500}\) times the norm for \(H\).
Choose a largest \(l\)-row minor in the latter.
By row replacement every row of \(\Delta D_{\rm all}\) is a combination of that basis with coefficients of modulus at most \(C_r e^{g_1/500}\).
This gives the second part of (7).

Also \(W(\Delta\mathcal B F)\) has norm at least \(e^{l(v_1-2w)}\) at \(z_*\) and at most \(n^C e^{l v_1}\) throughout \(8D\).
The same submean estimate bounds it below by \(e^{l v_1-g_1/100}\) off the indicated loss.
Since this norm is the product of the \(l\) singular values and \(\|\Delta\mathcal B F\|\le n^C e^{v_1}\), division by \(|\Delta|\le e^{v_0}\) gives the first part of (7) by the second part.
This comparison does not assume that \(t\) is positive.

<a id="cube"></a>
## Selecting the primary stars and the second members

Fix a small relative area tolerance \(\epsilon>0\).
Use the same [measurable disk goal (4)](Yin_C_F0637_v1.md#heights), now for the scalar \((\delta_{1,j})_1\) on the leaves of \(O_1\).
Thus up to relative area \(\epsilon\) require coverage by at most \(n^{3/100}\) families, each using a fixed set of at least \(\eta n\) leaves and a fixed space of dimension at most \(n^{2/100}\), with distance at most \(e^{20g_1}\) to that space.
We prove the bound \(n^{-6}\) on joint failure with (1), goodness at any one specified point \(z_*\in D\) and the eventual single-orientation prescription tests below.

Use the [candidate representation](Yin_C_F0441_v1.md#statement) on the marked letter, writing \(b_n/n\) for the mark probability.
The conjugate difference on the reverse edge is \(\sigma\) times the oriented difference, since both candidates have the entry restriction almost surely.
Keep [the exposure order](Yin_C_F0633_v1.md#primary) with the first two quarters as primary centers and leaves respectively and the last two quarters as secondary centers and leaves respectively.
In each primary quarter use \(l\) equal consecutive intervals up to rounding and pair the corresponding intervals across the cut.
Intersect with \(V_0\).
Keep primary centers with at least \(n/40\) eligible neighbors in their part and secondary centers with at least \(n/20\).
The eligible graph estimate excludes fewer than \(n/100\) centers per interval among available sites for large sizes, since even the smaller leaf intervals have at least \(0.11n\) available sites.
Except with probability \(o(n^{-6})\) impose these and the usual incidence bounds and allow fewer than \(n/100\) further retained centers per cut part whose degrees are outside \([b_n/100,2b_n]\) in a primary part or \([b_n/50,2b_n]\) in the secondary cut.
For the degree bounds use the independent rows and their individual binomial tails \(e^{-c b_n}\) as in the cited exposure.

At the \(l\) primary sites use width \(R_*=lr\), and pad the second site with zeros to this width.
Use \(p\) first axes and \(b\) second axes **per primary site**, with \(C_{R_*},C_{R_*,lp}\) from the mixed derivative.
Take
\[
        p\ge D_0 r+C_{R_*}+1,\qquad
        b\ge D_0 r+2 C_{R_*,lp},\qquad D_0=p_0+2q+2p_0 q^2 .
\]
Start with \(m'=l(p+b)L_1\) axes, equally divided between the sites, with \(L_1\) large enough for [the simultaneous grouping](Yin_C_F0624_v1.md#selection).
Use \(k>4\cdot 2^{m'}\cdot 12\) marks per packet on each of these axes.

Suppose the probability bound fails.
As in [the one-site selection](Yin_C_F0637_v1.md#cube), after the preceding restrictions fix an exposure retaining probability at least \(n^{-8}\) under the product of the retained cut marks.
At every successful member at least \(10^{-3}n^l\) lists \(H\) as in (9) have the deficit test and admissible degrees.
Indeed each primary interval has length at least \(0.12n\), and at most \(4n/100\) sites are lost to unavailability, eligibility, degrees and the corresponding step of (8), before the list deficit exclusions.
Choose a fixed \(H\) by averaging with success probability at least \(10^{-3}n^{-8}\).

For clarity, the [box argument](Yin_C_F0442_v1.md#box) works jointly for these \(l\) rows.
Independently order their marked neighbors and expose each degree and the ordered tail after the first \((p+b)L_1 k\) marks.
All required degrees eventually suffice because \(b_n\to\infty\).
For some choice of these data the event retains probability at least \(n^{-9}\).
Before imposing the event, the remaining ordered marks in each row are independent uniform injections into their own remaining eligible sites, independent of all exterior marks.
As in [the random partitions](Yin_C_F0442_v1.md#proof), partition each such set into \((p+b)L_1\) almost equal parts, requiring each successive group of \(k\) marks to go to its own part.
The probability of meeting this requirement over the random partitions is constant for every tuple of injections.
Some fixed partitions thus preserve the last lower bound for independent uniform \(k\)-subsets on each part.
Apply the box inequality on all \(m'\) axes and Jensen over the exterior.
The probability lower bound is \(n^{-9\cdot 2^{m'}}\) and coincident choices on any axis cost at most \(m'n^{-k/3}\).
We obtain a fixed cube with common exterior probability at least \(n^{-12\cdot 2^{m'}}\).
Every corner meets the event and the tests at this same \(H\).

Group the axes in strings of length \(L_1\), keeping each group in its own row, and choose a base at \(z_*\) with the full coordinate lists of \(\mathcal B\).
The increment has rank at most \(2R_*\) for every substitution, so the grouping calculation applies with that rank bound.
By finite pigeonhole and fixing the remaining marks outside the secondary cut we retain a common grouping and base on an event \(\mathcal F\) of probability at least \(n^{-12\cdot 2^{m'}-1}\) in that cut.
For each member of \(\mathcal F\), (7) holds at the base outside relative area \(O(w/g_1)\).
There we may also impose the two corner bounds
\[
                       M_0=e^{2g_1},\qquad M_1=e^{t+2g_1}             \tag{10}
\]
for the normalized determinant and cofactor with \(g,f\) above.
Indeed [the comparison of both heights (3)](Yin_C_F0633_v1.md#primary) applies at \(z_*\), so the upper heights at all corners exceed the respective base heights by at most \(O(w)\).
Submean bounds the base \(|\Delta|\) below by \(e^{v_0-g_1}\) off the same order of area.
For the cofactor use the polynomial norm costs of the probes and \(P_Y\) and the bounded field multiplier in \(g\).

<a id="directions"></a>
## Prescribing only one orientation

Write \(E_H\) for the horizontal stack of \(E_h\), \(R_H\) for the vertical stack of \(R_h\), and \(T_H=I_l\otimes T\).
Take the first \(p\) grouped axes in each row for \(x\) and the other \(b\) for \(y\).
Write the increment at \(H\) as
\[
                        E_H\alpha_x+\beta_x R_H
\]
and similarly for \(y\).
For each row of sites \(h\) its block of \(\alpha_x\) is the corresponding weighted sum of the \(R_j\) on its leaves, with the oriented differences, including the signs for removed marks.
The corresponding block of \(\beta_x\) uses the \(E_j\) with the same weights multiplied by \(\sigma\).
Both maps are extended complex linearly, also in \(y\).
At the secondary site \(i\) denote a change by \(E_i u+v R_i\), with \(u=\sum_j d_{ij}R_j,\ v=\sigma\sum_j d_{ij}E_j\), writing \(d_{ij}\) for its signed weight.
Omit the padding zeros in formulas at that site.

At an initial member \(s\) and an alternative \(t'\), define
\[
 \begin{split}
   U_i&=R_i Z_s\beta_x,\quad V_i=\alpha_x Z_s E_i,\quad
                       U_i=T^{-1} V_i^{\mathsf T}T_H,\\
      a&=\alpha_y Z_{t'} E_i,\quad c=R_i Z_{t'}\beta_y,\quad
                       c=T^{-1}a^{\mathsf T}T_H .                       \tag{11}
 \end{split}
\]
The two identities on the right follow by (6) on each row.
In particular \(U_i\) is arbitrary when \(V_i\) is arbitrary.
By (5) at \(s\) the derivative uses
\(\gamma=\tau\delta_{2,H}^{\mathsf T}T_H,\ \delta=\delta_{1,H}\).
Since the transpose signs of \(T_H,T\) agree, \(U_i^{\mathsf T} T=T_H V_i\).
The kernel in the mixed derivative is therefore
\[
                    K_i=\{(\xi_0,x):\Gamma_s x=0,\
                                   U_i D_H=\xi_0 D_i\}.                \tag{12}
\]
Here and for the rest of the proof the observations without an explicit member are at \(s\).
For \(l=1\) the two matching equations give the same condition.

Use the [single-orientation prescription](Yin_C_F0626_v1.md#statement) for the physical equations and sparse drives \(d\) at each primary site separately.
Indeed columns \(Z E_j\) in the physical block have the original middle equations with source \(I_j d\).
The border vanishes for this source and the two auxiliary systems have homogeneous \(Q_b^*\) equations by the square projection calculation.
For each primary row the beta increments have scalar least stretch at least \(1/(3n)\) by the disjoint nonempty changes on available leaves.
Thus the prescription gives the full \(r\)-square outputs after \(e^{\mathsf T}\), since \(d\) has full column rank on the middle and \(e^{\mathsf T}\) has full row rank there.
Restrict the common conditions and any deletions to each row separately by setting the other rows to zero, then add the resulting solutions.
The axis counts above permit the common conditions on \(x\) and any one further row, or the common conditions and the further deletions on \(y\).
Use the corresponding finite intersections over the primary rows and deletion patterns with reduced site tolerances.
Equations (11) then give arbitrary \(U_i\) or arbitrary \(a\), at their respective members, at cost at most \(e^{g_1/100}\) in Hilbert–Schmidt norms for large \(n\), since the cost before fixed channel factors is \(e^{128(\log n)^3}\).
These tests hold eventually almost surely on the original samples, simultaneously for each list and constraint off an arbitrarily small fixed fraction of centers for those data.
Only the stipulated sign identities need be imposed on the selected members.
No estimate requires conditioning on these identities.

Use [the ordered packet theorem](Yin_C_F0497_v1.md#statement) with exponent \(B_2>12\cdot 2^{m'}+4\), one part of one packet, constant scores and pool exponent \(1/100\).
Use its packet length \(k_2\), \(\theta=1/(10^5k_2)\) and [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) with dimension \(1+lp\), \(A=6,\ \xi=\lambda=1/100\) in its notation.
Take its constants \(\kappa,\eta\).
The fixed list bound includes (12) with all polynomial choices from the mixed derivative.
Use for the leaf menus all signed changes at up to \(2k_2\) other eligible edges divided by the distinguished weight, including both signs.
This gives a polynomial number of candidates before the secondary marks.

At each member \(t'\) give a center a positive label when every matrix unit for \(a\) in (11) can be produced under its common \(y\) conditions after every permitted deletion, at the preceding cost, on relative area at least \(1-\epsilon_2\).
Use the prescription tests in the joint event with site tolerance less than \(\epsilon_2/100\) for this full list and less than \(\kappa/2\) for the \(x\) tests.
Integration gives fewer than \(n/100\) negative labels.
These tests use only the individual member.
The finite choices, pointwise rank conditions and area tests are measurable as in the one-site selection.
Condition (1) can also be tested by clearing the fixed denominators and equating coefficients after projection onto the kernel complements.

The same counting as in the one-site selection gives some \(s\in\mathcal F\) satisfying the uniform prescribed-coordinate event and having two positive alternatives in \(\mathcal F\) for at least \(4\theta n b_n\) distinguished marks at positive centers.
Indeed the two exceptional probabilities on the secondary product are smaller together than its retained mass, at least \(n/6\) positive centers have admissible degree, and each gives at least \(b_n/(100 k_2)\) complete packets.
The two changes at each distinguished mark differ only there and on one common pool of size at most \(n^{1/100}\) over all these marks.
They are fixed over the disk.

<a id="recovery"></a>
## The surviving term of the mixed derivative

Off the exceptional area in (7) and (10), take any row \(\ell=(1,\ell')\).
For (12) impose \(\ell' x=0\) in addition to \(\Gamma_s x=0\), and prescribe
\[
                            U_i=D_i D_H^\dagger .
\]
This has Hilbert–Schmidt norm at most \(\sqrt l e^{g_1/100}\) by (7).
At all but fewer than \(\kappa n\) centers there is a solution of norm at most \(\sqrt l e^{2g_1/100}\).
Consequently \((1,x)\in K_i\) gives
\[
                   \sup_{\xi\in K_i,\ \|\xi\|\le1}|\ell\xi|
                                               \ge e^{-g_1/20}.         \tag{13}
\]
The exceptions may depend on \(\ell\).
Use the same finite polynomial choices of \(\Gamma_s\) for all centers at a point, with the constants in (10) fixed throughout the disk.
The additional row is used only to exhibit a direction in the kernel.

For each \(\xi=(\xi_0,x)\in K_i\) put
\[
              W_{a,j}=R_j Z_s(\xi_0 f_a-\beta_x\delta_{a,H}),
                                       \qquad a=1,2 .
\]
Here \(W_{a,j}\) denotes a vector, distinct from the notation for minors above.
For any leaf \(j\), (5), (6) and (11) give
\[
      (\xi_0 g-\gamma\alpha_x) Z_s E_j=\tau W_{2,j}^{\mathsf T}T .
\]
Hence the expression inside the modulus in [the mixed estimate (2)](Yin_C_F0636_v1.md#statement) is exactly
\[
         \sum_j d_{ij}\big(
               \tau\delta_{2,H}^{\mathsf T}T_H a W_{1,j}
                    +\delta_{1,H}^{\mathsf T}T_H a W_{2,j}\big).        \tag{14}
\]
For the second summand use \(v=\sigma\sum d_{ij}E_j\), \(Tc=a^{\mathsf T}T_H\) and \(T_H^{\mathsf T}=\tau\sigma T_H\).
This accounts for both signs in the formula.

At a passing point for an alternative take \(a\) supported on the first column with
\[
           D_H^{\mathsf T}T_H a=
             \begin{cases}
              e_1^{\mathsf T}/2,&l=1,\\
              -e_2 e_1^{\mathsf T},&l=2
             \end{cases}                                             \tag{15}
\]
where the standard row has length \(r\) and \(e_2\) is the second vector in dimension two.
Equation (7) gives a choice of norm at most \(C e^{-t+2g_1}\) by a right inverse.
In the first case \(W_{1,j}=W_{2,j}\).
In the second case the second term of (14) vanishes.
Both cases leave exactly the first component of \(W_{1,j}\) in each summand with its weight.
Realize (15) by combining the matrix unit solutions at that member for the required deletions, at total cost at most \(C'e^{-t+2g_1+g_1/100}\).
The mixed estimate uses \(m\le e^{t+5g_1}\) by (10), since \(|g Z_s f|\le M_1\).
We obtain
\[
              \left|\sum_j d_{ij} (W_{1,j})_1\right|
                                  \le e^{8g_1}\|\xi\|
                                      \qquad(\xi\in K_i).              \tag{16}
\]
This is a linear test of \(\xi\).
Its vector on each leaf has first entry \((\delta_{1,j})_1\) and the other entries are \(-(R_j Z_s\beta_x\delta_{1,H})_1\) evaluated on the individual \(x\) axes.
Use these vectors on \(O_1\) and zero elsewhere.
They have common denominator \(\Delta^2\) with numerators of degree \(O(n)\).

Subtract the two alternative functionals at each mark and divide by the distinguished weight, at cost at most \(6n\) including the sum of errors.
This gives the second prescribed-coordinate test at threshold \(-9g_1\), with at most \(2\epsilon_2\) relative area loss per pair beyond the common exclusions.
Markov's inequality retains at least half the pairs outside relative area \(4\epsilon_2+O(w/g_1)\).
Together with (13) this proves the disk goal up to an additional vanishing area, using \(O(n^{2/100})\) families of dimension at most \(n^{2/100}\) with distance at most \(e^{19g_1}\).
Choose \(4\epsilon_2<\epsilon/2\) to obtain the contradiction proving the joint probability bound.

<a id="assembly"></a>
## Passage to all indicated sizes

Use the [integration and fixed-probe transfer](Yin_C_F0637_v1.md#assembly) with \(2D_0\) independent right probes in the role of \(F_1\), adjoining independent second probes when \(l=2\).
The goodness and failure bounds used in that transfer hold here with the indicator of (1).
Specifically, integrating \(n^{-6}\) over the bounded-overlap grid and using summability gives vanishing total failing area on the indicated sizes almost surely, apart from the chosen fixed tolerance.
The eventual prescription tests and the vanishing area failing goodness are used only on the realized samples.
All recovered observations are the same scalar first row of \(e^{\mathsf T}\) on \(G I P_Y F_1\) as in that transfer.
Thus the [scalar reconstruction](Yin_C_F0622_v1.md#reconstruct) uses the same common space of arbitrarily small dimension fraction plus \(O(D_0 n^{0.16})\) dimensions and gives error at most \(e^{21g_1}\) per probe.
The [pre-probe projection and Gaussian estimate](Yin_C_F0633_v1.md#sketch) use the original \(\mathcal B\), so neither the second probe nor the row depending on \(S\) affects their independence.
They give the same estimate on the leading \(2D_0\) singular logarithms after the final projection, each \(o(n)\).
The [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) and logarithmic cutoff (2) in the strict expansion result handle the remaining sum.

As in that transfer, choose the area and dimension losses before the further finite exclusions, then use a countable exhaustion and pathwise stages.
The [middle comparison](Yin_C_F0621_v1.md#statement) and [centered area criterion](Yin_C_F0506_v1.md#limit) apply on every resulting subsequence with (1), since the comparison and exponential bounds are pathwise and the spaces are independent of the level.
The weak conclusion with the indicator refers only to the original arrays.
Finally apply [the centered kernel bounds](Yin_C_F0510_v1.md#centering) and bounded convergence to get the remaining conclusions.

## Current assessment

[Selected decision](#decision-pairing-reviewed)

## Assessment history

### Decision pairing-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:16 |
| status | open |
| reason | The paired construction uses one orientation on each of two primary sites in the alternating case. Independent inspection of the kernel constraints, the relative estimates and the signs is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A signed constraint](#statement) | All stated sizes with compatible transpose and kernel conditions, any active rank outside the denominator, both signs, means and centered conclusions. |
| argument | [Constrained bilinear form](#argument) | Whole proof including the site conjugation, the kernel calculation, projections, paired comparisons and all-size transfer. |
| support | [Two columns](#sites) | Height and minor tests for simultaneous comparison of all combinations. |
| support | [Disjoint stars](#cube) | Selection of one or two primary rows with a common exterior. |
| support | [One orientation](#directions) | Matrix responses, kernel conditions and the second members. |
| support | [Mixed derivatives](#recovery) | Two signs in the pairing, prices of the targets and recovery of the first observation. |
| support | [All sizes](#assembly) | Passage to the original samples with the indicator of the two identities. |
| support | [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations at the original samples. |
| dependency | [the array and strict expansion hypotheses](Yin_C_F0623_v1.md#statement) | Input assumptions, middle equations and logarithmic cutoff (2). |
| dependency | [separated result](Yin_C_F0637_v1.md#statement) | Related theorem and common framework for the proof, without using its separation hypothesis. |
| dependency | [constrained middle inverse](Yin_C_F0621_v1.md#border) | Physical middle solution and its kernel restrictions. |
| dependency | [the square projection system](Yin_C_F0624_v1.md#pencil) | Oblique maps, fixed probes, auxiliary physical columns and degree bounds. |
| dependency | [the masks, columns and heights](Yin_C_F0633_v1.md#probes) | Initial masks, available sites, grid and Gaussian norms. |
| dependency | [the mixed estimate (2)](Yin_C_F0636_v1.md#statement) | Mixed cancellation and common equations for the two groups. |
| dependency | [finite polynomial choices](Yin_C_F0636_v1.md#choices) | Degree bound after clearing the fixed rational coefficient. |
| dependency | [measurable disk goal (4)](Yin_C_F0637_v1.md#heights) | Pointwise failure with goodness and its transfer by integration. |
| dependency | [the relative pivot estimate (2)](Yin_C_F0637_v1.md#relative) | Right-hand proof using an individual orientation and the marked middle coefficient. |
| dependency | [Gaussian source slots](Yin_C_F0631_v1.md#gaussian) | Extension by the extra Gaussian columns in that orientation. |
| dependency | [oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Integrated log norm deficits for each vector of minors. |
| dependency | [candidate representation](Yin_C_F0441_v1.md#statement) | Single marked color, candidate sizes and eligible cuts. |
| dependency | [the comparison of both heights (3)](Yin_C_F0633_v1.md#primary) | Exposure, determinant and cofactor comparisons for the selected base. |
| dependency | [the simultaneous grouping](Yin_C_F0624_v1.md#selection) | Simultaneous grouping with fixed channel order on the combined sites. |
| dependency | [the one-site selection](Yin_C_F0637_v1.md#cube) | Restriction to a product of marked cuts and the counts in the secondary cut. |
| dependency | [box argument](Yin_C_F0442_v1.md#box) | Product inequality for the full list of groups. |
| dependency | [the random partitions](Yin_C_F0442_v1.md#proof) | Uniform subsets after revealing degrees and remaining marks. |
| dependency | [single-orientation prescription](Yin_C_F0626_v1.md#statement) | Full matrix response for a rank-r middle drive and prescribed common equations. |
| dependency | [the ordered packet theorem](Yin_C_F0497_v1.md#statement) | Packet choices at positive labels and common pool of other leaves. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Subspace observation of the original probe coordinate on fixed families. |
| dependency | [integration and fixed-probe transfer](Yin_C_F0637_v1.md#assembly) | Summable estimates and exhaustion for the fixed probes. |
| dependency | [scalar reconstruction](Yin_C_F0622_v1.md#reconstruct) | Observation from the first marked row. |
| dependency | [pre-probe projection and Gaussian estimate](Yin_C_F0633_v1.md#sketch) | Operator bounds from the fresh independent columns. |
| dependency | [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) | Remaining terms up to the logarithmic cutoff. |
| dependency | [middle comparison](Yin_C_F0621_v1.md#statement) | Level-independent comparison on the chosen sizes. |
| dependency | [centered area criterion](Yin_C_F0506_v1.md#limit) | Passage from area convergence to vanishing centered oscillation. |
| dependency | [the centered kernel bounds](Yin_C_F0510_v1.md#centering) | Centered powers and deterministic bounds. |

### Decision pairing-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T17:27 |
| status | proved |
| reason | The kernel identity makes the projected form symmetric or alternating. In the alternating case two Gaussian columns and the two-site minor estimate give a target with just one surviving coordinate in (14). The independent review confirms the relative comparisons, signs, all indicated sizes and the cited measurability argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A signed constraint](#statement) | All stated sizes with compatible transpose and kernel conditions, any active rank outside the denominator, both signs, means and centered conclusions. |
| argument | [Constrained bilinear form](#argument) | Whole proof including the site conjugation, the kernel calculation, projections, paired comparisons and all-size transfer. |
| support | [Two columns](#sites) | Height and minor tests for simultaneous comparison of all combinations. |
| support | [Disjoint stars](#cube) | Selection of one or two primary rows with a common exterior. |
| support | [One orientation](#directions) | Matrix responses, kernel conditions and the second members. |
| support | [Mixed derivatives](#recovery) | Two signs in the pairing, prices of the targets and recovery of the first observation. |
| support | [All sizes](#assembly) | Passage to the original samples with the indicator of the two identities. |
| support | [Moore–Penrose convention](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations at the original samples. |
| dependency | [the array and strict expansion hypotheses](Yin_C_F0623_v1.md#statement) | Input assumptions, middle equations and logarithmic cutoff (2). |
| dependency | [separated result](Yin_C_F0637_v1.md#statement) | Related theorem and common framework for the proof, without using its separation hypothesis. |
| dependency | [constrained middle inverse](Yin_C_F0621_v1.md#border) | Physical middle solution and its kernel restrictions. |
| dependency | [the square projection system](Yin_C_F0624_v1.md#pencil) | Oblique maps, fixed probes, auxiliary physical columns and degree bounds. |
| dependency | [the masks, columns and heights](Yin_C_F0633_v1.md#probes) | Initial masks, available sites, grid and Gaussian norms. |
| dependency | [the mixed estimate (2)](Yin_C_F0636_v1.md#statement) | Mixed cancellation and common equations for the two groups. |
| dependency | [finite polynomial choices](Yin_C_F0636_v1.md#choices) | Degree bound after clearing the fixed rational coefficient. |
| dependency | [measurable disk goal (4)](Yin_C_F0637_v1.md#heights) | Pointwise failure with goodness and its transfer by integration. |
| dependency | [the relative pivot estimate (2)](Yin_C_F0637_v1.md#relative) | Right-hand proof using an individual orientation and the marked middle coefficient. |
| dependency | [Gaussian source slots](Yin_C_F0631_v1.md#gaussian) | Extension by the extra Gaussian columns in that orientation. |
| dependency | [oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Integrated log norm deficits for each vector of minors. |
| dependency | [candidate representation](Yin_C_F0441_v1.md#statement) | Single marked color, candidate sizes and eligible cuts. |
| dependency | [the comparison of both heights (3)](Yin_C_F0633_v1.md#primary) | Exposure, determinant and cofactor comparisons for the selected base. |
| dependency | [the simultaneous grouping](Yin_C_F0624_v1.md#selection) | Simultaneous grouping with fixed channel order on the combined sites. |
| dependency | [the one-site selection](Yin_C_F0637_v1.md#cube) | Restriction to a product of marked cuts and the counts in the secondary cut. |
| dependency | [box argument](Yin_C_F0442_v1.md#box) | Product inequality for the full list of groups. |
| dependency | [the random partitions](Yin_C_F0442_v1.md#proof) | Uniform subsets after revealing degrees and remaining marks. |
| dependency | [single-orientation prescription](Yin_C_F0626_v1.md#statement) | Full matrix response for a rank-r middle drive and prescribed common equations. |
| dependency | [the ordered packet theorem](Yin_C_F0497_v1.md#statement) | Packet choices at positive labels and common pool of other leaves. |
| dependency | [the prescribed-coordinate estimate](Yin_C_F0635_v1.md#statement) | Subspace observation of the original probe coordinate on fixed families. |
| dependency | [integration and fixed-probe transfer](Yin_C_F0637_v1.md#assembly) | Summable estimates and exhaustion for the fixed probes. |
| dependency | [scalar reconstruction](Yin_C_F0622_v1.md#reconstruct) | Observation from the first marked row. |
| dependency | [pre-probe projection and Gaussian estimate](Yin_C_F0633_v1.md#sketch) | Operator bounds from the fresh independent columns. |
| dependency | [fixed cutoff (23)](Yin_C_F0625_v1.md#statement) | Remaining terms up to the logarithmic cutoff. |
| dependency | [middle comparison](Yin_C_F0621_v1.md#statement) | Level-independent comparison on the chosen sizes. |
| dependency | [centered area criterion](Yin_C_F0506_v1.md#limit) | Passage from area convergence to vanishing centered oscillation. |
| dependency | [the centered kernel bounds](Yin_C_F0510_v1.md#centering) | Centered powers and deterministic bounds. |
| dependency | [Coste, Theorem 2.6](../audits/literature/Cos00/readme.md#ordered-real-field) | Measurability of finite-rank tests including all linear combinations in (8). |
| review | [Independent review](../audits/reviews/Yin_R_F0642_v1.md#finding) | Independent review of convergence under the two signed identities on singular and nonsingular sizes. |
