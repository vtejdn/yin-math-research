---
author: Yin
---

# Prescribing both responses after choosing the changed leaves at several spectral levels

A development agent prepared this argument for Yin on 2026-12-26 and 2026-12-27.

For [singular evaluations in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators), keep the full [three-group system](Yin_C_F0664_v1.md#statement).
Can one obtain a subexponential single derivative bound there almost surely?
The [ordered alternatives](Yin_C_F0497_v1.md#statement) produce changes within a rare event, but the [two leaf conditions](Yin_C_F0664_v1.md#axes) are only controlled on average over reverse exchanges.
The [quadratic invariant](Yin_C_F0662_v1.md#returns) precludes their direct imposition on an arbitrary fixed target on a nilpotent auxiliary block.
We use the same changed leaves at several spectral levels.
The nonconstant types at these levels can be separated algebraically, so a failed assignment imposes several sets of equations while its leaf indices are counted just once.

<a id="statement"></a>
## A sufficient condition on mixture components

Take fixed affine matrix pencils \(D_{\rm out},B,C,Q\) in \(g'\) selfadjoint letters, with
\[
          M_z:=\begin{pmatrix}D_{\rm out}-z&C\\ B&Q\end{pmatrix},
                    \qquad R:=D_{\rm out}-C Q^\dagger B .
\]
The diagonal orders of \(M_z\) are \(m,q\), and \(\dagger\) denotes the Moore–Penrose inverse on every finite sample.
Let \(s\) be a free family of centered semicircular elements of variance one in a finite von Neumann algebra with faithful normal tracial state \(\tau\).
Assume \(Q(s)\) is injective.
At each size \(n\), let \(W=(W_1,\ldots,W_{g'})\) be Hermitian matrices with all strict upper and diagonal entries mutually independent within and across letters.
Use arbitrary coupling over sizes.
The normalized strict upper entries \(W_{j,il}\), \(i<l\), are centered with \(\mathbb E|W_{j,il}|^2=1/n\).
Use [the two array hypotheses (L-off) and (D-trunc)](../tasks/Yin_T_F0013_v2.md#input-model), equivalently for each \(j\) and each \(\varepsilon>0\)
\[
    \frac1n\sum_{i<l}
       \mathbb E\big[|W_{j,il}|^2\mathbf 1_{\{|W_{j,il}|>\varepsilon\}}\big]
       \longrightarrow0,\qquad
    \frac1n\sum_i\mathbb E\min(1,|W_{j,ii}|^2)\longrightarrow0 .
\]
The following assumptions can be made after a deterministic common diagonal unitary change on the sites, fixed for each size.

Use [the joint flag and common channel coordinates](Yin_C_F0628_v1.md#statement) for \(M_z\), over a fixed finite extension of \(\mathbb C(z)\).
The strict factors in this upper triangular flag have square coefficient tuples whose total image span on any nonzero proper subspace has strictly larger dimension, with invertible substitutions after amplification.
Two tuples are equivalent if one is obtained from the other by invertible input and output changes common to all coefficients, including the drift.
A type is an equivalence class and is constant if it has a representative with complex constant coefficients.
A letter is active on a type if its coefficient is nonzero there.
Allow arbitrary multiplicities, triangular extensions and noiseless constant layers.
Choose one marked letter active on each nonconstant strict type, with the same letter allowed for several types.
It may occur in the denominator.
On a deterministic set of designated strict upper positions on a marked letter require a mixture component of the normalized entry law of weight at least \(a_*/n\), for all sufficiently large \(n\).
In this component the entry is \(c+\omega T\), with \(T\) real, \(|\omega|=1\) and
\[
        \sup_{u\in\mathbb R}
           \mathbb P\big\{|T-u|\le e^{-v_n}\mid c,\omega\big\}
                       \le q_n                                             \tag{1}
\]
almost surely, for deterministic \(v_n\ge1,\ v_n=o(n)\) and \(0<q_n\le1\) satisfying
\[
                           \sum_n q_n^{\nu}<\infty
\]
for **some fixed** \(\nu>0\).
The offset, direction and conditional law may depend on the position, color and size.
The offset can be random, as can the direction in options 1 and 2 below.
Use independent representations at distinct entries and colors within a size.
Use any one of the following options with fixed \(\delta_*>0\).

1. Assume [exact signs](Yin_C_F0655_v1.md#statement) \(\overline{W_{j,il}}=\sigma_j W_{j,il}\) almost surely for \(i\ne l\) and all letters active in the realization, where \(\sigma_j\in\{1,-1\}\).
   Almost surely only \(o(n)\) sites may have a nonzero diagonal entry for any negative sign.
   The signed transpose sends a tuple \((T_0,T_1,\dots,T_{g'})\) to \((T_0^{\mathsf T},\sigma_1 T_1^{\mathsf T},\dots,\sigma_{g'}T_{g'}^{\mathsf T})\).
   Use one mark per orbit of this involution on the nonconstant types and their partners.
   On each required letter take at least \(\delta_* n^2\) designated positions, with \(\bar\omega=\sigma_j\omega\) for its sign.
2. Assume [pairwise separation on the nonconstant types](Yin_C_F0647_v1.md#statement), including self-pairs.
   For each ordered pair test every signing taking the first type to the second under signed transpose.
   For the common active set \(I\) of each such signing require
   \[
        \liminf_n\ \min_{|\lambda_i|=1}
         \frac1{n^2}\sum_{i\ne l,\ j\in I}
          \big(1-\operatorname{Re}(\sigma_j\bar\lambda_i\lambda_l
                                    n\mathbb E[W_{j,il}^2])\big)>0 .
   \]
   If there is no such signing, there is no test for that pair.
   On each required letter take at least \(\delta_* n^2\) designated positions.
   The single direction at each position may be arbitrary.
3. Without a phase hypothesis use two mixture components meeting (1) at each of at least \(\delta_* n^2\) positions on each required letter.
   Require that the law dominate the sum of these components with the indicated weights, and take deterministic directions satisfying \(|\operatorname{Im}(\omega_1\bar\omega_2)|\ge e^{-v_n}\).

In particular \(q_n=n^{-\beta}\) for any \(\beta>0\) suffices.
In all three options take a sufficiently large fixed \(a_*\) depending only on the realization, \(\delta_*\) and \(\nu\).
Only the selected marks need the mixture components.
The argument permits different choices between options 2 and 3 from type to type, using separation for a type in option 2 against all the nonconstant types in the other orientation.

Under these assumptions,
\[
           \mu_{R(W)}\Longrightarrow
            \mu^{\rm Br}_{D_{\rm out}(s)-C(s)Q(s)^{-1}B(s)}
                                 \quad\text{almost surely}.             \tag{2}
\]
Use algebraic multiplicity, weights \(1/(mn)\), normalized free channel trace \(\operatorname{tr}_m\otimes\tau\) and affiliated inverse.
The mean probabilities converge weakly.
The logarithmic potentials \(\int\log|z-u|\,d\mu(u)\), centered by their respective unit disk means, converge almost surely in \(L^p_{\rm loc}\) for every \(1\le p<\infty\), and all positive finite moments of each disk norm error tend to zero.
One can restrict to a deterministic subsequence throughout.
In that case take all limits and the summability hypothesis following (1) on the subsequence.
Finitely many choices of signs or marks can be treated on their respective deterministic subsequences.
In particular there is no bound on the size of exceptional diagonal entries.

We prove an area estimate on postselected changes.
The main distinction from [the reverse exchange estimate](Yin_C_F0664_v1.md#exchange) is that each successful center will allow **every** bounded change under consideration, with its own small exceptional area.
This permits using ordered alternatives even when very few changes return to the event.
The proof uses scalar parameters in the original array to count the assignments of changed leaves.
They are separate from the marks used in the ordered alternatives.
It does not require independence between these two representations of the same entries.
For option 2 we also prove [a scalar estimate on every positive fraction of sites](#partial) under the original pairwise separation, without any extra concentration hypothesis.
This permits sparse designated positions in place of the almost complete set in [the one-direction derivative proof](Yin_C_F0673_v1.md#statement).

Write
\[
      A_n:=\lfloor\min(\sqrt n,1/q_n)\rfloor,\qquad
                         B_*:=\lceil\nu\rceil+10 .
\]
Then \(A_n\rightarrow\infty,\ q_n\le1/A_n\) and \(\sum_n A_n^{-B_*+2}<\infty\), since for large \(n\)
\[
               A_n^{-B_*+2}\le 2^{B_*-2}
                        \big(n^{-(B_*-2)/2}+q_n^\nu\big).
\]
We may also use any deterministic integer sizes \(A_n\le n/30\) with these three properties.
The ordered alternatives below use small alphabets of size \(A_n\) in order to count assignments at the same scale as the available scalar concentration.
There need be no polynomial lower bound on \(A_n\).

<a id="targets"></a>
## The site equations and the tested letters

We recall the [three-group system with Gaussian border](Yin_C_F0621_v1.md#border) used for [the primary direction prescription](Yin_C_F0664_v1.md#axes).
Before channel changes use the order in which the unbordered pencil is upper triangular,
\[
        H_{\rm raw}:=
          \begin{pmatrix}
              Q^*&-\pi_{\rm den}&0\\ 0&M_z&-\iota_{\rm den}\\0&0&Q^*
          \end{pmatrix},\qquad d:=m+3q ,
\]
where \(\pi_{\rm den}\) extracts the denominator input and \(\iota_{\rm den}\) inserts the denominator output.
For \(k:=\dim\ker Q(W)\) replace the bottom left zero by \(U V^*\), with \(U,V\) the first \(k\) columns of two independent \(qn\)-row circular complex Gaussian lists of entry variance \(1/n\), independent of the arrays.
Use these same lists for every candidate sample at this size.
The determinant before channel changes is a nonzero factor independent of \(z\) times \(\det(R(W)-z)\) almost surely.
The required transversality holds simultaneously on the finite candidate samples at each size by conditioning on their data before drawing these lists.
In particular \(k=o(n)\) almost surely for the actual sample by free injectivity and weak singular convergence.

Work in the [common channel coordinates](Yin_C_F0628_v1.md#units), using [the signed coordinates](Yin_C_F0653_v1.md#signed) in option 1.
Write \(H\) for the changed unbordered pencil, \(G\) for the inverse with the transformed border, and \(\Delta:=\det G^{-1}\).
All fixed channel coefficients are evaluated on regular compact subsets of the sheets of the level field, excluding the finitely many poles, rank drops and other exceptional levels of each fixed construction.
Discard any formal letter absent from all four pencils before forming the ordinary equations and the crossing ranges.
Use \(O=T^c\) for [the ordinary sites](Yin_C_F0502_v1.md#ordinary), \(A_{\rm res}\) for the reserved sites and \(O_1:=O\setminus A_{\rm res}\).
In the signed option include the exceptional diagonal sites in \(T\).
These omissions have size \(o(n)\) almost surely.
Use the [available sites and Gaussian enlargement](Yin_C_F0631_v1.md#gaussian) with just the full border lists at a deterministic prefix width \(s_n=o(n)\) with \(k+(\log n)^{22}=o(s_n)\) almost surely.
Such a width follows from \(k/n\rightarrow0\) almost surely by choosing successive starting sizes with summable probabilities of any violation of a decreasing sequence of squared tolerances on the tail and taking the unsquared tolerances for \(s_n/n\).
Include the first \(s_n\) sites in the [initial omissions](Yin_C_F0623_v1.md#certificates), choosing the ordinary schedule slowly enough that \(s_n=o(m_n)\) for its small-set endpoint \(m_n\).
Use the full deterministic prefixes for availability, imposing \(k\le s_n\) only in the tests of actual members.
In particular determining the available sites does not reveal the nullity.
The available set misses \(o(n)\) sites and is fixed before sampling the fresh probe variables.
For ordinary equations allow arbitrary corrections in the channel copies of
\[
          \mathcal J:=\sum_{j>0}\operatorname{ran}W_{j,O,T}
\]
and in those Gaussian ranges, with the conjugated ranges on the transpose side.
On the signed square the two crossing ranges agree up to signs, so one can combine the two lists of Gaussian ranges as in [the signed prescription](Yin_C_F0655_v1.md#actions).

We describe the argument on one primary list of \(b\) axes at a time.
The \(b\) scalar sources have bounded support on available sites, and the matrix of these columns has least stretch at least \(n^{-C}\) for fixed \(C\).
At each axis the identity drive is this source times the identity matrix on all \(d\) site channels.
The corresponding solutions on \(O\) can be arbitrary solutions of the unbordered ordinary equations with this drive and the permitted corrections.
Use both orientations together.
In the signed case this means [the one system with both signs incorporated](Yin_C_F0655_v1.md#actions), acting on the two lists with the same scalar sources.
In options 2 and 3 it means [the two systems](Yin_C_F0647_v1.md#prescription) on \(W\) and \(\bar W\), taking identity drives before multiplication by the primary coefficient as in [the restricted prescription](Yin_C_F0643_v1.md#fewer).

Write \(X_i\in\mathbb C^{d_*\times b}\) for the matrix of the two lists of site responses at \(i\), with the entries for one axis in each column.
Write \(x_i\) for the column of its \(D:=b d_*\) entries.
In the combined identity drives keep the two diagonal blocks, taking the solutions on the other two blocks to be zero.
Write \(\mathscr T_1\subseteq\mathbb C^{d_*}\) for the target subspace of a single axis, and \(\mathscr T:=\mathscr T_1^b\).

Here is the precise [output-to-input action](Yin_C_F0643_v1.md#actions) used to define \(\mathscr T_1\).
In a single system with coefficient tuple \(N\), take a fixed invertible substitution \(\Lambda:=\sum_{j\ge0} N_j\otimes U_j\) with \(U_0=I\).
Use the unital algebra generated by \(\Lambda^{-1}(N_j\otimes E)\) over the level field, for all \(j\) and auxiliary matrix units \(E\).
For the selected strict types take the two-sided ideal \(\mathscr I\) in this algebra generated by their common input coordinate selectors, tensored with the auxiliary identity.
The action space consists of the span of the auxiliary blocks of \(D'\Lambda^{-1}\), \(D'\in\mathscr I\).
The selectors belong to the noise ideal generated by the terms with \(j>0\), by [the pure units construction](Yin_C_F0628_v1.md#units).
Their idempotence gives \(\mathscr I^2=\mathscr I\) and membership in every power of the noise ideal.
For the separate systems take the two output-to-input actions of the ideals generated by the selectors on the tested type and its transpose, in separate summands.
For the combined system restrict the space of the [signed actions](Yin_C_F0655_v1.md#actions) to the ideal generated by the selected nonconstant idempotents.
This is permitted by the [one-list argument for the action space](Yin_C_F0643_v1.md#prescription), since the smaller ideal is idempotent and contained in every noise power.
The pure [linked maps (S4)](Yin_C_F0653_v1.md#signed) still belong to the space after restriction, by multiplying on the input side by their indicated coordinate selectors.
Take \(d_*:=2d^2\) by using the two \(d\)-square outputs.
The maps required in (5) or (6) of [the primary prescription](Yin_C_F0664_v1.md#axes) are obtained by prescribing a member of this target and multiplying by the fixed marked coefficient, with the indicated sign in (6).
Explicitly, write \(d_l\) for the primary differences from the center to the leaves and \(a(l)\) for their axis indices.
Write \(I_i,\pi_i\) for the full site insertion and extraction, \(A:=H_*\) for the coefficient of the chosen mark, and \(G_{t'}\) for the inverse at the alternative sample \(t'\).
The primary direction \(y\in\mathbb C^b\) changes the pencil at its center \(h\) by \(I_h\alpha(y)+\beta(y)\pi_h\), with
\[
       \alpha(y):=\sum_l d_l y_{a(l)} A\pi_l,\qquad
       \beta(y):=\sum_l\bar d_l y_{a(l)} I_l A .
\]
Put
\[
   Z_i^+(y):=\pi_i G_{t'}\sum_l\bar d_l y_{a(l)} I_l,\qquad
   Z_i^-(y):=\pi_i G_{t'}^{\mathsf T}\sum_l d_l y_{a(l)}\pi_l^{\mathsf T}.
\]
Then \(\pi_i G_{t'}\beta(y)=Z_i^+(y) A\) and \(\alpha(y)G_{t'}I_i=A Z_i^-(y)^{\mathsf T}\) for the primary increments and coefficient \(A\) there.
In the separate systems take a nonzero entry on type \(a\) of the marked coefficient, with repeated input inclusion \(C_a\) at its column and repeated output extraction \(D_a\) at its row.
Stack \(Z_i^+,Z_i^-\) to form \(X_i\), with targets \(0,(C_aD_a)^{\mathsf T}\).
In the signed case stack \(Z_i^+,\sigma Z_i^-\), with the mark sign \(\sigma\), so both use the same scalar sources.
For a selected entry \((j,i_0)\) on \(a\), partner \(c\) and type sign \(\tau_a\) use the linked targets \(K_+:=C_{c,j}D_{c,i_0},\ K_-:=\tau_a C_{a,j}D_{a,i_0}\) from [the signed site equations (6)](Yin_C_F0664_v1.md#axes).
Here the second index on \(C,D\) specifies the coordinate, repeated on the indicated copies, with the absent group contributing zero.
Thus the two unwanted responses are sums of fixed channel multiples of \(Z_l^\pm\) at the changed leaves, with the edge weights and the prescribed transpose.

In the ordinary equations write \(\mathbb H_j\) for the coefficient on the stacked columns, taking the two orientations in direct sum and including the signs on the transposed coefficients in the combined case.
Thus the off-diagonal action of an entry \(w\) from site \(l\) into site \(i\) is
\[
    \mathcal A_j(w):=
    \begin{cases}
        w\mathbb H_j,&\text{combined case},\\
        \operatorname{diag}(w\mathbb H_j^+,\bar w\mathbb H_j^-),
               &\text{separate systems}.
    \end{cases}
\]
Here \(j>0\) is a letter and \(\mathbb H_0\) denotes the drift.
For the combined tuple use the signs on the whole square in this notation, omitting the exceptional diagonal sites from the ordinary equations.
The actual bordered inverse in the final comparison always keeps the original entries there.
Use the output space
\[
               \mathscr U:=\sum_{j>0}\mathbb H_j\mathscr T .
\]
The two systems have separate target spaces in the second case.
Every coefficient sends \(\mathscr T\) into \(\mathscr U\), including the drift, by [the noise span calculation](Yin_C_F0647_v1.md#prescription) and [its one-list version](Yin_C_F0626_v1.md#algebra).
In particular this holds for the actual entries in \(\mathcal A_j(w)\).
Writing \(*\) for the chosen letter, set
\[
                \mathscr C:=\mathbb H_*\mathscr T\subseteq\mathscr U.   \tag{3}
\]
Use just the selected type in each separate orientation, or just the required combined classes for a signed orbit.
Then \(*\) is active on every simple quotient of the restriction from \(\mathscr T\) to \(\mathscr U\).
Indeed a nonzero quotient must see one of the generating idempotents, by [the ideal argument](Yin_C_F0643_v1.md#fewer).
Its simple type is among the original types by [the faithful representation argument](Yin_C_F0631_v1.md#notation).
This also applies after specialization off the finite rank losses for these fixed constructions.
We use this property to produce corrections by acting only through \(\mathscr C\) on a positive fraction of sites, even when \(\mathscr C\) is a proper subspace of \(\mathscr U\).

<a id="width"></a>
## A prescription simultaneous over changes

Fix \(s_0,m_0,s_1,k_0\) and a positive \(\gamma\), and set \(g:=\gamma n\) for the logarithmic allowance in this argument.
In the prescription take \(a_*\) sufficiently large for the fixed dimensions, widths, support bound \(k_0\) and \(\delta_*\).
The [choice for the theorem](#packets) uses only a fixed finite set of such prescriptions.
Use \(s_0\) arbitrary common homogeneous scalar linear conditions on the axes, and allow at most \(m_0\) deletions separately at each secondary site.
Also require, for a choice of at most \(k_0\) sites \(L_i\subseteq O\setminus\{i\}\),
\[
              Y_i y=0,\qquad Y_i:=\sum_{l\in L_i}D_{il}X_l              \tag{4}
\]
with \(s_1\) rows.
Require \(L_i\subseteq\mathcal P_i\) for an alphabet \(\mathcal P_i\) of at most \(A_n\) leaves.
Use any fixed measurable rule producing this alphabet from the records incident to \(i\), independent auxiliary data and the information on the omitted sites used in defining availability.
In particular the rule can use the actual secondary marks of its row.
The rules are specified before the array experiment and fixed over the levels.
For the coefficients allow finite menus of bounded cardinality of fixed maps over the level field with weights from the records on the respective edges.
Use jointly independent records on different unordered edges within each size before any selections.
The records may include the independent candidate constructions used for those edges.
Thus, for fixed assignments, they are exposed when all data on these edges are exposed.
The choice among the menus, the sets \(L_i\) and the deletions may use **all** the data.
The lists of common conditions may use all data as well.
Suppose
\[
             c_*:=b-d_*+1-s_0-m_0-s_1>0 .                             \tag{5}
\]
On each fixed disk within one regular chart, use arbitrary fixed positive area and site tolerances \(\epsilon_0,\eta\).
Almost surely eventually, for every primary list fixed over this disk and all measurable choices of ordinary solutions and common conditions over its levels, fewer than \(\eta n\) sites \(i\) have the following property.
For some fixed choice in (4), the map \(y\mapsto X_i y\) has no right inverse on \(\mathscr T_1\) of norm at most \(e^{g/200}\) subject to the common conditions, (4) and some permitted deletion, on a set of relative area greater than \(\epsilon_0\).
The deletion can vary with the level.
Thus each remaining site allows all assignments, with a possibly different exceptional set of levels for each assignment.
The statement concerns choices fixed over the disk of the scalar sources on the primary axes, with the same site sets and scalar weights, and the indices and menu choices in each assignment.
The field maps are evaluated at the current level.
We only need assignments between disjoint secondary center and leaf sets.
The proof also works with \(L_i\) as stated.
For (4) in the application use [the two additional responses](Yin_C_F0631_v1.md#changes), consisting of the entries of
\[
          \sum_l d_{il} A Z_l^+(y) A,\qquad
          \sum_l\bar d_{il} A Z_l^-(y)^{\mathsf T} A ,
\]
with at most \(2d^2\) rows.

<a id="levels"></a>
### The joint action at different levels

Choose a fixed integer \(r\) with \(r c_*>2k_0\).
We first rule out simultaneous failure of the prescription at all \(r\) levels on a fixed positive fraction of sites, with one common assignment per site but separate solutions, equations and deletions at each level.
Use any fixed lower fraction, and almost every ordered \(r\)-tuple of levels in the disk.
The \(r\) test levels always refer to the **same** array and the same primary list.

Put \(z_j:=z+\xi_j\), \(1\le j\le r\), \(\xi_1:=0\).
For almost all fixed offsets, take the direct sum of the three-group realizations at these levels as a pencil in \(z\) over a finite extension containing all translated field generators.
This is the realization for the direct sum of the shifted outputs \(D_{\rm out}-\xi_j\), with the original \(Q\) repeated, after permuting the groups.
Use the separate ordinary solutions in diagonal blocks of the identity drives and zero on cross blocks.
The ordinary equations hold with the same allowed omitted ranges, including the Gaussian columns, since the corrections in them are arbitrary.
There is no need for the Gaussian borders of distinct summands to be independent.
Use [the coefficient-independent ordinary schedule](Yin_C_F0502_v1.md#ordinary), with the same reserved sites and Gaussian enlargements as in the single-level argument.
All channel orders and the number of copies in this application are fixed.

We explain why one may prescribe the target spaces of the different summands independently in the scalar estimate below.
For nonconstant strict types from different levels exclude equivalences, including after any signing or transposition.
Indeed, first freeze one level at a regular value.
The equations for an intertwining pair with the resulting fixed strict tuple are homogeneous linear equations over the field of the other level.
By [the strict pair property](Yin_C_F0424_v1.md#pairs) any nonzero solution gives invertible changes for equal orders.
If the rank test for a nonzero pair held identically, linear elimination would give equivalence to a constant tuple over that field, contrary to nonconstancy.
It can therefore hold at only finitely many levels, by the zeros of a nonzero algebraic minor.
This applies to each of the finitely many sheets, signs and types.
Fubini and the linear change from \((z_1,\ldots,z_r)\) to \((z,\xi_2,\ldots,\xi_r)\) now give, for almost all offsets, no such equivalence over the translated field.
For those offsets discard the finite specialization losses when \(z\) varies.
Within one level the equivalences are unchanged by extension of the field since the intertwining equations are linear and the strict pair property still holds.
In particular the same separation hypothesis is sufficient for the types treated by option 2.

Use the normalized algebras with one common auxiliary order and one simultaneous invertible substitution.
This is possible by repeating a substitution to a common multiple and intersecting the nonempty determinant open sets.
Under a change of substitution of that order the normalized algebras and their noise ideals are unchanged by [the inverse substitution argument](Yin_C_F0661_v1.md#slots).
The ideal times the inverse substitution is unchanged as well, by right multiplication in the ideal by the invertible change.
Passing to a repeated substitution merely tensors the algebra and the ideals with full matrix units on the new auxiliary index.

The simultaneous normalized algebra preserves the direct summands and projects onto each individual normalized algebra, by its generators.
For any one selected nonconstant class in a single summand use [the simultaneous density and idempotent construction](Yin_C_F0628_v1.md#actions) for the sum, in the signed case with [the two orientations together](Yin_C_F0653_v1.md#signed).
The resulting idempotent is zero on all other summands, since it is strictly triangular and idempotent there.
In its own summand the ideal it generates equals the ideal of the corresponding original selector.
Indeed both idempotents have the same diagonal actions, so each becomes nilpotent modulo the ideal of the other by triangularity, hence zero there by idempotence.
By the surjection of algebras, the simultaneous ideal therefore contains the individual ideal supported on this one summand.
Summing the actions and multiplying by the common inverse substitution gives the direct sum of the desired output-to-input actions, including the required links within each signed orbit.
This argument leaves the original bases in each summand unchanged.

For the proof below stack all \(r\) diagonal lists.
Use \(x_i,\mathbb H_j,\mathscr T,\mathscr U,D\) now for their direct sums, so \(D=r b d_*\).
The full identity drive may include zero cross blocks, which can be discarded since all target maps preserve the summands.
The action calculation and (3) hold for this stack.
The point of using the nonconstant ideals is precisely this independent action across levels.
Constant summands need not have this property.

<a id="partial"></a>
### A joint scalar observation on any positive fraction

We need a strengthening of [the joint scalar test (2)](Yin_C_F0631_v1.md#row) under pairwise separation.
Use the separate systems, notation, sparse sources and Gaussian enlargement above, also for the direct sum at a fixed regular tuple.
Write \(x_i^\pm\) for the two components at \(i\), with targets \(\mathscr T^\pm\).
Use the same phase lists as in that test, polynomially many, each permitted to use data incident to one prescribed site.
Put \(h_n:=(\log n)^3\).
For every fixed \(\delta>0\), almost surely eventually, there are fewer than \(\delta n\) ordinary sites where
\[
             |\rho x_i^+ +p_i \rho' x_i^-|<e^{-2^{10}h_n},
         \qquad
             \max(\|\rho|_{\mathscr T^+}\|,
                       \|\rho'|_{\mathscr T^-}\|)=1 .                 \tag{6a}
\]
The bound holds for every such pair of rows, phase list and pair of solutions.
As in the [one-sided proof for a smaller observed fraction](Yin_C_F0631_v1.md#transport), use regular levels after the additional finite exclusions at the countably many fixed fractions tested.
We prove the assertion at each such numerical evaluation.
The earlier joint assertion guarantees some positive fraction at or above the threshold.
The present estimate bounds the fraction below threshold by any fixed \(\delta>0\).

Suppose (6a) holds on \(J\) of size \(\lfloor \delta' n\rfloor\) along a sequence, where \(0<\delta'<\min(\delta,1/2)\).
Use the first orientation for the restriction of norm one, exchanging the orientations and inverting the phases if necessary.
The one-sided estimate with fewer than \(\delta' n/2\) exceptions excludes a zero second row.
Use the [normalization of the second observation](Yin_C_F0631_v1.md#balanced) and the [identification for a selected set of types](Yin_C_F0647_v1.md#prescription).
Write \(P\) for the tuple of the first orientation restricted to its target, with restricted row \(s\), and \(V,t\) for the induced tuple and observation on the second side.
Thus \(P\) has an invertible substitution, its noise images span its output and every simple quotient is a tested nonconstant type.
The norm of \(s\) is bounded above and bounded away from zero.
The coefficients of \(V,t\), the substitution and its inverse are bounded, although the two original rows can be unbounded.
Pass to a fixed order \(v\) and limits \(V^\infty,t^\infty\) of the second coefficients and observation.
The limit has an invertible substitution.
Every nonzero subspace of \(\ker t^\infty\) strictly expands under the full tuple \(V^\infty\) by the minimal orbit in the cited normalization.
In particular
\[
                    K_0:=\bigcap_{j>0}\ker V_j^\infty
\]
has dimension at most one since its intersection with \(\ker t^\infty\) is zero.
The drift is injective on \(K_0\).
The issue with observing just \(J\) is that a column in \(K_0\) at an unobserved site might be invisible wherever one observes.

<a id="scaling"></a>
#### Rescaling the unobserved inputs

For \(K_0=0\) keep the ordinary second pencil unchanged.
For \(\dim K_0=1\) take a unit right singular vector \(e\) for the smallest singular value \(u\) of the vertical stack of the noise maps \(V_j\).
Thus \(u\rightarrow0\), and \(c:=\|V_0 e\|\) stays bounded below.
Put \(f:=V_0e/c\).
Use \(e,f\) as first input and output coordinates with orthonormal complements, taking limits of the bases along a further subsequence.
Write \(V_j e=u b_j\) for \(j>0\), with \((b_j)_{j>0}\) a unit column perpendicular to the stacked image of \(e^\perp\).
At \(u=0\) choose any such unit column, possible since the stack has at least \(v\) rows.
Again take limits of these columns.

On sites of \(J\) take \(D_i^0:=V_0,\ T_i:=I,\ B_{ji}:=V_j\).
On \(J^c\) use the same maps if \(K_0=0\), and otherwise put
\[
       T_i:=\pi_{f^\perp}+u f f^*,\qquad
       D_i^0:=T_i V_0\pi_{e^\perp}+V_0 e e^*,\qquad
       B_{ji}:=V_j\pi_{e^\perp}+b_j e^* .
\]
Consider
\[
       (\widetilde V y)_i:=D_i^0 y_i+
              T_i\sum_{j>0,l}\overline{W_{j,il}} B_{jl}y_l .          \tag{6b}
\]
If \(x\) solves the old second equations, set \(y_i=x_i\) on \(J\) and \(y_i=(\pi_{e^\perp}+u e e^*)x_i\) off \(J\) when the rescaling is in use.
Then the new left side is exactly \(T_i\) times the old left side and the observation on \(J\) is unchanged.
This assertion includes \(u=0\), since the new input in the introduced coordinate then vanishes.
In particular inclusion of the old observations in the new family suffices.
The stacks \((B_{ji})_{j>0}\) are uniformly bounded below on unobserved sites.
On observed sites add the row \(t\) for this lower bound.

The new pencil and its inverse repair have tight singular laws on the full array and on the deterministic principal complements used in [the input comparison](Yin_C_F0631_v1.md#inputs).
Here and below repair means raising singular values below \(1/n\) to \(1/n\).
All such repairs cost rank \(o(n)\).
For the old pencil these claims follow from [the singular laws argument](Yin_C_F0631_v1.md#observability), also at the present limit of coefficients.
To see the transfer in the rescaled case put the \(e,f\) coordinates of the unobserved sites first.
Up to rank \(o(n)\) and norm \(o(1)\), the old and new pencils have forms
\[
           \begin{pmatrix} cI& B\\0&A\end{pmatrix},
                          \qquad
           \begin{pmatrix} cI&0\\ C&A\end{pmatrix},
\]
respectively, with exactly the same \(A\) and tight off-diagonal blocks.
Indeed all deleted coefficients carry the factor \(u\), multiplying only bounded maps and masked input arrays with tight singular laws.
The first triangular form has tight inverse singular values by the old test and singular comparison at fixed thresholds.
Block elimination by matrices with tight singular laws and tight inverses gives this property for \(A\), then for the second triangular form.
For this use of elimination, restrict away from a small fixed fraction of high directions of the factors and their inverses before estimating at a fixed threshold.
The argument uses no bound for \(1/u\) and is uniform in \(J\).

<a id="localpartial"></a>
#### Localizing the inverse after the rescaling

Let \(G_-\) be the inverse repair in (6b).
For a sufficiently small fixed \(\lambda_0>0\), the maps
\[
                        \pi_J t(G_-)_{:,H},\qquad |H|\le\lambda_0 n,   \tag{6c}
\]
have tight inverse singular values on the column side.
This means a fixed positive lower threshold at each fixed positive rank allowance, uniformly on those sets along the tested sequence.
We justify the changes to [the all-site estimate (3)](Yin_C_F0631_v1.md#observability).

Otherwise for thresholds tending to zero take a subspace of a fixed positive fraction of small directions, map it by \((G_-)_{:,H}\) and orthonormalize as there.
Remove the \(o(n)\) repair directions and a sufficiently small fixed fraction on which the latter map has small stretch, using tightness of the direct pencil.
We get an isometry \(Y\) of width at least a fixed positive multiple of \(n\), with
\[
                     (\widetilde V Y)_{H^c}=0,\qquad
                                 \|\pi_J tY\|=o(1).
\]
We may omit the \(o(n)\) large diagonal sites together with \(H\).
Also impose on the columns of \(Y\), in each channel after each of the two site masks, orthogonality to the high right singular spaces above three of all zero-diagonal inputs.
This costs rank \(o(n)\) by weak singular convergence.
Thus on the retained rows we can pass to limit coefficients with operator error \(o(1)\).
Where the first coordinate is rescaled, its output row in the limit off \(H\cup J\) reads just \(c e^*Y_i\) with the limiting \(c,e\).
The norm of the stack of these first input coordinates there is \(o(1)\).
It is harmless to discard them in (6b), since the masked inputs were bounded on each fixed channel of \(Y\).
For this last estimate include the masks removing \(H\) and the large diagonal sites also when imposing the high-direction exclusions.

The remaining inputs outside the erasures have domain \(K_0^\perp\) on \(J^c\) and full domain on \(J\).
The remaining outputs are projected off \(V_0^\infty K_0\) on \(J^c\) and kept on \(J\).
Thus the [two-type vector test](Yin_C_F0494_v1.md#statement) for \(V^\infty,t^\infty\) applies with [the erased sites](Yin_C_F0495_v1.md#omissions) as free columns.
Indeed in [its weighted inequality (2)](Yin_C_F0493_v1.md#statement), the type-zero difference is nonnegative by the invertible substitution on the quotient by the equal pair \((K_0,V_0^\infty K_0)\).
The type-one difference is positive for any nonzero subspace of \(\ker t^\infty\) by strict expansion.
When this subspace is zero and the type-zero subspace is nonzero, its noise stack is nonzero, again giving strictness on type one.
The erased inputs have arbitrary noise images allowed in that proof, including the extra \(b_j\) terms.
Take a fixed observation fraction range containing the fraction retained from \(J\) after erasure.
If both \(K_0^\perp\) and \(\ker t^\infty\) are zero, the remaining inputs on \(J\) are bounded directly by the observation and there is no remaining input on \(J^c\).

For precision about sample-dependent limits, work in the two possible kernel dimensions, specifying the first coordinates as above when needed.
Use compact families of limiting data with fixed upper bounds on the observed systems and inverse substitution, positive lower bounds on \(\|t^\infty\|\) and on the noise stack on \(K_0^\perp\), and a joint lower bound for observation and noise on the full domain.
The observation cannot vanish at the limit since its bounded finite orbit contains the coordinate rows.
For the strict inequalities on \(\ker t^\infty\) also fix positive lower bounds on the singular values at the required ranks for the horizontal lists of all coefficient images of each fixed-dimensional isometry into that kernel.
Such bounds at the limiting data follow by compactness of the isometries.
One can use countably many choices of these margins covering all limits.
The [cap and projected rank proof](Yin_C_F0494_v1.md#cap) then gives a common erasure allowance at each fixed count fraction.
Indeed the joint lower bounds are those in the cap step, and the threshold in (5) there is uniform by the same compactness argument on coefficient data and input planes, since the limiting weighted differences remain strict.
The count fraction is fixed before a lower threshold on the site norms is tested.
Use successively finer finite nets on these compact families and the high-direction exclusions for \(Y\) as in the all-site estimate.
In the coordinates already chosen the type-zero input and output planes are fixed.
The vector test at a net center can therefore be used on these same inputs, with arbitrarily small residual on unit combinations from the coefficient approximation.
The erased variables remain free.

Fix \(\xi>0\) sufficiently small for the tall rectangle argument below.
Choose the count fraction in the vector test sufficiently small in terms of \(\xi\), then take \(\lambda_*\) within its erasure allowance and below \(\min(\xi/4,\delta'/4)\), and use \(0<\lambda_0<\min(\lambda_*,\delta'/(2v))\).
Outside the erasures the \(\lceil\xi n/2\rceil\)-th largest site Hilbert–Schmidt norm of \(Y\) tends to zero.
Otherwise a standard complex Gaussian combination gives a fixed positive threshold on at least the tested count with probability bounded below by the [second and fourth moment argument](Yin_C_F0623_v1.md#spread).
This remains true after removing the first input coordinates of norm \(o(1)\) above, by their squared Hilbert–Schmidt bound \(o(n)\).
Choose the net so fine that the expected squared residual on that combination, divided by \(n\), is arbitrarily small compared with the squared threshold times the squared vector test bound.
Markov and homogeneity contradict the test.
In this argument the vector test bound may be taken uniform on the compact family.
Besides the uniform rank and cap margins just verified, the choices in [the row comparison](Yin_C_F0494_v1.md#cross) depend only on these margins, fixed dimensions and upper bounds on the maps.

Adjoin these largest sites to the erasures, obtaining \(F_1\) of size at most \(\xi n\) with squared mass \(o(n)\) off it.
The matrix stacking \(B_{ji}Y_i\) in the colors at \(i\in F_1\) has bounded operator norm and squared Hilbert–Schmidt norm at least a fixed positive multiple of \(n\).
This follows from the joint lower bounds, since the observed stack \(\pi_J tY\) has squared mass \(o(n)\).
On the output sites \(J\setminus F_1\) the coefficients \(T_i\) are identity.
The horizontal concatenation
\[
                [\,\bar W_{j,J\setminus F_1,F_1}\,]_{j>0}
\]
has tight inverse singular values on the column side, uniformly over these choices for sufficiently small \(\xi\).
Indeed the [multiple-copy rectangle proof](Yin_C_F0583_v1.md#source) uses now at least \(\delta' n/2\) output sites.
In its displayed pattern comparison take \(\lfloor \delta' n/8\rfloor\) tested outputs in place of \(\lfloor n/4\rfloor\), choose \(2g'\xi<\delta'/16\) with \(g'\) the number of colors, then take the number of copies large to pay for all subsets.
The same fixed threshold for each rank allowance follows by the trace test there.
Applying the rectangle to the stacked inputs thus gives output of squared mass at least a fixed multiple of \(n\), even after dropping \(o(n)\) left directions.
To see this first restrict away from a sufficiently small fixed fraction of low singular directions and from the inverse image constraints of the discarded outputs, losing at most their combined dimensions times the squared input operator bound.
The high left directions of all the inputs restricted to columns outside \(F_1\) cost \(o(n)\) dimensions.
After projecting those out the contribution from outside \(F_1\) and the drift has squared mass \(o(n)\), contradicting the equation on \(J\setminus F_1\).
This proves (6c).

<a id="transferpartial"></a>
#### Comparing the two equations with the restricted observation

Use \(\simeq\) for equality up to rank \(o(n)\) and norm error at most \(e^{-c' h_n}\) for some \(c'>0\), allowing a decrease of the constant through the fixed number of operations in the [precision calculation](Yin_C_F0631_v1.md#precision).
Use \(G_+\) for the first restricted inverse repair and \(\mathsf p:=\operatorname{diag}(p_i)\).

In the [transfer of sources](Yin_C_F0631_v1.md#transport) take the observed rows on \(J\) only.
For each set \(H\) there form the same subspace of second observations with arbitrary sources on \(H\), projected onto \(J\), adding the required axes at the omitted sites in \(J\).
Take the subspace from the original full second equations as there, before taking the normalized quotient or changing the unobserved inputs.
It is still specified without entries internal to \(H\), using the phase convention that removes the incident site if needed.
Its perpendicular projection \(E_H\) in \(\mathbb C^J\) is rational of the same polynomial degrees on the rank strata, with \(J\) one more site mask.
The subspace is contained in
\[
           \operatorname{ran}\big(\pi_J\mathsf p\, t(G_-)_{:,H}\big)
                      +\text{a space of dimension }o(n)
\]
by (6b) after taking the row quotient.
The changes on unobserved inputs preserve this inclusion even if their norms before changing were arbitrarily large.
In fact the induced right sides retain their support on \(H\) up to the omitted ranges, whose dimensions do not increase under the output maps \(T_i\).

One has \(\|E_H\pi_J\rho x^+\|\le\sqrt n e^{-2^{10}h_n}\) by (6a).
Choose a fixed lower fraction \(\lambda>0\) sufficiently small compared with \(\lambda_0\) for the partition below.
For \(\lambda n\le |H|\le\lambda_0 n\) the same interpolation on just the first equation gives
\[
                       E_H\pi_J s (G_+)_{:,H}\simeq0 .
\]
For this step the proof of (6) in the transfer of sources uses only the independence of the projection from the internal rectangle, its degree and the observed bound.
Indeed the \(\gamma n/3\) correction rows in that proof for any putative positive fraction \(\gamma\) of large singular values are now selected among the rows on \(J\).
The input variations in \(G_+\) and their projections in the old equations are unchanged.
The choice of fresh columns within \(H\) uses only the first one-sided estimate, at fixed observed fraction much smaller than \(|H|/n\), without an intersection with \(J\).
All first-side dimension and degree estimates are thus identical, including the Gaussian enlargement.
The additional \(2^n\) possible masks \(J\) are covered by choosing the fixed exponential rate larger before choosing the interpolation degree.
Using (6c) in place of (3) there gives tight maps \(D_H\) satisfying
\[
              \pi_J s(G_+)_{:,H}
                       \simeq\pi_J\mathsf p\, t(G_-)_{:,H} D_H .
\]
Compare \(D_H\) on a cell and its subsets of size at least \(\lambda n\).
In the difference of the two equations the left side cancels on the subset, and (6c) gives negligible off-diagonal cuts of the corresponding \(D_H\) by inverting on singular values above \(1/n\).
Smaller column sets can be enlarged disjointly after splitting the row set into halves as there.
Use [the disjoint pivot estimate](Yin_C_F0414_v2.md#pivot) on each cell, obtaining a tight site-diagonal \(D\) with
\[
                   \pi_J sG_+\simeq\pi_J\mathsf p\, tG_-D .           \tag{6d}
\]

Here we choose the deterministic partitions in that proof so that every cell used on the current sequence meets \(J\) on a fixed positive fraction of sites.
Take \(q'\) nearly equal cells with fractions strictly between \(10\lambda\) and \(\lambda_0/2\) there, allowing \(\lambda\) sufficiently small.
A fixed finite family of partitions suffices for every \(J\) as in (6a).
Indeed use the coordinates of the uniform grid \(\{1,\ldots,q'\}^M\), assigning the \(n\) sites to the grid points in counts differing by at most one.
Each coordinate gives a partition.
The centered indicator vectors of any two cells from different partitions, normalized in the empirical inner product, have inner product \(o(1)\).
If each partition has a cell with overlap below \(\delta' n/(2q')\), each of the \(M\) corresponding unit vectors has absolute inner product bounded below by the same positive constant with the indicator of \(J\).
This is impossible for sufficiently large fixed \(M\), since their Gram matrix has norm \(1+o(1)\).
Use the finite collection of all cells and pairs for the deterministic principal complementary tests.
One may do this for countably many choices of \(\lambda,\lambda_0\) before selecting limits, as in the localization proof.

For phases incident to one prescribed site omit this site from all the cells.
This keeps every entry incident to it available outside the internal rectangles, costs bounded rank in the assembly and changes the principal complementary singular counts by at most a bounded number by interlacing.
For each cell or pair \(H\) use the [Schur lifts and input comparison](Yin_C_F0631_v1.md#inputs) with \(\widetilde V\) in place of the second pencil.
The lifts \(U_P,U_V\) and their Schur matrices \(P_e,V_e\) use only tightness of the direct and repaired matrices on the full square and deterministic complements.
With \(A_e,B_e\) the two Schur inverse repairs, \(R_H:=B_e(D|_H)A_e^{-1}\), the two equations are now
\[
        \pi_J sU_P\simeq \pi_J\mathsf p\, tU_V R_H,\qquad
                              V_e R_H\simeq(D|_H)P_e .
\]
Use \(F:=\pi_J\mathsf p\, tU_V\) in the filter (9) there, legitimate by (6c) and the lift formula.
Indeed \(F B_e\) agrees with \(\pi_J\mathsf p\, t(G_-)_{:,H}\) up to rank \(o(n)\).
Tightness of \(B_e\) therefore gives tight inverse singular values for \(F\) on the column side.
Thus for sufficiently small fixed \(c_1>0\) the filtered map
\[
        \widehat R_H:=(F^* F+e^{-c_1 h_n}I)^{-1}
                       F^*\pi_J s U_P
\]
agrees with \(R_H\) up to \(\simeq\), since the regularized left inverse costs at most \(e^{c_1h_n/2}\) and its product with \(F\) misses identity by at most \(n^2 e^{-c_1h_n}\) on singular values above \(1/n\).
After the same Moore–Penrose replacements each filtered family has polynomial degree in a fixed number of parameters on polynomially many rank strata.
The additional maps in (6b) are just a fixed number of channel matrices with the two masks.
Thus the mesh bounds in the independent rectangle test still apply.
The empirical norm tests needed in that argument allow removing the large diagonal sites at rank \(o(n)\).

In the test on a disjoint cut of the filtered \(R_H\), use the two cut sets \(J_0,K_1\) and take the third set \(L\) inside \(H\cap J\).
If the cut has a positive fraction above the tested threshold, one can first take a sufficiently small fixed positive fraction in \(L\) and remove it from both cut sets, costing at most \(2\max(v,\dim\mathscr T^+)|L|\) in rank.
Use the same projection \(\Pi\) off the row space of \((P_e)_{L,K_1}\) and write \(Y:=(\widehat R_H)_{J_0,K_1}\Pi\) for the resulting cut of the filter.
It retains a positive fraction above threshold after these removals, by taking \(|L|/n\) small enough.
On the rows in \(J_0\cap J\) the first equation still gives \(tY\simeq0\).
On \(J_0\setminus J\) the stack \(B_{ji}\) alone is bounded below.
Hence the vertical stack of the sitewise noise images of \(Y\) has a positive fraction above the smaller threshold used in (10) of that proof.
Indeed a joint lower bound holds with the observation on just the indicated rows.
The rectangle on \(L,J_0\) uses precisely those noise images since \(T_i=I\) on \(L\).
Specifically, projecting the \(L,K_1\) cut of the second equation on the right by \(\Pi\) gives
\[
       \sum_{j>0}\big(\overline{W_{j,L,J_0}}\otimes I_v\big)
          \operatorname{diag}_{i\in J_0}(B_{ji})Y+Z_0\simeq0 .
\]
The translation \(Z_0\) uses the Schur correction and columns outside \(J_0\).
The direct entries in \(\Pi\) use only \(L,K_1\), and the lift formula for the filter uses only the complement and crossing rectangles.
Thus the filtered coefficients and the translation terms still miss \(L,J_0\) and its reflections in the rational families, including all the allowed masks.
Apply [the independent rectangle bound (13)](Yin_C_F0583_v1.md#random) to the component of the vertical stack with the positive singular count, as in [the disjoint cut proof](Yin_C_F0631_v1.md#inputs) at its [fixed precision](Yin_C_F0631_v1.md#precision).
The extra masks cost at most an exponential in \(n\), absorbed by the same \(2^n o(1)^{c''n}\) row bound at each fixed rank allowance.
Consequently the disjoint cuts are negligible and the same diagonal replacement and assembly give a tight site-diagonal \(R\) with
\[
            \widetilde V R\simeq D P(W),\qquad
                       \pi_J s\simeq\pi_J\mathsf p\, tR .               \tag{6e}
\]
Indeed the final assembly uses the full Schur equation on each pair of cells before multiplying by the full inverse repairs.
Only the observation equation has been restricted.

<a id="graphpartial"></a>
#### Passing to a nonzero quotient relation on all sites

Take limits of the site maps and flags as in [the limiting equations (12)](Yin_C_F0631_v1.md#graph), keeping also the observation indicator.
Drop superscripts for limit coefficients.
For a typical ordered pair \(i,l\) the resulting equations from (6e) are
\[
  \begin{split}
           D_i^0 R_i&=D_i P_0,\qquad
                  s=p_i t R_i\quad\text{on observed sites},\\
          T_i B_{jl}R_l&=\rho_{il,j}D_iP_j,\qquad
                   (1-|\rho_{il,j}|^2)\|D_iP_j\|^2=0\quad(j>0).
  \end{split}                                                         \tag{6f}
\]
Here \(\rho_{il,j}\) denotes the limiting ordered pseudovariance in the convention of the cited proof.
The squared-error calculation there permits the additional left and right channel maps determined by the two site types.
The site marginals of a sampled triple are still product.
No independence between the edge limits and those marginals is used.

If \(K_0=0\), these are the original equations except that the observation gives nonzero maps on just a positive fraction.
This suffices for the [strict quotient argument](Yin_C_F0631_v1.md#graph).
If \(\dim K_0=1\), on unobserved sites \(f^*T_i=0\).
The two noise equations give \(f^*D_iP_j=0\) for every \(j>0\), hence \(f^*D_i=0\) by the full noise image span.
The drift equation now implies \(e^*R_i=0\), since \(f^*D_i^0=c e^*\) there.
It follows that \(B_{ji}R_i=V_jR_i\) for both kinds of site.
In particular the extra \(b_j\) terms have disappeared.

Let \(\pi_{\rm in},\pi_{\rm out}\) be the quotient maps by \(K_0,V_0 K_0\) and let \(C_j\) be the induced coefficient maps.
Since \(\pi_{\rm out}T_i=\pi_{\rm out}\) and \(\pi_{\rm out}D_i^0=C_0\pi_{\rm in}\), define
\(R_i':=\pi_{\rm in}R_i,\ D_i':=\pi_{\rm out}D_i\).
They satisfy
\[
                C_0 R_i'=D_i' P_0,\qquad
                C_j R_l'=\rho_{il,j}D_i'P_j,\qquad
                    (1-|\rho_{il,j}|^2)\|D_i'P_j\|^2=0
\]
on the **whole** limiting array.
These maps cannot both vanish almost surely.
Otherwise \(R_l\) has image in \(K_0\), giving \(B_{jl}R_l=0\) for every noise.
The original noise equations then give \(D_iP_j=0\), so \(D_i=0\).
On observed sites \(V_0 R_i=0\) and injectivity on \(K_0\) gives \(R_i=0\), contradicting \(s\ne0\) there.

In either case take the last nonzero layer of the resulting strict flag as in the cited proof.
Its simple type belongs to the original second list since we have taken a quotient by an equal pair.
The proof following (12) there uses only the noise and drift equations and the positive probability of a nonzero map on this layer.
It gives a strict quotient of \(P\) and invertible maps to that layer satisfying the active equations.
The first quotient is a selected nonconstant type.
The [two-type triangle argument](Yin_C_F0643_v1.md#separation) then contradicts the separation imposed for this type, including in the reversed order.
This proves (6a).
All tests used in taking the sequence may be imposed at countably many fixed rational tolerances on the original samples.
As in the original joint scalar estimate we may work at each fixed regular evaluation on a full-probability event and then use Fubini.

<a id="local"></a>
### Correcting selected sites with the image of one letter

We work at a fixed regular tuple of levels as above.
All the conclusions needed here hold for almost every such tuple with an almost sure event allowed to depend on it.
Write \(P_j:\mathscr T\rightarrow\mathscr U\) for the restriction of \(\mathbb H_j\).
These spaces have the same dimension and the restricted pencil has an invertible substitution by [the amplified invariant space calculation](Yin_C_F0647_v1.md#prescription).
In separate systems work in each orientation and take direct sums of the conclusions.
In one system put \(P:=P(W)\), using \(\bar W\) for the opposite orientation when separate.
Let \(G_P\) denote the inverse after raising singular values below \(1/n\) to \(1/n\), with arbitrary completions at zero.
This changes rank by \(o(n)\) and both the pencil and its repaired inverse have tight singular laws, by [weak singular convergence](Yin_C_F0397_v1.md#weak) and [free injectivity](Yin_C_F0385_v15.md#statement).

For any fixed \(\kappa>0\) there is a sufficiently small fixed \(\lambda_*>0\) such that, almost surely, uniformly on
\[
               |K|\ge\kappa n,\qquad |H|\le\lambda_* n ,
\]
the map
\[
             \pi_H G_P \iota_K:(\mathscr C)^K
                                 \longrightarrow(\mathscr T)^H
\]
has at most \(o(n)\) row singular values below \(1/n\).
Here \(\iota_K\) inserts the indicated channel space at the sites of \(K\), and \(\pi_H\) is site restriction.
The observation in the adjoint is only on \(K\).
We verify this variant of [the localized inverse estimate](Yin_C_F0631_v1.md#observability).

Take the tuple \(P_j^*\) with observation \(T_C:=P_*^*\) on \(\mathscr U\).
Its stacked noise maps are injective by the definition of \(\mathscr U\).
Every nonzero subspace \(E\subseteq\ker T_C\) has strictly larger image span under the full tuple \(P_j^*\).
Indeed dimensions cannot decrease by the invertible substitution.
In case of equality, writing \(F:=\sum_{j\ge0} P_j^* E\), the maps \(P_j\) send \(F^\perp\) into \(E^\perp\).
The quotient maps from \(\mathscr T/F^\perp\) to \(\mathscr U/E^\perp\) give a nonzero balanced quotient with the marked map zero, since \(P_*\mathscr T\subseteq E^\perp\).
It has an invertible substitution, by the equal dimensions and triangularity at the substitution.
Any simple quotient of it would contradict the activity proved after (3).

For [the weighted inequality (2)](Yin_C_F0493_v1.md#statement) take the full output projection on both kinds of sites.
For \(E_0\subseteq\mathscr U,\ E_1\subseteq\ker T_C\), each dimension difference is nonnegative by the substitution.
The second is positive if \(E_1\ne0\) by strictness there.
If \(E_1=0,\ E_0\ne0\) it is still positive by joint noise injectivity.
Thus [the two-type vector estimate (2)](Yin_C_F0494_v1.md#statement) applies, including [the erasure of a sufficiently small set of rows](Yin_C_F0495_v1.md#omissions).

Suppose the singular count fails along a subsequence by a positive fraction.
Use the corresponding subspace on the column side of the adjoint map, insert it on \(H\) and apply \(G_P^*\).
As in the cited localized estimate, remove \(o(n)\) directions to kill the repair error and a sufficiently small fixed fraction to ensure a positive lower bound on this last map, by tightness of the pencil.
Orthonormalizing gives an isometry \(Y\) of width at least a fixed positive multiple of \(n\), with
\[
                 (P^*Y)_{H^c}=0,\qquad
                          \|(T_C Y)|_K\|=O(1/n).
\]
For the second bound use \(T_C=T_C\pi_{\mathscr C}\) on channels.
We can restrict \(K\setminus H\) to a fixed positive fraction bounded away from one and observe there.

Choose \(\xi>0\) sufficiently small for the [tall rectangle estimate](Yin_C_F0583_v1.md#source) used in the localized estimate.
Take the vector test at a sufficiently small fixed count fraction in terms of \(\xi\), then take \(\lambda_*\) within its erasure allowance and below \(\min(\xi/4,\kappa/4,\kappa\dim\mathscr C/(2\dim\mathscr T))\).
Outside \(H\) the \(\lceil\xi n/2\rceil\)-th largest site Hilbert–Schmidt norm of \(Y\) tends to zero.
Otherwise a standard complex Gaussian combination of the columns exceeds a fixed positive threshold on a fixed multiple of \(\xi n\) sites with probability bounded below, by the second and fourth moment calculation in [the localized proof](Yin_C_F0631_v1.md#observability).
The expected squared observed norm is \(O(1/n)\), and the row residual is zero with the columns on \(H\) treated as erased inputs.
After scaling by the fixed threshold this contradicts the vector test.
The fraction in that test is chosen independently of the threshold.

Let \(F_1\) consist of \(H\), those largest sites and the \(o(n)\) sites with a diagonal larger than one in modulus.
The squared mass of \(Y\) outside \(F_1\) is \(o(n)\), while the stacked noise images of \(Y_{F_1}\) have squared mass at least a positive multiple of \(n\) and bounded operator norm.
The horizontal concatenation of the rectangles \(W_{j,F_1^c,F_1}\) has tight inverse singular values on the column side uniformly on these sets by the same tall rectangle estimate.
Thus the squared output mass off \(F_1\) is at least a positive multiple of \(n\) even after projecting off \(o(n)\) rows.
Indeed both the small singular directions and any further lost ranks cost at most their dimensions times a fixed bound on squared input operator norm before applying the fixed lower singular threshold.
Project off the high left directions above three of the principal zero-diagonal inputs on \(F_1^c\), costing \(o(n)\) rows by weak singular convergence.
The remaining term of the equation from \(Y_{F_1^c}\) now has squared norm \(o(n)\), contradicting \((P^*Y)_{F_1^c}=0\).
This proves the assertion.

<a id="population"></a>
### Measurements with both reflected entries retained

On the marked letter reduce each prescribed mixture weight to \(a/n\), with \(a\) a sufficiently large fixed constant chosen below.
On each designated entry draw the component data \(c,\omega\) before the selector, using the residual law independently if the selector is off.
For two components select with probability \(2a/n\) and then choose a uniform component label.
On reversed edges conjugate the direction.
Omit undesignated entries in what follows.
This construction has the given entry law, and can be coupled to auxiliary candidate records conditionally on the entry, independently between distinct edges and colors.
With \(j\) now indexing the one or two directions on the marked letter, write
\[
           b_{il,j}:=\mathcal A_*(\omega_{il,j})x_l,\qquad
                       H_n:=(\log n)^3 .
\]
There are fixed \(\zeta,\kappa>0\) and \(C_0<\infty\) such that at least \(3\kappa n\) rows \(i\) satisfy, for every linear functional \(\lambda\) on the stacked space with nonzero restriction to \(\mathscr C\),
\[
    \#\left\{l\in O\setminus\{i\}:\ (i,l)\text{ designated},\quad
      \max_j|\lambda b_{il,j}|
           \ \ge\ e^{-v_n-C_0 H_n}\|\lambda|_{\mathscr C}\|\right\}
                                      \ge \zeta n .                      \tag{6}
\]
In all cases \(\|\lambda\mathbb H_*|_{\mathscr T}\|\) controls \(\|\lambda|_{\mathscr C}\|\) up to a fixed factor, by a right inverse on the fixed image space at the tested levels.

Pick at least \(\delta_* n\) rows having at least \(\delta_* n\) designated positions by counting the two incidences of every designated edge.
In the signed case apply [the scalar estimate (5)](Yin_C_F0626_v1.md#linear) to \(\lambda\mathbb H_*\) with fewer than \(\delta_* n/2\) exceptions.
The [smaller observed fraction argument](Yin_C_F0631_v1.md#transport) permits this choice, and the proof for [the action space](Yin_C_F0643_v1.md#prescription) tests exactly the rows on that space.
For option 2 apply [the joint estimate on a fraction of sites](#partial) with fewer than \(\delta_* n/2\) exceptions, with phase list \(\bar\omega_{il,1}/\omega_{il,1}\), filled in by one on missing positions.
This list uses only the record of a single site.
Use [the fixed precision](Yin_C_F0631_v1.md#precision) and the [supplementary Gaussian ranges](Yin_C_F0631_v1.md#gaussian).
For option 3 use the one-sided estimate with fewer than \(\delta_* n/2\) exceptions on whichever of the two restrictions has larger norm.
At each resulting position use the two rows \((\omega_{il,j},\bar\omega_{il,j})\), whose determinant has modulus at least \(2e^{-v_n}\).
At least one component therefore sees the larger measured scalar up to the factor \(e^{v_n}\).
This proves (6) without any separation in option 3.
In every case one may take \(\kappa=\delta_*/6,\ \zeta=\delta_*/3\), absorbing the \(o(n)\) omitted sites.
If one uses just the original joint estimate (2) in option 2, the proof below still works with \(n-o(n)\) designated neighbors at each of at least \(\delta_* n\) sites and weight \(b_n/n\), \(b_n\rightarrow\infty\).
Indeed first propose the direction and offset for this weight, then thin the selector independently with probability \(\min(1,a/b_n)\) for each fixed integer \(a\).
This keeps the same proposals and actual samples for all those choices.
One can take the next estimates simultaneously for countably many fixed lower fractions and sufficiently large fixed integer choices of \(a\), using the eventual positive fraction in [that joint estimate](Yin_C_F0631_v1.md#row).

Write \(F\) for any excluded set of sites and \(\mathcal E\) for the selected positions with both endpoints outside \(F\).
Take \(F\) to include the nonordinary sites.
Let \(j(e)\) be the selected component at \(e\).
For \(h\in\mathbb C^{\mathcal E}\) denote by \(\mathbb D(h)\) the increment of the stacked pencil obtained from the directions \(\omega_{il,j(e)}\), extending linearly in \(h\).
In particular both reflected entries are multiplied by the **same** complex variable.
Define the linear map \(J_x h:=\mathbb D(h)x\).
Its evaluations on site rows \(\lambda=(\lambda_i)_i\) are
\[
  (\lambda J_x)_e=L_{il,j(e)}(\lambda),\qquad
  L_{il,j}(\lambda):=\lambda_i b_{il,j}+\lambda_l b_{li,j},
                             \quad e=\{i,l\}.
\]
All scalars used for physical entries before this complex extension are real.

Fix a small \(\theta>0\) in terms of \(\zeta,\kappa\).
Outside summable events, simultaneously for every \(F,x,\lambda\), at most \(\theta n^2\) of the designated positions with labels outside \(F\) satisfy
\[
                     |L_{il,j}(\lambda)|> n\|\lambda J_x\| .          \tag{7}
\]
To see this condition only on the proposed directions, before drawing the selectors.
Use [the polynomial product sampling proof](Yin_C_F0629_v1.md#sample) on the population of designated positions with their one or two labels.
For precision, put \(m_i:=\mathbf1_{\{i\notin F\}}\) and use as parameters the \(m_i\), the real and imaginary parts of the entries of all \(x_l,\lambda_i\), of the fixed-size coefficient matrices and one positive tolerance \(R\).
On blocks of fixed length \(L_0\) the two bounded-degree polynomials are
\[
         P:=\sum_{\rm block}|m_i m_l L_{il,j}(\lambda)|^2,
                       \qquad Q_0:=e^{100} L_0 R^2 .
\]
There are \(O_D(n)\) real parameters.
If all sampled moduli after masking are at most \(R\), each block is strong in [the word estimate](Yin_C_F0498_v1.md#words).
A weak block must miss all the moduli larger than \(n R\).
If at least \(\theta n^2\) moduli exceed \(n R\), the weak-block probability for independent draws can therefore be made arbitrarily small at each fixed witness by taking \(L_0\) large in terms of \(\theta\).
Use \(A_*=10\) and sufficiently large fixed \(K_0\) in the cited sampling proof with \(\lceil K_0 n\rceil\) blocks.
In its rank comparison the log monomial count with \(p=O_D(n)\) parameters is at most \(p(1+\log(1+C L_0 K_0 n/p))<K_0 n/2\) after this choice.
Here \(C\) is fixed before \(K_0\).
Thus the existence of such a witness with all sampled moduli at most \(R\) has exponentially small probability.
Condition on distinct underlying positions among these draws, at bounded cost since the number of designated positions is at least a fixed positive multiple of \(n^2\).
Use the first \(L_0\lceil K_0 n\rceil\) selected positions in random order.
Their number is available except at exponentially small cost for \(a\) sufficiently large by the binomial lower tail, and conditionally on the count their ordered law is precisely this law with distinct positions and uniform component labels.
Use \(R=\|\lambda J_x\|\) when positive and an arbitrarily small positive \(R\) otherwise.
This proves (7).
We can also suppose there are \(O_a(n)\) selected positions in total, by the upper tail.

The exceptional positions in (7) can be made common to all \(\lambda\), at a cost of increasing \(n\) to \(n^2\).
Indeed give the row space the Hilbert norm
\[
                      \|\lambda\|_u^2:=\|\lambda J_x\|^2+u^2\|\lambda\|^2
\]
for \(u>0\), and take a standard circular Gaussian row in this norm.
It has norm at most \(2\sqrt{Dn}\) with probability at least \(3/4\).
If a functional \(L_{il,j}\) has dual norm above \(n^2\), the probability of modulus at most \(2n\sqrt{Dn}\) is at most \(4D/n\) by the complex Gaussian density.
Thus with probability at least \(1/2\) this position is exceptional in (7).
Taking expectations, at most \(2\theta n^2\) positions have such a large dual norm.
Let \(u\downarrow0\) on a subsequence with the exceptional set fixed, at this size.
On the other designated labeled positions outside \(F\) this gives
\[
                   |L_{il,j}(\lambda)|\le n^2\|\lambda J_x\|
                                 \qquad\text{for every }\lambda .
\]

There is a set \(A_0\) of boundedly many sites and a set \(K\) of size at least \(\kappa n\), disjoint from \(A_0\cup F\), such that
\[
             \|(\lambda_i|_{\mathscr C})_{i\in K}\|
                    \le n^{O(1)} e^{v_n+C_0 H_n}\|\lambda J_x\|
                                  \qquad(\lambda|_{A_0}=0),            \tag{8}
\]
provided (6) holds and \(|F|/n\) is sufficiently small in terms of \(\kappa,\zeta\).
In fact at least \(2\kappa n\) rows outside \(F\) still have the count (6) with \(\zeta n/2\) sites after removing \(F\) and the common exceptional positions, by counting their two incidences and choosing \(\theta\) sufficiently small.

For each such row take \(M\) independent uniform draws of sites.
With probability at least \(3/4\) these sites contain for **every** row functional of restriction norm one a site with a remaining designated label witnessing at least half the threshold in (6).
Here \(M\) is a sufficiently large fixed number independent of \(i,n\).
Indeed use the sets where a real or imaginary component of a functional value on a remaining label has absolute value at least half the threshold.
They each contain at least \(\zeta n/2\) sites when the union over components and remaining labels is taken for the functional.
On a list of \(2M\) draws the number of distinct incidence patterns is at most \(C_D(1+M)^{C_D}\) by the [hyperplane count](Yin_C_F0398_v1.md#spread).
For the count only, enlarge the functional by an arbitrarily small positive factor to realize a weak threshold pattern by strict inequalities, using finiteness of the tested entries.
If the first half misses one such set, the other half contains at least \(\zeta M/4\) hits with conditional probability at least \(1/2\), by fixing one missed set and using the binomial lower tail.
Randomly permuting all draws shows that the probability of the two conditions together is at most \(C_D(1+M)^{C_D}2^{-\zeta M/4}\).
This gives the claimed bound.
By expectation use one such sample \(A_0\) on at least \(3\kappa n/2\) rows, discarding its own sites to obtain \(K\).
On every retained sample position for (8) the second term \(\lambda_l b_{li,j}\) vanishes.
The common bound and the lower threshold therefore give (8).

Consequently for any \(u\in(\mathscr C)^K\) there is a linear choice of \(h\) of norm at most \(e^{o(n)}\|u\|\) satisfying
\[
                           J_x h=\iota_K u
                             \quad\text{off }A_0 .
\]
Indeed (8) is the dual bound for this assertion on the outputs outside \(A_0\).
Define the map sending the adjoint of the restricted \(J_x\) applied to a test column to the adjoint of the insertion applied to that column.
It is well defined by (8), and taking the adjoint after zero extension gives the asserted choice.
The omitted sites \(A_0\) cost only boundedly many equations.

<a id="parameters"></a>
### Exact equations near a failed assignment

Suppose the prescription fails at all \(r\) levels at \(\eta' n\) sites for some fixed \(\eta'>0\).
Choose \(S\) of \(\lfloor\tau n\rfloor\) failures together with one common failing assignment per site and the deletions at each level.
Take \(\tau>0\) sufficiently small compared with \(\eta',\zeta,\kappa\) and \(1/(1+k_0)\), also requiring \((1+k_0)\tau<\lambda_*\) for the localized inverse estimate at fraction \(\kappa\).
Exclude the bounded supports of the drives.
We can arrange that \(S\) misses all its assigned leaves.
Indeed the graph of assignments on failing sites has average degree at most \(2k_0\) in each induced subgraph, so repeatedly selecting one vertex of degree at most \(2k_0\) and removing it and its neighbors suffices.
Put \(H:=S\cup\bigcup_{i\in S}L_i\).
Take \(F\) in the preceding estimates to contain \(H\), the nonordinary sites and the bounded supports.
Its size is at most \((1+k_0)\tau n+o(n)\).

In the probability calculation fix all these site sets and choices.
Condition on the selectors with their component labels, offsets and directions, then expose all array data except the \(N:=|\mathcal E|=O(n)\) real parameters of the selected positions with both ends outside \(F\), and their reflections.
Leave auxiliary candidate records on these positions unexposed whenever they use the hidden variables.
The latter variables are independent with the conditional bounds (1).
Every record used for (4) on \(S\) and all the alphabets at those centers are exposed.
In this enumeration fix the site sets \(S,H,F\) first, and specify the leaves by their indices in the exposed alphabets at those centers, checking the prescribed union \(H\).
For availability the omitted columns are known given the omitted sites and their incident records.
One may include the whole available set among the fixed site sets, costing \(2^n\) possibilities.
Thus no cost of \(n\) possible neighbors per assigned leaf is incurred, even if the subset of \(A_n\) permitted neighbors is random.
These experiments are for fixed choices only.
We take a union after the estimates and never condition on the data-dependent choices or the population tests.

Extend \(x\) by zero to the nonordinary sites.
Let \(t\in\mathbb R^N\) be the actual hidden parameters and \(\mathbb H(t)\) the full stacked pencil, including the repeated channels and levels.
Use the equations
\[
                            \Phi:=\mathbb H(t)x-F_*=0 .               \tag{9}
\]
The possible right sides \(F_*\) use \(o(n)\) complex parameters.
Indeed one allows arbitrary values on the nonordinary and bounded source sites and combinations of the omitted columns and the fixed Gaussian lists elsewhere as in [the old variable count](Yin_C_F0626_v1.md#variables).
For these fixed sets the columns are exposed because \(F\) contains the nonordinary sites.
The complex extension of \(\mathbb H(t)\) uses \(\mathbb H(t+h)=\mathbb H(t)+\mathbb D(h)\), without conjugation of the new variables.

At \(i\in S\) use the following notation separately at each level, temporarily writing \(X_i\) for the single-level component.
Let \(C_i\) collect the common equations and coordinate deletions and put \(s:=s_0+m_0+s_1\).
By [the dual test for failure](Yin_C_F0626_v1.md#failure) and (4), some row \(\rho_i\) and multipliers \(a_i\) on the \(s\) rows satisfy
\[
               \Psi_i:=\rho_i X_i-a_i\binom{C_i}{Y_i},
                      \qquad \|\Psi_i\|\le C e^{-g/200}.               \tag{10}
\]
Here \(\rho_i v_i=1\) for one member \(v_i\) of a fixed basis of \(\mathscr T_1\), by first normalizing the restriction norm and then rescaling by a coefficient bounded below at the tested level.
We seek an exact zero of these relations near the actual data, leaving all the assigned leaf rows fixed.
A change \(v_i u_i\) at \(i\), with \(u_i\) a row of length \(b\), adds precisely \(u_i\) to \(\Psi_i\).
By the independence of the target actions across levels, all such changes are in the stacked \(\mathscr T\).
No bound on any multiplier is necessary.

<a id="linearization"></a>
### A right inverse for the changes

First consider the map
\[
   (E,u)\longmapsto
             \big(P E+\iota_K u,\ \pi_H E\big),
        \qquad E\in\mathscr T^n,\quad u\in(\mathscr C)^K .
\]
It has a polynomially bounded linear right inverse on a subspace of codimension \(o(n)\) in \(\mathscr U^n\oplus\mathscr T^H\).
In fact for a desired output \((d,w)\) use \(E=G_P(d-\iota_K u)\).
The [localized inverse estimate](#local) solves
\[
                  \pi_H G_P\iota_K u=\pi_H G_P d-w
\]
with this cost when the right side is in a subspace of codimension \(o(n)\).
This imposes at most \(o(n)\) linear conditions on \((d,w)\), and \(\|G_P\|\le n\).
Impose another \(o(n)\) conditions to kill the repair error on \(d-\iota_Ku\).
This gives the assertion.

Require \(w\) to vanish on the leaves and to have just the \(v_i u_i\) components of (10) at the centers, independently in the \(r\) levels.
The allowed pairs \((d,(u_i)_{i,\mathrm{level}})\) still form a subspace of codimension \(o(n)\) in their coordinate space.
For an isometry onto this subspace select a full column order minor of maximum modulus.
Its inverse has norm \(O(n)\), since every row has coefficients of modulus at most one on the selected rows by replacement.
Drop the sites missing any coordinate of \(d\) in the minor and also the sites in \(A_0\), leaving \(M\subseteq[n]\) with \(|M|=n-o(n)\).
Drop the centers missing any scalar coordinate of the \(u_i\) in the minor, leaving \(S'\subseteq S\) with \(|S'|=|S|-o(n)\).
We may prescribe all the remaining coordinates with polynomial cost by setting the other selected coordinates to zero.

Lift \(u\) by (8) to the hidden directions \(h\) and retain only the outputs on \(M\).
Use the linear map of variations
\[
      (E,h)\longmapsto
       \big(\pi_M(\mathbb H(t)E+J_x h),
                         (u_i)_{i\in S',\mathrm{level}}\big)
\]
on variations for which \(E\in\mathscr T^n\) has the indicated restrictions on \(H\).
We have obtained a right inverse \(\mathcal L\) of norm \(e^{o(n)}\) on \(\mathscr U^M\oplus\mathbb C^{rb|S'|}\).
The possible unbounded output of \(J_x h\) on the omitted \(A_0\) does not enter the assertion.
No restriction is imposed on the entries of \(x\) outside these variation conditions.

For \(E\in\mathscr T^n\) the quadratic error \(\mathbb D(h)E\) belongs sitewise to \(\mathscr U\) and has norm at most \(C\|h\|\|E\|\).
This follows from the fixed channel matrices and the Hilbert–Schmidt norm of the matrix of the scalar increments.
Consequently on the ball of radius \(e^{-g/300}\) in the image of \(\mathcal L\) the map
\[
               (E,h)\longmapsto
                \mathcal L\big(-\pi_M\mathbb D(h)E,
                      (-\Psi_i)_{i\in S',\mathrm{level}}\big)
\]
maps the ball into itself and has Lipschitz constant below \(1/2\) for all large sizes.
Indeed the two terms in its norm cost \(e^{o(n)}(C e^{-2g/300}+C\sqrt n e^{-g/200})\), and its Lipschitz bound is \(2C e^{o(n)-g/300}\).
Iterating from zero gives a fixed point by the geometric series estimate on successive differences.
Set \(x':=x+E,\ t':=t+h\) there.
These variables satisfy
\[
        \Phi|_M=0,\qquad
        \Psi_i=0\quad(i\in S',\text{ every level}),\qquad
                          \|t'-t\|\le e^{-g/300},                      \tag{11}
\]
where the equations are evaluated on the changed variables.
Indeed the linear change in (9) is exactly the negative quadratic error on \(M\), and the changes in (10) are exact because the assigned leaves did not move.
The changed variables may be complex and need not form a new Hermitian sample.

<a id="rank"></a>
### Rank at the corrected points

Consider the complex polynomial equations retained in (11), of degree at most two.
The Jacobian with respect to the \(D n\) entries of \(x\) and \(N\) entries of \(t\) has rank at least
\[
                          D n+r b|S'|-o(n).                            \tag{12}
\]
For the rows of (9) alone use differentiation in \(x\), giving the restriction of \(\mathbb H(t')\) to \(M\).
The original full pencil has \(D n-o(n)\) singular values above \(1/n\) by [the weak singular test for the full flag](Yin_C_F0647_v1.md#prescription) at these regular levels.
This includes the opposite orientation, with the negative diagonal exceptions costing \(o(n)\) ranks where applicable.
The perturbation in norm is \(O(e^{-g/300})\), and deleting \(o(n)\) output sites costs only \(o(n)\) ranks.

For the additional rows keep the image of \(\mathcal L\) as space of variations.
The changes in the first component of the preceding linear map at \((x',t')\) are the terms \(\pi_M(\mathbb D(h)\widetilde E+\mathbb D(\widetilde h)E)\) on variations \((\widetilde E,\widetilde h)\).
They lie in \(\mathscr U^M\) with operator norm \(O(e^{-g/300})\).
The second component is exactly the differential of the additional rows at the new point as well, since the variations vanish on the assigned leaves and the multipliers are fixed.
Thus composing this new map with \(\mathcal L\) gives identity up to an operator norm error \(o(1)\), so it is onto by a geometric series.
In particular the extra rows are onto on the kernel of the first rows.
This proves (12) even when the sizes of the multipliers are unrestricted.

<a id="grid"></a>
### A separate interpolation grid for each real variable

Put \(L:=\lfloor A_n^{1/2}\rfloor\).
For each hidden scalar law with distribution function \(F\), take a uniform real \(u\) on \((0,1/L)\) and form the \(L\) values
\[
                  F^{-1}(u+j/L),\qquad 0\le j<L ,
\]
using the left quantile.
Choose these shifts independently.
Picking a uniform index independently in each list realizes the product law.
The entries in a list have pairwise distance greater than \(e^{-v_n}\).
Otherwise the closed interval between two entries contains mass at least \(1/L\) by the quantile inequalities, contrary to (1).
Thus we can count successful grid words with fixed lists \(\mathcal G_a\), \(1\le a\le N\).

Use the [product interpolation at adjusted points](Yin_C_F0662_v1.md#count) with these unequal lists.
For each successful word \(w\) define
\[
            p_w(t):=\prod_{a=1}^N\prod_{r\in\mathcal G_a\setminus\{w_a\}}
                                      (t_a-r).
\]
Evaluate at one corrected point \(t'\) for each successful word.
In its own row the diagonal value is nonzero by (11), and division of a competing value by it cancels all but the differing factors.
If the words differ in \(j\) entries the ratio is at most \((2e^{v_n-g/300})^j\).
The off-diagonal row sum after this division is bounded by
\[
                    (1+2L e^{v_n-g/300})^N-1=o(1).
\]
The evaluation matrix has full rank by taking a largest coordinate of any putative kernel vector.
We give the rank count directly on the equations, avoiding an elimination with large rational degrees.
In addition to \(x,t\), count the \(o(n)\) forcing parameters in (9), the common conditions and the \(d_*-1+s\) additional parameters in (10) at each retained site and level.
Use coordinates in the selected basis to impose \(\rho_i v_i=1\).
The entries in \(Y_i\) use the exposed coefficients and the corresponding entries of \(x\).
Thus the total number of complex variables is
\[
                  m:=Dn+N+r(d_*-1+s)|S'|+o(n) .
\]
No conjugate variables need be counted, since the reflected coefficients act on the same formal scalar parameters and the solution and constraint variables occur complex algebraically.
For each fixed choice of \(q\) equations \(f_1,\ldots,f_q\) witnessing the rank in (12), take the successful words with such corrected witnesses.
There are only exponentially many possible equation subsets.
The polynomials
\[
                p_w(t) f_1^{\nu_1}\cdots f_q^{\nu_q},
                   \qquad |\nu|\le \lfloor n L\rfloor
\]
for these words are linearly independent.
Indeed in a relation take the least total degree of a nonzero coefficient in the powers of the \(f_j\).
At each corrected witness all \(f_j\) vanish and their differentials are onto \(\mathbb C^q\).
Take the homogeneous part of that least degree in the Taylor expansion of the relation.
For each multi-index of that degree the corresponding combination of the \(p_w\) vanishes at the witness, since the differentials can take arbitrary joint values.
The invertible evaluation matrix just proved forces all those coefficients to vanish, a contradiction.

All product degrees are \(O(nL)\), since \(N=O(n)\).
Writing \(B\) for the number of these successful words gives
\[
                 B\binom{\lfloor nL\rfloor+q}{q}
                     \le\binom{C nL+m}{m} .
\]
The right side has logarithm at most \(m\log L+O(n)\), while the binomial on the left has logarithm at least \(q\log L-O(n)\), directly from the product formula.
Here \(m,q\) denote only the variable and equation counts in the interpolation argument.
They are of order \(n\), and the constants in these two errors are independent of \(L\).
Consequently
\[
     \log(B/L^N)\le (m-q-N)\log L+O(n)
                     \le \big[-r c_* |S|/2+o(n)\big]\log A_n+O(n).      \tag{13}
\]
The uniform grid experiment makes this a conditional probability bound for the fixed choices.
The cost for \(L_i\) on \(S\) is at most \(k_0|S|\log A_n+O(n)\).
The site subsets, finite menus per edge, deletion sets, target basis choices, equation subsets, bounded source indices and choices of Gaussian prefixes together cost \(O(n)\) in logarithms.
The count concerns the actual equations, so no bases, right inverses or witnesses constructed from the hidden values have to be prescribed.
Use sufficiently small fixed upper fractions in all sublinear bounds in (11)–(13) so their costs are less than half the margin \((r c_*/2-k_0)\tau n\log A_n\).
The remaining bound is \(\exp(-c n\log A_n)\) for some \(c>0\) and large \(n\), hence summable even for slowly increasing \(A_n\).
This argument includes the simultaneous input tests and imposes no rate on their eventual validity.
All rank, direction and existence tests can use [the finite-dimensional measurable choices](Yin_C_F0583_v1.md#convention).
The eventual conclusion descends to the original law with its edge records, since the prescription itself uses no internal selectors.

<a id="area"></a>
### A different exceptional area for each change

Fix a disk as in the assertion following (5).
For almost every tuple of \(r\) points of the disk, the simultaneous failure event at a fixed positive fraction of sites occurs only finitely often almost surely.
Indeed, for almost all offsets use the preceding estimates on the translated univariate system on a countable exhaustion of its regular compact sets.
The additional excluded levels are finite for each fixed test, so they cost zero area in the common variable \(z\).
For the event of simultaneous failure use existence of the allowable site solutions, common conditions and other witnesses separately at the selected levels.
It is a measurable test on the original level data and the array by the same rank and finite-dimensional quantifier tests, without a need to select the joint algebra measurably in the offsets.
Fubini in these variables and dominated convergence then show that, almost surely, the relative product area of tuples admitting any such simultaneous failure tends to zero.

If at least \(\eta n\) sites have a bad assignment on more than relative area \(\epsilon_0\) each, fix these assignments and the witnessing list and common equations over the disk.
For \(r\) independent uniform points the expected number of these sites failing at every selected point is at least \(\eta\epsilon_0^r n\).
With probability at least \(\eta\epsilon_0^r/2\) there are at least \(\eta\epsilon_0^r n/2\) such sites.
This contradicts the preceding product area conclusion with any smaller fixed site fraction.
This proves the assertion following (5).
If \(q_n\le n^{-\beta}\) for fixed \(\beta>0\), one can alternatively allow all \(n\) leaves in each alphabet by taking \(a_*\) sufficiently large for the resulting choice of \(r\).
Indeed take \(L=\lfloor n^{\beta/2}\rfloor\) and \(r\beta c_*>2k_0\), using \(\log n\) in the assignment cost.
At almost every individual fixed level this also works with \(r=1\) if \(\beta c_*>k_0\), using any grid exponent strictly between \(k_0/c_*\) and \(\beta\).

<a id="ordered"></a>
## Applying the prescription to rare events

We adapt [the proof in probability](Yin_C_F0664_v1.md#argument).
Keep [the smaller initial inverse](Yin_C_F0659_v1.md#slots)
\[
                          X:=I^*J^*G J I,
\]
where \(J\) includes all nonconstant coordinates of the changed middle group and \(I\) inserts the sites in \(O_1\) on their channels.
Write \(m_a,p_a\) for the multiplicity and order of each type \(a\).
The domain of \(X\) is \(\bigoplus_a\mathbb C^{m_a}\otimes\mathscr F_a\), with \(\mathscr F_a:=(\mathbb C^{O_1})^{p_a}\).
The initial nullity is \(o(n)\) by [the complementary rank calculation](Yin_C_F0647_v1.md#probes).
The identification with the completed inverse is used only after the final common compression.
If there is no nonconstant type, [the common comparison](Yin_C_F0628_v1.md#statement) already gives the conclusion.

Use the fixed finite polynomial lists of [the derivative criterion](Yin_C_F0650_v1.md#derivatives) in options 2 and 3 and [the paired criterion](Yin_C_F0654_v1.md#statement) in option 1.
The polynomials \(p_X\) are in scalar pairings of \(X\) with finitely many unit-ball vectors on individual copies, respecting repeated variables in the paired case.
Write \(\|p\|_X\) for the supremum of the modulus on these balls.
For a rank-one insertion \(u w^{\mathsf T}\) on a type use the same insertion on every copy.
In option 1 include its transpose on the partner when present, with the type sign on the transposed term at a fixed point.
Denote the full insertion by \(V(u,w)\), zero elsewhere.
We need
\[
       \sup_{\text{probes},\,u,w}
       \left|\left.\frac{d}{d\lambda}
                     p_{X+\lambda X V(u,w) X}\right|_{\lambda=0}\right|
                                      \le e^{310g}\|p\|_X .             \tag{D}
\]
The two arguments \(u,w\) range over unit balls with one of them in the final retained space, in either order.
The norm on the right always uses the initial balls.
For option 3 the two independent prescriptions supplied here replace the only use of pairwise separation in the proof of (D).
The [ordinary site row estimates](Yin_C_F0647_v1.md#pivots) use a single orientation at a time, and the [unconstrained cutoff](Yin_C_F0639_v1.md#statement) and [determinant argument](Yin_C_F0668_v1.md#conclusion) do not require separation once the unrestricted insertions are estimated.

Polarize as in [the single derivative calculation](Yin_C_F0664_v1.md#derivative).
For a multilinear part of degree \(s_0'\ge1\) in the pairings, take its \(2s_0'\) independent Gaussian probe groups of entry variance \(1/n\), with all prescribed identifications.
For occurrence \(j\) write \(N_j:=b_j G f_j\) for a pairing on the physical system, using the indicated insertions of the two probes, and \(p_j\) for the partial derivative in that pairing.
At the base put \(x_{j,l}:=\pi_l G f_j,\ y_{j,l}:=b_j G I_l\).
The scalar observations with primary site \(h\) and leaf \(l\) are
\[
   Y_{h,l}:=
       \begin{cases}
        \displaystyle\sum_j p_j
           \big(\sigma y_{j,h} A K_-^{\mathsf T} A x_{j,l}
                    +\sigma y_{j,l} A K_+ A x_{j,h}\big),
                                                &\text{option 1},\\
        \displaystyle\sum_j p_j
                     (y_{j,h} A C_a)\, D_a A x_{j,l},
                                                &\text{options 2 and 3}.
       \end{cases}                                                     \tag{Y}
\]
They use just the base sample.
Use only the second sites and the single derivative of the cited calculation.
Choose \(b\) so (5) has \(c_*>0\) after all the common equations and deletions there and the \(2d^2\) extra rows.
Those common equation and deletion counts are independent of \(b\).
Choose \(h_2\) equal to the full width of the corresponding site row in [the site selection](Yin_C_F0664_v1.md#selection), padded to at least one.
The polynomial degrees in all primary axes after multiplying by \(\Delta^{s_0'}\) are at most \(2d h_2 s_0'\), since the combined increment on these stars has rank at most \(2d h_2\).
Take the initial width per site \(bL_1\) for the [simultaneous grouping](Yin_C_F0624_v1.md#selection) with this degree and all \(h_2\) sites, where \(L_1\) is a sufficiently large fixed integer.

<a id="cuts"></a>
### The two cuts and the conditional alphabets

Use [the candidate representation for this one color](Yin_C_F0441_v1.md#sampling) and the [two disjoint cuts and exposure](Yin_C_F0633_v1.md#primary) for the primary and secondary marks.
Intersect four fixed nearly equal intervals with the available sites and use the first two for primary centers and leaves, the other two for secondary centers and leaves.
Use only eligible edges, where the difference between the two candidates has modulus between \(1/(3n)\) and \(2n^2\).
Write \(b_n/n\) for the probability of such a mark, with \(b_n\rightarrow\infty\) sufficiently slowly and \(b_n\le\log A_n\).
In the candidate construction one may decrease the mark probability to meet this bound, using the corresponding residual law.
This choice is separate from the mixture selectors in the proof of (7).
Keep a center only with at least \(n/20\) eligible neighbors.
Use the [degree and eligibility tests](Yin_C_F0647_v1.md#cubes) so each cut has at least \(n/5\) centers of marked degree in \([b_n/50,2b_n]\).
On the size test of fewer than \(n/100\) unavailable sites the failure costs \(o(A_n^{-B_*})\).
Indeed a shortfall of eligible neighbors at \(n/100\) centers contradicts [the uniform cut bound](Yin_C_F0441_v1.md#statement) for large \(n\).
At a retained center the binomial tail for the degree is at most \(e^{-c b_n}\), and distinct centers use disjoint edges on their cut.
Failure of the degree condition on \(n/100\) such rows costs at most \(2^n e^{-c n b_n/100}\).
The availability size test itself needs only eventual almost sure validity and is included in goodness.
For each fixed \(\eta_1>0\) used as a sufficiently small leaf fraction below, also require no more than \(\theta_1 n b_n\) secondary marks on any set of at most \(\eta_1 n\) leaves, for a given fixed \(\theta_1>0\) specified before \(\eta_1\).
This costs \(O(e^{-c n b_n})\) for \(\eta_1\) small enough, by [the exponential moment bound for marks](Yin_C_F0635_v1.md#count).

On the secondary cut draw the alphabets of (4) by the following rule.
For each row with degree in this range take a uniform set \(\mathcal P_i\) of \(A_n\) eligible neighbors containing its marked neighbors.
Here \(A_n\le n/30\) for large \(n\), so there are enough eligible neighbors.
Use independent orderings of the unmarked eligible neighbors to fill out each list and use the empty list on the other rows.
The availability rule precedes the fresh probe choices and uses only the [exterior data](Yin_C_F0631_v1.md#gaussian).
Uniform ordering can be realized from independent auxiliary random variables.
Hence this is among the alphabet rules permitted above.
All possible changes used on each secondary row will stay inside this alphabet.

In the underlying measure before imposing any success event, expose the candidate values and the fixed data outside the cuts, leaving independent marks.
This uses [the order of exposure for ordinary sites](Yin_C_F0504_v1.md#application), first exposing the diagonals and edges meeting the reserved interval, then the edges meeting the omissions and the supplementary Gaussian lists.
One can now expose the fresh probes as well for taking sections.
Only the separate visibility tests on the site rows use these probes as additional masked Gaussian columns, as in [the proof of (10)](Yin_C_F0647_v1.md#pivots) and [the signed proof of (11)](Yin_C_F0655_v1.md#second).
The availability sets, alphabets and menus for later recovery use none of these additional probe columns.
On the secondary cut also expose the degrees and alphabets and freeze the rows outside the required range.
Conditionally the marks on each remaining secondary row are a uniform subset of the prescribed degree in the alphabet, independently of the other rows and the primary product.
Indeed for each fixed marked subset of the given degree the number of containing alphabets is the same, and the conditional drawing was uniform among them.
The whole alphabet is retained unchanged at every alternative, even when it would have been produced by a different auxiliary ordering.
No test on these conditional configurations uses the ordering by which the alphabet was filled.
Only membership and these finite conditional probabilities will matter.
The internal mixture selectors in the proof of (7) are never exposed here.

<a id="disk"></a>
### The disk estimate and the primary cube

For each fixed area and dimension tolerance work at a fixed \(\gamma>0\) and on a fixed bounded part of the level charts.
The widths and packet counts specified here and [below](#packets) depend only on the fixed data and \(B_*\).
Take the leaf fraction \(\eta_1\) for the resulting \(k_2\) and make the finite level exclusions for the site and scalar recovery tests at their fixed fractions before choosing the chart cover.
The choice of \(\epsilon_2,\chi\) in [the submean comparison](#prediction) uses that cover and precedes the small grid radius.
Use a grid of bounded overlap and sufficiently small **fixed** radius \(R_0>0\) with the eightfold dilates inside the regular charts.
In the height and minor tests take \(w:=\chi g\) with \(\chi>0\) fixed sufficiently small after the tolerances.
First work off neighborhoods of the finite exclusions, with total removed area arbitrarily small.
The [choice of \(R_0\)](#limit) will be after these decisions.

Fix a test point \(z_*\) in such a disk \(D_0\).
For the polarized part let \(\sigma_p\) be the largest of a deterministic positive floor and the moduli of all coefficients in the probe variables, and put
\[
       H_0:=\log\sup_{8D_0}|\Delta|^{s_0'},\qquad
       H_1:=\log\sup_{8D_0}\big(|\Delta|^{s_0'}\sigma_p\big),\qquad
       t:=H_1-H_0 .
\]
The two heights are logarithms of maxima of holomorphic lists in modulus after clearing the inverse denominators, of expression degree \(O(n)\).
Use [the goodness tests at \(z_*\)](Yin_C_F0664_v1.md#selection) with \(w\) for the height and minor deficits.
Thus include the simultaneous ordinary and Gaussian tests, rank and transversality, the availability size test, and the relative visibility of the projected rows on the ordinary rows.
For each member satisfying these tests, a fixed positive fraction of the ordered distinct \(h_2\)-tuples from a pool of at least \(n/5\) available primary centers give the projected row representations off relative area \(O(\chi)\) on \(D_0\), with sum of absolute coefficients at most \(e^{g/40}\).
Indeed in the separate cases the [successive span calculation](Yin_C_F0647_v1.md#sampling) uses just the rows \((y_{j,h} A C_a)_j\) augmented by the [coordinate rows (28)](Yin_C_F0648_v1.md#volume).
At each step a positive fraction of choices have distance at least \(e^{-C(\log n)^3}\) in the isometry normalization.
For option 1 use [the combined rows and projected coordinates (10)](Yin_C_F0655_v1.md#second), allowing the original small fraction of deficient nonzero minors per order.
The [choice of rows by volume](Yin_C_F0643_v1.md#sites) still leaves a fixed positive fraction and (11) in the combined calculation gives the projected rows by factoring their functionals through the selected rows.
The losses for transferring minors across the disk in both cases are \(O(w/g)\) by the same submean estimates.

For the disk goal require these representations with one fixed choice of primary sites and, for each chosen \(h\), a fixed pair \((J',V')\) from [the discrete family below](#prediction), with \(J'\subseteq O_1\) of size at least \(\eta_1 n\), \(V'\subseteq\mathbb C^{J'}\), \(\dim V'\le n A_n^{-1/3}\), such that
\[
      \operatorname{dist}\big((Y_{h,l})_{l\in J'},V'\big)
                         \le e^{t+20g},\qquad e^t\le e^{2g}\sigma_p .
\]
As in [the earlier disk goal (11)](Yin_C_F0664_v1.md#positive) allow a prescribed positive relative area loss, common over the selected sites.
The actual goal is still independent of \(z_*\).
We claim the probability that the disk goal fails, the point passes the goodness tests and the simultaneous prescription estimates hold is at most \(A_n^{-B_*}\) eventually.
For a measurable simultaneous prescription test use the product area bound in [the area argument](#area) below the fixed tolerance there, for each required primary list width.
This tests the actual data without conditioning on a subsequent choice of primary axes.
Include it in the event whose sections will be taken.
The only dimension label needed for the smaller inverse is the denominator nullity \(k\).

If the probability bound fails, use the degree and leaf tests above and take one residue of \(k\) modulo an integer greater than \(2q(h_2+1)\), where \(q\) is the order of the denominator.
By the [rank bound for differences of stars](Yin_C_F0630_v1.md#dimensions) this gives equal nullities for any two retained members differing on at most \(h_2+1\) stars.
One exposure leaves probability at least a fixed positive multiple of \(A_n^{-B_*}\) on the product of the two cuts.
Each retained member has a fixed positive fraction of successful primary tuples by the site selection.
By averaging fix one such tuple, retaining probability at least \(A_n^{-B_0}\) with \(B_0:=B_*+2\) for large \(n\).

Use the fixed-site version of [the cube argument](Yin_C_F0442_v1.md#box).
To see this, order the marked neighbors uniformly at each chosen center.
Fix the degrees and all but the first \(bL_1 k_1\) ordered marks there by averaging before the event, where \(k_1\) is fixed sufficiently large below.
The required degree ranges already hold on the event.
On the free positions each row gives a uniform injection from an alphabet of size at least \(n/20-O(\log n)\), independently of the remaining rows.
Partition these alphabets uniformly into \(bL_1\) parts of nearly equal size and condition each consecutive group of \(k_1\) positions to lie in its prescribed part.
The chance of this requirement given any such injection is constant, so a fixed partition retains the probability lower bound.
The \(m':=h_2 b L_1\) groups are now independent uniform subsets, one from each part.
Each subset space has size at least \(A_n^{k_1/2}\) eventually.
The box inequality with Jensen on the other rows gives joint corner probability at least \(A_n^{-B_0 2^{m'}}\) when drawing two subsets per part.
Take \(k_1>2(B_0 2^{m'}+2)\) to discard coincident choices.
Thus one fixed primary cube has all its corners in the event with exterior probability at least \(A_n^{-B_0 2^{m'}-1}\).

Use the simultaneous grouping at \(z_*\) for the determinant and the list with the probe coefficients and the floor term, as in [the height argument](Yin_C_F0664_v1.md#positive).
The bounded polynomial degree specified above makes \(L_1\) independent of \(k_1\).
A finite pigeonhole for the grouping and base, followed by fixing the other marks outside the secondary cut, leaves an event \(\mathcal F\) on that cut with probability at least \(A_n^{-B_1}\), \(B_1:=B_0 2^{m'}+2\).
The disjoint changes within each list have bounded support and polynomial least stretch.
On each grouped cube form \(F\) as the determinant ratio to the base and \(N'\) as the pairing list with the varying inverse.
The [two bounds on the grouped corners in (7)](Yin_C_F0664_v1.md#derivative) are
\[
           |F^{s_0'}|\le e^{2g},\qquad
                      |F^{s_0'}p(N')|\le e^{t+2g}.
\]
They hold together with \(e^t\le e^{2g}\sigma_p\) and the site row representations, off relative area \(O(\chi)\) for each retained member.
Indeed each comparison at \(z_*\) loses at most \(O(w)\) in logarithms, and submean on a disk centered there inside the eightfold dilate gives a loss at most any specified small constant times \(g\) outside relative area \(O(w/g)\).
The earlier site costs \(O((\log n)^3)\) in logarithms are \(o(w)\).
All these use only the estimates on actual members before taking the sections.

<a id="packets"></a>
### Retaining a positive fraction of packets

Use the [word argument for ordered grids](Yin_C_F0497_v1.md#fiber) with exponent \(B_1+4\), pool exponent \(1/2\), one part of one packet, constant scores and the binary labels below.
Let \(k_2\) be its fixed packet length and use \(k_0:=2k_2\) for (4) and (5).
This finishes the order of the width and support choices.
Choose \(r\) for the area bound after this choice of \(k_0\).
The number of levels \(r\) only enters the proof that a member admits the prescriptions.
It does not alter the width of the primary list or the packet counts.
The sample size constant in (7) uses only \(\delta_*\) and the fixed dimensions at this \(r\), since the counts in (6) use only \(\delta_*\).
The list of polynomial tests for the final determinant depends only on the realization.
The maximum of the required constants over this list, both endpoint orders and all relevant sign patterns therefore gives \(a_*\) independently of \(\gamma\), the grids and all area and dimension tolerances.

Give a member a positive label at \(i\) if its [site prescriptions (5) or (6)](Yin_C_F0664_v1.md#axes) together with (4) there are possible for **each** proposed change of support at most \(k_0\) in \(\mathcal P_i\), off relative area at most \(\epsilon_2\) for that change.
For each change require the same set of levels to work for the \(h_2\) primary lists and all permitted deletions, with directions of norm at most \(e^{g/100}\).
The common equations are those at this member before choosing the secondary site or the change.
Each proposed change uses on its edges the signed candidate differences.
The finite menu consists of these weights with the two signs and the prescribed channel maps.
Apply the area estimate with \(\epsilon_0<\epsilon_2/h_2\) and site tolerance below \(1/(100h_2)\), since the desired matrices are bounded on the regular compact set.
Taking the union over the lists leaves fewer than \(n/100\) negative centers for every member in \(\mathcal F\).
Singular levels have zero area.
There is no assertion that the simultaneous estimates hold conditionally after the section.

On each of the secondary rows in use, order its marked positions independently and uniformly and take consecutive complete packets of length \(k_2\).
A packet at a base in \(\mathcal F\) is admissible if it has the [two-replacement law](Yin_C_F0497_v1.md#base), preserving membership and the label at its center, with fixed pattern and bound (2) there using \(A_n\) for the alphabet size.
Thus the first replacement keeps one distinguished original leaf and the second removes it.
Their common fixed positions cancel.
The remaining new symbols are distinct and outside the original row, with the probability of prescribed values on any \(j\) of their recorded positions at most
\[
                             C A_n^{-(1-4\gamma_1)j}
\]
for a fixed \(0<\gamma_1<1/80\).

For each fixed packet the probability of membership and nonadmissibility is at most \(A_n^{-B_1-3}\) for large \(n\).
Indeed condition on all the other rows and on the ordered marks outside this packet.
Its law is a uniform injection into at least \(A_n-2b_n\) remaining symbols.
If the asserted bound fails, there are at least \(c A_n^{k_2-B_1-3}\) offending words with one common label.
The [random partition proof](Yin_C_F0497_v1.md#base) with \(A_n\) in place of its \(n\) gives disjoint alphabets retaining a constant fraction of these words.
Their count exceeds the required lower bound \(A_n^{k_2-2(B_1+4)-10}\).
The word argument on those words produces an admissible base among them, a contradiction.
This uses no information about how often these symbols occur at other centers.

Each member of \(\mathcal F\) has at least \(n/6\) positive centers of the required degrees, each with at least \(b_n/(100k_2)\) complete packets.
The total packet count is at most \(2n b_n\).
Sum the last probability bound over packets and divide by \(\mathbb P(\mathcal F)\ge A_n^{-B_1}\).
There is a base in \(\mathcal F\) with at least \(n b_n/(1200 k_2)\) admissible positive packets.
The choice here uses an average over packets, so it remains valid when \(A_n\) increases very slowly.

Use the [second moment argument for a common pool](Yin_C_F0497_v1.md#pool), including each leaf with probability \(A_n^{-1/2}\).
For one packet with \(f'\) recorded entries, the mass of its records in the pool has expectation \(A_n^{-f'/2}\).
The variance divided by the squared expectation is at most
\[
               C'\sum_{j=1}^{f'} A_n^{-(1-4\gamma_1)j} A_n^{j/2}
                                       =o(1)
\]
by the coordinate probability bound.
By expectation and Markov one pool \(U\) of size at most \(n A_n^{-1/3}\) therefore succeeds for at least half the counted packets.
Choose a record in that pool for each.
There are at least \(n b_n/(2400 k_2)\) distinct distinguished marked pairs, since the base packets within each row are disjoint.
Use \(\theta_1:=1/(5000 k_2)\) in the leaf test above.
It follows that there are at least \(\eta_1 n\) distinct distinguished leaves, for some \(\eta_1>0\) depending only on \(k_2\).
Choose one pair for each such leaf.
The two alternatives in that pair preserve the positive label and the whole primary list.
They have the same nullity as the base by the residue test.
Thus at either alternative the true change from the base satisfies the two extra rows and the site prescriptions for all \(h_2\) primary sites, with the allowed loss of area.

<a id="prediction"></a>
### One fixed observation space on a disk

Use [the single derivative estimate (8) and the resulting scalar rows (9) and (10)](Yin_C_F0664_v1.md#derivative) on the base \(s\), once per alternative \(t'\).
For clarity, write \(d_{il}\) for the actual secondary edge increments from \(s\) to \(t'\) and
\[
      G_{t'}^{-1}-G_s^{-1}=I_i u+v_0\pi_i,\qquad
      u:=\sum_l d_{il}A\pi_l,\qquad
      v_0:=\sum_l\bar d_{il} I_l A.
\]
The secondary increment still has rank at most \(2d\).
In the small matrices for the determinant and cofactors at \(h\), the difference from their values at \(t'\) therefore uses a bounded number of linear forms by this factorization.
Use [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) with the square-free quadratics from \(t'\) and these forms, as in the cited proof of (8).
The excluded forms depend only on those quadratics.
The common equations impose their vanishing and that of the linear terms at \(t'\), including the diagonal reduction terms, so the differentiated entries agree with the true derivatives.
Among the conditions of that Boolean estimate only the bounded coordinate deletions may also use the secondary increment.
Consequently for a prescribed direction \(y\) on the retained axes at \(h\),
\[
   \left|\sum_j p_j b_j G_s
                \big(I_h\alpha(y)+\beta(y)\pi_h\big)G_s f_j\right|
              \le C\|y\|\big(e^{t+2g}+|p(N)|e^{2g}\big).
\]
On the passing points \(\|y\|\le e^{g/100}\), and \(|p(N)|\le e^{t+2g}\) by the base corner.
By (4) both \(u G_{t'}\beta(y)\) and \(\alpha(y)G_{t'} v_0\) vanish.
The other common terms \(\alpha(y) G_{t'} f_j,\ b_j G_{t'}\beta(y)\) vanish too.
Thus the two orders of the resolvent identity give
\[
   \alpha(y)G_s f_j=\alpha(y)G_{t'} I_i uG_s f_j,\qquad
   b_j G_s\beta(y)=b_j G_s v_0\pi_i G_{t'}\beta(y).
\]
Substituting the targets of the identity drives gives precisely the sum in (Y) with weights \(d_{il}\), using \(\bar d_{il}=\sigma d_{il}\) in option 1.
This proves \(\left|\sum_l d_{il}Y_{h,l}\right|\le e^{t+6g}\) on the passing points.
Subtract the two scalar sums and divide by the nonzero distinguished edge weight of modulus at least \(1/(3n)\).
All the remaining coefficients use the common pool, so for each chosen leaf \(l\) and each \(h\) we have
\[
                \left|Y_{h,l}-\sum_{u\in U}c_{lu}Y_{h,u}\right|
                                                   \le e^{t+9g}        \tag{14}
\]
off relative area \(2\epsilon_2+O(\chi)\) in \(D_0\).
The exceptions can be different for different leaves.
The \(c_{lu}\) use just the fixed candidate differences at the chosen center divided by the distinguished difference, with signs.
They are independent of the level.
For the set \(J'\) of chosen leaves take \(V'\) to be the span of the columns \((c_{lu})_{l\in J'}\) for \(u\in U\).

We need only one such pair on the disk.
Write \(\Delta\) for the determinant at the base, \(s_0'\) for the degree in the pairings, and \(m_\Delta:=\log\sup_{8D_0}|\Delta|\).
Multiply (14) by \(\Delta^{s_0'+1}\), obtaining a scalar polynomial expression \(F\) of degree \(O(n)\) in the chart generators, by [the degree after differentiation](Yin_C_F0664_v1.md#derivative).
Thus \(\log|F|\le a:=t+9g+(s_0'+1)m_\Delta\) off relative area at most \(\epsilon_3:=2\epsilon_2+C\chi<1/2\).
If \(F\) is nonzero, [the arbitrary subdisk deficit](Yin_C_F0492_v1.md#deficit) gives
\[
                 \sup_{D_0}\log|F|\le a+C' n ,
\]
by integrating the deficit on the passing set.
The constant is uniform in the coefficients and pairs.
It is independent of \(R_0\) by that subdisk estimate.
At each point of the concentric disk of radius \((1-\epsilon_4)R_0\), apply submean on radius \(\epsilon_4 R_0\).
The resulting bound is \(a+C'n\epsilon_3/\epsilon_4^2\).
Take \(\epsilon_4\) small in terms of the disk tolerance and choose \(\epsilon_2,\chi\) sufficiently small afterward, making this extra term at most \(g\).
For \(F\) identically zero the same upper bound holds.
On the common height test at the base \(m_\Delta-\log|\Delta|\le g/s_0'\) by the earlier submean comparison.
Thus (14) holds with bound \(e^{t+12g}\) on the retained points simultaneously for all selected leaves.
The Euclidean norm loss there is at most \(\sqrt n\), giving the disk goal with \(e^{t+20g}\).
All lost areas fit the tolerance by the choices just made.

To count the possible pairs before drawing probes, use the actual candidate values, alphabets and marks at the base.
There are at most \(2n b_n\) possible distinguished pairs on secondary rows in use.
Choosing at most \(n\) of them costs \(\exp(O(n\log A_n))\) by the binomial bound.
At each chosen pair the support of the remaining coefficients uses at most \(2k_2\) indices in its own alphabet, with bounded sign choices per index.
Including the pool and all site sets, this still gives at most
\[
                             \exp(C n\log A_n)                         \tag{15}
\]
possible individual pairs \((J',V')\).
All such menus are finite at each size and independent of the fresh probe variables.
We can include every choice just specified without retaining any success tests.
Their availability in the disk goal contradicts failure on the base, proving the asserted \(A_n^{-B_*}\) bound.

<a id="limit"></a>
### Almost sure passage to the conclusion

Use
\[
             k_n:=\lceil(\log A_n)^4\rceil,\qquad
                       l_n:=\lceil(\log A_n)^2\rceil
\]
for the number of Gaussian tuples in the polynomial comparison and the singular index in the filter estimate.
The dimension bound from [the original counts](Yin_C_F0664_v1.md#transfer) need not be sublinear for the new prediction spaces if \(A_n\) grows very slowly.
We will use
\[
      \sum_n k_n A_n^{-B_*}<\infty,\qquad
        k_n A_n^{-1/6}\longrightarrow0,\qquad
         \frac{k_n}{l_n}\longrightarrow\infty,\qquad
         \frac{g l_n}{n\log A_n}\longrightarrow\infty .
\]
The first follows from \(k_n=O(A_n^2)\).
The last uses \(g=\gamma n\) with \(\gamma>0\) fixed.
No monotonicity of \(A_n\) is used.

For each fixed stage use a finite cover by larger regular chart disks independent of \(n\), with the smaller grid disks and their eightfold dilates inside the regular charts.
For the two list heights and the minor tests [the oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) on this cover gives \(O(n\sqrt{R_0}/w)\) area per tuple after summing over the grid.
Indeed at any point in a disk, its eightfold dilate lies within distance \(9R_0\) of that point.
Apply the estimate on the larger fixed chart disks, then Markov and bounded overlap, as in [the separated](Yin_C_F0647_v1.md#disk) and [signed selections](Yin_C_F0655_v1.md#selection).
In the signed test requiring a fixed small fraction of deficient minors, average the deficits over the indices of each order before using Markov.
The constants can depend on the previously fixed tolerances.
Now \(n\sqrt{R_0}/w=\sqrt{R_0}/(\chi\gamma)\), so choose the fixed radius to make this cost arbitrarily small.
There is no factor \(k_n\) in the cost for the **average** over tuples.
The other simultaneous input tests hold eventually almost surely or have summable area exceptions as there, since \(k_n\le \lceil(\log n)^{22}\rceil\).

Integrate the \(A_n^{-B_*}\) estimate on the event of goodness and simultaneous prescription, summing over the disks, tuples and the finite list of tests.
The resulting expected areas are summable by the first displayed sum.
Their actual total tends to zero almost surely.
The product area test for simultaneous prescription holds eventually almost surely on every fixed disk by [the area argument](#area), uniformly for the choices of common conditions from all these tuples.
Consequently the total failed disk area averaged over tuples has arbitrarily small limsup, since a failed disk contributes either to the integrated failure with goodness or to the integrated goodness loss.
On passing disks the relative loss is a fixed arbitrarily small tolerance per tuple.
Assign each covered point to its first covering disk and average these losses over the tuples.
Except on at most twice the average loss, at least half the tuples then pass at the point.
All choices in this argument concern the original samples.
No probability estimate conditional on the successful subsets or the chosen spaces is used.

<a id="filters"></a>
### Transferring the observation when the prediction space has dimension \(o(n)\)

Apply [the probe transfer](Yin_C_F0664_v1.md#transfer) with the raw projections \(P_X=P_Y=I\) there.
At each fixed level use the scalar observation operator \(L_\Theta\) and the desired coordinate operator \(Y_\Theta\) of [the unrestricted transfer](Yin_C_F0648_v1.md#weights), with the weights of [the polynomial variation](Yin_C_F0648_v1.md#polarization), or [the combined operators (12)](Yin_C_F0655_v1.md#transfer) in option 1.
Thus \(L_\Theta\) is the linear map on the input probe groups obtained by fixing all the weights of the leaf columns in (Y), and \(Y_\Theta\) uses the corresponding recovered coordinates with those same weights.
Allow the weights to be arbitrary before specializing to the actual ones in (Y) divided by \(\sigma_p\).
In particular the operators form a fixed linear family before drawing probes, even if the eventual weights depend on those probes.
For each possible pair write \(L_{\Theta,J',V'}:=\pi_{(V')^\perp}\pi_{J'}L_\Theta\).
On a passing tuple \(\omega\) the disk bound gives \(\|L_{\Theta,J',V'}\omega\|\le e^{22g}\) for these actual normalized weights, by \(e^t\le e^{2g}\sigma_p\).
For the [uniform filter bound](Yin_C_F0639_v1.md#transfer) use threshold \(e^{40g}\), obtaining \(s_{l_n}^\downarrow(L_{\Theta,J',V'})\le e^{40g}\) on this test except at the indicated small probability.
Use mesh \(e^{-g}\) in that proof, which dominates the polynomial degree costs in the sign count.
The number of free scalar weights is bounded, so the probability for a singular bound failure is at most \(\exp((C-l_n/2)g)\) per tuple and individual pair.
This beats (15), since \(g l_n/(n\log A_n)\rightarrow\infty\).
In particular the remaining failures at a level have probability \(O(n^{-20})\).

For [the sparse input and output estimates](Yin_C_F0647_v1.md#forcing) and [their paired versions](Yin_C_F0655_v1.md#transfer) we give the dimension changes.
Delay the steps of the [ordinary schedule](Yin_C_F0502_v1.md#ordinary) so its endpoint \(m_n\) is at least \(n A_n^{-1/6}\) eventually, in addition to the earlier requirements.
This is possible since the endpoint at each step is a fixed fraction and \(A_n\rightarrow\infty\).
Intersect the small singular subspace from the filter with the kernel of the component in \(V'\) of the restricted observation.
This gives a subspace of codimension at most \(H_n':=l_n+\dim V'\) on which \(\|\pi_{J'}L_\Theta f\|\le e^{40g}\|f\|\).
The sparse forcing on this subspace uses at most
\[
                     H_n'+1=l_n+\dim V'+1=o(m_n)
\]
sites in the unreserved set.
They fit the same two ranges of the recurrence.
Indeed these sites miss the reserved interval and in the second range they can be added to the exceptional sites in the output.
The estimate of the last quotient on such inputs costs at most \(e^{41g}\).
Select \(H_n'+1\) sites with projection off the omitted ranges bounded below by the coordinate minor estimate there, using the \(n-o(n)\) unit singular values on \(O_1\).
In the choice by Cauchy–Binet the reciprocal least stretch cost is bounded by \(\binom n{H_n'+1}^{1/2}=e^{o(n)}\), since \(H_n'=o(n)\).
Indeed its logarithm is at most \((H_n'+1)\log(en/(H_n'+1))/2\).
Use this binomial bound in place of its coarser power of \(n\) in the paired argument.
In each input coordinate the chosen sites support a unit vector in the subspace above.
Applying the equations for such a vector and projecting off the omitted ranges bounds the corresponding column of the sitewise forcing map by \(e^{42g}\).
The remaining recovery and polynomial costs there have logarithms \(O((\log n)^2)\).
Thus, on the singular bound, the reconstruction yields
\[
        \|\pi_{E(J',V')^\perp}Y_\Theta f\|
             \le e^{60g}\big(\|f\|+\|L_{\Theta,J',V'}f\|\big)
\]
for every input \(f\), using the repeated physical projection, with \(E(J',V')\) as follows.

In [the recovery of the fixed rows](Yin_C_F0622_v1.md#reconstruct) stop [the iteration for additional exceptions](Yin_C_F0495_v1.md#iteration) once at most \(n A_n^{-1/6}\) sites besides the common set are left.
Include those remaining sites as additional coordinates in the individual space.
The initial additional dimension is \(O(\dim V')\).
The common part in [the fixed-row construction](Yin_C_F0622_v1.md#statement) is independent of \(J',V'\), level and sheet for the given system and observation fraction.
Use it just once for that system, choosing the common dimension allowance small enough for the fixed number of row systems, channel factors and conjugate spaces.
Choose a sufficiently large fixed reduction factor \(a\) so the dimension factor \(C_0\) in that iteration has \(\log_a C_0\le1\).
There are at most \(1+\log_a(A_n^{1/6})\) steps, since each step reduces the remaining set size by at least the factor \(a\).
Consequently the individual dimension beyond the common arbitrarily small fraction is
\[
                O\big(A_n^{1/6}\dim V'+n A_n^{-1/6}\big)
                                            =O(n A_n^{-1/6}) .
\]
The finitely many reverse substitutions of the fixed rows have only fixed dimension factors.
As in the original reconstruction all individual spaces for each possible pair are chosen before the fresh tuples.
The number of disks is bounded independently of \(n\) at each fixed stage, with a bounded number of selected pairs per disk and tuple.
The total dimension after the common part is therefore \(O(k_n n A_n^{-1/6})=o(n)\).
All projections here can be taken common across the retained levels.

Use [the two simultaneous coefficient estimates](Yin_C_F0648_v1.md#interpolation) and [their paired versions](Yin_C_F0655_v1.md#interpolation) at exponent \(g\).
The first coefficient space has bounded dimension and the second has dimension \(O(l_n)\).
All possible intermediate choices of leading spaces for these tests use only a bounded number of individual pairs, hence still satisfy (15) with an enlarged constant.
The mesh cost in logarithms is \(O(l_n g)\), and a fixed unit row on any subset of at least \(k_n/2\) tests fails with probability at most \(e^{-c k_n g}\) by the square-free Gaussian bound there.
This absorbs the meshes, (15) and the \(2^{k_n}\) subsets, giving \(O(n^{-20})\) failure at a level as before.
Integration gives summable exceptional areas for these tests and the filter estimate.
The same recovery costs \(e^{2g}\) thus hold for the two coefficient representations.
The first recovers the monomial coefficients after choosing the maximum-volume list of row weights among the passing tuples.
The second controls the polynomial projected to the leading output spaces for those coefficients.
Adding back the complementary output bounds and projecting off the common sum yields the derivative for the whole multilinear part as in [the polynomial transfer](Yin_C_F0648_v1.md#polarization) and [the paired transfer](Yin_C_F0655_v1.md#interpolation).
In particular the weights miss the variable supplied by the corresponding leaf column in each occurrence, including the two possible roles in the signed case.
Use [endpoint reversal](Yin_C_F0648_v1.md#dual) in the separate cases and partner exchange in the paired case.
The hypotheses on designated positions are preserved under transposition by conjugating the entry directions, and the same separation bound applies after conjugating the site phases.

<a id="determinants"></a>
### The fixed determinant tests and almost sure limit

The foregoing bounds give (D) with \(\max(\tau_n,\|p\|_X)\) on the right in place of \(\|p\|_X\), for the deterministic positive floor \(\tau_n\).
The powers \(200g,300g\) in [the transfer for these polynomial tests](Yin_C_F0664_v1.md#transfer) leave the indicated slack for fixed factors and polynomially many coordinates.
All estimates are uniform in the floor.
For each fixed size and stage take the finite list of all possible sums of the recovery spaces with their permitted counts, before making choices based on the floor.
The intermediate leading spaces need not be included in this list.
For each such sum \(E\) let \(L_E\) be the supremum on the left in (D) for the retained complement, omitting singular levels.
By [the finite-menu argument](Yin_C_F0648_v1.md#polynomials) take \(\tau_n\) so small that the expected area on the fixed bounded region where
\[
              0<\|p\|_X\le \tau_n
            \quad\text{or}\quad 0<L_E\le e^{310g}\tau_n
                               \ \text{for some }E
\]
is at most \(n^{-3}\) over the finite list of tests.
Indeed the areas go to zero at each fixed \(n\) as the floor decreases by finiteness of the list and bounded convergence.
Their sum is almost surely finite with these choices.
This removes the floor, including when \(\|p\|_X=0\).

Use the [fixed rank cutoff](Yin_C_F0639_v1.md#statement) in the separate cases and [the two signed cutoffs](Yin_C_F0653_v1.md#cutoffs) in the combined case.
These are applied in their original form, including their own singular indices and probe counts.
The new counts \(k_n,l_n\) affect only the proof of (D).
Take the sum of the exclusions for (D), the cutoff spaces, all omitted and reserved axes and the site images of the two kernels and their conjugates.
In the separate cases include the conjugates of these exclusions as well, at most doubling the loss, so the endpoint tests with \(w^{\mathsf T}\) and \(w^*\) agree after conjugating \(w\).
In option 1 adjoin all conjugate spaces and, if necessary, one more real dimension, to give a common real isometry with even remaining site dimension.
The cutoff estimates persist under these further common compressions, and the right side of (D) is still computed on the initial balls.
The initial matrix now has the pairing of the completed inverse on this compression by [the three-group identity](Yin_C_F0655_v1.md#unprojected).

Take a countable sequence of positive \(\gamma\), area and dimension tolerances tending to zero, exhausting the bounded disks and all regular sheets.
At each stage use the same ordinary schedule for all its finite tests, with the early choices made for the full countable family by delaying the steps if necessary.
The additional finite exclusions for the fixed-row systems can be removed with arbitrarily small area at each stage.
The exclusions for individual tuples of shifted levels cost zero product area by [the earlier Fubini argument](#area).
Intersect the probability-one events of the stages and the original cutoff estimates.
On each such path choose increasing starting sizes for the stages so all bounds with the stated tolerances hold on their tails, with the eventual area and dimension bounds enlarged by the corresponding tolerance.
This yields (D) with factor \(e^{o(n)}\) and vanishing area and dimension losses along the entire sequence, using one common projection over levels at each size.

For options 2 and 3 use [the power trace calculation](Yin_C_F0650_v1.md#trace) and [the array application](Yin_C_F0650_v1.md#arrays).
The initial rank condition follows from the nullity estimate for \(X\) above.
For option 1 use [the determinant test for paired insertions](Yin_C_F0654_v1.md#statement) with [its nonvanishing calculation](Yin_C_F0654_v1.md#nonzero) and [the real compression argument](Yin_C_F0655_v1.md#conclusion).
The diagonal blocks have the required transpose constraints on the ordinary part, since the exceptional diagonals were omitted.
Both determinant estimates raise the derivative factor only to a fixed power, determined by the common fixed rank and the fixed channel data.
The normalized logarithm of the respective determinant maximum therefore tends to zero in area on bounded disks.
In the unrestricted case the [centered local bounds](Yin_C_F0506_v1.md#limit) then give local \(L^1\) convergence to zero as in the array application.
Indeed convergence in area bounds the means by tightness of the centered functions, and the centered exponential bounds give uniform integrability after adding those bounded means.
Apply [the common comparison](Yin_C_F0628_v1.md#statement) with the fixed cutoff in the separate cases, and [the constrained comparison](Yin_C_F0651_v1.md#statement) in the signed case.
This gives (2) on the auxiliary extension and hence on the original samples because the measures use only those samples.
The [centered kernel estimate](Yin_C_F0510_v1.md#centering) gives the finite-power conclusions, with the moments and the weak convergence of the means by bounded convergence.

<a id="scope"></a>
## Examples and remaining restriction

The condition holds on [the thirteen-letter isolated-site array](Yin_C_F0663_v1.md#dynamic), [its logarithmic endpoint](Yin_C_F0663_v1.md#threshold), [the sixteen-letter array with a large diagonal](Yin_C_F0663_v1.md#largediagonal) and [the small-radius example on exceptional edges](Yin_C_F0663_v1.md#smallradius).
Indeed, after ignoring the edges meeting the indicated \(o(n)\) sites, every active color has a continuous real or imaginary coordinate of density at most \(C\sqrt n\).
Use \(v_n=(\log n)^2\) in (1).
Their exact signs and free injectivity hold as verified there.
In particular the almost sure conclusion on the thirteen-letter example does not need the failed first matching equations.
The [one-direction derivative criterion](Yin_C_F0668_v1.md#statement) also gives the limit on these continuous examples.

There are also fully discrete sparse examples.
On the same thirteen-letter realization take zero diagonals, imaginary first color, real remaining colors and strict uppers zero except with probability \(p_n:=a_n'/n\), where \(a_n'\rightarrow\infty\) arbitrarily slowly and \(a_n'=o(\log n)\).
Fix \(0<\beta\le1\) and set \(M_n:=\lceil n^\beta\rceil\).
On activation use the indicated phase times \(\varepsilon V/\sqrt{n p_n\,\mathbb E V^2}\), with \(V\) uniform on \(\{1+l/M_n:1\le l\le M_n\}\) and \(\varepsilon\) an independent fair sign.
Use independent drawings and Hermitian reflection.
The entries are centered with strict upper variance \(1/n\) and maximum modulus \(O(1/\sqrt{a_n'})\), giving (L-off).
The conditional grid spacing exceeds \(2e^{-(\log n)^2}\) eventually, giving (1) at the chosen exponent.
The first matrix is singular in every odd size by alternation.
The conclusion applies despite the arbitrarily slow divergence of the expected degree.

<a id="discrete"></a>
### A discrete example with failure on the actual first directions

We can also enforce the [obstruction to the original first matching equations](Yin_C_F0663_v1.md#dynamic) while keeping this nonsummable exponent and the almost sure conclusion.
In the first color at the edges meeting site \(1\), use zero with probability \(1-n^{-5}\) and each of \(\pm\mathrm i n^2\) with probability \(n^{-5}/2\).
All these exceptional entries vanish eventually almost surely by summability over sites and sizes.
We use the growing alphabet only in the fourth color, which is active on the unique nonconstant type by [the calculation of the coefficients](Yin_C_F0663_v1.md#obstruction).
Thus the designated letter can have rank one on a strict type of order five, and it enters the denominator.
Let \(a_*\) be sufficiently large for option 1 with \(\delta_*=1/4\).
Take sizes so large that \(a_n'>2a_*\).

At each other position and color, including the fourth color, use its own deterministic positive numbers from the open intervals
\[
           e^{-2n}<t_0<e^{-n},\qquad 3<t_1<4,\qquad 4<t_2<5.
\]
Let \(L\) be the random index with the following weights \(\pi_l:=\mathbb P(L=l)\).

* On the remaining edges of the first color and on all edges of the second color incident to \(1\), use \(\pi_1=\pi_2=1/2\).
* On the fourth color take \(\pi_0=1-p_n,\ \pi_1=p_n-a_*/n\).
  Use the remaining mass \(a_*/n\) uniformly on \(M_n\) further indices \(l+2\), with parameters in
  \[
               1+\frac{l-3/4}{M_n}<t_{l+2}<1+\frac{l-1/4}{M_n},
                                  \qquad 1\le l\le M_n .
  \]
* On all other nonexceptional positions take \(\pi_0=1-p_n,\ \pi_1=p_n\).

In each case omitted weights are zero.
The strict upper value is the indicated phase times
\[
                            \frac{\varepsilon t_L}{\sqrt{n\sum_l\pi_l t_l^2}} .
\]
Use independent indices and signs as before.
All strict upper variances are \(1/n\).
Away from the \(O(n)\) exceptional positions the same maximum bound holds up to a fixed factor, while the exceptional positions contribute \(O(1/n)\) to the averaged Lindeberg condition.
Conditional on the indicated component of weight \(a_*/n\) the fourth color has grid spacing at least \(c/(M_n\sqrt{a_n'})\) with \(c>0\) absolute.
This proves (1) with \(v_n=(\log n)^2\) and the array hypotheses.
Only this component has a growing number of atoms.

At each sufficiently large odd size we can choose the parameters so that on every outcome with the exceptional entries zero,
\[
    \ker W_1=\mathbb C e_1,\qquad
    (X e_1)_i\ne0\quad(i\ne1),\qquad
    \operatorname{rank}
           [\,\ell^* B R^j\,]_{0\le j<n}=n,                          \tag{16}
\]
where \(X:=W_2\), \(\ell\) is the corresponding left kernel vector of \(Q\) from [the polynomial kernel formula](Yin_C_F0663_v1.md#obstruction), and the last matrix stacks rows.
The determinant of the complementary alternating matrix and the cleared row determinant in (16) are nonzero polynomials on the real parameter space of the nonexceptional entries.
For the first use disjoint pairs, and for the second use [the path witness](Yin_C_F0663_v1.md#dynamic) with isolated first site and invertible complement.
The denominator clearing uses the fixed right kernel of \(Q\) on this open rank set.
For each fixed pattern of indices and signs of positive probability, the entry map from the open parameter box is open.
Indeed each chosen positive amplitude divided by the common normalizer at that position is strictly increasing with strictly positive derivative in its own \(t_L\), since at least one other term has positive weight.
Each support uses at least two positive weights, and the parameters are separate from position to position.
Thus the preimages of the required nonvanishing sets are open dense, and there are only finitely many patterns at each size.
The middle nonvanishing in (16) holds automatically.
Choose any deterministic parameters in their intersection.

For each fixed pair of literal representations (16) gives the Gaussian nonzero test and therefore the same failure of first matching as in the cited proof, almost surely eventually at almost every level on the odd sizes.
Indeed restricting the sources to a level-independent subspace of codimension \(o(n)\) cannot kill the whole span in (16), and the subsequent differentiated kernel identity there is deterministic.
The [local site test](Yin_C_F0644_v1.md#statement) has at most one site on those sizes by the third coordinate of \(Q_*^*\pi_i\ell\), equal to \(-(X e_1)_i\) at every mark.

The [aggregate concentration condition](Yin_C_F0657_v1.md#partial) on the original tuple also fails at every mark.
Removing colors \(2,\ldots,13\) leaves only \(M_1\) on the middle diagonal block, and \(M_1\) kills the first coordinate vector.
In (2a) there the right side therefore has middle block killing that vector, by triangularity.
On the left the stable input ideal projects onto the full middle matrix algebra by strictness, noise and the [density argument](Yin_C_F0623_v1.md#active).
Since \(M_*\ne0\), some such product acts nontrivially on that vector.
The same comparison uses the plus middle block in the combined signs.
Thus colors \(2,\ldots,13\) give a deletion set in (2c) there.
At each \(h\ne1\) the aggregate is at most \(12 n p_n+O(\log n/n)=o(\log n)\) at any of the permitted radii, since both inactive signs at an ordinary sparse entry are inside the disk about zero.
Finally the support of every law has at most \(2M_n+4\) points.
Any real component with fixed offset and direction after conditioning remains supported on at most this many values, by positivity of the mixture and injectivity in the real coordinate.
Thus the [entry derivative criterion](Yin_C_F0668_v1.md#statement) cannot have summable \(q_n\), since \(q_n\ge1/(2M_n+4)\).
The conclusion (2) here still holds.

<a id="slow"></a>
### A subsequence with a slowly growing number of atoms

The same isolated kernel example tests the scales in the proof without any power lower bound on the alphabet size.
For \(r\ge3\) take odd integers \(n_r:=2^{2^r}+1\), and set
\[
        M_n:=
         \begin{cases}
            \lceil\sqrt r\log r\rceil,& n=n_r,\\
            n,&\text{otherwise}.
         \end{cases}
\]
Use this \(M_n\) in the fourth color construction, taking \(q_n:=1/M_n,\ \nu:=2\) and \(a_*\) sufficiently large for this exponent.
The preceding spacing calculation at \(v_n=(\log n)^2\) uses only \(M_n\le n\).
In particular (1) holds since the indicated conditional law has \(2M_n\) equiprobable atoms.
The sequence \(q_n^2\) is summable by comparison with \(\sum_{r\ge3}1/(r(\log r)^2)\) and \(\sum_n n^{-2}\).
The lower bound \(1/(2M_n+4)\) still precludes summability of the single-coordinate errors for every choice of mark.
All the polynomial nonvanishing choices in (16) apply to these finite supports unchanged.

Here \(A_{n_r}=M_{n_r}\) grows more slowly than every positive power of \(\log n_r\).
The coarse logarithmic bound \(n A_n^{-1/3}\log n\) for the selection of sparse input coordinates is then too large.
The binomial bound in [the transfer](#filters) instead costs \(O(n A_n^{-1/3}(1+\log A_n))=o(n)\) in logarithms.
Along these sizes the summed individual dimension is \(O(n (\log A_n)^4 A_n^{-1/6})=o(n)\), and the exceptional areas from the disk sections are summable because the sum of \(k_n A_n^{-B_*}\) is finite.
The same construction works for any more rapidly increasing sequence of odd \(n_r\), since none of these bounds uses its growth rate.

<a id="angles"></a>
### Testing the two separate-orientation options

Use two colors and the scalar output realization
\[
           M_z:=\begin{pmatrix}W_2-z&1\\ \mathrm i&W_1\end{pmatrix},
               \qquad R(W)=W_2-\mathrm i W_1^\dagger .
\]
The two noises are the two diagonal matrix units.
On a line with both coordinates nonzero they already span the plane, and on a coordinate line the drift supplies the missing coordinate.
A two-sided equivalence preserving both noise units uses inverse diagonal changes, so it leaves the first diagonal drift entry \(-z\) unchanged.
If the tuple were equivalent to constants, two different regular levels would be equivalent by such changes, which is impossible.
The all-positive signing gives a transpose equivalence by the changes \(\operatorname{diag}(\mathrm i,1)\) on the left and its inverse on the right.
The denominator at the free tuple is injective.

Take zero diagonals, real \(W_1\), and the exceptional edges at \(1\) of the preceding example with \(\pm n^2\) in place of \(\pm\mathrm i n^2\).
On its remaining edges use the preceding two-amplitude law with \(\pi_1=\pi_2=1/2\).
Choose the positive parameters so the complementary real symmetric matrix is invertible on every sign and index pattern, for every sufficiently large size.
Indeed its determinant is a nonzero polynomial in its independent edge entries, as witnessed by the matrix with ones off the diagonal and zeros on it.
The same open box argument as for (16) gives the choice.
Thus eventually almost surely \(\ker W_1=\mathbb C e_1\), irrespective of parity.

Use \(M_n\) as in the slowly growing example for the number of positive amplitudes below.
Designate the positions of \(W_2\) between two halves of the sites.
There are at least \(n^2/5\) such positions for large \(n\), and every site misses at least \(n/3\) other sites.
For each size use fresh independent scalar draws across the positions and colors.
Put \(V\) uniform on the \(M_n\) numbers \(1+l/M_n,\ 1\le l\le M_n\), and \(Z:=\varepsilon V/\sqrt{n\mathbb E V^2}\) with a fair independent sign.
In either case below take \(a_*\) sufficiently large for \(\delta_*=1/5,\ \nu=2\), and use \(q_n=1/M_n,\ v_n=(\log n)^2\).
The strict uppers of \(W_2\) are centered with variance \(1/n\) and are uniformly \(O(n^{-1/2})\).
Both choices therefore give (L-off), since only the \(O(n)\) exceptional positions of \(W_1\) require the earlier averaged estimate.

* For option 2 use the uniform law on \(\{1,-1,\mathrm i,-\mathrm i\}/\sqrt n\) except for replacing mass \(a_*/n\) on each designated position by the law of \(Z\).
  The normalized second moments \(n\mathbb E W_{2,il}^2\) have moduli at most \(a_*/n\).
  This gives the separation for every compatible signing, since \(W_2\) is active and each summand in the test is nonnegative.
  The grid gives (1) on the indicated component.
  No common gauge turns a support with both axes into one signed line.
  Moreover a line of nonreal direction contains at most one point of the real grid and at most two other support points at a designated position.
  Any law on such a line drawn from this support violates (1) for large \(n\).
  Thus the two-direction condition cannot be used there.
* For option 3 use the real law on \(\{1,-1\}/\sqrt n\) with equal weights, replacing mass \(2a_*/n\) on each designated position by equal parts of the laws of \(Z\) and \(\mathrm i Z\).
  The angle determinant has modulus one and the same grid bound gives (1) in either direction.
  Both axes occur, excluding exact signs after any common gauge.
  The all-positive signing fails the separation test since \(n\mathbb E W_{1,il}^2=1\) and \(n\mathbb E W_{2,il}^2=1+O(1/n)\), so constant site phases give a vanishing normalized sum.

In the first case \(W_1\) also has bounded support cardinalities and hence cannot provide two conditional directions satisfying (1).
In both cases the denominator can be singular along the entire tail and the summability test applies using only \(W_2\).

<a id="remaining"></a>
### Remaining restriction

For general (L-off) the activation component may have only two values at each position.
The product grid argument then has no growing per-coordinate alphabet at its first step.
For an alphabet of \(A_n\) candidate neighbors per row the log count for the assigned leaves can still be of order \(n\log A_n\), even though the support per row is fixed.
The present selection needs \(A_n\rightarrow\infty\) both for the packet estimates and for the prediction spaces to have dimension \(o(n)\).
With only bounded scalar grids the log saving for a fixed number of levels in (13) would be only \(O(n)\).
Also the passage from the disk bounds to an almost sure conclusion uses summability of a fixed power in (1).
The method does not give the almost sure result for the unrestricted laws or an obstruction on nonconstant targets.

## Current assessment

[Selected decision](#decision-several-levels-reviewed)

## Assessment history

### Decision several-levels-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:07 |
| status | open |
| reason | The proposed simultaneous change estimate counts the indices of leaves once over several levels. The rank correction, sampling and transfer to almost sure convergence require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse mixtures](#statement) | All three options, combinations of options 2 and 3, arbitrary coupling, means, centered potentials and deterministic subsequences. |
| argument | [Simultaneous prescriptions and their application](#targets) | The argument through the joint actions, local tests, corrected ranks, interpolation, ordered changes and transfer to the common determinant. |
| support | [Partial observations](#partial) | Joint scalar estimates on a positive fraction. |
| support | [Rank](#rank) | Repeated levels at the corrected points. |
| support | [Application](#ordered) | Ordered changes on an event of small probability. |
| support | [Transfer](#filters) | Probe recovery with a sublinear-dimensional error space. |
| support | [Examples](#scope) | Discrete and slow growth tests, distinctions between the hypotheses and remaining restriction. |
| support | [singular evaluations in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role in the singular denominator question. |
| dependency | [three-group system](Yin_C_F0664_v1.md#statement) | Three-group problem and scope of the probability comparison. |
| dependency | [ordered alternatives](Yin_C_F0497_v1.md#statement) | Ordered changes within a rare event. |
| dependency | [site prescriptions (5) or (6)](Yin_C_F0664_v1.md#axes) | The two prescribed responses and leaf equations. |
| support | [quadratic invariant](Yin_C_F0662_v1.md#returns) | Failure of simultaneous prescription on some auxiliary targets, for comparison. |
| support | [the two array hypotheses (L-off) and (D-trunc)](../tasks/Yin_T_F0013_v2.md#input-model) | Array normalization, independence and qualitative hypotheses. |
| dependency | [the common comparison](Yin_C_F0628_v1.md#statement) | Joint flag, multiplicities and final determinant criterion. |
| dependency | [exact signs](Yin_C_F0655_v1.md#statement) | Sign convention and negative diagonal exceptions in option 1. |
| dependency | [pairwise separation on the nonconstant types](Yin_C_F0647_v1.md#statement) | Deterministic separation test in option 2. |
| support | [the reverse exchange estimate](Yin_C_F0664_v1.md#exchange) | Average control on exchanges, for comparison. |
| support | [the one-direction derivative proof](Yin_C_F0673_v1.md#statement) | Earlier single-direction criterion, for comparison. |
| dependency | [three-group system with Gaussian border](Yin_C_F0621_v1.md#border) | Rank border and physical inverse identity. |
| dependency | [the pure units construction](Yin_C_F0628_v1.md#units) | Common units in the separated construction. |
| dependency | [the two orientations together](Yin_C_F0653_v1.md#signed) | Common units for signed transpose partners. |
| dependency | [ordinary schedule](Yin_C_F0502_v1.md#ordinary) | Ordinary sets, exposure and two exterior ranges. |
| dependency | [exterior data](Yin_C_F0631_v1.md#gaussian) | Full Gaussian pools and allowed output directions. |
| dependency | [initial omissions](Yin_C_F0623_v1.md#certificates) | Initial omissions and width schedule for the border. |
| dependency | [signed actions](Yin_C_F0655_v1.md#actions) | Signed targets on repeated groups. |
| dependency | [the weak singular test for the full flag](Yin_C_F0647_v1.md#prescription) | Weak singular control for the flag. |
| dependency | [the ideal argument](Yin_C_F0643_v1.md#fewer) | Using the ideal on selected actions. |
| dependency | [output-to-input action](Yin_C_F0643_v1.md#actions) | Stable output-to-input actions. |
| dependency | [the action space](Yin_C_F0643_v1.md#prescription) | Right multiplication and the stable ideal in a prescription. |
| dependency | [its one-list version](Yin_C_F0626_v1.md#algebra) | One-list action for a specified source. |
| dependency | [the faithful representation argument](Yin_C_F0631_v1.md#notation) | Faithful channel representation and normalized spaces. |
| dependency | [the two additional responses](Yin_C_F0631_v1.md#changes) | The additional leaf constraints and their dependence on the sites. |
| dependency | [the strict pair property](Yin_C_F0424_v1.md#pairs) | Rigidity of an intertwining pair and dual noise ranks. |
| dependency | [the inverse substitution argument](Yin_C_F0661_v1.md#slots) | Induced action on an invertible substitution. |
| dependency | [the simultaneous density and idempotent construction](Yin_C_F0628_v1.md#actions) | Separation of inequivalent simple factors by the joint action. |
| dependency | [that joint estimate](Yin_C_F0631_v1.md#row) | Starting joint estimate on the rows. |
| dependency | [smaller observed fraction argument](Yin_C_F0631_v1.md#transport) | Transport by exposure of the first equation. |
| dependency | [normalization of the second observation](Yin_C_F0631_v1.md#balanced) | Normalizing the second list of observations. |
| dependency | [the disjoint cut proof](Yin_C_F0631_v1.md#inputs) | Transport in the other direction with a disjoint cut. |
| dependency | [the localized proof](Yin_C_F0631_v1.md#observability) | Localized inverse bound on sparse inputs. |
| dependency | [the two-type vector estimate (2)](Yin_C_F0494_v1.md#statement) | Vector exclusion for the two site types. |
| dependency | [the erasure of a sufficiently small set of rows](Yin_C_F0495_v1.md#omissions) | Omitted columns as extra variables. |
| dependency | [the weighted inequality (2)](Yin_C_F0493_v1.md#statement) | Weighted output gain on the two subspaces. |
| dependency | [cap and projected rank proof](Yin_C_F0494_v1.md#cap) | Cap and rank margins after projection. |
| dependency | [second and fourth moment argument](Yin_C_F0623_v1.md#spread) | Gaussian test of a family of columns by one combination. |
| dependency | [the row comparison](Yin_C_F0494_v1.md#cross) | Cross-row comparison after the old projection. |
| dependency | [tall rectangle estimate](Yin_C_F0583_v1.md#source) | Tall tests with sparse forcing. |
| dependency | [the fixed precision](Yin_C_F0631_v1.md#precision) | Constants in the two transports. |
| dependency | [the disjoint pivot estimate](Yin_C_F0414_v2.md#pivot) | Disjoint pivot and restricted inverse. |
| dependency | [the independent rectangle bound (13)](Yin_C_F0583_v1.md#random) | Uniform test on an independent rectangle. |
| dependency | [strict quotient argument](Yin_C_F0631_v1.md#graph) | Taking a strict quotient of the limiting relation. |
| dependency | [two-type triangle argument](Yin_C_F0643_v1.md#separation) | Separation tests for inequivalent types and phases. |
| dependency | [weak singular convergence](Yin_C_F0397_v1.md#weak) | Weak singular limit of the auxiliary equations. |
| dependency | [free injectivity](Yin_C_F0385_v15.md#statement) | Free kernel test of the strict factors. |
| dependency | [the scalar estimate (5)](Yin_C_F0626_v1.md#linear) | Recovering multiples of one observed scalar. |
| dependency | [the polynomial product sampling proof](Yin_C_F0629_v1.md#sample) | Sampling a polynomial product on the entries. |
| dependency | [the word estimate](Yin_C_F0498_v1.md#words) | Counting words for the selected coordinates. |
| dependency | [hyperplane count](Yin_C_F0398_v1.md#spread) | Hyperplane count after taking copies of the rows. |
| dependency | [the old variable count](Yin_C_F0626_v1.md#variables) | Number of auxiliary variables in the rank comparison. |
| dependency | [the dual test for failure](Yin_C_F0626_v1.md#failure) | Dual certificate for a failed prescription. |
| dependency | [product interpolation at adjusted points](Yin_C_F0662_v1.md#count) | Interpolation grids at corrected points. |
| dependency | [the finite-dimensional measurable choices](Yin_C_F0583_v1.md#convention) | Measurable choices in the fixed-order tests. |
| support | [the proof in probability](Yin_C_F0664_v1.md#argument) | Initial inverse and the probability argument used for comparison. |
| dependency | [the smaller initial inverse](Yin_C_F0659_v1.md#slots) | Three-group inverse without further auxiliary slots. |
| dependency | [the complementary rank calculation](Yin_C_F0647_v1.md#probes) | Rank loss and common compression. |
| dependency | [the derivative criterion](Yin_C_F0650_v1.md#derivatives) | Relative derivative criterion for unpaired actions. |
| dependency | [the determinant test for paired insertions](Yin_C_F0654_v1.md#statement) | Relative derivative criterion for linked actions. |
| dependency | [the proof of (10)](Yin_C_F0647_v1.md#pivots) | Site estimates for prescribed sources. |
| dependency | [fixed rank cutoff](Yin_C_F0639_v1.md#statement) | Fixed rank common cutoff. |
| dependency | [determinant argument](Yin_C_F0668_v1.md#conclusion) | Direct determinant argument for physical probes. |
| dependency | [the degree after differentiation](Yin_C_F0664_v1.md#derivative) | Degree and support of the mixed derivative. |
| dependency | [the goodness tests at \(z_*\)](Yin_C_F0664_v1.md#selection) | Tests at the reference point of a disk. |
| dependency | [simultaneous grouping](Yin_C_F0624_v1.md#selection) | Simultaneous grouping with common linear equations. |
| dependency | [the candidate representation for this one color](Yin_C_F0441_v1.md#sampling) | Conditional candidate pairs for the marks. |
| dependency | [two disjoint cuts and exposure](Yin_C_F0633_v1.md#primary) | Disjoint cuts and fresh labels. |
| dependency | [degree and eligibility tests](Yin_C_F0647_v1.md#cubes) | Eligibility and degree bounds on the selected stars. |
| dependency | [the uniform cut bound](Yin_C_F0441_v1.md#statement) | Uniform count of retained candidates across cuts. |
| dependency | [the exponential moment bound for marks](Yin_C_F0635_v1.md#count) | Exponential moment estimate for the number of marked pairs. |
| dependency | [the order of exposure for ordinary sites](Yin_C_F0504_v1.md#application) | Reveal order for the initial and omitted sites. |
| dependency | [the combined rows and projected coordinates (10)](Yin_C_F0655_v1.md#second) | Primary signed rows and their projected versions. |
| dependency | [successive span calculation](Yin_C_F0647_v1.md#sampling) | Successive choices spanning the sites. |
| dependency | [coordinate rows (28)](Yin_C_F0648_v1.md#volume) | Coordinate extraction after the row test. |
| dependency | [choice of rows by volume](Yin_C_F0643_v1.md#sites) | Choosing a well-conditioned basis by volume. |
| dependency | [the height argument](Yin_C_F0664_v1.md#positive) | Height control and fixing a common member. |
| dependency | [rank bound for differences of stars](Yin_C_F0630_v1.md#dimensions) | Rank cost of changing a star. |
| dependency | [the cube argument](Yin_C_F0442_v1.md#box) | Product boxes with all corners retained. |
| dependency | [word argument for ordered grids](Yin_C_F0497_v1.md#fiber) | Ordered word alternatives in a fiber. |
| dependency | [random partition proof](Yin_C_F0497_v1.md#base) | Partition of the coordinates into blocks. |
| dependency | [second moment argument for a common pool](Yin_C_F0497_v1.md#pool) | Common pool by the second moment calculation. |
| dependency | [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | Polynomial test on a Boolean cube. |
| dependency | [the arbitrary subdisk deficit](Yin_C_F0492_v1.md#deficit) | Deficit estimate on a smaller disk. |
| dependency | [the transfer for these polynomial tests](Yin_C_F0664_v1.md#transfer) | List selection and probe transfer. |
| dependency | [the oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Oscillation and exceptional area for functions of the level. |
| dependency | [the separated](Yin_C_F0647_v1.md#disk) | Unpaired disk choice and normalization. |
| dependency | [signed selections](Yin_C_F0655_v1.md#selection) | Paired selection on the disk. |
| dependency | [the unrestricted transfer](Yin_C_F0648_v1.md#weights) | Weighted unpaired observation operators. |
| dependency | [the polynomial transfer](Yin_C_F0648_v1.md#polarization) | Reduction to multilinear probe groups. |
| dependency | [their paired versions](Yin_C_F0655_v1.md#transfer) | Paired operators with common arguments. |
| dependency | [uniform filter bound](Yin_C_F0639_v1.md#transfer) | Uniform Gaussian bound for a family of projections. |
| dependency | [the sparse input and output estimates](Yin_C_F0647_v1.md#forcing) | Sparse forcing and full output recovery. |
| dependency | [the recovery of the fixed rows](Yin_C_F0622_v1.md#reconstruct) | Finite row recovery before inverse iteration. |
| dependency | [the iteration for additional exceptions](Yin_C_F0495_v1.md#iteration) | Reduction of the remaining exceptional set. |
| dependency | [the fixed-row construction](Yin_C_F0622_v1.md#statement) | Minimal row pair and regular level convention. |
| dependency | [the two simultaneous coefficient estimates](Yin_C_F0648_v1.md#interpolation) | Two coefficient estimates on successful probes. |
| dependency | [the paired transfer](Yin_C_F0655_v1.md#interpolation) | Coefficient estimates with shared arguments. |
| dependency | [endpoint reversal](Yin_C_F0648_v1.md#dual) | Exchanging endpoints in the unpaired case. |
| dependency | [the finite-menu argument](Yin_C_F0648_v1.md#polynomials) | Removing a positive floor using finite choices. |
| dependency | [the two signed cutoffs](Yin_C_F0653_v1.md#cutoffs) | Signed cutoff estimates. |
| dependency | [the three-group identity](Yin_C_F0655_v1.md#unprojected) | Identification after compression of the three-group inverse. |
| dependency | [the power trace calculation](Yin_C_F0650_v1.md#trace) | Higher derivatives and traces. |
| dependency | [the array application](Yin_C_F0650_v1.md#arrays) | Common perturbations on the arrays. |
| dependency | [its nonvanishing calculation](Yin_C_F0654_v1.md#nonzero) | Nonvanishing of the initial test. |
| dependency | [the real compression argument](Yin_C_F0655_v1.md#conclusion) | Compression by a common real space. |
| dependency | [centered local bounds](Yin_C_F0506_v1.md#limit) | Centering local potential limits. |
| dependency | [the constrained comparison](Yin_C_F0651_v1.md#statement) | Determinants with linked perturbations. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Disk bounds and moments of the centered kernels. |
| dependency | [the path witness](Yin_C_F0663_v1.md#dynamic) | The path example and its nonconstant type. |
| dependency | [its logarithmic endpoint](Yin_C_F0663_v1.md#threshold) | Endpoint test in the path example. |
| support | [the sixteen-letter array with a large diagonal](Yin_C_F0663_v1.md#largediagonal) | Array with exceptional diagonal for comparison. |
| dependency | [the small-radius example on exceptional edges](Yin_C_F0663_v1.md#smallradius) | Role of small exceptional edges in the example. |
| dependency | [entry derivative criterion](Yin_C_F0668_v1.md#statement) | Comparison with the criterion for entry derivatives. |
| dependency | [the polynomial kernel formula](Yin_C_F0663_v1.md#obstruction) | Kernel coordinates in the example. |
| support | [local site test](Yin_C_F0644_v1.md#statement) | Earlier site condition for comparison. |
| support | [aggregate concentration condition](Yin_C_F0657_v1.md#partial) | Aggregate concentration requirement for comparison. |
| dependency | [density argument](Yin_C_F0623_v1.md#active) | Normalized action on the varying strict type. |

### Decision several-levels-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:22 |
| status | proved |
| reason | The independent review verifies the correction and rank calculation at the same leaf assignment over several levels. It checks the conditional sections and transfer even for a sparse sequence of slow concentration gains, with crossing columns restricted to the letters of the realization and conjugation-invariant final exclusions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sparse mixtures](#statement) | All three options, combinations of options 2 and 3, arbitrary coupling, means, centered potentials and deterministic subsequences. |
| argument | [Simultaneous prescriptions and their application](#targets) | The argument through the joint actions, local tests, corrected ranks, interpolation, ordered changes and transfer to the common determinant. |
| support | [Partial observations](#partial) | Joint scalar estimates on a positive fraction. |
| support | [Rank](#rank) | Repeated levels at the corrected points. |
| support | [Application](#ordered) | Ordered changes on an event of small probability. |
| support | [Transfer](#filters) | Probe recovery with a sublinear-dimensional error space. |
| support | [Examples](#scope) | Discrete and slow growth tests, distinctions between the hypotheses and remaining restriction. |
| support | [singular evaluations in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role in the singular denominator question. |
| dependency | [three-group system](Yin_C_F0664_v1.md#statement) | Three-group problem and scope of the probability comparison. |
| dependency | [ordered alternatives](Yin_C_F0497_v1.md#statement) | Ordered changes within a rare event. |
| dependency | [site prescriptions (5) or (6)](Yin_C_F0664_v1.md#axes) | The two prescribed responses and leaf equations. |
| support | [quadratic invariant](Yin_C_F0662_v1.md#returns) | Failure of simultaneous prescription on some auxiliary targets, for comparison. |
| support | [the two array hypotheses (L-off) and (D-trunc)](../tasks/Yin_T_F0013_v2.md#input-model) | Array normalization, independence and qualitative hypotheses. |
| dependency | [the common comparison](Yin_C_F0628_v1.md#statement) | Joint flag, multiplicities and final determinant criterion. |
| dependency | [exact signs](Yin_C_F0655_v1.md#statement) | Sign convention and negative diagonal exceptions in option 1. |
| dependency | [pairwise separation on the nonconstant types](Yin_C_F0647_v1.md#statement) | Deterministic separation test in option 2. |
| support | [the reverse exchange estimate](Yin_C_F0664_v1.md#exchange) | Average control on exchanges, for comparison. |
| support | [the one-direction derivative proof](Yin_C_F0673_v1.md#statement) | Earlier single-direction criterion, for comparison. |
| dependency | [three-group system with Gaussian border](Yin_C_F0621_v1.md#border) | Rank border and physical inverse identity. |
| dependency | [the pure units construction](Yin_C_F0628_v1.md#units) | Common units in the separated construction. |
| dependency | [the two orientations together](Yin_C_F0653_v1.md#signed) | Common units for signed transpose partners. |
| dependency | [ordinary schedule](Yin_C_F0502_v1.md#ordinary) | Ordinary sets, exposure and two exterior ranges. |
| dependency | [exterior data](Yin_C_F0631_v1.md#gaussian) | Full Gaussian pools and allowed output directions. |
| dependency | [initial omissions](Yin_C_F0623_v1.md#certificates) | Initial omissions and width schedule for the border. |
| dependency | [signed actions](Yin_C_F0655_v1.md#actions) | Signed targets on repeated groups. |
| dependency | [the weak singular test for the full flag](Yin_C_F0647_v1.md#prescription) | Weak singular control for the flag. |
| dependency | [the ideal argument](Yin_C_F0643_v1.md#fewer) | Using the ideal on selected actions. |
| dependency | [output-to-input action](Yin_C_F0643_v1.md#actions) | Stable output-to-input actions. |
| dependency | [the action space](Yin_C_F0643_v1.md#prescription) | Right multiplication and the stable ideal in a prescription. |
| dependency | [its one-list version](Yin_C_F0626_v1.md#algebra) | One-list action for a specified source. |
| dependency | [the faithful representation argument](Yin_C_F0631_v1.md#notation) | Faithful channel representation and normalized spaces. |
| dependency | [the two additional responses](Yin_C_F0631_v1.md#changes) | The additional leaf constraints and their dependence on the sites. |
| dependency | [the strict pair property](Yin_C_F0424_v1.md#pairs) | Rigidity of an intertwining pair and dual noise ranks. |
| dependency | [the inverse substitution argument](Yin_C_F0661_v1.md#slots) | Induced action on an invertible substitution. |
| dependency | [the simultaneous density and idempotent construction](Yin_C_F0628_v1.md#actions) | Separation of inequivalent simple factors by the joint action. |
| dependency | [that joint estimate](Yin_C_F0631_v1.md#row) | Starting joint estimate on the rows. |
| dependency | [smaller observed fraction argument](Yin_C_F0631_v1.md#transport) | Transport by exposure of the first equation. |
| dependency | [normalization of the second observation](Yin_C_F0631_v1.md#balanced) | Normalizing the second list of observations. |
| dependency | [the disjoint cut proof](Yin_C_F0631_v1.md#inputs) | Transport in the other direction with a disjoint cut. |
| dependency | [the localized proof](Yin_C_F0631_v1.md#observability) | Localized inverse bound on sparse inputs. |
| dependency | [the two-type vector estimate (2)](Yin_C_F0494_v1.md#statement) | Vector exclusion for the two site types. |
| dependency | [the erasure of a sufficiently small set of rows](Yin_C_F0495_v1.md#omissions) | Omitted columns as extra variables. |
| dependency | [the weighted inequality (2)](Yin_C_F0493_v1.md#statement) | Weighted output gain on the two subspaces. |
| dependency | [cap and projected rank proof](Yin_C_F0494_v1.md#cap) | Cap and rank margins after projection. |
| dependency | [second and fourth moment argument](Yin_C_F0623_v1.md#spread) | Gaussian test of a family of columns by one combination. |
| dependency | [the row comparison](Yin_C_F0494_v1.md#cross) | Cross-row comparison after the old projection. |
| dependency | [tall rectangle estimate](Yin_C_F0583_v1.md#source) | Tall tests with sparse forcing. |
| dependency | [the fixed precision](Yin_C_F0631_v1.md#precision) | Constants in the two transports. |
| dependency | [the disjoint pivot estimate](Yin_C_F0414_v2.md#pivot) | Disjoint pivot and restricted inverse. |
| dependency | [the independent rectangle bound (13)](Yin_C_F0583_v1.md#random) | Uniform test on an independent rectangle. |
| dependency | [strict quotient argument](Yin_C_F0631_v1.md#graph) | Taking a strict quotient of the limiting relation. |
| dependency | [two-type triangle argument](Yin_C_F0643_v1.md#separation) | Separation tests for inequivalent types and phases. |
| dependency | [weak singular convergence](Yin_C_F0397_v1.md#weak) | Weak singular limit of the auxiliary equations. |
| dependency | [free injectivity](Yin_C_F0385_v15.md#statement) | Free kernel test of the strict factors. |
| dependency | [the scalar estimate (5)](Yin_C_F0626_v1.md#linear) | Recovering multiples of one observed scalar. |
| dependency | [the polynomial product sampling proof](Yin_C_F0629_v1.md#sample) | Sampling a polynomial product on the entries. |
| dependency | [the word estimate](Yin_C_F0498_v1.md#words) | Counting words for the selected coordinates. |
| dependency | [hyperplane count](Yin_C_F0398_v1.md#spread) | Hyperplane count after taking copies of the rows. |
| dependency | [the old variable count](Yin_C_F0626_v1.md#variables) | Number of auxiliary variables in the rank comparison. |
| dependency | [the dual test for failure](Yin_C_F0626_v1.md#failure) | Dual certificate for a failed prescription. |
| dependency | [product interpolation at adjusted points](Yin_C_F0662_v1.md#count) | Interpolation grids at corrected points. |
| dependency | [the finite-dimensional measurable choices](Yin_C_F0583_v1.md#convention) | Measurable choices in the fixed-order tests. |
| support | [the proof in probability](Yin_C_F0664_v1.md#argument) | Initial inverse and the probability argument used for comparison. |
| dependency | [the smaller initial inverse](Yin_C_F0659_v1.md#slots) | Three-group inverse without further auxiliary slots. |
| dependency | [the complementary rank calculation](Yin_C_F0647_v1.md#probes) | Rank loss and common compression. |
| dependency | [the derivative criterion](Yin_C_F0650_v1.md#derivatives) | Relative derivative criterion for unpaired actions. |
| dependency | [the determinant test for paired insertions](Yin_C_F0654_v1.md#statement) | Relative derivative criterion for linked actions. |
| dependency | [the proof of (10)](Yin_C_F0647_v1.md#pivots) | Site estimates for prescribed sources. |
| dependency | [fixed rank cutoff](Yin_C_F0639_v1.md#statement) | Fixed rank common cutoff. |
| dependency | [determinant argument](Yin_C_F0668_v1.md#conclusion) | Direct determinant argument for physical probes. |
| dependency | [the degree after differentiation](Yin_C_F0664_v1.md#derivative) | Degree and support of the mixed derivative. |
| dependency | [the goodness tests at \(z_*\)](Yin_C_F0664_v1.md#selection) | Tests at the reference point of a disk. |
| dependency | [simultaneous grouping](Yin_C_F0624_v1.md#selection) | Simultaneous grouping with common linear equations. |
| dependency | [the candidate representation for this one color](Yin_C_F0441_v1.md#sampling) | Conditional candidate pairs for the marks. |
| dependency | [two disjoint cuts and exposure](Yin_C_F0633_v1.md#primary) | Disjoint cuts and fresh labels. |
| dependency | [degree and eligibility tests](Yin_C_F0647_v1.md#cubes) | Eligibility and degree bounds on the selected stars. |
| dependency | [the uniform cut bound](Yin_C_F0441_v1.md#statement) | Uniform count of retained candidates across cuts. |
| dependency | [the exponential moment bound for marks](Yin_C_F0635_v1.md#count) | Exponential moment estimate for the number of marked pairs. |
| dependency | [the order of exposure for ordinary sites](Yin_C_F0504_v1.md#application) | Reveal order for the initial and omitted sites. |
| dependency | [the combined rows and projected coordinates (10)](Yin_C_F0655_v1.md#second) | Primary signed rows and their projected versions. |
| dependency | [successive span calculation](Yin_C_F0647_v1.md#sampling) | Successive choices spanning the sites. |
| dependency | [coordinate rows (28)](Yin_C_F0648_v1.md#volume) | Coordinate extraction after the row test. |
| dependency | [choice of rows by volume](Yin_C_F0643_v1.md#sites) | Choosing a well-conditioned basis by volume. |
| dependency | [the height argument](Yin_C_F0664_v1.md#positive) | Height control and fixing a common member. |
| dependency | [rank bound for differences of stars](Yin_C_F0630_v1.md#dimensions) | Rank cost of changing a star. |
| dependency | [the cube argument](Yin_C_F0442_v1.md#box) | Product boxes with all corners retained. |
| dependency | [word argument for ordered grids](Yin_C_F0497_v1.md#fiber) | Ordered word alternatives in a fiber. |
| dependency | [random partition proof](Yin_C_F0497_v1.md#base) | Partition of the coordinates into blocks. |
| dependency | [second moment argument for a common pool](Yin_C_F0497_v1.md#pool) | Common pool by the second moment calculation. |
| dependency | [the Boolean derivative estimate](Yin_C_F0570_v1.md#statement) | Polynomial test on a Boolean cube. |
| dependency | [the arbitrary subdisk deficit](Yin_C_F0492_v1.md#deficit) | Deficit estimate on a smaller disk. |
| dependency | [the transfer for these polynomial tests](Yin_C_F0664_v1.md#transfer) | List selection and probe transfer. |
| dependency | [the oscillation bound (4)](Yin_C_F0500_v1.md#oscillation) | Oscillation and exceptional area for functions of the level. |
| dependency | [the separated](Yin_C_F0647_v1.md#disk) | Unpaired disk choice and normalization. |
| dependency | [signed selections](Yin_C_F0655_v1.md#selection) | Paired selection on the disk. |
| dependency | [the unrestricted transfer](Yin_C_F0648_v1.md#weights) | Weighted unpaired observation operators. |
| dependency | [the polynomial transfer](Yin_C_F0648_v1.md#polarization) | Reduction to multilinear probe groups. |
| dependency | [their paired versions](Yin_C_F0655_v1.md#transfer) | Paired operators with common arguments. |
| dependency | [uniform filter bound](Yin_C_F0639_v1.md#transfer) | Uniform Gaussian bound for a family of projections. |
| dependency | [the sparse input and output estimates](Yin_C_F0647_v1.md#forcing) | Sparse forcing and full output recovery. |
| dependency | [the recovery of the fixed rows](Yin_C_F0622_v1.md#reconstruct) | Finite row recovery before inverse iteration. |
| dependency | [the iteration for additional exceptions](Yin_C_F0495_v1.md#iteration) | Reduction of the remaining exceptional set. |
| dependency | [the fixed-row construction](Yin_C_F0622_v1.md#statement) | Minimal row pair and regular level convention. |
| dependency | [the two simultaneous coefficient estimates](Yin_C_F0648_v1.md#interpolation) | Two coefficient estimates on successful probes. |
| dependency | [the paired transfer](Yin_C_F0655_v1.md#interpolation) | Coefficient estimates with shared arguments. |
| dependency | [endpoint reversal](Yin_C_F0648_v1.md#dual) | Exchanging endpoints in the unpaired case. |
| dependency | [the finite-menu argument](Yin_C_F0648_v1.md#polynomials) | Removing a positive floor using finite choices. |
| dependency | [the two signed cutoffs](Yin_C_F0653_v1.md#cutoffs) | Signed cutoff estimates. |
| dependency | [the three-group identity](Yin_C_F0655_v1.md#unprojected) | Identification after compression of the three-group inverse. |
| dependency | [the power trace calculation](Yin_C_F0650_v1.md#trace) | Higher derivatives and traces. |
| dependency | [the array application](Yin_C_F0650_v1.md#arrays) | Common perturbations on the arrays. |
| dependency | [its nonvanishing calculation](Yin_C_F0654_v1.md#nonzero) | Nonvanishing of the initial test. |
| dependency | [the real compression argument](Yin_C_F0655_v1.md#conclusion) | Compression by a common real space. |
| dependency | [centered local bounds](Yin_C_F0506_v1.md#limit) | Centering local potential limits. |
| dependency | [the constrained comparison](Yin_C_F0651_v1.md#statement) | Determinants with linked perturbations. |
| dependency | [centered kernel estimate](Yin_C_F0510_v1.md#centering) | Disk bounds and moments of the centered kernels. |
| dependency | [the path witness](Yin_C_F0663_v1.md#dynamic) | The path example and its nonconstant type. |
| dependency | [its logarithmic endpoint](Yin_C_F0663_v1.md#threshold) | Endpoint test in the path example. |
| support | [the sixteen-letter array with a large diagonal](Yin_C_F0663_v1.md#largediagonal) | Array with exceptional diagonal for comparison. |
| dependency | [the small-radius example on exceptional edges](Yin_C_F0663_v1.md#smallradius) | Role of small exceptional edges in the example. |
| dependency | [entry derivative criterion](Yin_C_F0668_v1.md#statement) | Comparison with the criterion for entry derivatives. |
| dependency | [the polynomial kernel formula](Yin_C_F0663_v1.md#obstruction) | Kernel coordinates in the example. |
| support | [local site test](Yin_C_F0644_v1.md#statement) | Earlier site condition for comparison. |
| support | [aggregate concentration condition](Yin_C_F0657_v1.md#partial) | Aggregate concentration requirement for comparison. |
| dependency | [density argument](Yin_C_F0623_v1.md#active) | Normalized action on the varying strict type. |
| review | [Independent review](../audits/reviews/Yin_R_F0685_v1.md#finding) | Independent review of the simultaneous changes at several levels and almost sure convergence under three sparse mixture hypotheses. |
